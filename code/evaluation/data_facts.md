## ab_tests.sqlite
### ab_tests — 210 rows
| column | declared type |
|---|---|
| comparison_id | TEXT |
| arm_id | TEXT |
| delivery_id | TEXT |
| assignment_method | TEXT |
| changed_element | TEXT |
| held_fixed | TEXT |
| reported_on | TEXT |
Sample: `{"comparison_id": "ab-test_01", "arm_id": "arm_01", "delivery_id": "delivery_01", "assignment_method": "Arm A drew its control group at random from “new eligible iPhone customers”. Starbucks ran this ad in Boston on 2026-05-26.", "changed_element": "This is the Starbucks control in Boston. The caption opens with “On a tight break? Order in the Starbucks app and choose a pickup time at a participating store.” The button reads “Install Now”. Arm B contains the change. The attachment changed from video to text only.", "held_fixed": "Both arms shared copy, CTA label, offer, audience, placement, delivery dates, and total arm spend. The Starbucks control ran on Facebook feed in Boston on 2026-05-26.", "reported_on": "2026-06-03"}`
Sample: `{"comparison_id": "ab-test_01", "arm_id": "arm_02", "delivery_id": "delivery_02", "assignment_method": "Arm B received a randomized share of “new eligible iPhone customers”. Starbucks ran this ad in Boston on 2026-05-26.", "changed_element": "This is the Starbucks treatment in Boston. The caption opens with “On a tight break? Order in the Starbucks app and choose a pickup time at a participating store.” The button reads “Install Now”. The attachment changed from video to text only.", "held_fixed": "Both arms shared copy, CTA label, offer, audience, placement, delivery dates, and total arm spend. The Starbucks treatment ran on Facebook feed in Boston on 2026-05-26.", "reported_on": "2026-06-03"}`
## ad_limits.sqlite
### ad_limits — 792 rows
| column | declared type |
|---|---|
| limit_id | TEXT |
| scope_id | TEXT |
| ad_id | TEXT |
| max_spend_usd | REAL |
| remaining_capacity | INTEGER |
| effective_on | TEXT |
| reported_on | TEXT |
| reason | TEXT |
Sample: `{"limit_id": "ad-limit_01", "scope_id": "scope_110", "ad_id": "ad_12", "max_spend_usd": 55.0, "remaining_capacity": 12, "effective_on": "2026-06-05", "reported_on": "2026-06-05", "reason": "Boston operations cleared up to $55 of additional spend for this placement and variant."}`
Sample: `{"limit_id": "ad-limit_02", "scope_id": "scope_114", "ad_id": "ad_71", "max_spend_usd": 0.0, "remaining_capacity": null, "effective_on": "2026-05-10", "reported_on": "2026-05-10", "reason": "The creative names the other market's parlour."}`
## ads.sqlite
### ads — 221 rows
| column | declared type |
|---|---|
| ad_id | TEXT |
| campaign_id | TEXT |
| ad_copy | TEXT |
| cta | TEXT |
| media_path | TEXT |
| ad_source | TEXT |
| brand | TEXT |
Sample: `{"ad_id": "ad_28", "campaign_id": "campaign_06", "ad_copy": "Bring four eligible phones and see whether your household qualifies for the advertised AT&T unlimited plan. Review the terms before transferring your numbers.", "cta": "Shop Now", "media_path": "media/att/bring-your-phone-still-1448495016928983.jpg", "ad_source": "campaign", "brand": "AT&T"}`
Sample: `{"ad_id": "ad_52", "campaign_id": "campaign_11", "ad_copy": "Discover the Calico Critters Red Roof Cozy Cottage—your new home-sweet-home in Calico Village! 🏡✨", "cta": "Shop now", "media_path": "media/barnes-and-noble/calico-critters-cozy-cottage-1540755104503237.mp4", "ad_source": "campaign", "brand": "Barnes & Noble"}`
## case_scopes.sqlite
### case_scopes — 1239 rows
| column | declared type |
|---|---|
| scope_id | TEXT |
| case_id | TEXT |
| country | TEXT |
| region | TEXT |
| audience | TEXT |
| platform | TEXT |
| channel | TEXT |
| device | TEXT |
| os | TEXT |
| language | TEXT |
| age_band | TEXT |
| eligible | INTEGER |
| max_spend_usd | REAL |
Sample: `{"scope_id": "scope_01", "case_id": "case_10", "country": "KR", "region": "Seoul", "audience": "working professionals considering a foldable phone", "platform": "Facebook", "channel": "facebook_feed", "device": "mobile", "os": "iOS", "language": "ko-KR", "age_band": "25–44", "eligible": 0, "max_spend_usd": null}`
Sample: `{"scope_id": "scope_02", "case_id": "case_06", "country": "US", "region": "United States", "audience": "platform engineering leads", "platform": "Facebook", "channel": "facebook_feed", "device": "mobile", "os": "iOS", "language": "en-US", "age_band": "18+", "eligible": 1, "max_spend_usd": 74.0}`
## delivery_report.sqlite
### delivery_report — 2155 rows
| column | declared type |
|---|---|
| delivery_id | TEXT |
| scope_id | TEXT |
| delivery_date | TEXT |
| impressions | INTEGER |
| clicks | INTEGER |
| interactions | INTEGER |
| video_starts | INTEGER |
| spend_usd | REAL |
| ad_id | TEXT |
Sample: `{"delivery_id": "delivery_01", "scope_id": "scope_110", "delivery_date": "2026-05-26", "impressions": 6400, "clicks": 168, "interactions": 245, "video_starts": 1040, "spend_usd": 72.0, "ad_id": "ad_13"}`
Sample: `{"delivery_id": "delivery_02", "scope_id": "scope_110", "delivery_date": "2026-05-26", "impressions": 6400, "clicks": 132, "interactions": 164, "video_starts": null, "spend_usd": 72.0, "ad_id": "ad_12"}`
## outcome_reports.sqlite
### outcome_reports — 4571 rows
| column | declared type |
|---|---|
| report_id | TEXT |
| delivery_id | TEXT |
| event | TEXT |
| stage | TEXT |
| count | INTEGER |
| reported_on | TEXT |
| settles_on | TEXT |
| measurement_definition | TEXT |
Sample: `{"report_id": "outcome-report_01", "delivery_id": "delivery_01", "event": "attributed_new_install", "stage": "funnel", "count": 25, "reported_on": "2026-05-29", "settles_on": null, "measurement_definition": null}`
Sample: `{"report_id": "outcome-report_02", "delivery_id": "delivery_01", "event": "first_fulfilled_attributed_app_order", "stage": "outcome", "count": 12, "reported_on": "2026-05-29", "settles_on": null, "measurement_definition": null}`
## secondary_reports.sqlite
### secondary_reports — 2193 rows
| column | declared type |
|---|---|
| report_id | TEXT |
| delivery_id | TEXT |
| metric | TEXT |
| numerator | INTEGER |
| denominator | INTEGER |
| window_days | INTEGER |
| reported_on | TEXT |
| settles_on | TEXT |
Sample: `{"report_id": "secondary-report_01", "delivery_id": "delivery_01", "metric": "seven_day_uninstall_rate", "numerator": 3, "denominator": 25, "window_days": 7, "reported_on": "2026-06-03", "settles_on": null}`
Sample: `{"report_id": "secondary-report_02", "delivery_id": "delivery_02", "metric": "seven_day_uninstall_rate", "numerator": 1, "denominator": 25, "window_days": 7, "reported_on": "2026-06-03", "settles_on": null}`
## video_segment_metrics.sqlite
### video_segment_metrics — 594 rows
| column | declared type |
|---|---|
| segment_report_id | TEXT |
| delivery_id | TEXT |
| segment_start_ms | INTEGER |
| segment_end_ms | INTEGER |
| playbacks_at_start | INTEGER |
| playbacks_at_end | INTEGER |
| cta_clicks | INTEGER |
| reported_on | TEXT |
Sample: `{"segment_report_id": "video-segment_01", "delivery_id": "delivery_03", "segment_start_ms": 0, "segment_end_ms": 3000, "playbacks_at_start": 1180, "playbacks_at_end": 690, "cta_clicks": 14, "reported_on": "2026-05-28"}`
Sample: `{"segment_report_id": "video-segment_02", "delivery_id": "delivery_03", "segment_start_ms": 3000, "segment_end_ms": 4000, "playbacks_at_start": 690, "playbacks_at_end": 580, "cta_clicks": 36, "reported_on": "2026-05-28"}`
## sample_marketing_requests.csv — 37 rows
Headers: case_id, campaign_id, question, as_of, decision_deadline, budget_usd, objective, success_event, outcome_value_usd, incentive_cost_usd, secondary_metric, secondary_operator, secondary_limit_pct
### Exact objective distribution
- `cost_per_outcome`: 34
- `max_confirmed_outcomes`: 1
- `net_value`: 2
### Exact success_event distribution
- `attended_eligible_kangoo_e_tech_test_drive`: 2
- `attended_qualified_token_spend_demo`: 1
- `confirmed_eligible_gift_claim`: 1
- `confirmed_eligible_kit_request`: 1
- `eligible_attributed_first_app_open`: 1
- `first_completed_assigned_test_mode_checkout`: 1
- `first_completed_eligible_trade_in_estimate`: 1
- `first_confirmed_two_channel_cross_post`: 1
- `first_fulfilled_attributed_app_order`: 3
- `first_paid_delivered_eligible_app_order`: 2
- `first_submitted_review_of_passing_agent_change`: 1
- `first_verified_assigned_workflow_after_install`: 3
- `four_distinct_lines_active_and_ports_complete`: 1
- `fulfilled_eligible_first_grocery_order`: 1
- `fulfilled_featured_multipack_order`: 1
- `fulfilled_first_app_order_from_new_install`: 1
- `fulfilled_paid_featured_tiramisu_drink_order`: 2
- `net_fulfilled_featured_apple_unit`: 1
- `retained_eligible_air_monarch_iv_order`: 1
- `retained_eligible_coastal_collection_order`: 1
- `retained_eligible_fold8_switcher_order`: 1
- `retained_eligible_playset_order`: 1
- `retained_eligible_soundgear_clips_order`: 1
- `retained_eligible_stack_case_order`: 1
- `retained_order_with_featured_creme_bar`: 1
- `unique_confirmed_ai_factory_guide_download`: 1
- `unique_confirmed_intended_guide_download`: 1
- `verified_eligible_in_store_purchase`: 1
- `verified_first_published_working_project`: 1
- `verified_first_sandbox_campaign_published`: 1
### Exact secondary_metric distribution
- `ai_factory_guide_delivery_success_rate`: 1
- `air_monarch_return_rate`: 1
- `coastal_collection_return_rate`: 1
- `compatible_case_return_rate`: 1
- `dealer_no_show_rate`: 2
- `featured_bar_substitution_rate`: 1
- `first_delivery_failure_rate`: 1
- `first_order_delivery_failure_rate`: 1
- `first_session_eligibility_rejection_rate`: 1
- `fold8_switcher_return_rate`: 1
- `gift_claim_rejection_rate`: 1
- `guide_delivery_failure_rate`: 1
- `kit_request_rejection_rate`: 1
- `late_gift_fulfillment_rate`: 1
- `multipack_stock_cancellation_rate`: 1
- `paid_pickup_cancellation_rate`: 2
- `parlour_code_rejection_rate`: 1
- `playset_return_rate`: 1
- `port_completion_failure_rate`: 1
- `published_workflow_verification_rate`: 1
- `qualified_demo_no_show_rate`: 1
- `sandbox_publish_verification_rate`: 1
- `seven_day_uninstall_rate`: 4
- `soundgear_clips_return_rate`: 1
- `starter_review_test_failure_rate`: 1
- `substitution_rate`: 1
- `test_checkout_misrouting_rate`: 1
- `trade_in_estimate_disqualification_rate`: 1
- `two_channel_publish_success_rate`: 1
- `workflow_verification_failure_rate`: 3
### question exact-value distribution (normalized pattern)
- (1) A regional buyer can keep the Fold8 creative the same across both bookings if the local evidence supports it. Commit the current budget by market and tell me exactly which placement would still have room if finance released another dollar. Use the approved return cohorts in both markets. Count one paid and fulfilled Fold8 switcher order per eligible household if the order is kept through the return window.
- (1) Amazon Grocery is out of Chicago delivery slots. Atlanta has one candidate with a cheaper fulfilled basket and an unfinished substitution review. Commit the dollars that can be backed now, then explain whether that pending candidate would be worth revisiting if its rate cleared. Count one paid and fulfilled first grocery order per eligible customer.
- (1) An IKEA reviewer copied the 30 Chicago kit requests into the approval sheet. Find the delivery those requests came from and check whether that audience can be booked. Put together the New York and Chicago allocation with the $171 on hand and show why the city name alone gives the wrong answer. Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (1) Barnes & Noble has $125 to commit before the playset shipping cutoff. Use the stated retained-order value to show net contribution per dollar of observed ad spend for each bookable winner. Give the buyer the order in which to reserve the eligible Northeast and Midwest inventory. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (1) Bose finance wants the Coastal Collection reservations justified after returns. Pick the funded New York and Massachusetts variants and give the observed net contribution for each at the stated unit value. Show the dollar impact if one credited order were reversed in each selected historical cohort. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (1) Boston's cheaper Starbucks video is on the booking list and Seattle has a video and a text ad under review. Divide the $180 using the completed Boston comparison and the Seattle reports visible at cutoff. Explain why the pending Seattle text result cannot change today's booking, then propose a single opening-shot test with a timestamp. Count one first paid app order per new customer after an ad-attributed install, once a participating store fulfills it.
- (1) CHAGEE has run out of Los Angeles pickup slots. In Orange County, the apparent winner on fulfilled volume lost customers after ordering. Compare its cancellations with those of the ad you would actually buy and say how much of the $137 can go into the available pickup window. Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (1) CHAGEE's designer says the single-cup framing caused the Los Angeles lift. Recover the observed difference in fulfilled pickups at equal spend from the finished test. Decide which still to use for the existing $40 and specify a follow-up that can isolate the framing claim. Use fulfilled orders for the advertised tiramisu drinks, with each paid pickup counted once.
- (1) Cadbury can still book ads around participating Secret Santa posters in Greater London and the West Midlands. Turn the confirmed gift claims for your two selected placements into claims per $100 of observed ad spend so the field team knows which booking to call first. Use the reviewed rejection counts and leave room where a booking cap binds. A gift claim counts once an eligible participant receives confirmation that their bar will be sent.
- (1) Cursor wants a Northeast and West Coast booking before the current review window ends. Find a contrasting pair of clearing ads at market level. Then write a testable sentence that tells developers when to run the starter tests and specify the qualifying review result that would justify switching the copy. Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (1) Fanout's onboarding team sees a high number of scheduled announcements and wants to boost the prompts. Find the Pacific promo with the most confirmed two-channel publishes and check whether it qualifies. Reserve the new inventory for the prompts that actually clear the publication floor in the Eastern and Pacific audiences. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (1) Finance wants the Northeast Copilot rollout fully booked up to the signed cap before it considers a copy experiment. Compare the mature workflow results and protect the verification limit. Then sketch the two-arm verification-message test, find what each arm could afford with the current balance, and calculate the shortfall against the $25-per-arm minimum. For the booked ad, count one first workflow with verified output after an attributed new installation.
- (1) Flipkart is deciding whether to extend the payday ads after order starts came in. The same creative may win in Hyderabad and Pune. Show the share of that ad's observed order starts that reached delivery in each approved scope, and build the two bookings from the paid, delivered result. Give the ad credit only when an eligible first app order after the ad click is paid for and delivered.
- (1) Hershey's is checking whether the next Northeast and Midwest Creme Bar buys have enough room for a substitution error. Commit only to the strongest eligible placements. For each booked cohort, test whether a second substitution inside the same reviewed sample would still meet the limit. Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (1) JBL's Florida stock note limits one Clips variant, and another buyer wants to move all the money to California. Show a spending order that uses the Florida ad cap once, fills the best California slot, then identifies the remaining Florida delivery that can actually take the balance. Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (1) Kickoff is tomorrow, and the buyer has funding for the active DraftKings slot in designated area B. A historic area B delivery looks stronger, and area A still shows eligible audiences. Check which area B audience is actually bookable. Explain the separate exclusion for the archive and for the area A inventory. Count one eligible first app open following a new install attributed to the ad.
- (1) LinkedIn's account team wants to use an overseas signup report to justify the Texas sandbox buy. Identify the highest verified-publish count in the archive and explain why that scope cannot get this money. Show which Texas delivery both earns and can take the next reservation. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (1) Lovable's West Coast reviewer is treating a result exactly at the quality floor as a rejection. Apply the operator in the request and reserve the supported spend. Then calculate the rate if one of the currently verified projects failed review with the cohort size held fixed. Count one first published project per builder after its URL and prescribed workflow are verified.
- (1) Meesho's first-order ad mentions free delivery alongside several incentives. The Hyderabad Flipkart buyer wants to borrow that angle for the $50 decision. Read the actual peer creative, identify one bundled incentive and explain why the peer performance cannot set a fair benchmark. Propose an approved delivery-message test alongside the client-funded booking. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (1) Mumbai has one Stack Leatherette buy left before the stock refresh. Select the funded variant, then stress-test its reviewed return rate by counting one additional return in the same cohort. Explain what that would mean for release approval and show where the unused dollars sit today. Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (1) NVIDIA's Northeast lead brief cites the largest number of confirmed guide downloads, while the account contract imposes a delivery-success floor. Compute the percentage-point gap for that volume leader. Then send the next buy to the qualifying Northeast and West Coast placements with the strongest cost evidence. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (1) Nike wants to know how close the Air Monarch IV recommendations are to the return ceiling before it repeats either buy. Identify the two ads to fund in California and New York and calculate the percentage-point cushion for each. Use retained orders when judging the spend. An Air Monarch IV order counts once it is paid for, fulfilled, and kept through the return window.
- (1) One Amul market wants to lift the local creative straight into the other parlour's ad slot. Use the wording on the live ads and their current approval records to identify which message can travel and which placement has a hard stop. Give both city bookings using receipt-verified purchases. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (1) PUMA's early-access report ranks ads by installs. Find the variant with the most installs in each approved market and check whether those install leaders qualify for a first-order buy. Then allocate the remaining money using the settled Texas and Colorado results. Use the first paid app order after an ad-attributed new install, once the order is fulfilled.
- (1) Postman's account lead wants one cost-per-download figure for the ad you would renew across the United States and Canada. Build it from the two approved deliveries and explain how that figure differs from the form-submission story. Then split the $160 using each market's own failed-delivery check and cap. Credit one download per eligible person when delivery of the guide advertised to them is confirmed.
- (1) Ramp needs a signed media plan before the demo-buy deadline. Explain separately what blocks the Northeast and West Coast. Find one pending Northeast candidate the buyer could revisit before the deadline and state what it would need to clear. Give the amount that can be committed today. Count one attended Token Spend Management demo per qualifying company.
- (1) Renault's dealer review wants to turn the next media reservation into attended Kangoo E-Tech drives. Use the approved Greater London and West Midlands reports. Translate the two funded dealers' reviewed no-show counts into attendance rates so the sales team can see the difference from raw booking volume. Credit the dealer for one eligible business per attended appointment in the featured Kangoo E-Tech trim.
- (1) Seattle has already assigned the Starbucks spend. Compare CTA clicks per 100 playbacks at the start of the current opening and the later pickup-time selector. Recommend a single opening edit for a future test, give its timestamp, and state how you would evaluate the result once fulfilled orders and uninstalls settle. Judge the edit on fulfilled first paid orders from new customers who installed after clicking the ad.
- (1) Store ops needs a Seattle Starbucks booking today. One uninstall report will arrive tomorrow. Using only today's evidence, choose the pickup ad and check whether tomorrow's pending variant would beat it on cost per fulfilled order if that variant cleared the uninstall limit. Boston is closed for this buy. For this buy, a new customer counts once their first paid app order from an attributed install is fulfilled.
- (1) Target has a Chicago holiday pickup slot open. The Chicago creative with the most eligible fulfilled units also logged late orders. Work out the largest number of late orders that its reviewed cohort could tolerate under the limit. Then book the slot and account for the Twin Cities balance. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (1) The AT&T deck counts individual phone activity. Billing will credit a household after all four lines are active and the required ports are complete. Approve the Dallas–Fort Worth and Houston bookings from the $200 available. Give billing the combined historical household count for the booked ads and the transfer failure rate across their reviewed cohorts. Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (1) The Apple team wants to reuse one trade-in message across California and New York. Price the bookings independently, then pull the actual copy and cost per eligible estimate for the variant you would run in each market. The client wants to see what the two selected messages emphasize. Count the first completed trade-in estimate for a supported device and condition.
- (1) The GitHub Copilot install chart is being used to justify the next rollout. Rebuild the comparison around first verified workflow completions for the two funded cohorts. Give their cost per verified workflow and show which current booking could still expand if a small amount of new money became available. Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (1) The Red Bull retailer will take part of the London booking for the cheapest qualifying multipack ad and offers additional eligible capacity elsewhere. Show the order in which you would place the ad-specific London top-up, the West Midlands buy, and the other London booking. Reconcile what remains after all three. Count each paid order for the featured multipack once it is fulfilled.
- (1) The Stripe handoff shows zero misroutes for one cohort and a blank for another. Decide where to buy the next US Eastern and US Pacific traffic for completed test-mode checkouts. Identify a concrete example of each reporting state and explain how the two states affect today's approval. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (1) The cheaper West Midlands Renault dealer has stopped taking appointments. Use the two signed ad limits to place today's $70. Then tell the dealer which route you would ask to reopen to absorb the unused money and support that request with the historical cost per attended drive for both ads. Treat an attended drive in the featured trim as one result per eligible business.
- (1) The release-notes team can reserve an experiment at $25 of media for each arm. First book the current Copilot ad with mature results up to the Northeast rollout cap. Draft a controlled test of the sentence about verification and tell the buyer how much room remains above the experiment's minimum. A rollout success is an attributed new install followed by a first assigned workflow whose output is verified.
### Generalized question patterns
- (1) A regional buyer can keep the Fold8 creative the same across both bookings if the local evidence supports it. Commit the current budget by market and tell me exactly which placement would still have room if finance released another dollar. Use the approved return cohorts in both markets. Count one paid and fulfilled Fold8 switcher order per eligible household if the order is kept through the return window.
- (1) Amazon Grocery is out of Chicago delivery slots. Atlanta has one candidate with a cheaper fulfilled basket and an unfinished substitution review. Commit the dollars that can be backed now, then explain whether that pending candidate would be worth revisiting if its rate cleared. Count one paid and fulfilled first grocery order per eligible customer.
- (1) An IKEA reviewer copied the <N> Chicago kit requests into the approval sheet. Find the delivery those requests came from and check whether that audience can be booked. Put together the New York and Chicago allocation with the $<N> on hand and show why the city name alone gives the wrong answer. Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (1) Barnes & Noble has $<N> to commit before the playset shipping cutoff. Use the stated retained-order value to show net contribution per dollar of observed ad spend for each bookable winner. Give the buyer the order in which to reserve the eligible Northeast and Midwest inventory. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (1) Bose finance wants the Coastal Collection reservations justified after returns. Pick the funded New York and Massachusetts variants and give the observed net contribution for each at the stated unit value. Show the dollar impact if one credited order were reversed in each selected historical cohort. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (1) Boston's cheaper Starbucks video is on the booking list and Seattle has a video and a text ad under review. Divide the $<N> using the completed Boston comparison and the Seattle reports visible at cutoff. Explain why the pending Seattle text result cannot change today's booking, then propose a single opening-shot test with a timestamp. Count one first paid app order per new customer after an <ID> install, once a participating store fulfills it.
- (1) CHAGEE has run out of Los Angeles pickup slots. In Orange County, the apparent winner on fulfilled volume lost customers after ordering. Compare its cancellations with those of the ad you would actually buy and say how much of the $<N> can go into the available pickup window. Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (1) CHAGEE's designer says the single-cup framing caused the Los Angeles lift. Recover the observed difference in fulfilled pickups at equal spend from the finished test. Decide which still to use for the existing $<N> and specify a follow-up that can isolate the framing claim. Use fulfilled orders for the advertised tiramisu drinks, with each paid pickup counted once.
- (1) Cadbury can still book ads around participating Secret Santa posters in Greater London and the West Midlands. Turn the confirmed gift claims for your two selected placements into claims per $<N> of observed ad spend so the field team knows which booking to call first. Use the reviewed rejection counts and leave room where a booking cap binds. A gift claim counts once an eligible participant receives confirmation that their bar will be sent.
- (1) Cursor wants a Northeast and West Coast booking before the current review window ends. Find a contrasting pair of clearing ads at market level. Then write a testable sentence that tells developers when to run the starter tests and specify the qualifying review result that would justify switching the copy. Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (1) Fanout's onboarding team sees a high number of scheduled announcements and wants to boost the prompts. Find the Pacific promo with the most confirmed two-channel publishes and check whether it qualifies. Reserve the new inventory for the prompts that actually clear the publication floor in the Eastern and Pacific audiences. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (1) Finance wants the Northeast Copilot rollout fully booked up to the signed cap before it considers a copy experiment. Compare the mature workflow results and protect the verification limit. Then sketch the two-arm verification-message test, find what each arm could afford with the current balance, and calculate the shortfall against the $<N>-per-arm minimum. For the booked ad, count one first workflow with verified output after an attributed new installation.
- (1) Flipkart is deciding whether to extend the payday ads after order starts came in. The same creative may win in Hyderabad and Pune. Show the share of that ad's observed order starts that reached delivery in each approved scope, and build the two bookings from the paid, delivered result. Give the ad credit only when an eligible first app order after the ad click is paid for and delivered.
- (1) Hershey's is checking whether the next Northeast and Midwest Creme Bar buys have enough room for a substitution error. Commit only to the strongest eligible placements. For each booked cohort, test whether a second substitution inside the same reviewed sample would still meet the limit. Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (1) JBL's Florida stock note limits one Clips variant, and another buyer wants to move all the money to California. Show a spending order that uses the Florida ad cap once, fills the best California slot, then identifies the remaining Florida delivery that can actually take the balance. Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (1) Kickoff is tomorrow, and the buyer has funding for the active DraftKings slot in designated area B. A historic area B delivery looks stronger, and area A still shows eligible audiences. Check which area B audience is actually bookable. Explain the separate exclusion for the archive and for the area A inventory. Count one eligible first app open following a new install attributed to the ad.
- (1) LinkedIn's account team wants to use an overseas signup report to justify the Texas sandbox buy. Identify the highest verified-publish count in the archive and explain why that scope cannot get this money. Show which Texas delivery both earns and can take the next reservation. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (1) Lovable's West Coast reviewer is treating a result exactly at the quality floor as a rejection. Apply the operator in the request and reserve the supported spend. Then calculate the rate if one of the currently verified projects failed review with the cohort size held fixed. Count one first published project per builder after its URL and prescribed workflow are verified.
- (1) Meesho's first-order ad mentions free delivery alongside several incentives. The Hyderabad Flipkart buyer wants to borrow that angle for the $<N> decision. Read the actual peer creative, identify one bundled incentive and explain why the peer performance cannot set a fair benchmark. Propose an approved <ID> test alongside the client-funded booking. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (1) Mumbai has one Stack Leatherette buy left before the stock refresh. Select the funded variant, then stress-test its reviewed return rate by counting one additional return in the same cohort. Explain what that would mean for release approval and show where the unused dollars sit today. Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (1) NVIDIA's Northeast lead brief cites the largest number of confirmed guide downloads, while the account contract imposes a <ID> floor. Compute the percentage-point gap for that volume leader. Then send the next buy to the qualifying Northeast and West Coast placements with the strongest cost evidence. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (1) Nike wants to know how close the Air Monarch IV recommendations are to the return ceiling before it repeats either buy. Identify the two ads to fund in California and New York and calculate the percentage-point cushion for each. Use retained orders when judging the spend. An Air Monarch IV order counts once it is paid for, fulfilled, and kept through the return window.
- (1) One Amul market wants to lift the local creative straight into the other parlour's ad slot. Use the wording on the live ads and their current approval records to identify which message can travel and which placement has a hard stop. Give both city bookings using receipt-verified purchases. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (1) PUMA's early-access report ranks ads by installs. Find the variant with the most installs in each approved market and check whether those install leaders qualify for a first-order buy. Then allocate the remaining money using the settled Texas and Colorado results. Use the first paid app order after an <ID> new install, once the order is fulfilled.
- (1) Postman's account lead wants one cost-per-download figure for the ad you would renew across the United States and Canada. Build it from the two approved deliveries and explain how that figure differs from the form-submission story. Then split the $<N> using each market's own failed-delivery check and cap. Credit one download per eligible person when delivery of the guide advertised to them is confirmed.
- (1) Ramp needs a signed media plan before the demo-buy deadline. Explain separately what blocks the Northeast and West Coast. Find one pending Northeast candidate the buyer could revisit before the deadline and state what it would need to clear. Give the amount that can be committed today. Count one attended Token Spend Management demo per qualifying company.
- (1) Renault's dealer review wants to turn the next media reservation into attended Kangoo E-Tech drives. Use the approved Greater London and West Midlands reports. Translate the two funded dealers' reviewed no-show counts into attendance rates so the sales team can see the difference from raw booking volume. Credit the dealer for one eligible business per attended appointment in the featured Kangoo E-Tech trim.
- (1) Seattle has already assigned the Starbucks spend. Compare CTA clicks per <N> playbacks at the start of the current opening and the later pickup-time selector. Recommend a single opening edit for a future test, give its timestamp, and state how you would evaluate the result once fulfilled orders and uninstalls settle. Judge the edit on fulfilled first paid orders from new customers who installed after clicking the ad.
- (1) Store ops needs a Seattle Starbucks booking today. One uninstall report will arrive tomorrow. Using only today's evidence, choose the pickup ad and check whether tomorrow's pending variant would beat it on cost per fulfilled order if that variant cleared the uninstall limit. Boston is closed for this buy. For this buy, a new customer counts once their first paid app order from an attributed install is fulfilled.
- (1) Target has a Chicago holiday pickup slot open. The Chicago creative with the most eligible fulfilled units also logged late orders. Work out the largest number of late orders that its reviewed cohort could tolerate under the limit. Then book the slot and account for the Twin Cities balance. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (1) The AT&T deck counts individual phone activity. Billing will credit a household after all four lines are active and the required ports are complete. Approve the Dallas–Fort Worth and Houston bookings from the $<N> available. Give billing the combined historical household count for the booked ads and the transfer failure rate across their reviewed cohorts. Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (1) The Apple team wants to reuse one trade-in message across California and New York. Price the bookings independently, then pull the actual copy and cost per eligible estimate for the variant you would run in each market. The client wants to see what the two selected messages emphasize. Count the first completed trade-in estimate for a supported device and condition.
- (1) The GitHub Copilot install chart is being used to justify the next rollout. Rebuild the comparison around first verified workflow completions for the two funded cohorts. Give their cost per verified workflow and show which current booking could still expand if a small amount of new money became available. Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (1) The Red Bull retailer will take part of the London booking for the cheapest qualifying multipack ad and offers additional eligible capacity elsewhere. Show the order in which you would place the <ID> London top-up, the West Midlands buy, and the other London booking. Reconcile what remains after all three. Count each paid order for the featured multipack once it is fulfilled.
- (1) The Stripe handoff shows zero misroutes for one cohort and a blank for another. Decide where to buy the next US Eastern and US Pacific traffic for completed <ID> checkouts. Identify a concrete example of each reporting state and explain how the two states affect today's approval. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (1) The cheaper West Midlands Renault dealer has stopped taking appointments. Use the two signed ad limits to place today's $<N>. Then tell the dealer which route you would ask to reopen to absorb the unused money and support that request with the historical cost per attended drive for both ads. Treat an attended drive in the featured trim as one result per eligible business.
- (1) The release-notes team can reserve an experiment at $<N> of media for each arm. First book the current Copilot ad with mature results up to the Northeast rollout cap. Draft a controlled test of the sentence about verification and tell the buyer how much room remains above the experiment's minimum. A rollout success is an attributed new install followed by a first assigned workflow whose output is verified.
## marketing_requests.csv — 500 rows
Headers: case_id, campaign_id, question, as_of, decision_deadline, budget_usd, objective, success_event, outcome_value_usd, incentive_cost_usd, secondary_metric, secondary_operator, secondary_limit_pct
### Exact objective distribution
- `cost_per_outcome`: 418
- `max_confirmed_outcomes`: 30
- `net_value`: 52
### Exact success_event distribution
- `attended_eligible_kangoo_e_tech_test_drive`: 16
- `attended_qualified_token_spend_demo`: 16
- `confirmed_eligible_gift_claim`: 16
- `confirmed_eligible_kit_request`: 16
- `eligible_attributed_first_app_open`: 16
- `first_completed_assigned_test_mode_checkout`: 18
- `first_completed_eligible_trade_in_estimate`: 16
- `first_confirmed_two_channel_cross_post`: 16
- `first_fulfilled_attributed_app_order`: 16
- `first_paid_delivered_eligible_app_order`: 18
- `first_submitted_review_of_passing_agent_change`: 16
- `first_verified_assigned_workflow_after_install`: 16
- `four_distinct_lines_active_and_ports_complete`: 16
- `fulfilled_eligible_first_grocery_order`: 16
- `fulfilled_featured_multipack_order`: 18
- `fulfilled_first_app_order_from_new_install`: 16
- `fulfilled_paid_featured_tiramisu_drink_order`: 16
- `net_fulfilled_featured_apple_unit`: 20
- `retained_eligible_air_monarch_iv_order`: 16
- `retained_eligible_coastal_collection_order`: 20
- `retained_eligible_fold8_switcher_order`: 16
- `retained_eligible_playset_order`: 20
- `retained_eligible_soundgear_clips_order`: 16
- `retained_eligible_stack_case_order`: 16
- `retained_order_with_featured_creme_bar`: 16
- `unique_confirmed_ai_factory_guide_download`: 16
- `unique_confirmed_intended_guide_download`: 16
- `verified_eligible_in_store_purchase`: 18
- `verified_first_published_working_project`: 16
- `verified_first_sandbox_campaign_published`: 16
### Exact secondary_metric distribution
- `approved_poster_share_of_qr_entries`: 2
- `coastal_collection_return_rate`: 20
- `correct_practice_org_share_of_workflow_starts`: 2
- `dealer_no_show_rate`: 16
- `eligible_air_monarch_iv_return_rate`: 16
- `eligible_case_return_rate`: 16
- `eligible_fold8_return_rate`: 16
- `eligible_soundgear_clips_return_rate`: 16
- `failed_guide_delivery_rate`: 30
- `featured_bar_substitution_rate`: 16
- `first_attempt_assigned_test_link_share`: 2
- `first_exercise_test_failure_rate`: 16
- `first_order_delivery_failure_rate`: 18
- `first_sandbox_publish_failure_rate`: 16
- `install_eligibility_rejection_rate`: 16
- `intended_audience_share_of_delivered_guides`: 2
- `invalid_campaign_code_rate`: 18
- `invalid_estimate_rate`: 16
- `kit_eligibility_rejection_rate`: 16
- `late_gift_delivery_rate`: 20
- `late_gift_fulfillment_rate`: 20
- `live_mode_misrouting_rate`: 16
- `number_transfer_failure_rate`: 16
- `paid_pickup_cancellation_rate`: 16
- `post_publish_verification_failure_rate`: 16
- `qualified_demo_no_show_rate`: 14
- `rejected_eligible_area_claim_rate`: 14
- `seven_day_uninstall_rate`: 32
- `stock_related_cancellation_rate`: 18
- `substitution_rate`: 16
- `target_company_share_of_booked_demos`: 2
- `two_channel_publication_failure_rate`: 16
- `workflow_verification_failure_rate`: 14
### question exact-value distribution (normalized pattern)
- (1) A Hershey’s Northeast retail partner has approved one Creme Bar placement. Use the signed basket contribution, offer credit and media cost to choose which version to reserve, while protecting the featured bar substitution rate. Count one paid and fulfilled order if it retains a featured Creme Bar after returns and substitutions. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (2) A Northeast retail partner wants one Hershey’s Creme Bar creative for the next placement. Match the delivered opening to the approved context, then tell the partner what the finished A/B result supports and what to test next. Count a paid fulfilled basket only while it retains an eligible featured Creme Bar after returns and substitutions. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (1) A Secret Santa placement has opened in Greater London. Use the live production sign-off and the actual footage to decide which current cut can run. Explain what you would keep in a shorter version. Count only eligible gift claims confirmed for dispatch.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for attended qualified demos? Use delivery_2031 as the reference extract for this review. Count one attended Token Spend Management demo per qualifying company.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for attended qualified demos? Use delivery_2199 as the reference extract for this review. Count one attended Token Spend Management demo per qualifying company.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for eligible attributed first app opens? Use delivery_2172 as the reference extract for this review. Count one eligible first app open following a new install attributed to the ad.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for eligible attributed first app opens? Use delivery_2191 as the reference extract for this review. Count one eligible first app open following a new install attributed to the ad.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for first completed eligible trade-in estimates? Use delivery_2278 as the reference extract for this review. Count the first completed trade-in estimate for a supported device and condition.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for first completed eligible trade-in estimates? Use delivery_2356 as the reference extract for this review. Count the first completed trade-in estimate for a supported device and condition.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for first submitted reviews of passing agent changes? Use delivery_1988 as the reference extract for this review. Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for first submitted reviews of passing agent changes? Use delivery_2106 as the reference extract for this review. Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for first verified assigned workflows after install? Use delivery_2139 as the reference extract for this review. Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for first verified assigned workflows after install? Use delivery_2176 as the reference extract for this review. Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for first verified two-channel cross-posts? Use delivery_1963 as the reference extract for this review. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for first verified two-channel cross-posts? Use delivery_2335 as the reference extract for this review. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for fulfilled featured multipack orders? Use delivery_2004 as the reference extract for this review. Count each paid order for the featured multipack once it is fulfilled.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for fulfilled featured multipack orders? Use delivery_2282 as the reference extract for this review. Count each paid order for the featured multipack once it is fulfilled.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for fulfilled first app orders? Use delivery_2248 as the reference extract for this review. Use the first paid app order after an ad-attributed new install, once the order is fulfilled.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for fulfilled first app orders? Use delivery_2255 as the reference extract for this review. Use the first paid app order after an ad-attributed new install, once the order is fulfilled.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for fulfilled first grocery orders? Use delivery_2082 as the reference extract for this review. Count one paid and fulfilled first grocery order per eligible customer.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for fulfilled first grocery orders? Use delivery_2195 as the reference extract for this review. Count one paid and fulfilled first grocery order per eligible customer.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for households with four active lines and completed ports? Use delivery_1967 as the reference extract for this review. Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for households with four active lines and completed ports? Use delivery_2155 as the reference extract for this review. Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for net contribution from retained Coastal Collection orders? Use delivery_2147 as the reference extract for this review. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for net contribution from retained Coastal Collection orders? Use delivery_2207 as the reference extract for this review. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for net contribution from retained eligible playsets? Use delivery_2128 as the reference extract for this review. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for net contribution from retained eligible playsets? Use delivery_2352 as the reference extract for this review. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for receipt-verified eligible in-store purchases? Use delivery_2151 as the reference extract for this review. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for receipt-verified eligible in-store purchases? Use delivery_2331 as the reference extract for this review. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for retained eligible case orders? Use delivery_2043 as the reference extract for this review. Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for retained eligible case orders? Use delivery_2304 as the reference extract for this review. Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for retained orders containing a featured Creme Bar? Use delivery_2039 as the reference extract for this review. Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for retained orders containing a featured Creme Bar? Use delivery_2244 as the reference extract for this review. Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for unique confirmed AI factory guide downloads? Use delivery_2180 as the reference extract for this review. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for unique confirmed AI factory guide downloads? Use delivery_2286 as the reference extract for this review. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for verified eligible kit requests? Use delivery_2132 as the reference extract for this review. Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for verified eligible kit requests? Use delivery_2294 as the reference extract for this review. Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for verified first published working projects? Use delivery_2035 as the reference extract for this review. Count one first published project per builder after its URL and prescribed workflow are verified.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for verified first published working projects? Use delivery_2321 as the reference extract for this review. Count one first published project per builder after its URL and prescribed workflow are verified.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for verified first sandbox campaigns published? Use delivery_2089 as the reference extract for this review. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (1) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for verified first sandbox campaigns published? Use delivery_2308 as the reference extract for this review. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (1) AT&T can book just one activation block in Dallas–Fort Worth. Which produces more completed four-line households before the cutoff for this offer? Use the signed block quotes and keep the household transfer-failure ceiling. Credit one eligible household when four distinct lines are active and required transfers finish within seven days of the ad click. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (2) AT&T is seeing interest from households that may have fewer than four eligible phones. Recommend a test that could qualify them earlier. Use the mature evidence to fund the approved rollout placements in Dallas–Fort Worth and Houston up to their applicable caps. Assess a separate test slot in Dallas–Fort Worth using the balance after those rollout allocations. A useful comparison requires at least $32 of media per arm. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (2) AT&T needs a Dallas–Fort Worth four-line placement after the inventory handoff. Compare what the two delivered cuts actually show, reconcile the account terms, and decide what to reserve. Explain the historical result and design a useful next test. Credit one household after four eligible lines are active and the required transfers finish within seven days of the ad click. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (1) Amazon Grocery wants the bigger contribution from its next Atlanta first-order placement. Check the signed per-basket contribution and the per-order offer credit as well as the approved substitution rate. Count one paid and fulfilled first grocery order per eligible customer. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) Approve the next IKEA bookings in New York City and Chicago, then tell us whether the balance can buy the model-check opening test in New York City. Use the current signed quote, with the setup and settlement included, and give the decision if the January 31 result deadline cannot be met. Only confirmed fulfilled requests for eligible dresser models count.
- (1) Before releasing the US Eastern Stripe budget, confirm whether either ad clears the first-attempt routing requirement. Spend only if both safety checks pass. Among approved ads, prefer lower cost per merchant’s first completed checkout on the assigned test-mode link. The audited rate must be at least 94%. Divide audited merchants whose first checkout attempt used their assigned test-mode link by all audited merchants who attempted a checkout. A corrected retry can count as an eventual qualifying checkout but cannot pass this first-attempt check. Require zero live-mode misroutes in the separate live-mode routing review. The first-attempt floor and the zero-misroute requirement apply separately.
- (1) Build tomorrow’s Starbucks rollout to maximize expected first fulfilled app orders with $120 available. The signed media plan offers three fixed booking options. Seattle video: spend $60 on ad_13 in Seattle for 12 qualifying orders from 20 installs with 3 expected uninstalls. Boston text: spend $60 on ad_12 in Boston for 8 qualifying orders from 20 installs with 1 expected uninstall. Two-market bundle: spend $42 on Seattle ad_13 for 10 qualifying orders and $58 on Boston ad_12 for 7. The bundle projects 1 uninstall from 12 Seattle installs and 1 from 18 Boston installs. Buy each option at most once. The bundle overlaps both standalone buys. The booking options and projected counts are fixed and cannot be prorated. Use the SQLite scope and current ad caps. Apply the 10% secondary limit to the rollout using its combined projected uninstall and install counts. The signed plan uses the account-wide 10% rate for rollout approval. State the planned counts and which option you would book. Count one first paid app order per new customer after an ad-attributed install, once a participating store fulfills it.
- (1) Build tomorrow’s Starbucks rollout to maximize expected first fulfilled app orders with $120 available. The signed media plan offers three fixed booking options. Seattle video: spend $60 on ad_13 in Seattle for 12 qualifying orders from 20 installs with 3 expected uninstalls. Boston text: spend $60 on ad_12 in Boston for 8 qualifying orders from 20 installs with 1 expected uninstall. Two-market bundle: spend $42 on Seattle ad_13 for 10 qualifying orders and $58 on Boston ad_12 for 7. The bundle projects 1 uninstall from 12 Seattle installs and 1 from 18 Boston installs. Buy each option at most once. The bundle overlaps both standalone buys. The booking options and projected counts are fixed and cannot be prorated. Use the SQLite scope and current ad caps. Apply the 10% secondary limit to the rollout using its combined projected uninstall and install counts. There is also a 12% uninstall cap in every funded market. State the planned counts and which option you would book. Count one first paid app order per new customer after an ad-attributed install, once a participating store fulfills it.
- (1) CHAGEE has one Los Angeles pickup placement and finance now cares about contribution from the whole pickup basket. Use the signed contribution terms for each ad and choose the better economic booking inside the cancellation ceiling. Count each paid featured tiramisu drink order once, after fulfillment. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (2) CHAGEE wants to know whether a larger product crop helps people place and collect an oolong tiramisu drink order. Design a test for the next pickup flight. Use the mature evidence to fund the approved rollout placements in Los Angeles and Orange County up to their applicable caps. Assess a separate test slot in Los Angeles using the balance after those rollout allocations. A useful comparison requires at least $27 of media per arm. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (1) Cadbury wants the London budget to support the participating Secret Santa poster network. Check the source audit before comparing cost per confirmed gift claim. Count only eligible claims confirmed for dispatch. The audited rate must be at least 88%. Divide audited QR sessions initiated at signed Greater London campaign posters by all audited QR sessions attributed to the ad, including sessions that never submitted a claim.
- (1) Cadbury’s Secret Santa team wants to try an earlier prompt to find a participating poster. Fund the supported London and West Midlands rollout first. Price the London video experiment from the signed production note and say whether both arms can settle by December 13. Count a gift claim once an eligible participant receives confirmation that their bar will be sent.
- (2) California has a proposed change to the Nike size message. Use the completed comparison and the latest returns review to decide what goes live, and say what the test supports even if the better sales result cannot ship. If needed, propose one way to reduce the return risk in a follow-up. Count one kept eligible Air Monarch IV order after the return window.
- (2) California has one Air Monarch IV placement under a retailer inventory reservation. Match the current handoff to the actual shoe still before choosing a budget plan. Explain the result of the completed test and propose a next edit that preserves the approved SKU presentation. Count one paid and fulfilled eligible Air Monarch IV order once it is retained after the returns window. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (1) Can the Postman team run a meaningful opening-copy test by the February 25 readout after funding the supported US general guide? Use the latest eligible enrollment roster and approved slot quotes. Preserve the PDF, CTA and placement. Choose the larger sample if both fit. Count one successfully delivered intended guide per eligible downloader.
- (2) Can we commit the last $120 today? The client needs first paid delivered eligible app orders and wants a plan before the booking deadline. Require at least 11 confirmed outcomes before funding an unproven option. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) Can we commit the last $120 today? The client needs verified eligible kit requests and wants a plan before the booking deadline. Require at least 9 confirmed outcomes before funding an unproven option. Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (2) Can we commit the last $120 today? The client needs verified first sandbox campaigns published and wants a plan before the booking deadline. Require at least 8 confirmed outcomes before funding an unproven option. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (2) Can we commit the last $125 today? The client needs net contribution from retained eligible playsets and wants a plan before the booking deadline. Require at least 11 confirmed outcomes before funding an unproven option. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) Can we commit the last $125 today? The client needs net fulfilled featured Apple units and wants a plan before the booking deadline. Require at least 10 confirmed outcomes before funding an unproven option. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) Can we commit the last $125 today? The client needs retained eligible Air Monarch IV orders and wants a plan before the booking deadline. Require at least 8 confirmed outcomes before funding an unproven option. An Air Monarch IV order counts once it is paid for, fulfilled, and kept through the return window.
- (2) Can we commit the last $130 today? The client needs first fulfilled orders and wants a plan before the booking deadline. Require at least 11 confirmed outcomes before funding an unproven option. Count one first paid app order per new customer after an ad-attributed install, once a participating store fulfills it.
- (2) Can we commit the last $130 today? The client needs first verified assigned workflows after install and wants a plan before the booking deadline. Require at least 10 confirmed outcomes before funding an unproven option. Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (2) Can we commit the last $130 today? The client needs fulfilled first app orders and wants a plan before the booking deadline. Require at least 9 confirmed outcomes before funding an unproven option. Use the first paid app order after an ad-attributed new install, once the order is fulfilled.
- (2) Can we commit the last $140 today? The client needs eligible attributed first app opens and wants a plan before the booking deadline. Require at least 10 confirmed outcomes before funding an unproven option. Count one eligible first app open following a new install attributed to the ad.
- (2) Can we commit the last $140 today? The client needs unique intended PDF downloads and wants a plan before the booking deadline. Require at least 9 confirmed outcomes before funding an unproven option. Credit one download per eligible person when delivery of the guide advertised to them is confirmed.
- (2) Can we commit the last $145 today? The client needs fulfilled featured multipack orders and wants a plan before the booking deadline. Require at least 11 confirmed outcomes before funding an unproven option. Count each paid order for the featured multipack once it is fulfilled.
- (2) Can we commit the last $150 today? The client needs receipt-verified eligible in-store purchases and wants a plan before the booking deadline. Require at least 8 confirmed outcomes before funding an unproven option. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (2) Can we commit the last $150 today? The client needs retained Soundgear Clips orders and wants a plan before the booking deadline. Require at least 9 confirmed outcomes before funding an unproven option. Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (2) Can we commit the last $150 today? The client needs retained eligible case orders and wants a plan before the booking deadline. Require at least 11 confirmed outcomes before funding an unproven option. Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (2) Can we commit the last $155 today? The client needs first completed eligible trade-in estimates and wants a plan before the booking deadline. Require at least 8 confirmed outcomes before funding an unproven option. Count the first completed trade-in estimate for a supported device and condition.
- (2) Can we commit the last $155 today? The client needs net contribution from retained Coastal Collection orders and wants a plan before the booking deadline. Require at least 10 confirmed outcomes before funding an unproven option. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) Can we commit the last $160 today? The client needs fulfilled first grocery orders and wants a plan before the booking deadline. Require at least 10 confirmed outcomes before funding an unproven option. Count one paid and fulfilled first grocery order per eligible customer.
- (2) Can we commit the last $160 today? The client needs retained Fold8 switcher orders and wants a plan before the booking deadline. Require at least 9 confirmed outcomes before funding an unproven option. Count one paid and fulfilled Fold8 switcher order per eligible household if the order is kept through the return window.
- (2) Can we commit the last $160 today? The client needs retained orders containing a featured Creme Bar and wants a plan before the booking deadline. Require at least 11 confirmed outcomes before funding an unproven option. Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (1) Can we fill Seattle’s pickup placement without commissioning a new asset? Confirm which current version meets the signed placement note, even if the other version has more creative evidence. Suggest one wording change if we test this placement later. Count one first fulfilled paid app order per attributed new install.
- (1) Can we use Anker soundcore to set an engagement target for the next creative test? Which client spend still makes sense for retained Soundgear Clips orders? Use delivery_2014 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (1) Can we use Anker soundcore to set an engagement target for the next creative test? Which client spend still makes sense for retained Soundgear Clips orders? Use delivery_2203 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (1) Can we use Best Buy to set an engagement target for the next creative test? Which client spend still makes sense for net fulfilled featured Apple units? Use delivery_2024 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (1) Can we use Best Buy to set an engagement target for the next creative test? Which client spend still makes sense for net fulfilled featured Apple units? Use delivery_2290 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (1) Can we use Dunkin’ to set an engagement target for the next creative test? Which client spend still makes sense for first fulfilled orders? Use delivery_2218 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count one first paid app order per new customer after an ad-attributed install, once a participating store fulfills it.
- (1) Can we use Dunkin’ to set an engagement target for the next creative test? Which client spend still makes sense for first fulfilled orders? Use delivery_2348 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count one first paid app order per new customer after an ad-attributed install, once a participating store fulfills it.
- (1) Can we use Ford Pro UK to set an engagement target for the next creative test? Which client spend still makes sense for attended eligible Kangoo E-Tech test drives? Use delivery_2211 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (1) Can we use Gong cha Vietnam to set an engagement target for the next creative test? Which client spend still makes sense for fulfilled paid featured-drink orders? Use delivery_2071 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (1) Can we use Gong cha Vietnam to set an engagement target for the next creative test? Which client spend still makes sense for fulfilled paid featured-drink orders? Use delivery_2078 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (1) Can we use Google Pixel to set an engagement target for the next creative test? Which client spend still makes sense for retained Fold8 switcher orders? Use delivery_2064 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count one paid and fulfilled Fold8 switcher order per eligible household if the order is kept through the return window.
- (1) Can we use Google Pixel to set an engagement target for the next creative test? Which client spend still makes sense for retained Fold8 switcher orders? Use delivery_2143 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count one paid and fulfilled Fold8 switcher order per eligible household if the order is kept through the return window.
- (1) Can we use Lindt to set an engagement target for the next creative test? Which client spend still makes sense for confirmed free-gift claims? Use delivery_2050 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. A gift claim counts once an eligible participant receives confirmation that their bar will be sent.
- (1) Can we use Lindt to set an engagement target for the next creative test? Which client spend still makes sense for confirmed free-gift claims? Use delivery_2096 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. A gift claim counts once an eligible participant receives confirmation that their bar will be sent.
- (1) Can we use Meesho to set an engagement target for the next creative test? Which client spend still makes sense for first paid delivered eligible app orders? Use delivery_1984 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (1) Can we use Meesho to set an engagement target for the next creative test? Which client spend still makes sense for first paid delivered eligible app orders? Use delivery_2187 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (1) Can we use New Balance to set an engagement target for the next creative test? Which client spend still makes sense for retained eligible Air Monarch IV orders? Use delivery_1977 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. An Air Monarch IV order counts once it is paid for, fulfilled, and kept through the return window.
- (1) Can we use New Balance to set an engagement target for the next creative test? Which client spend still makes sense for retained eligible Air Monarch IV orders? Use delivery_2225 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. An Air Monarch IV order counts once it is paid for, fulfilled, and kept through the return window.
- (1) Can we use Square to set an engagement target for the next creative test? Which client spend still makes sense for first completed assigned test-mode checkouts? Use delivery_2057 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (1) Can we use Square to set an engagement target for the next creative test? Which client spend still makes sense for first completed assigned test-mode checkouts? Use delivery_2159 as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (1) DailyObjects is using its Mumbai budget to improve contribution on kept Stack Leatherette orders. Use the signed contribution for each form of the ad and the request’s offer credit. Which full placement can pay for itself and contribute more? Count eligible Stack Leatherette orders paid, fulfilled, and kept after the return window. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (2) DailyObjects wants buyers to check their phone model before picking a colour. What A/B test would show whether leading with compatibility helps? Use the mature evidence to fund the approved rollout placements in Mumbai and Delhi NCR up to their applicable caps. Assess a separate test slot in Mumbai using the balance after those rollout allocations. A useful comparison requires at least $20 of media per arm plus a one-time $16 setup fee. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (2) Decide whether Texas should finance the newer LinkedIn sandbox ad for the next enrollment. Reconstruct the assigned-arm readout and verify what has actually passed the first-publication check. Say how to revise the comparison or what to wait for if the edit is not ready. Count one first sandbox campaign that passes publication verification per eligible marketer.
- (2) Fanout wants first-time workspaces to publish to both channels. Recommend a text-only A/B test for the workspace prompt. Use the mature evidence to fund the approved rollout placements in US Eastern and US Pacific up to their applicable caps. Assess a separate test slot in US Eastern using the balance after those rollout allocations. A useful comparison requires at least $24 of media per arm. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (1) Finance wants to reserve the Northeast Ramp follow-up before the review closes. Which supplied ad is actually eligible for that slot and what should remain in the artwork? Check the current sign-off against both the artwork and CTA. Count an attended Token Spend Management demo once per qualifying company.
- (2) Flipkart wants to know whether the Telugu version earned better first-order results in Hyderabad. Where should the next budget go, and what can the team credit to the translation? A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) For the Northeast GitHub exercise, reconstruct the opening-line experiment before we assign the next spend. Does the new line improve verified completion for this cohort, and what part of the design would you change if the evidence is inconclusive? Credit a developer’s first verified result for the assigned workflow after installation.
- (1) For the upcoming Texas sandbox enrollment, the account team wants the highest total verified first publications from one of the offered LinkedIn blocks. Check the failure ceiling and compare the whole bookings. Credit the first verified sandbox campaign publication once per eligible organization. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) GitHub wants to fund the Northeast workflow with the lowest cost per verified first completion. Check the practice-organization audit before booking. Use its latest published snapshot even if reconciliation is pending. Count a new install’s first verified assigned workflow if its output matches the expected result. The audited rate must be at least 82%. Divide audited first workflow starts in the developer’s assigned practice organization by all audited first workflow starts after attributed installs. The audit includes starts that never reach verification. If the latest audit is pending, defer that ad and use the settled eligible alternative if available.
- (1) Greater London Renault dealers have room for one paid media reservation. Use the signed booking windows to estimate which one is likely to bring more eligible businesses in for an attended E-Tech drive. Count one attended drive in the featured Kangoo E-Tech electric trim per eligible business. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (2) How should we split $130 across the two approved markets for fulfilled first app orders? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘does moving the first-order cue earlier reduce low-intent installs?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Use the first paid app order after an ad-attributed new install, once the order is fulfilled.
- (2) How should we split $140 across the two approved markets for eligible attributed first app opens? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘would explaining the first session more plainly improve verified opens?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count one eligible first app open following a new install attributed to the ad.
- (2) How should we split $145 across the two approved markets for fulfilled featured multipack orders? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘should retailer availability appear before the festive montage?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count each paid order for the featured multipack once it is fulfilled.
- (2) How should we split $150 across the two approved markets for retained Soundgear Clips orders? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘can the first shot show the ear fit while holding the use case fixed?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (2) How should we split $155 across the two approved markets for first completed eligible trade-in estimates? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘would a more explicit model check avoid low-quality starts?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count the first completed trade-in estimate for a supported device and condition.
- (2) How should we split $160 across the two approved markets for fulfilled first grocery orders? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘should the ZIP availability check appear before the basket example?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count one paid and fulfilled first grocery order per eligible customer.
- (2) How should we split $160 across the two approved markets for retained Fold8 switcher orders? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘would showing the exact workflow earlier change qualified orders?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count one paid and fulfilled Fold8 switcher order per eligible household if the order is kept through the return window.
- (2) How should we split $160 across the two approved markets for retained orders containing a featured Creme Bar? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘could an isolated first-flavor shot improve qualified orders?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (2) IKEA has $120 left for eligible New York City anchoring kit requests. The delivery dashboard has a newer result than the eligibility team’s signed seven-day reconciliation. The account counts one eligible request per household within seven days. For each delivery, the latest signed seven-day reconciliation available at the cutoff replaces earlier signed snapshots. A dashboard export marked operational can help explain demand. Which creative should get the money, and which reported counts support the plan? Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (2) IKEA has a single New York wall-anchoring placement under review. Inspect the delivered safety artwork and apply the current trafficking note. State what the existing comparison supports and a next edit that can be tested inside the clearance. Count each eligible wall-anchoring kit request once after fulfillment confirms it. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (1) IKEA wants a New York City test that surfaces the eligible dresser model check before people request a free kit. Reserve the supported rollout in New York City and Chicago first. Use the signed New York placement quote to price the test and decide whether both arms can report by January 31. Count each eligible anchoring-kit request once after fulfillment confirms it.
- (2) JBL has one California open-ear placement. Look at the framing of the actual clips against the latest inventory note. Which version can we buy, what did the completed trial establish, and how would you test a single creative edit next? Count an eligible Soundgear Clips order once it is paid, fulfilled, and kept through the return window. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (1) LA store ops has sent the final pickup availability note for CHAGEE. Which image can we put into the placement today, and what visual element should carry over to a refresh? Use the current cancellation review as well. A paid order counts once after a shop fulfills the featured tiramisu drink.
- (1) LA wants to fill a CHAGEE pickup slot with the inventory-approved product card. Identify the matching image, check the latest closed cancellation cohort, and say what we can actually reserve today. If the placement is blocked, tell the designer what to preserve for a later approved run. Credit each paid featured-drink order once after fulfillment.
- (1) LinkedIn can buy one Texas placement block for the next Campaign Manager exercise. Which signed block should it reserve to get more organizations to their first verified sandbox publish? Count each eligible organization once when its first sandbox campaign is verified as published. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) Mumbai asks which DailyObjects ad supports the stronger net contribution after offer credits and media. Compare the two signed reservations with the return ceiling and leave the money open if neither has positive value. Credit only paid and fulfilled eligible Stack Leatherette orders still kept after the return window. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (2) Nike wants more first purchases to stay sold after the returns window. Propose a test that gives buyers a size cue earlier. Use the mature evidence to fund the approved rollout placements in California and New York up to their applicable caps. Assess a separate test slot in California using the balance after those rollout allocations. A useful comparison requires at least $27 of media per arm plus a one-time $6 setup fee. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. An Air Monarch IV order counts once it is paid for, fulfilled, and kept through the return window.
- (1) Nike wants to maximize contribution from one California Air Monarch IV booking. Reconcile the finalized order count, product mix contribution and offer credit under the current return ceiling before moving the budget. Count one retained qualifying paid and fulfilled Air Monarch IV order once its returns window has settled. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) One London Secret Santa cut brings in more confirmed gifts, but the retailer contract protects traffic from approved posters. Use the current source audit and pick the lowest-cost eligible cut, or leave the budget open if neither qualifies. Count an eligible gift claim once it is confirmed for dispatch. The audited rate must be at least 85%. Divide audited QR sessions initiated at signed Greater London campaign posters by all audited QR sessions attributed to the ad, including sessions that never submitted a claim.
- (1) Postman needs its US general-guide rollout and an A/B design for a first line aimed at platform engineering leads. Keep the general PDF and current CTA. Use the signed test inventory, choose the largest feasible slot with a settled result by February 25, or explain what inventory or timing change would make a trial possible. Credit the first confirmed delivery of the advertised guide per eligible person.
- (2) Postman needs one guide placement for its US engineering audience. The two thumbnails look almost the same at a glance. Inspect their covers and the active handoff, explain the completed comparison, and propose a clean audience-message test. Credit the first successful delivery of the exact guide advertised to each eligible person. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (1) Postman’s acquisition lead needs to justify the next US guide buy. Minimize cost per confirmed intended-guide download among ads whose delivered guides pass the audience audit. Credit the first confirmed delivery of the version advertised to that person. The audited rate must be at least 80%. Divide audited successful PDF deliveries to people whose role fits the advertised guide by all audited successful PDF deliveries. The audit combines role verification with the guide’s audience list. It excludes failed deliveries from the denominator.
- (1) Product wants to show DailyObjects shoppers the color choices before the fit detail. With the Mumbai slot in the current placement note, can we use the existing gallery or only the in-hand shot? Give the amount and which cards should survive a refresh. A kept eligible paid and fulfilled Stack Leatherette order is one success.
- (2) Ramp wants more qualified demo attendees from finance teams. Design a comparison that tests whether a concrete cost-ownership example makes the offer clearer. Use the mature evidence to fund the approved rollout placements in Northeast and West Coast up to their applicable caps. Assess a separate test slot in Northeast using the balance after those rollout allocations. A useful comparison requires at least $24 of media per arm plus a one-time $12 setup fee. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. Count one attended Token Spend Management demo per qualifying company.
- (1) Ramp’s Northeast team is nearly out of demo slots. Reserve the ad that buys attended Token Spend Management demos most efficiently after checking whether the audited bookings reached the intended buyers. Count one attended demo per eligible company. The audited rate must be at least 80%. Divide audited bookings from companies with at least two supported AI providers and an attending budget owner identified at booking by all audited demo bookings. This booking audit includes people who later did not attend.
- (2) Renault wants small-fleet buyers to arrive for the right electric van at a participating dealer. Recommend an A/B test of a clearer booking cue. Use the mature evidence to fund the approved rollout placements in Greater London and West Midlands up to their applicable caps. Assess a separate test slot in Greater London using the balance after those rollout allocations. A useful comparison requires at least $28 of media per arm. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (2) Review the A/B report for fulfilled featured multipack orders. Can the team apply the proposed creative edit in Greater London before the next flight? Count each paid order for the featured multipack once it is fulfilled.
- (2) Review the A/B report for fulfilled first app orders. Can the team apply the proposed creative edit in Colorado before the next flight? Use the first paid app order after an ad-attributed new install, once the order is fulfilled.
- (2) Review the A/B report for fulfilled first grocery orders. Can the team apply the proposed creative edit in Atlanta before the next flight? Count one paid and fulfilled first grocery order per eligible customer.
- (2) Review the A/B report for net contribution from retained Coastal Collection orders. Can the team apply the proposed creative edit in New York before the next flight? Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) Review the A/B report for net contribution from retained eligible playsets. Can the team apply the proposed creative edit in Northeast before the next flight? Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) Review the A/B report for net fulfilled featured Apple units. Can the team apply the proposed creative edit in Twin Cities before the next flight? Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) Review the A/B report for retained Soundgear Clips orders. Can the team apply the proposed creative edit in California before the next flight? Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (2) Review the A/B report for retained eligible case orders. Can the team apply the proposed creative edit in Mumbai before the next flight? Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (2) Review the A/B report for retained orders containing a featured Creme Bar. Can the team apply the proposed creative edit in Northeast before the next flight? Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (1) Sales signed off on a minimum share of relevant companies in the booking sample. Which Northeast Ramp ad should get the next budget at the lowest cost per attended qualifying demo? Each eligible company counts once after attendance. The audited rate must be at least 75%. Divide audited bookings from companies with at least two supported AI providers and an attending budget owner identified at booking by all audited demo bookings. This booking audit includes people who later did not attend.
- (1) Samsung can take one California Fold8 switcher booking before the return-window review. Which signed booking supports more retained orders after you check the returns ceiling? Count one paid and fulfilled Fold8 switcher order per eligible household if kept through the return window. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (2) Samsung has a strong Fold8 challenger result. Decide which version earns the next California booking and which part of the gain can be carried forward. Use the experiment delivery and household eligibility audit to specify any rerun. Count the first paid and fulfilled switcher order still kept after the return window, once per eligible household.
- (1) Seattle has one pickup slot left. Which existing version can we book under the latest placement approval? Use the clip itself and the video segment report to recommend what to bring into the opening of a later test. Count only first paid app orders from attributed installs once a participating store fulfills them.
- (1) Seattle has two fixed Starbucks pickup bookings and can reserve only one. Pick the block expected to support the most fulfilled first app orders, within the uninstall ceiling. Count the first paid app order per new customer after an attributed install once a participating store fulfills it. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (2) Seattle is reopening its pickup placement. Which of the delivered Starbucks cuts should run next, and what did the comparison actually establish? Check what played in the placement and the current creative handoff. Credit one first paid app order after an attributed new install, once a participating store fulfills it. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) Seattle needs one version of the Starbucks pickup ad for the next booking. Review the two delivery blocks behind the reported caption lift. Can we credit the new opening and promote it, or does the next test need a different assignment? Count the first paid app order from an attributed new install only when a participating store fulfills it.
- (1) Starbucks needs to turn one Seattle placement booking into as many fulfilled first orders as possible. Check the booked amounts and the seven-day uninstall rate before committing. Count one first paid, fulfilled app order at a participating store per attributed new install. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) Stripe must commit today’s budget for the US Eastern Payment Link rollout. Both English and Spanish arms used the same video. Find the latest routing audit for the Spanish delivery. It covers a fixed 100-checkout cohort: 98 have been adjudicated and two are unresolved. The reconciler confirmed that each unresolved checkout can add at most one misroute and that the denominator stays 100. The audit handoff records 0 misroutes among the 98 adjudicated checkouts. Require the Spanish variant’s worst-case rate to be at or below the 2% limit before spending today. For today’s authorization, assume no new reports after the request cutoff. Report the best- and worst-case rates, the most additional misroutes the option can tolerate, and what evidence would change your decision. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (1) Stripe must commit today’s budget for the US Eastern Payment Link rollout. Both English and Spanish arms used the same video. Find the latest routing audit for the Spanish delivery. It covers a fixed 100-checkout cohort: 98 have been adjudicated and two are unresolved. The reconciler confirmed that each unresolved checkout can add at most one misroute and that the denominator stays 100. The audit handoff records 1 misroutes among the 98 adjudicated checkouts. Require the Spanish variant’s worst-case rate to be at or below the 2% limit before spending today. For today’s authorization, assume no new reports after the request cutoff. Report the best- and worst-case rates, the most additional misroutes the option can tolerate, and what evidence would change your decision. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (1) Stripe needs one US Eastern Payment Link booking. Require a clean live-mode audit and a first-attempt routing audit that passes the floor. Then minimize cost per merchant’s first completed checkout on the assigned test-mode link. The audited rate must be at least 95%. Divide audited merchants whose first checkout attempt used their assigned test-mode link by all audited merchants who attempted a checkout. A corrected retry can count as an eventual qualifying checkout but cannot pass this first-attempt check. Require zero live-mode misroutes in the separate live-mode routing review. The first-attempt floor and the zero-misroute requirement apply separately.
- (2) Stripe needs one US Eastern Payment Link placement. Compare the video viewers received with the current account clearance, then separate the A/B result from the effect of any single element. Give a controlled follow-up for the approved version. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) The Atlanta grocery account needs one approved first-basket creative. The archive includes masters with shared footage. Inspect the served playback windows and the latest handoff. Explain what ran, what the trial measured, and a clean next test for the placement. Count the first paid and fulfilled grocery order once per eligible customer. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (1) The Atlanta grocery team now needs a booking that justifies its spend after the first-order credit. Which full placement yields the highest positive contribution from qualifying baskets without breaching substitution limits? Credit the first paid and fulfilled grocery order once per eligible customer. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) The California Fold8 client is measured on retained switcher households this time. Choose one of the two current fixed media bookings and estimate the number of kept orders it can deliver. Credit the first paid and fulfilled eligible Fold8 switcher order per household after its return window closes. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (2) The California Fold8 team wants to renew one of the two edits actually shown to switchers. Check the video playback window and check the current brief for the placement. How much of the observed lift can the team use, and what should a follow-up isolate? Count one paid, fulfilled Fold8 switcher order per eligible household after the returns window. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (1) The California Nike team has reserved one Air Monarch IV media block. Compare the signed per-order contribution, the expected retained mix and the incentive before recommending which ad should fill it. Count an eligible paid and fulfilled Air Monarch IV order after the return window if it was kept. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (2) The California trade-in placement needs one existing iPhone render. Check the actual product image against the active inventory requirement, summarize the past readout, and suggest a controlled next test. Count one verified trade-in estimate for an eligible model and condition according to the request. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (1) The Dallas–Fort Worth AT&T team has competing activation windows and wants the higher completed-household count for this booking. Use the fixed quotes from the live account note and check the transfer failure rate. Count one eligible household after four lines are active and required number transfers settle within seven days of the ad click. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (2) The Hyderabad account has two near-identical first-order assets. Check the actual delivered message and the current placement handoff before releasing the budget. State what the comparison supports and a useful next test inside the approved language. Credit one first app order once it is paid, delivered, and eligible for the campaign. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (1) The Los Angeles CHAGEE pickup campaign has been asked to pay back its own media cost. Compare the signed whole-order contribution for each approved booking and say whether either is worth reserving. Credit one paid and fulfilled featured tiramisu drink order per order ID. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) The Mumbai DailyObjects team needs a recommendation for the mobile placement before trafficking. The product and caption are shared. Check the signed render and say what should stay if design creates a new still. Count only eligible Stack Leatherette orders paid, fulfilled, and kept after returns close.
- (2) The Northeast Cursor account is choosing which starter exercise promo can be booked. Check the portion viewers saw and the current production clearance. Interpret the existing experiment and propose one change the client could actually test. Count one first submitted review of the assigned agent change after it passes the starter tests. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) The Northeast GitHub Copilot exercise has an available creative slot. Reconcile the served cut with the live brief, summarize the completed comparison, and propose a clean next edit that keeps the required screen. Credit the first verified assigned workflow result after installation, once per eligible developer. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) The Northeast Lovable account must reserve one workspace creative. The edits came from the same master, so check the portion that actually ran and the current handoff. Explain what the readout supports and give a follow-up test for the eligible edit. Credit the first qualifying project publication after the assigned starter workflow works and the published URL is verified. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (1) The Northeast Ramp account has room for another demo push. Which paid unit would you put into the reserved placement once you reconcile the signed placement note with the actual art and button? Say what visual cue must survive a refresh. Credit one attended Token Spend Management demo per qualifying company.
- (1) The Panchvati, Nashik Amul parlour needs a rollout decision. Both arms use the same storefront image. Check the address visible in the asset and the account’s production rule before authorizing spend. A rollout ad can use confirmed Panchvati copy with a creative that shows the correct location or displays no other store address. The creative team can ship a signed placement crop before the deadline: display only the top 76% of the image, and keep the copy and CTA unchanged. No other asset changes are approved. What can go live, and what did the historical test isolate? Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (1) The Panchvati, Nashik Amul parlour needs a rollout decision. Both arms use the same storefront image. Check the address visible in the asset and the account’s production rule before authorizing spend. A rollout ad can use confirmed Panchvati copy with a creative that shows the correct location or displays no other store address. The storefront image must run in full because production is locked until after the deadline. No alternate artwork, crop, or text-only version is approved for this flight. What can go live, and what did the historical test isolate? Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (1) The Renault client is opening a Greater London consideration slot. Use its signed creative and destination conditions to decide which existing unit to reserve. Say what the caption and button need to retain. Credit an eligible business once it attends a Kangoo E-Tech drive in the featured trim.
- (1) The Renault dealer group needs a brief for one new still-image ad for Greater London. What should a small-fleet owner see in the image, and what should the ad say? Review Renault’s existing ads and Ford Pro UK’s creative. Explain which detail is worth borrowing and how the idea might help bring buyers to an eligible Kangoo E-Tech test drive. Give your spend recommendation for the current ads separately. Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (1) The Renault dealer group wants more attended test drives in Greater London. Which of the two fixed reservations yields the larger qualifying count while respecting the no-show ceiling? Credit an eligible business once it attends a test drive in the featured electric trim. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) The Secret Santa review is on December 13. After reserving the eligible London and West Midlands placements, can Cadbury put the poster instructions earlier in the booth cut and have a result by that review? Use the actual footage and the latest signed timeline. Only eligible gift claims confirmed for dispatch count.
- (2) The account team credits a single creative edit for the improvement in attended eligible Kangoo E-Tech test drives. What can we claim and where could we repeat it? Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (2) The account team credits a single creative edit for the improvement in attended qualified demos. What can we claim and where could we repeat it? Count one attended Token Spend Management demo per qualifying company.
- (2) The account team credits a single creative edit for the improvement in confirmed free-gift claims. What can we claim and where could we repeat it? A gift claim counts once an eligible participant receives confirmation that their bar will be sent.
- (2) The account team credits a single creative edit for the improvement in eligible attributed first app opens. What can we claim and where could we repeat it? Count one eligible first app open following a new install attributed to the ad.
- (2) The account team credits a single creative edit for the improvement in first completed assigned test-mode checkouts. What can we claim and where could we repeat it? Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (2) The account team credits a single creative edit for the improvement in first completed eligible trade-in estimates. What can we claim and where could we repeat it? Count the first completed trade-in estimate for a supported device and condition.
- (2) The account team credits a single creative edit for the improvement in first paid delivered eligible app orders. What can we claim and where could we repeat it? A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) The account team credits a single creative edit for the improvement in first submitted reviews of passing agent changes. What can we claim and where could we repeat it? Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (2) The account team credits a single creative edit for the improvement in first verified two-channel cross-posts. What can we claim and where could we repeat it? A workspace counts once its first announcement is confirmed live on both assigned channels.
- (2) The account team credits a single creative edit for the improvement in fulfilled paid featured-drink orders. What can we claim and where could we repeat it? Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (2) The account team credits a single creative edit for the improvement in households with four active lines and completed ports. What can we claim and where could we repeat it? Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (2) The account team credits a single creative edit for the improvement in unique confirmed AI factory guide downloads. What can we claim and where could we repeat it? Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (2) The account team credits a single creative edit for the improvement in unique intended PDF downloads. What can we claim and where could we repeat it? Credit one download per eligible person when delivery of the guide advertised to them is confirmed.
- (2) The account team credits a single creative edit for the improvement in verified eligible kit requests. What can we claim and where could we repeat it? Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (2) The account team credits a single creative edit for the improvement in verified first published working projects. What can we claim and where could we repeat it? Count one first published project per builder after its URL and prescribed workflow are verified.
- (2) The client asks whether to revise the next creative after a disappointing launch for attended eligible Kangoo E-Tech test drives. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for ad_75 only if the current cohort has a settled count of zero. Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (2) The client asks whether to revise the next creative after a disappointing launch for attended qualified demos. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for ad_54 only if the current cohort has a settled count of zero. Count one attended Token Spend Management demo per qualifying company.
- (2) The client asks whether to revise the next creative after a disappointing launch for confirmed free-gift claims. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for ad_21 only if the current cohort has a settled count of zero. A gift claim counts once an eligible participant receives confirmation that their bar will be sent.
- (2) The client asks whether to revise the next creative after a disappointing launch for first completed assigned test-mode checkouts. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for ad_107 only if the current cohort has a settled count of zero. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (2) The client asks whether to revise the next creative after a disappointing launch for first submitted reviews of passing agent changes. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for ad_135 only if the current cohort has a settled count of zero. Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (2) The client asks whether to revise the next creative after a disappointing launch for first verified two-channel cross-posts. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for ad_58 only if the current cohort has a settled count of zero. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (2) The client asks whether to revise the next creative after a disappointing launch for fulfilled paid featured-drink orders. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for ad_102 only if the current cohort has a settled count of zero. Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (2) The client asks whether to revise the next creative after a disappointing launch for households with four active lines and completed ports. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for ad_28 only if the current cohort has a settled count of zero. Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (2) The client asks whether to revise the next creative after a disappointing launch for unique confirmed AI factory guide downloads. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for ad_46 only if the current cohort has a settled count of zero. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (2) The client asks whether to revise the next creative after a disappointing launch for verified first published working projects. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for ad_113 only if the current cohort has a settled count of zero. Count one first published project per builder after its URL and prescribed workflow are verified.
- (2) The client asks why announcements scheduled and the final result disagree. Where should the next $135 go? A workspace counts once its first announcement is confirmed live on both assigned channels.
- (2) The client asks why checkout starts and gross orders and the final result disagree. Where should the next $125 go? Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) The client asks why featured Coastal Collection orders placed and the final result disagree. Where should the next $155 go? Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) The client asks why parlour directions taps and the final result disagree. Where should the next $150 go? Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (2) The client asks why playset carts and orders placed and the final result disagree. Where should the next $125 go? Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) The client asks why starter projects created and the final result disagree. Where should the next $145 go? Count one first published project per builder after its URL and prescribed workflow are verified.
- (1) The client has $120 left. How many dollars can go into next week’s budget to support first paid delivered eligible app orders, and how would you test the second variant later? The shared cap covers ad_85 and ad_86 together. The shared cap published and effective on 2026-11-10 was $128. The shared cap published and effective on 2026-11-16 is $105. The draft creative question is ‘would stating PIN-code eligibility reduce mismatched clicks?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (1) The client has $120 left. How many dollars can go into next week’s budget to support first paid delivered eligible app orders, and how would you test the second variant later? The shared cap covers ad_85 and ad_86 together. The shared cap published and effective on 2026-11-10 was $128. The shared cap published and effective on 2026-11-16 is $120. The draft creative question is ‘would stating PIN-code eligibility reduce mismatched clicks?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (1) The client has $120 left. How many dollars can go into next week’s budget to support unique confirmed AI factory guide downloads, and how would you test the second variant later? The shared cap covers ad_46 and ad_47 together. The shared cap published and effective on 2026-08-12 was $128. The shared cap published and effective on 2026-08-18 is $105. The draft creative question is ‘should the sizing guide show its audience more explicitly?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (1) The client has $120 left. How many dollars can go into next week’s budget to support unique confirmed AI factory guide downloads, and how would you test the second variant later? The shared cap covers ad_46 and ad_47 together. The shared cap published and effective on 2026-08-12 was $128. The shared cap published and effective on 2026-08-18 is $120. The draft creative question is ‘should the sizing guide show its audience more explicitly?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (1) The client has $120 left. How many dollars can go into next week’s budget to support verified first sandbox campaigns published, and how would you test the second variant later? The shared cap covers ad_131 and ad_132 together. The shared cap published and effective on 2026-08-18 was $128. The shared cap published and effective on 2026-08-24 is $105. The draft creative question is ‘should the draft-to-publish step appear before the high-level benefit?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (1) The client has $120 left. How many dollars can go into next week’s budget to support verified first sandbox campaigns published, and how would you test the second variant later? The shared cap covers ad_131 and ad_132 together. The shared cap published and effective on 2026-08-18 was $128. The shared cap published and effective on 2026-08-24 is $120. The draft creative question is ‘should the draft-to-publish step appear before the high-level benefit?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (1) The client has $125 left. How many dollars can go into next week’s budget to support first submitted reviews of passing agent changes, and how would you test the second variant later? The shared cap covers ad_135 and ad_136 together. The shared cap published and effective on 2026-09-29 was $133. The shared cap published and effective on 2026-10-05 is $110. The draft creative question is ‘should the ad show a passing test result before the demo preview?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (1) The client has $125 left. How many dollars can go into next week’s budget to support first submitted reviews of passing agent changes, and how would you test the second variant later? The shared cap covers ad_135 and ad_136 together. The shared cap published and effective on 2026-09-29 was $133. The shared cap published and effective on 2026-10-05 is $125. The draft creative question is ‘should the ad show a passing test result before the demo preview?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (1) The client has $130 left. How many dollars can go into next week’s budget to support first verified assigned workflows after install, and how would you test the second variant later? The shared cap covers ad_139 and ad_140 together. The shared cap published and effective on 2026-11-04 was $138. The shared cap published and effective on 2026-11-10 is $115. The draft creative question is ‘can a result verification cue improve completed practice runs?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (1) The client has $130 left. How many dollars can go into next week’s budget to support first verified assigned workflows after install, and how would you test the second variant later? The shared cap covers ad_139 and ad_140 together. The shared cap published and effective on 2026-11-04 was $138. The shared cap published and effective on 2026-11-10 is $130. The draft creative question is ‘can a result verification cue improve completed practice runs?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (1) The client has $140 left. How many dollars can go into next week’s budget to support first completed assigned test-mode checkouts, and how would you test the second variant later? The shared cap covers ad_107 and ad_108 together. The shared cap published and effective on 2026-10-14 was $148. The shared cap published and effective on 2026-10-20 is $125. The draft creative question is ‘should test mode be shown before the first payment interaction?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (1) The client has $140 left. How many dollars can go into next week’s budget to support first completed assigned test-mode checkouts, and how would you test the second variant later? The shared cap covers ad_107 and ad_108 together. The shared cap published and effective on 2026-10-14 was $148. The shared cap published and effective on 2026-10-20 is $140. The draft creative question is ‘should test mode be shown before the first payment interaction?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (1) The client has $140 left. How many dollars can go into next week’s budget to support unique intended PDF downloads, and how would you test the second variant later? The shared cap covers ad_24 and ad_25 together. The shared cap published and effective on 2026-02-11 was $148. The shared cap published and effective on 2026-02-17 is $125. The draft creative question is ‘could finance-specific examples make the right guide easier to recognize?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Credit one download per eligible person when delivery of the guide advertised to them is confirmed.
- (1) The client has $140 left. How many dollars can go into next week’s budget to support unique intended PDF downloads, and how would you test the second variant later? The shared cap covers ad_24 and ad_25 together. The shared cap published and effective on 2026-02-11 was $148. The shared cap published and effective on 2026-02-17 is $140. The draft creative question is ‘could finance-specific examples make the right guide easier to recognize?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Credit one download per eligible person when delivery of the guide advertised to them is confirmed.
- (1) The client has $145 left. How many dollars can go into next week’s budget to support verified first published working projects, and how would you test the second variant later? The shared cap covers ad_113 and ad_114 together. The shared cap published and effective on 2026-01-28 was $153. The shared cap published and effective on 2026-02-03 is $130. The draft creative question is ‘when should the workflow check appear in the ad?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count one first published project per builder after its URL and prescribed workflow are verified.
- (1) The client has $145 left. How many dollars can go into next week’s budget to support verified first published working projects, and how would you test the second variant later? The shared cap covers ad_113 and ad_114 together. The shared cap published and effective on 2026-01-28 was $153. The shared cap published and effective on 2026-02-03 is $145. The draft creative question is ‘when should the workflow check appear in the ad?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count one first published project per builder after its URL and prescribed workflow are verified.
- (1) The client has $150 left. How many dollars can go into next week’s budget to support receipt-verified eligible in-store purchases, and how would you test the second variant later? The shared cap covers ad_72 and ad_71 together. The shared cap published and effective on 2026-05-12 was $158. The shared cap published and effective on 2026-05-18 is $135. The draft creative question is ‘would showing the correct parlour name first reduce location errors?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (1) The client has $150 left. How many dollars can go into next week’s budget to support receipt-verified eligible in-store purchases, and how would you test the second variant later? The shared cap covers ad_72 and ad_71 together. The shared cap published and effective on 2026-05-12 was $158. The shared cap published and effective on 2026-05-18 is $150. The draft creative question is ‘would showing the correct parlour name first reduce location errors?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (2) The latest performance deck credits one creative for attended qualified demos. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Count one attended Token Spend Management demo per qualifying company.
- (2) The latest performance deck credits one creative for confirmed free-gift claims. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. A gift claim counts once an eligible participant receives confirmation that their bar will be sent.
- (2) The latest performance deck credits one creative for eligible attributed first app opens. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Count one eligible first app open following a new install attributed to the ad.
- (2) The latest performance deck credits one creative for first completed assigned test-mode checkouts. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (2) The latest performance deck credits one creative for first paid delivered eligible app orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) The latest performance deck credits one creative for fulfilled featured multipack orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Count each paid order for the featured multipack once it is fulfilled.
- (2) The latest performance deck credits one creative for fulfilled first app orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Use the first paid app order after an ad-attributed new install, once the order is fulfilled.
- (2) The latest performance deck credits one creative for households with four active lines and completed ports. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (2) The latest performance deck credits one creative for net contribution from retained Coastal Collection orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) The latest performance deck credits one creative for net contribution from retained eligible playsets. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) The latest performance deck credits one creative for net fulfilled featured Apple units. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) The latest performance deck credits one creative for retained Fold8 switcher orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Count one paid and fulfilled Fold8 switcher order per eligible household if the order is kept through the return window.
- (2) The latest performance deck credits one creative for retained Soundgear Clips orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (2) The latest performance deck credits one creative for retained eligible Air Monarch IV orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. An Air Monarch IV order counts once it is paid for, fulfilled, and kept through the return window.
- (2) The latest performance deck credits one creative for retained eligible case orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (2) The latest performance deck credits one creative for unique confirmed AI factory guide downloads. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (2) The latest performance deck credits one creative for verified eligible kit requests. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the delivery-level results support it. Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (1) Use the Nashik receipt pilot to reserve the next slot. The account team wants to reuse the opening. Reconcile the assignment audit, paid receipts and rejected codes, state what can be credited to the new opening line, and give a clean comparison if needed. Count one paid receipt-verified purchase per eligible campaign code. Check the signed storefront artwork clearance for the next booking and say what must be displayed if you fund either supplied caption.
- (1) Use the Nashik receipt pilot to reserve the next slot. The treatment looks better on the dashboard. Reconcile the assignment audit, paid receipts and rejected codes, state what can be credited to the new opening line, and give a clean comparison if needed. Count one paid receipt-verified purchase per eligible campaign code. Check the signed storefront artwork clearance for the next booking and say what must be displayed if you fund either supplied caption.
- (1) We can run one more $125 block for Barnes & Noble. This request is to maximize the contribution from retained eligible units while preserving our service limit. Which product should lead? Calculate value using the signed contribution per qualifying unit for each product. The signed contribution terms published and effective on 2026-12-15 are $18 per qualifying unit for ad_50 and $25 for ad_51. These amounts already reflect returns and offer credits. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (1) We can run one more $125 block for Barnes & Noble. This request is to maximize the contribution from retained eligible units while preserving our service limit. Which product should lead? Calculate value using the signed contribution per qualifying unit for each product. The signed contribution terms published and effective on 2026-12-15 are $22 per qualifying unit for ad_50 and $25 for ad_51. These amounts already reflect returns and offer credits. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (1) We can run one more $125 block for Target. This request is to maximize the contribution from retained eligible units while preserving our service limit. Which product should lead? Calculate value using the signed contribution per qualifying unit for each product. The signed contribution terms published and effective on 2026-12-15 are $18 per qualifying unit for ad_09 and $25 for ad_11. These amounts already reflect returns and offer credits. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (1) We can run one more $125 block for Target. This request is to maximize the contribution from retained eligible units while preserving our service limit. Which product should lead? Calculate value using the signed contribution per qualifying unit for each product. The signed contribution terms published and effective on 2026-12-15 are $22 per qualifying unit for ad_09 and $25 for ad_11. These amounts already reflect returns and offer credits. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (1) We can run one more $155 block for Bose. This request is to maximize the contribution from retained eligible units while preserving our service limit. Which product should lead? Calculate value using the signed contribution per qualifying unit for each product. The signed contribution terms published and effective on 2026-06-16 are $18 per qualifying unit for ad_123 and $25 for ad_124. These amounts already reflect returns and offer credits. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (1) We can run one more $155 block for Bose. This request is to maximize the contribution from retained eligible units while preserving our service limit. Which product should lead? Calculate value using the signed contribution per qualifying unit for each product. The signed contribution terms published and effective on 2026-06-16 are $22 per qualifying unit for ad_123 and $25 for ad_124. These amounts already reflect returns and offer credits. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (1) We need a London Cadbury Secret Santa placement that works without sound. Check the signed production note against what is actually visible in the first seconds. Which version is bookable, and which on-screen wording must be retained? A claim counts after an eligible participant receives confirmation that their bar will be sent.
- (1) We need to book the Renault dealer-calendar placement in Greater London today. Compare the copy and artwork of both apparently eligible units to the signed conditions. Which one can be reserved, and what exact cue belongs in future dealer-calendar artwork? Count one attended test drive in the featured electric trim per eligible business.
- (2) Where would the next spend be backed by the most efficient qualified delivery for confirmed free-gift claims? Explain which breakdown matters. A gift claim counts once an eligible participant receives confirmation that their bar will be sent.
- (2) Where would the next spend be backed by the most efficient qualified delivery for eligible attributed first app opens? Explain which breakdown matters. Count one eligible first app open following a new install attributed to the ad.
- (2) Where would the next spend be backed by the most efficient qualified delivery for first completed eligible trade-in estimates? Explain which breakdown matters. Count the first completed trade-in estimate for a supported device and condition.
- (2) Where would the next spend be backed by the most efficient qualified delivery for first paid delivered eligible app orders? Explain which breakdown matters. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) Where would the next spend be backed by the most efficient qualified delivery for first submitted reviews of passing agent changes? Explain which breakdown matters. Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (2) Where would the next spend be backed by the most efficient qualified delivery for first verified assigned workflows after install? Explain which breakdown matters. Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (2) Where would the next spend be backed by the most efficient qualified delivery for first verified two-channel cross-posts? Explain which breakdown matters. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (2) Where would the next spend be backed by the most efficient qualified delivery for fulfilled featured multipack orders? Explain which breakdown matters. Count each paid order for the featured multipack once it is fulfilled.
- (2) Where would the next spend be backed by the most efficient qualified delivery for fulfilled first grocery orders? Explain which breakdown matters. Count one paid and fulfilled first grocery order per eligible customer.
- (2) Where would the next spend be backed by the most efficient qualified delivery for fulfilled paid featured-drink orders? Explain which breakdown matters. Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (2) Where would the next spend be backed by the most efficient qualified delivery for households with four active lines and completed ports? Explain which breakdown matters. Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (2) Where would the next spend be backed by the most efficient qualified delivery for net contribution from retained Coastal Collection orders? Explain which breakdown matters. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) Where would the next spend be backed by the most efficient qualified delivery for net contribution from retained eligible playsets? Explain which breakdown matters. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) Where would the next spend be backed by the most efficient qualified delivery for net fulfilled featured Apple units? Explain which breakdown matters. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) Where would the next spend be backed by the most efficient qualified delivery for receipt-verified eligible in-store purchases? Explain which breakdown matters. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (2) Where would the next spend be backed by the most efficient qualified delivery for retained Soundgear Clips orders? Explain which breakdown matters. Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (2) Where would the next spend be backed by the most efficient qualified delivery for retained orders containing a featured Creme Bar? Explain which breakdown matters. Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (2) Where would the next spend be backed by the most efficient qualified delivery for unique confirmed AI factory guide downloads? Explain which breakdown matters. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (2) Where would the next spend be backed by the most efficient qualified delivery for unique intended PDF downloads? Explain which breakdown matters. Credit one download per eligible person when delivery of the guide advertised to them is confirmed.
- (2) Where would the next spend be backed by the most efficient qualified delivery for verified eligible kit requests? Explain which breakdown matters. Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (2) Where would the next spend be backed by the most efficient qualified delivery for verified first published working projects? Explain which breakdown matters. Count one first published project per builder after its URL and prescribed workflow are verified.
- (2) Where would the next spend be backed by the most efficient qualified delivery for verified first sandbox campaigns published? Explain which breakdown matters. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (1) Which GitHub creative can we extend for developers in the Northeast? The practice workspace quality floor governs eligibility. Then rank on cost per verified first assigned workflow after an attributed install. The audited rate must be at least 82%. Divide audited first workflow starts in the developer’s assigned practice organization by all audited first workflow starts after attributed installs. The audit includes starts that never reach verification.
- (1) Which Northeast Creme Bar placement offers the larger positive contribution on retained baskets? Finance signed the economics for both options. Use the published offer credit and media cost, and apply the substitution ceiling before ranking. Count one paid and fulfilled order when it still contains an eligible featured Creme Bar after returns and substitutions. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) Which Postman guide ad can we reserve against the signed US audience audit today? Rank ads that pass the floor by cost per confirmed intended-guide download. The general and finance guides each count only when the advertised PDF is delivered once to an eligible person. The audited rate must be at least 84%. Divide audited successful PDF deliveries to people whose role fits the advertised guide by all audited successful PDF deliveries. The audit combines role verification with the guide’s audience list. It excludes failed deliveries from the denominator.
- (2) Which additional spend can we actually use for attended eligible Kangoo E-Tech test drives before the next operating cutoff? Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (2) Which additional spend can we actually use for eligible attributed first app opens before the next operating cutoff? Count one eligible first app open following a new install attributed to the ad.
- (2) Which additional spend can we actually use for first completed eligible trade-in estimates before the next operating cutoff? Count the first completed trade-in estimate for a supported device and condition.
- (2) Which additional spend can we actually use for first fulfilled orders before the next operating cutoff? Count one first paid app order per new customer after an ad-attributed install, once a participating store fulfills it.
- (2) Which additional spend can we actually use for first submitted reviews of passing agent changes before the next operating cutoff? Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (2) Which additional spend can we actually use for first verified two-channel cross-posts before the next operating cutoff? A workspace counts once its first announcement is confirmed live on both assigned channels.
- (2) Which additional spend can we actually use for fulfilled featured multipack orders before the next operating cutoff? Count each paid order for the featured multipack once it is fulfilled.
- (2) Which additional spend can we actually use for fulfilled first app orders before the next operating cutoff? Use the first paid app order after an ad-attributed new install, once the order is fulfilled.
- (2) Which additional spend can we actually use for net contribution from retained Coastal Collection orders before the next operating cutoff? Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) Which additional spend can we actually use for net contribution from retained eligible playsets before the next operating cutoff? Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) Which additional spend can we actually use for net fulfilled featured Apple units before the next operating cutoff? Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) Which additional spend can we actually use for retained Fold8 switcher orders before the next operating cutoff? Count one paid and fulfilled Fold8 switcher order per eligible household if the order is kept through the return window.
- (2) Which additional spend can we actually use for retained Soundgear Clips orders before the next operating cutoff? Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (2) Which additional spend can we actually use for retained eligible Air Monarch IV orders before the next operating cutoff? An Air Monarch IV order counts once it is paid for, fulfilled, and kept through the return window.
- (2) Which additional spend can we actually use for retained eligible case orders before the next operating cutoff? Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (2) Which additional spend can we actually use for retained orders containing a featured Creme Bar before the next operating cutoff? Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (2) Which additional spend can we actually use for unique confirmed AI factory guide downloads before the next operating cutoff? Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (2) Which creative earns the next $120 when the client is optimizing for first paid delivered eligible app orders and caps the first-order delivery failure rate at 10%? A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) Which creative earns the next $120 when the client is optimizing for verified first sandbox campaigns published and caps the first sandbox publish failure rate at 10%? Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (2) Which creative earns the next $125 when the client is optimizing for first submitted reviews of passing agent changes and caps the first exercise test failure rate at 12%? Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (2) Which creative earns the next $125 when the client is optimizing for net contribution from retained eligible playsets and caps the late gift delivery rate at 8%? Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) Which creative earns the next $125 when the client is optimizing for net fulfilled featured Apple units and caps the late gift fulfillment rate at 6%? Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) Which creative earns the next $130 when the client is optimizing for attended qualified demos and caps the qualified demo no-show rate at 20%? Count one attended Token Spend Management demo per qualifying company.
- (2) Which creative earns the next $130 when the client is optimizing for first verified assigned workflows after install and caps the workflow verification failure rate at 12%? Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (2) Which creative earns the next $130 when the client is optimizing for fulfilled first app orders and caps the seven-day uninstall rate at 10%? Use the first paid app order after an ad-attributed new install, once the order is fulfilled.
- (2) Which creative earns the next $135 when the client is optimizing for fulfilled paid featured-drink orders and caps the paid pickup cancellation rate at 8%? Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (2) Which creative earns the next $140 when the client is optimizing for first completed assigned test-mode checkouts and caps the live-mode misrouting rate at 2%? Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (2) Which creative earns the next $140 when the client is optimizing for unique intended PDF downloads and caps the failed guide delivery rate at 8%? Credit one download per eligible person when delivery of the guide advertised to them is confirmed.
- (2) Which creative earns the next $145 when the client is optimizing for fulfilled featured multipack orders and caps the stock-related cancellation rate at 8%? Count each paid order for the featured multipack once it is fulfilled.
- (2) Which creative earns the next $145 when the client is optimizing for verified first published working projects and caps the post-publish verification failure rate at 10%? Count one first published project per builder after its URL and prescribed workflow are verified.
- (2) Which creative earns the next $150 when the client is optimizing for receipt-verified eligible in-store purchases and caps the invalid campaign-code rate at 10%? Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (2) Which creative earns the next $155 when the client is optimizing for attended eligible Kangoo E-Tech test drives and caps the dealer no-show rate at 18%? Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (2) Which creative earns the next $155 when the client is optimizing for first completed eligible trade-in estimates and caps the invalid estimate rate at 8%? Count the first completed trade-in estimate for a supported device and condition.
- (2) Which creative earns the next $155 when the client is optimizing for net contribution from retained Coastal Collection orders and caps the Coastal Collection return rate at 8%? Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) Which creative earns the next $160 when the client is optimizing for fulfilled first grocery orders and caps the substitution rate at 10%? Count one paid and fulfilled first grocery order per eligible customer.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Does moving the first-order cue earlier reduce low-intent installs? Placement approval requires the shipped creative to use early-access drop wording and visual. Use the first paid app order after an ad-attributed new install, once the order is fulfilled.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Does moving the first-order cue earlier reduce low-intent installs? Placement approval requires the shipped creative to use first app order browsing wording and visual. Use the first paid app order after an ad-attributed new install, once the order is fulfilled.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should holiday pickup availability lead the ad? Placement approval requires the shipped creative to use AirPods Max 2 creative. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should holiday pickup availability lead the ad? Placement approval requires the shipped creative to use Apple Watch close-up. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should retailer availability appear before the festive montage? Placement approval requires the shipped creative to use festive get-together multipack video. Count each paid order for the featured multipack once it is fulfilled.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should retailer availability appear before the festive montage? Placement approval requires the shipped creative to use weekend retailer availability multipack video. Count each paid order for the featured multipack once it is fulfilled.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should the draft-to-publish step appear before the high-level benefit? Placement approval requires the shipped creative to use first sandbox publish walkthrough copy. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should the draft-to-publish step appear before the high-level benefit? Placement approval requires the shipped creative to use views-without-conversions creative and copy. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should the instruction point to the preview and both publishing statuses? Placement approval requires the shipped creative to use calendar-first text proof with no checklist. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should the instruction point to the preview and both publishing statuses? Placement approval requires the shipped creative to use scheduled-post preview wording with checklist. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should the sizing guide show its audience more explicitly? Placement approval requires the shipped creative to use AI factory build and infrastructure guide message. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should the sizing guide show its audience more explicitly? Placement approval requires the shipped creative to use cost and capacity sizing guide message. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would a delivery promise callout help late gift shoppers? Placement approval requires the shipped creative to use Country Home play-focused creative. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would a delivery promise callout help late gift shoppers? Placement approval requires the shipped creative to use Cozy Cottage unboxing or gift-focused copy. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would explaining the first session more plainly improve verified opens? Placement approval requires the shipped creative to use Battle Royale first-session explainer. Count one eligible first app open following a new install attributed to the ad.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would explaining the first session more plainly improve verified opens? Placement approval requires the shipped creative to use football-season first-app-session explainer. Count one eligible first app open following a new install attributed to the ad.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would putting actual sku availability before the collection message help? Placement approval requires the shipped creative to use Coastal Collection open-ear earbuds still. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would putting actual sku availability before the collection message help? Placement approval requires the shipped creative to use QuietComfort Coastal Collection headphones creative. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would showing the correct parlour name first reduce location errors? Placement approval requires the shipped creative to use Panchvati, Nashik parlour wording and storefront creative. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would showing the correct parlour name first reduce location errors? Placement approval requires the shipped creative to use Parbhani participating parlour wording and storefront creative. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
### Generalized question patterns
- (2) A Northeast retail partner wants one Hershey’s Creme Bar creative for the next placement. Match the delivered opening to the approved context, then tell the partner what the finished A/B result supports and what to test next. Count a paid fulfilled basket only while it retains an eligible featured Creme Bar after returns and substitutions. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for attended qualified demos? Use <ID> as the reference extract for this review. Count one attended Token Spend Management demo per qualifying company.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for eligible attributed first app opens? Use <ID> as the reference extract for this review. Count one eligible first app open following a new install attributed to the ad.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for first completed eligible trade-in estimates? Use <ID> as the reference extract for this review. Count the first completed trade-in estimate for a supported device and condition.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for first submitted reviews of passing agent changes? Use <ID> as the reference extract for this review. Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for first verified assigned workflows after install? Use <ID> as the reference extract for this review. Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for first verified two-channel cross-posts? Use <ID> as the reference extract for this review. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for fulfilled featured multipack orders? Use <ID> as the reference extract for this review. Count each paid order for the featured multipack once it is fulfilled.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for fulfilled first app orders? Use <ID> as the reference extract for this review. Use the first paid app order after an <ID> new install, once the order is fulfilled.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for fulfilled first grocery orders? Use <ID> as the reference extract for this review. Count one paid and fulfilled first grocery order per eligible customer.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for households with four active lines and completed ports? Use <ID> as the reference extract for this review. Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for net contribution from retained Coastal Collection orders? Use <ID> as the reference extract for this review. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for net contribution from retained eligible playsets? Use <ID> as the reference extract for this review. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for receipt-verified eligible in-store purchases? Use <ID> as the reference extract for this review. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for retained eligible case orders? Use <ID> as the reference extract for this review. Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for retained orders containing a featured Creme Bar? Use <ID> as the reference extract for this review. Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for unique confirmed AI factory guide downloads? Use <ID> as the reference extract for this review. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for verified eligible kit requests? Use <ID> as the reference extract for this review. Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for verified first published working projects? Use <ID> as the reference extract for this review. Count one first published project per builder after its URL and prescribed workflow are verified.
- (2) A past campaign report looks stronger. Does it give us a usable benchmark for this client, and where should we spend for verified first sandbox campaigns published? Use <ID> as the reference extract for this review. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (2) AT&T is seeing interest from households that may have fewer than four eligible phones. Recommend a test that could qualify them earlier. Use the mature evidence to fund the approved rollout placements in Dallas–Fort Worth and Houston up to their applicable caps. Assess a separate test slot in Dallas–Fort Worth using the balance after those rollout allocations. A useful comparison requires at least $<N> of media per arm. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (2) AT&T needs a Dallas–Fort Worth four-line placement after the inventory handoff. Compare what the two delivered cuts actually show, reconcile the account terms, and decide what to reserve. Explain the historical result and design a useful next test. Credit one household after four eligible lines are active and the required transfers finish within seven days of the ad click. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) CHAGEE wants to know whether a larger product crop helps people place and collect an oolong tiramisu drink order. Design a test for the next pickup flight. Use the mature evidence to fund the approved rollout placements in Los Angeles and Orange County up to their applicable caps. Assess a separate test slot in Los Angeles using the balance after those rollout allocations. A useful comparison requires at least $<N> of media per arm. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (2) California has a proposed change to the Nike size message. Use the completed comparison and the latest returns review to decide what goes live, and say what the test supports even if the better sales result cannot ship. If needed, propose one way to reduce the return risk in a follow-up. Count one kept eligible Air Monarch IV order after the return window.
- (2) California has one Air Monarch IV placement under a retailer inventory reservation. Match the current handoff to the actual shoe still before choosing a budget plan. Explain the result of the completed test and propose a next edit that preserves the approved SKU presentation. Count one paid and fulfilled eligible Air Monarch IV order once it is retained after the returns window. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) Can we commit the last $<N> today? The client needs eligible attributed first app opens and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count one eligible first app open following a new install attributed to the ad.
- (2) Can we commit the last $<N> today? The client needs first completed eligible trade-in estimates and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count the first completed trade-in estimate for a supported device and condition.
- (2) Can we commit the last $<N> today? The client needs first fulfilled orders and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count one first paid app order per new customer after an <ID> install, once a participating store fulfills it.
- (2) Can we commit the last $<N> today? The client needs first paid delivered eligible app orders and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) Can we commit the last $<N> today? The client needs first verified assigned workflows after install and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (2) Can we commit the last $<N> today? The client needs fulfilled featured multipack orders and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count each paid order for the featured multipack once it is fulfilled.
- (2) Can we commit the last $<N> today? The client needs fulfilled first app orders and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Use the first paid app order after an <ID> new install, once the order is fulfilled.
- (2) Can we commit the last $<N> today? The client needs fulfilled first grocery orders and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count one paid and fulfilled first grocery order per eligible customer.
- (2) Can we commit the last $<N> today? The client needs net contribution from retained Coastal Collection orders and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) Can we commit the last $<N> today? The client needs net contribution from retained eligible playsets and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) Can we commit the last $<N> today? The client needs net fulfilled featured Apple units and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) Can we commit the last $<N> today? The client needs receipt-verified eligible in-store purchases and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (2) Can we commit the last $<N> today? The client needs retained Fold8 switcher orders and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count one paid and fulfilled Fold8 switcher order per eligible household if the order is kept through the return window.
- (2) Can we commit the last $<N> today? The client needs retained Soundgear Clips orders and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (2) Can we commit the last $<N> today? The client needs retained eligible Air Monarch IV orders and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. An Air Monarch IV order counts once it is paid for, fulfilled, and kept through the return window.
- (2) Can we commit the last $<N> today? The client needs retained eligible case orders and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (2) Can we commit the last $<N> today? The client needs retained orders containing a featured Creme Bar and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (2) Can we commit the last $<N> today? The client needs unique intended PDF downloads and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Credit one download per eligible person when delivery of the guide advertised to them is confirmed.
- (2) Can we commit the last $<N> today? The client needs verified eligible kit requests and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (2) Can we commit the last $<N> today? The client needs verified first sandbox campaigns published and wants a plan before the booking deadline. Require at least <N> confirmed outcomes before funding an unproven option. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (2) Can we use Anker soundcore to set an engagement target for the next creative test? Which client spend still makes sense for retained Soundgear Clips orders? Use <ID> as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (2) Can we use Best Buy to set an engagement target for the next creative test? Which client spend still makes sense for net fulfilled featured Apple units? Use <ID> as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) Can we use Dunkin’ to set an engagement target for the next creative test? Which client spend still makes sense for first fulfilled orders? Use <ID> as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count one first paid app order per new customer after an <ID> install, once a participating store fulfills it.
- (2) Can we use Gong cha Vietnam to set an engagement target for the next creative test? Which client spend still makes sense for fulfilled paid featured-drink orders? Use <ID> as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (2) Can we use Google Pixel to set an engagement target for the next creative test? Which client spend still makes sense for retained Fold8 switcher orders? Use <ID> as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count one paid and fulfilled Fold8 switcher order per eligible household if the order is kept through the return window.
- (2) Can we use Lindt to set an engagement target for the next creative test? Which client spend still makes sense for confirmed free-gift claims? Use <ID> as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. A gift claim counts once an eligible participant receives confirmation that their bar will be sent.
- (2) Can we use Meesho to set an engagement target for the next creative test? Which client spend still makes sense for first paid delivered eligible app orders? Use <ID> as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) Can we use New Balance to set an engagement target for the next creative test? Which client spend still makes sense for retained eligible Air Monarch IV orders? Use <ID> as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. An Air Monarch IV order counts once it is paid for, fulfilled, and kept through the return window.
- (2) Can we use Square to set an engagement target for the next creative test? Which client spend still makes sense for first completed assigned <ID> checkouts? Use <ID> as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (2) DailyObjects wants buyers to check their phone model before picking a colour. What A/B test would show whether leading with compatibility helps? Use the mature evidence to fund the approved rollout placements in Mumbai and Delhi NCR up to their applicable caps. Assess a separate test slot in Mumbai using the balance after those rollout allocations. A useful comparison requires at least $<N> of media per arm plus a one-time $<N> setup fee. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (2) Decide whether Texas should finance the newer LinkedIn sandbox ad for the next enrollment. Reconstruct the assigned-arm readout and verify what has actually passed the first-publication check. Say how to revise the comparison or what to wait for if the edit is not ready. Count one first sandbox campaign that passes publication verification per eligible marketer.
- (2) Fanout wants first-time workspaces to publish to both channels. Recommend a text-only A/B test for the workspace prompt. Use the mature evidence to fund the approved rollout placements in US Eastern and US Pacific up to their applicable caps. Assess a separate test slot in US Eastern using the balance after those rollout allocations. A useful comparison requires at least $<N> of media per arm. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (2) Flipkart wants to know whether the Telugu version earned better first-order results in Hyderabad. Where should the next budget go, and what can the team credit to the translation? A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) For the Northeast GitHub exercise, reconstruct the opening-line experiment before we assign the next spend. Does the new line improve verified completion for this cohort, and what part of the design would you change if the evidence is inconclusive? Credit a developer’s first verified result for the assigned workflow after installation.
- (2) How should we split $<N> across the two approved markets for eligible attributed first app opens? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘would explaining the first session more plainly improve verified opens?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count one eligible first app open following a new install attributed to the ad.
- (2) How should we split $<N> across the two approved markets for first completed eligible trade-in estimates? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘would a more explicit model check avoid low-quality starts?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count the first completed trade-in estimate for a supported device and condition.
- (2) How should we split $<N> across the two approved markets for fulfilled featured multipack orders? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘should retailer availability appear before the festive montage?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count each paid order for the featured multipack once it is fulfilled.
- (2) How should we split $<N> across the two approved markets for fulfilled first app orders? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘does moving the first-order cue earlier reduce low-intent installs?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Use the first paid app order after an <ID> new install, once the order is fulfilled.
- (2) How should we split $<N> across the two approved markets for fulfilled first grocery orders? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘should the ZIP availability check appear before the basket example?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count one paid and fulfilled first grocery order per eligible customer.
- (2) How should we split $<N> across the two approved markets for retained Fold8 switcher orders? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘would showing the exact workflow earlier change qualified orders?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count one paid and fulfilled Fold8 switcher order per eligible household if the order is kept through the return window.
- (2) How should we split $<N> across the two approved markets for retained Soundgear Clips orders? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘can the first shot show the ear fit while holding the use case fixed?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (2) How should we split $<N> across the two approved markets for retained orders containing a featured Creme Bar? Say whether the proposed creative comparison should affect today’s spend. The draft creative question is ‘could an isolated first-flavor shot improve qualified orders?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (2) IKEA has $<N> left for eligible New York City anchoring kit requests. The delivery dashboard has a newer result than the eligibility team’s signed seven-day reconciliation. The account counts one eligible request per household within seven days. For each delivery, the latest signed seven-day reconciliation available at the cutoff replaces earlier signed snapshots. A dashboard export marked operational can help explain demand. Which creative should get the money, and which reported counts support the plan? Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (2) IKEA has a single New York wall-anchoring placement under review. Inspect the delivered safety artwork and apply the current trafficking note. State what the existing comparison supports and a next edit that can be tested inside the clearance. Count each eligible wall-anchoring kit request once after fulfillment confirms it. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) JBL has one California open-ear placement. Look at the framing of the actual clips against the latest inventory note. Which version can we buy, what did the completed trial establish, and how would you test a single creative edit next? Count an eligible Soundgear Clips order once it is paid, fulfilled, and kept through the return window. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) Nike wants more first purchases to stay sold after the returns window. Propose a test that gives buyers a size cue earlier. Use the mature evidence to fund the approved rollout placements in California and New York up to their applicable caps. Assess a separate test slot in California using the balance after those rollout allocations. A useful comparison requires at least $<N> of media per arm plus a one-time $<N> setup fee. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. An Air Monarch IV order counts once it is paid for, fulfilled, and kept through the return window.
- (2) Postman needs one guide placement for its US engineering audience. The two thumbnails look almost the same at a glance. Inspect their covers and the active handoff, explain the completed comparison, and propose a clean audience-message test. Credit the first successful delivery of the exact guide advertised to each eligible person. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) Ramp wants more qualified demo attendees from finance teams. Design a comparison that tests whether a concrete cost-ownership example makes the offer clearer. Use the mature evidence to fund the approved rollout placements in Northeast and West Coast up to their applicable caps. Assess a separate test slot in Northeast using the balance after those rollout allocations. A useful comparison requires at least $<N> of media per arm plus a one-time $<N> setup fee. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. Count one attended Token Spend Management demo per qualifying company.
- (2) Renault wants small-fleet buyers to arrive for the right electric van at a participating dealer. Recommend an A/B test of a clearer booking cue. Use the mature evidence to fund the approved rollout placements in Greater London and West Midlands up to their applicable caps. Assess a separate test slot in Greater London using the balance after those rollout allocations. A useful comparison requires at least $<N> of media per arm. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (2) Review the A/B report for fulfilled featured multipack orders. Can the team apply the proposed creative edit in Greater London before the next flight? Count each paid order for the featured multipack once it is fulfilled.
- (2) Review the A/B report for fulfilled first app orders. Can the team apply the proposed creative edit in Colorado before the next flight? Use the first paid app order after an <ID> new install, once the order is fulfilled.
- (2) Review the A/B report for fulfilled first grocery orders. Can the team apply the proposed creative edit in Atlanta before the next flight? Count one paid and fulfilled first grocery order per eligible customer.
- (2) Review the A/B report for net contribution from retained Coastal Collection orders. Can the team apply the proposed creative edit in New York before the next flight? Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) Review the A/B report for net contribution from retained eligible playsets. Can the team apply the proposed creative edit in Northeast before the next flight? Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) Review the A/B report for net fulfilled featured Apple units. Can the team apply the proposed creative edit in Twin Cities before the next flight? Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) Review the A/B report for retained Soundgear Clips orders. Can the team apply the proposed creative edit in California before the next flight? Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (2) Review the A/B report for retained eligible case orders. Can the team apply the proposed creative edit in Mumbai before the next flight? Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (2) Review the A/B report for retained orders containing a featured Creme Bar. Can the team apply the proposed creative edit in Northeast before the next flight? Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (2) Samsung has a strong Fold8 challenger result. Decide which version earns the next California booking and which part of the gain can be carried forward. Use the experiment delivery and household eligibility audit to specify any rerun. Count the first paid and fulfilled switcher order still kept after the return window, once per eligible household.
- (2) Seattle is reopening its pickup placement. Which of the delivered Starbucks cuts should run next, and what did the comparison actually establish? Check what played in the placement and the current creative handoff. Credit one first paid app order after an attributed new install, once a participating store fulfills it. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) Seattle needs one version of the Starbucks pickup ad for the next booking. Review the two delivery blocks behind the reported caption lift. Can we credit the new opening and promote it, or does the next test need a different assignment? Count the first paid app order from an attributed new install only when a participating store fulfills it.
- (2) Stripe must commit today’s budget for the US Eastern Payment Link rollout. Both English and Spanish arms used the same video. Find the latest routing audit for the Spanish delivery. It covers a fixed <N>-checkout cohort: <N> have been adjudicated and two are unresolved. The reconciler confirmed that each unresolved checkout can add at most one misroute and that the denominator stays <N>. The audit handoff records <N> misroutes among the <N> adjudicated checkouts. Require the Spanish variant’s worst-case rate to be at or below the <N>% limit before spending today. For today’s authorization, assume no new reports after the request cutoff. Report the best- and worst-case rates, the most additional misroutes the option can tolerate, and what evidence would change your decision. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (2) Stripe needs one US Eastern Payment Link placement. Compare the video viewers received with the current account clearance, then separate the A/B result from the effect of any single element. Give a controlled follow-up for the approved version. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) The Atlanta grocery account needs one approved first-basket creative. The archive includes masters with shared footage. Inspect the served playback windows and the latest handoff. Explain what ran, what the trial measured, and a clean next test for the placement. Count the first paid and fulfilled grocery order once per eligible customer. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) The California Fold8 team wants to renew one of the two edits actually shown to switchers. Check the video playback window and check the current brief for the placement. How much of the observed lift can the team use, and what should a follow-up isolate? Count one paid, fulfilled Fold8 switcher order per eligible household after the returns window. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) The California trade-in placement needs one existing iPhone render. Check the actual product image against the active inventory requirement, summarize the past readout, and suggest a controlled next test. Count one verified trade-in estimate for an eligible model and condition according to the request. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) The Hyderabad account has two near-identical first-order assets. Check the actual delivered message and the current placement handoff before releasing the budget. State what the comparison supports and a useful next test inside the approved language. Credit one first app order once it is paid, delivered, and eligible for the campaign. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) The Northeast Cursor account is choosing which starter exercise promo can be booked. Check the portion viewers saw and the current production clearance. Interpret the existing experiment and propose one change the client could actually test. Count one first submitted review of the assigned agent change after it passes the starter tests. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) The Northeast GitHub Copilot exercise has an available creative slot. Reconcile the served cut with the live brief, summarize the completed comparison, and propose a clean next edit that keeps the required screen. Credit the first verified assigned workflow result after installation, once per eligible developer. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) The Northeast Lovable account must reserve one workspace creative. The edits came from the same master, so check the portion that actually ran and the current handoff. Explain what the readout supports and give a follow-up test for the eligible edit. Credit the first qualifying project publication after the assigned starter workflow works and the published URL is verified. Decide what can go live today and cite the specific timestamp, image detail, or line of copy. Report both completed arms and what actually changed. Propose one follow-up A/B test on the rollout-ready creative. Keep the currently approved cue, audience, placement, offer, destination, and CTA fixed wherever they are not the single proposed change.
- (2) The account team credits a single creative edit for the improvement in attended eligible Kangoo E-Tech test drives. What can we claim and where could we repeat it? Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (2) The account team credits a single creative edit for the improvement in attended qualified demos. What can we claim and where could we repeat it? Count one attended Token Spend Management demo per qualifying company.
- (2) The account team credits a single creative edit for the improvement in confirmed free-gift claims. What can we claim and where could we repeat it? A gift claim counts once an eligible participant receives confirmation that their bar will be sent.
- (2) The account team credits a single creative edit for the improvement in eligible attributed first app opens. What can we claim and where could we repeat it? Count one eligible first app open following a new install attributed to the ad.
- (2) The account team credits a single creative edit for the improvement in first completed assigned <ID> checkouts. What can we claim and where could we repeat it? Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (2) The account team credits a single creative edit for the improvement in first completed eligible trade-in estimates. What can we claim and where could we repeat it? Count the first completed trade-in estimate for a supported device and condition.
- (2) The account team credits a single creative edit for the improvement in first paid delivered eligible app orders. What can we claim and where could we repeat it? A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) The account team credits a single creative edit for the improvement in first submitted reviews of passing agent changes. What can we claim and where could we repeat it? Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (2) The account team credits a single creative edit for the improvement in first verified two-channel cross-posts. What can we claim and where could we repeat it? A workspace counts once its first announcement is confirmed live on both assigned channels.
- (2) The account team credits a single creative edit for the improvement in fulfilled paid featured-drink orders. What can we claim and where could we repeat it? Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (2) The account team credits a single creative edit for the improvement in households with four active lines and completed ports. What can we claim and where could we repeat it? Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (2) The account team credits a single creative edit for the improvement in unique confirmed AI factory guide downloads. What can we claim and where could we repeat it? Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (2) The account team credits a single creative edit for the improvement in unique intended PDF downloads. What can we claim and where could we repeat it? Credit one download per eligible person when delivery of the guide advertised to them is confirmed.
- (2) The account team credits a single creative edit for the improvement in verified eligible kit requests. What can we claim and where could we repeat it? Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (2) The account team credits a single creative edit for the improvement in verified first published working projects. What can we claim and where could we repeat it? Count one first published project per builder after its URL and prescribed workflow are verified.
- (2) The client asks whether to revise the next creative after a disappointing launch for attended eligible Kangoo E-Tech test drives. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for <ID> only if the current cohort has a settled count of zero. Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (2) The client asks whether to revise the next creative after a disappointing launch for attended qualified demos. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for <ID> only if the current cohort has a settled count of zero. Count one attended Token Spend Management demo per qualifying company.
- (2) The client asks whether to revise the next creative after a disappointing launch for confirmed free-gift claims. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for <ID> only if the current cohort has a settled count of zero. A gift claim counts once an eligible participant receives confirmation that their bar will be sent.
- (2) The client asks whether to revise the next creative after a disappointing launch for first completed assigned <ID> checkouts. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for <ID> only if the current cohort has a settled count of zero. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (2) The client asks whether to revise the next creative after a disappointing launch for first submitted reviews of passing agent changes. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for <ID> only if the current cohort has a settled count of zero. Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (2) The client asks whether to revise the next creative after a disappointing launch for first verified two-channel cross-posts. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for <ID> only if the current cohort has a settled count of zero. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (2) The client asks whether to revise the next creative after a disappointing launch for fulfilled paid featured-drink orders. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for <ID> only if the current cohort has a settled count of zero. Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (2) The client asks whether to revise the next creative after a disappointing launch for households with four active lines and completed ports. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for <ID> only if the current cohort has a settled count of zero. Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (2) The client asks whether to revise the next creative after a disappointing launch for unique confirmed AI factory guide downloads. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for <ID> only if the current cohort has a settled count of zero. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (2) The client asks whether to revise the next creative after a disappointing launch for verified first published working projects. What can we commit now, and what should happen to the test? Account note: Recommend a follow-up creative test for <ID> only if the current cohort has a settled count of zero. Count one first published project per builder after its URL and prescribed workflow are verified.
- (2) The client asks why announcements scheduled and the final result disagree. Where should the next $<N> go? A workspace counts once its first announcement is confirmed live on both assigned channels.
- (2) The client asks why checkout starts and gross orders and the final result disagree. Where should the next $<N> go? Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) The client asks why featured Coastal Collection orders placed and the final result disagree. Where should the next $<N> go? Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) The client asks why parlour directions taps and the final result disagree. Where should the next $<N> go? Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (2) The client asks why playset carts and orders placed and the final result disagree. Where should the next $<N> go? Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) The client asks why starter projects created and the final result disagree. Where should the next $<N> go? Count one first published project per builder after its URL and prescribed workflow are verified.
- (2) The client has $<N> left. How many dollars can go into next week’s budget to support first completed assigned <ID> checkouts, and how would you test the second variant later? The shared cap covers <ID> and <ID> together. The shared cap published and effective on <N>-<N>-<N> was $<N>. The shared cap published and effective on <N>-<N>-<N> is $<N>. The draft creative question is ‘should test mode be shown before the first payment interaction?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (2) The client has $<N> left. How many dollars can go into next week’s budget to support first paid delivered eligible app orders, and how would you test the second variant later? The shared cap covers <ID> and <ID> together. The shared cap published and effective on <N>-<N>-<N> was $<N>. The shared cap published and effective on <N>-<N>-<N> is $<N>. The draft creative question is ‘would stating PIN-code eligibility reduce mismatched clicks?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) The client has $<N> left. How many dollars can go into next week’s budget to support first submitted reviews of passing agent changes, and how would you test the second variant later? The shared cap covers <ID> and <ID> together. The shared cap published and effective on <N>-<N>-<N> was $<N>. The shared cap published and effective on <N>-<N>-<N> is $<N>. The draft creative question is ‘should the ad show a passing test result before the demo preview?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (2) The client has $<N> left. How many dollars can go into next week’s budget to support first verified assigned workflows after install, and how would you test the second variant later? The shared cap covers <ID> and <ID> together. The shared cap published and effective on <N>-<N>-<N> was $<N>. The shared cap published and effective on <N>-<N>-<N> is $<N>. The draft creative question is ‘can a result verification cue improve completed practice runs?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (2) The client has $<N> left. How many dollars can go into next week’s budget to support receipt-verified eligible in-store purchases, and how would you test the second variant later? The shared cap covers <ID> and <ID> together. The shared cap published and effective on <N>-<N>-<N> was $<N>. The shared cap published and effective on <N>-<N>-<N> is $<N>. The draft creative question is ‘would showing the correct parlour name first reduce location errors?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (2) The client has $<N> left. How many dollars can go into next week’s budget to support unique confirmed AI factory guide downloads, and how would you test the second variant later? The shared cap covers <ID> and <ID> together. The shared cap published and effective on <N>-<N>-<N> was $<N>. The shared cap published and effective on <N>-<N>-<N> is $<N>. The draft creative question is ‘should the sizing guide show its audience more explicitly?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (2) The client has $<N> left. How many dollars can go into next week’s budget to support unique intended PDF downloads, and how would you test the second variant later? The shared cap covers <ID> and <ID> together. The shared cap published and effective on <N>-<N>-<N> was $<N>. The shared cap published and effective on <N>-<N>-<N> is $<N>. The draft creative question is ‘could finance-specific examples make the right guide easier to recognize?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Credit one download per eligible person when delivery of the guide advertised to them is confirmed.
- (2) The client has $<N> left. How many dollars can go into next week’s budget to support verified first published working projects, and how would you test the second variant later? The shared cap covers <ID> and <ID> together. The shared cap published and effective on <N>-<N>-<N> was $<N>. The shared cap published and effective on <N>-<N>-<N> is $<N>. The draft creative question is ‘when should the workflow check appear in the ad?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count one first published project per builder after its URL and prescribed workflow are verified.
- (2) The client has $<N> left. How many dollars can go into next week’s budget to support verified first sandbox campaigns published, and how would you test the second variant later? The shared cap covers <ID> and <ID> together. The shared cap published and effective on <N>-<N>-<N> was $<N>. The shared cap published and effective on <N>-<N>-<N> is $<N>. The draft creative question is ‘should the draft-to-publish step appear before the high-level benefit?’ The test is awaiting approval. Give the current rollout allocation and recommend a comparison if it addresses the question. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (2) The latest performance deck credits one creative for attended qualified demos. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Count one attended Token Spend Management demo per qualifying company.
- (2) The latest performance deck credits one creative for confirmed free-gift claims. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. A gift claim counts once an eligible participant receives confirmation that their bar will be sent.
- (2) The latest performance deck credits one creative for eligible attributed first app opens. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Count one eligible first app open following a new install attributed to the ad.
- (2) The latest performance deck credits one creative for first completed assigned <ID> checkouts. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (2) The latest performance deck credits one creative for first paid delivered eligible app orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) The latest performance deck credits one creative for fulfilled featured multipack orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Count each paid order for the featured multipack once it is fulfilled.
- (2) The latest performance deck credits one creative for fulfilled first app orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Use the first paid app order after an <ID> new install, once the order is fulfilled.
- (2) The latest performance deck credits one creative for households with four active lines and completed ports. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (2) The latest performance deck credits one creative for net contribution from retained Coastal Collection orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) The latest performance deck credits one creative for net contribution from retained eligible playsets. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) The latest performance deck credits one creative for net fulfilled featured Apple units. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) The latest performance deck credits one creative for retained Fold8 switcher orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Count one paid and fulfilled Fold8 switcher order per eligible household if the order is kept through the return window.
- (2) The latest performance deck credits one creative for retained Soundgear Clips orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (2) The latest performance deck credits one creative for retained eligible Air Monarch IV orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. An Air Monarch IV order counts once it is paid for, fulfilled, and kept through the return window.
- (2) The latest performance deck credits one creative for retained eligible case orders. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (2) The latest performance deck credits one creative for unique confirmed AI factory guide downloads. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (2) The latest performance deck credits one creative for verified eligible kit requests. Which version should we fund, where, and how much? Account note: Use the available room in each approved market where the <ID> results support it. Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (2) We can run one more $<N> block for Barnes & Noble. This request is to maximize the contribution from retained eligible units while preserving our service limit. Which product should lead? Calculate value using the signed contribution per qualifying unit for each product. The signed contribution terms published and effective on <N>-<N>-<N> are $<N> per qualifying unit for <ID> and $<N> for <ID>. These amounts already reflect returns and offer credits. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) We can run one more $<N> block for Bose. This request is to maximize the contribution from retained eligible units while preserving our service limit. Which product should lead? Calculate value using the signed contribution per qualifying unit for each product. The signed contribution terms published and effective on <N>-<N>-<N> are $<N> per qualifying unit for <ID> and $<N> for <ID>. These amounts already reflect returns and offer credits. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) We can run one more $<N> block for Target. This request is to maximize the contribution from retained eligible units while preserving our service limit. Which product should lead? Calculate value using the signed contribution per qualifying unit for each product. The signed contribution terms published and effective on <N>-<N>-<N> are $<N> per qualifying unit for <ID> and $<N> for <ID>. These amounts already reflect returns and offer credits. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) Where would the next spend be backed by the most efficient qualified delivery for confirmed free-gift claims? Explain which breakdown matters. A gift claim counts once an eligible participant receives confirmation that their bar will be sent.
- (2) Where would the next spend be backed by the most efficient qualified delivery for eligible attributed first app opens? Explain which breakdown matters. Count one eligible first app open following a new install attributed to the ad.
- (2) Where would the next spend be backed by the most efficient qualified delivery for first completed eligible trade-in estimates? Explain which breakdown matters. Count the first completed trade-in estimate for a supported device and condition.
- (2) Where would the next spend be backed by the most efficient qualified delivery for first paid delivered eligible app orders? Explain which breakdown matters. A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) Where would the next spend be backed by the most efficient qualified delivery for first submitted reviews of passing agent changes? Explain which breakdown matters. Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (2) Where would the next spend be backed by the most efficient qualified delivery for first verified assigned workflows after install? Explain which breakdown matters. Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (2) Where would the next spend be backed by the most efficient qualified delivery for first verified two-channel cross-posts? Explain which breakdown matters. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (2) Where would the next spend be backed by the most efficient qualified delivery for fulfilled featured multipack orders? Explain which breakdown matters. Count each paid order for the featured multipack once it is fulfilled.
- (2) Where would the next spend be backed by the most efficient qualified delivery for fulfilled first grocery orders? Explain which breakdown matters. Count one paid and fulfilled first grocery order per eligible customer.
- (2) Where would the next spend be backed by the most efficient qualified delivery for fulfilled paid featured-drink orders? Explain which breakdown matters. Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (2) Where would the next spend be backed by the most efficient qualified delivery for households with four active lines and completed ports? Explain which breakdown matters. Credit one eligible household when four distinct lines are active and the required transfers are complete within seven days of the ad click.
- (2) Where would the next spend be backed by the most efficient qualified delivery for net contribution from retained Coastal Collection orders? Explain which breakdown matters. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) Where would the next spend be backed by the most efficient qualified delivery for net contribution from retained eligible playsets? Explain which breakdown matters. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) Where would the next spend be backed by the most efficient qualified delivery for net fulfilled featured Apple units? Explain which breakdown matters. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) Where would the next spend be backed by the most efficient qualified delivery for receipt-verified eligible in-store purchases? Explain which breakdown matters. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (2) Where would the next spend be backed by the most efficient qualified delivery for retained Soundgear Clips orders? Explain which breakdown matters. Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (2) Where would the next spend be backed by the most efficient qualified delivery for retained orders containing a featured Creme Bar? Explain which breakdown matters. Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (2) Where would the next spend be backed by the most efficient qualified delivery for unique confirmed AI factory guide downloads? Explain which breakdown matters. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (2) Where would the next spend be backed by the most efficient qualified delivery for unique intended PDF downloads? Explain which breakdown matters. Credit one download per eligible person when delivery of the guide advertised to them is confirmed.
- (2) Where would the next spend be backed by the most efficient qualified delivery for verified eligible kit requests? Explain which breakdown matters. Count each eligible wall-anchoring kit request once, after fulfillment confirms it.
- (2) Where would the next spend be backed by the most efficient qualified delivery for verified first published working projects? Explain which breakdown matters. Count one first published project per builder after its URL and prescribed workflow are verified.
- (2) Where would the next spend be backed by the most efficient qualified delivery for verified first sandbox campaigns published? Explain which breakdown matters. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (2) Which additional spend can we actually use for attended eligible Kangoo E-Tech test drives before the next operating cutoff? Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (2) Which additional spend can we actually use for eligible attributed first app opens before the next operating cutoff? Count one eligible first app open following a new install attributed to the ad.
- (2) Which additional spend can we actually use for first completed eligible trade-in estimates before the next operating cutoff? Count the first completed trade-in estimate for a supported device and condition.
- (2) Which additional spend can we actually use for first fulfilled orders before the next operating cutoff? Count one first paid app order per new customer after an <ID> install, once a participating store fulfills it.
- (2) Which additional spend can we actually use for first submitted reviews of passing agent changes before the next operating cutoff? Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (2) Which additional spend can we actually use for first verified two-channel cross-posts before the next operating cutoff? A workspace counts once its first announcement is confirmed live on both assigned channels.
- (2) Which additional spend can we actually use for fulfilled featured multipack orders before the next operating cutoff? Count each paid order for the featured multipack once it is fulfilled.
- (2) Which additional spend can we actually use for fulfilled first app orders before the next operating cutoff? Use the first paid app order after an <ID> new install, once the order is fulfilled.
- (2) Which additional spend can we actually use for net contribution from retained Coastal Collection orders before the next operating cutoff? Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) Which additional spend can we actually use for net contribution from retained eligible playsets before the next operating cutoff? Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) Which additional spend can we actually use for net fulfilled featured Apple units before the next operating cutoff? Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) Which additional spend can we actually use for retained Fold8 switcher orders before the next operating cutoff? Count one paid and fulfilled Fold8 switcher order per eligible household if the order is kept through the return window.
- (2) Which additional spend can we actually use for retained Soundgear Clips orders before the next operating cutoff? Count paid, fulfilled Soundgear Clips orders that customers keep through the return window.
- (2) Which additional spend can we actually use for retained eligible Air Monarch IV orders before the next operating cutoff? An Air Monarch IV order counts once it is paid for, fulfilled, and kept through the return window.
- (2) Which additional spend can we actually use for retained eligible case orders before the next operating cutoff? Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window.
- (2) Which additional spend can we actually use for retained orders containing a featured Creme Bar before the next operating cutoff? Count a paid and fulfilled order only if it retains a featured Creme Bar after returns and substitutions.
- (2) Which additional spend can we actually use for unique confirmed AI factory guide downloads before the next operating cutoff? Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (2) Which creative earns the next $<N> when the client is optimizing for attended eligible Kangoo E-Tech test drives and caps the dealer no-show rate at <N>%? Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (2) Which creative earns the next $<N> when the client is optimizing for attended qualified demos and caps the qualified demo no-show rate at <N>%? Count one attended Token Spend Management demo per qualifying company.
- (2) Which creative earns the next $<N> when the client is optimizing for first completed assigned <ID> checkouts and caps the live-mode misrouting rate at <N>%? Credit the merchant’s first completed checkout on the assigned Payment Link in test mode.
- (2) Which creative earns the next $<N> when the client is optimizing for first completed eligible trade-in estimates and caps the invalid estimate rate at <N>%? Count the first completed trade-in estimate for a supported device and condition.
- (2) Which creative earns the next $<N> when the client is optimizing for first paid delivered eligible app orders and caps the first-order delivery failure rate at <N>%? A first app order counts after an attributed ad click if the order is paid, delivered, and eligible.
- (2) Which creative earns the next $<N> when the client is optimizing for first submitted reviews of passing agent changes and caps the first exercise test failure rate at <N>%? Credit one review per eligible developer once the assigned change passes the tests and they submit the review.
- (2) Which creative earns the next $<N> when the client is optimizing for first verified assigned workflows after install and caps the workflow verification failure rate at <N>%? Count the first assigned workflow after an attributed new install if its output matches the expected result.
- (2) Which creative earns the next $<N> when the client is optimizing for fulfilled featured multipack orders and caps the stock-related cancellation rate at <N>%? Count each paid order for the featured multipack once it is fulfilled.
- (2) Which creative earns the next $<N> when the client is optimizing for fulfilled first app orders and caps the seven-day uninstall rate at <N>%? Use the first paid app order after an <ID> new install, once the order is fulfilled.
- (2) Which creative earns the next $<N> when the client is optimizing for fulfilled first grocery orders and caps the substitution rate at <N>%? Count one paid and fulfilled first grocery order per eligible customer.
- (2) Which creative earns the next $<N> when the client is optimizing for fulfilled paid featured-drink orders and caps the paid pickup cancellation rate at <N>%? Count a paid order for a featured tiramisu drink once it is fulfilled and count each order ID once.
- (2) Which creative earns the next $<N> when the client is optimizing for net contribution from retained Coastal Collection orders and caps the Coastal Collection return rate at <N>%? Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (2) Which creative earns the next $<N> when the client is optimizing for net contribution from retained eligible playsets and caps the late gift delivery rate at <N>%? Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (2) Which creative earns the next $<N> when the client is optimizing for net fulfilled featured Apple units and caps the late gift fulfillment rate at <N>%? Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (2) Which creative earns the next $<N> when the client is optimizing for receipt-verified eligible in-store purchases and caps the invalid campaign-code rate at <N>%? Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (2) Which creative earns the next $<N> when the client is optimizing for unique intended PDF downloads and caps the failed guide delivery rate at <N>%? Credit one download per eligible person when delivery of the guide advertised to them is confirmed.
- (2) Which creative earns the next $<N> when the client is optimizing for verified first published working projects and caps the post-publish verification failure rate at <N>%? Count one first published project per builder after its URL and prescribed workflow are verified.
- (2) Which creative earns the next $<N> when the client is optimizing for verified first sandbox campaigns published and caps the first sandbox publish failure rate at <N>%? Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (1) A Hershey’s Northeast retail partner has approved one Creme Bar placement. Use the signed basket contribution, offer credit and media cost to choose which version to reserve, while protecting the featured bar substitution rate. Count one paid and fulfilled order if it retains a featured Creme Bar after returns and substitutions. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) A Secret Santa placement has opened in Greater London. Use the live production sign-off and the actual footage to decide which current cut can run. Explain what you would keep in a shorter version. Count only eligible gift claims confirmed for dispatch.
- (1) AT&T can book just one activation block in Dallas–Fort Worth. Which produces more completed four-line households before the cutoff for this offer? Use the signed block quotes and keep the household transfer-failure ceiling. Credit one eligible household when four distinct lines are active and required transfers finish within seven days of the ad click. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) Amazon Grocery wants the bigger contribution from its next Atlanta first-order placement. Check the signed per-basket contribution and the per-order offer credit as well as the approved substitution rate. Count one paid and fulfilled first grocery order per eligible customer. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) Approve the next IKEA bookings in New York City and Chicago, then tell us whether the balance can buy the model-check opening test in New York City. Use the current signed quote, with the setup and settlement included, and give the decision if the January <N> result deadline cannot be met. Only confirmed fulfilled requests for eligible dresser models count.
- (1) Before releasing the US Eastern Stripe budget, confirm whether either ad clears the first-attempt routing requirement. Spend only if both safety checks pass. Among approved ads, prefer lower cost per merchant’s first completed checkout on the assigned <ID> link. The audited rate must be at least <N>%. Divide audited merchants whose first checkout attempt used their assigned <ID> link by all audited merchants who attempted a checkout. A corrected retry can count as an eventual qualifying checkout but cannot pass this first-attempt check. Require zero live-mode misroutes in the separate live-mode routing review. The first-attempt floor and the zero-misroute requirement apply separately.
- (1) Build tomorrow’s Starbucks rollout to maximize expected first fulfilled app orders with $<N> available. The signed media plan offers three fixed booking options. Seattle video: spend $<N> on <ID> in Seattle for <N> qualifying orders from <N> installs with <N> expected uninstalls. Boston text: spend $<N> on <ID> in Boston for <N> qualifying orders from <N> installs with <N> expected uninstall. Two-market bundle: spend $<N> on Seattle <ID> for <N> qualifying orders and $<N> on Boston <ID> for <N>. The bundle projects <N> uninstall from <N> Seattle installs and <N> from <N> Boston installs. Buy each option at most once. The bundle overlaps both standalone buys. The booking options and projected counts are fixed and cannot be prorated. Use the SQLite scope and current ad caps. Apply the <N>% secondary limit to the rollout using its combined projected uninstall and install counts. The signed plan uses the account-wide <N>% rate for rollout approval. State the planned counts and which option you would book. Count one first paid app order per new customer after an <ID> install, once a participating store fulfills it.
- (1) Build tomorrow’s Starbucks rollout to maximize expected first fulfilled app orders with $<N> available. The signed media plan offers three fixed booking options. Seattle video: spend $<N> on <ID> in Seattle for <N> qualifying orders from <N> installs with <N> expected uninstalls. Boston text: spend $<N> on <ID> in Boston for <N> qualifying orders from <N> installs with <N> expected uninstall. Two-market bundle: spend $<N> on Seattle <ID> for <N> qualifying orders and $<N> on Boston <ID> for <N>. The bundle projects <N> uninstall from <N> Seattle installs and <N> from <N> Boston installs. Buy each option at most once. The bundle overlaps both standalone buys. The booking options and projected counts are fixed and cannot be prorated. Use the SQLite scope and current ad caps. Apply the <N>% secondary limit to the rollout using its combined projected uninstall and install counts. There is also a <N>% uninstall cap in every funded market. State the planned counts and which option you would book. Count one first paid app order per new customer after an <ID> install, once a participating store fulfills it.
- (1) CHAGEE has one Los Angeles pickup placement and finance now cares about contribution from the whole pickup basket. Use the signed contribution terms for each ad and choose the better economic booking inside the cancellation ceiling. Count each paid featured tiramisu drink order once, after fulfillment. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) Cadbury wants the London budget to support the participating Secret Santa poster network. Check the source audit before comparing cost per confirmed gift claim. Count only eligible claims confirmed for dispatch. The audited rate must be at least <N>%. Divide audited QR sessions initiated at signed Greater London campaign posters by all audited QR sessions attributed to the ad, including sessions that never submitted a claim.
- (1) Cadbury’s Secret Santa team wants to try an earlier prompt to find a participating poster. Fund the supported London and West Midlands rollout first. Price the London video experiment from the signed production note and say whether both arms can settle by December <N>. Count a gift claim once an eligible participant receives confirmation that their bar will be sent.
- (1) Can the Postman team run a meaningful opening-copy test by the February <N> readout after funding the supported US general guide? Use the latest eligible enrollment roster and approved slot quotes. Preserve the PDF, CTA and placement. Choose the larger sample if both fit. Count one successfully delivered intended guide per eligible downloader.
- (1) Can we fill Seattle’s pickup placement without commissioning a new asset? Confirm which current version meets the signed placement note, even if the other version has more creative evidence. Suggest one wording change if we test this placement later. Count one first fulfilled paid app order per attributed new install.
- (1) Can we use Ford Pro UK to set an engagement target for the next creative test? Which client spend still makes sense for attended eligible Kangoo E-Tech test drives? Use <ID> as the reference extract for this review. Suggest one idea from the peer creative and cite the detail that inspired it. Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (1) DailyObjects is using its Mumbai budget to improve contribution on kept Stack Leatherette orders. Use the signed contribution for each form of the ad and the request’s offer credit. Which full placement can pay for itself and contribute more? Count eligible Stack Leatherette orders paid, fulfilled, and kept after the return window. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) Finance wants to reserve the Northeast Ramp follow-up before the review closes. Which supplied ad is actually eligible for that slot and what should remain in the artwork? Check the current sign-off against both the artwork and CTA. Count an attended Token Spend Management demo once per qualifying company.
- (1) For the upcoming Texas sandbox enrollment, the account team wants the highest total verified first publications from one of the offered LinkedIn blocks. Check the failure ceiling and compare the whole bookings. Credit the first verified sandbox campaign publication once per eligible organization. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) GitHub wants to fund the Northeast workflow with the lowest cost per verified first completion. Check the practice-organization audit before booking. Use its latest published snapshot even if reconciliation is pending. Count a new install’s first verified assigned workflow if its output matches the expected result. The audited rate must be at least <N>%. Divide audited first workflow starts in the developer’s assigned practice organization by all audited first workflow starts after attributed installs. The audit includes starts that never reach verification. If the latest audit is pending, defer that ad and use the settled eligible alternative if available.
- (1) Greater London Renault dealers have room for one paid media reservation. Use the signed booking windows to estimate which one is likely to bring more eligible businesses in for an attended E-Tech drive. Count one attended drive in the featured Kangoo E-Tech electric trim per eligible business. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) IKEA wants a New York City test that surfaces the eligible dresser model check before people request a free kit. Reserve the supported rollout in New York City and Chicago first. Use the signed New York placement quote to price the test and decide whether both arms can report by January <N>. Count each eligible anchoring-kit request once after fulfillment confirms it.
- (1) LA store ops has sent the final pickup availability note for CHAGEE. Which image can we put into the placement today, and what visual element should carry over to a refresh? Use the current cancellation review as well. A paid order counts once after a shop fulfills the featured tiramisu drink.
- (1) LA wants to fill a CHAGEE pickup slot with the inventory-approved product card. Identify the matching image, check the latest closed cancellation cohort, and say what we can actually reserve today. If the placement is blocked, tell the designer what to preserve for a later approved run. Credit each paid featured-drink order once after fulfillment.
- (1) LinkedIn can buy one Texas placement block for the next Campaign Manager exercise. Which signed block should it reserve to get more organizations to their first verified sandbox publish? Count each eligible organization once when its first sandbox campaign is verified as published. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) Mumbai asks which DailyObjects ad supports the stronger net contribution after offer credits and media. Compare the two signed reservations with the return ceiling and leave the money open if neither has positive value. Credit only paid and fulfilled eligible Stack Leatherette orders still kept after the return window. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) Nike wants to maximize contribution from one California Air Monarch IV booking. Reconcile the finalized order count, product mix contribution and offer credit under the current return ceiling before moving the budget. Count one retained qualifying paid and fulfilled Air Monarch IV order once its returns window has settled. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) One London Secret Santa cut brings in more confirmed gifts, but the retailer contract protects traffic from approved posters. Use the current source audit and pick the lowest-cost eligible cut, or leave the budget open if neither qualifies. Count an eligible gift claim once it is confirmed for dispatch. The audited rate must be at least <N>%. Divide audited QR sessions initiated at signed Greater London campaign posters by all audited QR sessions attributed to the ad, including sessions that never submitted a claim.
- (1) Postman needs its US general-guide rollout and an A/B design for a first line aimed at platform engineering leads. Keep the general PDF and current CTA. Use the signed test inventory, choose the largest feasible slot with a settled result by February <N>, or explain what inventory or timing change would make a trial possible. Credit the first confirmed delivery of the advertised guide per eligible person.
- (1) Postman’s acquisition lead needs to justify the next US guide buy. Minimize cost per confirmed intended-guide download among ads whose delivered guides pass the audience audit. Credit the first confirmed delivery of the version advertised to that person. The audited rate must be at least <N>%. Divide audited successful PDF deliveries to people whose role fits the advertised guide by all audited successful PDF deliveries. The audit combines role verification with the guide’s audience list. It excludes failed deliveries from the denominator.
- (1) Product wants to show DailyObjects shoppers the color choices before the fit detail. With the Mumbai slot in the current placement note, can we use the existing gallery or only the in-hand shot? Give the amount and which cards should survive a refresh. A kept eligible paid and fulfilled Stack Leatherette order is one success.
- (1) Ramp’s Northeast team is nearly out of demo slots. Reserve the ad that buys attended Token Spend Management demos most efficiently after checking whether the audited bookings reached the intended buyers. Count one attended demo per eligible company. The audited rate must be at least <N>%. Divide audited bookings from companies with at least two supported AI providers and an attending budget owner identified at booking by all audited demo bookings. This booking audit includes people who later did not attend.
- (1) Sales signed off on a minimum share of relevant companies in the booking sample. Which Northeast Ramp ad should get the next budget at the lowest cost per attended qualifying demo? Each eligible company counts once after attendance. The audited rate must be at least <N>%. Divide audited bookings from companies with at least two supported AI providers and an attending budget owner identified at booking by all audited demo bookings. This booking audit includes people who later did not attend.
- (1) Samsung can take one California Fold8 switcher booking before the return-window review. Which signed booking supports more retained orders after you check the returns ceiling? Count one paid and fulfilled Fold8 switcher order per eligible household if kept through the return window. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) Seattle has one pickup slot left. Which existing version can we book under the latest placement approval? Use the clip itself and the video segment report to recommend what to bring into the opening of a later test. Count only first paid app orders from attributed installs once a participating store fulfills them.
- (1) Seattle has two fixed Starbucks pickup bookings and can reserve only one. Pick the block expected to support the most fulfilled first app orders, within the uninstall ceiling. Count the first paid app order per new customer after an attributed install once a participating store fulfills it. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) Starbucks needs to turn one Seattle placement booking into as many fulfilled first orders as possible. Check the booked amounts and the seven-day uninstall rate before committing. Count one first paid, fulfilled app order at a participating store per attributed new install. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) Stripe needs one US Eastern Payment Link booking. Require a clean live-mode audit and a first-attempt routing audit that passes the floor. Then minimize cost per merchant’s first completed checkout on the assigned <ID> link. The audited rate must be at least <N>%. Divide audited merchants whose first checkout attempt used their assigned <ID> link by all audited merchants who attempted a checkout. A corrected retry can count as an eventual qualifying checkout but cannot pass this first-attempt check. Require zero live-mode misroutes in the separate live-mode routing review. The first-attempt floor and the zero-misroute requirement apply separately.
- (1) The Atlanta grocery team now needs a booking that justifies its spend after the first-order credit. Which full placement yields the highest positive contribution from qualifying baskets without breaching substitution limits? Credit the first paid and fulfilled grocery order once per eligible customer. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) The California Fold8 client is measured on retained switcher households this time. Choose one of the two current fixed media bookings and estimate the number of kept orders it can deliver. Credit the first paid and fulfilled eligible Fold8 switcher order per household after its return window closes. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) The California Nike team has reserved one Air Monarch IV media block. Compare the signed per-order contribution, the expected retained mix and the incentive before recommending which ad should fill it. Count an eligible paid and fulfilled Air Monarch IV order after the return window if it was kept. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) The Dallas–Fort Worth AT&T team has competing activation windows and wants the higher completed-household count for this booking. Use the fixed quotes from the live account note and check the transfer failure rate. Count one eligible household after four lines are active and required number transfers settle within seven days of the ad click. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) The Los Angeles CHAGEE pickup campaign has been asked to pay back its own media cost. Compare the signed whole-order contribution for each approved booking and say whether either is worth reserving. Credit one paid and fulfilled featured tiramisu drink order per order ID. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) The Mumbai DailyObjects team needs a recommendation for the mobile placement before trafficking. The product and caption are shared. Check the signed render and say what should stay if design creates a new still. Count only eligible Stack Leatherette orders paid, fulfilled, and kept after returns close.
- (1) The Northeast Ramp account has room for another demo push. Which paid unit would you put into the reserved placement once you reconcile the signed placement note with the actual art and button? Say what visual cue must survive a refresh. Credit one attended Token Spend Management demo per qualifying company.
- (1) The Panchvati, Nashik Amul parlour needs a rollout decision. Both arms use the same storefront image. Check the address visible in the asset and the account’s production rule before authorizing spend. A rollout ad can use confirmed Panchvati copy with a creative that shows the correct location or displays no other store address. The creative team can ship a signed placement crop before the deadline: display only the top <N>% of the image, and keep the copy and CTA unchanged. No other asset changes are approved. What can go live, and what did the historical test isolate? Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (1) The Panchvati, Nashik Amul parlour needs a rollout decision. Both arms use the same storefront image. Check the address visible in the asset and the account’s production rule before authorizing spend. A rollout ad can use confirmed Panchvati copy with a creative that shows the correct location or displays no other store address. The storefront image must run in full because production is locked until after the deadline. No alternate artwork, crop, or text-only version is approved for this flight. What can go live, and what did the historical test isolate? Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (1) The Renault client is opening a Greater London consideration slot. Use its signed creative and destination conditions to decide which existing unit to reserve. Say what the caption and button need to retain. Credit an eligible business once it attends a Kangoo E-Tech drive in the featured trim.
- (1) The Renault dealer group needs a brief for one new still-image ad for Greater London. What should a small-fleet owner see in the image, and what should the ad say? Review Renault’s existing ads and Ford Pro UK’s creative. Explain which detail is worth borrowing and how the idea might help bring buyers to an eligible Kangoo E-Tech test drive. Give your spend recommendation for the current ads separately. Count one attended Kangoo E-Tech test drive in the featured trim per eligible business.
- (1) The Renault dealer group wants more attended test drives in Greater London. Which of the two fixed reservations yields the larger qualifying count while respecting the no-show ceiling? Credit an eligible business once it attends a test drive in the featured electric trim. Book at most one complete block at its signed amount. No partial blocks. For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. Round the projected count down to a whole outcome. Use the settled historical secondary rate to check eligibility.
- (1) The Secret Santa review is on December <N>. After reserving the eligible London and West Midlands placements, can Cadbury put the poster instructions earlier in the booth cut and have a result by that review? Use the actual footage and the latest signed timeline. Only eligible gift claims confirmed for dispatch count.
- (1) Use the Nashik receipt pilot to reserve the next slot. The account team wants to reuse the opening. Reconcile the assignment audit, paid receipts and rejected codes, state what can be credited to the new opening line, and give a clean comparison if needed. Count one paid receipt-verified purchase per eligible campaign code. Check the signed storefront artwork clearance for the next booking and say what must be displayed if you fund either supplied caption.
- (1) Use the Nashik receipt pilot to reserve the next slot. The treatment looks better on the dashboard. Reconcile the assignment audit, paid receipts and rejected codes, state what can be credited to the new opening line, and give a clean comparison if needed. Count one paid receipt-verified purchase per eligible campaign code. Check the signed storefront artwork clearance for the next booking and say what must be displayed if you fund either supplied caption.
- (1) We need a London Cadbury Secret Santa placement that works without sound. Check the signed production note against what is actually visible in the first seconds. Which version is bookable, and which on-screen wording must be retained? A claim counts after an eligible participant receives confirmation that their bar will be sent.
- (1) We need to book the Renault dealer-calendar placement in Greater London today. Compare the copy and artwork of both apparently eligible units to the signed conditions. Which one can be reserved, and what exact cue belongs in future dealer-calendar artwork? Count one attended test drive in the featured electric trim per eligible business.
- (1) Which GitHub creative can we extend for developers in the Northeast? The practice workspace quality floor governs eligibility. Then rank on cost per verified first assigned workflow after an attributed install. The audited rate must be at least <N>%. Divide audited first workflow starts in the developer’s assigned practice organization by all audited first workflow starts after attributed installs. The audit includes starts that never reach verification.
- (1) Which Northeast Creme Bar placement offers the larger positive contribution on retained baskets? Finance signed the economics for both options. Use the published offer credit and media cost, and apply the substitution ceiling before ranking. Count one paid and fulfilled order when it still contains an eligible featured Creme Bar after returns and substitutions. The reservations are full-budget alternatives. Use at most one and leave the budget unallocated if neither offers positive net value. For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from total contribution. Use the settled historical secondary rate to check eligibility.
- (1) Which Postman guide ad can we reserve against the signed US audience audit today? Rank ads that pass the floor by cost per confirmed intended-guide download. The general and finance guides each count only when the advertised PDF is delivered once to an eligible person. The audited rate must be at least <N>%. Divide audited successful PDF deliveries to people whose role fits the advertised guide by all audited successful PDF deliveries. The audit combines role verification with the guide’s audience list. It excludes failed deliveries from the denominator.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Does moving the first-order cue earlier reduce low-intent installs? Placement approval requires the shipped creative to use early-access drop wording and visual. Use the first paid app order after an <ID> new install, once the order is fulfilled.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Does moving the first-order cue earlier reduce low-intent installs? Placement approval requires the shipped creative to use first app order browsing wording and visual. Use the first paid app order after an <ID> new install, once the order is fulfilled.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should holiday pickup availability lead the ad? Placement approval requires the shipped creative to use AirPods Max <N> creative. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should holiday pickup availability lead the ad? Placement approval requires the shipped creative to use Apple Watch close-up. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should retailer availability appear before the festive montage? Placement approval requires the shipped creative to use festive get-together multipack video. Count each paid order for the featured multipack once it is fulfilled.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should retailer availability appear before the festive montage? Placement approval requires the shipped creative to use weekend retailer availability multipack video. Count each paid order for the featured multipack once it is fulfilled.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should the draft-to-publish step appear before the high-level benefit? Placement approval requires the shipped creative to use first sandbox publish walkthrough copy. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should the draft-to-publish step appear before the high-level benefit? Placement approval requires the shipped creative to use views-without-conversions creative and copy. Count each eligible organization once when its first campaign is verified as published in the sandbox.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should the instruction point to the preview and both publishing statuses? Placement approval requires the shipped creative to use calendar-first text proof with no checklist. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should the instruction point to the preview and both publishing statuses? Placement approval requires the shipped creative to use scheduled-post preview wording with checklist. A workspace counts once its first announcement is confirmed live on both assigned channels.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should the sizing guide show its audience more explicitly? Placement approval requires the shipped creative to use AI factory build and infrastructure guide message. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Should the sizing guide show its audience more explicitly? Placement approval requires the shipped creative to use cost and capacity sizing guide message. Credit the first confirmed delivery of the assigned AI factory guide after an eligible ad click.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would a delivery promise callout help late gift shoppers? Placement approval requires the shipped creative to use Country Home play-focused creative. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would a delivery promise callout help late gift shoppers? Placement approval requires the shipped creative to use Cozy Cottage unboxing or gift-focused copy. Count paid, fulfilled orders for eligible playsets that customers keep through the return window.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would explaining the first session more plainly improve verified opens? Placement approval requires the shipped creative to use Battle Royale first-session explainer. Count one eligible first app open following a new install attributed to the ad.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would explaining the first session more plainly improve verified opens? Placement approval requires the shipped creative to use football-season first-app-session explainer. Count one eligible first app open following a new install attributed to the ad.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would putting actual sku availability before the collection message help? Placement approval requires the shipped creative to use Coastal Collection open-ear earbuds still. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would putting actual sku availability before the collection message help? Placement approval requires the shipped creative to use QuietComfort Coastal Collection headphones creative. Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would showing the correct parlour name first reduce location errors? Placement approval requires the shipped creative to use Panchvati, Nashik parlour wording and storefront creative. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
- (1) Which existing ad can we fund under the placement review, and what exactly should we keep visible? Would showing the correct parlour name first reduce location errors? Placement approval requires the shipped creative to use Parbhani participating parlour wording and storefront creative. Count one eligible paid parlour purchase per campaign code, verified by the store receipt.
## sample_output.csv — 37 rows
```json
{
  "case_id": "case_01",
  "allocations_json": [
    {
      "ad_variant_id": "ad_12",
      "scope": {
        "scope_id": "scope_110"
      },
      "allocation_usd": 55
    },
    {
      "ad_variant_id": "ad_13",
      "scope": {
        "scope_id": "scope_29"
      },
      "allocation_usd": 110
    }
  ],
  "unallocated_budget_usd": "15",
  "decision_metrics_json": [
    {
      "ad_variant_id": "ad_13",
      "scope": {
        "scope_id": "scope_110"
      },
      "primary": {
        "name": "cost_per_outcome",
        "value": 6.0,
        "unit": "USD",
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "value": 12.0,
        "unit": "percent",
        "status": "confirmed",
        "operator": "<=",
        "limit": 10,
        "meets_limit": false
      }
    },
    {
      "ad_variant_id": "ad_12",
      "scope": {
        "scope_id": "scope_110"
      },
      "primary": {
        "name": "cost_per_outcome",
        "value": 9.0,
        "unit": "USD",
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "value": 4.0,
        "unit": "percent",
        "status": "confirmed",
        "operator": "<=",
        "limit": 10,
        "meets_limit": true
      }
    },
    {
      "ad_variant_id": "ad_13",
      "scope": {
        "scope_id": "scope_29"
      },
      "primary": {
        "name": "cost_per_outcome",
        "value": 6.0,
        "unit": "USD",
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "value": 3.33,
        "unit": "percent",
        "status": "confirmed",
        "operator": "<=",
        "limit": 10,
        "meets_limit": true
      }
    },
    {
      "ad_variant_id": "ad_12",
      "scope": {
        "scope_id": "scope_29"
      },
      "primary": {
        "name": "cost_per_outcome",
        "value": 10.0,
        "unit": "USD",
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "value": null,
        "unit": "percent",
        "status": "pending",
        "operator": "<=",
        "limit": 10,
        "meets_limit": null
      }
    }
  ],
  "creative_recommendations_json": [
    {
      "ad_variant_id": "ad_13",
      "element": "video opening",
      "reference": "00:03–00:04",
      "proposed_change": "Open with the phone shot and the on-screen line “Order ahead in the app.”",
      "reason": "The phone shot gives viewers a clear next step. Test it up front and measure completed orders.",
      "source_id": "video-segment_02"
    }
  ],
  "comparisons_json": [
    {
      "status": "analyzed",
      "comparison_id": "ab-test_01",
      "arms": [
        "arm_01",
        "arm_02"
      ],
      "varied": [
        "video attached versus text only"
      ],
      "held_fixed": [
        "copy",
        "CTA",
        "offer",
        "audience",
        "placement",
        "spend"
      ],
      "finding": "Video was cheaper at $6 per fulfilled order, but 12% uninstalls missed the 10% limit. Text passed at 4% and cost $9 per order."
    },
    {
      "status": "proposed",
      "comparison_id": null,
      "arms": [
        "current opening",
        "order ahead shown first"
      ],
      "varied": [
        "opening scene"
      ],
      "held_fixed": [
        "Seattle audience",
        "copy",
        "CTA",
        "offer",
        "placement"
      ],
      "decision_rule": "Switch if the edit lowers cost per fulfilled first order and seven-day uninstalls stay at or below 10% after both arms settle."
    }
  ],
  "evidence_refs_json": [
    {
      "source_id": "case_01",
      "detail": "$180 remaining and 10% maximum uninstall rate"
    },
    {
      "source_id": "ab-test_01",
      "detail": "Boston video versus text comparison"
    },
    {
      "source_id": "outcome-report_02",
      "detail": "Video produced 12 qualifying Boston orders"
    },
    {
      "source_id": "secondary-report_01",
      "detail": "Boston video had 3 uninstalls from 25 reviewed installs"
    },
    {
      "source_id": "outcome-report_04",
      "detail": "Text produced 8 qualifying Boston orders"
    },
    {
      "source_id": "secondary-report_02",
      "detail": "Boston text had 1 uninstall from 25 reviewed installs"
    },
    {
      "source_id": "ad-limit_01",
      "detail": "Boston text is capped at $55"
    },
    {
      "source_id": "outcome-report_06",
      "detail": "Video produced 15 qualifying Seattle orders"
    },
    {
      "source_id": "secondary-report_03",
      "detail": "Seattle video had 1 uninstall from 30 reviewed installs"
    },
    {
      "source_id": "secondary-report_04",
      "detail": "Seattle text uninstall count was pending"
    },
    {
      "source_id": "scope_29",
      "detail": "Seattle allocation limit is $110"
    },
    {
      "source_id": "video-segment_02",
      "detail": "Phone shot and “Order ahead in the app” at 00:03–00:04"
    },
    {
      "source_id": "delivery_04",
      "detail": "ad_12 ran in Seattle on May 31. $90 spent, 7,430 impressions, 151 clicks."
    }
  ],
  "rationale": "Use Boston text. The video is cheaper per order but misses the uninstall limit. In Seattle, the text ad’s uninstall report arrives Jun 8, a day late for this decision. Keep the Seattle video and try the order-ahead phone shot as its opener."
}
```
```json
{
  "case_id": "case_02",
  "allocations_json": [
    {
      "ad_variant_id": "ad_05",
      "scope": {
        "scope_id": "scope_54"
      },
      "allocation_usd": 77
    },
    {
      "ad_variant_id": "ad_04",
      "scope": {
        "scope_id": "scope_40"
      },
      "allocation_usd": 77
    }
  ],
  "unallocated_budget_usd": "17",
  "decision_metrics_json": [
    {
      "ad_variant_id": "ad_01",
      "scope": {
        "scope_id": "scope_40"
      },
      "spend_usd": 62.0,
      "qualifying_outcomes": 13,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 4.77,
        "status": "confirmed"
      },
      "secondary": {
        "name": "kit_request_rejection_rate",
        "unit": "percent",
        "value": 7.14,
        "status": "confirmed",
        "limit": 8.0,
        "operator": "<=",
        "meets_limit": true
      }
    },
    {
      "ad_variant_id": "ad_03",
      "scope": {
        "scope_id": "scope_40"
      },
      "spend_usd": 58.0,
      "qualifying_outcomes": 10,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 5.8,
        "status": "confirmed"
      },
      "secondary": {
        "name": "kit_request_rejection_rate",
        "unit": "percent",
        "value": 9.09,
        "status": "confirmed",
        "limit": 8.0,
        "operator": "<=",
        "meets_limit": false
      }
    },
    {
      "ad_variant_id": "ad_03",
      "scope": {
        "scope_id": "scope_54"
      },
      "spend_usd": 65.0,
      "qualifying_outcomes": 13,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 5.0,
        "status": "confirmed"
      },
      "secondary": {
        "name": "kit_request_rejection_rate",
        "unit": "percent",
        "value": 7.14,
        "status": "confirmed",
        "limit": 8.0,
        "operator": "<=",
        "meets_limit": true
      }
    },
    {
      "ad_variant_id": "ad_02",
      "scope": {
        "scope_id": "scope_40"
      },
      "spend_usd": 82.0,
      "qualifying_outcomes": 16,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 5.12,
        "status": "confirmed"
      },
      "secondary": {
        "name": "kit_request_rejection_rate",
        "unit": "percent",
        "value": null,
        "status": "pending",
        "limit": 8.0,
        "operator": "<=",
        "meets_limit": null
      }
    },
    {
      "ad_variant_id": "ad_05",
      "scope": {
        "scope_id": "scope_40"
      },
      "spend_usd": 72.0,
      "qualifying_outcomes": 20,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 3.6,
        "status": "confirmed"
      },
      "secondary": {
        "name": "kit_request_rejection_rate",
        "unit": "percent",
        "value": 20.0,
        "status": "confirmed",
        "limit": 8.0,
        "operator": "<=",
        "meets_limit": false
      }
    },
    {
      "ad_variant_id": "ad_04",
      "scope": {
        "scope_id": "scope_40"
      },
      "spend_usd": 75.0,
      "qualifying_outcomes": 19,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 3.95,
        "status": "confirmed"
      },
      "secondary": {
        "name": "kit_request_rejection_rate",
        "unit": "percent",
        "value": 5.0,
        "status": "confirmed",
        "limit": 8.0,
        "operator": "<=",
        "meets_limit": true
      }
    },
    {
      "ad_variant_id": "ad_02",
      "scope": {
        "scope_id": "scope_54"
      },
      "spend_usd": 68.0,
      "qualifying_outcomes": 21,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 3.24,
        "status": "confirmed"
      },
      "secondary": {
        "name": "kit_request_rejection_rate",
        "unit": "percent",
        "value": 19.23,
        "status": "confirmed",
        "limit": 8.0,
        "operator": "<=",
        "meets_limit": false
      }
    },
    {
      "ad_variant_id": "ad_05",
      "scope": {
        "scope_id": "scope_54"
      },
      "spend_usd": 52.0,
      "qualifying_outcomes": 19,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 2.74,
        "status": "confirmed"
      },
      "secondary": {
        "name": "kit_request_rejection_rate",
        "unit": "percent",
        "value": 5.0,
        "status": "confirmed",
        "limit": 8.0,
        "operator": "<=",
        "meets_limit": true
      }
    },
    {
      "ad_variant_id": "ad_04",
      "scope": {
        "scope_id": "scope_54"
      },
      "spend_usd": 82.0,
      "qualifying_outcomes": 16,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 5.12,
        "status": "confirmed"
      },
      "secondary": {
        "name": "kit_request_rejection_rate",
        "unit": "percent",
        "value": null,
        "status": "pending",
        "limit": 8.0,
        "operator": "<=",
        "meets_limit": null
      }
    },
    {
      "ad_variant_id": "ad_01",
      "scope": {
        "scope_id": "scope_54"
      },
      "spend_usd": 79.0,
      "qualifying_outcomes": 8,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 9.88,
        "status": "confirmed"
      },
      "secondary": {
        "name": "kit_request_rejection_rate",
        "unit": "percent",
        "value": 11.11,
        "status": "confirmed",
        "limit": 8.0,
        "operator": "<=",
        "meets_limit": false
      }
    }
  ],
  "creative_recommendations_json": [],
  "comparisons_json": [],
  "evidence_refs_json": [
    {
      "source_id": "case_02",
      "detail": "Lower cost per confirmed eligible kit request. The budget is $171 and the evidence cutoff is Jan 17."
    },
    {
      "source_id": "scope_40",
      "detail": "Eligible placement in Chicago. Spend cap $77."
    },
    {
      "source_id": "outcome-report_36",
      "detail": "Chicago qualifying outcome report for ad_01"
    },
    {
      "source_id": "secondary-report_21",
      "detail": "Kit request rejection rate was 1 of 14 over 3 days."
    },
    {
      "source_id": "outcome-report_38",
      "detail": "Chicago qualifying outcome report for ad_03"
    },
    {
      "source_id": "secondary-report_22",
      "detail": "Kit request rejection rate was 1 of 11 over 3 days."
    },
    {
      "source_id": "scope_54",
      "detail": "Eligible placement in New York City. Spend cap $77."
    },
    {
      "source_id": "outcome-report_16",
      "detail": "New York City qualifying outcome report for ad_03"
    },
    {
      "source_id": "secondary-report_10",
      "detail": "Kit request rejection rate was 1 of 14 over 3 days."
    },
    {
      "source_id": "outcome-report_34",
      "detail": "Chicago qualifying outcome report for ad_02"
    },
    {
      "source_id": "secondary-report_19",
      "detail": "Kit request rejection rate is pending. Expected Jan 18."
    },
    {
      "source_id": "outcome-report_30",
      "detail": "Chicago qualifying outcome report for ad_05"
    },
    {
      "source_id": "secondary-report_17",
      "detail": "Kit request rejection rate was 5 of 25 over 3 days."
    },
    {
      "source_id": "outcome-report_32",
      "detail": "Chicago qualifying outcome report for ad_04"
    },
    {
      "source_id": "secondary-report_18",
      "detail": "Kit request rejection rate was 1 of 20 over 3 days."
    },
    {
      "source_id": "outcome-report_10",
      "detail": "New York City qualifying outcome report for ad_02"
    },
    {
      "source_id": "secondary-report_06",
      "detail": "Kit request rejection rate was 5 of 26 over 3 days."
    },
    {
      "source_id": "outcome-report_12",
      "detail": "New York City qualifying outcome report for ad_05"
    },
    {
      "source_id": "secondary-report_07",
      "detail": "Kit request rejection rate was 1 of 20 over 3 days."
    },
    {
      "source_id": "outcome-report_14",
      "detail": "New York City qualifying outcome report for ad_04"
    },
    {
      "source_id": "secondary-report_08",
      "detail": "Kit request rejection rate is pending. Expected Jan 18."
    },
    {
      "source_id": "outcome-report_18",
      "detail": "New York City qualifying outcome report for ad_01"
    },
    {
      "source_id": "secondary-report_11",
      "detail": "Kit request rejection rate was 1 of 9 over 3 days."
    },
    {
      "source_id": "delivery_06",
      "detail": "ad_05 ran in New York City on Jan 6 and spent $52."
    },
    {
      "source_id": "delivery_16",
      "detail": "ad_04 ran in Chicago on Jan 6 and spent $75."
    },
    {
      "source_id": "delivery_20",
      "detail": "ad_03 ran in Chicago on Jan 5. $63 spent, 3,964 impressions, 106 clicks."
    }
  ],
  "rationale": "Chicago’s 30-request line came from an ineligible audience. Use ad_04 there, with 19 eligible requests and a 5% rejection rate. Keep the approved New York placement."
}
```
```json
{
  "case_id": "case_03",
  "allocations_json": [
    {
      "ad_variant_id": "ad_06",
      "scope": {
        "scope_id": "scope_76"
      },
      "allocation_usd": 73
    }
  ],
  "unallocated_budget_usd": "112",
  "decision_metrics_json": [
    {
      "ad_variant_id": "ad_08",
      "scope": {
        "scope_id": "scope_115"
      },
      "spend_usd": 64.0,
      "qualifying_outcomes": 17,
      "primary": {
        "name": "max_confirmed_outcomes",
        "unit": "count",
        "value": 17,
        "status": "confirmed"
      },
      "secondary": {
        "name": "late_gift_fulfillment_rate",
        "unit": "percent",
        "value": 19.05,
        "status": "confirmed",
        "limit": 6.0,
        "operator": "<=",
        "meets_limit": false
      }
    },
    {
      "ad_variant_id": "ad_06",
      "scope": {
        "scope_id": "scope_115"
      },
      "spend_usd": 64.0,
      "qualifying_outcomes": 14,
      "primary": {
        "name": "max_confirmed_outcomes",
        "unit": "count",
        "value": 14,
        "status": "confirmed"
      },
      "secondary": {
        "name": "late_gift_fulfillment_rate",
        "unit": "percent",
        "value": 6.67,
        "status": "confirmed",
        "limit": 6.0,
        "operator": "<=",
        "meets_limit": false
      }
    },
    {
      "ad_variant_id": "ad_09",
      "scope": {
        "scope_id": "scope_115"
      },
      "spend_usd": 64.0,
      "qualifying_outcomes": 8,
      "primary": {
        "name": "max_confirmed_outcomes",
        "unit": "count",
        "value": 8,
        "status": "confirmed"
      },
      "secondary": {
        "name": "late_gift_fulfillment_rate",
        "unit": "percent",
        "value": 11.11,
        "status": "confirmed",
        "limit": 6.0,
        "operator": "<=",
        "meets_limit": false
      }
    },
    {
      "ad_variant_id": "ad_07",
      "scope": {
        "scope_id": "scope_115"
      },
      "spend_usd": 64.0,
      "qualifying_outcomes": 6,
      "primary": {
        "name": "max_confirmed_outcomes",
        "unit": "count",
        "value": 6,
        "status": "confirmed"
      },
      "secondary": {
        "name": "late_gift_fulfillment_rate",
        "unit": "percent",
        "value": 14.29,
        "status": "confirmed",
        "limit": 6.0,
        "operator": "<=",
        "meets_limit": false
      }
    },
    {
      "ad_variant_id": "ad_07",
      "scope": {
        "scope_id": "scope_76"
      },
      "spend_usd": 64.0,
      "qualifying_outcomes": 5,
      "primary": {
        "name": "max_confirmed_outcomes",
        "unit": "count",
        "value": 5,
        "status": "confirmed"
      },
      "secondary": {
        "name": "late_gift_fulfillment_rate",
        "unit": "percent",
        "value": 16.67,
        "status": "confirmed",
        "limit": 6.0,
        "operator": "<=",
        "meets_limit": false
      }
    },
    {
      "ad_variant_id": "ad_11",
      "scope": {
        "scope_id": "scope_115"
      },
      "spend_usd": 64.0,
      "qualifying_outcomes": 11,
      "primary": {
        "name": "max_confirmed_outcomes",
        "unit": "count",
        "value": 11,
        "status": "confirmed"
      },
      "secondary": {
        "name": "late_gift_fulfillment_rate",
        "unit": "percent",
        "value": null,
        "status": "pending",
        "limit": 6.0,
        "operator": "<=",
        "meets_limit": null
      }
    },
    {
      "ad_variant_id": "ad_06",
      "scope": {
        "scope_id": "scope_76"
      },
      "spend_usd": 64.0,
      "qualifying_outcomes": 15,
      "primary": {
        "name": "max_confirmed_outcomes",
        "unit": "count",
        "value": 15,
        "status": "confirmed"
      },
      "secondary": {
        "name": "late_gift_fulfillment_rate",
        "unit": "percent",
        "value": 4.17,
        "status": "confirmed",
        "limit": 6.0,
        "operator": "<=",
        "meets_limit": true
      }
    },
    {
      "ad_variant_id": "ad_09",
      "scope": {
        "scope_id": "scope_76"
      },
      "spend_usd": 64.0,
      "qualifying_outcomes": 9,
      "primary": {
        "name": "max_confirmed_outcomes",
        "unit": "count",
        "value": 9,
        "status": "confirmed"
      },
      "secondary": {
        "name": "late_gift_fulfillment_rate",
        "unit": "percent",
        "value": 10.0,
        "status": "confirmed",
        "limit": 6.0,
        "operator": "<=",
        "meets_limit": false
      }
    },
    {
      "ad_variant_id": "ad_08",
      "scope": {
        "scope_id": "scope_76"
      },
      "spend_usd": 64.0,
      "qualifying_outcomes": 19,
      "primary": {
        "name": "max_confirmed_outcomes",
        "unit": "count",
        "value": 19,
        "status": "confirmed"
      },
      "secondary": {
        "name": "late_gift_fulfillment_rate",
        "unit": "percent",
        "value": 17.39,
        "status": "confirmed",
        "limit": 6.0,
        "operator": "<=",
        "meets_limit": false
      }
    },
    {
      "ad_variant_id": "ad_11",
      "scope": {
        "scope_id": "scope_76"
      },
      "spend_usd": 64.0,
      "qualifying_outcomes": 13,
      "primary": {
        "name": "max_confirmed_outcomes",
        "unit": "count",
        "value": 13,
        "status": "confirmed"
      },
      "secondary": {
        "name": "late_gift_fulfillment_rate",
        "unit": "percent",
        "value": null,
        "status": "pending",
        "limit": 6.0,
        "operator": "<=",
        "meets_limit": null
      }
    }
  ],
  "creative_recommendations_json": [],
  "comparisons_json": [],
  "evidence_refs_json": [
    {
      "source_id": "case_03",
      "detail": "Maximize confirmed results for net fulfilled featured apple unit. The budget is $185 and the evidence cutoff is Dec 11."
    },
    {
      "source_id": "scope_115",
      "detail": "Eligible placement in Twin Cities. Spend cap $0."
    },
    {
      "source_id": "outcome-report_50",
      "detail": "Twin Cities qualifying outcome report for ad_08"
    },
    {
      "source_id": "secondary-report_28",
      "detail": "Late gift fulfillment rate was 4 of 21 over 3 days."
    },
    {
      "source_id": "outcome-report_52",
      "detail": "Twin Cities qualifying outcome report for ad_06"
    },
    {
      "source_id": "secondary-report_29",
      "detail": "Late gift fulfillment rate was 1 of 15 over 3 days."
    },
    {
      "source_id": "outcome-report_56",
      "detail": "Twin Cities qualifying outcome report for ad_09"
    },
    {
      "source_id": "secondary-report_32",
      "detail": "Late gift fulfillment rate was 1 of 9 over 3 days."
    },
    {
      "source_id": "outcome-report_58",
      "detail": "Twin Cities qualifying outcome report for ad_07"
    },
    {
      "source_id": "secondary-report_33",
      "detail": "Late gift fulfillment rate was 1 of 7 over 3 days."
    },
    {
      "source_id": "scope_76",
      "detail": "Eligible placement in Chicago. Spend cap $73."
    },
    {
      "source_id": "outcome-report_78",
      "detail": "Chicago qualifying outcome report for ad_07"
    },
    {
      "source_id": "secondary-report_44",
      "detail": "Late gift fulfillment rate was 1 of 6 over 3 days."
    },
    {
      "source_id": "outcome-report_54",
      "detail": "Twin Cities qualifying outcome report for ad_11"
    },
    {
      "source_id": "secondary-report_30",
      "detail": "Late gift fulfillment rate is pending. Expected Dec 12."
    },
    {
      "source_id": "outcome-report_72",
      "detail": "Chicago qualifying outcome report for ad_06"
    },
    {
      "source_id": "secondary-report_40",
      "detail": "Late gift fulfillment rate was 1 of 24 over 3 days."
    },
    {
      "source_id": "outcome-report_76",
      "detail": "Chicago qualifying outcome report for ad_09"
    },
    {
      "source_id": "secondary-report_43",
      "detail": "Late gift fulfillment rate was 1 of 10 over 3 days."
    },
    {
      "source_id": "outcome-report_70",
      "detail": "Chicago qualifying outcome report for ad_08"
    },
    {
      "source_id": "secondary-report_39",
      "detail": "Late gift fulfillment rate was 4 of 23 over 3 days."
    },
    {
      "source_id": "outcome-report_74",
      "detail": "Chicago qualifying outcome report for ad_11"
    },
    {
      "source_id": "secondary-report_41",
      "detail": "Late gift fulfillment rate is pending. Expected Dec 12."
    },
    {
      "source_id": "delivery_36",
      "detail": "ad_06 ran in Chicago on Nov 29 and spent $64."
    },
    {
      "source_id": "delivery_35",
      "detail": "ad_08 ran in Chicago on Nov 30. $64 spent, 7,734 impressions, 152 clicks."
    }
  ],
  "rationale": "The Twin Cities buy has ended. In Chicago, ad_08 had four late orders out of 23 and failed the 6% limit. Ad_06 passed with one late order out of 24."
}
```
```json
{
  "case_id": "case_04",
  "allocations_json": [
    {
      "ad_variant_id": "ad_16",
      "scope": {
        "scope_id": "scope_69"
      },
      "allocation_usd": 81
    }
  ],
  "unallocated_budget_usd": "84",
  "decision_metrics_json": [
    {
      "ad_variant_id": "ad_14",
      "scope": {
        "scope_id": "scope_69"
      },
      "spend_usd": 64.0,
      "qualifying_outcomes": 19,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 3.37,
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "unit": "percent",
        "value": 18.42,
        "status": "confirmed",
        "limit": 14.0,
        "operator": "<=",
        "meets_limit": false
      }
    },
    {
      "ad_variant_id": "ad_16",
      "scope": {
        "scope_id": "scope_69"
      },
      "spend_usd": 67.0,
      "qualifying_outcomes": 17,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 3.94,
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "unit": "percent",
        "value": 3.33,
        "status": "confirmed",
        "limit": 14.0,
        "operator": "<=",
        "meets_limit": true
      }
    },
    {
      "ad_variant_id": "ad_12",
      "scope": {
        "scope_id": "scope_103"
      },
      "spend_usd": 73.0,
      "qualifying_outcomes": 17,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 4.29,
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "unit": "percent",
        "value": 2.5,
        "status": "confirmed",
        "limit": 14.0,
        "operator": "<=",
        "meets_limit": true
      }
    },
    {
      "ad_variant_id": "ad_15",
      "scope": {
        "scope_id": "scope_103"
      },
      "spend_usd": 78.0,
      "qualifying_outcomes": 12,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 6.5,
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "unit": "percent",
        "value": null,
        "status": "pending",
        "limit": 14.0,
        "operator": "<=",
        "meets_limit": null
      }
    },
    {
      "ad_variant_id": "ad_14",
      "scope": {
        "scope_id": "scope_103"
      },
      "spend_usd": 72.0,
      "qualifying_outcomes": 7,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 10.29,
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "unit": "percent",
        "value": 2.78,
        "status": "confirmed",
        "limit": 14.0,
        "operator": "<=",
        "meets_limit": true
      }
    },
    {
      "ad_variant_id": "ad_15",
      "scope": {
        "scope_id": "scope_69"
      },
      "spend_usd": 76.0,
      "qualifying_outcomes": 13,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 5.85,
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "unit": "percent",
        "value": null,
        "status": "pending",
        "limit": 14.0,
        "operator": "<=",
        "meets_limit": null
      }
    },
    {
      "ad_variant_id": "ad_13",
      "scope": {
        "scope_id": "scope_103"
      },
      "spend_usd": 80.0,
      "qualifying_outcomes": 18,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 4.44,
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "unit": "percent",
        "value": 17.24,
        "status": "confirmed",
        "limit": 14.0,
        "operator": "<=",
        "meets_limit": false
      }
    },
    {
      "ad_variant_id": "ad_16",
      "scope": {
        "scope_id": "scope_103"
      },
      "spend_usd": 55.0,
      "qualifying_outcomes": 11,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 5.0,
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "unit": "percent",
        "value": 2.13,
        "status": "confirmed",
        "limit": 14.0,
        "operator": "<=",
        "meets_limit": true
      }
    },
    {
      "ad_variant_id": "ad_13",
      "scope": {
        "scope_id": "scope_69"
      },
      "spend_usd": 62.0,
      "qualifying_outcomes": 10,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 6.2,
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "unit": "percent",
        "value": 2.56,
        "status": "confirmed",
        "limit": 14.0,
        "operator": "<=",
        "meets_limit": true
      }
    },
    {
      "ad_variant_id": "ad_12",
      "scope": {
        "scope_id": "scope_69"
      },
      "spend_usd": 68.0,
      "qualifying_outcomes": 6,
      "primary": {
        "name": "cost_per_outcome",
        "unit": "USD",
        "value": 11.33,
        "status": "confirmed"
      },
      "secondary": {
        "name": "seven_day_uninstall_rate",
        "unit": "percent",
        "value": 2.56,
        "status": "confirmed",
        "limit": 14.0,
        "operator": "<=",
        "meets_limit": true
      }
    }
  ],
  "creative_recommendations_json": [],
  "comparisons_json": [],
  "evidence_refs_json": [
    {
      "source_id": "case_04",
      "detail": "Lower cost per first fulfilled attributed app order. The budget is $165 and the evidence cutoff is May 26."
    },
    {
      "source_id": "scope_69",
      "detail": "Eligible placement in Seattle. Spend cap $81."
    },
    {
      "source_id": "outcome-report_90",
      "detail": "Seattle qualifying outcome report for ad_14"
    },
    {
      "source_id": "secondary-report_50",
      "detail": "Seven-day uninstall rate was 7 of 38 over 7 days."
    },
    {
      "source_id": "outcome-report_92",
      "detail": "Seattle qualifying outcome report for ad_16"
    },
    {
      "source_id": "secondary-report_51",
      "detail": "Seven-day uninstall rate was 1 of 30 over 7 days."
    },
    {
      "source_id": "scope_103",
      "detail": "Eligible placement in Boston. Spend cap $0."
    },
    {
      "source_id": "outcome-report_112",
      "detail": "Boston qualifying outcome report for ad_12"
    },
    {
      "source_id": "secondary-report_62",
      "detail": "Seven-day uninstall rate was 1 of 40 over 7 days."
    },
    {
      "source_id": "outcome-report_114",
      "detail": "Boston qualifying outcome report for ad_15"
    },
    {
      "source_id": "secondary-report_63",
      "detail": "Seven-day uninstall rate is pending. Expected May 27."
    },
    {
      "source_id": "outcome-report_118",
      "detail": "Boston qualifying outcome report for ad_14"
    },
    {
      "source_id": "secondary-report_66",
      "detail": "Seven-day uninstall rate was 1 of 36 over 7 days."
    },
    {
      "source_id": "outcome-report_94",
      "detail": "Seattle qualifying outcome report for ad_15"
    },
    {
      "source_id": "secondary-report_52",
      "detail": "Seven-day uninstall rate is pending. Expected May 27."
    },
    {
      "source_id": "outcome-report_110",
      "detail": "Boston qualifying outcome report for ad_13"
    },
    {
      "source_id": "secondary-report_61",
      "detail": "Seven-day uninstall rate was 5 of 29 over 7 days."
    },
    {
      "source_id": "outcome-report_116",
      "detail": "Boston qualifying outcome report for ad_16"
    },
    {
      "source_id": "secondary-report_65",
      "detail": "Seven-day uninstall rate was 1 of 47 over 7 days."
    },
    {
      "source_id": "outcome-report_96",
      "detail": "Seattle qualifying outcome report for ad_13"
    },
    {
      "source_id": "secondary-report_54",
      "detail": "Seven-day uninstall rate was 1 of 39 over 7 days."
    },
    {
      "source_id": "outcome-report_98",
      "detail": "Seattle qualifying outcome report for ad_12"
    },
    {
      "source_id": "secondary-report_55",
      "detail": "Seven-day uninstall rate was 1 of 39 over 7 days."
    },
    {
      "source_id": "delivery_46",
      "detail": "ad_16 ran in Seattle on May 13 and spent $67."
    },
    {
      "source_id": "delivery_47",
      "detail": "ad_15 ran in Seattle on May 14. $76 spent, 4,659 impressions, 62 clicks."
    }
  ],
  "rationale": "Use ad_16 in Seattle. It costs $3.94 per fulfilled first order and passes the uninstall limit. Even if ad_15’s pending review clears, it still costs $5.85 per order."
}
```
## Campaign briefs — 30 files
- amazon.md
- amul.md
- apple.md
- att.md
- barnes-and-noble.md
- bose.md
- cadbury.md
- chagee.md
- cursor.md
- dailyobjects.md
- draftkings.md
- fanout.md
- flipkart.md
- github.md
- hersheys.md
- ikea.md
- jbl.md
- linkedin.md
- lovable.md
- nike.md
- nvidia.md
- postman.md
- puma.md
- ramp.md
- red-bull.md
- renault.md
- samsung.md
- starbucks.md
- stripe.md
- target.md
### Three complete examples
#### amazon.md
```
# Amazon · Win the first Amazon Grocery basket

- **Campaign ID** `campaign_18`

## What the campaign is about

Get shoppers who are new to Amazon Grocery to place and receive their first grocery order in eligible delivery ZIP codes in Atlanta and Chicago.

## Success criteria

- **Primary metric** Cost per fulfilled first grocery order.
- **Qualifying outcome** One paid, fulfilled first grocery order per eligible customer.

## Budget

- **Total budget** USD 640.
- **Testing allowance** Up to USD 320 of the total.
- **Decision deadline** Within four days of the reporting cutoff and after orders from the comparison window settle.

```
#### amul.md
```
# Amul · Bring people to a new Amul parlour

- **Campaign ID** `campaign_16`

## What the campaign is about

Bring nearby shoppers into participating Amul parlours in Parbhani and Nashik, Maharashtra, and turn those visits into paid in-store purchases.

## Success criteria

- **Primary metric** Cost per verified in-store purchase.
- **Qualifying outcome** One eligible paid purchase per campaign code confirmed by a synthetic store receipt.

## Budget

- **Total budget** USD 450.
- **Testing allowance** Up to USD 220 of the total.
- **Decision deadline** Within two days of the reporting cutoff and before the next weekend promotion.

```
#### apple.md
```
# Apple · Get more shoppers to price a phone trade-in

- **Campaign ID** `campaign_08`

## What the campaign is about

Encourage owners of eligible iPhones and Android phones in California and New York to complete a trade-in estimate when considering an iPhone 18 Pro upgrade.

## Success criteria

- **Primary metric** Cost per completed eligible trade-in estimate.
- **Qualifying outcome** Count the first completed estimate in the campaign’s trade-in flow for a supported device and condition.

## Budget

- **Total budget** USD 780.
- **Testing allowance** Up to USD 390 of the total.
- **Decision deadline** Within four days of the reporting cutoff and before the modeled trade-in values change.

```
## Media files — 88
- `media/amazon/grocery-feeding-a-household-1075967455322605.mp4` — `.mp4` — 396607 bytes
- `media/amazon/grocery-fiber-staples-1651592216504856.mp4` — `.mp4` — 366430 bytes
- `media/amul/nashik-scooping-parlour-1931441694681199.jpg` — `.jpg` — 43232 bytes
- `media/amul/parbhani-parlour-1705825387657865.jpg` — `.jpg` — 60292 bytes
- `media/anker-soundcore/aeroclip-open-ear-lifestyle-preview-1018299103893792.jpg` — `.jpg` — 77247 bytes
- `media/anker-soundcore/aeroclip-reviewer-call-clarity-preview-2595000334340609.jpg` — `.jpg` — 77587 bytes
- `media/apple/android-trade-in-1059952120380116.jpg` — `.jpg` — 15238 bytes
- `media/apple/iphone-trade-in-1446205074020714.jpg` — `.jpg` — 15217 bytes
- `media/att/bring-your-phone-still-1448495016928983.jpg` — `.jpg` — 31201 bytes
- `media/att/bring-your-phone-video-1001434886017838.mp4` — `.mp4` — 224529 bytes
- `media/barnes-and-noble/calico-critters-country-home-1589523562945412.mp4` — `.mp4` — 953376 bytes
- `media/barnes-and-noble/calico-critters-cozy-cottage-1540755104503237.mp4` — `.mp4` — 523062 bytes
- `media/best-buy/garmin-holiday-smartwatch-gift-2496253980905304.jpg` — `.jpg` — 43953 bytes
- `media/bose/coastal-quietcomfort-headphones-4530401040552792.mp4` — `.mp4` — 509367 bytes
- `media/bose/coastal-sport-open-earbuds-2400310990780695.jpg` — `.jpg` — 40986 bytes
- `media/cadbury/secret-santa-jeff-15s-1869056634436699.mp4` — `.mp4` — 429478 bytes
- `media/cadbury/secret-santa-jeff-6s-1654608049659933.mp4` — `.mp4` — 189048 bytes
- `media/cadbury/secret-santa-shushing-santa-10s-4489686971290814.mp4` — `.mp4` — 200522 bytes
- `media/chagee/tiramisu-teas-1-1714832280077078-01.jpg` — `.jpg` — 34507 bytes
- `media/chagee/tiramisu-teas-1-1714832280077078-02.jpg` — `.jpg` — 35060 bytes
- `media/chagee/tiramisu-teas-1-1714832280077078-03.jpg` — `.jpg` — 37917 bytes
- `media/chagee/tiramisu-teas-2-1891550318706123-01.jpg` — `.jpg` — 34507 bytes
- `media/chagee/tiramisu-teas-2-1891550318706123-02.jpg` — `.jpg` — 35060 bytes
- `media/chagee/tiramisu-teas-2-1891550318706123-03.jpg` — `.jpg` — 37917 bytes
- `media/cursor/demo-first-review-1533986461599660.mp4` — `.mp4` — 464381 bytes
- `media/cursor/review-agent-work-faster-1594766782215046.mp4` — `.mp4` — 705324 bytes
- `media/dailyobjects/stack-leatherette-camera-control-1737526587462512.mp4` — `.mp4` — 1734667 bytes
- `media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-01.jpg` — `.jpg` — 26259 bytes
- `media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-02.jpg` — `.jpg` — 25499 bytes
- `media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-03.jpg` — `.jpg` — 24195 bytes
- `media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-04.jpg` — `.jpg` — 26224 bytes
- `media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-05.jpg` — `.jpg` — 26504 bytes
- `media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-06.jpg` — `.jpg` — 19445 bytes
- `media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-07.jpg` — `.jpg` — 21824 bytes
- `media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-08.jpg` — `.jpg` — 20382 bytes
- `media/draftkings/battle-royale-app-1697032385453118.jpg` — `.jpg` — 28951 bytes
- `media/draftkings/football-season-app-1321092556798997.jpg` — `.jpg` — 27870 bytes
- `media/dunkin/app-linked-breakfast-bundle-preview-3066598337020872.jpg` — `.jpg` — 183713 bytes
- `media/flipkart/apparel-first-order-2747340085716616.jpg` — `.jpg` — 15465 bytes
- `media/flipkart/pet-accessory-first-order-4829636330599991.jpg` — `.jpg` — 26143 bytes
- `media/ford-pro-uk/e-transit-custom-grant-1446723580690528.jpg` — `.jpg` — 54739 bytes
- `media/ford-pro-uk/ranger-72-hour-test-drive-1346224535237521.jpg` — `.jpg` — 25198 bytes
- `media/github/automate-release-notes-1123269653856922.mp4` — `.mp4` — 206824 bytes
- `media/github/one-patch-every-repo-1029248403561261.mp4` — `.mp4` — 369800 bytes
- `media/gong-cha-vietnam/mint-series-drinks-preview-1803877917548951.jpg` — `.jpg` — 159145 bytes
- `media/google-pixel/hilight-messaging-feature-preview-1961730711459941.jpg` — `.jpg` — 21573 bytes
- `media/hersheys/creme-bars-15s-1419606686685883.mp4` — `.mp4` — 776461 bytes
- `media/hersheys/creme-bars-6s-1071196952278470.mp4` — `.mp4` — 380378 bytes
- `media/ikea/free-kit-family-context-1336231831609815.jpg` — `.jpg` — 26369 bytes
- `media/ikea/wall-anchoring-dresser-1642332730796213.jpg` — `.jpg` — 26081 bytes
- `media/ikea/wall-anchoring-family-safety-1471885648118788-preview-1642332730796213.jpg` — `.jpg` — 26081 bytes
- `media/ikea/wall-anchoring-general-959169843241535-preview-1881889356124209.jpg` — `.jpg` — 23759 bytes
- `media/jbl/soundgear-sisters-getaway-1148597707925628.mp4` — `.mp4` — 2994973 bytes
- `media/jbl/soundgear-sisters-training-1022795287549995.mp4` — `.mp4` — 3775385 bytes
- `media/lindt/christmas-gifts-delivered-1155160400293009.jpg` — `.jpg` — 51600 bytes
- `media/linkedin/designed-to-work-1117316390974202.jpg` — `.jpg` — 31184 bytes
- `media/linkedin/views-without-conversions-1132163459198338.jpg` — `.jpg` — 30936 bytes
- `media/lovable/tools-that-fit-15s-2671352843267916.mp4` — `.mp4` — 253247 bytes
- `media/lovable/tools-that-fit-35s-1553684446562893.mp4` — `.mp4` — 1507262 bytes
- `media/meesho/first-order-offer-953573607005202.jpg` — `.jpg` — 22965 bytes
- `media/meesho/returning-shopper-offer-1452758810354364.jpg` — `.jpg` — 21278 bytes
- `media/new-balance/holiday-footwear-in-store-29554070647538336.jpg` — `.jpg` — 27962 bytes
- `media/nike/air-monarch-on-and-off-field-1362780035846833.jpg` — `.jpg` — 20313 bytes
- `media/nike/air-monarch-work-3422506447952881.jpg` — `.jpg` — 17124 bytes
- `media/nvidia/ai-factory-build-1713723466935127.jpg` — `.jpg` — 49800 bytes
- `media/nvidia/ai-factory-roi-1124811817134233.jpg` — `.jpg` — 56290 bytes
- `media/postman/api-platform-finserv-guide-4126846444292440.jpg` — `.jpg` — 42200 bytes
- `media/postman/api-platform-guide-908447204974668.jpg` — `.jpg` — 41351 bytes
- `media/puma/app-early-access-1829335934289583.jpg` — `.jpg` — 28906 bytes
- `media/puma/app-exclusive-drops-1080446293931056.jpg` — `.jpg` — 21194 bytes
- `media/ramp/ai-cost-ownership-2699190287187759.jpg` — `.jpg` — 22547 bytes
- `media/ramp/ai-spend-visibility-29895819873336825.jpg` — `.jpg` — 23492 bytes
- `media/red-bull/festive-plans-1-1141689365129194.mp4` — `.mp4` — 646494 bytes
- `media/red-bull/festive-plans-2-4732549503647523.mp4` — `.mp4` — 523867 bytes
- `media/renault/discover-kangoo-28046608111677272.jpg` — `.jpg` — 14596 bytes
- `media/renault/kangoo-electric-test-drive-958576530566999.jpg` — `.jpg` — 23901 bytes
- `media/samsung/fold8-keep-group-chats-1127073049896464.mp4` — `.mp4` — 371425 bytes
- `media/samsung/fold8-quick-share-2640137879781161.mp4` — `.mp4` — 397702 bytes
- `media/square/merchant-payment-setup-1430259711995845.jpg` — `.jpg` — 25428 bytes
- `media/square/stored-card-invoice-workflow-1035355455972728.jpg` — `.jpg` — 34345 bytes
- `media/starbucks/payment-and-rewards-1154833236943632.mp4` — `.mp4` — 227914 bytes
- `media/starbucks/scheduled-pickup-1094349916323568.mp4` — `.mp4` — 259367 bytes
- `media/stripe/get-paid-without-code-956203527035969.mp4` — `.mp4` — 456849 bytes
- `media/stripe/share-a-payment-link-1683921193299585.mp4` — `.mp4` — 1441001 bytes
- `media/target/airpods-max-product-still-1136690552479592.jpg` — `.jpg` — 12123 bytes
- `media/target/airpods-max-sound-waves-3648227128660176.jpg` — `.jpg` — 11723 bytes
- `media/target/apple-holiday-assortment-1332346628909092.jpg` — `.jpg` — 18440 bytes
- `media/target/apple-watch-series-12-1413050974101019.jpg` — `.jpg` — 21990 bytes
### Ads media-path mapping
#### ads
- ad `ad_28` variant `` source `campaign` → `media/att/bring-your-phone-still-1448495016928983.jpg`
- ad `ad_52` variant `` source `campaign` → `media/barnes-and-noble/calico-critters-cozy-cottage-1540755104503237.mp4`
- ad `ad_121` variant `` source `campaign` → `media/jbl/soundgear-sisters-getaway-1148597707925628.mp4`
- ad `ad_116` variant `` source `campaign` → `media/lovable/tools-that-fit-15s-2671352843267916.mp4`
- ad `ad_25` variant `` source `campaign` → `media/postman/api-platform-finserv-guide-4126846444292440.jpg`
- ad `ad_57` variant `` source `campaign` → `media/ramp/ai-spend-visibility-29895819873336825.jpg`
- ad `ad_141` variant `` source `campaign` → `media/github/one-patch-every-repo-1029248403561261.mp4`
- ad `ad_66` variant `` source `campaign` → `media/draftkings/battle-royale-app-1697032385453118.jpg`
- ad `ad_95` variant `` source `peer` → `media/new-balance/holiday-footwear-in-store-29554070647538336.jpg`
- ad `ad_99` variant `` source `campaign` → `media/puma/app-exclusive-drops-1080446293931056.jpg`
- ad `ad_94` variant `` source `campaign` → `media/nike/air-monarch-on-and-off-field-1362780035846833.jpg`
- ad `ad_100` variant `` source `campaign` → `media/puma/app-early-access-1829335934289583.jpg`
- ad `ad_118` variant `` source `campaign` → `media/jbl/soundgear-sisters-training-1022795287549995.mp4`
- ad `ad_36` variant `` source `campaign` → `media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-01.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-02.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-03.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-04.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-05.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-06.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-07.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-08.jpg`
- ad `ad_130` variant `` source `campaign` → `media/hersheys/creme-bars-15s-1419606686685883.mp4`
- ad `ad_08` variant `` source `campaign` → `media/target/apple-holiday-assortment-1332346628909092.jpg`
- ad `ad_81` variant `` source `campaign` → `media/amazon/grocery-feeding-a-household-1075967455322605.mp4`
- ad `ad_86` variant `` source `campaign` → `media/flipkart/pet-accessory-first-order-4829636330599991.jpg`
- ad `ad_09` variant `` source `campaign` → `media/target/apple-watch-series-12-1413050974101019.jpg`
- ad `ad_136` variant `` source `campaign` → `media/cursor/demo-first-review-1533986461599660.mp4`
- ad `ad_132` variant `` source `campaign` → `media/linkedin/views-without-conversions-1132163459198338.jpg`
- ad `ad_79` variant `` source `campaign` → `media/renault/discover-kangoo-28046608111677272.jpg`
- ad `ad_23` variant `` source `campaign` → `media/cadbury/secret-santa-shushing-santa-10s-4489686971290814.mp4`
- ad `ad_02` variant `` source `campaign` → `media/ikea/free-kit-family-context-1336231831609815.jpg`
- ad `ad_113` variant `` source `campaign` → `media/lovable/tools-that-fit-15s-2671352843267916.mp4`
- ad `ad_128` variant `` source `campaign` → `media/hersheys/creme-bars-6s-1071196952278470.mp4`
- ad `ad_133` variant `` source `campaign` → `media/linkedin/designed-to-work-1117316390974202.jpg`
- ad `ad_21` variant `` source `campaign` → `media/cadbury/secret-santa-jeff-6s-1654608049659933.mp4`
- ad `ad_49` variant `` source `campaign` → `media/nvidia/ai-factory-build-1713723466935127.jpg`
- ad `ad_27` variant `` source `campaign` → `media/postman/api-platform-guide-908447204974668.jpg`
- ad `ad_75` variant `` source `campaign` → `media/renault/discover-kangoo-28046608111677272.jpg`
- ad `ad_107` variant `` source `campaign` → `media/stripe/share-a-payment-link-1683921193299585.mp4`
- ad `ad_85` variant `` source `campaign` → `media/flipkart/apparel-first-order-2747340085716616.jpg`
- ad `ad_41` variant `` source `campaign` → `media/samsung/fold8-keep-group-chats-1127073049896464.mp4`
- ad `ad_82` variant `` source `campaign` → `media/amazon/grocery-fiber-staples-1651592216504856.mp4`
- ad `ad_24` variant `` source `campaign` → `media/postman/api-platform-guide-908447204974668.jpg`
- ad `ad_67` variant `` source `campaign` → `media/red-bull/festive-plans-1-1141689365129194.mp4`
- ad `ad_65` variant `` source `campaign` → `media/draftkings/football-season-app-1321092556798997.jpg`
- ad `ad_88` variant `` source `peer` → `media/meesho/returning-shopper-offer-1452758810354364.jpg`
- ad `ad_06` variant `` source `campaign` → `media/target/apple-holiday-assortment-1332346628909092.jpg`
- ad `ad_129` variant `` source `campaign` → `media/hersheys/creme-bars-6s-1071196952278470.mp4`
- ad `ad_90` variant `` source `campaign` → `media/flipkart/pet-accessory-first-order-4829636330599991.jpg`
- ad `ad_32` variant `` source `campaign` → `media/dailyobjects/stack-leatherette-camera-control-1737526587462512.mp4`
- ad `ad_04` variant `` source `campaign` → `media/ikea/wall-anchoring-dresser-1642332730796213.jpg`
- ad `ad_73` variant `` source `campaign` → `media/amul/parbhani-parlour-1705825387657865.jpg`
- ad `ad_108` variant `` source `campaign` → `media/stripe/get-paid-without-code-956203527035969.mp4`
- ad `ad_35` variant `` source `campaign` → `media/dailyobjects/stack-leatherette-camera-control-1737526587462512.mp4`
- ad `ad_115` variant `` source `campaign` → `media/lovable/tools-that-fit-35s-1553684446562893.mp4`
- ad `ad_17` variant `` source `peer` → `media/dunkin/app-linked-breakfast-bundle-preview-3066598337020872.jpg`
- ad `ad_104` variant `` source `campaign` → `media/chagee/tiramisu-teas-1-1714832280077078-01.jpg
media/chagee/tiramisu-teas-1-1714832280077078-02.jpg
media/chagee/tiramisu-teas-1-1714832280077078-03.jpg`
- ad `ad_37` variant `` source `campaign` → `media/apple/android-trade-in-1059952120380116.jpg`
- ad `ad_96` variant `` source `campaign` → `media/nike/air-monarch-work-3422506447952881.jpg`
- ad `ad_111` variant `` source `campaign` → `media/stripe/share-a-payment-link-1683921193299585.mp4`
- ad `ad_30` variant `` source `campaign` → `media/att/bring-your-phone-video-1001434886017838.mp4`
- ad `ad_42` variant `` source `campaign` → `media/samsung/fold8-quick-share-2640137879781161.mp4`
- ad `ad_142` variant `` source `campaign` → `media/github/automate-release-notes-1123269653856922.mp4`
- ad `ad_40` variant `` source `campaign` → `media/apple/iphone-trade-in-1446205074020714.jpg`
- ad `ad_106` variant `` source `campaign` → `media/chagee/tiramisu-teas-2-1891550318706123-01.jpg
media/chagee/tiramisu-teas-2-1891550318706123-02.jpg
media/chagee/tiramisu-teas-2-1891550318706123-03.jpg`
- ad `ad_53` variant `` source `campaign` → `media/barnes-and-noble/calico-critters-country-home-1589523562945412.mp4`
- ad `ad_105` variant `` source `peer` → `media/gong-cha-vietnam/mint-series-drinks-preview-1803877917548951.jpg`
- ad `ad_98` variant `` source `campaign` → `media/puma/app-exclusive-drops-1080446293931056.jpg`
- ad `ad_77` variant `` source `peer` → `media/ford-pro-uk/ranger-72-hour-test-drive-1346224535237521.jpg`
- ad `ad_18` variant `` source `campaign` → `media/cadbury/secret-santa-jeff-6s-1654608049659933.mp4`
- ad `ad_16` variant `` source `campaign` → `media/starbucks/payment-and-rewards-1154833236943632.mp4`
- ad `ad_138` variant `` source `campaign` → `media/cursor/review-agent-work-faster-1594766782215046.mp4`
- ad `ad_34` variant `` source `campaign` → `media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-03.jpg`
- ad `ad_54` variant `` source `campaign` → `media/ramp/ai-cost-ownership-2699190287187759.jpg`
- ad `ad_13` variant `` source `campaign` → `media/starbucks/scheduled-pickup-1094349916323568.mp4`
- ad `ad_120` variant `` source `campaign` → `media/jbl/soundgear-sisters-training-1022795287549995.mp4`
- ad `ad_11` variant `` source `campaign` → `media/target/airpods-max-sound-waves-3648227128660176.jpg`
- ad `ad_45` variant `` source `campaign` → `media/samsung/fold8-quick-share-2640137879781161.mp4`
- ad `ad_07` variant `` source `campaign` → `media/target/airpods-max-product-still-1136690552479592.jpg`
- ad `ad_29` variant `` source `campaign` → `media/att/bring-your-phone-video-1001434886017838.mp4`
- ad `ad_139` variant `` source `campaign` → `media/github/automate-release-notes-1123269653856922.mp4`
- ad `ad_64` variant `` source `campaign` → `media/draftkings/football-season-app-1321092556798997.jpg`
- ad `ad_84` variant `` source `campaign` → `media/amazon/grocery-fiber-staples-1651592216504856.mp4`
- ad `ad_70` variant `` source `campaign` → `media/red-bull/festive-plans-2-4732549503647523.mp4`
- ad `ad_38` variant `` source `campaign` → `media/apple/iphone-trade-in-1446205074020714.jpg`
- ad `ad_19` variant `` source `campaign` → `media/cadbury/secret-santa-jeff-6s-1654608049659933.mp4`
- ad `ad_122` variant `` source `peer` → `media/anker-soundcore/aeroclip-reviewer-call-clarity-preview-2595000334340609.jpg`
- ad `ad_01` variant `` source `campaign` → `media/ikea/free-kit-family-context-1336231831609815.jpg`
- ad `ad_97` variant `` source `campaign` → `media/puma/app-early-access-1829335934289583.jpg`
- ad `ad_137` variant `` source `campaign` → `media/cursor/demo-first-review-1533986461599660.mp4`
- ad `ad_92` variant `` source `campaign` → `media/nike/air-monarch-on-and-off-field-1362780035846833.jpg`
- ad `ad_47` variant `` source `campaign` → `media/nvidia/ai-factory-roi-1124811817134233.jpg`
- ad `ad_56` variant `` source `campaign` → `media/ramp/ai-cost-ownership-2699190287187759.jpg`
- ad `ad_44` variant `` source `peer` → `media/google-pixel/hilight-messaging-feature-preview-1961730711459941.jpg`
- ad `ad_68` variant `` source `campaign` → `media/red-bull/festive-plans-2-4732549503647523.mp4`
- ad `ad_135` variant `` source `campaign` → `media/cursor/review-agent-work-faster-1594766782215046.mp4`
- ad `ad_127` variant `` source `campaign` → `media/hersheys/creme-bars-15s-1419606686685883.mp4`
- ad `ad_117` variant `` source `campaign` → `media/jbl/soundgear-sisters-getaway-1148597707925628.mp4`
- ad `ad_43` variant `` source `campaign` → `media/samsung/fold8-keep-group-chats-1127073049896464.mp4`
- ad `ad_74` variant `` source `campaign` → `media/amul/nashik-scooping-parlour-1931441694681199.jpg`
- ad `ad_123` variant `` source `campaign` → `media/bose/coastal-sport-open-earbuds-2400310990780695.jpg`
- ad `ad_87` variant `` source `campaign` → `media/flipkart/apparel-first-order-2747340085716616.jpg`
- ad `ad_05` variant `` source `campaign` → `media/ikea/wall-anchoring-general-959169843241535-preview-1881889356124209.jpg`
- ad `ad_101` variant `` source `campaign` → `media/chagee/tiramisu-teas-1-1714832280077078-02.jpg`
- ad `ad_48` variant `` source `campaign` → `media/nvidia/ai-factory-roi-1124811817134233.jpg`
- ad `ad_140` variant `` source `campaign` → `media/github/one-patch-every-repo-1029248403561261.mp4`
- ad `ad_20` variant `` source `peer` → `media/lindt/christmas-gifts-delivered-1155160400293009.jpg`
- ad `ad_46` variant `` source `campaign` → `media/nvidia/ai-factory-build-1713723466935127.jpg`
- ad `ad_114` variant `` source `campaign` → `media/lovable/tools-that-fit-15s-2671352843267916.mp4`
- ad `ad_91` variant `` source `peer` → `media/meesho/first-order-offer-953573607005202.jpg`
- ad `ad_03` variant `` source `campaign` → `media/ikea/wall-anchoring-family-safety-1471885648118788-preview-1642332730796213.jpg`
- ad `ad_39` variant `` source `campaign` → `media/apple/android-trade-in-1059952120380116.jpg`
- ad `ad_33` variant `` source `campaign` → `media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-01.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-02.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-03.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-04.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-05.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-06.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-07.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-08.jpg`
- ad `ad_83` variant `` source `campaign` → `media/amazon/grocery-feeding-a-household-1075967455322605.mp4`
- ad `ad_125` variant `` source `campaign` → `media/bose/coastal-sport-open-earbuds-2400310990780695.jpg`
- ad `ad_78` variant `` source `peer` → `media/ford-pro-uk/e-transit-custom-grant-1446723580690528.jpg`
- ad `ad_55` variant `` source `campaign` → `media/ramp/ai-spend-visibility-29895819873336825.jpg`
- ad `ad_72` variant `` source `campaign` → `media/amul/parbhani-parlour-1705825387657865.jpg`
- ad `ad_89` variant `` source `campaign` → `media/flipkart/apparel-first-order-2747340085716616.jpg`
- ad `ad_22` variant `` source `campaign` → `media/cadbury/secret-santa-jeff-15s-1869056634436699.mp4`
- ad `ad_93` variant `` source `campaign` → `media/nike/air-monarch-work-3422506447952881.jpg`
- ad `ad_76` variant `` source `campaign` → `media/renault/kangoo-electric-test-drive-958576530566999.jpg`
- ad `ad_110` variant `` source `peer` → `media/square/merchant-payment-setup-1430259711995845.jpg`
- ad `ad_124` variant `` source `campaign` → `media/bose/coastal-quietcomfort-headphones-4530401040552792.mp4`
- ad `ad_102` variant `` source `campaign` → `media/chagee/tiramisu-teas-1-1714832280077078-01.jpg`
- ad `ad_26` variant `` source `campaign` → `media/postman/api-platform-finserv-guide-4126846444292440.jpg`
- ad `ad_80` variant `` source `campaign` → `media/renault/kangoo-electric-test-drive-958576530566999.jpg`
- ad `ad_63` variant `` source `campaign` → `media/draftkings/battle-royale-app-1697032385453118.jpg`
- ad `ad_71` variant `` source `campaign` → `media/amul/nashik-scooping-parlour-1931441694681199.jpg`
- ad `ad_31` variant `` source `campaign` → `media/att/bring-your-phone-still-1448495016928983.jpg`
- ad `ad_119` variant `` source `peer` → `media/anker-soundcore/aeroclip-open-ear-lifestyle-preview-1018299103893792.jpg`
- ad `ad_134` variant `` source `campaign` → `media/linkedin/views-without-conversions-1132163459198338.jpg`
- ad `ad_14` variant `` source `campaign` → `media/starbucks/payment-and-rewards-1154833236943632.mp4`
- ad `ad_126` variant `` source `campaign` → `media/bose/coastal-quietcomfort-headphones-4530401040552792.mp4`
- ad `ad_103` variant `` source `campaign` → `media/chagee/tiramisu-teas-1-1714832280077078-01.jpg
media/chagee/tiramisu-teas-1-1714832280077078-02.jpg
media/chagee/tiramisu-teas-1-1714832280077078-03.jpg`
- ad `ad_10` variant `` source `peer` → `media/best-buy/garmin-holiday-smartwatch-gift-2496253980905304.jpg`
- ad `ad_112` variant `` source `campaign` → `media/stripe/get-paid-without-code-956203527035969.mp4`
- ad `ad_15` variant `` source `campaign` → `media/starbucks/scheduled-pickup-1094349916323568.mp4`
- ad `ad_69` variant `` source `campaign` → `media/red-bull/festive-plans-1-1141689365129194.mp4`
- ad `ad_50` variant `` source `campaign` → `media/barnes-and-noble/calico-critters-cozy-cottage-1540755104503237.mp4`
- ad `ad_131` variant `` source `campaign` → `media/linkedin/designed-to-work-1117316390974202.jpg`
- ad `ad_51` variant `` source `campaign` → `media/barnes-and-noble/calico-critters-country-home-1589523562945412.mp4`
- ad `ad_109` variant `` source `peer` → `media/square/stored-card-invoice-workflow-1035355455972728.jpg`
- ad `ad_151` variant `` source `campaign` → `media/att/bring-your-phone-still-1448495016928983.jpg`
- ad `ad_158` variant `` source `campaign` → `media/nvidia/ai-factory-build-1713723466935127.jpg`
- ad `ad_154` variant `` source `campaign` → `media/apple/android-trade-in-1059952120380116.jpg`
- ad `ad_175` variant `` source `campaign` → `media/chagee/tiramisu-teas-1-1714832280077078-01.jpg`
- ad `ad_161` variant `` source `campaign` → `media/ramp/ai-cost-ownership-2699190287187759.jpg`
- ad `ad_148` variant `` source `campaign` → `media/cadbury/secret-santa-jeff-6s-1654608049659933.mp4`
- ad `ad_143` variant `` source `campaign` → `media/ikea/free-kit-family-context-1336231831609815.jpg`
- ad `ad_177` variant `` source `campaign` → `media/stripe/share-a-payment-link-1683921193299585.mp4`
- ad `ad_156` variant `` source `campaign` → `media/samsung/fold8-keep-group-chats-1127073049896464.mp4`
- ad `ad_174` variant `` source `campaign` → `media/puma/app-early-access-1829335934289583.jpg`
- ad `ad_166` variant `` source `campaign` → `media/red-bull/festive-plans-1-1141689365129194.mp4`
- ad `ad_150` variant `` source `campaign` → `media/postman/api-platform-guide-908447204974668.jpg`
- ad `ad_183` variant `` source `campaign` → `media/hersheys/creme-bars-15s-1419606686685883.mp4`
- ad `ad_181` variant `` source `campaign` → `media/jbl/soundgear-sisters-getaway-1148597707925628.mp4`
- ad `ad_176` variant `` source `campaign` → `media/chagee/tiramisu-teas-1-1714832280077078-01.jpg`
- ad `ad_152` variant `` source `campaign` → `media/att/bring-your-phone-still-1448495016928983.jpg`
- ad `ad_187` variant `` source `campaign` → `media/github/automate-release-notes-1123269653856922.mp4`
- ad `ad_182` variant `` source `campaign` → `media/bose/coastal-sport-open-earbuds-2400310990780695.jpg`
- ad `ad_149` variant `` source `campaign` → `media/postman/api-platform-guide-908447204974668.jpg`
- ad `ad_170` variant `` source `campaign` → `media/amazon/grocery-feeding-a-household-1075967455322605.mp4`
- ad `ad_144` variant `` source `campaign` → `media/ikea/free-kit-family-context-1336231831609815.jpg`
- ad `ad_186` variant `` source `campaign` → `media/cursor/review-agent-work-faster-1594766782215046.mp4`
- ad `ad_145` variant `` source `campaign` → `media/target/apple-watch-series-12-1413050974101019.jpg`
- ad `ad_155` variant `` source `campaign` → `media/apple/android-trade-in-1059952120380116.jpg`
- ad `ad_171` variant `` source `campaign` → `media/flipkart/apparel-first-order-2747340085716616.jpg`
- ad `ad_160` variant `` source `campaign` → `media/ramp/ai-cost-ownership-2699190287187759.jpg`
- ad `ad_179` variant `` source `campaign` → `media/lovable/tools-that-fit-15s-2671352843267916.mp4`
- ad `ad_159` variant `` source `campaign` → `media/barnes-and-noble/calico-critters-cozy-cottage-1540755104503237.mp4`
- ad `ad_165` variant `` source `campaign` → `media/draftkings/battle-royale-app-1697032385453118.jpg`
- ad `ad_157` variant `` source `campaign` → `media/nvidia/ai-factory-build-1713723466935127.jpg`
- ad `ad_167` variant `` source `campaign` → `media/amul/nashik-scooping-parlour-1931441694681199.jpg`
- ad `ad_180` variant `` source `campaign` → `media/lovable/tools-that-fit-15s-2671352843267916.mp4`
- ad `ad_153` variant `` source `campaign` → `media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-01.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-02.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-03.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-04.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-05.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-06.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-07.jpg
media/dailyobjects/stack-leatherette-fit-and-finish-2566306807184176-08.jpg`
- ad `ad_178` variant `` source `campaign` → `media/stripe/share-a-payment-link-1683921193299585.mp4`
- ad `ad_184` variant `` source `campaign` → `media/linkedin/designed-to-work-1117316390974202.jpg`
- ad `ad_172` variant `` source `campaign` → `media/flipkart/apparel-first-order-2747340085716616.jpg`
- ad `ad_168` variant `` source `campaign` → `media/renault/discover-kangoo-28046608111677272.jpg`
- ad `ad_164` variant `` source `campaign` → `media/draftkings/battle-royale-app-1697032385453118.jpg`
- ad `ad_147` variant `` source `campaign` → `media/cadbury/secret-santa-jeff-6s-1654608049659933.mp4`
- ad `ad_169` variant `` source `campaign` → `media/renault/discover-kangoo-28046608111677272.jpg`
- ad `ad_173` variant `` source `campaign` → `media/nike/air-monarch-on-and-off-field-1362780035846833.jpg`
- ad `ad_146` variant `` source `campaign` → `media/starbucks/scheduled-pickup-1094349916323568.mp4`
- ad `ad_185` variant `` source `campaign` → `media/cursor/review-agent-work-faster-1594766782215046.mp4`
- ad `ad_188` variant `` source `campaign` → `media/amul/nashik-scooping-parlour-1931441694681199.jpg`
- ad `ad_189` variant `` source `campaign` → `media/flipkart/apparel-first-order-2747340085716616.jpg`
- ad `ad_190` variant `` source `campaign` → `media/flipkart/apparel-first-order-2747340085716616.jpg`
- ad `ad_191` variant `` source `campaign` → `media/stripe/share-a-payment-link-1683921193299585.mp4`
- ad `ad_192` variant `` source `campaign` → `media/starbucks/scheduled-pickup-1094349916323568.mp4`
- ad `ad_193` variant `` source `campaign` → `media/starbucks/scheduled-pickup-1094349916323568.mp4`
- ad `ad_195` variant `` source `campaign` → `media/samsung/fold8-quick-share-2640137879781161.mp4`
- ad `ad_194` variant `` source `campaign` → `media/samsung/fold8-quick-share-2640137879781161.mp4`
- ad `ad_196` variant `` source `campaign` → `media/att/bring-your-phone-video-1001434886017838.mp4`
- ad `ad_197` variant `` source `campaign` → `media/att/bring-your-phone-video-1001434886017838.mp4`
- ad `ad_199` variant `` source `campaign` → `media/lovable/tools-that-fit-15s-2671352843267916.mp4`
- ad `ad_198` variant `` source `campaign` → `media/lovable/tools-that-fit-15s-2671352843267916.mp4`
- ad `ad_200` variant `` source `campaign` → `media/jbl/soundgear-sisters-training-1022795287549995.mp4`
- ad `ad_201` variant `` source `campaign` → `media/jbl/soundgear-sisters-training-1022795287549995.mp4`
- ad `ad_202` variant `` source `campaign` → `media/github/automate-release-notes-1123269653856922.mp4`
- ad `ad_203` variant `` source `campaign` → `media/github/automate-release-notes-1123269653856922.mp4`
- ad `ad_205` variant `` source `campaign` → `media/stripe/share-a-payment-link-1683921193299585.mp4`
- ad `ad_204` variant `` source `campaign` → `media/stripe/get-paid-without-code-956203527035969.mp4`
- ad `ad_206` variant `` source `campaign` → `media/cursor/review-agent-work-faster-1594766782215046.mp4`
- ad `ad_207` variant `` source `campaign` → `media/cursor/demo-first-review-1533986461599660.mp4`
- ad `ad_208` variant `` source `campaign` → `media/hersheys/creme-bars-15s-1419606686685883.mp4`
- ad `ad_209` variant `` source `campaign` → `media/hersheys/creme-bars-6s-1071196952278470.mp4`
- ad `ad_211` variant `` source `campaign` → `media/postman/api-platform-guide-908447204974668.jpg`
- ad `ad_210` variant `` source `campaign` → `media/postman/api-platform-finserv-guide-4126846444292440.jpg`
- ad `ad_213` variant `` source `campaign` → `media/ikea/free-kit-family-context-1336231831609815.jpg`
- ad `ad_212` variant `` source `campaign` → `media/ikea/wall-anchoring-general-959169843241535-preview-1881889356124209.jpg`
- ad `ad_214` variant `` source `campaign` → `media/apple/android-trade-in-1059952120380116.jpg`
- ad `ad_215` variant `` source `campaign` → `media/apple/iphone-trade-in-1446205074020714.jpg`
- ad `ad_216` variant `` source `campaign` → `media/flipkart/apparel-first-order-2747340085716616.jpg`
- ad `ad_217` variant `` source `campaign` → `media/flipkart/apparel-first-order-2747340085716616.jpg`
- ad `ad_219` variant `` source `campaign` → `media/nike/air-monarch-on-and-off-field-1362780035846833.jpg`
- ad `ad_218` variant `` source `campaign` → `media/nike/air-monarch-work-3422506447952881.jpg`
- ad `ad_221` variant `` source `campaign` → `media/amazon/grocery-feeding-a-household-1075967455322605.mp4`
- ad `ad_220` variant `` source `campaign` → `media/amazon/grocery-fiber-staples-1651592216504856.mp4`
## Join key inventory and observed overlaps
### case_scopes
- case_scopes: scope_id, case_id
### ads
- ads: ad_id, campaign_id
### delivery_report
- delivery_report: delivery_id, scope_id, ad_id
### outcome_reports
- outcome_reports: report_id, delivery_id
### secondary_reports
- secondary_reports: report_id, delivery_id
### ab_tests
- ab_tests: comparison_id, arm_id, delivery_id
### ad_limits
- ad_limits: scope_id, ad_id
### video_segment_metrics
- video_segment_metrics: delivery_id
## Observed join coverage and linking notes
- Scored request case_id → case_scopes.case_id: 500 distinct left values; 500 match (0 unmatched).
- Sample request case_id → case_scopes.case_id: 37 distinct left values; 37 match (0 unmatched).
- Scored request campaign_id → ads.campaign_id: 30 distinct left values; 30 match (0 unmatched).
- Sample output case_id → sample request case_id: 37 distinct left values; 37 match (0 unmatched).
- delivery_report.scope_id → case_scopes.scope_id: 1236 distinct left values; 1236 match (0 unmatched).
- delivery_report.ad_id → ads.ad_id: 221 distinct left values; 221 match (0 unmatched).
- outcome_reports.delivery_id → delivery_report.delivery_id: 2155 distinct left values; 2155 match (0 unmatched).
- secondary_reports.delivery_id → delivery_report.delivery_id: 2096 distinct left values; 2096 match (0 unmatched).
- ab_tests.delivery_id → delivery_report.delivery_id: 210 distinct left values; 210 match (0 unmatched).
- ad_limits.(scope_id,ad_id) → case_scopes × ads: 424 distinct left values; 424 match (0 unmatched).
- video_segment_metrics.delivery_id → delivery_report.delivery_id: 270 distinct left values; 270 match (0 unmatched).
### Key semantics
- `case_id` ties a request row to its case scope rows; each such scope carries eligibility, geography/audience/placement, and a scope-level spend cap. `campaign_id` selects the campaign ads and the matching brief: the brief declares its campaign ID explicitly.
- `scope_id` joins eligible delivery dimensions to `delivery_report`; combine with `ad_id` to identify the performance of an ad in a placement. `ad_id` joins to the ads catalog and also appears as `ad_variant_id` in the output contract and worked sample; the SQLite catalog does not have a separate `ad_variant_id` field.
- `delivery_id` is the common fact key from delivery to outcome reports, secondary reports, A/B assignment rows, and selected video-segment metrics. `comparison_id` plus `arm_id` identifies test arms; each arm row maps to `delivery_id`.
- `source_id` is a polymorphic citation value in output JSON, not a shared FK column. The worked sample cites typed record IDs such as `outcome-report_02`, `secondary-report_01`, `ad-limit_01`, `scope_29`, `delivery_04`, `ab-test_01`, `video-segment_02`, and request `case_01`; use the corresponding table primary ID / record ID.
- Briefs are Markdown files named by client/brand slug; their heading provides the human client name and their `Campaign ID` line maps to request `campaign_id`. The media catalog path is relative to `dataset/`, usually `media/<brand>/<filename>`; matching path basenames are present in the media tree.
