---
description: "Onboard a new client or refresh one: create the folder, research the brand, build the brand bible, list what only the client can answer."
argument-hint: "<client-slug> [website or Instagram] [notes]"
---

Onboard the client: $ARGUMENTS

1. If `clients/<slug>/` doesn't exist, run `python3 scripts/agency.py new-client <slug>` (slug: lowercase-with-dashes).
2. Put any files Ali gave (logo, product photos, price list, guidelines) in `clients/<slug>/assets/`.
3. Call the `researcher` agent with the slug, the links and the notes. It fills `brand-bible.md` and writes `research/`.
4. Read its summary. Then ask Ali, in one grouped message in Gulf Arabic, only what research could not find, most important first: verified claims and their proof, constraints (casting, wardrobe, topics), who approves on the client side, budget per ad, platforms, dialect and tone, contract terms (revision rounds, usage rights).
5. When the bible is complete enough to brief, show a 6-line client card and suggest the first ad.
Spends nothing.
