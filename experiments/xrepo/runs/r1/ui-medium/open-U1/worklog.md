# Worklog U1

- [minor, tool] `ursus check --strict` run from apps/react-vite (where POL-DISC-CODE says all work is) failed with "not a specgraph: expected graph.json here or in specgraph/". It does not search parent directories; I wanted it to. Reran from the repo root.
- [API-DISC-PIN] "200 with the updated discussion" does not give the response shape (bare record as PATCH returns, or `{ data }` with `author` as GET returns). Source: code. Returned the bare record, like PATCH.
- [API-DISC-PIN] No `message` text given for 403 (or 401). Source: own assumption for 403 (`Forbidden`); 401 from code (`Unauthorized` from requireAuth). The text is shown to users in the error notification.
- [API-DISC-PIN] Order of 403 and 404 not stated (non-admin + other team's id). Source: own reading of "403 for a signed-in non-admin". Role is checked first, so 403.
- [DOM-DISC-LIST] "title ascending, ignoring case" does not say which collation (code units or locale-aware, accents). Source: own assumption. Used `localeCompare` with `sensitivity: 'accent'`; matching uses `toLowerCase`.
- [DOM-DISC-LIST] No order given for equal createdAt under newest/oldest. Source: nowhere. Left to the database order.
- [DISC-API-WRITE] "take only title and body" does not mention that @mswjs/data writes `undefined` over a field on update, so a title-only PATCH must not pass `body: undefined`. Source: library code. Only keys present in the request are passed.
