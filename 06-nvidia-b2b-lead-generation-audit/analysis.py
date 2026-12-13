"""Rebuild the NVIDIA case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import GREY, PALE, bars

study = Study(__file__, "NVIDIA", ["case_55", "case_260"], "#48760B")
audit = study.table("audit")
study.allocate()
labels = [f"{r.case_id[5:]}   /   Ad {r.ad_id[3:]}" for r in audit.itertuples()]
bars(study, "forms", "A submitted form only starts the journey",
     "Northeast   /   Form submissions by request and ad number", labels, audit.forms,
     "Submitted guide forms", "Cases 55 and 260  •  Count the first qualifying guide delivery after an eligible click.",
     "number", colours=[GREY,study.accent,GREY,study.accent])
bars(study, "downloads", "Two dashboard zeros need different decisions",
     "Northeast   /   Latest qualifying report visible on 19 August 2026",
     labels, audit.reported_outcomes, "Unique qualifying downloads in the reported view",
     "Cases 55 and 260  •  Pending means no count was available. The dashboard placeholder is excluded.",
     "number", colours=[PALE,study.accent,PALE,study.accent],
     annotations=["Pending review" if r.outcome_status == "pending" else
                  "0   Final review" if r.finding == "final zero after review" else
                  f"{r.reported_outcomes:g}" for r in audit.itertuples()])
