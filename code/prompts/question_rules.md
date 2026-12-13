# Question rule extraction v1

Extract only explicit request-specific rules from the supplied marketing question. Do not
invent a client, campaign, ad, market, amount, date, attribution rule, outcome, or test term.
Return valid JSON matching the supplied schema. Use null for unknown scalar values and empty
arrays for no rules. Preserve quoted text and exact identifiers from the question.

Capture commercial terms (value per qualifying unit, incentives, fees, ad or product
references, effective dates), counting rules (qualifying event, deduplication, cancellations,
returns, attribution chain, time windows), geographic or audience restrictions, allocation
instructions, proposed test arms/prices, and test result deadlines. Separate explicit rules
from ambiguity notes. Dates in the question must not override the request's as_of evidence
cutoff.
