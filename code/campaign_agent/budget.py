"""Eligibility checks, rollout allocations, and separate test feasibility math."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date
from typing import Any

from campaign_agent.models import Ad, AdLimit, MarketingRequest, Scope


@dataclass(frozen=True, slots=True)
class AllocationProposal:
    ad_id: str
    scope_id: str
    amount_usd: float
    projected_outcomes: int | None = None


@dataclass(frozen=True, slots=True)
class BudgetResult:
    allocations: tuple[AllocationProposal, ...]
    unallocated_budget_usd: float


def _limit_for(
    scope_id: str, ad_id: str, limits: Iterable[AdLimit], as_of: date
) -> AdLimit | None:
    matching = [
        limit for limit in limits
        if limit.scope_id == scope_id and limit.ad_id == ad_id
        and limit.effective_on <= as_of and limit.reported_on <= as_of
    ]
    if not matching:
        return None
    return max(matching, key=lambda limit: (limit.effective_on, limit.reported_on))


def validate_allocation(
    proposal: AllocationProposal,
    scopes: Iterable[Scope],
    ads: Iterable[Ad],
    limits: Iterable[AdLimit],
    *,
    as_of: date,
    campaign_id: str,
    secondary_meets_limit: bool | None = None,
) -> None:
    """Raise ValueError if a single proposed placement violates a known guardrail."""
    scope = next((item for item in scopes if item.scope_id == proposal.scope_id), None)
    if scope is None or not scope.eligible:
        raise ValueError(f"Scope is missing or ineligible: {proposal.scope_id}")
    ad = next((item for item in ads if item.ad_id == proposal.ad_id), None)
    if ad is None or not ad.is_client_campaign or ad.campaign_id != campaign_id:
        raise ValueError(f"Ad is missing or is a peer/competitor: {proposal.ad_id}")
    if proposal.amount_usd <= 0:
        raise ValueError("Allocation amount must be positive")
    if scope.max_spend_usd is not None and proposal.amount_usd > scope.max_spend_usd:
        raise ValueError("Allocation exceeds the scope spend cap")
    limit = _limit_for(proposal.scope_id, proposal.ad_id, limits, as_of)
    if limit is not None:
        if limit.max_spend_usd is not None and proposal.amount_usd > limit.max_spend_usd:
            raise ValueError("Allocation exceeds the ad-specific spend cap")
        if (
            limit.remaining_capacity is not None
            and proposal.projected_outcomes is not None
            and proposal.projected_outcomes > limit.remaining_capacity
        ):
            raise ValueError("Projected qualifying outcomes exceed remaining ad capacity")
    if secondary_meets_limit is False:
        raise ValueError("Confirmed secondary metric fails the request limit")


def allocate_budget(
    request: MarketingRequest,
    proposals: Iterable[AllocationProposal],
    scopes: Iterable[Scope],
    ads: Iterable[Ad],
    limits: Iterable[AdLimit],
    *,
    secondary_results: dict[tuple[str, str], bool | None] | None = None,
) -> BudgetResult:
    """Validate all rollout proposals and compute unallocated budget from rollout only."""
    proposals = tuple(proposals)
    scopes = tuple(scopes)
    ads = tuple(ads)
    limits = tuple(limits)
    secondary_results = secondary_results or {}
    total = 0.0
    grouped: dict[tuple[str, str], list[AllocationProposal]] = defaultdict(list)
    for proposal in proposals:
        grouped[(proposal.ad_id, proposal.scope_id)].append(proposal)
        total += proposal.amount_usd
    for (ad_id, scope_id), items in grouped.items():
        combined = AllocationProposal(
            ad_id=ad_id,
            scope_id=scope_id,
            amount_usd=sum(item.amount_usd for item in items),
            projected_outcomes=(
                sum(item.projected_outcomes or 0 for item in items)
                if any(item.projected_outcomes is not None for item in items)
                else None
            ),
        )
        validate_allocation(
            combined, scopes, ads, limits, as_of=request.as_of,
            campaign_id=request.campaign_id,
            secondary_meets_limit=secondary_results.get((ad_id, scope_id)),
        )
    if total > request.budget_usd:
        raise ValueError("Rollout allocations exceed the request budget")
    return BudgetResult(
        allocations=proposals,
        unallocated_budget_usd=round(request.budget_usd - total, 2),
    )


def test_feasibility(
    request: MarketingRequest,
    rollout: BudgetResult,
    arm_costs_usd: Iterable[float],
    *,
    one_time_fees_usd: float = 0.0,
    test_deadline: date | None = None,
    expected_result_date: date | None = None,
) -> dict[str, Any]:
    """Estimate test cost separately; only include deadline feasibility when specified."""
    costs = tuple(arm_costs_usd)
    if not costs or any(cost < 0 for cost in costs) or one_time_fees_usd < 0:
        raise ValueError("Provide nonnegative arm costs and fees for at least one test arm")
    estimated = round(sum(costs) + one_time_fees_usd, 2)
    result: dict[str, Any] = {
        "estimated_cost_usd": estimated,
        "available_for_test_usd": rollout.unallocated_budget_usd,
        "fits_budget": estimated <= rollout.unallocated_budget_usd,
        "arm_costs_usd": list(costs),
        "one_time_fees_usd": one_time_fees_usd,
    }
    if test_deadline is not None:
        result["fits_deadline"] = (
            expected_result_date is not None and expected_result_date <= test_deadline
        )
    return result
