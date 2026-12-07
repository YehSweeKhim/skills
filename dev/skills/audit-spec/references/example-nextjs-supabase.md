# Stack lens: Next.js (App Router) and Supabase

Extra checks when the ticket touches these. Confirm each against the installed versions via Context7 before citing it.

- **Validation:** a Zod schema for every Server Action argument and search parameter, with bounds.
- **Transport:** Route Handlers (`app/api/`) with `AbortController` for live typing and search; Server Actions (`'use server'`) for form submissions and mutations.
- **Caching:** each mutation names its `revalidatePath` or `revalidateTag`.
- **Waterfalls:** independent Supabase queries wrapped in `Promise.all`; reads use the session's user id directly when that is all they need.
- **Authorisation:** row-level security enabled on every new table, with policies for each operation the ticket adds.
- **Privileged functions:** `SECURITY DEFINER` functions set an explicit `search_path`.
- **React:** optimistic UI through `useOptimistic`, form state through `useActionState`, where the installed React version supports them.
- **Migrations:** each schema change ships as a new file in `supabase/migrations/`.
