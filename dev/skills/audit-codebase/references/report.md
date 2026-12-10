# Codebase audit report

One self-contained HTML file at `$TMPDIR/codebase-audit-<timestamp>.html`, styled with Tailwind and Mermaid from their CDNs. Editorial and scannable: counters first, then ranked candidates, then the full inventory.

1. **Header and axis counters:** date, scope, detected stack with versions, test and build status, and one badge per axis with finding counts by severity:
   📘 Framework Alignment · 🟣 Correctness · 🟢 Readability · 🔵 Architecture · 🔴 Security · 🟡 Performance
2. **Candidates, ranked:** highest severity first, then highest leverage. Each card has these parts, in this order:
   - **Title**, a **severity + axis** badge (e.g. `Required · Framework Alignment`), and **Status** (starts `Open`);
   - **In plain words:** answers to six questions, each under its own label (see **Writing in plain words** below):
     - **What is wrong?** What the code does now, and what it should do instead.
     - **Why does it matter?** The consequence someone experiences: a user sees an error, a build fails, an attacker gets in. Include the measured cost, and say what that number means for them.
     - **Who is affected?** End users, developers, whoever runs the deployment, or nobody yet.
     - **When does it happen?** The action or event that triggers it, and what happens if it is never fixed, including what keeps working. Call a small or theoretical risk small.
     - **Where is it?** Each file and line, with a few words on what that file is for.
     - **How is it fixed?** The exact change (command or diff), what that change does, and how to confirm it worked.
   - **How it breaks** (Critical and Required only): a numbered walk through the failure with concrete values (the input, the call path, the resulting wrong state). Security: the attack steps. Performance: the cost per request or render. Architecture: every place a developer must change for one edit;
   - **Illustration:** at least one visual chosen by finding type (table below), with a one-line caption saying what to notice;
   - **Evidence:** command output, `file:line`, or Baseline rule plus Context7 source; include the offending excerpt (≤15 lines) with the problem lines highlighted and annotated;
   - **Change size:** estimated lines touched; a fix above ~300 lines is planned as a stack of smaller, independently shippable changes;
   - **Before / After:** the same scenario under current and fixed code, side by side, as a diagram, code diff, or HTML boxes;
   - an ADR callout when the candidate contradicts an existing ADR and the friction justifies reopening it.

   **Writing in plain words.** Write for a developer who has never used the tools involved, as if explaining it to them aloud.
   - Define each tool, file, and technical term the first time a card uses it. Readers jump straight to one card, so each card stands alone.
   - Give the background before the problem. When the problem is a choice between two things, say what each one is for.
   - Use short sentences, and a short list when comparing things.

   An example of the level to aim for:

   > **What is wrong?** When the app asks the payment service (an outside company that charges cards) to take a payment, it waits for a reply with no time limit. It should give up after a few seconds and show an error.
   > **Why does it matter?** If the payment service is slow, the customer watches a spinner with no end, and may pay twice by trying again.
   > **Who is affected?** Customers at checkout.
   > **When does it happen?** Only while the payment service is slow or down. The rest of the time, payments work normally.
   > **Where is it?** `src/payments/client.ts` line 24, the code that talks to the payment service.
   > **How is it fixed?** Add a 10-second timeout (a limit on how long to wait) to that request. To confirm, point it at an address that never replies and check that an error appears after 10 seconds.

   **Pick the illustration by finding type:**

   | Finding type | Visual |
   | --- | --- |
   | Request, data, or control-flow bug (Correctness, Security) | Mermaid `sequenceDiagram`, marking the step where it goes wrong |
   | Coupling, shallow modules, misplaced seams (Architecture) | Mermaid `flowchart` of dependencies with offending edges styled red, and the fixed shape beside it |
   | State or lifecycle bug | Mermaid `stateDiagram-v2` with the illegal or missing transition highlighted |
   | Performance | Timeline or bar comparison (HTML/CSS bars or Mermaid `xychart-beta`) with measured or estimated numbers |
   | Readability, framework deprecations | Annotated code excerpt plus a before/after diff |
   | UI-visible issue (layout, a11y, wrong output) | HTML mock of what the user sees, broken vs correct; a screenshot when one can be captured |
   | Duplication or scattered logic | Table of every location (`file:line`) showing what differs |

   **Clarity rules:**
   - One idea per diagram; split it at about 10 nodes. Label edges with the actual data or call, and use real names from the code.
   - Mark the defect visually (red node, ✗ step, highlighted line) and the fix in green.
   - A reader who skips the prose should still grasp the finding from the diagram and caption.
   - Nit and FYI findings need only **In plain words**, cut to what, why, where, and how (one sentence each), and the annotated excerpt; skip the diagram when it adds nothing.
   - Quote Mermaid labels containing parentheses or special characters, and confirm every diagram renders.
3. **Top Recommendation:** which candidate to tackle first, and why.
4. **Findings inventory**, grouped by axis: detected stack and Baseline (installed vs latest, every rule's verdict and source), test and build status (including the fresh-copy run and mutation checks), safeguards (verdict, how it was proven, and needed now or add later), then Correctness, Readability (with the dead-code list awaiting confirmation), Architecture, Security (CVE table: package, severity, advisory, affected range, fix command), and Performance.

Counts and evidence carry the report; percentage scores and prose summaries stay out.
