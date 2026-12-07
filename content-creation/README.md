<div align="center">

# Creator

### Recreate any TikTok style with your own photos and words.

Reference post + your photos or clips → a finished carousel or video in that style, in your words.<br>It makes and edits both **photo carousels** and **videos**.

![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-D97757)
![macOS](https://img.shields.io/badge/runs_on-macOS-555)
![MIT licence](https://img.shields.io/badge/licence-MIT-2ea44f)

[Quick start](#quick-start) · [How it works](#how-a-post-comes-together) · [Skills](#skills) · [FAQ](#faq)

</div>

The reference can be your own post, a CapCut edit, or any format you've seen work.

It only uses your own photos and clips, and writes its own text.

## Quick start

1. Install (once):
   ```
   /plugin marketplace add YehSweeKhim/skills
   /plugin install creator@swee-skills
   ```
2. Start a post:
   ```
   /creator:create-post
   ```
3. Attach your photos or clips and a reference: a TikTok link, video, screenshots, or a saved look.
4. Answer a few questions. The first time, it also learns your writing from a few of your captions.
5. A full post takes some time. It studies the reference and your media before making anything, and asks you to approve the look and the text. For a faster run, choose **quick** when it asks how thorough the review should be.

## How a post comes together

1. **Studies the reference:** hook, pacing, text, colours, and sound.
2. **Picks your best shots** by sharpness and lighting (and steadiness, for clips).
3. **Offers 2–3 looks:** close to the original, suited to your photos, or more polished.
4. **Makes the full post** in the look you pick.
5. **Reviews it as a viewer would:** identifies where people might scroll past, and fixes it.
6. **Gives you a posting guide:** caption, hashtags, cover, what kind of sound to add, and what to check in your stats.
7. **Saves the look**, if you want, so your next post can reuse it.

**Changing a post later:** ask Claude, even in a new session, e.g. "make the slide 3 headline smaller". You'll see a preview before anything changes, and your saved preferences are applied.

**Single steps:** you can also ask for one part without making a full post, e.g. "write 5 hooks for my café video".

## Skills

### Orchestrators

Each one runs a whole job, calling the supporting skills below as it goes.

| Skill | What it does | How to start it |
|---|---|---|
| [create-post](./skills/create-post/SKILL.md) | Makes a post from a reference and your media, from the first look to the posting guide | Type `/creator:create-post` |
| [edit-post](./skills/edit-post/SKILL.md) | Edits finished carousels and videos, with previews first and your saved preferences applied | Ask Claude to change a post |

### Supporting skills

Each handles one step and can also be used on its own: describe what you need, or type its command, e.g. `/creator:design-carousel`.

| Skill | What it does |
|---|---|
| [analyze-reference](./skills/analyze-reference/SKILL.md) | Works out why a post works |
| [pick-best-media](./skills/pick-best-media/SKILL.md) | Rates your clips and photos |
| [design-carousel](./skills/design-carousel/SKILL.md) | Slide text, design, and images |
| [plan-video](./skills/plan-video/SKILL.md) | Hooks, script, and video looks |
| [render-video](./skills/render-video/SKILL.md) | Edits, captions, and exports the video |
| [fonts-and-effects](./skills/fonts-and-effects/SKILL.md) | Free fonts, text effects, and animations |
| [review-as-viewer](./skills/review-as-viewer/SKILL.md) | Finds where viewers would scroll past |
| [creator-profile](./skills/creator-profile/SKILL.md) | Your writing style, plus an optional copy of your speaking voice |
| [audience-psychology](./skills/audience-psychology/SKILL.md) | Research on attention and writing that the other skills use |

## FAQ

<details>
<summary><b>What about music?</b></summary>

Add a trending sound in TikTok when you post. The posting guide suggests what kind of sound fits, and if the video is cut to a beat, where the song should start.

</details>

<details>
<summary><b>Where do my files go?</b></summary>

- Posts and saved looks: `~/Documents/TikTok/`
- Your profile: `~/.content-creator/`

To use another folder, tell Claude, e.g. "save my posts in ~/Movies/TikTok". If iCloud syncs your Documents folder, pick a folder outside it so videos don't fill your iCloud storage.

</details>

<details>
<summary><b>How do I get the post onto my phone?</b></summary>

When you approve a post, you receive a private link in the chat. Open it on your phone and press and hold a slide to save it. If the Claude app doesn't offer this, open the link in a browser. The link requires Claude Code to be signed in with a Claude account.

It can also send posts to:

- **Photos:** an album that syncs to your iPhone via iCloud Photos
- **A synced folder:** Google Drive, OneDrive, or Dropbox. On Android, back it up to Google Photos.

It asks which you prefer the first time.

</details>

<details>
<summary><b>Does it cost anything extra?</b></summary>

No. It runs on your existing Claude plan, and every font it uses is free for commercial use.

</details>

<details>
<summary><b>Can it do voiceovers?</b></summary>

Yes. Optionally, it can clone your voice for voiceovers, free of charge, on Apple Silicon Macs.

</details>

## Requirements

| You need | Notes |
|---|---|
| [Claude Code](https://code.claude.com) | In the terminal, or the Code tab of the Claude desktop app |
| A Mac | Tested on Apple Silicon |
| [Homebrew](https://brew.sh) and Google Chrome | For installing tools and rendering slides |
| ffmpeg, yt-dlp, Python, Node, HyperFrames | Offered for install the first time they're needed |

## Help shape what's next

I'm considering a phone app, where you upload your photos and a TikTok and get a finished post back with no setup. If you'd use it, or have feedback, [start a discussion](https://github.com/YehSweeKhim/skills/discussions).

## Licence

MIT. See [LICENSE](LICENSE).
