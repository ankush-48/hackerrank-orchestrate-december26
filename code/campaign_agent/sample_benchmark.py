"""Compare generated sample plans to the worked sample output."""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Any

from campaign_agent.validate import HEADER


def _read(path: Path) -> dict[str, dict[str, Any]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != HEADER:
            raise ValueError(f"Unexpected output header in {path}")
        result = {}
        for row in rows:
            for column in HEADER[1:7]:
                if column.endswith("_json"):
                    row[column] = json.loads(row[column])
            result[row["case_id"]] = row
        return result


def compare_sample(prediction_path: str | Path, reference_path: str | Path) -> str:
    """Report exact-match breakdown over output fields and key nested decisions."""
    predicted = _read(Path(prediction_path))
    reference = _read(Path(reference_path))
    case_ids = sorted(set(predicted) | set(reference))
    field_names = [
        "allocations_json", "decision_metrics_json", "creative_recommendations_json",
        "comparisons_json", "evidence_refs_json",
    ]
    counts = {name: 0 for name in field_names}
    counts["unallocated_budget_usd"] = 0
    nested = {
        "metric_statuses": 0, "guardrail_checks": 0, "creative_references": 0,
        "comparison_ids": 0, "evidence_refs": 0, "proposed_test_presence": 0,
        "proposed_test_design": 0, "proposed_test_feasibility": 0,
    }
    for case_id in case_ids:
        left, right = predicted.get(case_id, {}), reference.get(case_id, {})
        for name in field_names:
            if left.get(name) == right.get(name):
                counts[name] += 1
        try:
            if math.isclose(
                float(left["unallocated_budget_usd"]),
                float(right["unallocated_budget_usd"]),
                abs_tol=0.01,
            ):
                counts["unallocated_budget_usd"] += 1
        except (KeyError, ValueError):
            pass
        def values(row: dict[str, Any], key: str) -> list[Any]:
            return row.get(key, []) if isinstance(row.get(key), list) else []
        pred_metrics = values(left, "decision_metrics_json")
        ref_metrics = values(right, "decision_metrics_json")
        def statuses(items):
            return sorted(
                (item.get("ad_variant_id"), item.get("scope", {}).get("scope_id"),
                 item.get("primary", {}).get("status"), item.get("secondary", {}).get("status"))
                for item in items
            )
        if statuses(pred_metrics) == statuses(ref_metrics):
            nested["metric_statuses"] += 1
        def checks(items):
            return sorted(
                (item.get("ad_variant_id"), item.get("scope", {}).get("scope_id"),
                 item.get("secondary", {}).get("meets_limit"))
                for item in items
            )
        if checks(pred_metrics) == checks(ref_metrics):
            nested["guardrail_checks"] += 1
        def refs(items):
            return sorted(item.get("reference") for item in items)
        if refs(values(left, "creative_recommendations_json")) == refs(
            values(right, "creative_recommendations_json")
        ):
            nested["creative_references"] += 1
        def comp_ids(items):
            return sorted(
                (item.get("comparison_id") for item in items),
                key=lambda value: "" if value is None else str(value),
            )
        pred_comparisons = values(left, "comparisons_json")
        ref_comparisons = values(right, "comparisons_json")
        if comp_ids(pred_comparisons) == comp_ids(ref_comparisons):
            nested["comparison_ids"] += 1
        pred_proposals = [item for item in pred_comparisons
                          if item.get("status") == "proposed"]
        ref_proposals = [item for item in ref_comparisons
                         if item.get("status") == "proposed"]
        if bool(pred_proposals) == bool(ref_proposals):
            nested["proposed_test_presence"] += 1
        if all(
            isinstance(item.get("arms"), list) and len(item["arms"]) >= 2
            and all(isinstance(item.get(field), list) and item[field]
                    for field in ("varied", "held_fixed"))
            and isinstance(item.get("decision_rule"), str)
            and item["decision_rule"].strip()
            for item in pred_proposals
        ):
            nested["proposed_test_design"] += 1
        feasibility_fields = (
            "estimated_cost_usd", "available_for_test_usd", "fits_budget",
        )
        pred_feasibility = [
            tuple(item.get(field) for field in feasibility_fields)
            for item in pred_proposals if any(field in item for field in feasibility_fields)
        ]
        ref_feasibility = [
            tuple(item.get(field) for field in feasibility_fields)
            for item in ref_proposals if any(field in item for field in feasibility_fields)
        ]
        if pred_feasibility == ref_feasibility:
            nested["proposed_test_feasibility"] += 1
        def sources(items):
            return sorted(item.get("source_id") for item in items)
        if sources(values(left, "evidence_refs_json")) == sources(
            values(right, "evidence_refs_json")
        ):
            nested["evidence_refs"] += 1
    total = len(case_ids)
    lines = [
        "# Sample benchmark",
        "",
        f"Compared {total} case IDs against the worked output. Exact equality by output field:",
        "",
        "| Check | Exact matches | Cases |",
        "|---|---:|---:|",
    ]
    lines.extend(f"| {name} | {count} | {total} |" for name, count in counts.items())
    lines.extend([
        "", "Nested decision checks:", "", "| Check | Exact matches | Cases |",
        "|---|---:|---:|",
    ])
    lines.extend(f"| {name} | {count} | {total} |" for name, count in nested.items())
    lines.append("")
    return "\n".join(lines)
