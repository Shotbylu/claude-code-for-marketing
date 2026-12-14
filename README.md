# ChatGPT for Marketing

**A marketing portfolio by [Lungelo Sibisi](https://www.linkedin.com/in/lungelo-sibisi-6745aa21b/) · Paid media specialist · South Africa**

I used ChatGPT to do all the analysis and execution for this portfolio. I chose the marketing problems, supplied the data and set the rules for what would count as a result. Working through Codex, ChatGPT wrote and ran the SQL and Python, analysed the ads, drafted copy, built media plans and produced the charts, dashboard and video walkthrough.

[Browse the 10 briefs](#project-index) · [Try the prompts](prompts/README.md) · [Watch the 70-second walkthrough](walkthrough/starbucks.mp4) · [Portfolio PDF](resources/Lungelo-Sibisi-Portfolio.pdf) · [CV](resources/Lungelo-Sibisi-CV.pdf)

## Which second of a Starbucks ad would ChatGPT move?

> **My brief**
>
> Starbucks: second-by-second video retention and CTA-click analysis, tie to the real video files, recommend an opening-shot change with a timestamp.

**ChatGPT recommended opening with the phone screen at 00:03.** In the Seattle exercise, 490 of 1,180 playbacks ended before that shot. The next second drew 36 of the 73 recorded clicks.

![The order-ahead screen drew 36 clicks in one second. The opening three seconds drew 14.](04-starbucks-video-creative-performance-analysis/outputs/clicks.png)

**The next step is an A/B test.** Swap the first second with the phone shot and keep everything else fixed. Keep the new cut only if it lowers the cost of a fulfilled first app order and seven-day uninstalls stay at or below 10%.

[See the edit instructions](04-starbucks-video-creative-performance-analysis/CASE_STUDY.md) · [Check the four measured intervals](04-starbucks-video-creative-performance-analysis/outputs/moments.csv) · [Read the video transcript](walkthrough/transcript.md)

## Project index

The ten projects below use HackerRank marketing exercises. I used exercise briefs about real brands and sample data to explore decisions a marketer makes at work. The recommendations are proposals. No live ads were placed or budgets spent for these exercises.

Open a brand for my assignment, a reusable prompt and the charts. Open the deliverable to see ChatGPT’s response and the evidence behind it.

| # | Brand | Marketing skill | What ChatGPT produced | Key finding |
|---|---|---|---|---|
| 01 | [Ramp](01-ramp-b2b-demo-conversion-optimisation/) | A/B testing | [Rollout brief](01-ramp-b2b-demo-conversion-optimisation/CASE_STUDY.md) | 100 attended demos against 44 at equal spend. |
| 02 | [Target](02-target-apple-product-profitability-analysis/) | Commercial analytics | [Product selection](02-target-apple-product-profitability-analysis/CASE_STUDY.md) | AirPods earned $480 (about R8,380) more after media in one brief. |
| 03 | [Samsung](03-samsung-galaxy-fold8-customer-acquisition/) | Paid media optimisation | [Regional media plan](03-samsung-galaxy-fold8-customer-acquisition/CASE_STUDY.md) | One creative passed the return check in both states. |
| 04 | [Starbucks](04-starbucks-video-creative-performance-analysis/) | Creative strategy | [Video edit brief](04-starbucks-video-creative-performance-analysis/CASE_STUDY.md) | One second drew 36 of 73 clicks. Test it as the opener. |
| 05 | [IKEA](05-ikea-multi-market-campaign-planning/) | Budget allocation | [Budget split](05-ikea-multi-market-campaign-planning/CASE_STUDY.md) | Two $77 placements leave $17 (about R300) unallocated. |
| 06 | [NVIDIA](06-nvidia-b2b-lead-generation-audit/) | Conversion tracking | [Tracking audit](06-nvidia-b2b-lead-generation-audit/CASE_STUDY.md) | Only one of two reported zeroes justified a pause. |
| 07 | [Renault](07-renault-automotive-lead-to-test-drive-analysis/) | Funnel optimisation | [Ad and dealer copy](07-renault-automotive-lead-to-test-drive-analysis/CASE_STUDY.md) | The Midlands booked 30 more drives than London but delivered one fewer. |
| 08 | [LinkedIn](08-linkedin-user-onboarding-campaign-analysis/) | Growth marketing | [Onboarding copy test](08-linkedin-user-onboarding-campaign-analysis/CASE_STUDY.md) | Texas delivered 36 more first publications on fewer clicks. |
| 09 | [Fanout](09-fanout-marketing-attribution-and-reporting-audit/) | Data reconciliation | [Corrected performance report](09-fanout-marketing-attribution-and-reporting-audit/CASE_STUDY.md) | Removing a superseded count changed the winning ad. |
| 10 | [Cursor](10-cursor-developer-acquisition-strategy/) | Performance marketing | [Scaling recommendation](10-cursor-developer-acquisition-strategy/CASE_STUDY.md) | Both cost leaders exceeded the 16% failure limit. |

## From campaign files to a dashboard

ChatGPT combined 113 ad deliveries into a [single reporting table](dashboard/portfolio_results.csv). Try filtering to **Starbucks** and then **fails**. The Boston video cost $6 per first order (about R105), but its 12% uninstall rate exceeded the 10% limit. The cheaper order came with a reason to pause.

[Interactive Looker Studio dashboard](https://datastudio.google.com/reporting/4ffd2d75-999a-4e48-9619-33cc135b4428/page/tEnnC) · [See results without signing in](dashboard/README.md) · [Inspect the export script](dashboard/export.py)

## How I use ChatGPT with my own marketing experience

I work in paid search, paid social and reporting with GA4 and Looker Studio. These campaign results come from my professional experience. ChatGPT’s role here was to analyse the figures I supplied and present them for this portfolio.

- **[B2B training provider](11-b2b-training-lead-generation/)** · I generated 85 leads at R340 each in three months. ChatGPT used four anonymised figures to [draft a client update](11-b2b-training-lead-generation/CASE_STUDY.md) and explain why the totals alone cannot identify the best channel.
- **[Mazda Southern Africa](real-work/CASE_STUDY.md)** · My work generated 210 test-drive enquiries and 140 dealer leads in three months. ChatGPT used the summary to outline how to check whether those two counts describe the same customers.

[LinkedIn](https://www.linkedin.com/in/lungelo-sibisi-6745aa21b/) · [Public CV](resources/Lungelo-Sibisi-CV.pdf) · [Download the portfolio](resources/Lungelo-Sibisi-Portfolio.pdf)

## Data and method

ChatGPT worked with eight SQLite databases and 14 independent requests. Each request defines its own outcome, deadline, quality limit and budget. Only Starbucks, Samsung and Cursor have video segment data among the ten selected brands.

The source reports lack settlement dates for the populated figures. The plans show what the supplied worked examples would allow. **No proposed spend has dated confirmation.** Dollar figures are USD. Approximate rand figures use a fixed illustrative R17.46 per dollar.

[How ChatGPT handled attribution and missing dates](portfolio/README.md) · [Shared SQL](portfolio/base.sql) · [Verification checks](verify.py)

## How to run

The analysis runs locally without a ChatGPT subscription or an API key. The scripts reproduce the numbers and charts. The prompts let you explore the marketing decisions separately.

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
