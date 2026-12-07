---
description: "Package the approved ad for delivery: versions, cut-downs, aspect ratios, captions, test plan, and (only with an explicit yes) publishing (gate G8)."
argument-hint: "[client-slug ad-slug]"
---

Delivery for: $ARGUMENTS (default: the active ad).

1. G7 must be approved.
2. Write `delivery.md`: file list with specs, captions and hooks (`arabic-copy`), hashtags, AI-content disclosure note per platform (`ad-compliance`), usage rights reminder.
3. Offer the multipliers with quotes: cut-downs (6s/15s), aspect versions (9:16, 1:1, 16:9 via `reframe`), hook variants, static ads from the same idea (`ads-studio`), other markets (`ad-multiplier`, `dubbing`). Run only what Ali approves.
4. Call `analyst` for the test plan.
5. Publishing or connecting any account needs Ali's explicit yes each time. Otherwise hand over the files and captions.
6. `python3 scripts/agency.py approve G8 --by ali`. Remind Ali to send the numbers after 48 hours and 7 days.
