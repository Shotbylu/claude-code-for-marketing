"""Rebuild the IKEA case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import CONTEXT, FAIL, FOCUS, PASS, bars, waterfall

study = Study(__file__, "IKEA", ["case_02"], "#0058A3")
review = study.table("placement_review")
plan = study.allocate()
waterfall(study, "budget", "Two $77 caps leave $17 of the $171 budget unallocated",
          "Proposed spend, USD · approved placements only · worked-example convention",
          plan.budget_usd.iloc[0],
          [(f"{r.region} ad {r.ad_id[3:]}", r.conditional_usd) for r in plan.itertuples()], "USD",
          foot="Dated reports are missing, so the strict view holds all $171. This split is conditional.",
          remainder_label="Held back (unallocated)",
          source=f"Source: {study.folder.name} outputs/plan.csv · case_02 · HackerRank exercise data")
chicago = review[review.region.eq("Chicago")].sort_values(["reported_outcomes", "delivery_id"], ascending=[False, True])
state = {"clears": ("Pass", PASS), "fails": ("Fails", FAIL), "pending": ("Pending", CONTEXT)}
labels, notes, colours = [], [], []
for r in chicago.itertuples():
    labels.append(f"Delivery {r.delivery_id[9:]}   /   ad {r.ad_id[3:]}   /   {'18+' if r.eligible else '18\u201324'}")
    word, colour = ("Ineligible audience", FOCUS) if not r.eligible else state[r.reported_decision]
    notes.append(f"{r.reported_outcomes}   {word}" + (f"   {r.numerator:g}/{r.denominator} rejected" if r.reported_decision == "fails" else ""))
    colours.append(colour)
bars(study, "eligibility", "The four biggest Chicago counts all sit in an ineligible audience",
     "Reported eligible kit requests by delivery, count · Chicago, 10 deliveries · blue = ineligible audience",
     labels, chicago.reported_outcomes, "Reported eligible kit requests in each delivery",
     "Rejection rates are unsettled reports. Eligibility is checked first, then the 8% rejection ceiling.",
     "number", colours=colours, hatch=[x == "pending" for x in chicago.reported_decision], annotations=notes,
     left=.30, source=f"Source: {study.folder.name} outputs/placement_review.csv · case_02 · HackerRank exercise data")
