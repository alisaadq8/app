---
name: qc
description: "The agency's quality-control checklist and method for judging AI ad renders and final cuts - technical specs, hook and structure, continuity, AI artifacts, product truth, brand and culture, sound and loudness, safe zones - with severity levels, timecodes and the cheapest fix for each issue. Use at G4 to G7, before anything is shown to Ali or a client."
---

# Quality control

Judge the actual pixels and sound, never the prompt or memory. Be specific: timecode, what is wrong, severity, the cheapest fix.

## Method
1. `python3 scripts/media_qc.py all <file> --spec <ad folder>/ad.json` → specs, loudness, contact sheet, safe-zone overlay.
2. Read the contact sheet, then the frames around every cut, face, hand, product and text moment (extract more with `python3 scripts/media_qc.py frames <file> --times 0.5,1.0,...`).
3. Watch the full cut mentally in order with the sound off, then with sound.
4. Write `qc.md`.

## Severity
- **Blocker:** must be fixed before anyone outside the agency sees it (wrong claim, broken constraint, visible AI deformity on a face/hand/product, wrong logo, unlicensed music, wrong spec).
- **Major:** hurts the result (weak hook, late brand cue, mismatched colour, continuity slip, unreadable super).
- **Minor:** polish (a frame of flicker, a slightly late cut).

## The checklist
**Specs:** duration, aspect ratio, resolution, frame rate as planned · audio present · loudness about -14 LUFS integrated, true peak ≤ -1 dBTP · file name and version.

**Structure:** a change in the first 2 seconds · brand cue by second 3 without spoiling the payoff · understood with the sound off · payoff holds ≥ 1 second · end card correct (real logo file, exact colours, line, CTA) · loop or ending as planned.

**Continuity:** wardrobe (colour, collar, headwear), hair and beard, props and their positions, liquid levels, time of day, light direction, screen direction, eyelines across cuts.

**AI artifacts:** hands and fingers · teeth and eyes · faces in wide shots · melted or fake text and logos · product shape, label and colour against the real reference · flicker, morphing, warping backgrounds · impossible physics (liquids, fabric, objects passing through each other) · duplicated people or limbs · odd blinking or frozen faces · lip-sync drift.

**Brand and culture:** every frame respects the brand bible's constraints · the right dress for the country · `gulf-culture` sensitivities · brand colours and logo usage · tone matches the brief.

**Copy and claims:** every claim on the verified list · spelling and right-to-left rendering of Arabic supers · dialect consistent · supers inside safe zones and on screen long enough.

**Sound:** dialogue clear over music · no clipped peaks · sync of foley and effects · licences on file · the sonic logo where planned.

## Report format (`qc.md`)
**Verdict:** PASS / PASS WITH FIXES / FAIL
| # | الوقت | الفحص | المشكلة | الشدة | أرخص حل |
|---|---|---|---|---|---|
Then the passed checks in one line each with ✅.
