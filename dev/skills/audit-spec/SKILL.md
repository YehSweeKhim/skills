---
name: audit-spec
description: Stress-test a feature spec or ticket before implementation (security, validation, performance, version fit, edge cases, testability), then harden it with you one candidate at a time.
disable-model-invocation: true
---

# Spec audit

Audit a ticket **before** code is written, so gaps are fixed in a paragraph instead of a refactor. Findings cover only what this ticket introduces: the repo's existing infrastructure and conventions are the baseline it builds on.

**Input:** the path to the ticket or spec file. When the user gives none, ask for it.

## Steps

1. **Audit.** Dispatch a fresh subagent, the **Spec Auditor**, so file reading and doc queries stay out of this conversation. Its prompt names the ticket path and the absolute paths of [`references/vectors.md`](references/vectors.md) (what to check) and [`references/report.md`](references/report.md) (how to report). The auditor:
   - detects the stack and installed versions from the manifests (`package.json`, `pyproject.toml`, `go.mod`, and similar);
   - reads what already exists that the ticket builds on: schema or migrations, auth helpers, the data-access layer, `GLOSSARY.md`;
   - queries Context7 (or official docs) for the libraries the ticket touches, preferring the installed major version;
   - loads [`references/example-nextjs-supabase.md`](references/example-nextjs-supabase.md) when the stack is Next.js or Supabase;
   - writes the report and returns at most 200 words: finding counts by vector, the main gaps, and the report path.

   **Done when** the report exists and every candidate carries a proposed contract, schema, or acceptance criterion.
2. **Present.** Open the report (`open` on macOS, `xdg-open` on Linux, `start` on Windows), give its absolute path, and list the candidates. **Done when** the user has the report.
3. **Harden.** One candidate per round, in rank order: its problem, the proposed contract or schema, and the reason, with a recommended default (➡️) so "yes" accepts it. Apply each approved change to the ticket file before moving on. **Done when** every candidate is applied, tweaked, or skipped, and the ticket ends with testable acceptance criteria, marked ready for implementation.
