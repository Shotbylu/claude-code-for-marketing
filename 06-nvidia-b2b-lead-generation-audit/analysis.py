"""Rebuild the NVIDIA case from the bundled, read-only SQLite files."""
from datetime import date
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import CONTEXT, FOCUS, bars, stat_panel

study = Study(__file__, "NVIDIA", ["case_55", "case_260"], "#48760B")
study.skill = "Conversion tracking"
audit = study.table("audit")
study.allocate()
labels = [f"Case {r.case_id[5:]}   /   Ad {r.ad_id[3:]}" for r in audit.itertuples()]
src = (f"Source: {study.folder.name} outputs/audit.csv · cases 55 and 260, deliveries 828, 829, 1010, 1011"
       " · HackerRank exercise data")
ad46 = audit.ad_id.eq("ad_46")
colours = [FOCUS if a else CONTEXT for a in ad46]
bars(study, "forms", "Ad 46 drew more form submissions than ad 47 in both cases",
     "Submitted guide forms, count · Northeast, cases 55 and 260",
     labels, audit.forms, "Submitted guide forms",
     "A submitted form is only the first step; it says nothing about guide downloads.",
     "number", colours=colours, source=src)
bars(study, "downloads", "Ad 46's zero is final in case 55 but still open in case 260",
     "Unique qualifying downloads in the latest report visible on 19 August 2026 · Northeast",
     labels, audit.reported_outcomes, "Unique qualifying downloads (reported)",
     "The dashboard placeholder of 0 is excluded. Pending means no count was available.",
     "number", colours=colours, source=src,
     annotations=["Pending review" if r.outcome_status == "pending" else
                  "0   Final after review" if r.finding == "final zero after review" else
                  f"{r.reported_outcomes:g}" for r in audit.itertuples()])
zero = audit[ad46]
final = zero[zero.finding.eq("final zero after review")].iloc[0]
still_open = zero[zero.finding.eq("await review")].iloc[0]
stat_panel(study, "zeros", "Both dashboards showed zero for ad 46, but only one is final",
           "Ad 46 on 19 August 2026 · Northeast, cases 55 and 260",
           [(f"{len(zero)}", "Dashboards displaying a zero", "Cases 55 and 260"),
            ("1", "Zero confirmed by a completed review", f"Case 55 · {final.outcome_id}"),
            ("1", "Zero still awaiting review", f"Case 260 · due {date.fromisoformat(still_open.review_due):%d %B}")],
           "Pausing on the display alone would treat an open measurement window as a failed launch.", source=src)
