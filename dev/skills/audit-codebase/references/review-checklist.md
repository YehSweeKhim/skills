# Codebase Auditor: Review Checklist

Read by the **Codebase Auditor** subagent only. Work through Steps A–E in order. The audit is complete when every Baseline rule and every safeguard has a verdict, the fresh-copy run is recorded, every axis has been applied to every file in scope, and every finding carries one severity label (Critical, Required, Optional, Nit, FYI) as defined in the skill's `SKILL.md`.

## Precedence

1. **Repo standards win.** Documented standards and ADRs (collected in Step A) override the Context7 Baseline and the smell list. Where the repo endorses something either would flag, suppress the finding.
2. **Skip what tooling enforces.** Lint, format, and type rules the project already runs in CI are not findings.
3. **Smells are judgement calls.** Label them "possible <smell>" with severity Optional or Nit, unless they cause a measurable problem.

---

## Step A: Detect the Stack and the Repo's Standards

- Define the scope: recent diff (`git log` / `git diff <base>`), or named modules.
- Read manifests and lockfiles (`package.json`, `pyproject.toml`, `requirements.txt`, `go.mod`, `Cargo.toml`, `Gemfile`, `composer.json`, etc.) and config files. List the **core libraries** with **installed versions**: framework, rendering/UI layer, data/database client, auth, styling, build tooling, test runner.
- Read the project's scripts (`package.json` scripts, `Makefile`, etc.) to find its real test, lint, and build commands. Use those throughout.
- Collect the **repo standards**: every file that documents how code should be written (`CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`, `CODING_STANDARDS.md`, `docs/adr/`, `GLOSSARY.md`, lint and formatter config). `CONTRIBUTING.md` and `CODING_STANDARDS.md` are always on the list when they exist.
- Look for **earlier audit reports** or records of their fixes. Re-check each fix as if it were new code: confirm it is present and does what it claims. A fix that fails is a new finding.

## Step B: Build the Best-Practice Baseline (Context7)

For each core library:
1. `resolve-library-id`, preferring docs that match the installed major version.
2. `query-docs` for the topics that apply: project structure, data fetching and caching, rendering and client/server boundaries, state management, auth and security, performance, error handling, testing, deprecated APIs and migration notes.
3. Query the **latest** version's docs too. Where installed and latest differ, note what changed and whether the code uses deprecated or superseded APIs.

Distil the results into a **Best-Practice Baseline**: concrete, checkable rules, each with library, applicable version, and Context7 source. Drop generic advice.

**Retirement dates:** for everything the project depends on outside its own code (libraries, runtimes, hosted services and their credential types, CI components, build images), check the vendor's docs for announced deprecations or end-of-support. Each one found is a finding that states the date and what stops working.

If Context7 is unavailable or has no entry, fall back to the library's official docs or changelog and mark those rules "(non-Context7 source)".

## Step C: Tests and Safeguards

Read tests before implementation; they reveal intended behavior.
- Which public behaviors in scope have no test? Which edge cases (empty, null, boundary, error paths) are untested?
- **Mutation check**: for each critical module, invert one condition and run the suite. If it stays green, record a **Required** Correctness finding. Revert the mutation immediately.
- Run the project's test and build commands and record the actual result.

### Fresh-copy run
Local runs can pass because of leftover files: generated code, caches, installed tools, environment variables. Copy only the version-controlled files (plus new files that are not ignored) into an empty temporary directory, install dependencies from the lockfile, and run the CI steps in CI's order (without CI, run install, checks, tests, build). A step that fails here and passes locally is a **Required** finding.

### Safeguards
Safeguards are what catches a mistake before it reaches users. Check each of these:
- CI that runs on every change;
- type checking, linting, and formatting;
- tests, and coverage that counts untested files;
- commit hooks;
- dependency update and vulnerability alerts;
- least-privilege access for CI;
- protective runtime settings, such as security headers and input limits.

Give each one a verdict: **Working**, **Broken**, **Missing**, or **Not applicable**. Mark each Broken or Missing one **needed now** (it protects code or users that exist today) or **add later** (name the feature that will first need it). Recommend a tool only when something present or already planned will use it.

**Prove it works.** A safeguard that is configured may still protect nothing. For each one you can exercise safely in the temporary copy, break the thing it protects (weaken a protective setting, introduce a type error, add an untested file) and confirm that something fails or reports it. If nothing does, it is **Broken**.

## Step D: Apply the Six Axes

### Axis 1: Framework Alignment
Give every Baseline rule a verdict:
- **Aligned**: the code follows it.
- **Deviation**: the code differs from the recommended pattern; state the cost.
- **Deprecated**: the code uses an API the docs mark deprecated, removed, or superseded.
- **Version gap**: the installed version is behind latest in a way that matters; note the upgrade path.
- **Not applicable**: the feature is not used.

Every Deviation, Deprecated, and Version-gap finding cites its rule and source.

### Axis 2: Correctness
- Does the code do what its name, types, and callers expect? Trace edge cases: empty collections, null/undefined, off-by-one, timezone/locale, concurrent calls.
- Error handling: failures surfaced, retried, or silently swallowed? Async failures handled?
- State: race conditions, stale closures, missing cleanup of subscriptions, timers, and listeners.

### Axis 3: Readability & Simplicity
- Names reveal intent; a reader understands each function without opening its callees. A name that resists an honest rewrite signals murky design.
- Control flow stays shallow: flag nesting deeper than three levels and long conditional chains.
- **Dead code**: list unused exports, unreachable branches, commented-out blocks, stale feature flags. Report them as candidates; deletion waits for the user's confirmation in the walkthrough.
- **Size signals**: files approaching ~1000 lines; functions doing several unrelated jobs.

### Axis 4: Architecture (Module Depth & SOLID)
- **SRP & Locality**: shallow modules mixing transport, caching, data access, and data mapping.
- **Open/Closed**: adding a new strategy/provider requires editing existing core functions.
- **DIP & Seam Discipline**: UI or controllers depend on concrete third-party SDK singletons rather than domain abstractions.
- **Dependency discipline**: each dependency earns its weight (replaceable by a few lines of local code? maintained? bundle/install cost?). Upgrades go one dependency per change, with changelog and lockfile diff reviewed.

**Structural remedies** to propose:
- Replace a repeated `if`/`switch` chain keyed on type with a lookup table or dispatcher.
- Collapse duplicated logic (within or across files) into one parameterised path.
- Delete pass-through wrappers (**the deletion test**: if removing it concentrates complexity cleanly, it was shallow).
- Pull a deep module out of a unit that mixes UI and data logic.

**Code smells** (Fowler, *Refactoring* ch. 3), each with its fix:
- **Feature Envy**: a function reaches into another module's data more than its own. → Move it onto the data it envies.
- **Data Clumps**: the same few fields or params keep travelling together. → Bundle them into one type.
- **Primitive Obsession**: a string or number stands in for a domain concept. → Give the concept its own small type.
- **Shotgun Surgery**: one logical change forces scattered edits across many files. → Gather what changes together into one module.
- **Speculative Generality**: abstractions, params, or hooks for needs nobody has. → Inline back until a real need shows.
- **Message Chains**: callers navigate `a.b().c().d()`. → Hide the walk behind one method on the first object.

### Axis 5: Security
- **Dependency CVEs**: run the ecosystem's audit tool (`npm audit --json`, `pnpm audit`, `pip-audit`, `cargo audit`, `govulncheck`, `bundle audit`, etc.).
- **Open Redirects & Header Reflection**: redirect parameters (`next`, `redirect_to`, `returnUrl`) and forwarded headers (`X-Forwarded-Host`) are validated.
- **Input & Output**: input validated at the trust boundary; untrusted data is escaped when rendered and passed to queries and shell commands as parameters.
- **Authorization**: every mutation is authorised on the server using the stack's recommended mechanism from the Baseline (e.g. row-level security, middleware, policy checks).
- **Privileged database code**: elevated-privilege functions or triggers are locked down per the database's guidance (e.g. explicit `search_path` on Postgres `SECURITY DEFINER`).
- **Secret Leakage**: server-only secrets stay on the server: out of client bundles, public env vars, logs, and the repo.

### Axis 6: Performance
- **Waterfalls**: independent async calls run sequentially instead of in parallel or as one query.
- **N+1 & unbounded work**: queries in loops; lists without pagination or limits.
- **Caching**: repeated reads with no cache, or caching that contradicts the Baseline.
- **Event Throttling & Abort**: live search, resize, and scroll handlers lack debounce/throttle or request cancellation.
- **Rendering & payload**: unnecessary re-renders, oversized client bundles, client work that belongs on the server.
- **Assets**: images without responsive sizing or lazy loading.

## Step E: Verify the Verification

Confirm each Critical and Required finding with evidence: command output, a `file:line` reference, a reproduced failure, or (for Framework Alignment) the cited doc passage. A finding without evidence drops to **Optional** or is removed.
