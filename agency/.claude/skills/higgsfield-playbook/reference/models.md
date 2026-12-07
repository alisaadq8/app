# Higgsfield models for ad work (checked December 2026)

Always re-check with `models_explore`; ids, limits and options change.

## Image models
| id | Use it for | Notes |
|---|---|---|
| `gpt_image_2_6` (model `auto`) | Default: photoreal frames, product shots, edits of real photos, layouts, text rendering, GIF/SVG | up to 16 reference images; 1k/2k/4k; transparent background; aspect ratios include 9:16, 4:5, 16:9, 21:9; `quality` low→max changes cost |
| `cinematic_studio_2_5` (Cinema Studio Image 2.5) | Cinematic stills up to 4K | good for mood frames and key art |
| `soul_cinematic` (Soul Cinema) | Cinema-grade stills and concept art | accepts a Soul Cinema character id |
| `soul_2` (Soul 2.0) | A brand-new photoreal person from text (casting) | `style_id` from Soul styles; `soul_id` for a trained identity; not for objects or keeping a face from a reference |
| `soul_cast` (Soul Cast) | Consistent cinematic character identity | 16:9 |
| `soul_location` (Soul Location) | Environments and locations | many aspect ratios |
| `seedream_5_5` (Seedream 5.5) | Character sheets; edits that keep everything untargeted unchanged, including face edits on real photos | up to 10 references; transparent PNG |
| `nano_banana_2_1` | New cartoon or illustrated characters only | not for photos, products or exact text |
| `recraft_v4_1` | Vector logos, icons, brand assets; `utility` for flat product mockups | palette and background colour controls |
| `marketing_studio_image` | One-click product image ads | |
| `ms_image` (DTC Ads) | Brand-kit-aware ad images with products and avatars | requires a `style_id` from its catalog; never invent ids |

## Video models
| id | Use it for | Limits and options |
|---|---|---|
| `seedance_2_5` (default, model `auto`) | Most shots: text or image to video, references, multi-shot continuity | 4–30s; 480p/720p/1080p/4k; modes `t2v`, `omni_reference` (start/end image, up to 30 images, 10 videos, 10 audios), `video_edit`, `video_extension` (forward/backward); native audio; `draft: true` (480p) then `draft_job_id` to finalize within 7 days |
| `cinematic_studio_3_0` (Cinema Studio Video 3.0) | The most cinematic single shots | 4–15s; up to 4k; `genre`: auto, action, horror, comedy, noir, drama, epic; start/end image; audio off by default |
| `cinematic_studio_video_v2` | Genre control, speed ramps, multi-shot from one call | 3–12s; `speedramp` (slowmo, speedup, impact…); `multi_shots` with `multi_prompt`; `mode` pro/std |
| `magi_2` (MAGI-2) | Lower-cost shots with native audio | 4–30s; 1080p only; start/end frame or references (not both); seed; slower |
| `flux_3_video` | Storyboarded shots through planned frames; 4K; continuation | 5–20s; start, end and up to 10 intermediate frames; continue from a video |
| `flux_3_video_edit` | Edit a clip with a text instruction | first 15s; billed per second |
| `grok_video_v15` / `_lite` | Physics and camera motion; fast cheap tests (Lite) | 2–15s (Lite 1–15s) |
| `minimax_h3` / `minimax_h3_max` | 2K keyframe/reference video; fast variants (Max) | 4–15s; batch 1–4 |
| `minimax_hailuo` | Natural physics and facial emotion | 6 or 10s |
| `marketing_studio_video` | Product ads with avatars, 12–15s | `mode` from its catalog; `product_ids`; `hook_id`/`setting_id` or `ad_reference_id` (not both) |
| `hf_mult_motion_control` (Genjutsu) / `_flash` (Lite) | Transfer motion from a reference video onto subjects in images | Lite caps at 15s |

## Audio and video utilities
| id / tool | Use it for |
|---|---|
| `sync_so` (Lipsync 3) | Re-sync lips to a new audio track; segments; active-speaker detection |
| `voice_change` | Replace a voice with a preset or a voice Element |
| `dubbing` | Re-voice into another language (Arabic `ara`); ElevenLabs or Seed Audio 1.5 |
| `video_background_remover` | Cut the subject out of a clip |
| `upscale_video`, `upscale_image`, `reframe`, `outpaint_image`, `remove_background` | Finishing and new aspect ratios |
| `generate_audio`, `search_sound_effects`, `sfx` workflow | Voice, music and effects |
| `virality_predictor` | Optional paid pre-launch check |
