# Work log

- (minor) Tried: counting all rows in a new mock-API test. Happened: rows from earlier tests in the same file were still there (`resetDb` only clears localStorage, not the in-memory db). Wanted: a clean db per test. Did: query by id.
- (minor) Guess: "everything that can't be taken back" = publishing is the only action without a question. Not asking for: close/reopen, pin, edits, creating (can be deleted again, including "Submit" on a new discussion). The existing "Discard changes?" dialog keeps its "Keep editing" button instead of "Cancel".
- (minor) Guess: a draft cannot be closed (400); publish/pin on a closed discussion keep their old behaviour.
- (minor) Found: regular users saw no author or date on other people's comments (the whole header was behind the delete permission). Did: only the delete button is behind it now.
- (minor) Found, not fixed (outside the request): `DELETE /comments/:id` and `GET /comments` are not limited to the caller's team; `POST /comments` accepts any extra field, e.g. `authorId`.
