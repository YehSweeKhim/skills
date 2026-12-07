# Audit vectors

Check the ticket against all five. Each finding names the ticket line it concerns and the concrete fix.

1. **Security and input validation**
   - Every new input (mutation arguments, query and search parameters, form fields) has a declared schema at the trust boundary, in the stack's validation library (Zod, Valibot, Pydantic, and similar).
   - Strings, numbers, and collections are bounded (`max(140)`, `0.5–5.0`, `max(4)`).
   - Every new mutation is authorised on the server with the stack's mechanism (row-level security, middleware, policy checks).
   - New endpoints validate redirect targets and keep user input out of queries and shell commands except as parameters.
   - References to other records hold when the referenced record is missing or not yet cached.
2. **Performance and data fetching**
   - Independent reads run in parallel or as one query.
   - Each interaction uses the transport the stack recommends (for example, request handlers with cancellation for live search, form actions for mutations).
   - Cache invalidation is specified for every write that changes what readers see.
   - Queries fetch only what the feature needs.
3. **Version compatibility**
   - Proposed APIs exist in the installed versions; new packages are named with versions.
   - Known breaking changes or CVEs in the proposed stack are called out.
4. **Edge cases, empty states, and failure modes**
   - Signed-out visitors: what each new action does for them.
   - Zero items: the empty state.
   - Network failure and optimistic-update rollback: what the user sees.
   - Boundaries stated exactly (140 characters accepted, 141 rejected).
5. **Acceptance criteria and testability**
   - Each criterion is unambiguous and testable with the project's test runner.
   - Function contracts and return types are stated (`{ success: boolean; error?: string }`).

## Keeping findings sharp
- **Baseline first:** anything the repo already implements (session auth, database client, default security policies) is the ground the ticket stands on, and appears only if the ticket breaks it.
- **The ticket's delta:** each finding is about a field, state transition, or edge case this ticket adds.
- **One home per finding:** an issue that fits two vectors is filed under the more specific one.
