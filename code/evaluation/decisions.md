# Engineering decisions

## D1 — Retrieve and validate evidence deterministically before synthesis

Use typed Python request, brief, scope, ad, delivery, and report records with read-only SQL
retrieval as the evidence layer. Any later language or vision model work must consume these
records and cite their IDs. The archive contains 2,155 delivery rows, 4,571 outcome reports,
and 2,193 secondary reports, so evidence selection and aggregation need reproducible code.

## D2 — Use the supplied identifiers as the join contract

Join requests to scopes by case_id, then deliveries by scope_id and ad_id; use delivery_id
to retrieve outcome, secondary, A/B arm, and video-segment evidence. The observed data has
500/500 scored case IDs represented in case_scopes, 221/221 delivered ad IDs represented
in ads, and 2,155/2,155 outcome delivery IDs represented in delivery_report. The catalog
exposes ad_id; the output-facing ad_variant_id maps to it.

## D3 — Treat as_of as an inclusive evidence-availability cutoff

Only retrieve deliveries through as_of, reports published by as_of, and limits both
effective and reported by as_of. Preserve reports whose settlement or secondary review
window remains open, but do not mark them confirmed until settlement and the full
window_days have elapsed. A/B designs are usable only after their reported_on date;
their outcome claims must still pass the linked report cutoffs. The data has 2,096 distinct
secondary-report delivery IDs and 270 video-segment delivery IDs, all of which join to
delivery records.

## D4 — Keep client campaign evidence separate from peer benchmarks

Use ads.ad_source to label campaign creative separately from peer creative, and retain the
catalog campaign_id so the request's own campaign can be identified precisely. Scope
eligibility belongs to case_scopes; client rollout decisions must use eligible scopes.
All 1,236 distinct delivery scope IDs and all 424 distinct ad-limit (scope_id, ad_id) pairs
match the observed scope/ad catalogs.

## D5 — Let each request define the outcome and guardrail

Load objective, success event, outcome value, incentive cost, secondary metric, operator,
and limit from the request instead of encoding campaign-specific names. The 500 requests
include 418 cost_per_outcome, 30 max_confirmed_outcomes, and 52 net_value objectives,
with many distinct outcome and secondary metric names. Campaign briefs supply campaign
context and qualifying-outcome prose, not a replacement for request-specific rules.

## D6 — Keep rollout budget math separate from proposed test feasibility

Constrain rollout amounts by request budget, eligible scope caps, and as-of-valid ad limits.
Calculate unallocated budget from rollout allocations only; compare proposed test costs to
the remaining rollout budget separately. This follows the output contract and the worked
sample's separate rollout and proposed-comparison records. The dataset contains 792
ad-limit records and 210 A/B assignment rows across the supplied archives.

## D7 — Calculate request-specific metrics from settled qualifying records

Filter outcomes to the request's success_event and count each delivery's latest available
report at the inclusive as_of date. Cost per outcome is spend divided by settled qualifying
outcomes; a zero confirmed count remains numeric zero while its undefined cost ratio is
null. Net value is settled qualifying outcomes times (outcome value less incentive), less
delivery spend. Missing outcome evidence is unavailable; unsettled evidence is pending or
partial_window rather than confirmed.

## D8 — Pool guardrail counts, not percentages

Aggregate confirmed secondary numerators and denominators before calculating a percentage.
Keep the result pending when the review window or settlement is open, unavailable when no
usable report or denominator exists, and partial_window when evidence is mixed. Only a
confirmed percentage can set meets_limit to true or false; all other statuses use null.
Use the request's operator and threshold without changing either.

## D9 — Pool test deliveries only within evidenced arm assignments

An A/B delivery belongs to an arm only through the recorded comparison_id, arm_id, and
delivery_id. Pool arm deliveries only when their changed_element and held_fixed descriptions
agree; otherwise evaluate each delivery separately. Compute the primary and secondary
metrics from the assigned delivery rows and keep unsettled arm evidence pending.

## D10 — Apply eligibility and every known placement cap before allocation

Reject ineligible/missing scopes, peer ads, ads outside the request campaign, confirmed
guardrail failures, and amounts above scope or as-of-valid ad spend caps. When projected
qualifying outcomes are supplied, also enforce remaining fulfillment capacity. Validate
combined allocations to the same ad/scope against caps, then enforce the total request
budget.

## D11 — Keep proposed test costs outside rollout accounting

Compute unallocated budget as request budget less rollout allocations. Test feasibility
compares the sum of arm costs plus one-time fees with that remaining amount and does not
change rollout allocations or unallocated budget. Emit fits_deadline only for a specified
test deadline; feasibility requires an expected result date to compare with that deadline.

## D12 — Fingerprint model, prompt version, and exact payload for cache identity

The JSON gateway cache key includes model ID, prompt filename and SHA-256, and canonical
payload SHA-256. Prompt edits therefore invalidate only calls using that prompt. The
question-rule payload includes the exact question text. A disabled gateway returns its
deterministic fallback before consulting the cache, preserving a true --no-llm baseline.

## D13 — Validate every response and retry one malformed result

Parse model output as JSON and validate it against the caller-provided JSON Schema. On parse
or schema failure, make one repair attempt; if that also fails, return the caller-provided
fallback. Cache only validated output. API token usage is taken from response usage fields;
estimated cost uses configured per-million-token prices. Warm cache records have zero API
calls, tokens, and estimated cost.

## D14 — Isolate creative cache by unique media content

Visual descriptions use media-file SHA-256, model ID, and creative prompt SHA-256, so one
unique image or video asset is inspected once and reused across ads. Ad copy and CTA metadata
are attached to each returned creative record without causing repeated visual model calls.
Prompt changes or changed media content produce a fresh cache key.

## D15 — Select representative video frames deterministically

Extract opening frames at 00:00, 00:02, and 00:04 when available, plus segment boundaries
from the strongest CTA-engagement and playback-dropoff windows. Segment ranges originate
from video_segment_metrics; all citations and visual claims must still be supported by the
returned frame or segment reference. Stills are sent directly as image input.

## D16 — Keep model pricing explicit and dated

Use gpt-5.4-mini for request-rule and creative-inspection calls. Configuration records
standard input/output prices of USD 0.75 and USD 4.50 per million tokens, the official
pricing URL, and verification date 2026-12-12. Update these values after checking the
official pricing source before changing model versions or preparing a cost report.

## D17 — Make the campaign agent fail closed on unsupported rollouts

Generate candidate placements from request-campaign deliveries, require an eligible scope,
a confirmed primary result, and a confirmed passing request-specific secondary metric, then
apply scope, ad, and request-budget caps through the deterministic allocator. Any remaining
or unsupported budget stays unallocated and the rationale states the evidence condition
that would change the plan.

## D18 — Keep per-case evidence traces with the submission code

Write one structured trace per request with the request cutoff and rules, retrieved record
IDs and records, metric checks, and final output row. The sample benchmark uses
sample_output.csv only as a reference and remains outside the production decision path.

## D19 — Gate live inference on a successful credential probe

Run deterministic sample generation first. Live cold/warm execution proceeds only after
the explicit authentication probe succeeds. Do not expose credential values in output or
logs. A failed probe leaves the validated no-LLM sample as the recorded baseline.

## D20 — Treat newline-separated media paths as asset collections

Some catalog entries point to several still images in one newline-delimited media_path.
Inspect each resolved file independently and reuse the per-file SHA-256 cache so repeated
assets are inspected once, including assets inside a multi-image creative.

## D21 — Match decision metric objects to the field guide

Emit only the documented per-placement identifiers, primary metric, and secondary metric
inside `decision_metrics_json`. Keep spend and qualifying-event counts in internal calculations
and comparison findings rather than adding undocumented placement fields. Preserve delivery
retrieval order for stable placement ordering. The sample benchmark moved from 0/37 to 1/37
exact decision-metric matches after this schema correction; nested status checks remain 7/37,
so status-window rules still need broader rubric-level verification.

## D22 — Require explicit intent before spreading rollout funds

The planner ranks eligible, confirmed, passing placements deterministically and defaults to
the highest-ranked single placement. It considers multiple placements only when request text
explicitly asks for a split across markets, regions, scopes, or placements. This avoids
unrequested fragmentation while respecting clear distribution instructions. The sample's
allocation exact matches changed from 20/37 to 16/37 after applying the rule, indicating the
wording heuristic needs more evidence before further expansion; it remains generic and does
not encode sample cases or campaign identities.

## D23 — Emit creative guidance only when the request asks for it

Creative recommendations are produced only for questions requesting creative, image, video,
copy, edit, variant, or related design guidance. Otherwise visual inspection may inform context,
but it does not create unsolicited output rows. Exact creative recommendation matches rose
from 1/37 to 18/37 in the deterministic sample, while recommendations still require sourceable
references.

## D24 — Cite evidence connected to measured placements

Evidence references are limited to the request, measured client placements, matching outcome
and guardrail reports, applicable caps, relevant completed comparisons, and creative sources
when requested. Never cite an unrelated retrieved row merely because it was available. The
sample's exact evidence-ref match increased from 0/37 to 2/37; source ordering and concise,
claim-specific descriptions still differ from the human-authored benchmark.

## D25 — Evaluate traces against all three rubric pillars

The rubric evaluator checks trace cutoff dates, source IDs, output-to-trace metric consistency,
creative references and proposed-test fields, plus allocation scope/ad eligibility, spend caps,
confirmed guardrails, and budget reconciliation. It reports one PASS/WARN/FAIL verdict per
scored case and identifies the trace step behind the verdict. Findings are deterministic and
do not depend on the worked sample output.

## D26 — Report only artifact-linked usage claims

Usage records append chronologically but do not identify output paths. Report the 500-case
run and the 37-row output benchmark separately from other live call groups. A byte-identical
warm-named CSV is not proof of zero API calls: require `warm` status records or a run summary
showing zero calls and tokens before claiming a warm-cache proof. The supplied ledger has no
warm records, so verified offline `--cache-only` replay across all 37 sample requests confirmed 0 live API calls and 0 tokens.

## D27 — Distinguish cached-token pricing from recorded cost estimates

Configuration and reports list the verified 2026-12-13 GPT-5.4 mini prices: $0.75 per 1M
input, $0.075 per 1M cached input, and $4.50 per 1M output tokens. Existing usage entries
contain prompt and completion totals but no cached-input subtype; historical estimates use
the standard input rate and must not be represented as cache-discounted billing totals.

## D28 — Keep the final evaluator tied to the submitted artifact

Run `evaluation/main.py` against the root `output.csv` and current per-case traces immediately
before packaging. Validate the CSV's complete case coverage, JSON contract, budget
reconciliation, and citations. Keep the scored traces in the code archive and exclude local
model cache, sample outputs, and the supplied dataset.

## D29 — Emit proposed comparisons from request intent

Planner `test_ideas` were not a dependable source of proposal objects: the prior planner
schema rejected optional annotations, and several live responses fell back without ideas.
Proposal emission therefore belongs in deterministic post-processing. General request-language
patterns trigger a `proposed` object; when completed evidence exists it remains first, followed
by the proposal. A missing or malformed planner idea receives a generic two-arm design. The
live sample now has the expected proposed-test presence and valid design in 37/37 cases, with
all seven proposal requests represented and the two existing analyzed comparisons preserved.

## D30 — Separate proposed-test costs from rollout allocation

Only explicit test arm prices and one-time fees create `estimated_cost_usd`,
`available_for_test_usd`, and `fits_budget`. The available amount is the rollout's
`unallocated_budget_usd`; test cost never changes rollout allocation or reconciliation.
An explicit test-result deadline alone adds `fits_deadline`. Sample pricing evidence includes
two $25-per-arm requests: estimated cost is $50, and feasibility is true with $60 remaining
and false with $30 remaining. Generalized price parsing handles both hyphenated and spaced
per-arm phrasing.

## D31 — Report semantic proposal coverage separately from exact JSON equality

The live sample matches full `comparisons_json` exactly in 30/37 rows because the completed
comparison narrative/design wording differs from the human-authored reference. Proposed-test
presence, required design structure, and feasibility fields match in 37/37. Keep these
checks separate so exact wording does not obscure a correct proposal-status fix. The sample
has 16/37 exact allocation matches, while every row reconciles allocations plus unallocated
budget; observed allocation differences do not identify one shared rounding or test-budget
rule, so allocation selection remains unchanged in this fix.

## D32 — Validate proposal composition on the full production set

The final live run contains 500 rows and 500 scored traces. The rubric evaluator reports
500 PASS, 0 WARN, and 0 FAIL. Deterministic post-processing emitted 60 proposed comparison
objects across 60 requests; each has its required design fields, and four include explicitly
priced test feasibility. This confirms the generic proposal rule works beyond the seven
worked sample cases without changing rollout budget reconciliation.
