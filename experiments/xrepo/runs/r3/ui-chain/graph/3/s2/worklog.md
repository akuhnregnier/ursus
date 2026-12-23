# Work log

- (minor) Request: "everything that can't be taken back" names no list. Guessed: delete discussion/comment/user (asked already), Publish, and Submit in the create form (it publishes). Saving an edit does not count. Recorded in POL-CONFIRM.
- (minor) Graph: DRAFT-UI said Publish acts without confirmation; the request reverses that. Edited.
- (minor) Repository: DELETE /comments/:id had no team check, so another team's admin could delete from a closed discussion. Added the check.
- (minor) Repository: CommentsList wraps date and author in the delete permission, so a USER sees neither on other people's comments (also no "Former member" there). Left as it was.
- (minor) Repository: GET /comments is not limited to the caller's team, and POST /comments spreads the request body (a client can set authorId). Not part of the request; left.
- (minor) ursus: added the new nodes by writing their JSON and graph.json entries from a script rather than with `ursus new`; `ursus fmt` and `check --strict` pass on the result.
- (minor) Tooling: a combined test/lint run exceeded the 120 s default command timeout and went to the background; later runs used a longer timeout.
- (minor) e2e: the repository's Playwright config needed a temporary override to use the preinstalled Chromium (not committed).
