"""Evidence orchestration and deterministic campaign-plan post-checks."""

from __future__ import annotations

import json
import re
from dataclasses import asdict
from pathlib import Path
from typing import Any

from campaign_agent.briefs import load_campaign_briefs
from campaign_agent.budget import AllocationProposal, allocate_budget
from campaign_agent.comparisons import attach_proposed_comparisons
from campaign_agent.llm import LLMGateway
from campaign_agent.media_inspector import CreativeInspector
from campaign_agent.metrics import compute_placement_metrics, evaluate_ab_test_arms
from campaign_agent.models import MarketingRequest
from campaign_agent.question_parser import parse_question_rules
from campaign_agent.repository import CampaignRepository

PLANNER_SCHEMA: dict[str, Any] = {
    "type": "object", "additionalProperties": True,
    "properties": {
        "rationale": {"type": "string"},
        "creative_edits": {"type": "array", "items": {"type": "object"}},
        "test_ideas": {
            "type": "array",
            "items": {
                "type": "object", "additionalProperties": True,
                "required": [
                    "status", "comparison_id", "arms", "varied", "held_fixed",
                    "decision_rule",
                ],
                "properties": {
                    "status": {"const": "proposed"},
                    "comparison_id": {"type": "null"},
                    "arms": {"type": "array", "items": {"type": "string"}},
                    "varied": {"type": "array", "items": {"type": "string"}},
                    "held_fixed": {"type": "array", "items": {"type": "string"}},
                    "decision_rule": {"type": "string"},
                    "estimated_cost_usd": {"type": "number"},
                    "available_for_test_usd": {"type": "number"},
                    "fits_budget": {"type": "boolean"},
                    "fits_deadline": {"type": "boolean"},
                },
            },
        },
        "uncertainties": {"type": "array", "items": {"type": "string"}},
    },
}
PLANNER_FALLBACK = {
    "rationale": "", "creative_edits": [], "test_ideas": [], "uncertainties": [],
}


def question_requests_distribution(question: str) -> bool:
    """Return true only when the question explicitly requests multi-scope rollout."""
    return bool(re.search(
        r"\b(across|each|every|multiple|all)\s+(approved\s+|eligible\s+)?"
        r"(markets?|regions?|scopes?|placements?)\b|"
        r"\b(spread|distribute|split)\s+(the\s+)?(budget|spend|investment)\b",
        question, re.IGNORECASE,
    ))


def question_requests_creative_detail(question: str) -> bool:
    """Detect requests that ask for creative guidance rather than just media context."""
    return bool(re.search(
        r"\b(creative|video|image|visual|opening|hook|copy|caption|edit|editing|"
        r"design|test|variant|recommend|change|improve|keep)\b",
        question, re.IGNORECASE,
    ))


class CampaignAgent:
    def __init__(
        self, dataset_dir: str | Path, code_dir: str | Path, gateway: LLMGateway
    ) -> None:
        self.dataset_dir = Path(dataset_dir).resolve()
        self.code_dir = Path(code_dir).resolve()
        self.repository = CampaignRepository(self.dataset_dir)
        self.briefs = load_campaign_briefs(self.dataset_dir / "campaign_briefs")
        self.inspector = CreativeInspector(gateway, self.dataset_dir)
        self.gateway = gateway
        self.traces_dir = self.code_dir / "traces"

    def plan(self, request: MarketingRequest) -> tuple[dict[str, Any], dict[str, Any], set[str]]:
        brief = self.briefs[request.campaign_id]
        scopes = self.repository.get_scopes(request.case_id)
        ads = self.repository.get_ads(request.campaign_id)
        deliveries = self.repository.get_deliveries(
            request.case_id, request.campaign_id, request.as_of, include_peers=True
        )
        scope_ids = [scope.scope_id for scope in scopes]
        ad_ids = sorted({delivery.ad_id for delivery in deliveries} | {ad.ad_id for ad in ads})
        limits = self.repository.get_ad_limits(scope_ids, request.as_of, ad_ids)
        delivery_ids = [delivery.delivery_id for delivery in deliveries]
        delivery_dates = {delivery.delivery_id: delivery.delivery_date for delivery in deliveries}
        outcomes = self.repository.get_outcomes(delivery_ids, request.as_of)
        secondary = self.repository.get_secondary_reports(
            delivery_ids, request.as_of, delivery_dates
        )
        ab_tests = self.repository.get_ab_tests(delivery_ids, request.as_of)
        segments = self.repository.get_video_segments(delivery_ids, request.as_of)
        segments_by_delivery: dict[str, list] = {}
        for segment in segments:
            segments_by_delivery.setdefault(segment.delivery_id, []).append(segment)

        pairs = list(dict.fromkeys(
            (row.ad_id, row.scope_id) for row in deliveries if row.is_request_campaign
        ))
        metrics = {
            pair: compute_placement_metrics(request, *pair, deliveries, outcomes, secondary)
            for pair in pairs
        }
        secondary_results = {
            pair: value["secondary"]["meets_limit"] for pair, value in metrics.items()
        }
        scope_by_id = {scope.scope_id: scope for scope in scopes}
        ad_by_id = {ad.ad_id: ad for ad in ads}
        eligible_candidates = []
        for pair, value in metrics.items():
            scope = scope_by_id.get(pair[1])
            primary = value["primary"]
            guardrail = value["secondary"]
            if (
                scope is not None
                and scope.eligible
                and primary["status"] == "confirmed"
                and guardrail["status"] == "confirmed"
                and guardrail["meets_limit"] is True
            ):
                if request.objective == "net_value" and (primary["value"] or 0) <= 0:
                    continue
                eligible_candidates.append((pair, primary))
        if request.objective == "net_value":
            eligible_candidates.sort(key=lambda item: (-(item[1]["value"] or 0), item[0]))
        elif request.objective == "max_confirmed_outcomes":
            eligible_candidates.sort(
                key=lambda item: (-(item[1]["value"] or 0), item[0])
            )
        else:
            eligible_candidates.sort(key=lambda item: (item[1]["value"] or float("inf"), item[0]))

        proposals: list[AllocationProposal] = []
        # Multiple placements are funded only when the request explicitly asks to
        # distribute across markets/scopes. Otherwise preserve budget for one
        # evidence-backed best placement rather than spreading by default.
        distribute = question_requests_distribution(request.question)
        remaining = request.budget_usd
        for (ad_id, scope_id), _ in eligible_candidates:
            scope = scope_by_id.get(scope_id)
            if scope is None or ad_id not in ad_by_id:
                continue
            caps = [remaining]
            if scope.max_spend_usd is not None:
                caps.append(scope.max_spend_usd)
            latest_limit = next(
                (limit for limit in limits if limit.scope_id == scope_id and limit.ad_id == ad_id),
                None,
            )
            if latest_limit and latest_limit.max_spend_usd is not None:
                caps.append(latest_limit.max_spend_usd)
            amount = min(caps)
            if amount > 0:
                proposals.append(AllocationProposal(ad_id, scope_id, amount))
                remaining -= amount
            if not distribute and proposals:
                break
            if remaining <= 0:
                break
        budget = allocate_budget(
            request, proposals, scopes, ads, limits, secondary_results=secondary_results
        )
        decision_metrics = [metrics[key] for key in pairs]
        arms = evaluate_ab_test_arms(request, ab_tests, deliveries, outcomes, secondary)
        comparisons = []
        for comparison_id in sorted({arm["comparison_id"] for arm in arms}):
            comparison_arms = [arm for arm in arms if arm["comparison_id"] == comparison_id]
            comparisons.append({
                "status": "analyzed",
                "comparison_id": comparison_id,
                "arms": sorted({arm["arm_id"] for arm in comparison_arms}),
                "varied": sorted({
                    test.changed_element or "unspecified"
                    for test in ab_tests if test.comparison_id == comparison_id
                }),
                "held_fixed": sorted({
                    test.held_fixed or "unspecified"
                    for test in ab_tests if test.comparison_id == comparison_id
                }),
                "finding": json.dumps(comparison_arms, ensure_ascii=False, separators=(",", ":")),
            })

        rules = parse_question_rules(request.question, self.gateway)
        question_rules_status = self.gateway.last_run_status
        creatives = []
        requests_creative = question_requests_creative_detail(request.question)
        funded_ads = sorted({proposal.ad_id for proposal in budget.allocations})
        for ad_id in funded_ads if requests_creative else []:
            ad = ad_by_id[ad_id]
            ad_delivery_ids = {row.delivery_id for row in deliveries if row.ad_id == ad_id}
            ad_segments = [
                segment for delivery_id in ad_delivery_ids
                for segment in segments_by_delivery.get(delivery_id, [])
            ]
            inspected = self.inspector.inspect(ad, ad_segments)
            creatives.append({
                "ad_variant_id": ad_id,
                "element": "creative",
                "proposed_change": "Keep the current creative pending a controlled change test.",
                "reference": (inspected.get("references") or [ad.ad_copy or "ad copy"])[0],
                "reason": (
                    "; ".join(inspected.get("visual_details", []))
                    or ad.ad_copy
                    or "Catalog copy."
                ),
            })

        planner_payload = {
            "question": request.question,
            "brief": {
                "goal": brief.goal, "target_audience": brief.target_audience,
                "primary_metric": brief.primary_metric,
                "qualifying_outcome": brief.qualifying_outcome,
            },
            "question_rules": rules,
            "metrics": decision_metrics,
            "completed_comparisons": comparisons,
            "peer_benchmarks": [
                {
                    "ad_id": item.ad_id,
                    "scope_id": item.scope_id,
                    "spend_usd": item.spend_usd,
                    "impressions": item.impressions,
                    "clicks": item.clicks,
                }
                for item in deliveries if item.is_peer_benchmark
            ],
            "creative_evidence": creatives,
            "eligible_candidates": [
                {"ad_id": pair[0], "scope_id": pair[1], "primary": metric}
                for pair, metric in eligible_candidates
            ],
        }
        synthesis = self.gateway.run_json(
            prompt_file="budget_planner.md", payload=planner_payload,
            schema=PLANNER_SCHEMA, fallback=PLANNER_FALLBACK, model_key="request_rules",
        )
        planner_status = self.gateway.last_run_status
        planner_failure = {
            "type": self.gateway.last_failure_type,
            "schema_path": self.gateway.last_failure_path,
            "validator": self.gateway.last_failure_rule,
        }
        if synthesis.get("rationale"):
            rationale_detail = synthesis["rationale"]
        else:
            rationale_detail = (
                f"Objective {request.objective} uses qualifying event {request.success_event}; "
                "unverified placements remain unfunded."
            )
        fallback_ad_id = next(
            (metric.get("ad_variant_id") for metric in decision_metrics), None
        )
        comparisons = attach_proposed_comparisons(
            comparisons,
            synthesis.get("test_ideas"),
            request=request,
            rules=rules,
            rollout=budget,
            fallback_ad_id=fallback_ad_id,
        )

        evidence: list[dict[str, str]] = []
        valid_sources: set[str] = {request.case_id}
        def cite(source_id: str, detail: str) -> None:
            valid_sources.add(source_id)
            if not any(item["source_id"] == source_id for item in evidence):
                evidence.append({"source_id": source_id, "detail": detail})
        cite(request.case_id, "Request budget, objective, cutoff, and commercial rules.")
        relevant_pairs = set(metrics)
        relevant_delivery_ids = {
            delivery.delivery_id for delivery in deliveries
            if delivery.is_request_campaign
            and (delivery.ad_id, delivery.scope_id) in relevant_pairs
        }
        for scope in scopes:
            if any(pair[1] == scope.scope_id for pair in relevant_pairs):
                cite(scope.scope_id, "Eligible scope for a measured placement.")
        for delivery in deliveries:
            if delivery.delivery_id not in relevant_delivery_ids and not delivery.is_peer_benchmark:
                continue
            cite(delivery.delivery_id, "Delivery spend and performance by placement.")
        for report in outcomes:
            if (
                report.delivery_id in relevant_delivery_ids
                and report.event == request.success_event
            ):
                cite(report.report_id, f"{report.event} outcome evidence.")
        for report in secondary:
            if (
                report.delivery_id in relevant_delivery_ids
                and report.metric == request.secondary_metric
            ):
                cite(
                    report.report_id,
                    f"{report.metric} numerator, denominator, and review window.",
                )
        for limit in limits:
            if any(pair == (limit.ad_id, limit.scope_id) for pair in relevant_pairs):
                cite(limit.limit_id, "As-of-valid ad-specific cap.")
        for test in ab_tests:
            cite(test.comparison_id, "Completed comparison design and arm assignment.")
        if creatives:
            for segment in segments:
                cite(segment.segment_report_id, "Video segment engagement and timestamps.")
            for ad in ads:
                if ad.ad_id in {item["ad_variant_id"] for item in creatives}:
                    cite(ad.ad_id, "Campaign creative catalog record.")

        change_conditions = []
        if not budget.allocations:
            change_conditions.append(
                "Reconsider after qualifying outcomes settle and an eligible placement's "
                "secondary metric is confirmed within its limit."
            )
        if budget.unallocated_budget_usd > 0 and budget.allocations:
            change_conditions.append(
                "Move additional budget only if another eligible placement confirms a better "
                "primary result and passes the same secondary limit."
            )
        rationale_text = (
            f"{brief.client_name}: {rationale_detail} "
            f"Unallocated USD {budget.unallocated_budget_usd:.2f} remains after rollout."
        )
        if change_conditions:
            rationale_text += " " + " ".join(change_conditions)

        row = {
            "case_id": request.case_id,
            "allocations_json": [
                {"ad_variant_id": proposal.ad_id, "scope": {"scope_id": proposal.scope_id},
                 "allocation_usd": round(proposal.amount_usd, 2)}
                for proposal in budget.allocations
            ],
            "unallocated_budget_usd": budget.unallocated_budget_usd,
            "decision_metrics_json": decision_metrics,
            "creative_recommendations_json": creatives,
            "comparisons_json": comparisons,
            "evidence_refs_json": evidence,
            "rationale": rationale_text,
        }
        trace = {
            "case_id": request.case_id,
            "request": {
                "campaign_id": request.campaign_id, "as_of": request.as_of.isoformat(),
                "objective": request.objective, "success_event": request.success_event,
                "question_rules": rules,
            },
            "model_calls": {
                "question_rules_status": question_rules_status,
                "planner_status": planner_status,
                "planner_failure": planner_failure,
                "test_ideas_returned": len(synthesis.get("test_ideas", [])),
            },
            "retrieved_sources": {
                "scopes": [scope.scope_id for scope in scopes],
                "ads": [ad.ad_id for ad in ads],
                "deliveries": delivery_ids,
                "outcomes": [item.report_id for item in outcomes],
                "secondary": [item.report_id for item in secondary],
                "comparisons": [item.comparison_id for item in ab_tests],
                "video_segments": [item.segment_report_id for item in segments],
                "ad_limits": [item.limit_id for item in limits],
            },
            "retrieved_records": {
                "scopes": [asdict(item) for item in scopes],
                "ads": [asdict(item) for item in ads],
                "deliveries": [asdict(item) for item in deliveries],
                "outcomes": [asdict(item) for item in outcomes],
                "secondary": [asdict(item) for item in secondary],
                "ab_tests": [asdict(item) for item in ab_tests],
                "video_segments": [asdict(item) for item in segments],
                "ad_limits": [asdict(item) for item in limits],
            },
            "metric_checks": decision_metrics,
            "plan": row,
        }
        return row, trace, valid_sources

    def run(
        self, requests: list[MarketingRequest]
    ) -> tuple[list[dict[str, Any]], dict[str, set[str]]]:
        self.traces_dir.mkdir(parents=True, exist_ok=True)
        rows, sources_by_case = [], {}
        for request in requests:
            row, trace, sources = self.plan(request)
            rows.append(row)
            sources_by_case[request.case_id] = sources
            (self.traces_dir / f"{request.case_id}.json").write_text(
                json.dumps(
                    trace, ensure_ascii=False, indent=2,
                    default=lambda value: value.isoformat()
                    if hasattr(value, "isoformat") else str(value),
                ) + "\n",
                encoding="utf-8",
            )
        return rows, sources_by_case
