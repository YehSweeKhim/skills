# Clips → edit decision list

`scores.json` gives, per clip: per-second `stability` (0–1, sharp and steady = 1), `motion`, `stable_windows`, `scene_cuts`, and `silences`.

## Rules
- **Steady:** fill beats from windows with stability ≥ 0.6. When no steady footage fits a beat, use the best available and flag it.
- **Interesting:** among steady windows, look at a contact sheet of each candidate (`ffmpeg -ss IN -to OUT -i SRC -vf "fps=2,scale=240:-2,tile=4x2" -frames:v 1 analysis/cand-N.png`) and choose faces, action, reveals, and variety from the neighbouring beats. Motion score is a hint; the frames decide.
- **Length by audio mode:**
  - voiceover: the beat's line length in `media/voiceover.wav`, measured with `silencedetect`;
  - original audio: start and end inside measured silences, so no sentence is cut;
  - music-led: the song's beat grid.
- **Beat grid:** when the creator sent a song clip, measure beats with `aubio beat <clip>` (`brew install aubio` on Mac, `pip install aubio` on Windows) and cut on them. Record the clip's first-beat offset as `song_offset`.
- **Variety:** adjacent beats use different shots.

## `edl.json`
```json
{
  "format": { "width": 1080, "height": 1920, "fps": 30 },
  "audio_mode": "voiceover | original | music",
  "voiceover": "media/voiceover.wav",
  "song_offset": 0.0,
  "beats": [
    { "beat": "hook", "source": "media/clip03.mp4", "in": 12.4, "out": 14.9,
      "reason": "sharpest window with the reveal; stability 0.82",
      "text": "wait for it", "transition_in": "cut" }
  ]
}
```
Format comes from the reference brief, or 1080×1920 at 30 fps. `voiceover` and `song_offset` appear only in their modes.

**Done when** every beat has a segment, every in/out lies inside its source's duration, adjacent beats use different shots, and each entry has a one-line reason.
