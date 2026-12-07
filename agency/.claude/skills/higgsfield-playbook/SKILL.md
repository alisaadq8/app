---
name: higgsfield-playbook
description: "The agency's expert manual for producing ads in Higgsfield - which model or workflow fits each shot, how to keep characters and products consistent, how to use references, start/end frames and Elements, the prompt grammar, the editing-room angle, camera-move and relight presets, post tools, the gotchas, and cost discipline. Use whenever planning, prompting, pricing or judging any Higgsfield image or video generation."
---

# Higgsfield playbook

Facts here were checked against Higgsfield's live tools in December 2026. Models change: before relying on an option, confirm it with `models_explore` (action `list` or `get`), and load any workflow with `get_preset_instructions` before using it. Where a workflow's own instructions are more specific, follow them.

Detailed tables: `reference/models.md` (every image and video model and when to use it) and `reference/editing-room.md` (angle, camera-move and relight preset ids).

## 1. Choose the route, then the model
| Need | Route | Why |
|---|---|---|
| Static ads with copy, many formats | `ads-studio` workflow | brand research, copy and layouts built in |
| Creator-style product video 12–15s (UGC, review, unboxing, tutorial, try-on) | `ugc-video` workflow / Marketing Studio video | avatars, product ids, hooks and settings |
| Recreate the structure of a proven ad with our product | Marketing Studio video with `ad_reference_id` | follows the reference's scenario |
| Concept, story or cinematic ad | key frames (image models) → Seedance 2.5 or Cinema Studio Video 3.0 → post | full control, best quality |
| Episodic micro-drama | `/drama-ads` | series structure |
| Product stills, packshots, covers | `product-photoshoot`, `thumbnail-generation`, GPT Image 2.6 | product truth |
| Versions of a finished ad (cast, market, language, hooks) | `/ad-multiplier` (load it first for any ad edit) | edits instead of reshoots |
| New angles of the same location | `/3d-jutsu` | real spatial consistency |
| Motion from a reference performance onto our character | Genjutsu (`hf_mult_motion_control`) | choreography, gestures |
| Assembly, soundtrack, burned captions | `video-montage`, editing room, `sfx` | finishing |

Default picks for the concept route:
- **Key frames:** GPT Image 2.6 (`auto`) for photoreal frames, product and edits; Cinema Studio Image 2.5 or Soul Cinema for a moody cinematic still; Soul 2.0 for a brand-new photoreal person from text; Seedream 5.5 for character sheets and precise edits that must keep everything else unchanged.
- **Video:** Seedance 2.5 by default (references, start/end frames, 4–30s, drafts, native audio). Cinema Studio Video 3.0 for the most cinematic single shots with a genre hint. MAGI-2 when cost matters more than speed. FLUX 3 Video when a shot must pass through several planned frames (storyboard frames) or reach 4K.

## 2. The consistency system (the biggest problem in AI ads)
1. **Lock identities in writing.** Every character has an English identity block in `cast.md` (age, build, face, hair, beard, skin tone, exact wardrobe and colours). Copy it word for word into every prompt. Never paraphrase.
2. **Lock identities in images.** Make a character sheet (`/character-sheet` workflow, Seedream 5.5) or a Soul ID / Soul Cast identity, then save it as an Element (`elements_create`) so every shot references the same person. Do the same for the product (real product photos from 2–3 angles) and for recurring locations (Soul Location or `/3d-jutsu`).
3. **Lock composition with frames.** Make the risky frames as stills first, then pass them as `start_image` / `end_image` (Seedance `omni_reference`, Cinema Studio, MAGI-2, FLUX 3). Both sides of a match cut share the exact framing.
4. **Lock the look.** Same light direction logic, colour temperatures, lens feel and grade words in every prompt (from the look in `shotlist.md`). Match the rest in post (`color` skill).
5. **Lock the product.** The product on screen comes from the real photo (reference image or an edit of the real photo). Logos, labels, prices and all Arabic text are added in post.

## 3. References in Seedance 2.5 (`mode: omni_reference`)
- `image_references` (up to 30 together with start/end frames): character sheet, product photos, our own approved key frames for style and composition.
- `video_references` (up to 10): motion and camera behaviour, for example our own previz or a licensed clip. Never a competitor's ad.
- `audio_references` (up to 10): rhythm, voice tone, ambience.
- `start_image` / `end_image`: exact first and last frames.
Use our own generated or licensed images as references. Real films and other brands' ads guide our choices in `refs.md`; they are not uploaded.

## 4. Prompt grammar (one shot, one location, one main action)
Write in this order, in plain English, in present tense:
1. **Shot:** size, angle, lens feel, depth of field. "Medium close-up, slightly low angle, 50mm lens feel, shallow depth of field."
2. **Character:** the locked block, word for word.
3. **Action with beats:** "0–2s: he lifts the cup. 2–5s: he pauses, eyes closed, a slow breath." Describe states and positions, not transitions.
4. **Setting:** specific, local, modern. "A modern Kuwaiti majlis at night, low cream sofas, brass coffee pots on a side table."
5. **Light:** source, direction, quality, colour. "Warm practical lamp key from frame left, soft cool window fill from the right, thin rim light from behind."
6. **Camera:** the move and its pace. "Slow push in, steady."
7. **Look:** grade and texture. "Warm amber highlights, neutral deep shadows, natural skin, subtle film grain."
8. **Sound:** "Quiet room tone, the soft clink of a cup on a saucer." Add "No music" unless the shot needs music.
9. **Dialogue (if any):** the exact line, then "Dialogue is Kuwaiti Arabic, spoken exactly as written." Keep lines short; long dialogue is a lip-sync risk.

Never write negatives ("no blur", "without text"): models ignore them or do the opposite. Describe what you want instead.

## 5. What fails, and what to do instead
| Fails often | Do instead |
|---|---|
| Generated text, logos, prices, Arabic letters | add in post with a licensed font |
| More than 3 people, crowds of faces | 1–3 people, others out of focus or from behind |
| Small faces in wide shots | wide shots without readable faces, or medium shots |
| A character leaves and comes back in one clip | cut; a character who leaves is gone |
| Mirrors, reflections of people | avoid, or plan a still first |
| Complex hand work (pouring, tying, typing) | key frame first, short clip, cut on the action |
| "Then he turns into…" transitions | separate shots joined in the edit |
| Long clips with many beats | 4–8 seconds, one main action |
| Same seed of luck every time | drafts, compare, keep what works in `library/prompt-patterns.md` |
| Wrong Gulf wardrobe or generic "Arab" décor | name the country's exact dress and a modern local interior |

## 6. Post tools inside Higgsfield (all paid: quote first)
`upscale_video`, `upscale_image`, `reframe` (new aspect ratio), `outpaint_image`, `remove_background`, `video_background_remover`, Seedance `video_edit` and `video_extension`, FLUX 3 Video Edit, `sync_so` (Lipsync 3), `voice_change`, `dubbing` (Arabic included), the editing room (reshoot from a new angle, camera move, relight: `reference/editing-room.md`), `video-montage`, `sfx`, `virality_predictor`.

## 7. Cost discipline
- Quote before every paid call (`estimate_image_cost`, `estimate_video_cost`, `estimate_audio_cost`, workflow quotes). Show item · model · settings · credits, wait for the yes.
- Ladder: still → 480p draft → final. Seedance 2.5 `draft: true` renders 480p; finalize the approved draft with `draft_job_id` within 7 days (billed for the draft's full duration).
- Batch independent jobs with the batch tools, wait with `jobs_wait`; never poll in a loop.
- After a miss, name the cause before re-rendering: model limit, prompt, or idea. Only a prompt problem is fixed by re-rolling.
- Record every spend with `python3 scripts/agency.py spend`.
