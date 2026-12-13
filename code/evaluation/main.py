"""Evaluate generated plans against the challenge's evidence, reasoning, and decision rubric."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

CODE_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = CODE_DIR.parent
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from campaign_agent.comparisons import has_explicit_test_price, has_test_deadline  # noqa: E402
from campaign_agent.loaders import load_requests  # noqa: E402
from campaign_agent.validate import HEADER, STATUSES  # noqa: E402


def _read_output(path: Path) -> dict[str, dict[str, Any]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != HEADER:
            raise ValueError(f"Unexpected output header in {path}")
        result: dict[str, dict[str, Any]] = {}
        for raw in reader:
            row: dict[str, Any] = dict(raw)
            for column in HEADER:
                if column.endswith("_json"):
                    row[column] = json.loads(row[column])
            result[row["case_id"]] = row
        return result


def _trace_sources(trace: dict[str, Any]) -> set[str]:
    records = trace.get("retrieved_records", {})
    keys = {
        "scopes": "scope_id", "ads": "ad_id", "deliveries": "delivery_id",
        "outcomes": "report_id", "secondary": "report_id", "ab_tests": "comparison_id",
        "video_segments": "segment_report_id", "ad_limits": "limit_id",
    }
    return {str(trace.get("case_id", ""))} | {
        str(row[key])
        for group, key in keys.items()
        for row in records.get(group, [])
        if row.get(key) is not None
    }


def _evaluate_case(
    case_id: str, request: Any, row: dict[str, Any] | None, trace: dict[str, Any] | None
) -> tuple[str, str, str]:
    if row is None or trace is None:
        return "FAIL", "Missing generated row or execution trace.", "trace:missing"
    failures: list[str] = []
    warnings: list[str] = []
    records = trace.get("retrieved_records", {})
    plan = trace.get("plan", {})
    if plan.get("case_id") != case_id:
        failures.append("trace plan case_id mismatch")
    if trace.get("request", {}).get("as_of") != request.as_of.isoformat():
        failures.append("trace cutoff does not match request")
    scopes = {item["scope_id"]: item for item in records.get("scopes", [])}
    ads = {item["ad_id"]: item for item in records.get("ads", [])}
    ad_ids = set(ads)
    known_sources = _trace_sources(trace)

    # Evidence pillar: linked client brief, case scopes, cutoff-safe retrieved sources.
    if not trace.get("request", {}).get("campaign_id"):
        failures.append("trace omits campaign identity")
    if not scopes:
        warnings.append("no scopes retrieved")
    if any(item.get("eligible") and item.get("case_id") != case_id for item in scopes.values()):
        failures.append("scope belongs to another case")
    for group, date_fields in {
        "deliveries": ("delivery_date",),
        "outcomes": ("reported_on",),
        "secondary": ("reported_on",),
        "ab_tests": ("reported_on",), "video_segments": ("reported_on",),
        "ad_limits": ("effective_on", "reported_on"),
    }.items():
        for item in records.get(group, []):
            for field in date_fields:
                value = item.get(field)
                if value and value > request.as_of.isoformat():
                    failures.append(f"post-cutoff {group}.{field} retrieved")
                    break
    citations = row.get("evidence_refs_json", [])
    invalid_refs = [item.get("source_id") for item in citations
                    if item.get("source_id") not in known_sources]
    if invalid_refs:
        failures.append("invalid evidence source_id")
    if not citations:
        warnings.append("evidence_refs_json is empty")
    elif len(citations) <= 2:
        warnings.append("minimal evidence citations")

    # Reasoning pillar: returned metric statuses align to trace checks; citations and tests.
    trace_metrics = trace.get("metric_checks", [])
    if row.get("decision_metrics_json") != trace_metrics:
        failures.append("decision metrics differ from trace metric checks")
    for metric in row.get("decision_metrics_json", []):
        for name in ("primary", "secondary"):
            item = metric.get(name, {})
            if item.get("status") not in STATUSES:
                failures.append(f"invalid {name} status")
        guardrail = metric.get("secondary", {})
        if guardrail.get("status") != "confirmed" and guardrail.get("meets_limit") is not None:
            failures.append("nonconfirmed guardrail has non-null meets_limit")
        pair = (metric.get("ad_variant_id"), metric.get("scope", {}).get("scope_id"))
        pair_delivery_ids = {
            item["delivery_id"] for item in records.get("deliveries", [])
            if item.get("ad_id") == pair[0] and item.get("scope_id") == pair[1]
        }
        future_outcomes = [
            item for item in records.get("outcomes", [])
            if item.get("delivery_id") in pair_delivery_ids
            and item.get("event") == request.success_event
            and item.get("settles_on") and item["settles_on"] > request.as_of.isoformat()
        ]
        future_secondary = [
            item for item in records.get("secondary", [])
            if item.get("delivery_id") in pair_delivery_ids
            and item.get("metric") == request.secondary_metric
            and (
                (item.get("settles_on") and item["settles_on"] > request.as_of.isoformat())
                or (item.get("review_window_ends_on")
                    and item["review_window_ends_on"] > request.as_of.isoformat())
            )
        ]
        if future_outcomes and metric.get("primary", {}).get("status") == "confirmed":
            failures.append("post-cutoff outcome settlement leaked into confirmed metric")
        if future_secondary and guardrail.get("status") == "confirmed":
            failures.append("post-cutoff guardrail settlement leaked into confirmed metric")
    segment_refs = {item["segment_report_id"] for item in records.get("video_segments", [])}
    visual_sources = segment_refs | ad_ids
    for creative in row.get("creative_recommendations_json", []):
        reference = str(creative.get("reference") or "")
        if not reference:
            failures.append("creative recommendation lacks verifiable reference")
        elif creative.get("ad_variant_id") and creative["ad_variant_id"] not in visual_sources:
            warnings.append("creative reference has no catalog or segment source")
    for comparison in row.get("comparisons_json", []):
        if comparison.get("status") == "proposed":
            required = ("arms", "varied", "held_fixed", "decision_rule")
            if any(key not in comparison for key in required):
                failures.append("proposed test omits required feasibility/design fields")
            cost_fields = {
                "estimated_cost_usd", "available_for_test_usd", "fits_budget",
            }
            present_cost_fields = cost_fields.intersection(comparison)
            if has_explicit_test_price(request.question) and present_cost_fields != cost_fields:
                failures.append("priced proposed test omits budget feasibility fields")
            if present_cost_fields and present_cost_fields != cost_fields:
                failures.append("proposed test has incomplete feasibility fields")
            if present_cost_fields == cost_fields:
                estimated = comparison.get("estimated_cost_usd")
                available = comparison.get("available_for_test_usd")
                if (
                    available is None
                    or abs(float(available) - float(row["unallocated_budget_usd"])) > 0.011
                ):
                    failures.append("test availability differs from rollout unallocated budget")
                if comparison.get("fits_budget") is not (float(estimated) <= float(available)):
                    failures.append("test budget feasibility flag is inconsistent")
            if has_test_deadline(request.question) and "fits_deadline" not in comparison:
                failures.append("requested test deadline lacks fits_deadline")
            if not has_test_deadline(request.question) and "fits_deadline" in comparison:
                failures.append("fits_deadline appears without a test-result deadline")

    # Decision pillar: scope/ad eligibility, caps, guardrails, budget reconciliation.
    allocation_sum = 0.0
    metrics_by_pair = {
        (item.get("ad_variant_id"), item.get("scope", {}).get("scope_id")): item
        for item in row.get("decision_metrics_json", [])
    }
    limit_rows = records.get("ad_limits", [])
    for allocation in row.get("allocations_json", []):
        ad_id = allocation.get("ad_variant_id")
        scope_id = allocation.get("scope", {}).get("scope_id")
        amount = allocation.get("allocation_usd", 0)
        allocation_sum += float(amount or 0)
        scope = scopes.get(scope_id)
        ad = ads.get(ad_id)
        if not scope or not scope.get("eligible"):
            failures.append("allocation funds missing or ineligible scope")
        if not ad or ad.get("ad_source", "").casefold() != "campaign":
            failures.append("allocation funds missing, peer, or competitor ad")
        if scope and scope.get("max_spend_usd") is not None and amount > scope["max_spend_usd"]:
            failures.append("allocation exceeds scope cap")
        matching_limits = [item for item in limit_rows
                           if item.get("scope_id") == scope_id and item.get("ad_id") == ad_id]
        if matching_limits:
            latest = max(matching_limits, key=lambda item: (item.get("effective_on", ""),
                                                             item.get("reported_on", "")))
            cap = latest.get("max_spend_usd")
            if cap is not None and amount > cap:
                failures.append("allocation exceeds ad cap")
        metric = metrics_by_pair.get((ad_id, scope_id))
        if not metric or metric.get("primary", {}).get("status") != "confirmed":
            failures.append("allocation lacks confirmed primary metric")
        if (not metric or metric.get("secondary", {}).get("status") != "confirmed"
                or metric.get("secondary", {}).get("meets_limit") is not True):
            failures.append("allocation lacks confirmed passing guardrail")
    unallocated = float(row.get("unallocated_budget_usd", "nan"))
    if abs(allocation_sum + unallocated - request.budget_usd) > 0.011:
        failures.append("rollout budget does not reconcile")
    if unallocated > request.budget_usd * 0.5:
        warnings.append("unallocated reserve exceeds 50% of budget")
    if 0 < allocation_sum <= 5:
        warnings.append("tight allocation margin: allocated USD is at most 5.00")
    unavailable_primary = sum(
        item.get("primary", {}).get("status") == "unavailable"
        for item in row.get("decision_metrics_json", [])
    )
    guardrail_blocks = sum(
        item.get("secondary", {}).get("meets_limit") is False
        for item in row.get("decision_metrics_json", [])
    )
    unavailable_guardrails = sum(
        item.get("secondary", {}).get("status") in {"unavailable", "partial_window"}
        for item in row.get("decision_metrics_json", [])
    )
    analyzed = sum(x.get("status") == "analyzed" for x in row.get("comparisons_json", []))
    proposed = sum(x.get("status") == "proposed" for x in row.get("comparisons_json", []))
    diagnostic = (
        f"Evidence: {len(citations)} evidence IDs cited. Reasoning: {guardrail_blocks} "
        f"guardrail blocks, {unavailable_guardrails} unavailable/partial guardrails, "
        f"{unavailable_primary} unavailable primary metrics; {analyzed} analyzed and "
        f"{proposed} proposed comparisons. Decision: USD {allocation_sum:.2f} allocated, "
        f"USD {unallocated:.2f} unallocated of USD {request.budget_usd:.2f}."
    )

    trace_step = "trace:metric_checks/plan"
    if failures:
        return "FAIL", diagnostic + " FAIL: " + "; ".join(dict.fromkeys(failures)), trace_step
    if warnings:
        return "WARN", diagnostic + " WARN: " + "; ".join(dict.fromkeys(warnings)), trace_step
    msg = diagnostic + " PASS: evidence, cutoff, metrics, and budget checks passed."
    return "PASS", msg, trace_step


def evaluate(
    request_path: Path, output_path: Path, traces_dir: Path, report_path: Path
) -> tuple[int, int, int]:
    requests = load_requests(request_path)
    rows = _read_output(output_path)
    results = []
    for request in requests:
        trace_path = traces_dir / f"{request.case_id}.json"
        trace = json.loads(trace_path.read_text(encoding="utf-8")) if trace_path.is_file() else None
        verdict, reason, step = _evaluate_case(
            request.case_id, request, rows.get(request.case_id), trace
        )
        results.append((request.case_id, verdict, reason, step))
    counts = {name: sum(verdict == name for _, verdict, _, _ in results)
              for name in ("PASS", "WARN", "FAIL")}
    overall = "FAIL" if counts["FAIL"] else "WARN" if counts["WARN"] else "PASS"
    lines = [
        "# Full agent rubric evaluation", "",
        f"**Verdict: {overall}** — {counts['PASS']} PASS, {counts['WARN']} WARN, "
        f"{counts['FAIL']} FAIL across {len(results)} scored cases.", "",
        "| case_id | Verdict | Reason | Trace step |", "|---|---|---|---|",
    ]
    lines.extend(
        f"| {case_id} | {verdict} | {reason.replace('|', '/')} | {step} |"
        for case_id, verdict, reason, step in results
    )
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return counts["PASS"], counts["WARN"], counts["FAIL"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--requests", type=Path, default=REPO_ROOT / "dataset/marketing_requests.csv"
    )
    parser.add_argument("--output", type=Path, default=REPO_ROOT / "output.csv")
    parser.add_argument("--traces", type=Path, default=CODE_DIR / "traces")
    parser.add_argument("--report", type=Path, default=CODE_DIR / "evaluation/evaluation.md")
    args = parser.parse_args()
    passed, warned, failed = evaluate(args.requests, args.output, args.traces, args.report)
    print(f"Rubric evaluation: PASS={passed}, WARN={warned}, FAIL={failed}; report={args.report}")
    return int(failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())
