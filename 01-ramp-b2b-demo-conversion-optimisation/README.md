# 01  /  Ramp

| **Brand** | Ramp |
|---|---|
| **Project** | B2B Demo Conversion Optimisation |
| **Core skill** | A/B testing |
| **One-line result** | The new opening line cut reported cost per attended demo by 56% in the test that kept the button fixed. |

[**Read the case study**](CASE_STUDY.md) · [Comparison records](outputs/arms.csv) · [Campaign brief](../data/campaign_briefs/ramp.md)

HackerRank exercise · data as of 16 January 2026 · [`case_48`](../data/marketing_requests.csv) · [`case_250`](../data/marketing_requests.csv)

![Reported cost per attended qualified demo for four randomised arms](outputs/cost.png)

![Reviewed no-shows in each arm against the 20% ceiling](outputs/quality.png)

## Reproduce the decision

Run `python 01-ramp-b2b-demo-conversion-optimisation/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../README.md#data-and-method).

[Back to all ten projects](../README.md#project-index)
