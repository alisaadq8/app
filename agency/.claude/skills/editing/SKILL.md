---
name: editing
description: "Editing and finishing for ads - pacing by platform, the first frame and the 2-second hook, cut types and transitions, story structures for 6, 15, 30 and 60 seconds, rhythm with music, loops, end cards, Arabic supers and typography, safe zones, sound-off design, cut-downs and aspect versions, and the finishing route (Higgsfield montage and editing room, CapCut, DaVinci Resolve). Use at G7 and G8 or when a cut feels slow, confusing or cheap."
---

# Editing and finishing

## Non-negotiables
- The first frame is already interesting: motion, a face, a surprising image. No fade from black, no logo intro.
- Something changes in the first 2 seconds (the hook) and a brand cue appears by second 3 without spoiling the payoff.
- It works with the sound off: the story reads from pictures and supers.
- The payoff holds long enough to land (at least 1 second), then the end card.

## Pacing
- TikTok / Reels / Snapchat ads: average shot 0.8–2 seconds; faster in the hook, a breath before the payoff.
- Cinematic brand film: 2–4 seconds per shot, longer holds on emotion.
- Cut on action (mid-movement) and on beat. Change shot size between cuts (wide → close), never a jump of the same size and angle unless it is a deliberate jump cut.

## Cut types
| Cut | Use |
|---|---|
| Match cut | the bridge between two worlds: same shape, framing, movement |
| Cut on action | invisible continuity |
| Smash cut | comedy, contrast, shock |
| Jump cut | energy, time passing, UGC style |
| J-cut / L-cut | sound leads or trails the picture: smooth and cinematic |
| Cut-away / insert | hide an AI flaw, add detail, compress time |
| Whip-pan transition | energy between scenes (matching whip on both sides) |
| Hard cut to black | a pause before the payoff |

## Structures
- **6s (bumper):** hook image → brand moment → line. One idea only.
- **15s:** hook (0–2) → build (2–10) → payoff (10–13) → end card (13–15).
- **30s:** hook (0–3) → setup (3–10) → turn (10–20) → payoff (20–26) → end card (26–30).
- **60s+:** a story with a turn and an emotional payoff; plan the 15s and 6s cut-downs from it.
- **Loop:** the last frame leads back into the first, for replays.

## End card
Logo (from the real file), one line, the CTA when the goal needs it; 1.5–2.5 seconds; brand colours exact; inside the safe zone.

## Arabic supers and typography
- Licensed font (see `arabic-copy`), large, high contrast, right-to-left checked, consistent position and style across the ad.
- Animate simply (fade, slide, word-by-word reveal); avoid effects that break letter joins.
- Keep text away from faces and the product label.
- Safe zones on vertical: out of the bottom ~25% and the right ~14% (buttons and captions), top ~14% clear. Check with `python3 scripts/media_qc.py zones <file>`.

## Versions
- Cut-downs: 6s and 15s from every 30s+, each with its own hook.
- Aspects: 9:16 (TikTok, Reels, Snapchat, Stories), 1:1 and 4:5 (feed), 16:9 (YouTube, screens). Reframe with `reframe` after a quote, or recompose the key shots.
- Hook variants: the same body with 2–3 different first seconds, for testing.

## Finishing routes
- **Higgsfield:** `video-montage` (assembly, trims, soundtrack, burned captions), editing room (angles, moves, relight, timeline), `sfx`. Load the workflow first; quote before rendering.
- **CapCut:** fast, good Arabic text, templates; check the font licence for commercial use.
- **DaVinci Resolve (free):** professional colour, Fairlight audio, precise loudness; best for hero films.
Name every export `<ad>_<length>_<ratio>_v##.mp4`.

## Edit decision list format (`post.md`)
| # | من | in–out | المدة | الانتقال | السوبر (موقعه) | صوت/موسيقى |
|---|---|---|---|---|---|---|
