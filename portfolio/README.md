# Reading the outputs

[Portfolio](../README.md) · [Reporting SQL](base.sql) · [Runner](core.py) · [Checks](../verify.py)

## Trace a decision

Choose a case ID in its project README. The [main](../data/marketing_requests.csv) or [sample](../data/sample_marketing_requests.csv) request gives the budget, success event, quality test and cutoff. The brief supplies the campaign context. Dates belong to the exercise.

1. The runner loads those request rows into an in-memory database and attaches all eight source files read-only. It joins case scopes to delivery and checks both the ad’s campaign and brand.
2. The shared SQL reduces reports to the latest visible version per delivery and event or metric. An open latest review stays open. The runner checks that the selected inputs have exactly one delivery per case scope and ad before calculating individual costs. A different data grain requires aggregation first.
3. The project SQL builds the specific decision tables. The three video cases also use [the segment query](video.sql). Each script writes full evidence, a proposed plan and two PNGs.
4. The [verification script](../verify.py) independently looks up source reports. It uses sample answers only to check the finished plans, never to select placements.

## Delivery ledger

Each `results.csv` preserves the scope, audience, delivery, success event, original report identifiers, publication dates and settlement dates. Results are ranked within scopes. Monetary values are USD, and charts round only for display.

| Columns | Meaning |
|---|---|
| `outcome_status`, `guardrail_status` | Confirmed requires an explicit date at or before cutoff and a usable value. Pending means a future settlement. Undated means published evidence without a settlement date. Unavailable means no usable figure. |
| `confirmed_outcomes`, `confirmed_cpa_usd` | Strict results. A blank denotes missing proof or an undefined ratio. |
| `reported_outcomes`, `cpa_usd`, `guardrail_pct` | Worked-example view, including published numeric values with blank settlement dates. It never imports a future revision. |
| `cost_rank`, `cheapest_fails` | Historical rank before exclusions and a flag when the lowest cost misses the quality rule. |
| `reported_decision` | Initial eligibility, availability and quality decision. Several ads can clear in a scope. The final choice appears in the plan. |

## Budget plans

The plan selects one qualifying ad per scope. Each case funds its best measured options within the available budget. Target’s priced requests use after-media contribution. Its Chicago request compares net units at equal spend. Other projects use cost per qualifying outcome.

- `conditional_usd` uses the reported view. `case_balance_usd` is that request’s balance, repeated for reference on each line. Read it once per request.
- `strict_usd` releases only planned amounts supported by explicitly settled outcome and quality reports. `strict_balance_usd` is the remaining budget. The current snapshot supports no strict releases.
- A scope cap or ad ceiling applies to the next booking. Historical spend is the basis for cost comparisons and is not deducted from that allowance.
- The only positive explicit remaining capacity in the selected records is Boston text in case 01. I interpret 12 as outcome slots, consistent with the worked answer. At USD 9 per order, the **estimated** capacity equivalent is USD 108. The USD 55 ad ceiling binds first. A blank capacity adds no separate count limit.
- Shared caps and signed unit terms in requests are applied only to their own briefs. Separate cases cannot be added together to create a larger budget.

## Video and attribution limits

The denominator for retention is the first recorded playback count for that delivery. The numerator is the count at the specified boundary. Video clicks are segment counts, separate from total delivery clicks. The MP4 movie header supplies the file duration. The Starbucks viewing notes come from reviewing the linked file. Interpolation never changes a booking decision.

The databases report cohorts. They do not expose user-level histories for reconstructing every exclusion. The analysis relies on each specified qualifying event and its latest visible revision. A funnel ratio describes progression in the supplied aggregates and cannot establish individual causation.
