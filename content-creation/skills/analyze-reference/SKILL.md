---
name: analyze-reference
description: Break down a reference TikTok video or photo carousel (link or file) into a concept brief covering hook, structure, pacing, text style, colour, and sound. Use when the user asks what makes a post work or wants to borrow its style.
---

# Analyze a reference post

Distil each reference into its **concept**: the transferable recipe behind the post. The concept travels; the reference's footage, photos, audio, and exact words stay behind. Every value in the brief is **measured or observed** (a cut length, a hex colour, a named font style), never guessed.

**Reads:** links or files from the user. **Writes** in the project folder (the one `create-post` names, or `<workspace>/references/<slug>/` when used alone, workspace from the creator profile): `refs/`, `analysis/`, `brief.md`.

## Steps

1. **Tools.** Check `yt-dlp --version` and `ffmpeg -version` (6.1+). When missing, show the install command (Mac: `brew install yt-dlp ffmpeg`; Windows: `winget install yt-dlp.yt-dlp Gyan.FFmpeg`) and install on the user's go-ahead. **Done when** both answer.
2. **Fetch.** Follow [`references/fetch.md`](references/fetch.md). **Done when** every reference is on disk with its post metadata, or the user has supplied screenshots for the ones that failed.
3. **See.** Videos: follow [`references/video.md`](references/video.md). Carousels: read every slide image in order, plus the post caption. **Done when** every contact sheet or slide has been viewed.
4. **Brief.** Write `brief.md` from the template below: one column per reference, then a **Synthesis** column naming what they share. The synthesis is the concept. **Done when** every row holds an observed value for every reference, or `n/a` with the reason.

## Brief template

| Dimension | Record |
|---|---|
| Hook | What happens in the first 1–3 s (video) or on the cover (carousel), and what gap it opens |
| Structure | Beat list (video, with durations) or slide sequence (carousel, one line per slide) |
| Rhythm | Median and range of shot length, on-beat or free (video); text density per slide (carousel) |
| Framing | Shot types, camera movement, aspect; photo composition and subject placement |
| Transitions | Cut types and where they sit (video only) |
| Text style | Font class, weight, case, size of each kind of text (title, label, body…) measured in px at 1080 wide from a frame, position, colour, stroke or box, animation, words on screen at once |
| Graphics | Stickers, arrows, lower thirds, emoji, frames |
| Colour | Grade direction, sampled hex values for highlight, shadow, and accent |
| Sound | Voiceover, original audio, or music; energy; sound name from metadata |
| Voice | Tone and on-screen text patterns, described rather than quoted |
| Slang candidates | Terms from captions, transcript, and on-screen text, each with one example line and its count across references. `creator-profile` vets and approves them |
