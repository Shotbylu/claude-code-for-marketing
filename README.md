# Lungelo Sibisi · Paid media & performance marketing

**I turn ad spend into leads and sales, and I can show which rand did the work.** I'm a paid media and performance marketing specialist in South Africa with 4 years across automotive, B2B, energy, mining and education. I plan campaigns on Meta, Google, LinkedIn and TikTok, set up the tracking, and read the results in GA4, Looker Studio, SQL and Python.

[LinkedIn](https://www.linkedin.com/in/lungelo-sibisi) · [CV](resources/Lungelo-Sibisi-CV.pdf) · [Portfolio PDF](resources/Lungelo-Sibisi-Portfolio.pdf) · [70-second walkthrough](walkthrough/starbucks.mp4) · [Dashboard data](dashboard/README.md)

## Results from my own campaigns

| Where | What I delivered |
|---|---|
| [Mazda Southern Africa](real-work/CASE_STUDY.md) | **210 test-drive enquiries and 140 dealer leads** in 3 months from Google Ads and Local SEO |
| [Mazda Southern Africa](real-work/CASE_STUDY.md) | **R20 million a year** in budget managed across 4 agencies, with **93%** accurate conversion tracking |
| [B2B training provider](11-b2b-training-lead-generation/CASE_STUDY.md) | **85 B2B leads at R340 each** in 3 months, with an **18%** lift in landing-page conversion |

## What the ten exercise studies show

Ten brands, ten questions a marketing team asks before spending more. Each study ends in a clear spending decision, backed by SQL and Python that anyone can rerun.

![The order-ahead shot drew 36 of 73 clicks in one second of the Starbucks video](04-starbucks-video-creative-performance-analysis/outputs/clicks.png)

- [Target](02-target-apple-product-profitability-analysis/CASE_STUDY.md) · The cheaper ad isn't always the profitable one. AirPods earned **USD 480 (about R8,380)** more profit than the Apple Watch ad.
- [Starbucks](04-starbucks-video-creative-performance-analysis/CASE_STUDY.md) · One second of video drew **36 of 73** clicks. I'd test that shot as the opener. [Watch the walkthrough](walkthrough/starbucks.mp4) ([transcript](walkthrough/transcript.md)).
- [Fanout](09-fanout-marketing-attribution-and-reporting-audit/CASE_STUDY.md) · Double counting inflated results from **120 to 212** and pointed the budget at the wrong ad.

**About the data** · Studies 01 to 10 are my independent analyses of HackerRank marketing exercises that use real brand names. The figures describe the exercise scenarios, not the brands' real performance. Amounts are in USD as supplied. Rand figures use R17.46 per USD (SARB reference rate, 10 December 2026). Study 11 and the Mazda page are my own client work.

## Project index

Open a project for its charts, SQL and results. The last column goes straight to the one-page decision.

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
| 11 | Training provider (client work) | [B2B Training Lead Generation](11-b2b-training-lead-generation/) | Paid social and conversion optimisation | [Read](11-b2b-training-lead-generation/CASE_STUDY.md) |

## Data and method

The exercise studies draw on eight SQLite databases, 30 [campaign briefs](data/campaign_briefs/) and 14 independent requests, each with its own cutoff, success event and budget. I count only the qualifying outcome, use the latest version of each report, check quality limits before ranking on cost and stop when the authorised budget runs out.

The supplied reports lack settlement dates, so every spending plan is conditional on dated confirmation. [Reading the outputs](portfolio/README.md) sets out the settlement rule, the checks and the columns. The [shared SQL](portfolio/base.sql) implements them.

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
