---
name: plan-video
description: Write a TikTok video's hooks and script and design its look (captions, motion, colour) as 2–3 directions. Use for hooks or a script before filming, or to plan an edit from a reference brief.
---

# Plan a video

**Reads:** `context.md` and `brief.md` when present; the creator profile per `creator-profile`; `audience-psychology` (`attention.md`, `language.md`). **Writes:** `hooks.md`, `script.md`, `direction.md` in the project folder.

Every word follows the creator's fingerprint, approved slang, and real specifics (`language.md`, entry 6).

## Steps

1. **Load.** Read the creator profile (run `creator-profile` setup when it is missing) and both `audience-psychology` files. **Done when** you can state the creator's fingerprint in one line and list the profile's Likes and dislikes this post touches.
2. **Hooks.** Write 6–10 hooks spread over at least four of these types:
   - *curiosity gap*, *result first*, *stakes*, *bold claim*;
   - *call-out* ("if you…"), *cost or mistake* (a real number);
   - *list*, *mid-action*, *question*.

   For each, record: spoken line, on-screen text (≤ 5 words), seconds to say it (words ÷ 2.5), type, the gap it opens, and the payoff it promises. Keep hooks that land in ≤ 2 s spoken. Pick the strongest three, each a different type, for the directions. **Done when** `hooks.md` lists every hook with all six fields and marks the top three.
3. **Script.** By audio mode:
   - **voiceover:** beats hook → escalation → payoff → one CTA, joined by "but" and "so". One line per beat at ~2.5 words/s; a re-hook line mid-way; the ending loops back to the hook or lands the peak. Read each line aloud and rewrite any that trips.
   - **original audio:** a beat structure and the on-screen text per beat; the clips' own speech carries the rest.
   - **music-led:** a beat structure with on-screen text per beat and where the drop lands.

   The creator's notes and any `research.md` are material: craft every line per `language.md` entry 7. **Done when** every beat has its line or text, its target duration, and the loop it opens or closes.
4. **Directions.** When `<workspace>/styles/` holds video styles, read each `style.md` and offer the closest match as one of the directions. Build 2–3 directions, each = one top hook + caption style + motion + colour grade + structure tweak: **faithful** to the reference, **fitted** to the creator's clips, and **elevated** beyond the reference. Choose fonts and effects through `fonts-and-effects`. Design motion per [`references/motion-principles.md`](references/motion-principles.md). Name every choice concretely: font, weight, case, position, animation in ms and easing, grade as ffmpeg filter values. **Done when** `direction.md` holds every direction with no unnamed value.
