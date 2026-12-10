---
name: edit-post
description: Change a finished TikTok post or one in progress (carousel slides or video), starting from the creator's saved likes and dislikes and the post's own history. Use for any change to a post's wording, captions, slide text, cover, fonts, layout, photos, or video, including when the user pastes their own rewritten text.
---

# Edit a post

Every edit starts from what is already known, so the creator never repeats a preference: their **Likes and dislikes** (standing rules across posts) and the post's own **Settled choices** and change history.

**Reads:** `~/.content-creator/profile.md` (Likes and dislikes, Settings, fingerprint), the last 20 entries of `~/.content-creator/edits.md`, and the post's `context.md` and `decisions.md`. When `profile.md` is missing, run `creator-profile` setup first.

**Sources** (edit these, never the rendered files): carousels keep slide text and layout in `slides.json` and the look in `slides/style.css`; videos keep the cut in `edl.json` and captions and graphics in `composition/`. An older carousel without `slides.json` keeps its text in `slides/NN.html`.

## Steps

1. **Find the post.** Posts live in `<workspace>/posts/<slug>/` (workspace from the profile's Settings). Match the name the user gives; with none, take the most recently changed post, and ask when two fit. **Done when** the folder is known and its sources exist.
2. **Recall.** List the Likes and dislikes and Settled choices that the requested changes touch, and the earlier changes to the same slides or beats in `decisions.md`. **Done when** each requested change has its relevant rules, or none.
3. **Preview.** For each change, build a preview on one slide or moment, leaving the post's files untouched:
   - an exact change ("change slide 3 to X"): before and after;
   - a direction ("too plain", "this font doesn't suit", "smaller"): 2–3 options that differ in one clear way, the current version first.

   Every option already follows the recalled rules; a request that contradicts a rule is previewed as asked, naming the rule it would replace. Carousels: `python3 "${CLAUDE_SKILL_DIR}"/../design-carousel/scripts/build_slides.py slides.json --compare samples/variants.json` puts the variants side by side in one half-size image (a variant may carry its own `stylesheet`). Videos: `render-video` sample mode on the affected 5 s, or one still per option when only text or colour changes. Show every preview in one message, with one `AskUserQuestion` per change (options A, B, C; the closest to the request first). When the user says to apply directly, skip to step 4. **Done when** the user has picked for every change.
4. **Apply.** Write the picks into the sources in one pass, yourself. A pick that sets a style (font, size, colour, label format) goes to every slide or beat of that kind, so the post stays one set. Rebuild only what changed and run the automatic checks (for carousels, `build_slides.py slides.json --check` until it prints `check: no problems`; for video, `render-video`'s verify step). **Done when** the checks pass.
5. **Show and record.** Show the changed slides or beats, plus the contact sheet when layout moved, asking for anything else in the same message. In the same turn, record this round: log each change in the post's `decisions.md` and its before → after, with the creator's reason when given, in `edits.md`; when the creator wrote or reworded any text themselves, run the **Own words** step of `creator-profile`. Repeat from step 3 for new changes. **Done when** the user approves and every round is recorded.
6. **Lessons and send.**
   - Run the Lessons step of `creator-profile` on this session's changes, so the next post starts with them.
   - Update the phone copies per `create-post` step 7 (the chat link republished; Photos or folder copies under a `v2` name).

   **Done when** the Lessons step is done and the phone copies are updated.

A cold reviewer (`review-as-viewer`) runs only when the user asks, or when the change rewrites most of the post.
