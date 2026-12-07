#!/usr/bin/env python3
"""Score video clips per second for stability and motion; list scene cuts and silences.

Usage: python3 score_clips.py clip1.mp4 [clip2.mp4 ...] -o scores.json

Per second of each clip:
  blur       ffmpeg blurdetect (higher = blurrier)
  motion     mean frame-difference luma (higher = more movement)
  jitter     std-dev of frame difference inside the second (shake proxy)
  stability  0..1, 1 = sharp and steady (blur and jitter normalised across all clips)
Also: scene cut times (scene score > 0.3) and silence intervals (< -30 dB for > 0.4 s).
Raw measurements are cached by file content in ~/.content-creator/cache/clips/, so re-runs
only analyse new clips. Requires ffmpeg >= 6.0 (blurdetect). Standard library only.
"""
import argparse
import hashlib
import json
import re
import statistics
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

SAMPLE_FPS = 5
VERSION = f"clips-1-fps{SAMPLE_FPS}"  # bump when analyse() changes


CACHE = Path.home() / ".content-creator" / "cache"


def cache_key(path, version):
    """Content fingerprint: size plus the first and last MB, so copies of a file match."""
    h = hashlib.sha1(f"{version}:{path.stat().st_size}".encode())
    with open(path, "rb") as fh:
        h.update(fh.read(1 << 20))
        if path.stat().st_size > 2 << 20:
            fh.seek(-(1 << 20), 2)
            h.update(fh.read())
    return h.hexdigest()


def cached(kind, path, version, compute):
    """Return compute(path), reusing a stored result for the same file content."""
    store = CACHE / kind / (cache_key(path, version) + ".json")
    if store.exists():
        return json.loads(store.read_text()), True
    result = compute(path)
    store.parent.mkdir(parents=True, exist_ok=True)
    store.write_text(json.dumps(result))
    return result, False


def run(cmd, cwd):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if p.returncode != 0:
        sys.exit(f"ffmpeg failed: {' '.join(cmd)}\n{p.stderr[-2000:]}")
    return p.stderr


def parse_metadata(path, key):
    """Parse ffmpeg `metadata=print` output into [(time, value)]."""
    out, t = [], None
    if not path.exists():
        return out
    for line in path.read_text().splitlines():
        m = re.search(r"pts_time:([\d.]+)", line)
        if m:
            t = float(m.group(1))
        elif line.startswith(key + "=") and t is not None:
            try:
                out.append((t, float(line.split("=", 1)[1])))
            except ValueError:
                pass
    return out


def has_audio(src):
    p = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
         "stream=index", "-of", "csv=p=0", str(src)],
        capture_output=True, text=True)
    return bool(p.stdout.strip())


def duration(src):
    p = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(src)], capture_output=True, text=True)
    return float(p.stdout.strip() or 0)


def analyse(src):
    src = Path(src).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        tmpd = Path(tmp)
        # Relative output names keep filter args free of path escaping.
        run(["ffmpeg", "-v", "error", "-i", str(src), "-an", "-vf",
             f"fps={SAMPLE_FPS},scale=320:-2,format=gray,tblend=all_mode=difference,"
             "signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=motion.txt",
             "-f", "null", "-"], tmpd)
        run(["ffmpeg", "-v", "error", "-i", str(src), "-an", "-vf",
             f"fps={SAMPLE_FPS},scale=640:-2,blurdetect,"
             "metadata=print:key=lavfi.blur:file=blur.txt",
             "-f", "null", "-"], tmpd)
        run(["ffmpeg", "-v", "error", "-i", str(src), "-an", "-vf",
             "scale=320:-2,select='gt(scene,0.3)',"
             "metadata=print:key=lavfi.scene_score:file=scene.txt",
             "-f", "null", "-"], tmpd)
        motion = parse_metadata(tmpd / "motion.txt", "lavfi.signalstats.YAVG")
        blur = parse_metadata(tmpd / "blur.txt", "lavfi.blur")
        cuts = [round(t, 2) for t, _ in parse_metadata(tmpd / "scene.txt", "lavfi.scene_score")]

    silences = []
    if has_audio(src):
        err = subprocess.run(
            ["ffmpeg", "-i", str(src), "-vn", "-af", "silencedetect=noise=-30dB:d=0.4",
             "-f", "null", "-"], capture_output=True, text=True).stderr
        start = None
        for line in err.splitlines():
            if m := re.search(r"silence_start: ([\d.]+)", line):
                start = float(m.group(1))
            elif (m := re.search(r"silence_end: ([\d.]+)", line)) and start is not None:
                silences.append([round(start, 2), round(float(m.group(1)), 2)])
                start = None

    per_sec = defaultdict(lambda: {"motion": [], "blur": []})
    for t, v in motion:
        per_sec[int(t)]["motion"].append(v)
    for t, v in blur:
        per_sec[int(t)]["blur"].append(v)

    seconds = []
    for s in sorted(per_sec):
        m, b = per_sec[s]["motion"], per_sec[s]["blur"]
        seconds.append({
            "t": s,
            "motion": round(statistics.fmean(m), 3) if m else None,
            "jitter": round(statistics.pstdev(m), 3) if len(m) > 1 else 0.0,
            "blur": round(statistics.fmean(b), 3) if b else None,
        })
    return {"source": str(src), "duration": round(duration(src), 2),
            "has_audio": has_audio(src),
            "scene_cuts": cuts, "silences": silences, "seconds": seconds}


def normalise(clips):
    """Add stability in 0..1 using percentiles across all clips."""
    def bounds(key):
        vals = sorted(s[key] for c in clips for s in c["seconds"] if s[key] is not None)
        if not vals:
            return 0.0, 1.0
        lo, hi = vals[int(0.05 * (len(vals) - 1))], vals[int(0.95 * (len(vals) - 1))]
        return lo, (hi if hi > lo else lo + 1e-6)

    (blo, bhi), (jlo, jhi) = bounds("blur"), bounds("jitter")
    clamp = lambda x: max(0.0, min(1.0, x))
    for c in clips:
        for s in c["seconds"]:
            nb = clamp((s["blur"] - blo) / (bhi - blo)) if s["blur"] is not None else 0.5
            nj = clamp((s["jitter"] - jlo) / (jhi - jlo))
            s["stability"] = round(1 - 0.5 * nb - 0.5 * nj, 3)
        # Stable windows: runs of >= 2 consecutive seconds with stability >= 0.6.
        runs, cur = [], []
        for s in c["seconds"]:
            if s["stability"] >= 0.6:
                cur.append(s)
            else:
                if len(cur) >= 2:
                    runs.append(cur)
                cur = []
        if len(cur) >= 2:
            runs.append(cur)
        c["stable_windows"] = [
            {"in": r[0]["t"], "out": r[-1]["t"] + 1,
             "mean_stability": round(statistics.fmean(x["stability"] for x in r), 3),
             "mean_motion": round(statistics.fmean(x["motion"] or 0 for x in r), 3)}
            for r in runs]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("clips", nargs="+")
    ap.add_argument("-o", "--out", default="scores.json")
    a = ap.parse_args()
    clips, reused = [], 0
    for c in a.clips:
        result, hit = cached("clips", Path(c), VERSION, analyse)
        result["source"] = str(c)
        clips.append(result)
        reused += hit
    normalise(clips)
    Path(a.out).write_text(json.dumps(clips, indent=2))
    for c in clips:
        print(f"{Path(c['source']).name}: {c['duration']}s, "
              f"{len(c['stable_windows'])} stable windows, {len(c['scene_cuts'])} cuts, "
              f"{len(c['silences'])} silences")
    print(f"wrote {a.out} ({reused} of {len(clips)} clips from cache)")


if __name__ == "__main__":
    main()
