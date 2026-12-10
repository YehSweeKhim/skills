---
name: creator-profile
description: The creator's profile in ~/.content-creator/ covering who they are, audience, writing-style fingerprint, and approved slang, plus an optional cloned voice. Use to set up or update the profile, vet slang, or generate a voiceover in the creator's own voice.
---

# Creator profile

Everything written for the creator must sound like **them**. This skill owns the files that capture who they are, so every writing skill reads one source.

```
~/.content-creator/
├── profile.md      # identity, audience, fingerprint, voice examples, lines they rejected, likes and dislikes, settings
├── samples/        # their real captions, scripts, or typed sentences
├── edits.md        # every change the creator asked for, wording or design: before → after, why, date
├── slang.md        # vetted terms, see references/slang.md
├── calibration.md  # predicted vs actual drop-off, written by review-as-viewer
└── voice/          # optional voice-clone references, see references/voice-clone.md
```

**Workspace:** `profile.md` records `workspace:`, the folder that holds the creator's posts and saved styles; default `~/Documents/TikTok`. Every skill writes there as `<workspace>/posts/` and `<workspace>/styles/`.

Every skill that writes or designs reads `profile.md` first, and takes the creator's tone from it alone, never from past posts. Its **Voice examples** are their own lines to match; its **Likes and dislikes** are the creator's standing rules: they outrank skill defaults and the reference, and the newest rule wins a conflict. Writing skills also read `samples/`, the last 20 entries of `edits.md`, and `slang.md`. When `profile.md` is missing, they run **Setup** here first.

## Setup

1. **Keep-out question.** Open with one line: "Two quick taps so everything I write sounds like you." Ask with `AskUserQuestion` (multi-select): nothing; brand or sponsor names; politics or religion; personal details like where I live. The question ends with an example for "Other", e.g. "don't mention my job". Take identity, location, age, and background only from what the creator gives you. **Done when** it is answered or skipped.
2. **Samples.** Ask how to learn their writing (`AskUserQuestion`): paste 3–5 past captions; type 3 sentences the way they'd caption a post, e.g. "first time trying this and wow"; or pick the closest of four short example captions you write in clearly different styles (emoji, slang, length, formality), then a second round of four close to that pick. Example captions stay in English with no regional slang until the creator's own text shows their language. Save what they give to `samples/`, marking picked examples as picked. **Done when** at least 3 samples, or two picks, are saved.
3. **Fingerprint.** Measure from the samples:
   - average sentence length;
   - pronoun mix (I / you / we);
   - contraction rate;
   - casing and punctuation habits;
   - emoji per 100 words;
   - languages mixed, and the writing systems they use (`scripts`: e.g. Latin, Simplified Chinese);
   - recurring phrases;
   - how posts open and close;
   - slang level: none, light, or heavy;
   - topics, from the samples and this post's media;
   - likely audience, from topics and tone.

   **Done when** every item has a value.
4. **Confirm.** Show a five-line summary ("short sentences, lots of 'you', mixes in X, rare emoji, light slang, ends on a question, posts about X for people into Y"). Close the summary with where posts will be saved (`~/Documents/TikTok` unless they name another folder, for example one outside iCloud-synced Documents). Save `profile.md`, including `workspace:` and a **Voice examples** section seeded with their best sample lines, after the creator confirms or corrects it. **Done when** `profile.md` is saved with today's date.

## Keeping it current

- **Feedback:** every change the creator asks for, wording or design, is appended to `edits.md`: post slug, before → after, and their reason when given.
- **Own words** (every round in which the creator writes or rewords text themselves, during a new post or an edit): their wording is the strongest sample of their voice, so save it to `profile.md` straight away, with no approval step:
  - add each of their final lines to **Voice examples**, keeping the newest 10;
  - add each replaced line to **Lines they rejected** as "rejected line → what they wrote", with their reason when given;
  - after 8 or more new lines since the last measure, re-measure the **Fingerprint** from **Voice examples** and note the date.

  **Done when** every line they wrote this round is in **Voice examples**.
- **Lessons** (the last step of every post and every edit session): read this post's `edits.md` entries and `decisions.md`, and turn each preference that would hold for future posts into a one-line rule ("notes left-aligned, never justified"). Ask with `AskUserQuestion` (multi-select, up to four rules per question) which to keep, then add the kept ones to `profile.md` under **Likes and dislikes**, in **Writing** or **Design**, tagged with the post slug; a kept rule that contradicts an older one replaces it. **Done when** every candidate is kept or declined.
- **Facts about the creator** (job, city, age, background) are asked only when a line needs one, and saved to `profile.md` once confirmed, so each is asked once.
- **Slang:** vet candidates per [`references/slang.md`](references/slang.md).
- **Voiceover in their own voice:** follow [`references/voice-clone.md`](references/voice-clone.md), only when the creator asks for it.
