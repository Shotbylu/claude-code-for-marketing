# 08  /  LinkedIn

| **Brand** | LinkedIn |
|---|---|
| **Project** | User Onboarding Campaign Analysis |
| **Core skill** | Growth marketing |
| **One-line result** | Prioritise Texas. A first publication cost $5.82 (about R102) there and $8.15 (about R142) in New York. |

[**Read the case study**](CASE_STUDY.md) · [Onboarding by state](outputs/activation.csv) · [Campaign brief](../data/campaign_briefs/linkedin.md)

HackerRank exercise · data as of 25 August 2026 · [`case_207`](../data/marketing_requests.csv)

![Share of drafts reaching verified publication in each state](outputs/activation.png)

![Media cost per activated organisation](outputs/cost.png)

## Reproduce the decision

Run `python 08-linkedin-user-onboarding-campaign-analysis/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../README.md#data-and-method).

[Back to all ten projects](../README.md#project-index)
