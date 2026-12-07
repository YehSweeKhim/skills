# Motion principles

Philosophy first, implementation second: decide what the motion should make the viewer **feel**, then pick its personality, timing, easing, and choreography as tool-neutral values (ms, curves, counts), and only then translate them into a renderer. All numbers here are **craft** starting points, tuned for short-form video.

## 1. Intent → personality
Pick one personality per video, from the reference's energy:

| Personality | Caption entrance | Overshoot | Feel |
|---|---|---|---|
| Calm | 250–400 ms fade or slide | 0% | vlog, aesthetic, reflective |
| Punchy | 80–150 ms pop | 5–10% | tips, reveals, fast talking |
| Playful | 150–250 ms bounce | 15–20% | comedy, pets, food |
| Premium | 300–500 ms fade | 0% | product, travel, luxury |

## 2. Timing
- Exits run at 65–75% of the entrance duration.
- Captions stay on screen at least as long as they take to read: about 17 characters per second at most (common subtitle guideline).
- Transitions: hard cut by default. A whip or zoom (150–300 ms) only on a beat boundary.
- Convert to frames at the project fps: `round(ms × fps ÷ 1000)`.

## 3. Easing
- **Entrances:** ease-out.
- **Exits:** ease-in.
- **Movement on screen:** ease-in-out.
- **Loops:** sine.

All spatial movement is eased.

## 4. Choreography
- **Attention budget:** one hero motion at a time, at most two elements moving.
- **Stagger:** word-by-word captions stagger 40–80 ms, and the whole stagger finishes inside 500 ms.
- **Layers:** the hero at full amplitude; supporting elements at 30–50% amplitude, 50–100 ms later; ambient motion at 10–20%.

## 5. Captions on a 9:16 frame
- **Safe zone:** keep text clear of the top ~10%, the bottom ~20%, and the right ~15%, where TikTok's interface sits.
- **Lines:** at most 6 words per line, at most 2 lines.
- **Readability:** a stroke, shadow, or box behind the text keeps it readable on any footage.

## 6. Colour
Express the grade as ffmpeg filter values (`eq`, `colorbalance`, `curves`) or as a `.cube` LUT, matched to the brief's sampled hex values.

## 7. Translate
- **HyperFrames** (GSAP): ease names such as `power2.out` and `sine.inOut`; durations in seconds.
- **Remotion:** springs. Calm ≈ stiffness 100–150 / damping 20–25; punchy ≈ 250–350 / 18–24; playful ≈ 150–250 / 10–15.
- **ffmpeg:** fades with `fade` and `afade`; grade with filters.
