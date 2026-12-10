<div align="center">

# Dev

### Audit your plan, tickets, and code, then improve them together.

Each audit ranks what it finds, then works through it with you, one item at a time.<br>It also writes READMEs and commit messages.

![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-D97757)
![MIT licence](https://img.shields.io/badge/licence-MIT-2ea44f)

[Skills](#skills) · [Requirements](#requirements) · [Quick start](#quick-start) · [What happens in an audit](#what-happens-in-an-audit)

</div>

## Key features

- **Reads your actual versions.** The audits check `package.json`, `pyproject.toml`, `go.mod`, and similar files, then look up the official docs for those exact versions. Every best-practice finding names the doc it comes from.
- **Finds what's worth adding before you build.** `audit-stack` checks what your plan and stack already use, then suggests well-known libraries and tools for each planned feature, including ones for performance, UX, and security, and flags traps such as copyleft licences, paid tiers, or libraries that don't fit your stack.
- **Backs findings with evidence.** The code audit runs your tests and build and includes the real output. Each serious finding points to a `file:line`, command output, or a reproduced failure; anything without evidence is marked optional.
- **Follows your conventions.** The code audit reads `CLAUDE.md`, `CONTRIBUTING.md`, and your decision records first. Where they disagree with general advice, yours win, and the finding says so.
- **Remembers why you skipped something.** When you skip a finding, the code audit offers to record your reason as a decision record, so the next audit doesn't raise it again.
- **Gives tickets concrete fixes.** For each gap, `audit-spec` proposes the exact contract, schema, or acceptance criterion to add, and only flags what the ticket itself introduces.
- **Keeps READMEs honest and readable.** `write-readme` checks each claim against the code, removes repeated points, and rewrites lines that sound machine-written.

## Skills

The audits run only when you type them, and follow the order you build in: `audit-stack` on a plan, `audit-spec` on a ticket, then `audit-codebase` on the code. `write-readme` and `write-commit` also start when you ask Claude to write a README or commit your changes.

| Skill | Use it to |
|---|---|
| [`/dev:audit-stack`](./skills/audit-stack/SKILL.md) | Audit what your plan and stack already use, and find well-known libraries, tools, and agent skills worth adding for your features, with licence traps flagged |
| [`/dev:audit-spec`](./skills/audit-spec/SKILL.md) | Check a feature ticket **before** you build it: gaps in validation and security, slow data loading, version mismatches, missed edge cases, and acceptance criteria you can't test |
| [`/dev:audit-codebase`](./skills/audit-codebase/SKILL.md) | Check code against the **current official best practices for your stack**, plus correctness, readability, architecture, security, and performance |
| [`/dev:write-readme`](./skills/write-readme/SKILL.md) | Write, revise, or review a README |
| [`/dev:write-commit`](./skills/write-commit/SKILL.md) | Commit your changes with short, consistent [Conventional Commits](https://www.conventionalcommits.org) messages |

## Requirements

- [Claude Code](https://code.claude.com)
- [mattpocock-skills](https://github.com/mattpocock/skills), for the `/grilling`, `/tdd`, `/codebase-design`, and `/prototype` skills
- [Context7](https://context7.com), for up-to-date docs (without it, the audits read each library's official docs)
- [Node.js](https://nodejs.org), for searching [skills.sh](https://skills.sh) in `audit-stack`

## Quick start

1. Install the plugin and the two it depends on (once):
   ```
   /plugin marketplace add YehSweeKhim/skills
   /plugin install dev@swee-skills
   /plugin install mattpocock-skills@claude-plugins-official
   /plugin install context7@claude-plugins-official
   ```
2. Run an audit, write a README, or commit:
   ```
   /dev:audit-stack docs/plan.md
   /dev:audit-spec docs/tickets/add-search.md
   /dev:audit-codebase changes since main
   /dev:write-readme
   /dev:write-commit
   ```

## Updating

To get updates automatically, run `/plugin` in Claude Code, go to **Marketplaces**, select `swee-skills`, and turn on auto-update.

To update manually, run this in your terminal, then restart Claude Code:

```
claude plugin update dev@swee-skills
```

## What happens in an audit

1. A separate agent reads the plan, ticket, or code, keeping your main conversation short.
2. You get the findings ranked: recommendations in the chat for a plan, or an HTML report with a suggested fix for each finding in a ticket or code.
3. You go through them one at a time:
   - **Stack audit:** accept, change, or skip each recommendation. Approved choices are written into your plan, and approved agent skills are installed if you ask.
   - **Ticket audit:** apply, tweak, or skip. Changes are written into the ticket, which ends with testable acceptance criteria.
   - **Code audit:** fix, skip, or defer. You agree on each fix, then it's built test-first and committed.

## Feedback

[Start a discussion](https://github.com/YehSweeKhim/skills/discussions) for questions and ideas, or [open an issue](https://github.com/YehSweeKhim/skills/issues) if something breaks.

## Licence

MIT. See [LICENSE](LICENSE).
