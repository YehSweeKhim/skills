<div align="center">

# Skills

### A growing collection of Claude Code plugins, built for problems I've run into and ideas I wanted to try.

![Claude Code plugins](https://img.shields.io/badge/Claude_Code-plugins-D97757)
![MIT licence](https://img.shields.io/badge/licence-MIT-2ea44f)

</div>

## Plugins

| Plugin | For | What it does |
|---|---|---|
| **[Creator](./content-creation/README.md)** | Creators | Recreate any TikTok style with your own photos and words, as photo carousels or videos. |
| **[Dev](./dev/README.md)** | Developers | Audit your plan, tickets, and code, then improve them together. Also writes READMEs and commit messages. |

## Install

Run these inside Claude Code. Add this repo once, then install the plugins you want:

```
/plugin marketplace add YehSweeKhim/skills
/plugin install creator@swee-skills
/plugin install dev@swee-skills
```

Each plugin's README explains how to use it.

## Updating

To get updates automatically, run `/plugin` in Claude Code, go to **Marketplaces**, select `swee-skills`, and turn on auto-update.

To update manually, run the line for each plugin you installed in your terminal, then restart Claude Code:

```
claude plugin update creator@swee-skills
claude plugin update dev@swee-skills
```

## Feedback and bugs

- **Questions, ideas, or something you made:** [start a discussion](https://github.com/YehSweeKhim/skills/discussions).
- **Something broke:** [open an issue](https://github.com/YehSweeKhim/skills/issues) with what you asked for, what happened instead, and the plugin version (shown by `claude plugin list`).

## Licence

MIT. Each plugin folder has its own LICENSE file.
