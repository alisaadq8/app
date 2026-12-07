---
description: "Generate, score and choose the concept for the active ad (gate G2) with the idea-lab method."
argument-hint: "[client-slug ad-slug] [a route to force, or notes]"
---

Concept for: $ARGUMENTS (default: the active ad from `python3 scripts/agency.py status`).

1. G1 must be approved. Read `brief.md`, the bible (claims, constraints, ad log) and `library/learnings.md`.
2. Quick mode: run the `idea-lab` skill yourself and write `ideas.md`. Full mode: call `creative-director`, then `copywriter` for the lines.
3. Call `brand-guardian` on the winner and alternatives only if they carry claims or sensitive topics.
4. Show Ali the winner and the two alternatives in the idea-lab reply format.
5. On Ali's choice: `python3 scripts/agency.py approve G2 --by ali --note "<chosen idea>"`.
6. In this project «أنتجها» means: approve G2 with the chosen idea and continue with `/treatment` (not the `ad-factory` skill).
Spends nothing.
