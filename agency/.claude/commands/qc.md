---
description: "Independent quality, continuity, brand and compliance review of a cut or a set of renders."
argument-hint: "[file or folder] [client-slug ad-slug]"
---

QC for: $ARGUMENTS (default: the latest file in the active ad's `delivery/`).

1. Call `qc-reviewer` with the file and the ad folder. In parallel call `brand-guardian` on the same cut and copy.
2. Merge both into `qc.md`. Show Ali the verdict, the blockers with timecodes and the cheapest fix for each, then the majors.
3. Nothing with a blocker goes to the client.
Spends nothing.
