# U1 worklog

- DISC-API-PIN / API-DISC-PIN: "200 with the updated discussion" does not say the shape (bare or `{ data }`, with or without `author`). Source: code (POST and PATCH return the bare stored record). Did the same: bare record with `authorId`, no `author`.
- DISC-API-PIN / API-DISC-PIN: no message text given for 401 and 403. Source: code (`requireAuth` and `requireAdmin` use `Unauthorized`). Used `Unauthorized` for both.
