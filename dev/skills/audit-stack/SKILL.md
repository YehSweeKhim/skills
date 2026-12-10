---
name: audit-stack
description: Audit the libraries and tools a plan already uses, then find well-known ones worth adding for its features and stack, and write the approved choices into the spec. Use before breaking a plan into tickets.
disable-model-invocation: true
---

# Stack audit

The stack is already decided. This audit checks what the plan and stack already use, then finds well-known libraries, tools, and agent skills worth adding for the planned features. Run it before tickets are written, while adding one still costs a sentence instead of a refactor.

**Input:** the path to the spec or plan (a design doc, epic list, or similar). When the user gives none, ask for it.

**Quality bar: leverage.** A candidate earns its place when it retires custom code the plan would otherwise need, adds polish that is hard to build by hand, closes a gap in performance, security, or reliability, or prevents a licence or production trap. Use what the stack already ships before adding a dependency, and state each candidate's payoff next to its licence and size cost.

## Labels

Each candidate gets exactly one:
- **Trap:** a licence hazard (copyleft, a paid tier), an unmaintained or vulnerable package, an incompatibility with the stack, or a UX or performance anti-pattern in the plan. Blocks sign-off.
- **Core gap:** an established library that replaces fragile custom code for a planned feature.
- **Built-in:** a capability the stack already ships that the plan doesn't use yet.
- **Hardening:** a well-known tool or library, chosen for this app's features and stack, that improves its performance, security, accessibility, reliability, or observability.
- **Polish:** an optional UX, motion, power-user, or scale library.
- **Agent skill:** a trusted skills.sh skill that teaches coding agents the stack's idioms or its performance, UX, and security practices.

## Steps

1. **Research.** Dispatch a fresh subagent, the **Stack Auditor**, so lookups stay out of this conversation. Its prompt names the plan files, the manifests (`package.json`, `pyproject.toml`, `go.mod`, and similar), the absolute path of [`references/rubric.md`](references/rubric.md), and the labels above. It returns a digest of at most 300 words and leaves the repo unchanged. **Done when** every non-trivial planned feature is mapped, every app-wide quality is checked, and every existing and candidate library's health, version fit, licence, and sharpest gotcha are verified against primary sources.
2. **Decide.** Present the candidates grouped by label. Each gives the feature or quality it serves, its licence, its payoff over building by hand, one gotcha, and a recommended choice (➡️) so "yes" accepts it. When two finalists need a quick trial before choosing, offer `/prototype`. **Done when** every candidate is accepted, changed, or skipped.
3. **Record.** Write the approved choices and their guardrails into the existing spec, such as its technology table. With no spec file, give the summary in chat unless the user asks for a file. Install approved agent skills on request. **Done when** every approved choice is in the spec and the repo holds no research files.
