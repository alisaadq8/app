---
name: sound
description: "Sound for ads - the layers (voice, music, effects, foley, ambience), sound design that makes AI images feel real, music licensing for paid ads, sonic branding, Arabic voice casting and AI voice tools (Higgsfield, ElevenLabs), dubbing and lip-sync, the mix, and delivery loudness. Use at G3 to plan sound and at G7 to source, generate and mix it."
---

# Sound

Sound is half of the experience and the fastest way to make generated images believable: real room tone, real footsteps, a real cup on a real saucer.

## Layers (build in this order)
1. **Ambience / room tone:** the space (majlis hum, AC, street, wind, café murmur). Never total silence.
2. **Foley:** the touches (fabric, footsteps, a cup, a door, a bag, keys). Sync to the frame.
3. **Effects:** designed moments (whooshes for whip pans, impacts on cuts, risers into the payoff). Use sparingly.
4. **Voice:** dialogue or voice-over in the brand's dialect.
5. **Music:** emotion and rhythm. Often the cut is timed to it.
6. **Sonic logo:** a short sound the brand owns, the same every time (a cup clink, a door chime, a hum). Repetition builds recognition.

## Music licensing (paid ads)
- Every track needs a licence that covers paid advertising on the target platforms, in the target countries, for the campaign period.
- Commercial songs are not licensed for ads by default; neither are platform "trending sounds" for business accounts unless they are in the platform's commercial music library.
- Safe sources: Higgsfield's sound tools when their terms cover ads, Epidemic Sound, Artlist, or original music. Keep the licence proof in the ad folder.
- Unknown licence = not used.

## Voice
- Cast the voice like a character: age, warmth, pace, dialect. Write it in `cast.md`.
- AI voices: Higgsfield `generate_audio` / voices, ElevenLabs (voice library or a designed voice). Get the voice id from the tools, never from memory.
- Voice cloning of a real person only with their written consent on file.
- Prepare the script with `arabic-copy` (diacritics, numbers as words), generate one line first, check pronunciation with a native speaker, then the rest.
- Lip-sync: keep on-screen dialogue short; use `sync_so` (Lipsync 3) to re-sync a new voice; `voice_change` to replace a voice; `dubbing` for another language or dialect.

## The mix
- Voice is king: music ducks under speech; effects never cover words.
- Contrast: a moment of near-silence before the payoff makes it land.
- Check on phone speakers and on earphones.
- Delivery loudness for social and online video: about -14 LUFS integrated, true peak no higher than -1 dBTP (check the platform's current spec). Measure with `python3 scripts/media_qc.py loudness <file>`.

## Sound-off and sound-on
Most feeds start muted: the story must read without sound. Sound-on platforms (TikTok especially) reward a strong audio hook in the first second: a voice, a distinctive sound, a beat drop.

## Sound plan format (in `treatment.md` / `post.md`)
| # | الثواني | أجواء | فولي/مؤثرات | صوت/حوار | موسيقى | ملاحظة المكس |
|---|---|---|---|---|---|---|
