---
description: "Edit, colour, sound and finish the approved finals into the final cut, then run QC (gate G7)."
argument-hint: "[client-slug ad-slug] [higgsfield|external]"
---

Post-production for: $ARGUMENTS (default: the active ad).

1. G6 must be approved. Ask Ali once which finishing route: Higgsfield (`video-montage`, editing room, `sfx`) or external (CapCut, DaVinci Resolve) with an EDL and an asset folder.
2. Quick mode: use the `editing`, `color` and `sound` skills yourself. Full mode: call `editor`, then `colorist` and `sound-designer` in parallel.
3. Quote every paid post step (renders, relight, upscale, music, voice, dubbing) and wait for the yes. Record each spend.
4. Export `delivery/<ad>_v01.mp4` (increase the version on every new cut).
5. Run `/qc`. Fix blockers before showing anything to the client.
6. On Ali's approval, and the client's when required: `python3 scripts/agency.py approve G7 --by ali` (and `--by client`).
