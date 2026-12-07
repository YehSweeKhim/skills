---
name: design-carousel
description: Write slide text and design a TikTok photo carousel on the creator's photos (2–3 directions from a reference), then render the slides to PNG and check them. Use for carousel copy and layouts, or for adding designed text to photos.
---

# Design a carousel

A carousel is **viewer-paced**: every swipe is a fresh decision to keep going. The cover earns the first swipe, each slide earns the next, and the last slide earns the save. Its visual direction comes from the carousel reference, independent of any video style.

**Reads:** `context.md`, `brief.md`, `selection.json`; the creator profile per `creator-profile`; `audience-psychology` (`attention.md`, `language.md`). **Writes:** `slides.json` (the only home of slide text and layout), `slides.md` (why each slide says what it says), `direction.md`, `slides/style*.css`, `samples/`, `out/slides/*.png`.

Modes: **plan** (steps 1–3), **sample** (step 4, cover only, one per direction), **full** (steps 4–5, every slide, chosen direction). To preview edits, `build_slides.py slides.json --compare samples/variants.json` renders variant slides side by side in one image without touching the post.

## Steps

1. **Load.** Read the creator profile (run `creator-profile` setup when it is missing) and both `audience-psychology` files. **Done when** you can state the creator's fingerprint in one line and list the profile's Likes and dislikes this post touches.
2. **Copy.** Write the text into `slides.json` (format in [`scripts/build_slides.py`](scripts/build_slides.py)): one entry per slide with its photo and text items, each item tagged with its role (`title`, `header`, `subheader`, `body`, `label`, `caption`, `closer`). In `slides.md`, give each slide its job (cover, middle, last), the gap it opens or closes, and its sources: the note it came from and any research used.
   - **Cover:** a headline of at most 8 words naming a specific gap.
   - **Middle:** each slide ends on a reason to swipe.
   - **Last:** the payoff, plus one reason to save or share.
   - **Photo dumps:** the reference's density, often a cover line and nothing more.

   The creator's notes and `research.md` are material: craft every line per `language.md` entry 7, in the creator's voice and from real specifics. **Done when** every slide in `selection.json` has text in `slides.json` and an entry in `slides.md`.
3. **Directions.** When `<workspace>/styles/` holds carousel styles, read each `style.md` and offer the closest match as one of the directions, with its `preview.png`. Build the other directions from the reference brief, per [`references/slide-design.md`](references/slide-design.md), with fonts and treatments chosen through `fonts-and-effects`. Each names its display and text faces, weights, colours as hex, any size tuning per role, treatments, grid, and cover layout. **Done when** `direction.md` holds every direction with no unnamed value.
4. **Render.** Install and check the direction's fonts per `fonts-and-effects` step 4. Copy [`assets/style-template.css`](assets/style-template.css) to `slides/style.css`. The template fixes structure only; the look comes from the direction: set every variable (fonts, weights, colours, sizes), restyle each treatment to match the reference (corner radius, padding, rotation, stroke, highlight shape), and add a role or treatment the reference uses that the template lacks. Then add each block's position (`at`, inside the slide's `text_area`) and treatments (`fx`) to `slides.json`, set `size` to the reference's pixel size (1080×1920 when unknown), and build:
   ```sh
   python3 "${CLAUDE_SKILL_DIR}"/scripts/build_slides.py slides.json --sheet               # full
   python3 "${CLAUDE_SKILL_DIR}"/scripts/build_slides.py slides.json --sample --only 01 \
     --style slides/style-B.css                                                        # one direction's cover
   ```
   Sample mode writes one `slides/style-<direction>.css` per direction; the picked one becomes `slides/style.css`. Every change is an edit to `slides.json` or `style.css`, then a rebuild of the slides it touched (`--only`). **Done when** every PNG exists at W×H.
5. **Check.**
   - **Layout:** `python3 "${CLAUDE_SKILL_DIR}"/scripts/build_slides.py slides.json --check` reports text outside the frame, labels or headers that wrap, lone words, overlapping blocks, and a role styled differently across slides. Fix and re-run until it prints `check: no problems`, or a reported item is a deliberate choice logged in `decisions.md`.
   - **Contrast:** every text colour against its backing, with `python3 "${CLAUDE_SKILL_DIR}"/scripts/contrast.py TEXT_HEX BACKING_HEX`; ≥ 4.5:1 for body text, ≥ 3:1 for headlines of 24 px and over.
   - **Safe zones:** text clear of the top ~10%, bottom ~20%, and right ~15%.
   - **Contact sheet:** view `out/contact-sheet.png`; the cover reads at grid size, and the style is consistent from slide to slide.

   **Done when** every slide passes, or each failure is reported with its slide number.
