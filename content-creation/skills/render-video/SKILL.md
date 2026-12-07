---
name: render-video
description: Render a TikTok video from an edit decision list with ffmpeg plus HyperFrames captions and graphics, as short samples or the final cut, then verify it and build a viewing pack. Use to render an edit, add captions or graphics to a clip, or export for TikTok.
---

# Render a video

**Measured, never guessed:** length, fps, and frame size come from the probe or `edl.json`. To change a number, re-measure rather than edit it by hand.

**Reads:** the profile's Likes and dislikes (`~/.content-creator/profile.md`), `edl.json` (beats, in/out, text, audio mode, format), the chosen direction in `direction.md`, `script.md` or a transcript, `media/`. **Writes:** `render-plan.md`, `analysis/`, `composition/`, `samples/`, `out/final.mp4`, `viewing-pack/`.

## Steps

1. **Tools.** Check each and install missing ones on the user's go-ahead:

   | Tool | Check | Install (Mac / Windows) |
   |---|---|---|
   | ffmpeg 6.1+ | `ffmpeg -version` | `brew install ffmpeg` / `winget install Gyan.FFmpeg` |
   | Python 3.10+ | `python3 --version` (Windows: `python --version`) | `brew install python@3.12` / `winget install Python.Python.3.12` |
   | Node 22+ | `node -v` | `brew install node` / `winget install OpenJS.NodeJS.LTS` |
   | HyperFrames skills | `hyperframes*` folder in `.claude/skills/` or `~/.claude/skills/` | `npx skills add heygen-com/hyperframes` |
   | ffmpeg-skill | its `doctor` command passes | `npx ffmpeg-skill setup` |

   **Done when** every check passes.
2. **Tool path.** Write `render-plan.md`, assigning each element to one tool:
   - ffmpeg: cuts, grade, audio;
   - HyperFrames: captions and graphics. Use Remotion via `remotion-ffmpeg-skill` instead only when the direction calls for charts or data cards; once chosen, it stays for the whole project;
   - ffmpeg-skill: loudness and the TikTok export preset.

   Add an estimated render time. **Done when** every element in the direction has a tool.
3. **Render.** Follow [`references/pipeline.md`](references/pipeline.md):
   - **sample mode:** 5 s at 540p (the first 5 s, or the range named for an edit preview), one per direction or option requested;
   - **full mode:** the whole EDL at its format.

   **Done when** each output file exists.
4. **Verify.**
   - Duration within 0.1 s of the EDL total.
   - Frame count = `round(duration × fps)`.
   - Audio stream present.
   - Integrated loudness −14 LUFS ±1.
   - View a contact sheet of the output, or report "pixels not inspected".

   **Done when** every check passes, or each failure is reported with its output.
5. **Viewing pack** (full mode). Run `python3 "${CLAUDE_SKILL_DIR}"/scripts/viewing_pack.py out/final.mp4 -o viewing-pack [--transcript analysis/transcript.json]`. **Done when** `viewing-pack/facts.json` and its sheets exist.

The export carries voiceover or original audio only; music is added in TikTok. When `edl.json` has `song_offset`, report it so the post kit can tell the user where to start the song.
