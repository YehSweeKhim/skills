# Spec audit report

One self-contained HTML file at `$TMPDIR/spec-audit-<ticket-name>.html`, styled with Tailwind and Mermaid from their CDNs. It goes straight from counters to what to fix.

1. **Header and counters:** ticket name, date, and one badge per vector with its finding count (🔴 Security · 🟡 Performance · 🔵 Versions · 🟠 Edge cases · 🟢 Testability).
2. **Candidates, ranked by criticality.** Each card:
   - **Title**, e.g. "Candidate 1: Guard the foreign key when the catalog row is missing";
   - **Vector**;
   - **Problem** and **Solution**, one sentence each;
   - **Proposed contract:** a ready-to-paste schema, database rule, or type signature.
3. **Findings inventory:** every edge case, empty state, and test requirement, itemised.
4. **Hardened ticket:** a Markdown preview of the ticket with every candidate applied.

Counts and contracts carry the report; percentage scores and executive summaries stay out.
