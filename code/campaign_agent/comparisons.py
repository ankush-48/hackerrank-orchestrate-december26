"""Build proposed test comparisons from request intent and explicit test terms."""

from __future__ import annotations

import re
from datetime import date, timedelta
from typing import Any

from campaign_agent.budget import BudgetResult, test_feasibility
from campaign_agent.models import MarketingRequest

_PROPOSAL_INTENT = re.compile(
    r"\b(?:propose|draft|design|sketch|write|plan)\b"
    r"(?:(?![.!?]).){0,120}\b(?:test|experiment|testable|variant)\b|"
    r"\bfollow[- ]up\b(?:(?![.!?]).){0,120}\b(?:test|experiment|isolate|compare)\b|"
    r"\b(?:future|next)\s+(?:controlled\s+)?(?:A/B\s+)?(?:test|experiment)\b",
    re.IGNORECASE,
)
_MONEY = r"\$\s*(\d+(?:\.\d{1,2})?)"
_PRICE_PER_ARM = re.compile(
    _MONEY + r"(?:(?![.!?]).){0,50}\b(?:per[- ]arm|each arm|for each arm)\b|"
    r"\b(?:per[- ]arm|each arm|for each arm)\b(?:(?![.!?]).){0,35}" + _MONEY,
    re.IGNORECASE,
)
_ONE_TIME_FEE = re.compile(
    r"\b(?:one[- ]time|setup|production) fee\b(?:(?![.!?]).){0,30}" + _MONEY
    + r"|" + _MONEY + r"(?:(?![.!?]).){0,30}\b(?:one[- ]time|setup|production) fee\b",
    re.IGNORECASE,
)
_TEST_PRICE_CONTEXT = re.compile(
    r"\b(?:test|experiment|arms?)\b(?:(?![.!?]).){0,65}" + _MONEY
    + r"|" + _MONEY + r"(?:(?![.!?]).){0,65}\b(?:test|experiment|arms?)\b",
    re.IGNORECASE,
)
_DATE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")
_TEST_DEADLINE = re.compile(
    r"\b(?:test|experiment|result|results)\b(?:(?![.!?]).){0,50}"
    r"\b(?:by|before|no later than)\b(?:(?![.!?]).){0,20}(20\d{2}-\d{2}-\d{2})\b|"
    r"\b(?:by|before|no later than)\b(?:(?![.!?]).){0,20}(20\d{2}-\d{2}-\d{2})"
    r"(?:(?![.!?]).){0,30}\b(?:test|experiment|result|results)\b",
    re.IGNORECASE,
)


def requests_proposed_test(question: str) -> bool:
    """Detect a requested future test, excluding questions that mention only completed tests."""
    return bool(_PROPOSAL_INTENT.search(question))


def has_explicit_test_price(question: str) -> bool:
    """Return true when a price is explicitly tied to a proposed test or its arms."""
    return bool(_PRICE_PER_ARM.search(question) or _ONE_TIME_FEE.search(question)
                or _TEST_PRICE_CONTEXT.search(question))


def has_test_deadline(question: str, rules: dict[str, Any] | None = None) -> bool:
    """A general decision deadline is not a test-result deadline."""
    terms = (rules or {}).get("test_terms", {})
    if terms.get("deadline"):
        return True
    return bool(_TEST_DEADLINE.search(question))


def _arm_prices(question: str, rules: dict[str, Any], arm_count: int) -> list[float]:
    terms = rules.get("test_terms", {})
    raw_prices = terms.get("arm_prices_usd", [])
    if not has_explicit_test_price(question):
        return []
    prices = [float(value) for value in raw_prices if isinstance(value, (int, float))]
    if not prices:
        match = _PRICE_PER_ARM.search(question)
        if match:
            amount = float(match.group(1) or match.group(2))
            prices = [amount] * max(2, arm_count)
    elif len(prices) == 1 and arm_count >= 2 and _PRICE_PER_ARM.search(question):
        prices = prices * arm_count
    if len(prices) != arm_count:
        return []
    return prices


def _deadline(rules: dict[str, Any], question: str) -> date | None:
    value = rules.get("test_terms", {}).get("deadline")
    if isinstance(value, str):
        match = _DATE.search(value)
        if match:
            try:
                return date.fromisoformat(match.group(1))
            except ValueError:
                pass
    match = _TEST_DEADLINE.search(question)
    if not match:
        return None
    try:
        return date.fromisoformat(match.group(1) or match.group(2))
    except ValueError:
        return None


def _expected_result_date(request: MarketingRequest, rules: dict[str, Any]) -> date | None:
    timing = rules.get("test_terms", {}).get("timing")
    if not isinstance(timing, str):
        return None
    match = re.search(r"\b(\d+)\s*(day|week)s?\b", timing, re.IGNORECASE)
    if not match:
        return None
    days = int(match.group(1)) * (7 if match.group(2).casefold() == "week" else 1)
    return request.as_of + timedelta(days=days)


def _fallback_test_idea(request: MarketingRequest, ad_id: str | None) -> dict[str, Any]:
    ad_label = f"ad variant {ad_id}" if ad_id else "current ad"
    return {
        "arms": [f"Current {ad_label}", f"{ad_label} with the requested change"],
        "varied": ["The requested test change"],
        "held_fixed": ["Audience", "placement", "offer", "budget per arm"],
        "decision_rule": (
            f"Adopt the variant only if {request.objective} improves and "
            f"{request.secondary_metric} meets {request.secondary_operator} "
            f"{request.secondary_limit_pct:g}% after both arms are confirmed."
        ),
    }


def attach_proposed_comparisons(
    completed: list[dict[str, Any]],
    test_ideas: Any,
    *,
    request: MarketingRequest,
    rules: dict[str, Any],
    rollout: BudgetResult,
    fallback_ad_id: str | None,
) -> list[dict[str, Any]]:
    """Append validated proposals while keeping test costs separate from rollout spend."""
    if not requests_proposed_test(request.question):
        return completed
    ideas = [item for item in test_ideas if isinstance(item, dict)] \
        if isinstance(test_ideas, list) else []
    if not ideas:
        ideas = [_fallback_test_idea(request, fallback_ad_id)]

    proposed: list[dict[str, Any]] = []
    for idea in ideas:
        arms = idea.get("arms")
        if not isinstance(arms, list) or len(arms) < 2:
            idea = _fallback_test_idea(request, fallback_ad_id)
            arms = idea["arms"]
        arms = [str(item) for item in arms]
        varied = idea.get("varied")
        held_fixed = idea.get("held_fixed")
        varied = [str(item) for item in varied] if isinstance(varied, list) and varied else [
            "The requested test change"
        ]
        held_fixed = [str(item) for item in held_fixed] if isinstance(held_fixed, list) else []
        decision_rule = idea.get("decision_rule")
        if not isinstance(decision_rule, str) or not decision_rule.strip():
            decision_rule = _fallback_test_idea(request, fallback_ad_id)["decision_rule"]
        item: dict[str, Any] = {
            "status": "proposed",
            "comparison_id": None,
            "arms": arms,
            "varied": varied,
            "held_fixed": held_fixed,
            "decision_rule": decision_rule,
        }
        prices = _arm_prices(request.question, rules, len(arms))
        if prices:
            fees = float(rules.get("test_terms", {}).get("one_time_fees_usd", 0) or 0)
            deadline = _deadline(rules, request.question)
            feasibility = test_feasibility(
                request,
                rollout,
                prices,
                one_time_fees_usd=fees,
                test_deadline=deadline,
                expected_result_date=_expected_result_date(request, rules),
            )
            item.update({
                "estimated_cost_usd": feasibility["estimated_cost_usd"],
                "available_for_test_usd": feasibility["available_for_test_usd"],
                "fits_budget": feasibility["fits_budget"],
            })
            if deadline is not None:
                item["fits_deadline"] = feasibility["fits_deadline"]
        proposed.append(item)
    return [*completed, *proposed]
