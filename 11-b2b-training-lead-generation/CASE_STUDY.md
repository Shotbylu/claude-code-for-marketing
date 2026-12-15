# Training provider | How much can four campaign figures tell a client?

[Claude Code for Marketing](../README.md) · **Paid social and conversion optimisation** · Real client work · South Africa

> **85 leads at R340 each imply about R28,900 in spend. Channel profitability is still unknown.**

Lungelo Sibisi ran this campaign for a South African B2B training provider. These are summary figures from his CV and campaign records. The repo holds no customer-level data. Codex built the first calculations, charts and client update from that summary; Claude Code audited the figures, corrected the claims and redrew the charts.

## Client update

“Over three months we generated 85 B2B leads at R340 per lead. The landing-page conversion rate rose by 18% relative to its starting level. Conversion tracking was rebuilt in the same engagement, so part of that change may be measurement. Before we expand either channel, please tag each lead with its acquisition source and whether it became a qualified opportunity.”

## My work on the original campaign

As the freelance marketer, I handled both the ads and the path from the first click to an enquiry. I planned Meta and LinkedIn campaigns for new prospects, followed up with people who had shown interest and retargeted visitors. I designed a LinkedIn carousel for lead generation and tested copy, creative formats and audience segments.

## What changed after the click?

I worked on the landing pages and set up custom conversion events through server-side Google Tag Manager. I built a Google Sheets tracker so stakeholders could review spend, cost per lead and lead quality together. My CV also lists ROAS and CAC in that tracker. The summary row holds no revenue or customer counts, so neither can be checked here. My CV also lists 64 leads from ads for four qualification streams in the same engagement. The summary row does not show how those relate to the 85, so this page uses the 85 total only.

| Measure | Result | Basis |
|---|---:|---|
| B2B leads | 85 | Combined result over three months |
| Cost per lead | R340 | Reported campaign average |
| Landing-page conversion | +18% | Relative lift, equivalent to an index rising from 100 to 118 |
| Mean leads per month | 28.33 | 85 divided by 3 |
| Implied spend | R28,900 | Estimate from 85 × R340, subject to rounding |

**The 18% lift crosses a tracking change.** The same engagement set up server-side conversion events. When tracking changes, conversion rates before and after are not like for like, and a lift can come partly from better counting. The summary gives no starting conversion rate or traffic, so the lift cannot be turned into a rate or a number of extra leads.

## What sales needs to confirm

I would ask sales to mark which enquiries became qualified opportunities, then compare cost per qualified opportunity by channel. A low cost per enquiry can mask a weak sales pipeline. I would increase spend only where the quality review supports it.

**Attribution and evidence.** The figures come from my CV and campaign records, as a single summary row. They cannot identify a winning channel, isolate the effect of a particular test or establish revenue. The client’s lead records, landing-page traffic counts and billing data are not in this repo.

## How Claude Code checked this

- The audit re-derived 85 × R340 = R28,900, 28.33 leads a month and the 100 to 118 index. It found no arithmetic mismatch.
- It caught three claims to fix. The page said the client’s name was withheld, but Lungelo’s public CV names the client, so that claim is gone. The 18% lift was measured across a tracking change, now stated. And his CV mentions ROAS and CAC where this page said the totals cannot show revenue, now reconciled.
- `data-auditor` checks each figure against `campaign.csv` and `outputs/results.csv`. `decision-reviewer` challenges the client update. `/audit-study 11-b2b-training-lead-generation` runs both, then `verify.py`.
- Reuse the [training provider prompt](../playbook/README.md#training-provider).

[Charts](README.md) · [Reported figures](campaign.csv) · [Calculations](outputs/results.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../playbook/README.md#training-provider)
