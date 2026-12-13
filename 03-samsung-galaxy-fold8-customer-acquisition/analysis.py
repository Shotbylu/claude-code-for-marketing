"""Rebuild the Samsung case from the bundled, read-only SQLite files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from portfolio.core import Study
from portfolio.figures import cost_chart, retention

study = Study(__file__, "Samsung", ["case_10"], "#194CAF", video=True)
acquisition = study.table("acquisition")
plan = study.allocate()
study.save("headroom", plan.assign(scope_room_usd=plan.scope_cap_usd - plan.conditional_usd))
cost_chart(study, acquisition, "Both markets favour the group chat ad",
           "Market and ad number   /   Return ceiling of 8% applied separately in each state",
           "Cost per retained Fold8 switcher order (USD)",
           "Case 10  •  Reported costs. Cheaper ads 42 in California and 43 in Texas both failed the returns check.")
retention(study, "Playback windows differ by creative",
          "Market, ad number and last measured second   /   Compare within each window",
          "Case 10  •  Both source videos run for about 15 seconds. These points measure partial viewing.")
