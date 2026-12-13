# 07  /  Renault

| **Brand** | Renault |
|---|---|
| **Project** | Automotive Lead-to-Test-Drive Analysis |
| **Core skill** | Funnel optimisation |
| **One-line result** | Only 89 of 294 bookings led to eligible drives. The largest percentage drop came before the click. |

[**Read the case study**](CASE_STUDY.md) · [Regional and combined funnels](outputs/funnel.csv) · [Campaign brief](../data/campaign_briefs/renault.md)

HackerRank exercise · data as of 13 April 2026 · [`case_18`](../data/sample_marketing_requests.csv)

![Loss between each pair of funnel stages](outputs/loss.png)

![Reported cost per attended drive and dealer no-show decisions](outputs/cost.png)

## Reproduce the decision

Run `python 07-renault-automotive-lead-to-test-drive-analysis/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../README.md#data-and-method).

[Back to all ten projects](../README.md#project-index)
