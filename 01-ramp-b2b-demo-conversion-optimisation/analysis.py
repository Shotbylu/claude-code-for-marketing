"""Rebuild the Ramp case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import ALERT, PALE, bars, fmt

study = Study(__file__, "Ramp", ["case_48", "case_250"], "#397451")
arms = study.table("arms")
study.allocate()
names = ["48   /   Original", "48   /   New opener", "250   /   Original", "250   /   Opener + CTA"]
colours = [PALE, study.accent, PALE, study.accent]
bars(study, "cost", "The opening line cut demo cost by 56%",
     "Northeast LinkedIn feed   /   Equal spend within each randomised comparison",
     names, arms.cpa_usd, "Cost per attended qualified demo (USD)",
     "Tests 48 and 250  •  Reported results. Only test 48 kept the button label fixed.", colours=colours)
bars(study, "quality", "All four arms stayed inside the no-show limit",
     "Reviewed appointments   /   Dashed line marks the 20% ceiling",
     names, arms.guardrail_pct, "No-shows in the reviewed cohort (%)",
     "Cases 48 and 250  •  The review denominator differs from total bookings.", "pct",
     colours=[ALERT if x == 0 else c for x, c in zip(arms.passes, colours)], limit=20,
     annotations=[f"{fmt(r.guardrail_pct, 'pct')}   {r.numerator}/{r.denominator}" for r in arms.itertuples()])
