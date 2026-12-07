# Slide design

Decide the **feel** first (from the reference: airy, bold, editorial, scrapbook, minimal), then derive every value from it. Numbers are **craft** starting points for a 1080 px-wide slide.

## Direction spread
The reference gives structure; the creator's photos give the vibe. Fonts and effects for every direction come from `fonts-and-effects`.
- **A, Faithful:** the reference's look as closely as the photos allow.
- **B, Fitted:** the reference's structure in a look chosen for these photos' vibe and colours.
- **C, Elevated:** B pushed further with a stronger font pairing and one hero treatment, aiming to look better than the reference.

## Type roles
Every piece of text takes one role from [`../assets/style-template.css`](../assets/style-template.css). The direction sets the fonts (display face for title, header, closer; text face for the rest) and the colours. **Sizes come from the reference** (`brief.md` Text style, measured per kind of text); the table below is the fallback for a role the reference does not show.

| Role | Use | Size at 1080 px wide |
|---|---|---|
| `title` | Cover headline, the biggest text in the post | 96–120 px |
| `header` | A slide's headline | 64–84 px |
| `subheader` | The line under a title or header | 42–52 px |
| `body` | Notes, tips, verdicts | 34–42 px |
| `label` | Place or item name ("📍 corner bakery") | 36–44 px |
| `caption` | Small print: area, price, a quick tip | 26–32 px |
| `closer` | Last-slide sign-off or reason to save | 64–84 px |

- At most ~8 words per title or header, ~25 words of body per slide.
- **Case:** follow the reference, the same per role across slides.
- **Highlights:** at most one `marker` per slide, on the word that matters most.

## Text on photos
Place text on the image's calm area (`text_area` in `selection.json`), and give it a backing from the template that guarantees contrast:
- `on-photo`: light text with an outline scaled to its size and a soft shadow;
- `scrim-top` / `scrim-bottom`: a gradient from the edge;
- `box`, `pill`, `tape`: a block behind the text.

Measure contrast against the backing colour.

## Grid and consistency
- Outer margin about 80 px, and padding around every text block.
- Text anchors to the same grid position on every slide of the same role.
- **One format per repeated element:** a place label, price, or tip is written the same way on every slide: same pattern, spelling, case, treatment, and position. Decide it once in `direction.md`.
- Labels and other short lines fit on one line.
- Body text is left-aligned (justified text in a narrow box opens wide word gaps), with no single word alone on the last line.
- Line breaks are set by hand at phrase boundaries. When the next line starts a new sentence, the line ends with punctuation or an emoji, so the two don't read as one run-on line.
- Text stays off the subject: faces, hands, food, the product.
- Accent colour sampled from the photos or the reference's hex values.

## Cover
The largest type in the post, one focal point, readable at grid-thumbnail size. Check it at 270 px wide.

## Last slide
The payoff or summary, plus a save or share reason. The CTA matches the post kit's caption.
