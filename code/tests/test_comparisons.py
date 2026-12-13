from datetime import date

from campaign_agent.budget import BudgetResult
from campaign_agent.comparisons import (
    attach_proposed_comparisons,
    has_explicit_test_price,
    has_test_deadline,
    requests_proposed_test,
)
from campaign_agent.models import MarketingRequest


def make_request(question: str) -> MarketingRequest:
    return MarketingRequest(
        case_id="case_test", campaign_id="campaign_test", question=question,
        as_of=date(2026, 6, 10), decision_deadline=date(2026, 6, 30), budget_usd=100,
        objective="cost_per_outcome", success_event="qualified_event",
        outcome_value_usd=None, incentive_cost_usd=None, secondary_metric="failure_rate",
        secondary_operator="<=", secondary_limit_pct=8,
    )


def make_idea() -> dict:
    return {
        "arms": ["Current message", "Message with the proposed change"],
        "varied": ["The requested message change"],
        "held_fixed": ["audience", "placement", "offer"],
        "decision_rule": "Switch only if outcomes improve and the guardrail passes.",
    }


def test_requested_follow_up_is_appended_after_completed_comparison():
    request = make_request("Analyze the finished test and propose a follow-up test.")
    analyzed = {"status": "analyzed", "comparison_id": "comparison_fixture"}
    result = attach_proposed_comparisons(
        [analyzed], [make_idea()], request=request, rules={},
        rollout=BudgetResult((), 60), fallback_ad_id="ad_fixture",
    )
    assert [item["status"] for item in result] == ["analyzed", "proposed"]
    assert result[1]["comparison_id"] is None
    assert result[1]["arms"] == make_idea()["arms"]
    assert "estimated_cost_usd" not in result[1]
    assert "fits_deadline" not in result[1]


def test_missing_planner_idea_gets_deterministic_proposed_design():
    request = make_request("Sketch a future controlled test for the winning placement.")
    result = attach_proposed_comparisons(
        [], [], request=request, rules={}, rollout=BudgetResult((), 40),
        fallback_ad_id="ad_fixture",
    )
    assert len(result) == 1
    assert result[0]["status"] == "proposed"
    assert result[0]["comparison_id"] is None
    assert len(result[0]["arms"]) == 2
    assert "estimated_cost_usd" not in result[0]
    assert "available_for_test_usd" not in result[0]
    assert "fits_budget" not in result[0]


def test_priced_arms_get_deterministic_feasibility_fields():
    request = make_request("Draft a controlled test at $25 of media for each arm.")
    affordable = attach_proposed_comparisons(
        [], [make_idea()], request=request, rules={}, rollout=BudgetResult((), 60),
        fallback_ad_id="ad_fixture",
    )[0]
    not_affordable = attach_proposed_comparisons(
        [], [make_idea()], request=request, rules={}, rollout=BudgetResult((), 30),
        fallback_ad_id="ad_fixture",
    )[0]
    assert affordable["estimated_cost_usd"] == 50
    assert affordable["available_for_test_usd"] == 60
    assert affordable["fits_budget"] is True
    assert not_affordable["available_for_test_usd"] == 30
    assert not_affordable["fits_budget"] is False


def test_test_budget_is_separate_from_rollout_balance_and_deadline_is_explicit():
    request = make_request(
        "Propose a test with $25 media for each arm; the overall decision deadline is June 30."
    )
    result = attach_proposed_comparisons(
        [], [make_idea()], request=request, rules={}, rollout=BudgetResult((), 30),
        fallback_ad_id="ad_fixture",
    )[0]
    assert result["available_for_test_usd"] == 30
    assert "fits_deadline" not in result
    assert not has_test_deadline(request.question)


def test_proposal_intent_and_price_detection_do_not_trigger_on_completed_test_only():
    assert requests_proposed_test("Use the completed comparison to decide the booking.") is False
    assert requests_proposed_test("Write a testable sentence for the next experiment.") is True
    assert has_explicit_test_price("Reserve $25 of media for each arm.") is True
    assert has_explicit_test_price("The test has a $25-per-arm minimum.") is True
    assert has_explicit_test_price("Use the remaining $40 rollout budget.") is False


def test_explicit_test_result_deadline_is_detected():
    question = "Design an experiment and report results by 2026-07-01."
    assert has_test_deadline(question)
