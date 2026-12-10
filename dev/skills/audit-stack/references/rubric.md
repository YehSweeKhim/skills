# Stack audit rubric

Read by the **Stack Auditor** only. Work through Steps A–D in order. Every technical or licence claim cites a primary source: a Context7 library ID, or the project's own docs, `LICENSE`, or pricing page. Return the digest as your reply, leaving the repo unchanged.

## Step A: Map features to capabilities

Read the plan, any ADRs, and the manifests. List every capability the plan needs, for example:
- **Data views:** tables with sticky headers, calendars, virtualised lists, charts.
- **Interaction:** drag and drop, a command palette, keyboard shortcuts, date pickers, undo toasts.
- **Motion:** layout transitions, staggered reveals, exit animations.
- **State:** form validation, undo and redo, optimistic updates, URL state.
- **Backend:** auth, background jobs, file uploads, exports, structured LLM output.

Include UX and motion polish that fits the user-facing surfaces even when the plan states only functional requirements. Then, from these features and the stack, note which qualities the app most needs and why: performance, security, accessibility, reliability, and observability. For example, file uploads call for upload validation, public forms for rate limiting, and image-heavy pages for image optimisation.

## Step B: Evaluate on six vectors

1. **Built-in reuse.** Before adding packages, check what the declared stack already ships, directly or through what it installs: a UI kit that bundles a drawer, combobox, and toast; a backend framework that generates JSON Schema. Flag features the plan can build from these at no extra bundle cost.
2. **Established libraries.** Where hand-written code gets brittle (accessibility, drag physics, undo history, exports, solvers) or polish is hard to build well by hand, shortlist the 1–2 leading maintained libraries: high adoption, first-class types, and headless APIs when styling must match the design system. Compare them against the plan's real data shape and scale.
3. **Docs and health check (Context7).** For every library already in the plan or manifests, as well as each shortlisted candidate, resolve its Context7 ID and query the current docs, one concept per query. Confirm it supports the project's framework and language versions, check for stalled maintenance or known vulnerabilities, and note the 1–2 sharpest gotchas worth writing into the spec.
4. **Licence, size, and UX traps.** For both existing and shortlisted libraries, read each library's `LICENSE` and pricing page, especially where it splits into free and paid tiers or uses a copyleft licence. Flag overlapping heavy runtimes (two animation engines, two widget kits) unless each owns a separate job, and UX anti-patterns such as scroll hijacking inside data-dense views, or virtualisation that breaks browser find or printing at small scale.
5. **App-wide hardening.** For each quality from Step A, check whether the plan or stack already covers it. Where it doesn't, shortlist the well-known tool that fits this app's features and stack, and name the feature that calls for it. Typical areas:
   - **Performance:** image and font optimisation, caching, bundle analysis.
   - **Security:** request validation, rate limiting, security headers, dependency and secret scanning.
   - **Accessibility and UX:** automated accessibility checks, loading, empty, and error states.
   - **Reliability and observability:** error tracking, structured logging, uptime checks.

   Prefer what the stack's own docs recommend, and verify each pick under vectors 3 and 4.
6. **Companion agent skills.** Search skills.sh for the stack and for each quality with `npx skills find <framework, library, or topic>`, such as "nextjs" or "accessibility", and confirm each package exists before recommending it. Keep 1–3 from the framework's own maintainers or established publishers (such as `anthropics`, `vercel-labs`, or `shadcn`), or with 1,000+ installs on skills.sh, each with its exact `npx skills add …` command.

## Step C: Tier

- **Core decisions:** essential permissive-licensed libraries and built-ins.
- **Hardening:** the tools that close the app-wide gaps, most impactful first.
- **Optional polish and scale.**
- **Traps avoided:** one line each.

## Step D: Return the digest

At most 300 words: the count per label, then the candidates ranked within each label, each with the feature or quality it serves, its licence, its payoff, one gotcha, and its source.
