"""Rebuild the LinkedIn case from the bundled, read-only SQLite files."""
import re
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import GREY, bars

study = Study(__file__, "LinkedIn", ["case_207"], "#0A66C2")
study.table("event_inventory")
activation = study.table("activation")
# The current shared ceiling is in the brief. Individual ceilings are in ad_limits.
request = study.requests.iloc[0]
terms = re.findall(r"shared cap published and effective on ([0-9-]+) (?:was|is) \$(\d+)", request.question)
shared = max((date, int(value)) for date,value in terms if date<=request.as_of)[1]
study.allocate(shared={request.case_id: shared})
bars(study, "cost", "Texas paid less for a first published campaign",
     "First verified publication per eligible organisation   /   Campaign Manager sandbox",
     activation.region, activation.cpa_usd, "Media cost per activated organisation (USD)",
     "Case 207  •  Reported spend divided by verified publications. The exercise records no install step.",
     colours=[study.accent,GREY])
bars(study, "activation", "New York lost more teams after the draft",
     "First publications as a share of created drafts   /   Separate audiences and ads",
     activation.region, activation.activation_pct, "Drafts reaching first verified publication (%)",
     "Case 207  •  The regional difference cannot isolate the effect of changing the message.", "pct",
     colours=[study.accent,GREY])
