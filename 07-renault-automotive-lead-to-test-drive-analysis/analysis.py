"""Rebuild the Renault case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import GREY, PALE, bars, cost_chart

study = Study(__file__, "Renault", ["case_18"], "#966000")
funnel = study.table("funnel")
dealers = study.table("options")
study.allocate()
total = funnel.set_index("region").loc["Combined"]
bars(study, "loss", "The largest loss comes before the first click",
     "Eligible deliveries in Greater London and the West Midlands   /   Loss at each step",
     ["Impression to click", "Click to booking", "Booking to drive"],
     [total.impression_loss_pct,total.click_loss_pct,total.booking_loss_pct],
     "Share of the previous stage lost (%)",
     "Case 18  •  The last step includes qualification losses. Only a subset of bookings had a no-show review.",
     "pct", colours=[study.accent,PALE,GREY])
cost_chart(study, dealers, "London’s cheapest drive fails the quality check",
           "Dealer market and ad number   /   Maximum reviewed no-show rate of 18%",
           "Cost per attended eligible test drive (USD)",
           "Case 18  •  Reported costs. Pending dealer reviews cannot qualify an ad for the next booking.")
