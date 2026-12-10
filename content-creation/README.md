<div align="center">

# Creator

### Recreate any TikTok style with your own photos and words.

Reference post + your photos or clips → a finished **photo carousel** or **video** in that style,<br>which you can keep editing afterwards.

![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-D97757)
![Mac and Windows](https://img.shields.io/badge/runs_on-Mac_%7C_Windows-555)
![MIT licence](https://img.shields.io/badge/licence-MIT-2ea44f)

[Requirements](#requirements) · [Quick start](#quick-start) · [How it works](#how-a-post-comes-together) · [Skills](#skills) · [FAQ](#faq)

</div>

The reference can be your own post, a CapCut edit, or any format you've seen work. Claude only uses your own photos and clips, and writes all the text fresh.

## Requirements

- [Claude Code](https://code.claude.com), in the terminal or the Claude desktop app
- [Homebrew](https://brew.sh), on a Mac only, for installing tools

Claude installs any other tools it needs, like ffmpeg, the first time they're needed, after asking you.

## Quick start

1. Install the plugin (once):
   ```
   /plugin marketplace add YehSweeKhim/skills
   /plugin install creator@swee-skills
   ```
2. Start a post:
   ```
   /creator:create-post
   ```
3. Attach your photos or clips, plus a reference: a TikTok link, a video, screenshots, or a saved look.
4. Answer a few questions. The first time, it also learns your writing style from a few of your captions.
5. Approve the look and the text when asked. A full post takes a while, so if you're short on time, choose **quick** when it asks how thorough the review should be.

## Updating

To get updates automatically, run `/plugin` in Claude Code, go to **Marketplaces**, select `swee-skills`, and turn on auto-update.

To update manually, run this in your terminal, then restart Claude Code:

```
claude plugin update creator@swee-skills
```

## How a post comes together

Once you start a post, Claude works through these steps:

1. **Studies the reference** (`analyze-reference`): hook, pacing, text, colours, and sound.
2. **Picks your best shots** (`pick-best-media`): measures sharpness and lighting, plus steadiness for clips.
3. **Offers 2–3 looks** (`design-carousel` or `plan-video`, with `fonts-and-effects`): close to the original, suited to your photos, or more polished.
4. **Makes the full post** (`design-carousel` or `render-video`): every slide, or the whole video, in the look you chose.
5. **Reviews it as a viewer would** (`review-as-viewer`): finds where people might scroll past, and fixes it.
6. **Writes a posting guide** (`create-post`): caption, hashtags, cover, what kind of sound to add, and what to check in your stats.
7. **Saves the look** (`create-post`): if you'd like, so your next post can start from it.

**Changing a post later:** ask Claude, even in a new session, e.g. "make the slide 3 headline smaller". You'll see a preview before anything changes, and your saved preferences are applied.

## Skills

### Orchestrators

Each one runs a whole job, calling the supporting skills below as it goes.

| Skill | What it does | How to start it |
|---|---|---|
| [create-post](./skills/create-post/SKILL.md) | Runs the full process above, from reference to posting guide | Type `/creator:create-post` |
| [edit-post](./skills/edit-post/SKILL.md) | Edits finished carousels and videos | Ask Claude to change a post |

### Supporting skills

Each handles one step, and you can also use any of them on its own. Describe what you need, like "write 5 hooks for my café video", or type the skill's command, like `/creator:plan-video`.

| Skill | What it does |
|---|---|
| [analyze-reference](./skills/analyze-reference/SKILL.md) | Works out why a post works |
| [pick-best-media](./skills/pick-best-media/SKILL.md) | Rates your clips and photos, and picks the best |
| [design-carousel](./skills/design-carousel/SKILL.md) | Writes, designs, and renders carousel slides |
| [plan-video](./skills/plan-video/SKILL.md) | Writes hooks and scripts, and plans the video's look |
| [render-video](./skills/render-video/SKILL.md) | Cuts, captions, and exports the video |
| [fonts-and-effects](./skills/fonts-and-effects/SKILL.md) | Picks free fonts, text effects, and animations |
| [review-as-viewer](./skills/review-as-viewer/SKILL.md) | Finds where viewers would scroll past |
| [creator-profile](./skills/creator-profile/SKILL.md) | Learns your writing style, and can clone your voice |
| [audience-psychology](./skills/audience-psychology/SKILL.md) | Provides the research on attention and writing that the other skills use |

## FAQ

<details>
<summary><b>What about music?</b></summary>

Add a trending sound in TikTok when you post. The posting guide suggests what kind of sound fits, and if the video is cut to a beat, where the song should start.

</details>

<details>
<summary><b>Where do my files go?</b></summary>

- Posts and saved looks: `~/Documents/TikTok/`
- Your profile: `~/.content-creator/`

On Windows, `~` means your user folder, e.g. `C:\Users\you`.

To use another folder, tell Claude, e.g. "save my posts in ~/Videos/TikTok". If iCloud or OneDrive syncs your Documents folder, pick a folder outside it so videos don't fill your cloud storage.

</details>

<details>
<summary><b>How do I get the post onto my phone?</b></summary>

When you approve a post, you receive a private link in the chat (this needs Claude Code signed in with a Claude account). Open it on your phone and press and hold a slide to save it. If the Claude app doesn't offer that, open the link in a browser instead.

It can also send posts to:

- **The Photos app (Mac only):** an album that syncs to your iPhone via iCloud Photos
- **A synced folder (Mac or Windows):** Google Drive, OneDrive, or Dropbox, which your phone's app can open. On Android, you can back the folder up to Google Photos so posts appear in your gallery.

It asks which you prefer the first time.

</details>

<details>
<summary><b>Does it cost anything extra?</b></summary>

No. It runs on your existing Claude plan, and every font it uses is free for commercial use.

</details>

<details>
<summary><b>Can it do voiceovers?</b></summary>

Yes, on Macs with Apple Silicon (M1 or later): it can clone your voice for voiceovers, for free. On other computers, you can record the voiceover yourself.

</details>

## Feedback

[Start a discussion](https://github.com/YehSweeKhim/skills/discussions) for questions, ideas, or to share what you made, or [open an issue](https://github.com/YehSweeKhim/skills/issues) if something breaks.

I'm also considering a phone app, where you upload your photos and a TikTok and get a finished post back with no setup. If you'd use it, say so in a discussion.

## Licence

MIT. See [LICENSE](LICENSE).
