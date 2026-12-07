---
description: "Turn the approved concept into a full treatment, shot list, look, sound plan and a priced production plan (gate G3, the pre-production meeting)."
argument-hint: "[client-slug ad-slug]"
---

Treatment for: $ARGUMENTS (default: the active ad).

1. G2 must be approved.
2. Quick mode: write `treatment.md`, `shotlist.md` and `refs.md` yourself with the `cinematography`, `lighting`, `color`, `sound`, `arabic-copy` and `references` skills. Full mode: call `director` first, then in parallel `cinematographer`, `copywriter` and `sound-designer`.
3. Call `prompt-engineer` to choose models, plan references, and quote the whole ad (stills + drafts + finals + post) with the estimate tools.
4. Show Ali: the beat sheet, the look in 3 lines, the riskiest shots, and the quote table against the budget.
5. On approval: `python3 scripts/agency.py approve G3 --by ali`. If the quote is over budget, offer the cheaper path first (fewer shots, shorter, more stills, lower resolution).
Spends nothing.
