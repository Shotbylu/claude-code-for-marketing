# Dashboard data

[`portfolio_results.csv`](portfolio_results.csv) puts all ten studies in one table for Looker Studio, Power BI or a spreadsheet. Each row is one ad delivery in one audience, with its spend, clicks, qualifying outcomes, cost per outcome, quality result and planned budget. Money appears in USD, as supplied, and in rand at R17.46 per USD (fixed illustration, rounded for display).

| Column | Meaning |
|---|---|
| `study`, `brand`, `core_skill` | Which of the ten projects the row belongs to |
| `region`, `platform`, `channel`, `audience`, `ad_id` | Where the ad ran and to whom |
| `spend_usd`, `impressions`, `clicks`, `ctr_pct` | Delivery and click-through rate |
| `reported_outcomes`, `cost_per_outcome_usd` | Qualifying outcomes and cost per outcome. Blank means no usable result. |
| `quality_pct`, `quality_limit_pct`, `passes_quality` | The brief's quality check, such as return or failure rate, against its limit |
| `cost_rank`, `decision` | Rank by cost within the audience, and whether the ad clears for the next booking |
| `planned_budget_usd` | Amount in the conditional spend plan. Zero means not funded. |
| `*_zar` | Rand equivalents of the money columns |

## Rebuild

`python run_all.py` regenerates this file after the studies. To rebuild only this table, run `python dashboard/export.py` from the repository root.

## Report layout

1. **Scorecards:** total spend, total qualifying outcomes and total planned budget, with a brand filter.
2. **Bar chart:** cost per outcome by ad, coloured by `passes_quality`. This shows where the cheapest ad failed the quality check.
3. **Table:** brand, audience, ad, cost per outcome, quality and planned budget, sorted by `cost_rank`.
4. **Bar chart:** planned budget by brand.

[Back to the portfolio](../README.md)
