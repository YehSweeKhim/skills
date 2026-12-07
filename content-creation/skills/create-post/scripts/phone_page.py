#!/usr/bin/env python3
"""Build a phone download page for a finished post, ready to publish as an artifact.

  phone_page.py <out folder> "<title>" <file> [file ...]

Slides become numbered JPEGs (quality ~92, via ffmpeg) shown in order, full width;
a video is copied as is. Writes <out folder>/index.html plus media/, and prints the
media paths to publish beside the page. Artifact files are capped at 15 MB each, so a
larger video is left out and reported.
"""
import html
import pathlib
import shutil
import subprocess
import sys

LIMIT = 15 * 1024 * 1024

PAGE = """<title>{title}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>
:root{{color-scheme:dark;--bg:#111;--ink:#f4f4f4;--dim:#a3a3a3;--accent:#f7c65a}}
*{{box-sizing:border-box;min-width:0}}
body{{background:var(--bg);color:var(--ink);font:16px/1.5 -apple-system,system-ui,sans-serif;overflow-x:clip}}
main{{max-width:540px;margin:0 auto;padding-block:24px 48px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}}
h1{{font-size:32px;line-height:1.05;letter-spacing:-.02em;margin:0 0 8px}}
.how{{color:var(--dim);margin:0 0 20px}}
.how b{{color:var(--accent);font-weight:600}}
figure{{margin:0 0 20px}}
img,video{{display:block;width:100%;height:auto;border-radius:10px;background:#222}}
figcaption{{color:var(--dim);font-size:14px;margin-top:6px}}
</style>
<main>
<h1>{title}</h1>
<p class="how">{how}</p>
{items}
</main>
"""


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    out, title = pathlib.Path(sys.argv[1]), sys.argv[2]
    files = [pathlib.Path(f) for f in sys.argv[3:]]
    media = out / "media"
    if out.exists():
        shutil.rmtree(out)
    media.mkdir(parents=True)
    items, published, skipped = [], [], []
    n = len(files)
    for i, f in enumerate(files, 1):
        if f.suffix.lower() in (".mp4", ".mov"):
            if f.stat().st_size > LIMIT:
                skipped.append(f"{f} ({f.stat().st_size // 1048576} MB, over the 15 MB limit)")
                continue
            dest = media / f"{i:02d}{f.suffix.lower()}"
            shutil.copy2(f, dest)
            items.append(f'<figure><video src="media/{dest.name}" controls playsinline preload="metadata"></video></figure>')
        else:
            dest = media / f"{i:02d}.jpg"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(f), "-q:v", "2", str(dest)], check=True)
            load = "eager" if i < 3 else "lazy"
            items.append(f'<figure><img src="media/{dest.name}" alt="Slide {i}" loading="{load}">'
                         f"<figcaption>{i} of {n}</figcaption></figure>")
        published.append(f"media/{dest.name}")
    video = any(p.endswith((".mp4", ".mov")) for p in published)
    how = ("Play it, then use the share button to save it." if video else
           f"{n} slides, in posting order. Hold an image, then tap <b>Save to Photos</b>. "
           "If that option doesn't appear, open this page in Safari or Chrome.")
    (out / "index.html").write_text(PAGE.format(title=html.escape(title), how=how, items="\n".join(items)))
    print(out / "index.html")
    print("publish with files:", " ".join(published))
    for s in skipped:
        print("SKIPPED", s)


if __name__ == "__main__":
    main()
