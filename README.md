# Paid media & performance marketing portfolio

I’m Lungelo Sibisi, a paid media and performance marketing specialist working in South Africa. I use GA4 and Looker Studio for measurement and reporting, and SQL and Python to check which results justify the next spend decision. These ten studies show how I evaluate creative, acquisition costs, attribution and budget limits. The dataset uses USD. I apply the same principles to campaigns priced in South African rand (ZAR).

**About the data** · These are independent analyses of HackerRank marketing exercises using real brand names. The figures describe the supplied scenarios. They are independent portfolio work and make no claim about live brand performance.

## Three decisions to explore

- [Target](02-target-apple-product-profitability-analysis/CASE_STUDY.md) · The cheaper Apple Watch ad lost to AirPods by **USD 480** after media costs in one brief.
- [Starbucks](04-starbucks-video-creative-performance-analysis/CASE_STUDY.md) · A single second of the pickup video accounted for **36 of 73** recorded CTA clicks. I would test that shot first.
- [Fanout](09-fanout-marketing-attribution-and-reporting-audit/CASE_STUDY.md) · Replacing a superseded report reduced the cross-post count from **212 to 120** and changed which ad deserved the budget.

## Project index

Open a project for both charts, the SQL and the results. The last column goes directly to the one-page decision.

| # | Brand | Project | Core skill | Case study |
|---|---|---|---|---|
| 01 | Ramp | [B2B Demo Conversion Optimisation](01-ramp-b2b-demo-conversion-optimisation/) | A/B testing | [Read](01-ramp-b2b-demo-conversion-optimisation/CASE_STUDY.md) |
| 02 | Target | [Apple Product Profitability Analysis](02-target-apple-product-profitability-analysis/) | Commercial analytics | [Read](02-target-apple-product-profitability-analysis/CASE_STUDY.md) |
| 03 | Samsung | [Galaxy Fold8 Customer Acquisition](03-samsung-galaxy-fold8-customer-acquisition/) | Paid media optimisation | [Read](03-samsung-galaxy-fold8-customer-acquisition/CASE_STUDY.md) |
| 04 | Starbucks | [Video Creative Performance Analysis](04-starbucks-video-creative-performance-analysis/) | Creative strategy | [Read](04-starbucks-video-creative-performance-analysis/CASE_STUDY.md) |
| 05 | IKEA | [Multi-Market Campaign Planning](05-ikea-multi-market-campaign-planning/) | Budget allocation | [Read](05-ikea-multi-market-campaign-planning/CASE_STUDY.md) |
| 06 | NVIDIA | [B2B Lead Generation Audit](06-nvidia-b2b-lead-generation-audit/) | Conversion tracking | [Read](06-nvidia-b2b-lead-generation-audit/CASE_STUDY.md) |
| 07 | Renault | [Automotive Lead-to-Test-Drive Analysis](07-renault-automotive-lead-to-test-drive-analysis/) | Funnel optimisation | [Read](07-renault-automotive-lead-to-test-drive-analysis/CASE_STUDY.md) |
| 08 | LinkedIn | [User Onboarding Campaign Analysis](08-linkedin-user-onboarding-campaign-analysis/) | Growth marketing | [Read](08-linkedin-user-onboarding-campaign-analysis/CASE_STUDY.md) |
| 09 | Fanout | [Marketing Attribution and Reporting Audit](09-fanout-marketing-attribution-and-reporting-audit/) | Data reconciliation | [Read](09-fanout-marketing-attribution-and-reporting-audit/CASE_STUDY.md) |
| 10 | Cursor | [Developer Acquisition Strategy](10-cursor-developer-acquisition-strategy/) | Performance marketing | [Read](10-cursor-developer-acquisition-strategy/CASE_STUDY.md) |

## Data and method

The repository includes eight SQLite databases, 30 [campaign briefs](data/campaign_briefs/), 500 [requests](data/marketing_requests.csv), 37 [sample requests](data/sample_marketing_requests.csv) and the supplied response files. The studies use **14 independent requests**. Each has its own cutoff, success event and budget. Spending proposals are separate scenarios.

**Settlement is the main limitation.** A result is confirmed only if its report was available and its explicit `settles_on` date was on or before the request’s `as_of` date. Later settlements are pending and cannot affect the decision. A missing date leaves settlement unverified. Every populated outcome-stage row and every populated secondary numerator in this snapshot lacks that date. The strict view therefore has no date-confirmed cost per outcome and releases no spend.

The [worked examples](data/sample_output.csv) treat populated reports with blank dates as usable. I present that **conditional view** in the case studies and charts. It excludes pending reviews and future reports. Every project keeps the two views separate in `outputs/results.csv` and `outputs/plan.csv`. Require dated confirmation before acting on any proposal.

| Check | How it works |
|---|---|
| Scope | Match request, campaign, brand, scope and ad. Keep ineligible records visible for audit and exclude them from the buy. |
| Attribution | Use the latest visible revision for each delivery and event. Count only the requested qualifying outcome. Keep a measured zero distinct from an unknown result. |
| Unit cost | Divide total spend by total qualifying outcomes for the same cohort. A zero or missing count has no unit cost. Target’s net event already deducts returns and cancellations. |
| Quality | Divide the secondary numerator by its denominator, multiply by 100 and apply the request’s operator and limit before rounding. Flag the cost leader if it fails. |
| Budget | Use the latest published and effective ad limits, remaining capacity, scope ceilings and applicable shared caps. Stop when the authorised room runs out. |
| Video | Among these ten brands, only Starbucks (64 segment rows), Samsung (44) and Cursor (44) have video metrics. Only their six MP4s are included. Each study uses its own request’s visible intervals. Starbucks labels estimates between boundaries. |

The [shared SQL](portfolio/base.sql) implements the reporting rules. [Reading the outputs](portfolio/README.md) explains the columns, assumptions and checks.

## How to run

With [uv](https://github.com/astral-sh/uv) installed, run this command from the repository root.

```powershell
uv run --no-project --python 3.12 --with-requirements requirements.txt python run_all.py
```

Alternatively, use Python 3.11 or newer in a virtual environment. The analyses run offline once the two dependencies are installed. From the repository root in PowerShell, run

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run_all.py
```

With an active Python environment, run `python run_all.py` on any platform. To rebuild one case, run `python 01-ramp-b2b-demo-conversion-optimisation/analysis.py`. Use `python verify.py` to check the existing outputs without regenerating charts.

The scripts open the databases read-only and write to the individual project output folders. The verification step checks source values, pending results, budgets, local links and all six selected worked allocations. No live platform access or account credentials are needed.
