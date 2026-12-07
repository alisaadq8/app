---
name: arabic-copy
description: "Writing and checking Arabic ad copy in Gulf dialects - spoken lines, voice-over timed to seconds, on-screen supers, end-card lines, hooks, captions and CTAs, plus TTS preparation (diacritics, numbers) and Arabic typography rules. Use for any Arabic words that will be heard, shown or posted in an ad."
---

# Arabic copy for ads

## Dialect
- Use the dialect set in the brand bible; default Kuwaiti. Each character keeps one dialect.
- Know the markers. Kuwaiti: شلونك، وايد، شنو، جذي، ترى، أبي. Saudi (Najdi): وش، كذا، مره، أبغى/أبي، يا شيخ. Emirati: شو، وايد، عسى، هيه. Write the way people talk, not translated Modern Standard Arabic.
- Formal Arabic (فصحى) only when the brand voice is formal, or for one deliberate solemn line.
- A native speaker of that dialect reviews every spoken line before voice generation. Mark this as a check in `qc.md`.

## Timing
- Natural read: about 2 to 2.5 words per second; leave air before the payoff.
- 6s: one line. 15s: up to ~30 words. 30s: up to ~60 words. Less is stronger.
- The first spoken words land inside the first 2 seconds, or the first super carries the hook.

## Supers (on-screen text)
- 5 words or fewer, one idea, on screen at least 1.5 seconds (longer for longer lines).
- Large, high-contrast, inside the safe zone (out of the bottom fifth and the right edge on TikTok/Reels).
- Set in post, never generated in the video. Licensed fonts; free options under the SIL Open Font License include IBM Plex Sans Arabic, Noto Kufi Arabic, Noto Naskh Arabic, Tajawal, Cairo, Almarai, Readex Pro. Use the brand's font if it has one and its licence covers ads.
- Check right-to-left rendering: letters joined, punctuation on the correct side, numbers in the brand's chosen digits (Arabic ١٢٣ or Western 123, consistently).

## Lines that work
- Concrete over abstract: «أول فنجان بالصبح» beats «تجربة قهوة مميزة».
- One idea per line; cut every adjective that a picture already shows.
- Hooks: a question the viewer answers in their head, a surprising statement, a direct "you", or a familiar moment. Under 7 words.
- End line: the brand's line or a CTA tied to the goal (visit, order, save, share), never both crammed together.
- Avoid superlatives and comparisons without proof (الأفضل، رقم ١، أرخص من…).
- No religious phrases used as slogans; no mocking of dialects, nationalities, jobs or bodies.

## Preparing lines for AI voice (TTS)
- Add diacritics (تشكيل) only where a word can be misread (حَب vs حُب).
- Write numbers and prices as words the way they're spoken (خمسة دنانير، ٢٥٠ فلس → «ميتين وخمسين فلس»).
- Spell English brand names as they're pronounced, or in Latin letters if the voice handles them better; test one line first.
- Split long lines; punctuation controls pauses (، for a short pause, . for a full stop).

## Captions (posting)
- First line = the hook (it's the only line shown before "more").
- Then one line of value, then the CTA. Hashtags: few and relevant.
- If the ad is paid or a partnership, follow the platform's and market's disclosure rules (`ad-compliance`).

## Output format for scripts
| # | الثواني | مين | الكلام (كما يُقال) | نسخة النطق (TTS) | السوبر على الشاشة |
|---|---|---|---|---|---|
