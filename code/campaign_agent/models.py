"""Typed domain records used by the campaign agent."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import Any


@dataclass(frozen=True, slots=True)
class MarketingRequest:
    case_id: str
    campaign_id: str
    question: str
    as_of: date
    decision_deadline: date | None
    budget_usd: float
    objective: str
    success_event: str
    outcome_value_usd: float | None
    incentive_cost_usd: float | None
    secondary_metric: str
    secondary_operator: str
    secondary_limit_pct: float


@dataclass(frozen=True, slots=True)
class CampaignBrief:
    campaign_id: str
    client_name: str
    title: str
    goal: str
    target_audience: str
    primary_metric: str
    qualifying_outcome: str
    total_budget_usd: float | None
    testing_allowance_usd: float | None
    deadline: str | None
    secondary_constraints: tuple[str, ...] = ()
    source_path: str = ""


@dataclass(frozen=True, slots=True)
class Scope:
    scope_id: str
    case_id: str
    country: str | None
    region: str | None
    audience: str | None
    platform: str | None
    channel: str | None
    device: str | None
    os: str | None
    language: str | None
    age_band: str | None
    eligible: bool
    max_spend_usd: float | None


@dataclass(frozen=True, slots=True)
class Ad:
    ad_id: str
    campaign_id: str
    ad_copy: str | None
    cta: str | None
    media_path: str | None
    ad_source: str
    brand: str | None

    @property
    def is_client_campaign(self) -> bool:
        return self.ad_source.casefold() == "campaign"


@dataclass(frozen=True, slots=True)
class AdLimit:
    limit_id: str
    scope_id: str
    ad_id: str
    max_spend_usd: float | None
    remaining_capacity: int | None
    effective_on: date
    reported_on: date
    reason: str | None


@dataclass(frozen=True, slots=True)
class Delivery:
    delivery_id: str
    scope_id: str
    delivery_date: date
    impressions: int | None
    clicks: int | None
    interactions: int | None
    video_starts: int | None
    spend_usd: float
    ad_id: str
    ad_source: str | None
    campaign_id: str | None
    request_campaign_id: str

    @property
    def is_client_campaign(self) -> bool:
        return (self.ad_source or "").casefold() == "campaign"

    @property
    def is_request_campaign(self) -> bool:
        return self.is_client_campaign and self.campaign_id == self.request_campaign_id

    @property
    def is_peer_benchmark(self) -> bool:
        return (self.ad_source or "").casefold() == "peer"


@dataclass(frozen=True, slots=True)
class OutcomeReport:
    report_id: str
    delivery_id: str
    event: str
    stage: str
    count: int | None
    reported_on: date
    settles_on: date | None
    measurement_definition: str | None

    def is_confirmed(self, as_of: date) -> bool:
        return self.reported_on <= as_of and (self.settles_on is None or self.settles_on <= as_of)


@dataclass(frozen=True, slots=True)
class SecondaryReport:
    report_id: str
    delivery_id: str
    metric: str
    numerator: int | None
    denominator: int | None
    window_days: int | None
    reported_on: date
    settles_on: date | None
    review_window_ends_on: date

    def is_confirmed(self, as_of: date) -> bool:
        return (
            self.reported_on <= as_of
            and self.review_window_ends_on <= as_of
            and (self.settles_on is None or self.settles_on <= as_of)
        )


@dataclass(frozen=True, slots=True)
class ABTest:
    comparison_id: str
    arm_id: str
    delivery_id: str
    assignment_method: str | None
    changed_element: str | None
    held_fixed: str | None
    reported_on: date


@dataclass(frozen=True, slots=True)
class VideoSegment:
    segment_report_id: str
    delivery_id: str
    segment_start_ms: int
    segment_end_ms: int
    playbacks_at_start: int | None
    playbacks_at_end: int | None
    cta_clicks: int | None
    reported_on: date


@dataclass(frozen=True, slots=True)
class OutputRow:
    case_id: str
    allocations_json: list[dict[str, Any]] = field(default_factory=list)
    unallocated_budget_usd: float = 0.0
    decision_metrics_json: list[dict[str, Any]] = field(default_factory=list)
    creative_recommendations_json: list[dict[str, Any]] = field(default_factory=list)
    comparisons_json: list[dict[str, Any]] = field(default_factory=list)
    evidence_refs_json: list[dict[str, Any]] = field(default_factory=list)
    rationale: str = ""
