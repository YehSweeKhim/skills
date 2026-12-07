<div align="center">

# Dev

### Find what's wrong with your code or ticket, then fix it together.

Each audit gives you a visual report, then works through it with you, one problem at a time.<br>It also writes and reviews READMEs.

![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-D97757)
![MIT licence](https://img.shields.io/badge/licence-MIT-2ea44f)

[Skills](#skills) · [Requirements](#requirements) · [Quick start](#quick-start) · [What happens in an audit](#what-happens-in-an-audit)

</div>

## Key features

- **Reads your actual versions.** The audits check `package.json`, `pyproject.toml`, `go.mod`, and similar files, then looks up the official docs for those exact versions. Every best-practice finding names the doc it comes from.
- **Backs findings with evidence.** The code audit runs your tests and build and includes the real output. Each serious finding points to a `file:line`, command output, or a reproduced failure; anything without evidence is marked optional.
- **Follows your conventions.** The code audit reads `CLAUDE.md`, `CONTRIBUTING.md`, and your decision records first. Where they disagree with general advice, yours win, and the finding says so.
- **Remembers why you skipped something.** When you skip a finding, the code audit offers to record your reason as a decision record, so the next audit doesn't raise it again.
- **Gives tickets concrete fixes.** For each gap, `audit-spec` proposes the exact contract, schema, or acceptance criterion to add, and only flags what the ticket itself introduces.
- **Keeps READMEs honest and readable.** `write-readme` checks each claim against the code, removes repeated points, and rewrites lines that sound machine-written.

## Skills

The audits run only when you type them. `write-readme` also starts when you ask Claude to write or review a README.

| Skill | Use it to |
|---|---|
| [`/dev:audit-codebase`](./skills/audit-codebase/SKILL.md) | Check code against the **current official best practices for your stack**, plus correctness, readability, architecture, security, and performance |
| [`/dev:audit-spec`](./skills/audit-spec/SKILL.md) | Check a feature ticket **before** you build it: gaps in validation and security, slow data loading, version mismatches, missed edge cases, and acceptance criteria you can't test |
| [`/dev:write-readme`](./skills/write-readme/SKILL.md) | Write, revise, or review a README |

## Requirements

- [Claude Code](https://code.claude.com)
- [mattpocock-skills](https://github.com/mattpocock/skills), for the `/grilling`, `/tdd`, and `/codebase-design` skills
- [Context7](https://context7.com), for up-to-date docs (without it, the audits read each library's official docs)

## Quick start

1. Install the plugin and the two it depends on (once):
   ```
   /plugin marketplace add YehSweeKhim/skills
   /plugin install dev@swee-skills
   /plugin install mattpocock-skills@claude-plugins-official
   /plugin install context7@claude-plugins-official
   ```
2. Run an audit, or write a README:
   ```
   /dev:audit-codebase changes since main
   /dev:audit-spec docs/tickets/add-search.md
   /dev:write-readme
   ```

## What happens in an audit

1. A separate agent reads the code or ticket, keeping your main conversation short.
2. You get an HTML report with the findings ranked by severity, each with a suggested fix.
3. You go through them one at a time:
   - **Code audit:** fix, skip, or defer. You agree on each fix, then it's built test-first and committed.
   - **Ticket audit:** apply, tweak, or skip. Changes are written into the ticket, which ends with testable acceptance criteria.

## Feedback

[Start a discussion](https://github.com/YehSweeKhim/skills/discussions) for questions and ideas, or [open an issue](https://github.com/YehSweeKhim/skills/issues) if something breaks.

## Licence

MIT. See [LICENSE](LICENSE).
