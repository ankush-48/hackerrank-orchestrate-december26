# Campaign Budget Agent

## Problem

For each campaign request, recommend which eligible client ads and placements should
receive the remaining rollout budget. Plans must use only evidence available at the
request's inclusive `as_of` cutoff, optimize its primary objective, honor its secondary
metric limit and spend caps, cite evidence, and leave unsupported money unallocated.

## Architecture

The pipeline uses deterministic Python and read-only SQLite queries for request loading,
brief parsing, cutoff-aware retrieval, metric/status calculations, guardrail checks, budget
caps, allocation ranking, CSV serialization, and validation. The question parser uses an
LLM to extract request-specific commercial/counting language. The VLM inspects referenced
images and selected video frames. The planner LLM receives those results plus deterministic
facts and produces supporting rationale. Model output does not override allocation,
eligibility, cap, cutoff, or schema checks: Python enforces those rules before writing CSV.

Completed A/B assignments are evaluated by arm and included in `comparisons_json` with
the recorded design, delivery IDs, spend, primary results, and secondary guardrail results.
When a request asks for a future test, the agent appends a `proposed` comparison after any
analyzed results. Python validates its design and computes feasibility only from explicit
test pricing; test costs stay separate from rollout allocations and unallocated budget.

`code/evaluation/main.py` reads each scored CSV row and its trace. It checks retrieved
source IDs, cutoff handling, output-to-trace metric agreement, creative references,
comparison structure, allocation eligibility and caps, passing guardrails, and budget
reconciliation. It writes one PASS/WARN/FAIL result, reason, and trace-step reference per
case to `code/evaluation/evaluation.md`. These deterministic checks help review the run;
they do not prove every narrative claim is semantically correct.

## Setup and run

From the repository root, install dependencies:

```powershell
python -m pip install -r code/requirements.txt
```

Set `OPENAI_API_KEY` in the repository-root `.env` file or the process environment before
using live models. The key is not included in the code archive. Run all scored requests:

```powershell
python code/main.py --requests dataset/marketing_requests.csv --output output.csv
```

Run the rubric evaluator after the agent:

```powershell
python code/evaluation/main.py --output output.csv
```

Use `--no-llm` for the deterministic fallback baseline. That mode bypasses model and cache
reads.

## Caching, cost, and repeatability

Validated LLM responses are cached by model, prompt fingerprint, and exact payload hash;
visual descriptions also use media content hashes. A complete warm rerun should use cached
responses and report no API calls or tokens. Cache contents live under `code/.cache/` and
are intentionally excluded from `code.zip`.

The configured model is `gpt-5.4-mini`. Verified 2026-12-13 model pricing per 1M tokens is
$0.75 input, $0.075 cached input, and $4.50 output. The usage ledger records exact prompt
and completion token totals and estimates cost at standard input/output prices. It does not
record the cached-token subtype, so its estimated cost cannot apply the cached-input discount.
The live model can return different text on a rerun after cache invalidation; the output is
not guaranteed to be byte-identical across uncached runs. Preserve the generated output,
traces, and usage ledger together when reporting a run.

## Limitations

- Question-rule extraction and visual descriptions depend on model interpretation and can
  miss request-specific nuance. Inspect the cited source records when a rule is material.
- Proposed-test arm descriptions use model suggestions when valid and a generic deterministic
  design otherwise; nuanced creative details may still require human review.
- The rubric evaluator checks trace consistency and deterministic invariants; it does not
  independently prove natural-language rationale quality or compare every output with a
  human's preferred allocation.
- Forecasts are not used to fund unconfirmed results. Unverified placements remain
  unallocated even when a model suggests an alternative.
