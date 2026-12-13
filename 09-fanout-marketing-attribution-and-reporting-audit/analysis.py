"""Rebuild the Fanout case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import ALERT, PALE, bars

study = Study(__file__, "Fanout", ["case_135"], "#6B46AB")
study.table("revisions")
audit = study.table("reconciliation")
study.allocate()
bars(study, "outcomes", "Stacking revisions adds 92 extra cross-posts",
     "US Eastern   /   One workspace can qualify once, after both channels publish",
     ["All snapshots", "Latest per delivery"], [audit.stacked_snapshots.sum(),audit.reported_outcomes.sum()],
     "Reported first cross-posts",
     "Case 135  •  Delivery 898 was revised from 92 to 52. Delivery 899 contributed 68.", "number",
     colours=[ALERT,study.accent])
bars(study, "spend", "A raw report join repeats the media bill",
     "US Eastern   /   Spend belongs to each delivery, even when it has several event rows",
     ["Raw join", "One row per delivery"], [audit.repeated_spend_usd.sum(),audit.spend_usd.sum()],
     "Media spend (USD)", "Case 135  •  Five joined rows trace back to two eligible deliveries. Sydney is excluded.",
     colours=[PALE,study.accent])
