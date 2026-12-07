# Carousel flow

Each stage ends at its **done when**. Gates marked **[user]** wait for the user's answer.

1. **Reference.** Dispatch `analyze-reference` (carousel) → `brief.md`. When the user names a saved look instead (`<workspace>/styles/<name>/`), copy its `brief.md` and offer its stylesheet as direction A at step 4. **Done when** `brief.md` exists.
2. **[user] Intake.** Take post type (photo dump or text-led), slide count, and text per slide from the brief and the number of photos. Ask the goal (save, share, comment, follow), review depth (quick or thorough), and anything the reference leaves unclear, in one call per *Asking the user*. **Done when** post type, count, goal, and depth are in `decisions.md`, and `context.md` is written.
3. **Media.** Dispatch `pick-best-media` (photos) → `selection.json`: chosen photos in slide order. **Done when** every slide has a photo.
4. **Copy and directions.** Dispatch `design-carousel` in plan mode → `slides.json` (text per slide), `slides.md` (each slide's job and sources), and `direction.md` (2–3 directions). **Done when** both exist.
5. **[user] Copy and samples.** Dispatch `design-carousel` in sample mode: the cover slide rendered once per direction. Show the covers together with the copy as a table (slide, the creator's note, the crafted line, research used), in one message. The user picks a direction and approves or edits the copy. **Done when** the pick and the approved copy are in `decisions.md`, and each change is logged to `edits.md`.
6. **Render.** Dispatch `design-carousel` in full mode → `out/slides/*.png` and its contact sheet. **Done when** its checks pass.
7. **Review loop.** A cold reviewer with mode `carousel` on the rendered slides, `slides.md`, and `context.md`, per the review loop in `SKILL.md`. Slides render quickly, so carousels are reviewed only as rendered slides.
8. **[user] Final.** Show the slides folder and the open Nits. Feedback from here runs through `edit-post`. **Done when** the user approves.
