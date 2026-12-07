---
description: "Render the video shots as cheap drafts, judge them, then finalize only the approved ones (gates G5 and G6). Paid."
argument-hint: "[client-slug ad-slug] [draft|final] [shot numbers]"
---

Shoot for: $ARGUMENTS (default: the active ad, drafts for every shot).

Drafts (G5):
1. G4 must be approved. Re-check the model options with `models_explore`.
2. Quote the drafts (Seedance 2.5 with `draft: true` at 480p when available, or the cheapest mode of the chosen model). Wait for Ali's yes. Record the spend.
3. Render, wait, download or fetch frames. Call `qc-reviewer` (or run `python3 scripts/media_qc.py sheet` yourself in Quick mode) and judge each shot against the success criteria.
4. For each missed shot say the cause (model, prompt, idea) and the fix; re-render only those after a new quote and yes.
5. On approval: `python3 scripts/agency.py approve G5 --by ali`.

Finals (G6):
6. Quote the finals of the approved drafts only (`draft_job_id`, final resolution, within 7 days of the draft). Wait for the yes. Render, check, record. `python3 scripts/agency.py approve G6 --by ali`.
