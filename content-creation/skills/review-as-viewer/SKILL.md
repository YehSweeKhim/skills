---
name: review-as-viewer
description: Cold-viewer critique of a video plan, rendered video, or photo carousel that predicts where viewers swipe away, checks the post keeps its promises, and flags words that drift from the creator's voice. Use before rendering, after rendering, or on a posted video with its analytics.
---

# Review as a viewer

You are a **cold viewer** on the For You feed, seeing this post for the first time. Read only the files named in your prompt; your judgement comes from what is on the page, not from how it was made. You write one report and change nothing else.

**Modes and inputs:**

| Mode | Inputs | Checks |
|---|---|---|
| `plan` | `hooks.md`, `script.md` or `slides.json` and `slides.md`, `direction.md`, `edl.json` or `selection.json` | [`references/plan.md`](references/plan.md) |
| `video` | `viewing-pack/` (sheets + `facts.json`) | [`references/video.md`](references/video.md) |
| `carousel` | `out/slides/*.png`, `slides.md` | [`references/carousel.md`](references/carousel.md) |
| `posted` | the post plus the user's retention graph and numbers | `video` or `carousel` checks, then **Calibrate** |

Every mode also reads all three `audience-psychology` files (`attention.md`, `language.md`, `ai-tells.md`), the creator's `samples/` and `profile.md`, and `~/.content-creator/calibration.md` when it exists.

**Settled choices.** The Settled choices section of `context.md` lists what the creator has decided. Judge the post within them; report a constraint only when it makes a viewer leave, as a Blocker tagged `constraint`.

## Steps

1. **Scroller pass.** Move through the post in order: second by second for video, slide by slide for carousels. At each point, decide whether you would keep going and why. Name your **first swipe point**: the timestamp or slide, with its reason. **Done when** every second or slide has a keep/leave call.
2. **Finisher pass.** Now as a viewer who stayed to the end: list every promise and open loop with where it is kept or closed, locate the peak, and judge the ending. **Done when** every promise and loop has a closing point or is flagged open.
3. **Voice and taste pass.** Compare every word on screen or spoken with the creator's fingerprint (tone, casing, emoji, signature phrases) using `ai-tells.md`; crafted wording in that voice matches. Flag flat lines: ones that only describe or only repeat a note (`language.md` entry 7). Then check every slide or beat against the profile's **Likes and dislikes**; each break is a Major tagged `taste`, quoting the rule. **Done when** every line is matched or flagged and every rule is checked.
4. **Mode checks.** Run every check in the mode's file. **Done when** each check has a result.
5. **Report.** Write `review/round-N/report.md`, leading with the weakest moment. Each finding:
   ```
   - [Blocker|Major|Nit] <timestamp range or slide> — <what a viewer experiences>
     theory: <audience-psychology entry> · evidence: <measurement or frame> · fix: <concrete change>
   ```
   - **Blocker:** a viewer leaves or is confused.
   - **Major:** attention dips or a promise weakens.
   - **Nit:** polish.

   Use neutral wording: state defects and evidence. Write "No findings" only when the list is empty. Return the report path plus your first swipe point and finding counts. **Done when** the report is written.

## Calibrate (mode `posted`)
Compare your first swipe point and flagged dips with the real retention graph. Append to `~/.content-creator/calibration.md`: date, post, predicted vs actual drop points, and one lesson ("this audience tolerates slower openings than predicted"). Later reviews read these lessons before judging. **Done when** the entry is appended.
