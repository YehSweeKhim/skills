---
name: audit-codebase
description: Audit a codebase's health against the latest official best practices for its stack, then walk the ranked fixes with you one at a time.
disable-model-invocation: true
---

# Codebase audit

Audit recent changes or named modules on six axes: **Framework Alignment** (against the latest official best practices for the detected stack), **Correctness**, **Readability**, **Architecture**, **Security**, and **Performance**. Stack rules come from the project's manifests, its documented standards, and Context7 docs fetched at audit time. **The repo's documented standards and ADRs win** over the Context7 Baseline and generic heuristics.

**Quality bar:** a candidate earns its place when fixing it measurably improves code health. Every finding states its concrete cost (a number, a failure scenario, or a file count); unquantified opinions are **Optional** or **Nit**.

**Vocabulary:** the `/codebase-design` terms (module, interface, depth, seam, adapter, locality, leverage, deletion test), and `GLOSSARY.md` terms for the domain.

## Severity

Every finding carries exactly one label:
- **Critical:** security hole, data loss, or broken behaviour in production. Blocks everything else.
- **Required:** must change before the area is healthy.
- **Optional:** worthwhile; the author's call.
- **Nit:** style or naming polish.
- **FYI:** context worth knowing; no action expected.

## Steps

1. **Audit.** Dispatch a fresh subagent, the **Codebase Auditor**, so scans, doc queries, and test runs stay out of this conversation. Its prompt names: the scope (diff base or modules); the absolute paths of [`references/review-checklist.md`](references/review-checklist.md) (follow Steps A–E) and [`references/report.md`](references/report.md) (write the report); and the severity labels above. It returns at most 200 words: the detected stack with installed versions, finding counts per severity and axis, each candidate's title and files, and the report path. **Done when** the report exists and passes these checks:
   - test and build output is attached, including the fresh-copy run;
   - every safeguard has a verdict;
   - every Framework Alignment verdict cites a Baseline rule and its source;
   - every Critical and Required finding carries evidence;
   - each candidate is one change, and a finding that contradicts a repo standard or ADR says so;
   - every Critical, Required, and Optional candidate answers all six **In plain words** questions with its technical terms defined, and has a fitting illustration per `report.md`;
   - every Critical and Required candidate also has a **How it breaks** walk.
2. **Present.** Open the report (`open` on macOS, `xdg-open` on Linux, `start` on Windows) and give the user its absolute path. **Done when** the user has the report.
3. **Walk through.** One candidate per round, in rank order, starting with the Top Recommendation: give its title, severity and axis, then its six **In plain words** answers per `report.md` (re-draw the candidate's diagram inline as Mermaid when it helps), then ask "Fix it now, skip, defer, or pick another?"
   - **Fix:** follow [`references/fix-flow.md`](references/fix-flow.md), then mark it `Fixed` with the commit SHA.
   - **Skip:** mark it `Skipped` with the user's reason. When a future audit would need that reason, offer to record it as an ADR.
   - **Defer:** mark it `Deferred` with what it waits on.
   - **Pick another:** jump to it; skipped-over candidates stay `Open`.

   Update the candidate's status in the report after each round. **Done when** every candidate is `Fixed`, `Skipped`, or `Deferred`, or the user stops; then summarise each group, with SHAs, reasons, and any ADRs written.
