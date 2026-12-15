---
description: Write a short stakeholder update from a study's outputs
argument-hint: <folder>
---

Write a client update for the study folder: $ARGUMENTS

Use the `client-update` skill. Read the folder's `CASE_STUDY.md` and `outputs/*.csv`.
Return the update as text, in the skill's template, for the owner to review. Do not send it.
If the study fails `verify.py` or has an unresolved audit mismatch, say so before the update.
