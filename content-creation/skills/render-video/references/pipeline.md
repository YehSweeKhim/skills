# Render pipeline

Three stages, each kept on disk, so a failed stage reruns alone.

## 1. Base cut (ffmpeg)
Trim each beat into `analysis/seg-NN.mp4`, normalised so the segments join cleanly:
```sh
ffmpeg -ss IN -to OUT -i SRC \
  -vf "scale=W:H:force_original_aspect_ratio=increase,crop=W:H,fps=FPS,GRADE" \
  -c:v libx264 -crf 18 -preset medium -c:a aac -ar 48000 -ac 2 analysis/seg-01.mp4
```
- `GRADE` is the chosen direction's filter values.
- Give a clip with no audio stream a silent track: add `-f lavfi -i anullsrc=r=48000:cl=stereo -shortest`.
- Join with the concat demuxer into `analysis/base.mp4`.
- Sample mode: render only the beats inside the first 5 s, with `W:H` scaled to 540 px wide and `-preset veryfast`.

## 2. Audio by mode
- **original:** keep each segment's audio; add a 0.05 s `afade` in and out per segment.
- **voiceover:** replace the base audio with `voiceover.wav`. Duck any ambience to about −20 dB under it.
- **music:** keep the export dry; the user adds the song in TikTok.

## 3. Captions and graphics (HyperFrames)
- Install and check the direction's fonts per `fonts-and-effects` step 4, and link their `fonts.css`.
- Build a composition in `composition/`, with `analysis/base.mp4` as the background video layer. Define each text role once in its stylesheet (hook, caption, label, call to action) from the direction's fonts and colours, so every caption of a role matches.
- Caption timing comes from the transcript (voiceover and original audio) or from the EDL (music). Transcribe with `npx hyperframes transcribe` when no transcript exists.
- Style follows the chosen direction exactly, and text stays inside the 9:16 safe zone.
- Author and render it per the HyperFrames skills, then run ffmpeg-skill's loudness and TikTok export on the result → `out/final.mp4`.
