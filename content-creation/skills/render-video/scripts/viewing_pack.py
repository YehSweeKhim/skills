#!/usr/bin/env python3
"""Build a viewing pack: what a reviewer needs to 'watch' a video without watching it.

Usage: python3 viewing_pack.py final.mp4 -o viewing-pack [--transcript transcript.json]

Writes to the output folder:
  hook.png        first 3 s at 4 fps (12 tiles, 240 px)
  body-NN.png     rest at 1 fps, 16 timestamped tiles per sheet
  facts.json      duration, fps, scene cuts, silences, loudness (integrated, momentary
                  range), first visual change, first speech, longest stretch without a cut,
                  plus the transcript when given
Requires ffmpeg >= 6.0. Standard library only.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        sys.exit(f"failed: {' '.join(cmd)}\n{p.stderr[-1500:]}")
    return p


def probe(src):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
               "stream=r_frame_rate:format=duration", "-of", "json", str(src)]).stdout
    d = json.loads(out)
    num, den = d["streams"][0]["r_frame_rate"].split("/")
    return float(d["format"]["duration"]), float(num) / float(den)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("-o", "--out", default="viewing-pack")
    ap.add_argument("--transcript")
    a = ap.parse_args()
    src, out = Path(a.video).resolve(), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    duration, fps = probe(src)

    run(["ffmpeg", "-y", "-v", "error", "-t", "3", "-i", str(src), "-vf",
         "fps=4,scale=240:-2,tile=4x3", "-frames:v", "1", str(out / "hook.png")])
    if duration > 3:
        run(["ffmpeg", "-y", "-v", "error", "-ss", "3", "-i", str(src), "-vf",
             "fps=1,scale=240:-2,drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=14:"
             "fontcolor=white:box=1:boxcolor=black@0.6,tile=4x4", str(out / "body-%02d.png")])

    has_audio = bool(run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                          "stream=index", "-of", "csv=p=0", str(src)]).stdout.strip())
    cmd = ["ffmpeg", "-v", "info", "-hide_banner", "-i", str(src), "-vf",
           "select='gt(scene,0.3)',showinfo"]
    if has_audio:
        cmd += ["-af", "silencedetect=noise=-30dB:d=0.4,ebur128"]
    err = run(cmd + ["-f", "null", "-"]).stderr

    cuts = [round(float(t), 2) for t in re.findall(r"Parsed_showinfo.*?pts_time:([\d.]+)", err)]
    silences, start = [], None
    for line in err.splitlines():
        if m := re.search(r"silence_start: ([\d.]+)", line):
            start = float(m.group(1))
        elif (m := re.search(r"silence_end: ([\d.]+)", line)) and start is not None:
            silences.append([round(start, 2), round(float(m.group(1)), 2)])
            start = None
    if start is not None:
        silences.append([round(start, 2), round(duration, 2)])
    integrated = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    momentary = [float(x) for x in re.findall(r"\bM:\s*(-?[\d.]+)", err) if float(x) > -70]

    bounds = [0.0, *cuts, duration]
    longest = max((b - a, a) for a, b in zip(bounds, bounds[1:]))
    # Sound starts at 0 unless the video opens on silence, then at that silence's end.
    first_sound = None
    if has_audio:
        first_sound = silences[0][1] if silences and silences[0][0] <= 0.05 else 0.0

    facts = {
        "duration": round(duration, 2), "fps": round(fps, 3),
        "scene_cuts": cuts, "first_visual_change": cuts[0] if cuts else None,
        "longest_without_cut": {"seconds": round(longest[0], 2), "starts": round(longest[1], 2)},
        "silences": silences,
        "has_audio": has_audio,
        "first_sound": first_sound,
        "loudness": {"integrated_lufs": float(integrated[-1]) if integrated else None,
                     "momentary_min": min(momentary) if momentary else None,
                     "momentary_max": max(momentary) if momentary else None},
        "sheets": {"hook": "hook.png (0-3 s, 4 fps)", "body": "body-NN.png (from 3 s, 1 fps)"},
    }
    if a.transcript:
        facts["transcript"] = json.loads(Path(a.transcript).read_text())
    (out / "facts.json").write_text(json.dumps(facts, indent=2))
    print(f"viewing pack: {out}/ ({len(cuts)} cuts, {len(silences)} silences)")


if __name__ == "__main__":
    main()
