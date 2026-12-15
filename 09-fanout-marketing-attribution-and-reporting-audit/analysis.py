"""Rebuild the Fanout case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import CONTEXT, FOCUS, bars, slope

study = Study(__file__, "Fanout", ["case_135"], "#6B46AB")
study.skill = "Data reconciliation"
revisions = study.table("revisions")
audit = study.table("reconciliation")
study.allocate()
src = lambda name: (f"Source: {study.folder.name} outputs/{name}.csv · case 135, deliveries 898 and 899"
                    " · HackerRank exercise data")
bars(study, "outcomes", "Stacking every report counts 212 cross-posts; the true count is 120",
     "Reported first cross-posts · US Eastern, one workspace qualifies once after both channels publish",
     ["All snapshots stacked", "Latest per delivery"], [audit.stacked_snapshots.sum(), audit.reported_outcomes.sum()],
     "Reported first cross-posts",
     "Delivery 898 was revised from 92 to 52. Delivery 899 contributed 68. The 92 extra are not extra posts.",
     "number", colours=[CONTEXT, FOCUS], source=src("reconciliation"))
bars(study, "spend", "A raw report join bills $1,944.40 for $777.76 of media",
     "Media spend, USD · US Eastern, spend belongs to each delivery even with several event rows",
     ["Raw join", "One row per delivery"], [audit.repeated_spend_usd.sum(), audit.spend_usd.sum()],
     "Media spend (USD)", "Five joined rows trace back to two eligible deliveries. Sydney is excluded.",
     colours=[CONTEXT, FOCUS], source=src("reconciliation"))
by_ad = revisions.sort_values("reported_on").groupby("ad_id")["count"]
cost = audit.set_index("ad_id").cpa_usd
slope(study, "ranking", "Revising ad 58 from 92 to 52 handed the lead to ad 61",
      "Reported first cross-posts per ad, count · first report and latest report, US Eastern",
      [f"Ad {a[3:]}" for a in by_ad.first().index], list(by_ad.first()), list(by_ad.last()),
      "First report", "Latest signed report",
      f"Cost per first cross-post at the latest report: ad 58 ${cost.ad_58:.2f}, ad 61 ${cost.ad_61:.2f}.",
      "number", source=src("revisions").replace("revisions.csv", "revisions.csv and reconciliation.csv"))
