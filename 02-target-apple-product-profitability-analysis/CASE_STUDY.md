# Target | Which Apple ad left more money after media costs?

[ChatGPT for Marketing](../README.md) · **Commercial analytics** · HackerRank exercise · data as of 11 and 16 December 2026

> **AirPods earned $480 (about R8,380) more after ad costs in one comparison, despite selling 48 fewer units.**

I asked ChatGPT to find the strongest commercial case. Its recommendation depends on the margin in each brief.

## Buyer’s note

Under the $18 Watch margin, select AirPods. At $22 in the other brief, select Watch. Record the margin agreement beside each recommendation. In Chicago, request that agreement before making a profit claim.

## Where the recommendation changes

**The highest measured contribution was USD 4,819.36 for Apple Watch in the Twin Cities Instagram feed**, scope 1379. The same product had the lowest cost per unit in both priced briefs. In scope 1441, however, the AirPods margin outweighed the Watch volume advantage.

## From order lines to contribution

ChatGPT ranked ads within each scope by media spend divided by net paid, fulfilled Apple units. The event already deducts returns and cancellations. It multiplied those units by the signed contribution in each independent request, then subtracted media spend. Credits were already included.

| Case · scope | Product and ad | Spend (USD) | Net units | Cost/unit | Margin/unit | After media |
|---|---|---:|---:|---:|---:|---:|
| 36 · 1379 | Watch · 09 | 1,340.64 | 280 | 4.79 | 22 | **4,819.36** |
| 36 · 1379 | AirPods · 11 | 1,340.64 | 224 | 5.99 | 25 | 4,259.36 |
| 532 · 1441 | Watch · 09 | 1,261.56 | 240 | 5.26 | 18 | 3,058.44 |
| 532 · 1441 | AirPods · 11 | 1,261.56 | 192 | 6.57 | 25 | **3,538.44** |

All monetary columns are USD. For the next USD 125 block, choose Watch under case 36 terms and AirPods under case 532 terms. In the latter, AirPods contributed **USD 480 more** despite selling 48 fewer units. These are historical contributions, with no forecast of incremental profit.

## What changes in Chicago?

Case 03 has no signed margins. The Chicago Facebook cost leader, ad 08, cost USD 3.37 per net unit but recorded 4 late orders out of 23. The 6% service limit allows only one. Choose ad 06 at USD 4.27 with 1/24 late. Its USD 73 ceiling leaves USD 112 unused. The Twin Cities Facebook cap was zero.

**Attribution and quality.** All four priced options passed the 6% limit. Undated numeric reports support the comparison only under the worked examples. Hold spend pending dated confirmation and omit open reviews. The available terms support contribution comparisons only in the two priced scopes.

[Charts](README.md) · [Unit economics and placement rankings](outputs/economics.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../prompts/README.md#target)
