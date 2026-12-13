"""Deterministic primary, secondary, and A/B arm metric calculations."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable
from datetime import date
from typing import Any

from campaign_agent.models import ABTest, Delivery, MarketingRequest, OutcomeReport, SecondaryReport


def _status(confirmed: int, pending: int, total: int) -> str:
    if total == 0:
        return "unavailable"
    if pending and confirmed:
        return "partial_window"
    if pending:
        return "pending"
    return "confirmed"


def _meets_limit(value: float | None, status: str, operator: str, limit: float) -> bool | None:
    if value is None or status != "confirmed":
        return None
    if operator == "<=":
        return value <= limit
    if operator == "<":
        return value < limit
    if operator == ">=":
        return value >= limit
    if operator == ">":
        return value > limit
    if operator == "==":
        return value == limit
    raise ValueError(f"Unsupported secondary operator: {operator}")


def _latest_by(
    rows: Iterable[Any], key_fields: tuple[str, ...]
) -> list[Any]:
    latest: dict[tuple[Any, ...], Any] = {}
    for row in rows:
        key = tuple(getattr(row, field) for field in key_fields)
        prior = latest.get(key)
        if prior is None or (row.reported_on, row.report_id) > (prior.reported_on, prior.report_id):
            latest[key] = row
    return list(latest.values())


def compute_metrics(
    request: MarketingRequest,
    deliveries: Iterable[Delivery],
    outcomes: Iterable[OutcomeReport],
    secondary_reports: Iterable[SecondaryReport],
    *,
    as_of: date | None = None,
) -> dict[str, Any]:
    """Compute request-specific metrics for a group of comparable deliveries."""
    cutoff = as_of or request.as_of
    delivery_rows = [
        row for row in deliveries
        if row.delivery_date <= cutoff and row.is_request_campaign
    ]
    delivery_ids = {row.delivery_id for row in delivery_rows}
    spend = sum(row.spend_usd for row in delivery_rows)
    event_rows = _latest_by(
        (
            row for row in outcomes
            if row.delivery_id in delivery_ids
            and row.event == request.success_event
            and row.reported_on <= cutoff
        ),
        ("delivery_id", "event"),
    )
    settled = [
        row for row in event_rows if row.count is not None and row.is_confirmed(cutoff)
    ]
    pending = [
        row for row in event_rows if row.count is None or not row.is_confirmed(cutoff)
    ]
    status = _status(len(settled), len(pending), len(event_rows))
    confirmed_count = sum(row.count for row in settled if row.count is not None)
    pending_count = bool(pending)

    if request.objective == "cost_per_outcome":
        value = spend / confirmed_count if confirmed_count else None
        primary_value = None if pending_count and not settled else value
        primary_status = "unavailable" if not event_rows else status
        if confirmed_count == 0 and not pending_count and event_rows:
            primary_status = "unavailable"
        primary_name = "cost_per_outcome"
    elif request.objective == "net_value":
        primary_name = "net_value"
        if not event_rows or request.outcome_value_usd is None:
            primary_value = None
            primary_status = "unavailable"
        else:
            unit_value = request.outcome_value_usd - (request.incentive_cost_usd or 0.0)
            primary_value = (
                None if pending_count and not settled else confirmed_count * unit_value - spend
            )
            primary_status = status
    elif request.objective == "max_confirmed_outcomes":
        primary_name = "confirmed_outcomes"
        primary_value = None if pending_count and not settled else confirmed_count
        primary_status = status if event_rows else "unavailable"
    else:
        primary_name = request.objective
        primary_value = None
        primary_status = "unavailable"

    primary: dict[str, Any] = {
        "name": primary_name,
        "value": primary_value,
        "unit": "USD" if request.objective in {"cost_per_outcome", "net_value"} else "count",
        "status": primary_status,
        "spend_usd": spend,
        "qualifying_outcomes": (
            None if not event_rows or (pending_count and not settled) else confirmed_count
        ),
    }

    guardrail_rows = _latest_by(
        (
            row for row in secondary_reports
            if row.delivery_id in delivery_ids
            and row.metric == request.secondary_metric
            and row.reported_on <= cutoff
        ),
        ("delivery_id", "metric"),
    )
    guardrail_confirmed = [row for row in guardrail_rows if row.is_confirmed(cutoff)]
    guardrail_pending = [row for row in guardrail_rows if not row.is_confirmed(cutoff)]
    guardrail_status = _status(
        len(guardrail_confirmed), len(guardrail_pending), len(guardrail_rows)
    )
    numerator = sum(row.numerator or 0 for row in guardrail_confirmed)
    denominator = sum(row.denominator or 0 for row in guardrail_confirmed)
    guardrail_value = (
        100.0 * numerator / denominator
        if denominator and not guardrail_pending and guardrail_status == "confirmed"
        else None
    )
    if guardrail_rows and guardrail_status == "confirmed" and denominator == 0:
        guardrail_status = "unavailable"
    secondary = {
        "name": request.secondary_metric,
        "value": guardrail_value,
        "unit": "percent",
        "status": guardrail_status,
        "operator": request.secondary_operator,
        "limit": request.secondary_limit_pct,
        "numerator": None if guardrail_pending and not guardrail_confirmed else numerator,
        "denominator": None if guardrail_pending and not guardrail_confirmed else denominator,
        "meets_limit": _meets_limit(
            guardrail_value, guardrail_status, request.secondary_operator,
            request.secondary_limit_pct,
        ),
    }
    return {"primary": primary, "secondary": secondary}


def compute_placement_metrics(
    request: MarketingRequest,
    ad_id: str,
    scope_id: str,
    deliveries: Iterable[Delivery],
    outcomes: Iterable[OutcomeReport],
    secondary_reports: Iterable[SecondaryReport],
) -> dict[str, Any]:
    """Return the field-guide metric object for one ad and scope."""
    delivery_rows = [
        row for row in deliveries if row.ad_id == ad_id and row.scope_id == scope_id
    ]
    metrics = compute_metrics(request, delivery_rows, outcomes, secondary_reports)
    primary = metrics["primary"]
    secondary = metrics["secondary"]
    primary_name = request.objective
    primary_value = primary["value"]
    if isinstance(primary_value, (int, float)):
        primary_value = round(primary_value, 2)
    secondary_value = secondary["value"]
    if isinstance(secondary_value, (int, float)):
        secondary_value = round(secondary_value, 2)
    return {
        "ad_variant_id": ad_id,
        "scope": {"scope_id": scope_id},
        "primary": {
            "name": primary_name,
            "value": primary_value,
            "unit": primary["unit"],
            "status": primary["status"],
        },
        "secondary": {
            "name": secondary["name"],
            "value": secondary_value,
            "unit": secondary["unit"],
            "status": secondary["status"],
            "operator": secondary["operator"],
            "limit": secondary["limit"],
            "meets_limit": secondary["meets_limit"],
        },
    }


def evaluate_ab_test_arms(
    request: MarketingRequest,
    ab_tests: Iterable[ABTest],
    deliveries: Iterable[Delivery],
    outcomes: Iterable[OutcomeReport],
    secondary_reports: Iterable[SecondaryReport],
) -> list[dict[str, Any]]:
    """Evaluate each arm; pool only deliveries explicitly assigned to the same arm."""
    delivery_by_id = {row.delivery_id: row for row in deliveries}
    groups: dict[tuple[str, str], list[ABTest]] = defaultdict(list)
    for test in ab_tests:
        if test.reported_on <= request.as_of and test.delivery_id in delivery_by_id:
            groups[(test.comparison_id, test.arm_id)].append(test)

    output: list[dict[str, Any]] = []
    for (comparison_id, arm_id), rows in sorted(groups.items()):
        signatures = {(row.changed_element, row.held_fixed) for row in rows}
        supported_groups = [rows] if len(signatures) == 1 else [
            [row] for row in sorted(rows, key=lambda item: item.delivery_id)
        ]
        for arm_rows in supported_groups:
            arm_deliveries = [delivery_by_id[row.delivery_id] for row in arm_rows]
            metrics = compute_metrics(request, arm_deliveries, outcomes, secondary_reports)
            delivery_ids = sorted({row.delivery_id for row in arm_rows})
            output.append({
                "comparison_id": comparison_id,
                "arm_id": arm_id,
                "delivery_ids": delivery_ids,
                "pooling_supported": len(signatures) == 1,
                "spend_usd": sum(row.spend_usd for row in arm_deliveries),
                **metrics,
            })
    return output
