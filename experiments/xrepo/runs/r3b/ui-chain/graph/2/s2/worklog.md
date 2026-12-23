# Work log
- (minor) Own mistake: a stray `cat >` without input in a chained command waited on stdin and hung the shell for 10+ minutes. Stopped the task, reran with stdin closed.
- (minor) Guess: the request and POL-FORM-DISCARD differ on button names ("Cancel" vs "Keep editing") for discarding typed text. Kept `Discard`/`Keep editing` as the one named exception in POL-CONFIRM-FINAL.
- (minor) Guess: `Submit` in Create Discussion also publishes, so it now asks too (changes DISC-DRAFT-UI and the e2e smoke test).
- (minor) `ursus affected` says the new product-wide rules "bind 19 nodes" but does not show which of them could now be violated; checked by hand which code publishes, counts and names people.
- (minor) Playwright needed a temporary config with `executablePath` to use the preinstalled Chromium; removed afterwards.
- (minor) Seen, not changed (outside the request): DELETE /comments lets an admin of another team delete comments, GET /comments does not check the team, POST /comments accepts a client-sent `authorId`, DELETE /users/:id answers 500 for a non-admin.
