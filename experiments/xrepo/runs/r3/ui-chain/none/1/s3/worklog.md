# Work log

- **Guess (major):** the request lists six activity types "so far" but also wants "whatever anybody does in a discussion". Admins can also pin/unpin. Added `discussion_pinned`/`discussion_unpinned` rather than leave those actions out.
- **Guess (minor):** drafts are private to their author, so creating/editing a draft records nothing; publishing records `discussion_created`.
- **Guess (minor):** "anywhere else where the app points out what is new": searched the code, found no other such place, so muting only affects Activity.
- **Repo (minor):** `discussions.test.tsx` failed once in the full run: it builds the expected row from the fixture's `createdAt`, while the row shows the server's time, so it can fail across a minute boundary (likely cause, not proven). Passed on 3 reruns; left unchanged.
- **Repo (minor):** the shared pagination's "Next" goes to the last page, not the next one (`pagination.tsx`), which also applies to Activity. Out of scope, left unchanged; page numbers and "Previous" work.
