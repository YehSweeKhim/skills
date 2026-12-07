#!/usr/bin/env python3
"""Score photos for sharpness, exposure, and near-duplicates.

Usage: python3 score_photos.py photo1.jpg [photo2.heic ...] -o scores.json

Per photo:
  sharpness    0..1, from ffmpeg blurdetect (1 = sharpest in this set)
  exposure     0..1, 1 = tones well spread (10th/90th luma percentiles away from the clip points)
  brightness   mean luma 0..255
  duplicate_of earlier photo whose 64-bit difference hash is within 6 bits
HEIC files are converted with macOS `sips`, or pillow-heif / ffmpeg elsewhere. Measurements are cached by file content in
~/.content-creator/cache/photos/, so re-runs only measure new photos.
Requires ffmpeg >= 6.0. Standard library only.
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

IMAGE_EXT = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp", ".tif", ".tiff"}
VERSION = "photos-1"  # bump when measure() or dhash() changes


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


def ffmpeg_stderr(args):
    p = subprocess.run(["ffmpeg", "-v", "info", "-hide_banner", *args, "-f", "null", "-"],
                       capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr[-1500:])
    return p.stderr


def to_readable(src, tmp):
    """HEIC/HEIF -> JPEG: macOS sips, else pillow-heif (pip install pillow-heif), else ffmpeg."""
    if src.suffix.lower() not in {".heic", ".heif"}:
        return src
    out = Path(tmp) / (src.stem + ".jpg")
    if shutil.which("sips"):
        subprocess.run(["sips", "-s", "format", "jpeg", str(src), "--out", str(out)],
                       capture_output=True, check=True)
        return out
    try:
        from pillow_heif import register_heif_opener
        from PIL import Image
        register_heif_opener()
        Image.open(src).convert("RGB").save(out, quality=95)
        return out
    except ImportError:
        pass
    p = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), str(out)], capture_output=True)
    if p.returncode != 0 or not out.exists():
        raise RuntimeError(f"Cannot read {src.name}: run `pip install pillow-heif` and try again.")
    return out


def measure(path):
    err = ffmpeg_stderr(["-i", str(path), "-vf",
                         "scale=720:-2,format=gray,blurdetect,signalstats,"
                         "metadata=print:key=lavfi.blur,"
                         "metadata=print:key=lavfi.signalstats.YAVG,"
                         "metadata=print:key=lavfi.signalstats.YLOW,"
                         "metadata=print:key=lavfi.signalstats.YHIGH"])
    vals = {}
    for key in ("lavfi.blur", "lavfi.signalstats.YAVG", "lavfi.signalstats.YLOW",
                "lavfi.signalstats.YHIGH"):
        m = re.findall(re.escape(key) + r"=([\d.]+)", err)
        vals[key] = float(m[-1]) if m else None
    return vals


def dhash(path):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf",
                        "scale=9:8:flags=area,format=gray", "-f", "rawvideo", "-"],
                       capture_output=True)
    px = p.stdout
    if len(px) < 72:
        return None
    bits = 0
    for row in range(8):
        for col in range(8):
            bits = (bits << 1) | (px[row * 9 + col] > px[row * 9 + col + 1])
    return bits


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("photos", nargs="+")
    ap.add_argument("-o", "--out", default="scores.json")
    a = ap.parse_args()

    files = [Path(f) for f in a.photos if Path(f).suffix.lower() in IMAGE_EXT]
    if not files:
        sys.exit("no image files given")
    rows, hashes, reused = [], [], 0
    with tempfile.TemporaryDirectory() as tmp:
        def compute(f):
            readable = to_readable(f, tmp)
            return {"v": measure(readable), "h": dhash(readable)}
        for f in files:
            try:
                m, hit = cached("photos", f, VERSION, compute)
                v, h = m["v"], m["h"]
                reused += hit
            except (RuntimeError, subprocess.CalledProcessError) as e:
                print(f"skip {f.name}: {e}", file=sys.stderr)
                continue
            dup = None
            if h is not None:
                for other, oh in hashes:
                    if bin(h ^ oh).count("1") <= 6:
                        dup = other
                        break
                hashes.append((str(f), h))
            lo, hi = v["lavfi.signalstats.YLOW"], v["lavfi.signalstats.YHIGH"]
            exposure = None
            if lo is not None and hi is not None:
                # Penalise crushed shadows (low < 16) and blown highlights (high > 235), reward spread.
                spread = max(0.0, min(1.0, (hi - lo) / 160))
                clip_pen = max(0.0, (16 - lo) / 16) * 0.5 + max(0.0, (hi - 235) / 20) * 0.5
                exposure = round(max(0.0, spread - clip_pen), 3)
            rows.append({"photo": str(f), "blur": v["lavfi.blur"],
                         "brightness": v["lavfi.signalstats.YAVG"],
                         "exposure": exposure, "duplicate_of": dup})

    blurs = [r["blur"] for r in rows if r["blur"] is not None]
    if blurs:
        lo, hi = min(blurs), max(blurs)
        for r in rows:
            r["sharpness"] = (round(1 - (r["blur"] - lo) / (hi - lo), 3)
                              if r["blur"] is not None and hi > lo else 1.0)
    Path(a.out).write_text(json.dumps(rows, indent=2))
    dups = sum(1 for r in rows if r["duplicate_of"])
    print(f"{len(rows)} photos scored ({reused} from cache), {dups} near-duplicates; wrote {a.out}")


if __name__ == "__main__":
    main()
