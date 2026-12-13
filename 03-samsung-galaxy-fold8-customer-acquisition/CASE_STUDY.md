# Samsung | Galaxy Fold8 Customer Acquisition

**Paid media optimisation** · HackerRank exercise · data as of 21 March 2026

> **In short:** One phone ad worked in both states. The cheaper rivals had more than double the allowed product returns, so I didn't fund them.

## Can one Fold8 ad cover both markets?

**Use the group chat ad in both states, subject to settlement.** The cheapest alternatives each returned 4 of 21 reviewed orders, more than double the 8% limit. The next dollar belongs in Texas once California reaches its cap.

## What each state would buy

I used the approved switcher households in case 10. A sale counts once per eligible household when its paid, fulfilled order survives the return window. I divided media spend by these retained orders and checked each local return cohort separately.

| State · scope | Ad | Spend (USD) | Kept | USD per order | Returns | Call |
|---|---|---:|---:|---:|---:|---|
| California · 42 | 42 | 52 | 17 | 3.06 | 19.05% | Reject |
| California · 42 | **41** | 64 | 14 | 4.57 | 6.67% | USD 103 |
| Texas · 36 | 43 | 62 | 17 | 3.65 | 19.05% | Reject |
| Texas · 36 | **41** | 64 | 13 | 4.92 | 7.14% | USD 74 |

The proposed split uses USD 177. California is full. Texas has [USD 3 of headroom](outputs/headroom.csv) under a USD 77 ceiling.

## What the video adds

At 4.963 seconds the [group chat video](../data/media/samsung/fold8-keep-group-chats-1127073049896464.mp4) retained 350/606 starts in California (57.76%) and 415/809 in Texas (51.30%) for ad 41. Texas ad 43 retained 56.07% at the same instant but failed on returns. Keep the return check ahead of viewing metrics.

The [Quick Share video](../data/media/samsung/fold8-quick-share-2640137879781161.mp4) was measured to 7.799 seconds. Both files run for 15.019 seconds. The [segment records](outputs/segments.csv) cover only part of each film.

**Attribution and quality.** California ad 43 and Texas ad 45 still had pending return reports on 21 March. Neither can change the decision. Published figures lack settlement dates, so the split follows the worked examples and requires dated confirmation.

[Charts](README.md) · [Acquisition by market](outputs/acquisition.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)
