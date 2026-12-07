#!/usr/bin/env python3
"""Build carousel slides from slides.json: one HTML file per slide, rendered to PNG.

  build_slides.py slides.json                  # every slide -> out/slides/
  build_slides.py slides.json --only 03,07     # just these slides
  build_slides.py slides.json --sample --only 01 --style slides/style-B.css
                                               # one direction's cover -> samples/01-style-B.png
  build_slides.py slides.json --sheet          # also out/contact-sheet.png (needs ffmpeg)
  build_slides.py slides.json --check [--only 03]
                                               # layout check only, no PNGs; exit 1 on problems
  build_slides.py slides.json --compare samples/variants.json
                                               # options side by side -> samples/compare.png

Paths inside slides.json are relative to the folder that holds it (the post folder).

slides.json:
{
  "size": [1080, 1440],
  "stylesheet": "slides/style.css",
  "slides": [
    {
      "id": "01",
      "photo": "media/04.jpg",
      "photo_position": "center 30%",              # optional, CSS object-position
      "overlays": ["scrim-top"],                   # optional, classes from style.css
      "blocks": [
        {
          "at": {"top": 120, "left": 80, "width": 920},   # px; top/bottom/left/right/width
          "align": "left",                                 # optional: left, center, right
          "items": [
            {"role": "title", "fx": ["on-photo"], "text": "3 days in\\nLISBON"},
            {"role": "body", "fx": ["box"], "text": "worth the ==40 min queue==, get the custard tart"}
          ]
        }
      ]
    }
  ]
}

Text: "\\n" breaks a line; ==word== becomes a marker highlight; everything else is
escaped, so slide text is plain text.

--compare takes a list of variant slides (each a full slide object, optionally with its
own "stylesheet") and renders them left to right, A, B, C..., into one half-size image,
without touching slides.json or out/. Pass the current slide first to show before/after.

--check reports, per slide: text outside the frame, a label, caption or header that
wraps onto a second line, a body ending on a lone word, and text blocks that overlap;
across slides: a role whose treatment (fx) differs from slide to slide.
"""
import concurrent.futures
import html
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

def find_browser():
    """Chrome, Edge, Chromium, or Brave on macOS, Windows, or Linux; CHROME_PATH overrides."""
    if os.environ.get("CHROME_PATH"):
        if not os.path.isfile(os.environ["CHROME_PATH"]):
            sys.exit(f"CHROME_PATH points to {os.environ['CHROME_PATH']}, which doesn't exist.")
        return os.environ["CHROME_PATH"]
    pf, pf86, local = (os.environ.get(k, "") for k in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"))
    candidates = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
        rf"{pf}\Google\Chrome\Application\chrome.exe",
        rf"{pf86}\Google\Chrome\Application\chrome.exe",
        rf"{local}\Google\Chrome\Application\chrome.exe",
        rf"{pf86}\Microsoft\Edge\Application\msedge.exe",
        rf"{pf}\Microsoft\Edge\Application\msedge.exe",
    ]
    for c in candidates:
        if c and os.path.isfile(c):
            return c
    for name in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge", "chrome", "msedge"):
        if shutil.which(name):
            return shutil.which(name)
    sys.exit("No Chrome or Edge found. Install Google Chrome (on a Mac: brew install --cask google-chrome), "
             "or set CHROME_PATH to your browser.")


CHROME = None  # resolved on first use by browser()


def browser():
    global CHROME
    CHROME = CHROME or find_browser()
    return CHROME

# Runs in the page once fonts load; writes findings as JSON into <pre id="__check">.
CHECK_JS = """<script>
document.fonts.ready.then(() => {
  const W = innerWidth, H = innerHeight, out = [];
  const one = ["label", "caption", "header", "subheader"];
  // Words per rendered line, for each typed line (the text between <br>s).
  const segments = (el) => {
    const segs = [[]];
    const walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
    for (let n; (n = walk.nextNode());) {
      if (n.nodeName === "BR") { segs.push([]); continue; }
      if (n.nodeType !== 3) continue;
      for (const m of n.data.matchAll(/\\S+/g)) {
        const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
        segs[segs.length - 1].push(Math.round(r.getBoundingClientRect().top));
      }
    }
    return segs.filter(s => s.length).map(tops => {
      const lines = [];
      tops.forEach(t => { const l = lines.find(l => Math.abs(l.t - t) < 4); l ? l.n++ : lines.push({ t, n: 1 }); });
      return lines.sort((a, b) => a.t - b.t).map(l => l.n);
    });
  };
  document.querySelectorAll(".block > div").forEach(el => {
    const role = el.classList[0], r = el.getBoundingClientRect(), txt = el.innerText.replace(/\\s+/g, " ").slice(0, 40);
    if (r.left < 0 || r.top < 0 || r.right > W || r.bottom > H) out.push(`${role} outside the frame: "${txt}"`);
    const segs = segments(el);
    if (one.includes(role) && segs.some(s => s.length > 1)) out.push(`${role} wraps onto a second line: "${txt}"`);
    if (role === "body" && segs.some(s => s.length > 1 && s[s.length - 1] === 1)) out.push(`body has a lone word on a line: "${txt}"`);
  });
  const bs = [...document.querySelectorAll(".block")].map(b => b.getBoundingClientRect());
  for (let i = 0; i < bs.length; i++) for (let j = i + 1; j < bs.length; j++) {
    const a = bs[i], b = bs[j];
    if (a.left < b.right && b.left < a.right && a.top < b.bottom && b.top < a.bottom) out.push(`blocks ${i + 1} and ${j + 1} overlap`);
  }
  const pre = document.createElement("pre"); pre.id = "__check"; pre.textContent = JSON.stringify(out);
  document.body.appendChild(pre);
});
</script>"""


def render_text(text):
    out = html.escape(text).replace("\n", "<br>")
    return re.sub(r"==(.+?)==", r'<span class="marker">\1</span>', out)


def block_html(block):
    at = block.get("at", {})
    style = ";".join(f"{k}:{v}px" for k, v in at.items() if k in ("top", "bottom", "left", "right", "width"))
    if "width" in at and "right" not in at:
        style += ";right:auto"
    align = block.get("align", "left")
    style += {"left": "", "center": ";align-items:center;text-align:center",
              "right": ";align-items:flex-end;text-align:right"}[align]
    items = "".join(
        f'<div class="{" ".join([it["role"]] + it.get("fx", []))}">{render_text(it["text"])}</div>'
        for it in block["items"])
    return f'<div class="block" style="{style}">{items}</div>'


def slide_html(slide, root, html_dir, stylesheet):
    def rel(p):
        return os.path.relpath(root / p, html_dir)
    pos = slide.get("photo_position")
    img_style = f' style="object-position:{pos}"' if pos else ""
    overlays = "".join(f'<div class="{o}"></div>' for o in slide.get("overlays", []))
    blocks = "".join(block_html(b) for b in slide.get("blocks", []))
    return (f'<!doctype html><html><head><meta charset="utf-8">'
            f'<link rel="stylesheet" href="{rel(stylesheet)}"></head><body>'
            f'<img class="photo" src="{rel(slide["photo"])}"{img_style}>{overlays}{blocks}</body></html>')


def check(spec, root, html_dir, stylesheet, only, w, h):
    problems = []
    fx_by_role = {}
    for slide in spec["slides"]:
        for b in slide.get("blocks", []):
            for it in b["items"]:
                fx_by_role.setdefault(it["role"], {}).setdefault(tuple(sorted(it.get("fx", []))), []).append(slide["id"])
    for role, combos in fx_by_role.items():
        if len(combos) > 1:
            problems.append("all: " + role + " treatment differs across slides: " + "; ".join(
                f"{'+'.join(k) or 'none'} on {','.join(v)}" for k, v in combos.items()))
    def one(slide):
        sid = slide["id"]
        page = html_dir / f"_check-{sid}.html"
        page.write_text(slide_html(slide, root, html_dir, stylesheet).replace("</body>", CHECK_JS + "</body>"))
        dom = subprocess.run([browser(), "--headless", "--disable-gpu", "--allow-file-access-from-files",
                              "--virtual-time-budget=3000", f"--window-size={w},{h}", "--dump-dom", page.as_uri()],
                             capture_output=True, text=True).stdout
        page.unlink()
        m = re.search(r'<pre id="__check">(.*?)</pre>', dom, re.S)
        if not m:
            return [f"{sid}: check did not run"]
        return [f"{sid}: {p}" for p in json.loads(html.unescape(m.group(1)))]

    slides = [s for s in spec["slides"] if not only or s["id"] in only]
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        for found in pool.map(one, slides):
            problems += found
    print("\n".join(problems) or "check: no problems")
    sys.exit(1 if problems else 0)


def compare(variants_path, root, html_dir, default_style, w, h):
    variants = json.loads(pathlib.Path(variants_path).read_text())
    out_dir = root / "samples"
    out_dir.mkdir(parents=True, exist_ok=True)
    pngs = []
    for i, slide in enumerate(variants):
        tag = chr(65 + i)
        page = html_dir / f"_compare-{tag}.html"
        page.write_text(slide_html(slide, root, html_dir, slide.get("stylesheet", default_style)))
        png = out_dir / f"compare-{tag}.png"
        subprocess.run([browser(), "--headless", "--disable-gpu", "--hide-scrollbars",
                        "--allow-file-access-from-files", "--virtual-time-budget=3000",
                        f"--window-size={w},{h}", f"--screenshot={png}", page.as_uri()], capture_output=True)
        page.unlink()
        if not png.exists():
            sys.exit(f"FAILED variant {tag}")
        pngs.append(png)
    sheet = out_dir / "compare.png"
    inputs = sum((["-i", str(p)] for p in pngs), [])
    chain = "".join(f"[{i}]scale=540:-2,pad=iw+12:ih:0:0:white[v{i}];" for i in range(len(pngs)))
    chain += "".join(f"[v{i}]" for i in range(len(pngs))) + f"hstack=inputs={len(pngs)}" if len(pngs) > 1 else "[v0]null"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", chain,
                    "-frames:v", "1", str(sheet)], check=True)
    for p in pngs:
        p.unlink()
    print(f"{sheet}  (left to right: {', '.join(chr(65 + i) for i in range(len(pngs)))})")
    sys.exit(0)


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        sys.exit(__doc__)
    spec_path = pathlib.Path(args[0]).resolve()
    root = spec_path.parent
    spec = json.loads(spec_path.read_text())
    only = set(args[args.index("--only") + 1].split(",")) if "--only" in args else None
    sample = "--sample" in args
    w, h = spec.get("size", [1080, 1920])
    html_dir = root / "slides"
    out_dir = root / ("samples" if sample else "out/slides")
    html_dir.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)
    stylesheet = args[args.index("--style") + 1] if "--style" in args else spec.get("stylesheet", "slides/style.css")
    suffix = "-" + pathlib.Path(stylesheet).stem if "--style" in args else ""
    if "--compare" in args:
        compare(args[args.index("--compare") + 1], root, html_dir, stylesheet, w, h)
    if "--check" in args:
        check(spec, root, html_dir, stylesheet, only, w, h)

    built = []
    for slide in spec["slides"]:
        sid = slide["id"]
        if only and sid not in only:
            continue
        page = html_dir / f"{sid}{suffix}.html"
        page.write_text(slide_html(slide, root, html_dir, stylesheet))
        png = out_dir / f"{sid}{suffix}.png"
        subprocess.run([browser(), "--headless", "--disable-gpu", "--hide-scrollbars",
                        "--allow-file-access-from-files", "--virtual-time-budget=3000",
                        f"--window-size={w},{h}", f"--screenshot={png}", page.as_uri()],
                       capture_output=True)
        built.append(str(png) if png.exists() else f"FAILED {sid}")

    if "--sheet" in args and not sample:
        pngs = sorted((root / "out/slides").glob("*.png"))
        if pngs:
            listing = root / "out" / "contact-sheet.txt"
            listing.write_text("ffconcat version 1.0\n" + "".join(f"file '{p.as_posix()}'\n" for p in pngs))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listing),
                            "-vf", f"scale=270:-2,tile={min(4, len(pngs))}x{-(-len(pngs) // 4)}:padding=6:color=white",
                            "-frames:v", "1", str(root / "out/contact-sheet.png")])
            listing.unlink()
            built.append(str(root / "out/contact-sheet.png"))
    print("\n".join(built))
    sys.exit(1 if any(b.startswith("FAILED") for b in built) else 0)


if __name__ == "__main__":
    main()
