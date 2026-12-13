"""Rebuild the IKEA case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import ALERT, PALE, bars

study = Study(__file__, "IKEA", ["case_02"], "#0058A3")
review = study.table("placement_review")
plan = study.allocate()
bars(study, "budget", "Both approved placements reach their caps",
     "Allocation under the worked-example convention   /   USD 171 available",
     [*plan.region, "Held back"], [*plan.conditional_usd, plan.case_balance_usd.iloc[0]],
     "Proposed spend or reserve (USD)", "Case 02  •  Each market permits USD 77. The reserve stays unallocated.",
     colours=[study.accent,study.accent,PALE])
chicago = review[review.delivery_id.isin(["delivery_20","delivery_15","delivery_16"])].sort_values(
    "reported_outcomes", ascending=False)
bars(study, "eligibility", "The biggest Chicago count is outside the buy",
     "Delivery ID and decision   /   Kit requests in three competing records",
     ["20   /   Ineligible", "15   /   Fails quality", "16   /   Approved scope"], chicago.reported_outcomes,
     "Reported eligible kit requests in each delivery",
     "Case 02  •  Check the audience first, then apply the 8% rejection ceiling to the approved placement.",
     "number", colours=[PALE,ALERT,study.accent])
