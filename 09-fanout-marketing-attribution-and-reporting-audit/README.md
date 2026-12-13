# 09  /  Fanout

| **Brand** | Fanout |
|---|---|
| **Project** | Marketing Attribution and Reporting Audit |
| **Core skill** | Data reconciliation |
| **One-line result** | Replacing superseded reports brought the US Eastern count from 212 to 120 first cross-posts. |

[**Read the case study**](CASE_STUDY.md) · [Reconciliation by delivery](outputs/reconciliation.csv) · [Campaign brief](../data/campaign_briefs/fanout.md)

HackerRank exercise · data as of 9 April 2026 · [`case_135`](../data/marketing_requests.csv)

![First cross-posts before and after removing superseded reports](outputs/outcomes.png)

![Spend repeated by a raw join compared with unique delivery spend](outputs/spend.png)

## Reproduce the decision

Run `python 09-fanout-marketing-attribution-and-reporting-audit/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../README.md#data-and-method).

[Back to all ten projects](../README.md#project-index)
