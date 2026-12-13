# Renault | Automotive Lead-to-Test-Drive Analysis

**Funnel optimisation** · HackerRank exercise · data as of 13 April 2026

> **In short:** The ads got 46,376 impressions, 962 clicks, 294 test-drive bookings and 89 test drives. The biggest loss came before the click, so the ad itself is the first fix.

## Where does the test-drive funnel lose the most people?

**Start with the ad.** Across the eligible dealer markets, 46,376 impressions yielded 962 clicks. That 97.93% drop was the largest proportional loss in case 18. The second opportunity is getting booked fleets to the right appointment in the West Midlands.

## Follow the funnel

I summed the historical deliveries in each approved scope, including ads that fail the next booking check. I credited one attended Kangoo E-Tech drive per eligible business and calculated each drop against the preceding stage.

| Market | Impressions | Clicks | Bookings | Attended | Booked to attended |
|---|---:|---:|---:|---:|---:|
| Greater London | 24,107 | 505 | 132 | 45 | 34.09% |
| West Midlands | 22,269 | 457 | 162 | 44 | 27.16% |
| **Combined** | **46,376** | **962** | **294** | **89** | **30.27%** |

The combined loss was 69.44% from click to booking and 69.73% from booking to eligible attendance. The West Midlands produced 30 more bookings than London yet one fewer qualifying drive. Those differences include qualification. Only a subset of appointments received a no-show review.

## Test a more specific promise

Test “Bring your delivery route to a Kangoo E-Tech test drive” against the current headline with the image, audience and CTA fixed. Judge it on cost per eligible drive. Ask the Midlands dealer to confirm the featured trim and appointment time in its reminder.

**Booking and quality.** London ad 80 cost USD 4.50 per drive but missed the 18% no-show ceiling at 4/20. Prefer ad 75 at USD 5.92 with 12/13 reviewed appointments attended. In the Midlands, ad 76 cost USD 3.85 with 13/14 attended. Allocate USD 68 and USD 78 respectively, leaving USD 54.

**Attribution.** Two no-show reports due 14 April were pending at cutoff. The plan excludes them and treats undated numeric reports as published evidence only. Confirm settlement before booking.

[Charts](README.md) · [Regional and combined funnels](outputs/funnel.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)
