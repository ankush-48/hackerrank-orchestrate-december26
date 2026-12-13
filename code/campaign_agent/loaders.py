"""Deterministic loading for marketing request CSV files."""

from __future__ import annotations

import csv
import re
from datetime import date
from pathlib import Path

from campaign_agent.models import MarketingRequest

_CASE_SUFFIX = re.compile(r"_(\d+)$")


def case_id_sort_key(case_id: str) -> tuple[int, str]:
    """Sort case IDs by their integer suffix, then lexically for stable ties."""
    match = _CASE_SUFFIX.search(case_id)
    if match is None:
        raise ValueError(f"case_id has no integer suffix: {case_id!r}")
    return int(match.group(1)), case_id


def _optional_float(value: str | None, field_name: str) -> float | None:
    if value is None or not value.strip():
        return None
    try:
        return float(value)
    except ValueError as exc:
        raise ValueError(f"Invalid numeric value for {field_name}: {value!r}") from exc


def _optional_date(value: str | None, field_name: str) -> date | None:
    if value is None or not value.strip():
        return None
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"Invalid date for {field_name}: {value!r}") from exc


def load_requests(path: str | Path) -> list[MarketingRequest]:
    """Load requests and return them in natural numeric case order."""
    request_path = Path(path)
    with request_path.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        required = {
            "case_id", "campaign_id", "question", "as_of", "decision_deadline", "budget_usd",
            "objective", "success_event", "outcome_value_usd", "incentive_cost_usd",
            "secondary_metric", "secondary_operator", "secondary_limit_pct",
        }
        missing = required - set(rows.fieldnames or ())
        if missing:
            raise ValueError(f"{request_path} is missing columns: {', '.join(sorted(missing))}")
        requests = [
            MarketingRequest(
                case_id=row["case_id"],
                campaign_id=row["campaign_id"],
                question=row["question"],
                as_of=date.fromisoformat(row["as_of"]),
                decision_deadline=_optional_date(row["decision_deadline"], "decision_deadline"),
                budget_usd=float(row["budget_usd"]),
                objective=row["objective"],
                success_event=row["success_event"],
                outcome_value_usd=_optional_float(row["outcome_value_usd"], "outcome_value_usd"),
                incentive_cost_usd=_optional_float(row["incentive_cost_usd"], "incentive_cost_usd"),
                secondary_metric=row["secondary_metric"],
                secondary_operator=row["secondary_operator"],
                secondary_limit_pct=float(row["secondary_limit_pct"]),
            )
            for row in rows
        ]
    return sorted(requests, key=lambda request: case_id_sort_key(request.case_id))


def load_marketing_requests(dataset_dir: str | Path) -> list[MarketingRequest]:
    """Load the complete scored request set."""
    return load_requests(Path(dataset_dir) / "marketing_requests.csv")


def load_sample_marketing_requests(dataset_dir: str | Path) -> list[MarketingRequest]:
    """Load the sample request set used for development and evaluation."""
    return load_requests(Path(dataset_dir) / "sample_marketing_requests.csv")
