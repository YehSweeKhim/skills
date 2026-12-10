---
name: write-commit
description: Commit changes with Conventional Commits messages, or reword existing ones. Use when the user asks to commit, write a commit message, or split, squash, or reword commits.
---

# Write a commit

Commit messages follow Conventional Commits, kept simple. A convention the repo documents (`CLAUDE.md`, `CONTRIBUTING.md`, commitlint config) wins over this one.

## Format

`type(scope): description`

- **Type:** `feat` (new capability), `fix` (bug), `docs`, `refactor` (same behaviour), `perf`, `test`, `build`, `ci`, `chore` (upkeep).
- **Scope:** the part of the codebase changed, such as a package or module (`auth`, `api`). Leave it out when the change spans several or none stands out.
- **Description:** a command in lowercase with no period ("add search filter"), about 50 characters, saying what changed in plain words.
- One line is the default. Add a body only when the reason would surprise a reader.
- A breaking change takes `!` before the colon.

## Steps

1. **Read the changes:** `git status` and the full diff. **Done when** you can say what each changed file is for, and any file that looks like it holds secrets is raised with the user.
2. **Group** them into one commit per concern, so each has a single type and scope. **Done when** every changed file belongs to a group or is deliberately left out.
3. **Commit** each group in the format above. **Done when** `git log` shows the new commits and you have listed them to the user.

Committing stays local: push when the user asks.

## Rewording or squashing

Safe for commits that haven't been pushed. For pushed ones, warn that others' clones will fall out of sync, and get a yes before `git push --force-with-lease`.
