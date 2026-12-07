<div align="center">

# Dev

### Find what's wrong with your code or ticket, then fix it together.

Each audit gives you a visual report, then works through it with you, one problem at a time.

![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-D97757)
![MIT licence](https://img.shields.io/badge/licence-MIT-2ea44f)

[Skills](#skills) · [Quick start](#quick-start) · [What happens](#what-happens) · [Requirements](#requirements)

</div>

## Why it's different

- **Up-to-date docs:** it checks the official docs for the library versions you have installed, rather than relying on the model's memory.
- **Your rules come first:** your `CLAUDE.md`, `CONTRIBUTING.md`, and decision records override generic advice.
- **Evidence for serious findings:** each one shows its proof, and matters of taste are marked optional.
- **Help with the fixes:** for code, each fix is agreed with you, built test-first, and committed. For tickets, fixes are written into the ticket.

## Skills

Both run only when you type them.

| Skill | Use it to |
|---|---|
| [`/dev:audit-codebase`](./skills/audit-codebase/SKILL.md) | Check code against the **current official best practices for your stack**, plus correctness, readability, architecture, security, and performance |
| [`/dev:audit-spec`](./skills/audit-spec/SKILL.md) | Check a feature ticket **before** you build it: gaps in validation and security, slow data loading, version mismatches, missed edge cases, and acceptance criteria you can't test |

## Quick start

1. Install this plugin and the two it depends on (once):
   ```
   /plugin marketplace add YehSweeKhim/skills
   /plugin install dev@swee-skills
   /plugin install mattpocock-skills@claude-plugins-official
   /plugin install context7@claude-plugins-official
   ```
2. Run an audit:
   ```
   /dev:audit-codebase changes since main
   /dev:audit-spec docs/tickets/add-search.md
   ```

## What happens

1. A separate agent reads the code or ticket, keeping your main conversation short.
2. It checks current docs for your exact library versions (via Context7).
3. You get an HTML report: problems ranked by severity, each with evidence and a suggested fix.
4. You go through them one at a time:
   - **Code audit:** fix, skip, or defer. You agree on each fix, then it's built test-first and committed.
   - **Ticket audit:** apply, tweak, or skip. Changes are written into the ticket, which ends with testable acceptance criteria.

## Requirements

- [Claude Code](https://code.claude.com)
- [mattpocock-skills](https://github.com/mattpocock/skills), for the `/grilling`, `/tdd`, and `/codebase-design` skills
- [Context7](https://context7.com), for up-to-date docs (without it, the audits read each library's official docs)

## Feedback

[Start a discussion](https://github.com/YehSweeKhim/skills/discussions).

## Licence

MIT. See [LICENSE](LICENSE).
