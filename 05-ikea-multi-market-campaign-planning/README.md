# 05  /  IKEA

| **Brand** | IKEA |
|---|---|
| **Project** | Multi-Market Campaign Planning |
| **Core skill** | Budget allocation |
| **One-line result** | Two approved audiences take USD 77 (about R1,340) each, leaving USD 17 of a USD 171 budget unspent. |

[**Read the case study**](CASE_STUDY.md) · [Audience and eligibility checks](outputs/placement_review.csv) · [Campaign brief](../data/campaign_briefs/ikea.md)

HackerRank exercise · data as of 17 January 2026 · [`case_02`](../data/sample_marketing_requests.csv)

![Conditional New York and Chicago split and reserve](outputs/budget.png)

![Why Chicago’s highest-volume delivery is ineligible](outputs/eligibility.png)

## Reproduce the decision

Run `python 05-ikea-multi-market-campaign-planning/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../README.md#data-and-method).

[Back to all ten projects](../README.md#project-index)
