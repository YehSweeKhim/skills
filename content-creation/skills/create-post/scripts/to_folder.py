#!/usr/bin/env python3
"""Copy a finished post into a cloud-synced folder so it reaches the phone.

  to_folder.py <synced folder> <slug> <file> [file ...]

Files land in <synced folder>/<slug>/ as <slug>-01.png, <slug>-02.png ... in the
given order, with modification times one second apart in that order, so gallery
apps that sort by date (Google Photos, OneDrive, Dropbox) keep the slide sequence.
An existing <slug> folder gets a -v2, -v3 ... sibling instead of being overwritten.
"""
import os
import pathlib
import shutil
import sys
import time


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    root = pathlib.Path(sys.argv[1]).expanduser()
    slug, files = sys.argv[2], [pathlib.Path(f) for f in sys.argv[3:]]
    if not root.is_dir():
        sys.exit(f"not a folder: {root}")
    dest, n = root / slug, 1
    while dest.exists():
        n += 1
        dest = root / f"{slug}-v{n}"
    dest.mkdir()
    base = time.time() - len(files)
    for i, f in enumerate(files, 1):
        out = dest / f"{slug}-{i:02d}{f.suffix.lower()}"
        shutil.copy2(f, out)
        os.utime(out, (base + i, base + i))
    print(f"copied {len(files)} to {dest}")


if __name__ == "__main__":
    main()
