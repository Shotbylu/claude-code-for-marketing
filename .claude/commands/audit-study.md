---
description: Audit a study with data-auditor, decision-reviewer, then verify.py
argument-hint: <folder>
---

Audit the study folder: $ARGUMENTS

1. Confirm the folder exists and starts with two digits. If not, stop and say so.
2. Run the `data-auditor` agent on it. Keep its mismatch table.
3. Run the `decision-reviewer` agent on it. Keep its verdict and numbered changes.
4. Run `verify.py` with the uv command in `CLAUDE.md`. Record pass or fail and the first failing assertion.
5. Report in this order: verify result, data-auditor mismatches, decision-reviewer verdict and edits, then the combined must-fix list. Change no files.
