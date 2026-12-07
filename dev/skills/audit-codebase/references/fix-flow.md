# Fix flow

1. **Grill (`/grilling`).** Walk the decision tree in numbered rounds (Q1, Q2…), each with a recommended default (➡️), worded so "yes" accepts every recommendation. When the user disagrees, settle it in this order: technical facts and data; the repo's documented standards and ADRs; the official best practices in the Baseline; design principles; consistency with the existing codebase. Add new domain terms to `GLOSSARY.md` as they appear. **Done when** every question has an answer.
2. **Build test-first (`/tdd`).**
   - Write tests against the new module's interface first: the interface is the test surface.
   - Implement the deep module behind the seam, then move callers onto it.
   - Delete the old shallow wrappers and the dead code the user confirmed.
   - Run the project's test and build commands.
   - Commit with an imperative subject line and a body saying what changed and why.

   **Done when** tests and build pass and the commit exists.
