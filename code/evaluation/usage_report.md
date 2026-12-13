# Live model usage and cost report

Usage figures below are read from the append-only `usage_run.json` ledger. Ledger records
include model name, cache status, API calls, prompt/completion tokens, and standard-rate
estimated cost; they do not identify output paths, so the final sample and production groups
are attributed by execution order and the runner's completion records.

## Final 37-row sample benchmark

Run group `2026-12-13T00:03:34.607873+00:00` (`gpt-5.4-mini`): 177 API calls, 173,617
prompt tokens, 41,497 completion tokens, estimated cost $0.31694925.
All 177 records were cold; warm hits: 0. Benchmark details are in
[`sample_benchmark.md`](sample_benchmark.md), including 37/37 proposed-test presence/design/
feasibility coverage and 30/37 full `comparisons_json` exact matches.

## Submitted 500-row live production run

Run group `2026-12-13T00:11:48.042052+00:00` (`gpt-5.4-mini`): 2,466 API calls, 1,734,583
prompt tokens, 537,990 completion tokens, estimated cost $3.72189225.
Cache records: 2,466 cold, 0 warm. Totals are 2,272,573 tokens (4,545.15 per request)
and estimated cost is $3.72189225 ($0.00744378 per request) across 500 requests. The root
`output.csv` has 500 rows; `evaluation.md` reports 418 PASS, 82 WARN, 0 FAIL, and every
scored case has a trace.

## Earlier run groups

The prior 18 groups include 2,101 deterministic (`--no-llm`) records
with 0 API calls, 0 tokens, and $0 cost, plus 4,127 live API calls with
3,389,181 prompt and 929,906 completion tokens at estimated cost
$6.72646275. This includes an earlier 500-case live run group and earlier sample/debug
runs; that earlier 500-case artifact was superseded by the production run listed above.

Across all 20 groups: 6,770 API calls,
5,297,381 prompt tokens, 1,509,393 completion tokens, estimated
cost $10.76530425. Warm-cache records in the ledger: 0. The ledger
contains no verified zero-call warm rerun for these artifacts.

## Pricing used

OpenAI's [GPT-5.4 mini model page](https://developers.openai.com/api/docs/models/gpt-5.4-mini)
was verified on 2026-12-13. Prices are USD per 1 million tokens:

| Token category | Price |
|---|---:|
| Input | $0.75 |
| Cached input | $0.075 |
| Output | $4.50 |

The usage tracker does not record cached-input tokens as a separate subtype, so estimated
cost applies the standard input price to all prompt tokens. These ledger estimates do not
apply the cached-input discount.
