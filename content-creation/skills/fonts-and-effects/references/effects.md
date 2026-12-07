# Effects

An effect earns its place by **signalling** something the viewer should notice: the hook's key word, the payoff, a number, a turn in the story (audience-psychology, attention §6). Decoration that signals nothing splits attention. So each post gets **one hero effect** at its key moment, plus a consistent caption or text treatment everywhere else.

Timing and easing values come from `plan-video`'s motion personality (calm, punchy, playful, premium).

## Video text effects (GSAP in the HyperFrames composition)

| Effect | Recipe | Personality | Use for |
|---|---|---|---|
| Pop | scale 0.6 → 1, opacity 0 → 1, `back.out(1.7)`, 120–180 ms | punchy, playful | Hook text, list items |
| Word highlight | active caption word gets an accent fill or box, switched on each word's start time | any | Spoken captions |
| Mask reveal | each line slides up from `yPercent: 100` inside an `overflow: hidden` wrapper, `power3.out`, 300–450 ms, 60 ms line stagger | premium, calm | Titles, quotes |
| Typewriter | characters appear with 30–40 ms stagger | calm, story | Diary or "day in my life" text |
| Marker sweep | a highlight bar behind a keyword grows from 0 to 100% width, `power2.out`, 250 ms | any | The hook's key word, the payoff |
| Count-up | a number tweens from 0 to its value over 600–900 ms | punchy | Prices, results, rankings |
| Wiggle | rotation ±3°, two cycles, 200 ms | playful | One stakes or surprise word; once per video |

HyperFrames renders frame by frame, so drive every effect from the composition's timeline, where each tween is seekable by frame.

## Animated elements
- **LottieFiles** (lottiefiles.com, free animations): arrows, sparkles, scribble underlines, confetti. Play with `lottie-web` and seek each frame with `goToAndStop(frame, true)`. One element per beat at most, sized under 25% of the frame. Log the animation's URL and licence in `decisions.md`.
- **Emoji** as graphics: Noto Color Emoji at 96 px and over, placed as a sticker beside the text it decorates.

## Carousel text treatments (static)

| Treatment | Build | Vibe |
|---|---|---|
| Label pill | text in a rounded box, padding 0.4em 0.9em, accent fill | clean, cute |
| Tape strip | text on a slightly rotated (±2–4°) translucent strip | scrapbook, journal |
| Marker highlight | an accent bar behind the lower 40% of a keyword | any |
| Outline text | 3–4 px stroke, transparent fill, over a busy photo with a scrim | bold, Y2K |
| Polaroid frame | photo inset in a white frame with a handwritten caption below | journal, travel |
| Hand-drawn note | handwritten face plus an SVG arrow or circle pointing at the subject | journal, playful |
| Number badge | large numeral in a circle for list slides | lists, tips |

The cover gets the hero treatment; middle slides repeat one treatment for consistency.
