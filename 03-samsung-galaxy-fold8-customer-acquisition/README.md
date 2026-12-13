# 03  /  Samsung

| **Brand** | Samsung |
|---|---|
| **Project** | Galaxy Fold8 Customer Acquisition |
| **Core skill** | Paid media optimisation |
| **One-line result** | Use the group chat ad in both states. It was the only option that cleared both return checks. |

[**Read the case study**](CASE_STUDY.md) · [Acquisition by market](outputs/acquisition.csv) · [Campaign brief](../data/campaign_briefs/samsung.md)

HackerRank exercise · data as of 21 March 2026 · [`case_10`](../data/sample_marketing_requests.csv)

![Retained Fold8 order costs and status in California and Texas](outputs/cost.png)

![Share still watching at the last measured boundary for each ad](outputs/retention.png)

## Reproduce the decision

Run `python 03-samsung-galaxy-fold8-customer-acquisition/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql), [segment query](../portfolio/video.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../README.md#data-and-method).

[Back to all ten projects](../README.md#project-index)
