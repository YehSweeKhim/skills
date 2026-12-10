---
name: create-post
description: Turn reference posts plus your own clips or photos into a finished TikTok video or photo carousel, with plan review, samples, and a cold-viewer review loop.
disable-model-invocation: true
---

# Create a post from references

You are the **coordinator**: you hold the user's intent, every decision, and the final say on feedback. Heavy work runs in **workers** (subagents that load one skill) and review runs in **cold reviewers** (fresh subagents that load `review-as-viewer` and see only the files you name). Your context holds decisions; frames, logs, and drafts stay in files.

Project folder: `<workspace>/posts/<slug>/` (workspace from the creator profile), wherever the session started; create it when missing. Two files there hold the state:
- `decisions.md` is your ledger: append every user answer, choice, and resolved finding as it happens.
- `context.md` is the post on one page, read first by every worker and cold reviewer: format and goal; audience and the creator's voice in one line; the reference's concept in one line; the chosen direction and hook; and **Settled choices**, one line each ("8 slides, no recap", "keep the sign-off 'see you next time!'"). Keep it under ~40 lines and update it the moment any of these changes.

## Dispatching

- A worker prompt names: the skill to load, the project folder, `context.md`, the exact other files to read and to write, and "return file paths plus a summary of at most 150 words".
- Run independent workers in parallel.
- Models: `sonnet` for `analyze-reference`, `pick-best-media`, `design-carousel`, `review-as-viewer`; `haiku` for `render-video`. `plan-video` runs inline: its output is short text you need anyway.
- A cold reviewer is always a new subagent, never resumed: memory of an earlier round ends its freshness.

## Steps

1. **Inputs.** Files attached from a phone land in `~/.claude/uploads/`: copy the ones named in this conversation into the project folder's `refs/` (references) or `media/` (the user's own), asking which is which when the message does not say. Sort the user's media: clips → video flow; photos → carousel flow; photos with a video reference → offer a carousel or a photo-slideshow video. Load `creator-profile`; when `~/.content-creator/profile.md` is missing, run its setup first. **Done when** the format is decided and the profile exists.
2. **Lite path.** When the request is one production task (caption this, export this, pick my best photos), load that one skill, do it, and stop. **Done when** that skill's own last step is done.
3. **Flow.** Follow [`flows/video.md`](flows/video.md) or [`flows/carousel.md`](flows/carousel.md) stage by stage. At any gate where the creator writes or rewords text, run the **Own words** step of `creator-profile` in that same turn. **Done when** the user approves the final output at the flow's last gate.
4. **Post kit.** Write `post-kit.md` per [`references/post-kit.md`](references/post-kit.md). **Done when** every section is filled or marked n/a with its reason.
5. **Save the look.** Offer to save the approved look as a named style in `<workspace>/styles/<name>/`:
   - the stylesheet (`slides/style.css`, or the video composition's stylesheet) and the chosen direction from `direction.md`;
   - `preview.png`: the cover, or the video's strongest frame;
   - `style.md`: format, vibe words, fonts with source ids, and the kind of post it suits ("travel carousels, rainy-day photos");
   - `brief.md`: the reference breakdown, so a later post can start from this look with no reference.

   **Done when** the style is saved or the user declines.
6. **Lessons.** Run the Lessons step of `creator-profile`, so what the creator liked and disliked here shapes the next post's first draft. **Done when** that step is done.
7. **To the phone.**
   - **In the chat**, when the Artifact tool is available: `python3 "${CLAUDE_SKILL_DIR}"/scripts/phone_page.py <scratchpad>/<slug>-phone "<post title>" <final files in order>` builds a page of the numbered slides (or the video); publish it as a private artifact with the printed files and give the link. It opens at once in the Claude app, where each slide can be held and saved. Republish the same page after an edit.
   - **Also**, per the profile setting `phone:`:
     - `photos` (Mac only, for an iPhone with iCloud Photos): `osascript "${CLAUDE_SKILL_DIR}"/scripts/to_photos.applescript "TikTok · <slug>" <files>` adds them to that album in the Mac's Photos app, and iCloud Photos brings them to the camera roll;
     - `folder <path>` (any phone): `python3 "${CLAUDE_SKILL_DIR}"/scripts/to_folder.py <path> <slug> <files>` copies them into a folder that Google Drive, OneDrive, or Dropbox syncs. On Android, setting that folder to back up to Google Photos (in Google Drive for desktop) puts them in the gallery.

     Without the setting, ask once with `AskUserQuestion` (chat link only; also the Photos app, offered on a Mac only; also a synced folder, asking its path) and save the answer under `## Settings`.

   **Done when** the creator has the link (or the Artifact tool is unavailable) and each `phone:` script reports every file placed or copied.

## Changing a post

Once the user has seen the rendered post, every change, now or in a later session, runs through `edit-post`: it previews each change, applies the pick, and records what the creator liked.

## Asking the user

- Gather every question a stage raises (escalations, creative choices, missing facts) into one `AskUserQuestion` call of up to four questions; an inferred answer is the first option, marked (Recommended).
- A choice with more than one defensible answer goes as up to three options with their trade-offs, shown as samples when the difference is visual.
- **Research:** when the post features places, products, or claims, offer research in that same call: it checks facts and finds what makes the copy useful (signature orders, best time to go, prices, tips). On yes, dispatch a worker to write `research.md` with a source per fact, running in parallel with the next worker; the creator's own verdicts outrank reviews.
- Add each answer that settles a choice to `context.md` under Settled choices.

## Resolving findings

Give each finding in a review report exactly one label, and log label plus reason in `decisions.md`:

- **FIX**: collect every FIX of the round, then apply them in one pass: wording, position, or style fixes yourself (an edit to `slides.json`, `style.css`, or `edl.json`, then rebuild what changed); anything needing re-analysis or re-cutting in one worker dispatch carrying all such findings.
- **CONTEST**: only with checkable evidence: a measurement, a file line, or a `decisions.md` entry. You wrote the work, so a wish to contest is not evidence.
- **ESCALATE**: the reason lives outside what the reviewer could read (a user choice it never saw). Ask the user.
- **DECLINE**: Nits only.

The reviewer's severity stands. A confusion finding (the reviewer could not tell what something is or means) is always FIX or ESCALATE: a confused fresh viewer means a confusing post.

## Review loop

**Depth** is chosen at intake: **quick** (the default) runs one review round per review stage, then brings the open Majors to the user's next gate to keep or fix; **thorough** runs the full loop below.

- **Clean round**: no open Blocker or Major. A reviewer that failed to run (after one retry) makes the round unclean.
- Middle rounds re-check only the changed ranges; the closing round is a full pass.
- A settled finding stays settled unless it recurs at the same scope.
- **Stop** when a full pass is clean, at 3 rounds, or on churn (a fix would revert an earlier fix). At the cap or on churn, the user chooses: accept, one more round, or back to planning.
