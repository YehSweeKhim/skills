---
name: pick-best-media
description: Choose the best clips or photos from the creator's media using measured sharpness, steadiness, and exposure, then order them into an edit list or slide sequence. Use when picking usable shots from clips or photos, or filling a video's beats with footage.
---

# Pick the best media

Measure first, judge second: the scripts measure every clip and photo, then you look at the strongest candidates and choose. Every time, in-point, and out-point comes from a measurement.

**Reads:** `media/`; `context.md`, and `script.md` or `slides.json`, when present. **Writes:** `analysis/scores.json`, then `edl.json` (clips) or `selection.json` (photos).

## Steps

1. **Tools.** Check `ffmpeg -version` (6.1+). When missing, show the install command (Mac: `brew install ffmpeg`; Windows: `winget install Gyan.FFmpeg`) and install on the user's go-ahead. **Done when** it answers.
2. **Measure.** Run the scorer for the media type:
   - clips: `python3 "${CLAUDE_SKILL_DIR}"/scripts/score_clips.py media/*.mp4 -o analysis/scores.json`
   - photos: `python3 "${CLAUDE_SKILL_DIR}"/scripts/score_photos.py media/* -o analysis/scores.json`

   **Done when** `scores.json` covers every file.
3. **Choose.** Follow [`references/clips.md`](references/clips.md) or [`references/photos.md`](references/photos.md). **Done when** that file's completion check passes.
4. **Report.** Return the output path, plus every flagged exception (a beat filled with unsteady footage, a slide with a weak photo) and its reason. **Done when** every exception is listed, or the report says there are none.
