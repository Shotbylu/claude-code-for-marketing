# 02  /  Target

| **Brand** | Target |
|---|---|
| **Project** | Apple Product Profitability Analysis |
| **Core skill** | Commercial analytics |
| **One-line result** | AirPods earned USD 480 (about R8,380) more profit after ad costs, even though the Watch ad cost less per sale. |

[**Read the case study**](CASE_STUDY.md) · [Unit economics and placement rankings](outputs/economics.csv) · [Campaign brief](../data/campaign_briefs/target.md)

HackerRank exercise · data as of 11 and 16 December 2026 · [`case_03`](../data/sample_marketing_requests.csv) · [`case_36`](../data/marketing_requests.csv) · [`case_532`](../data/marketing_requests.csv)

![Media-adjusted contribution by product and commercial brief](outputs/contribution.png)

![Media cost per fulfilled Apple unit after cancellations and returns](outputs/cost.png)

## Reproduce the decision

Run `python 02-target-apple-product-profitability-analysis/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../README.md#data-and-method).

[Back to all ten projects](../README.md#project-index)
