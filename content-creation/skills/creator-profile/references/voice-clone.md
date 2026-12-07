# Voice clone

Generates voiceovers in the creator's **own** voice, from references they record themselves. It runs locally and free on Apple Silicon Macs, using Chatterbox (MIT licence). On other computers, tell the creator voice cloning is Mac-only and offer recording the voiceover themselves.

## First use
1. **Install.** Use a Python 3.10+ environment (`brew install python@3.12`, then a venv in `~/.content-creator/voice/.venv`), then `pip install chatterbox-mlx`. Read `--help` for its current CLI; the reference clip is passed with `--voice`. **Done when** a test line renders.
2. **Record.** Ask for two clips, 10–30 s each, in a quiet room, phone mic at chat distance:
   - `energetic.wav`: read a hook the way they would open a video;
   - `calm.wav`: explain something the way they would to a friend.

   The model copies a clip's energy as well as its voice, so each mood needs its own reference. Save to `~/.content-creator/voice/`. **Done when** both clips exist.
3. **Speed test.** Render one 10 s line and log the render time in `profile.md`, so later runs can quote the wait. **Done when** logged.

## Generating
- Render the script line by line: hook and peak lines with `energetic.wav`, explaining lines with `calm.wav`.
- Join the lines with ffmpeg into `media/voiceover.wav`, inserting the pauses written in the script.
- Play-check by measuring silences (`ffmpeg -af silencedetect`): every pause should match the script within 0.2 s.
- Add the AI-generated content label to the post kit's disclosure section.

**Backup** when chatterbox-mlx fails to install: Qwen3-TTS through `mlx-audio` (Apache 2.0), which also clones from a reference clip.
