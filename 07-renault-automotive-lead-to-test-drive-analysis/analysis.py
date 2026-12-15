"""Rebuild the Renault case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import CONTEXT, FOCUS, bars, cost_chart, funnel as funnel_chart

study = Study(__file__, "Renault", ["case_18"], "#966000")
study.skill = "Funnel optimisation"
funnel = study.table("funnel")
dealers = study.table("options")
study.allocate()
total = funnel.set_index("region").loc["Combined"]
tail = " · case 18 · HackerRank exercise data"
src = lambda name: f"Source: {study.folder.name} outputs/{name}.csv{tail}"
bars(study, "loss", "97.93% of impressions never become a click, the largest loss",
     "Share of the previous step lost, % · Greater London and West Midlands combined, eligible deliveries",
     ["Impression to click", "Click to booking", "Booking to attended drive"],
     [total.impression_loss_pct, total.click_loss_pct, total.booking_loss_pct],
     "Share of the previous step lost (%)",
     "The last step includes qualification losses. Only some bookings had a no-show review.",
     "pct", colours=[FOCUS, CONTEXT, CONTEXT], source=src("funnel"))
funnel_chart(study, "funnel", "46,376 impressions became 89 attended test drives",
             "Eligible deliveries, count at each step · Greater London and West Midlands combined",
             ["Impressions", "Clicks", "Bookings", "Attended drives"],
             [total.views, total.clicks, total.bookings, total.drives], "Count",
             "Counts include ads that fail the no-show check. Attended drives credit one per eligible business.",
             source=src("funnel"))
cost_chart(study, dealers, "London's cheapest test drive fails the no-show limit",
           "Cost per attended eligible test drive, USD · 8 ads in 2 dealer markets, labelled market / ad number",
           "Cost per attended eligible test drive (USD)",
           "No-show limit is 18% of reviewed bookings. Pending dealer reviews cannot qualify an ad for the next booking.",
           source=src("options"))
