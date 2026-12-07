---
name: color
description: "Colour and look development for ads - building a palette from the brand, colour scripts by story beat, named grades in prompt words, matching AI clips from different generations, skin-tone and brand-colour protection, grain and texture, grading for phone screens, and how to hand a grade to Higgsfield relight, DaVinci Resolve or CapCut. Use at G3 to define the look and at G7 to match and grade the cut."
---

# Colour and the look

## Build the look at G3
1. **Palette from the brand:** 1 dominant colour (the brand's), 1 supporting, 1 accent, plus neutrals. Write hex values. The brand colour appears in the world (a cup, a wall, a car, light), not only in the logo.
2. **Colour script:** how colour moves through the beats. Example: cold and grey (the problem) → warm amber (the product moment) → the brand colour at the payoff.
3. **Contrast and saturation:** state them ("medium-high contrast, restrained saturation, rich warm highlights").
4. **Skin target:** natural, warm-neutral, true to the cast's tone.
5. **Texture:** clean digital, subtle film grain, halation around highlights, soft bloom. Choose one and keep it.
6. Save the look under a name in `library/looks.md` when it works, so the agency can reuse and refine it.

## Named grades (prompt words)
| Grade | Words |
|---|---|
| Warm premium | "warm amber highlights, neutral deep shadows, rich but restrained colour, subtle film grain" |
| Teal and orange | "warm skin tones against cool teal shadows, cinematic contrast" |
| Clean commercial | "clean neutral whites, bright and crisp, accurate colours, low grain" |
| Film print | "soft film print look, gentle highlight roll-off, warm mids, slightly lifted blacks, fine grain" |
| Bleach bypass | "desaturated, high contrast, metallic look" (drama, sport) |
| Nordic calm | "soft desaturated palette, cool whites, airy, low contrast" |
| Night luxury | "deep blues and blacks, warm gold accents, glossy reflections" |
| Desert gold | "golden ochre palette, warm haze, soft contrast" (use only when the desert is the idea, not as a cliché) |

## Matching AI clips (the main G7 job)
Clips from different generations drift in white balance, exposure, contrast and saturation.
1. Pick the hero shot (usually the payoff close-up).
2. Make a contact sheet: `python3 scripts/media_qc.py sheet <file>`, Read it, and compare every shot against the hero.
3. For each shot write what is off and the fix: warmer/cooler (temperature), green/magenta (tint), brighter/darker (exposure), contrast, saturation, skin hue.
4. Fix in this order: skin, brand colours, whites, then everything else.
5. If a shot is far off, relight it in the editing room (`lighting` skill) or regenerate with the look words before trying to grade it.
6. Add the same grain and a gentle common grade over the whole cut: it glues the clips together.

## Grading for phones
- Strong mid-tone contrast reads better on small screens; keep detail in faces and in whites.
- Don't crush blacks in faces or clip the dishdasha whites.
- Brand colours must match their hex values in packshots (check the end card against the brand bible).
- Deliver in Rec.709 SDR unless the platform spec says otherwise.

## Handing off the grade
- **Higgsfield:** relight presets for light direction and colour; regenerate with look words; montage for assembly.
- **DaVinci Resolve (free):** a node per fix (balance → match → look → grain); use the colour-match tools against the hero shot; export a LUT to reuse the look on the next ad.
- **CapCut:** adjust temperature, tint, exposure, contrast, saturation, HSL for skin; save the adjustment as a preset for the brand.
Write the grade note per shot in `post.md`.
