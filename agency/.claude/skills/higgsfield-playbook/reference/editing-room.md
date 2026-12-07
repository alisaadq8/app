# Editing-room presets (checked December 2026 with `editing_room_list_presets`)

Use these to reshoot an existing frame or clip from a new angle, add a camera move, or relight it, instead of regenerating from scratch. Load prices with `editing_room_get_prices` and quote before rendering.

## Angles (`catalog: angles`)
| id | Angle | azimuth / elevation | Use for |
|---|---|---|---|
| `front` | Front | 0 / 0 | direct address, packshot |
| `q3l`, `q3r` | ¾ left / right | 315 or 45 / 0 | the classic flattering portrait angle |
| `profl`, `profr` | Profile left / right | 270 or 90 / 0 | contemplation, silhouettes, two-shots facing |
| `back` | Back | 180 / 0 | mystery, a reveal, walking into the world |
| `rear_q3r` | Rear ¾ right | 135 / 0 | following a character |
| `ots`, `ots_left` | Over the shoulder right / left | 150 or 210 / 10 | conversations, POV of the product being handed |
| `low` | Low | 0 / -25 | power, heroism, product monument |
| `low_q3l`, `low_q3r` | Low ¾ | 315 or 45 / -20 | hero with depth |
| `high` | High | 0 / 45 | vulnerability, overview |
| `high_q3l`, `high_q3r` | High ¾ | 315 or 45 / 30 | table scenes, hands at work |
| `top` | Top-down | 0 / 90 | flat lays, food, coffee, hands, graphic compositions |

## Camera moves (`catalog: camera_moves`)
"prompt" moves are written into the prompt; "preset" moves follow a guide clip (its length in seconds in brackets).
| id | Move | Type | Use for |
|---|---|---|---|
| `dollyin` | Dolly in | prompt | growing intimacy or importance |
| `dollyout` | Dolly out | prompt | a reveal of the space, loneliness, the ending |
| `pushin` | Slow push in | prompt | a realization, tension; the safest premium move |
| `crashin` | Crash zoom in, then hold | preset (8s) | comic beat, shock, a hook |
| `slowzoom` | Optical zoom in | preset (15s) | observation, documentary feel |
| `vertigo` | Dolly zoom | preset (10s) | a moment of shock or epiphany |
| `craneup`, `cranedown` | Crane up / down | prompt | openings and endings, scale |
| `orbitleft`, `orbitright` | Orbit | prompt | product hero, a character's moment |
| `orbit360p` | 360 orbit | preset (15s) | product turntable, a showpiece |
| `orbitwalk` | Close orbit | preset (15s) | intimate portrait in motion |
| `overhead` | Over-the-head pass | preset (7s) | a stylish transition into a scene |
| `dutchpush` | Dutch angle push | prompt | unease, chaos |
| `barrelroll` | Barrel roll | preset (15s) | energy, sports, a wild hook |
| `handheld` | Handheld | prompt | realism, UGC, urgency |
| `fpv` | FPV drone swoop | prompt | energy, spaces, events |
| `roboarm` | Robo-arm drive with a dead stop | preset (7.5s) | slick product commercial moments |

## Relight (`catalog: relight`)
| id | Look | Lights | Use for |
|---|---|---|---|
| `studio` | Studio key | white key 40° left, 35° up, soft | clean commercial portraits and products |
| `golden` | Golden hour | warm #FFB25C low from left, soft | warmth, nostalgia, outdoor Gulf evenings |
| `rim` | Rim light | white from behind | separation, silhouettes, product edges |
| `moon` | Moonlight | cool blue from behind-above | night, calm, Ramadan nights |
| `neon` | Neon split | magenta / cyan sides | youth, gaming, nightlife energy |
| `fire` | Campfire | warm orange from below | كشتة, winter camps, stories around fire |
| `bold-01` | Hard neutral split | one hard side light | drama, half-face |
| `bold-02` | Golden hard Rembrandt | warm hard key 45° | classic premium portrait, heritage |
| `bold-03` | White overhead spot | hard top light | interrogation, a product on a pedestal |
| `bold-04` | Grazing side contours | two hard side lights | texture, sculpture, muscle, product shape |
| `bold-05` | Amber key, cobalt edge | warm key + blue rim | the modern cinematic commercial look |
| `bold-06` | Red / cyan hard cross | two coloured sides | bold fashion, music |
| `bold-07` | Cobalt night, amber edge | blue key + warm rim | night city, luxury cars, thrillers |
| `bold-08` | Amber underlight, blue rim | warm from below + cool rim | mystery, storytelling |
| `bold-09` | Magenta / cyan twin edges | two coloured rims + faint fill | tech, beauty, nightlife |
| `bold-10` | Luminous white beauty | three soft whites | beauty, skincare, clean premium |
