---
description: "Start a new ad for a client and write its single-minded creative brief (gate G1)."
argument-hint: "<client-slug> <what the client wants, in any words>"
---

New ad request: $ARGUMENTS

1. Read `clients/<client>/brand-bible.md`. If it is missing or thin, run `/client` first.
2. Create the ad: `python3 scripts/agency.py new-ad <client> <ad-slug> --budget <credits> --ratio 9:16 --seconds <n>` (ad-slug: `YYYY-MM-short-name`; budget from the bible's default unless Ali said otherwise). Then `python3 scripts/agency.py use <client> <ad-slug>`.
3. Quick mode: write `brief.md` yourself with the `ad-strategy` skill. Full mode: call the `strategist` agent.
4. Show Ali the brief in 8 lines max (one message, insight, audience moment, goal + KPI, format, mandatories, open questions).
5. On Ali's approval: `python3 scripts/agency.py approve G1 --by ali`. If the client must approve too, say so and record it when it comes (`--by client`).
Spends nothing.
