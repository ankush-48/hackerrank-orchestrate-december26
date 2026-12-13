"""Metric state, guardrail, serialization, and budget invariants."""

import json
from datetime import date

import pytest
from campaign_agent.budget import (
    AllocationProposal,
    allocate_budget,
    validate_allocation,
)
from campaign_agent.budget import test_feasibility as calculate_test_feasibility
from campaign_agent.metrics import compute_metrics, evaluate_ab_test_arms
from campaign_agent.models import (
    ABTest,
    Ad,
    AdLimit,
    Delivery,
    MarketingRequest,
    OutcomeReport,
    Scope,
    SecondaryReport,
)


def make_request(objective: str = "cost_per_outcome") -> MarketingRequest:
    return MarketingRequest(
        case_id="case_1", campaign_id="campaign_1", question="", as_of=date(2026, 6, 10),
        decision_deadline=date(2026, 6, 20), budget_usd=100, objective=objective,
        success_event="qualified_order", outcome_value_usd=20, incentive_cost_usd=2,
        secondary_metric="return_rate", secondary_operator="<=", secondary_limit_pct=10,
    )


def make_delivery(delivery_id: str = "d1", spend: float = 20) -> Delivery:
    return Delivery(
        delivery_id=delivery_id, scope_id="s1", delivery_date=date(2026, 6, 1),
        impressions=100, clicks=10, interactions=10, video_starts=None, spend_usd=spend,
        ad_id="a1", ad_source="campaign", campaign_id="campaign_1",
        request_campaign_id="campaign_1",
    )


def make_outcome(
    delivery_id: str = "d1", *, count: int | None = 2, settles_on: date | None = date(2026, 6, 5)
) -> OutcomeReport:
    return OutcomeReport(
        report_id=f"outcome-{delivery_id}", delivery_id=delivery_id, event="qualified_order",
        stage="outcome", count=count, reported_on=date(2026, 6, 5), settles_on=settles_on,
        measurement_definition=None,
    )


def make_secondary(
    delivery_id: str = "d1", *, numerator: int = 1, denominator: int = 20,
    settles_on: date | None = None, window_end: date = date(2026, 6, 5),
) -> SecondaryReport:
    return SecondaryReport(
        report_id=f"secondary-{delivery_id}", delivery_id=delivery_id, metric="return_rate",
        numerator=numerator, denominator=denominator, window_days=4,
        reported_on=date(2026, 6, 5), settles_on=settles_on, review_window_ends_on=window_end,
    )


def test_confirmed_primary_and_guardrail_values_and_pass() -> None:
    result = compute_metrics(
        make_request(), [make_delivery()], [make_outcome()], [make_secondary()]
    )
    assert result["primary"]["value"] == 10
    assert result["primary"]["qualifying_outcomes"] == 2
    assert result["primary"]["status"] == "confirmed"
    assert result["secondary"]["value"] == 5
    assert result["secondary"]["meets_limit"] is True


def test_pending_counts_serialize_as_null_and_limit_is_null() -> None:
    pending_outcome = make_outcome(settles_on=date(2026, 6, 15))
    pending_secondary = make_secondary(window_end=date(2026, 6, 15))
    result = compute_metrics(
        make_request(), [make_delivery()], [pending_outcome], [pending_secondary]
    )
    assert result["primary"]["status"] == "pending"
    assert result["primary"]["qualifying_outcomes"] is None
    assert result["secondary"]["status"] == "pending"
    assert result["secondary"]["numerator"] is None
    assert result["secondary"]["meets_limit"] is None
    encoded = json.dumps(result)
    assert '"qualifying_outcomes": null' in encoded
    assert '"numerator": null' in encoded


def test_partial_window_keeps_confirmed_count_but_not_guardrail_decision() -> None:
    second_delivery = make_delivery("d2", 10)
    result = compute_metrics(
        make_request(),
        [make_delivery(), second_delivery],
        [make_outcome(), make_outcome("d2", settles_on=date(2026, 6, 15))],
        [make_secondary(), make_secondary("d2", window_end=date(2026, 6, 15))],
    )
    assert result["primary"]["status"] == "partial_window"
    assert result["primary"]["qualifying_outcomes"] == 2
    assert result["secondary"]["status"] == "partial_window"
    assert result["secondary"]["value"] is None
    assert result["secondary"]["meets_limit"] is None


def test_confirmed_zero_is_numeric_zero_and_zero_denominator_is_unavailable() -> None:
    result = compute_metrics(
        make_request("max_confirmed_outcomes"),
        [make_delivery()],
        [make_outcome(count=0)],
        [make_secondary(denominator=0, numerator=0)],
    )
    assert result["primary"]["qualifying_outcomes"] == 0
    assert result["primary"]["value"] == 0
    assert result["secondary"]["status"] == "unavailable"
    assert result["secondary"]["value"] is None
    assert '"qualifying_outcomes": 0' in json.dumps(result)


def test_guardrail_fail_and_missing_report_are_false_and_null() -> None:
    failed = compute_metrics(
        make_request(), [make_delivery()], [make_outcome()],
        [make_secondary(numerator=4, denominator=20)],
    )
    missing = compute_metrics(make_request(), [make_delivery()], [make_outcome()], [])
    assert failed["secondary"]["meets_limit"] is False
    assert missing["secondary"]["status"] == "unavailable"
    assert missing["secondary"]["meets_limit"] is None


def test_net_value_subtracts_incentive_and_delivery_spend() -> None:
    result = compute_metrics(
        make_request("net_value"), [make_delivery(spend=20)], [make_outcome()], [make_secondary()]
    )
    assert result["primary"]["value"] == 16


def test_ab_arm_pools_only_deliveries_assigned_to_that_arm() -> None:
    tests = [
        ABTest(
            "comparison", "arm-a", "d1", None, "opening", "audience and offer",
            date(2026, 6, 5),
        ),
        ABTest(
            "comparison", "arm-a", "d2", None, "opening", "audience and offer",
            date(2026, 6, 5),
        ),
    ]
    result = evaluate_ab_test_arms(
        make_request(),
        tests,
        [make_delivery(), make_delivery("d2", spend=10)],
        [make_outcome(), make_outcome("d2")],
        [make_secondary(), make_secondary("d2")],
    )
    assert len(result) == 1
    assert result[0]["delivery_ids"] == ["d1", "d2"]
    assert result[0]["spend_usd"] == 30
    assert result[0]["primary"]["qualifying_outcomes"] == 4


def test_allocation_enforces_eligibility_source_scope_and_ad_caps() -> None:
    request = make_request()
    eligible = Scope("s1", "case_1", "US", "East", "audience", "platform", "feed",
                     "mobile", None, "en", "18+", True, 50)
    ineligible = Scope("s2", "case_1", "US", "West", "audience", "platform", "feed",
                       "mobile", None, "en", "18+", False, 50)
    client_ad = Ad("a1", "campaign_1", None, None, None, "campaign", "brand")
    peer_ad = Ad("peer", "campaign_1", None, None, None, "peer", "peer")
    limit = AdLimit("limit", "s1", "a1", 30, 4, date(2026, 6, 1), date(2026, 6, 1), None)
    proposal = AllocationProposal("a1", "s1", 30, projected_outcomes=4)
    validate_allocation(
        proposal, [eligible], [client_ad], [limit], as_of=request.as_of,
        campaign_id=request.campaign_id,
    )
    with pytest.raises(ValueError, match="[Ss]cope"):
        validate_allocation(
            AllocationProposal("a1", "s2", 10), [ineligible], [client_ad], [],
            as_of=request.as_of, campaign_id=request.campaign_id,
        )
    with pytest.raises(ValueError, match="peer"):
        validate_allocation(
            AllocationProposal("peer", "s1", 10), [eligible], [peer_ad], [],
            as_of=request.as_of, campaign_id=request.campaign_id,
        )
    with pytest.raises(ValueError, match="ad-specific"):
        validate_allocation(
            AllocationProposal("a1", "s1", 31), [eligible], [client_ad], [limit],
            as_of=request.as_of, campaign_id=request.campaign_id,
        )
    with pytest.raises(ValueError, match="capacity"):
        validate_allocation(
            AllocationProposal("a1", "s1", 20, projected_outcomes=5), [eligible],
            [client_ad], [limit], as_of=request.as_of, campaign_id=request.campaign_id,
        )


def test_confirmed_guardrail_failure_and_other_campaign_are_rejected() -> None:
    request = make_request()
    scope = Scope("s1", "case_1", "US", "East", None, None, None, None, None, None, None, True, 80)
    wrong_campaign = Ad("a1", "another_campaign", None, None, None, "campaign", "brand")
    with pytest.raises(ValueError, match="peer"):
        allocate_budget(
            request, [AllocationProposal("a1", "s1", 10)], [scope], [wrong_campaign], []
        )
    ad = Ad("a1", "campaign_1", None, None, None, "campaign", "brand")
    with pytest.raises(ValueError, match="secondary"):
        allocate_budget(
            request, [AllocationProposal("a1", "s1", 10)], [scope], [ad], [],
            secondary_results={("a1", "s1"): False},
        )


def test_rollout_and_test_costs_are_separate_and_deadline_is_conditional() -> None:
    request = make_request()
    scope = Scope("s1", "case_1", "US", "East", None, None, None, None, None, None, None, True, 80)
    ad = Ad("a1", "campaign_1", None, None, None, "campaign", "brand")
    rollout = allocate_budget(
        request, [AllocationProposal("a1", "s1", 40)], [scope], [ad], []
    )
    feasibility = calculate_test_feasibility(request, rollout, [20, 25], one_time_fees_usd=5)
    assert rollout.unallocated_budget_usd == 60
    assert feasibility["estimated_cost_usd"] == 50
    assert feasibility["available_for_test_usd"] == 60
    assert feasibility["fits_budget"] is True
    assert "fits_deadline" not in feasibility
    dated = calculate_test_feasibility(
        request, rollout, [40, 30], test_deadline=date(2026, 6, 18),
        expected_result_date=date(2026, 6, 19),
    )
    assert dated["fits_budget"] is False
    assert dated["fits_deadline"] is False
