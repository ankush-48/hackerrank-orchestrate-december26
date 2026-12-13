# Sample benchmark

Compared 37 case IDs against the worked output. Exact equality by output field:

| Check | Exact matches | Cases |
|---|---:|---:|
| allocations_json | 16 | 37 |
| decision_metrics_json | 1 | 37 |
| creative_recommendations_json | 18 | 37 |
| comparisons_json | 30 | 37 |
| evidence_refs_json | 0 | 37 |
| unallocated_budget_usd | 16 | 37 |

Nested decision checks:

| Check | Exact matches | Cases |
|---|---:|---:|
| metric_statuses | 7 | 37 |
| guardrail_checks | 7 | 37 |
| creative_references | 18 | 37 |
| comparison_ids | 37 | 37 |
| evidence_refs | 2 | 37 |
| proposed_test_presence | 37 | 37 |
| proposed_test_design | 37 | 37 |
| proposed_test_feasibility | 37 | 37 |

## Proposed comparison before and after

| Check | Before | After |
|---|---:|---:|
| Requested proposal status present | 0 / 7 | 7 / 7 |
| Proposed design structure valid | 0 / 7 | 7 / 7 |
| Explicit-price feasibility fields correct | 0 / 2 | 2 / 2 |
| Full `comparisons_json` exact equality | 30 / 37 | 30 / 37 |

All seven requested future tests are now emitted. Full JSON exact equality remains limited by
different human-authored wording in analyzed comparison summaries/designs; proposed status,
design structure, and feasibility checks are tracked separately above.
