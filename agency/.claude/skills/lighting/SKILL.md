---
name: lighting
description: "Lighting design for ads in words a prompt can use - key, fill, rim and practicals, hard and soft light, contrast ratios, colour temperature, named looks, motivated light, product lighting by material (glass, metal, liquid, food, packaging), skin tones and Gulf wardrobe exposure, interiors and harsh Gulf daylight, and when to use the editing-room relight presets. Use when planning light for any shot or fixing a frame that looks flat or fake."
---

# Lighting for ads

Light tells the audience where to look and what to feel. Flat, sourceless light is the most common reason AI frames look cheap. Always name the source, its direction, its quality and its colour.

## The building blocks
- **Key:** the main light. Its side and height set the mood (45° side and above = classic; side = drama; front = flat beauty; below = unease).
- **Fill:** lifts the shadows. The key-to-fill ratio sets contrast: 2:1 bright and commercial, 4:1 cinematic, 8:1+ dramatic.
- **Rim / back light:** outlines the subject, separates it from the background, makes products and hair glow.
- **Practicals:** lamps, screens, candles, signs inside the frame. They justify the light and add depth.
- **Background light:** a pool or gradient behind the subject for depth.
- **Hard light** (sun, bare bulb, spot): crisp shadows, texture, drama. **Soft light** (window, overcast, big diffusion): gentle, flattering, premium.
- **Negative fill:** a dark side that carves shape. Ask for "deep shadow on the far side of the face".

## Colour temperature
Candle ~1900K · tungsten lamp ~3200K · golden hour ~3500K · daylight ~5600K · shade/overcast ~6500–7500K · blue hour ~9000K+.
Contrasts that sell: warm key with cool fill or rim (the modern commercial look); all-warm for nostalgia and hospitality; all-cool for tech, clinical, night.

## Named looks (prompt-ready)
| Look | Prompt words |
|---|---|
| High-key commercial | "bright soft even light, large diffused key, gentle fill, clean white background, low contrast" |
| Low-key cinematic | "single soft key from the side, deep shadows, dark background, 4:1 contrast" |
| Rembrandt | "warm key 45 degrees above and to the side, small triangle of light on the far cheek" |
| Split | "hard side light, half the face in shadow" |
| Butterfly / beauty | "soft key high and in front, small shadow under the nose, luminous skin" |
| Silhouette | "subject backlit against a bright window, face in shadow, clean outline" |
| Golden hour | "low warm sun from the side, long soft shadows, warm haze" |
| Blue hour | "deep blue dusk sky, warm practical lights glowing in windows" |
| Night city | "cool blue ambient light, warm sodium street lights, reflections on wet asphalt" |
| Neon | "magenta and cyan neon light from both sides, dark background" |
| Firelight | "warm flickering orange light from below, dark surroundings" |

## Motivation
Every light has a believable source: window, lamp, sun, screen, fire, a fridge door, car headlights. Write the source into the prompt ("light from the window on the left", "the glow of the phone on his face"). Keep the source in the same place across shots of one scene.

## Product lighting by material
| Material | Light it like this |
|---|---|
| Glass, perfume bottles, clear liquids | backlight or edge light through the glass, a bright gradient behind, black cards for crisp edges, no direct front light |
| Metal, chrome, watches | very large soft sources reflected as clean gradients, black flags for contrast lines |
| Coffee, tea, dark liquids | backlight to make steam and the crema/surface glow; side light for texture |
| Food | soft side or back light at a low angle for texture and steam, small fill, warm tone |
| Matte packaging, boxes | soft key at 45°, gentle fill so the label reads, rim to separate from the background |
| Fabric (dishdasha, abaya) | soft side light to show weave and folds; keep detail in whites and blacks |
| Skin and skincare | soft frontal key, beauty fill, specular highlights on cheekbones |

## Skin tones and Gulf wardrobe
- Expose for the white dishdasha and ghutra so they keep fabric detail (no clipped white); lift faces with fill rather than overall exposure.
- Black abaya and dark clothes need a rim or edge light to keep shape against dark backgrounds.
- Deeper skin tones need enough key and a warm, soft fill; never let faces sink into shadow by accident. Ask for "natural skin texture, true skin tone".
- Avoid green-tinted light on skin; keep skin warm-neutral unless the look demands otherwise.

## Gulf daylight and interiors
- Midday Gulf sun is hard and from above: harsh eye shadows and blown whites. Prefer early morning, late afternoon, golden hour, shade, or indoors, unless the heat itself is the point.
- Modern Gulf homes: large windows with sheer curtains (soft daylight), warm ceiling coves and lamps at night, marble that bounces light. Majlis at night: warm practicals, brass and wood reflections.
- Cars at night and cafés are strong local settings: dashboard glow, street light passing across faces, warm café pendants.

## Relight in the editing room
When a generated shot has the right action but the wrong light, relight it instead of regenerating (quote first). Presets and their uses are in `.claude/skills/higgsfield-playbook/reference/editing-room.md`. Common picks: `studio` (clean commercial), `golden` (warm evening), `rim` (separation), `bold-02` (premium heritage portrait), `bold-05` (modern amber/cobalt commercial), `bold-10` (beauty), `moon` (Ramadan nights), `fire` (كشتة).
