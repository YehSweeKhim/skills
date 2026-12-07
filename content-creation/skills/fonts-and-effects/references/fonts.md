# Fonts by vibe

The table is a **compass**, not the menu: it shows which kinds of face suit which vibe. Each post draws fresh candidates (below), so posts keep looking new.

Every id below was checked against its source. `fs:` = Fontsource (Google Fonts and more), `share:` = Fontshare. Pass them to `fonts.py get` as `fontsource:<id>` or `fontshare:<id>`.

Pair a **display** face (headline, hook text) with a **text** face (body, captions), or use one family in two weights. At most two families per post.

| Vibe | Display | Text | Feel |
|---|---|---|---|
| Native TikTok | `fs:tiktok-sans` 800 | `fs:tiktok-sans` 500 | Looks like the app itself; safe default for captions |
| Bold, punchy | `fs:anton` 400, `fs:bebas-neue` 400, `fs:archivo-black` 400 | `fs:inter` 500 | Condensed caps, high energy, results and lists |
| Clean, minimal | `share:satoshi` 700, `share:general-sans` 600 | `fs:dm-sans` 400, `share:switzer` 400 | Calm, product, lifestyle |
| Modern, trendy | `share:clash-display` 600, `share:cabinet-grotesk` 800, `fs:bricolage-grotesque` 800 | `fs:manrope` 500 | Design-forward, fashion, city |
| Cute, playful | `fs:fredoka` 600, `fs:baloo-2` 700, `fs:chewy` 400, `share:chillax` 600 | `fs:nunito` 600 | Rounded, food, pets, kids |
| Elegant, premium | `fs:playfair-display` 700, `fs:dm-serif-display` 400, `share:gambetta` 600 | `fs:jost` 400 | Travel, beauty, hotels |
| Editorial | `fs:instrument-serif` 400, `fs:fraunces` 600, `share:zodiak` 700, `share:boska` 700 | `fs:inter` 400 | Magazine, story-led carousels |
| Retro, fun | `fs:shrikhand` 400, `fs:righteous` 400, `fs:bungee` 400 | `fs:dm-sans` 500 | 70s, diner, vintage finds |
| Handwritten, journal | `fs:caveat` 700, `fs:permanent-marker` 400, `fs:patrick-hand` 400 | `fs:nunito` 500 | Scrapbook, notes, annotations |
| Techy, Y2K | `fs:unbounded` 700, `fs:syne` 800, `fs:space-grotesk` 700, `share:panchang` 700 | `fs:space-grotesk` 400 | Gadgets, night, neon |

## Finding fresh faces

All commands are `python3 "${CLAUDE_SKILL_DIR}"/scripts/fonts.py ...`.

1. **Browse** Google Fonts by the type brief. Run two or three searches and keep `--top` so novelty fonts stay out:
   - `browse --category display --sort trending --top 800 --exclude-used 5`: what people are picking up now;
   - `browse --category sans-serif --sort new --top 1000 --min-weight 800 --exclude-used 5`: recent releases;
   - `browse --category serif --sort popular --top 300 --exclude-used 5`: proven classics.

   Categories: `sans-serif`, `serif`, `display`, `handwriting`; add `--stroke Slab` and similar to narrow.
2. **Search the web** once when the brief is niche or the results feel stale, e.g. "free fonts for cozy café aesthetic". Keep only faces available on Fontsource or Fontshare.
3. **Preview** 4–6 candidates, including at least one from the compass table and one fresh find:
   `specimen --bg <cover photo> analysis/specimen-<direction>.png "<the post's headline>" fontsource:<id> ...`
4. **Choose** the face that fits the mood, keeps the reference's structure, and stays readable over the photo. Pair it with a text face the same way.

## Other writing systems

Text in another writing system gets its own designed face in the same vibe as the pairing, found only when the post needs it:

1. **Find:** `fonts.py find <subset>` lists fonts for that writing system by category. Vibe to category: clean → `sans-serif`; elegant → `serif`; bold or cute → `display` (and rounded `sans-serif`); handwritten or brush → `handwriting`.
2. **Look:** `fonts.py specimen <out.png> "<a real line from the post>" fontsource:<id> ...` with 3–5 candidates, then view the image and choose the one that best fits the vibe and stays readable.
3. **Get:** `fonts.py get fontsource:<id> <weights> --subsets <subset>,latin`, then add it after the pairing in the font stack.

- **Display vs text:** a bold, cute, or brush face for titles and labels; a clean face for body text.
- **Vietnamese** uses Latin letters with extra marks: pick Latin faces that list the `vietnamese` subset.
- **Emoji:** `fs:noto-color-emoji` renders the same on every machine.

## Rules
- Display faces at 64 px and over; text faces for anything a viewer must read quickly.
- Condensed and script faces: at most 6 words per line.
- Handwritten faces for short annotations of up to 6 words; body text uses the text face.
