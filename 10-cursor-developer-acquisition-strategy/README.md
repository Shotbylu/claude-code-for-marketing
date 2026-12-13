# 10  /  Cursor

| **Brand** | Cursor |
|---|---|
| **Project** | Developer Acquisition Strategy |
| **Core skill** | Performance marketing |
| **One-line result** | Both cheapest ads failed the quality check. The next-best pair can take USD 152 (about R2,650) of the USD 188 budget. |

[**Read the case study**](CASE_STUDY.md) · [Review costs and retention](outputs/review_cost.csv) · [Campaign brief](../data/campaign_briefs/cursor.md)

HackerRank exercise · data as of 21 October 2026 · [`case_30`](../data/sample_marketing_requests.csv)

![Cost of passing reviews and guardrail results by market](outputs/cost.png)

![Reported viewing share at each creative’s last measured second](outputs/retention.png)

## Reproduce the decision

Run `python 10-cursor-developer-acquisition-strategy/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql), [segment query](../portfolio/video.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../README.md#data-and-method).

[Back to all ten projects](../README.md#project-index)
