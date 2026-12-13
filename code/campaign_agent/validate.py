"""Strict CSV/output-contract validation and serialization helpers."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from campaign_agent.comparisons import has_explicit_test_price, has_test_deadline
from campaign_agent.loaders import case_id_sort_key

HEADER = [
    "case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
    "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale",
]
JSON_COLUMNS = [HEADER[index] for index in (1, 3, 4, 5, 6)]
STATUSES = {"confirmed", "pending", "unavailable", "partial_window", "projected"}


def compact_json(value: Any) -> str:
    if not isinstance(value, list) or any(not isinstance(item, dict) for item in value):
        raise ValueError("Every JSON output field must be an array of objects")
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def validate_output(
    output_path: str | Path,
    requests: list[Any],
    *,
    source_ids_by_case: dict[str, set[str]] | None = None,
) -> list[dict[str, str]]:
    """Check row/header, JSON invariants, budget reconciliation, and citations."""
    path = Path(output_path)
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf") or b"\r\n" in raw or b"\r" in raw:
        raise ValueError("Output CSV must be UTF-8 without BOM and use LF line endings")
    raw.decode("utf-8", errors="strict")
    with path.open("r", encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != HEADER:
            raise ValueError("Output CSV header does not match the required contract")
        rows = list(reader)
    expected = [
        request.case_id
        for request in sorted(requests, key=lambda item: case_id_sort_key(item.case_id))
    ]
    if [row["case_id"] for row in rows] != expected:
        raise ValueError("Output case_id coverage/order differs from input requests")
    requests_by_id = {request.case_id: request for request in requests}
    for row in rows:
        parsed = {}
        for column in JSON_COLUMNS:
            value = json.loads(row[column])
            if not isinstance(value, list) or any(not isinstance(item, dict) for item in value):
                raise ValueError(f"{row['case_id']}:{column} must be an array of objects")
            if compact_json(value) != row[column]:
                raise ValueError(f"{row['case_id']}:{column} must be compact single-line JSON")
            parsed[column] = value
        request = requests_by_id[row["case_id"]]
        allocation_total = 0.0
        for allocation in parsed["allocations_json"]:
            amount = allocation.get("allocation_usd")
            if not isinstance(amount, (int, float)) or amount < 0:
                raise ValueError(f"{row['case_id']} has an invalid allocation amount")
            allocation_total += amount
        unallocated = float(row["unallocated_budget_usd"])
        if abs(allocation_total + unallocated - request.budget_usd) > 0.011:
            raise ValueError(f"{row['case_id']} budget does not reconcile")
        for metric in parsed["decision_metrics_json"]:
            for metric_name in ("primary", "secondary"):
                datum = metric.get(metric_name)
                if datum and datum.get("status") not in STATUSES:
                    raise ValueError(f"{row['case_id']} has an invalid metric status")
            guardrail = metric.get("secondary", {})
            if guardrail.get("meets_limit") not in (True, False, None):
                raise ValueError(f"{row['case_id']} has invalid meets_limit")
            if guardrail.get("status") != "confirmed" and guardrail.get("meets_limit") is not None:
                raise ValueError(f"{row['case_id']} nonconfirmed guardrail must use null")
        for comparison in parsed["comparisons_json"]:
            status = comparison.get("status")
            if status not in {"analyzed", "proposed"}:
                raise ValueError(f"{row['case_id']} has an invalid comparison status")
            if status != "proposed":
                continue
            if comparison.get("comparison_id") is not None:
                raise ValueError(f"{row['case_id']} proposed test must have null comparison_id")
            for field in ("arms", "varied", "held_fixed"):
                value = comparison.get(field)
                if not isinstance(value, list) or not value or not all(
                    isinstance(item, str) and item.strip() for item in value
                ):
                    raise ValueError(f"{row['case_id']} proposed test has invalid {field}")
            if len(comparison["arms"]) < 2 or not isinstance(
                comparison.get("decision_rule"), str
            ) or not comparison["decision_rule"].strip():
                raise ValueError(f"{row['case_id']} proposed test is missing its design or rule")
            feasibility_fields = {
                "estimated_cost_usd", "available_for_test_usd", "fits_budget",
            }
            present = feasibility_fields.intersection(comparison)
            if has_explicit_test_price(request.question) and present != feasibility_fields:
                raise ValueError(f"{row['case_id']} priced test is missing feasibility fields")
            if present and present != feasibility_fields:
                raise ValueError(f"{row['case_id']} test feasibility fields are incomplete")
            if present:
                estimated = comparison["estimated_cost_usd"]
                available = comparison["available_for_test_usd"]
                fits = comparison["fits_budget"]
                if not isinstance(estimated, (int, float)) or estimated < 0:
                    raise ValueError(f"{row['case_id']} has invalid test cost")
                if not isinstance(available, (int, float)) or abs(available - unallocated) > 0.011:
                    raise ValueError(
                        f"{row['case_id']} test availability differs from rollout balance"
                    )
                if not isinstance(fits, bool) or fits != (estimated <= available):
                    raise ValueError(f"{row['case_id']} has invalid test budget feasibility")
            if has_test_deadline(request.question) != ("fits_deadline" in comparison):
                raise ValueError(f"{row['case_id']} test deadline field does not match request")
            if "fits_deadline" in comparison and not isinstance(comparison["fits_deadline"], bool):
                raise ValueError(f"{row['case_id']} has invalid test deadline feasibility")
        known = source_ids_by_case.get(row["case_id"]) if source_ids_by_case else None
        if known is not None:
            for citation in parsed["evidence_refs_json"]:
                if citation.get("source_id") not in known:
                    raise ValueError(f"{row['case_id']} cites unknown source_id")
        if not row["rationale"].strip():
            raise ValueError(f"{row['case_id']} rationale is empty")
    return rows


def write_output(output_path: str | Path, rows: list[dict[str, Any]]) -> None:
    """Write exact header, compact JSON, and UTF-8/LF."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({
                **row, **{column: compact_json(row[column]) for column in JSON_COLUMNS},
            })
