# Video flow

Each stage ends at its **done when**. Gates marked **[user]** wait for the user's answer.

1. **Reference.** Dispatch `analyze-reference` → `brief.md`. Reuse an existing brief for the same reference. When the user names a saved look instead (`<workspace>/styles/<name>/`), copy its `brief.md` and offer its look as one direction in the plan. **Done when** `brief.md` exists.
2. **[user] Intake.** Infer first, then ask only what is still open, in one call per *Asking the user*:
   - audio mode: *voiceover*, *original audio* (vlog), or *music-led*; infer from the brief and from speech in the clips;
   - script source (voiceover only): theirs, or you write it; unstated means you write it, so no question;
   - goal: the one thing a viewer should feel or do; length follows the reference unless the user says otherwise;
   - beat sync (music-led only): whether they will send a short clip of their chosen song;
   - review depth: quick or thorough.
   **Done when** audio mode, length, goal, and depth are in `decisions.md`, and `context.md` is written.
3. **Plan.** Load `plan-video` inline → `hooks.md`, `script.md`, `direction.md`. **[user]** Voiceover mode: the user approves the script. **Done when** the script is approved, or the beat structure is written for other modes.
4. **Voiceover** (voiceover mode only). In their own cloned voice: load `creator-profile` and follow its voice section → `media/voiceover.wav`. Otherwise the user records it. **Done when** `voiceover.wav` exists.
5. **Media.** Dispatch `pick-best-media` (clips) → `edl.json`. **Done when** every beat has a segment.
6. **Plan review.** Dispatch a cold reviewer: `review-as-viewer`, mode `plan`, reading `hooks.md`, `script.md`, `direction.md`, `edl.json`, `context.md`. Resolve and fix. **Done when** the plan has no open Blocker or Major.
7. **[user] Samples.** Dispatch `render-video` in sample mode:
   - one 5 s, 540p sample per direction whose look differs;
   - hooks differing only in wording go to the user as a text list (spoken line, on-screen text, seconds to say, hook type);
   - a hook that changes the opening shot gets one still of that frame.
   The user picks a direction and a hook, or mixes them. **Done when** the pick is in `decisions.md`.
8. **Render.** Dispatch `render-video` in full mode → `out/final.mp4` and `viewing-pack/`. **Done when** its verify step passes.
9. **Review loop.** A cold reviewer with mode `video` on `viewing-pack/` and `context.md`, per the review loop in `SKILL.md`.
10. **[user] Final.** Show the video path and the open Nits. Feedback from here runs through `edit-post`. **Done when** the user approves.
