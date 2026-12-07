#!/usr/bin/env python3
"""Download free fonts into a local cache and confirm Chrome can render them.

  fonts.py get fontsource:anton 400
  fonts.py get fontsource:tiktok-sans 400,800 --subsets latin
  fonts.py get fontshare:satoshi 500,700
  fonts.py check "Anton:400" "TikTok Sans:800"
  fonts.py find japanese --category display
  fonts.py specimen out.png "旅行の思い出" fontsource:dela-gothic-one fontsource:potta-one

`browse` lists Google Fonts candidates (all on Fontsource) by popularity, trend, or recency:
  fonts.py browse --category display --sort trending --top 800 --limit 25 --exclude-used 5
  options: --category sans-serif|serif|display|handwriting  --stroke "Sans Serif"|Serif|Slab
           --subset latin  --min-weight 700  --sort popular|trending|new
           --top N (only the N most popular families; keeps out novelty fonts)
           --exclude-used N (skip display faces logged for the last N posts)
`used` logs the faces a post used: fonts.py used <post-slug> "Family" ["Family" ...]
`specimen --bg photo.jpg` previews the candidates over the post's own photo.
`find` lists Fontsource fonts that support a writing system (a subset such as japanese,
korean, chinese-simplified, thai, arabic, devanagari, khmer), grouped by category:
sans-serif, serif, display, handwriting. An unknown subset prints the valid ones.
`specimen` renders the given text in each candidate font, loaded from the Fontsource
CDN without saving it, so the best-looking one can be chosen by eye before `get`.
`get` saves woff2 files plus a fonts.css (@font-face rules) to
~/.content-creator/fonts/<id>/ and prints the CSS path; link it from slide or
composition HTML. `check` loads every cached fonts.css in headless Chrome and
prints OK or MISSING per family:weight; exit code 1 when any is missing.
"""
import json
import pathlib
import re
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request

CACHE = pathlib.Path.home() / ".content-creator" / "fonts"
USED = pathlib.Path.home() / ".content-creator" / "fonts-used.txt"
GF_META = pathlib.Path.home() / ".content-creator" / "cache" / "google-fonts.json"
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


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def get_fontsource(fid, weights, subsets):
    meta = json.loads(fetch(f"https://api.fontsource.org/v1/fonts/{fid}"))
    family, out, rules = meta["family"], CACHE / fid, []
    out.mkdir(parents=True, exist_ok=True)
    subsets = subsets or [meta["defSubset"]]
    for w in weights:
        variant = meta["variants"].get(w, {}).get("normal")
        if not variant:
            sys.exit(f"{family} has no weight {w}; available: {meta['weights']}")
        for sub in subsets:
            if sub not in variant:
                sys.exit(f"{family} has no subset {sub}; available: {list(variant)}")
            name = f"{sub}-{w}.woff2"
            if not (out / name).exists():
                (out / name).write_bytes(fetch(variant[sub]["url"]["woff2"]))
            rng = meta.get("unicodeRange", {}).get(sub)
            rules.append(face(family, w, name, rng))
    return out, family, meta["license"], rules


def get_fontshare(fid, weights):
    spec = "&".join(f"f[]={fid}@{w}" for w in weights)
    css = fetch(f"https://api.fontshare.com/v2/css?{spec}&display=swap").decode()
    out, rules, family = CACHE / fid, [], None
    out.mkdir(parents=True, exist_ok=True)
    for block in re.findall(r"@font-face\s*{[^}]*}", css):
        family = re.search(r"font-family:\s*'([^']+)'", block).group(1)
        w = re.search(r"font-weight:\s*(\d+)", block).group(1)
        url = re.search(r"url\('([^']+\.woff2)'\)", block).group(1)
        name = f"{w}.woff2"
        if not (out / name).exists():
            (out / name).write_bytes(fetch("https:" + url if url.startswith("//") else url))
        rules.append(face(family, w, name, None))
    if not rules:
        sys.exit(f"Fontshare returned no fonts for {fid}")
    return out, family, "Fontshare Free Font License", rules


def face(family, weight, filename, unicode_range):
    rng = f"\n  unicode-range: {unicode_range};" if unicode_range else ""
    return (f"@font-face {{\n  font-family: '{family}';\n  font-weight: {weight};\n"
            f"  font-style: normal;\n  src: url('{filename}') format('woff2');{rng}\n}}\n")


def cmd_get(args):
    source, weights = args[0], args[1].split(",")
    subsets = args[args.index("--subsets") + 1].split(",") if "--subsets" in args else []
    kind, fid = source.split(":", 1)
    if kind == "fontsource":
        out, family, lic, rules = get_fontsource(fid, weights, subsets)
    elif kind == "fontshare":
        out, family, lic, rules = get_fontshare(fid, weights)
    else:
        sys.exit("source must be fontsource:<id> or fontshare:<id>")
    css = out / "fonts.css"
    css.write_text("".join(rules))
    print(json.dumps({"family": family, "license": lic, "css": str(css)}))


def opt(args, name, default=None):
    return args[args.index(name) + 1] if name in args else default


def google_fonts():
    import time
    if not GF_META.exists() or time.time() - GF_META.stat().st_mtime > 7 * 86400:
        raw = fetch("https://fonts.google.com/metadata/fonts").decode()
        GF_META.parent.mkdir(parents=True, exist_ok=True)
        GF_META.write_text(raw[raw.index("{"):])
    return json.loads(GF_META.read_text())["familyMetadataList"]


def used_families(last_n):
    if last_n <= 0 or not USED.exists():
        return set()
    posts, fams = [], {}
    for line in USED.read_text().splitlines():
        parts = line.split("\t")
        if len(parts) >= 3:
            if parts[1] not in posts:
                posts.append(parts[1])
            fams.setdefault(parts[1], set()).update(parts[2:])
    return set().union(*(fams[p] for p in posts[-last_n:])) if posts else set()


def cmd_browse(args):
    cat_map = {"sans-serif": "Sans Serif", "serif": "Serif", "display": "Display",
               "handwriting": "Handwriting", "monospace": "Monospace"}
    fl = google_fonts()
    by_pop = sorted(fl, key=lambda f: f.get("popularity", 9e9))
    top = int(opt(args, "--top", 1000))
    pop_rank = {f["family"]: i + 1 for i, f in enumerate(by_pop)}
    cat = cat_map.get(opt(args, "--category", ""), None)
    stroke, subset = opt(args, "--stroke"), opt(args, "--subset", "latin")
    min_w = int(opt(args, "--min-weight", 0))
    skip = used_families(int(opt(args, "--exclude-used", 0)))
    pool = []
    for f in fl:
        weights = sorted({int(m.group()) for k in f.get("fonts", {}) if (m := re.match(r"\d+", k))})
        if (pop_rank[f["family"]] > top or f["family"] in skip
                or (cat and f.get("category") != cat)
                or (stroke and f.get("stroke") != stroke)
                or subset not in f.get("subsets", [])
                or (min_w and (not weights or weights[-1] < min_w))):
            continue
        pool.append((f, weights))
    sort = opt(args, "--sort", "popular")
    key = {"popular": lambda x: x[0].get("popularity", 9e9),
           "trending": lambda x: x[0].get("trending", 9e9),
           "new": lambda x: x[0].get("dateAdded", "")}[sort]
    pool.sort(key=key, reverse=(sort == "new"))
    for f, weights in pool[:int(opt(args, "--limit", 25))]:
        fid = f["family"].lower().replace(" ", "-")
        print(f"{fid:28} {f.get('category', ''):12} {f.get('stroke') or '':11} "
              f"weights {weights[0] if weights else '?'}-{weights[-1] if weights else '?'}  "
              f"popular #{pop_rank[f['family']]}  added {f.get('dateAdded', '')[:4]}")


def cmd_used(args):
    import datetime
    USED.parent.mkdir(parents=True, exist_ok=True)
    with USED.open("a") as fh:
        fh.write("\t".join([datetime.date.today().isoformat(), args[0], *args[1:]]) + "\n")
    print(f"logged {len(args) - 1} faces for {args[0]}")


def cmd_find(args):
    subset = args[0]
    cat = args[args.index("--category") + 1] if "--category" in args else None
    fonts = json.loads(fetch(f"https://api.fontsource.org/v1/fonts?subsets={subset}"))
    if not fonts:
        everything = json.loads(fetch("https://api.fontsource.org/v1/fonts"))
        subsets = sorted({x for f in everything for x in f["subsets"]})
        sys.exit(f"no fonts for subset '{subset}'. Valid subsets:\n" + ", ".join(subsets))
    groups = {}
    for f in fonts:
        if cat and f["category"] != cat:
            continue
        groups.setdefault(f["category"], []).append(f"{f['id']} {f['weights']}")
    for c, items in sorted(groups.items()):
        print(f"{c} ({len(items)}):\n  " + "\n  ".join(items))


def cmd_specimen(args):
    bg = opt(args, "--bg")
    if bg:
        i = args.index("--bg"); args = args[:i] + args[i + 2:]
    out, text, sources = pathlib.Path(args[0]).resolve(), args[1], args[2:]
    faces, rows = [], []
    for src in sources:
        fid = src.split(":", 1)[1]
        meta = json.loads(fetch(f"https://api.fontsource.org/v1/fonts/{fid}"))
        w = 700 if 700 in meta["weights"] else meta["weights"][-1]
        for sub, v in meta["variants"][str(w)]["normal"].items():
            rng = meta.get("unicodeRange", {}).get(sub)
            faces.append(face(meta["family"], w, v["url"]["woff2"], rng))
        rows.append(f'<div class="row"><div class="name">{fid} \u00b7 {meta["category"]}</div>'
                    f'<div style="font-family:\'{meta["family"]}\';font-weight:{w}">{text}</div></div>')
    page = ("<html><head><meta charset='utf-8'><style>" + "".join(faces)
            + ("body{margin:0;padding:40px;font-size:64px;width:1080px;color:#fff;"
               f"background:linear-gradient(rgba(0,0,0,.35),rgba(0,0,0,.35)),url('{pathlib.Path(bg).resolve().as_uri()}') center/cover}}"
               ".row{padding:18px 0;border-bottom:1px solid rgba(255,255,255,.3);text-shadow:0 2px 12px rgba(0,0,0,.5)}"
               ".name{font:20px sans-serif;color:#eee;margin-bottom:6px}" if bg else
               "body{margin:0;padding:40px;background:#fff;font-size:64px;width:1080px}"
               ".row{padding:18px 0;border-bottom:1px solid #ddd}"
               ".name{font:20px sans-serif;color:#888;margin-bottom:6px}")
            + "</style></head><body>"
            + "".join(rows) + "</body></html>")
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as fh:
        fh.write(page)
    subprocess.run([browser(), "--headless", "--disable-gpu", "--hide-scrollbars",
                    "--allow-file-access-from-files", "--virtual-time-budget=15000", f"--window-size=1160,{165 * len(rows) + 100}",
                    f"--screenshot={out}", pathlib.Path(fh.name).as_uri()], capture_output=True)
    print(out if out.exists() else "specimen failed")


def cmd_check(specs):
    links = "".join(f'<link rel="stylesheet" href="{c.as_uri()}">' for c in CACHE.glob("*/fonts.css"))
    wanted = [s.rsplit(":", 1) for s in specs]
    spans = "".join(f'<span style="font-family:\'{f}\';font-weight:{w}">Ag</span>' for f, w in wanted)
    script = ("Promise.all(%s.map(([f,w])=>document.fonts.load(w+' 40px \"'+f+'\"')"
              ".then(r=>[f+':'+w,r.length>0]))).then(r=>{document.body.dataset.result="
              "JSON.stringify(r)})" % json.dumps(wanted))
    html = f"<html><head>{links}</head><body>{spans}<script>{script}</script></body></html>"
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as fh:
        fh.write(html)
    dom = subprocess.run([browser(), "--headless", "--disable-gpu", "--allow-file-access-from-files",
                          "--virtual-time-budget=8000", "--dump-dom", pathlib.Path(fh.name).as_uri()],
                         capture_output=True, text=True).stdout
    m = re.search(r'data-result="([^"]*)"', dom)
    if not m:
        sys.exit("Chrome returned no result")
    results = json.loads(m.group(1).replace("&quot;", '"'))
    for name, ok in results:
        print(f"{'OK' if ok else 'MISSING'}  {name}")
    sys.exit(0 if all(ok for _, ok in results) else 1)


if __name__ == "__main__":
    commands = {"get": cmd_get, "check": cmd_check, "find": cmd_find, "specimen": cmd_specimen,
                "browse": cmd_browse, "used": cmd_used}
    if len(sys.argv) < 3 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    commands[sys.argv[1]](sys.argv[2:])
