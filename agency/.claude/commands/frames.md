---
description: "Make the key-frame stills that lock composition, characters and product before any video (gate G4). Paid."
argument-hint: "[client-slug ad-slug]"
---

Key frames for: $ARGUMENTS (default: the active ad).

1. G3 must be approved. Make sure the active ad is set (`python3 scripts/agency.py use ...`).
2. From `prompts.md`, list the key frames: both sides of every match cut, the product/hero moment, every shot with hands or more than one person, and the character sheets or Elements still missing.
3. Quote the batch with `estimate_image_cost` and show the table. Wait for Ali's yes.
4. Generate with the batch tools, wait with `jobs_wait`, record the spend (`python3 scripts/agency.py spend <credits> --note "key frames"`), save the ids in `prompts.md`.
5. Read the stills. Judge them against the success criteria and the cast/product references. Show Ali the winners and what needs a redo and why (model, prompt or idea).
6. On approval: `python3 scripts/agency.py approve G4 --by ali`. Create or update Elements for characters and the product.
