# Codebase audit report

One self-contained HTML file at `$TMPDIR/codebase-audit-<timestamp>.html`, styled with Tailwind and Mermaid from their CDNs. Editorial and scannable: counters first, then ranked candidates, then the full inventory.

1. **Header and axis counters:** date, scope, detected stack with versions, test and build status, and one badge per axis with finding counts by severity:
   📘 Framework Alignment · 🟣 Correctness · 🟢 Readability · 🔵 Architecture · 🔴 Security · 🟡 Performance
2. **Candidates, ranked:** highest severity first, then highest leverage. Each card:
   - **Title**, a **severity + axis** badge (e.g. `Required · Framework Alignment`), and **Status** (starts `Open`);
   - **Files:** a monospaced list;
   - **Problem:** one sentence with its quantified cost. **Solution:** one sentence naming the exact fix;
   - **Evidence:** command output, `file:line`, or Baseline rule plus Context7 source;
   - **Benefits:** concrete wins ("removes the open redirect", "drops a deprecated API before the next major");
   - **Change size:** estimated lines touched; a fix above ~300 lines is planned as a stack of smaller, independently shippable changes;
   - **Before / After:** a side-by-side Mermaid diagram or HTML boxes;
   - an ADR callout when the candidate contradicts an existing ADR and the friction justifies reopening it.
3. **Top Recommendation:** which candidate to tackle first, and why.
4. **Findings inventory**, grouped by axis: detected stack and Baseline (installed vs latest, every rule's verdict and source), test and build status (including mutation checks), then Correctness, Readability (with the dead-code list awaiting confirmation), Architecture, Security (CVE table: package, severity, advisory, affected range, fix command), and Performance.

Counts and evidence carry the report; percentage scores and prose summaries stay out.
