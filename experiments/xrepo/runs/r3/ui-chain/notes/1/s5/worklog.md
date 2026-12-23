# Work log

- **Guess: what News ranks and names** (major). The request's "somebody else commented most recently" and "who wrote last" differ once you have written after someone else. Wanted the owner's answer. Decided: rank and name by the latest comment by somebody else.
- **Request vs. `docs/product.md`: closed discussions** (major). "Each has a button Reply" conflicts with "the app does not offer what the API refuses". Decided: closed discussions stay in News, marked `Closed`, without `Reply`; this needed an extra `closed` field in `GET /home`.
- **Guess: drafts and muted discussions in the numbers** (minor). The request does not say. Decided: no drafts, not even one's own; muted ones count.
- **"Signed out" API test got 200** (minor). `requireAuth` falls back to `Cookies.get`, so the login of an earlier test in the same file stays. Removed the cookie in the test.
