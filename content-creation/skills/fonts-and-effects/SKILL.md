---
name: fonts-and-effects
description: Pick free fonts, text effects, and animated elements that fit a post's own vibe, then download the fonts and confirm they render. Use when choosing typography or text animation for a video or carousel, or when a design needs to look more polished than its reference.
---

# Fonts and effects

The reference sets the structure; the creator's own photos and clips set the **vibe**. Typography and effects serve that vibe, so a post can look better suited, and more polished, than the reference it borrows from.

**Reads:** the profile's Likes and dislikes (`~/.content-creator/profile.md`), `brief.md`, the media contact sheets or photos, `direction.md` when it exists. **Writes:** font and effect choices into `direction.md`; fonts to `~/.content-creator/fonts/`.

## Steps

1. **Type brief.** Look at both sources and write a short type brief in `direction.md`:
   - **structure, from the reference** (`brief.md` Text style row and its frames): letterform class (condensed, geometric, rounded, serif, script), weight, case, size contrast between title and notes;
   - **mood, from the creator's media:** three vibe words (light, colour, subject, energy).

   Where the two disagree, the reference sets the structure and the media sets the mood: a reference's heavy condensed caps over soft, rainy photos becomes a heavy but softer face. **Done when** the brief names both.
2. **Fonts.** Per [`references/fonts.md`](references/fonts.md): use its vibe table as a compass, gather fresh candidates that fit the type brief (*Finding fresh faces*), preview 4–6 of them with the post's real headline over its own cover photo, and choose by eye. Each direction gets a different display face, and none repeats a display face from the creator's last 5 posts unless it comes from a saved style. Then list the writing systems in this post's text plus the profile's `scripts`, and for each one beyond Latin find, preview, and choose a face in the same vibe (same file, *Other writing systems*), placed after the pairing in each font stack. **Done when** each direction names family, weights, and source id for the pairing and every script face, and the specimen images are in `analysis/`.
3. **Effects.** Choose per [`references/effects.md`](references/effects.md): one hero effect tied to the post's key moment, plus the caption or text treatment. **Done when** each direction names its effects with values, and each effect names the moment it signals.
4. **Install and check.** For every family:
   ```
   python3 "${CLAUDE_SKILL_DIR}"/scripts/fonts.py get fontsource:<id> <weights>   # or fontshare:<id>
   ```
   A family already in `~/.content-creator/fonts/` is reused as is. Link each printed `fonts.css` from the slide or composition HTML. Then run `python3 "${CLAUDE_SKILL_DIR}"/scripts/fonts.py check "<Family>:<weight>" ...` for every family and weight used. Once the user picks a direction, log its faces: `fonts.py used <post-slug> "<Family>" ...`. **Done when** `check` prints OK for all of them (a MISSING result means fix the id or weight and run again, since Chrome otherwise substitutes a default font without warning) and the chosen faces are logged.

Licences: Fontsource fonts are OFL or Apache, Fontshare fonts use its free licence; both allow commercial posts. Log the licence of every LottieFiles animation used in `decisions.md`.
