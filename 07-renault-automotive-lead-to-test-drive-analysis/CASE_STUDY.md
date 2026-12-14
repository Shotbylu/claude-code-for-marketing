# Renault | Where do fleet buyers drop out before a test drive?

[ChatGPT for Marketing](../README.md) · **Funnel optimisation** · HackerRank exercise · data as of 13 April 2026

> **Of 46,376 impressions, 962 led to clicks and 89 to qualifying drives. Test a more specific headline.**

Lungelo Sibisi directed the exercise. ChatGPT performed the analysis and drafted this ad and dealer copy.

## Copy for the next test

**Ad headline**  Bring your delivery route to a Kangoo E-Tech test drive.

**Dealer reminder**  Your Kangoo E-Tech test drive is booked for [time] on [date] at [dealer]. We’ve reserved [trim]. Reply to confirm or choose another time.

Send the reminder only after the dealer confirms the vehicle. Test the headline separately so that the two changes can be evaluated independently.

## Two points worth testing

**Start with the ad.** Across the eligible dealer markets, 46,376 impressions yielded 962 clicks. That 97.93% drop was the largest proportional loss in case 18. The second opportunity is getting booked fleets to the right appointment in the West Midlands.

## Follow the funnel

ChatGPT summed the historical deliveries in each approved scope, including ads that fail the next booking check. It credited one attended Kangoo E-Tech drive per eligible business and calculated each drop against the preceding stage.

| Market | Impressions | Clicks | Bookings | Attended | Booked to attended |
|---|---:|---:|---:|---:|---:|
| Greater London | 24,107 | 505 | 132 | 45 | 34.09% |
| West Midlands | 22,269 | 457 | 162 | 44 | 27.16% |
| **Combined** | **46,376** | **962** | **294** | **89** | **30.27%** |

The combined loss was 69.44% from click to booking and 69.73% from booking to eligible attendance. The West Midlands produced 30 more bookings than London yet one fewer qualifying drive. Those differences include qualification. Only a subset of appointments received a no-show review.

## Conditional spend plan

**Booking and quality.** London ad 80 cost USD 4.50 per drive but missed the 18% no-show ceiling at 4/20. Prefer ad 75 at USD 5.92 with 12/13 reviewed appointments attended. In the Midlands, ad 76 cost USD 3.85 with 13/14 attended. Allocate USD 68 and USD 78 respectively, leaving USD 54.

**Attribution.** Two no-show reports due 14 April were pending at cutoff. The plan excludes them and treats undated numeric reports as published evidence only. Confirm settlement before booking.

[Charts](README.md) · [Regional and combined funnels](outputs/funnel.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../prompts/README.md#renault)
