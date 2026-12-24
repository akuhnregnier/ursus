# Work log
(Written at the end of the session from what happened, not entry by entry.)

- **Request, guess (major):** "everything that can't be taken back asks first". Unclear whether Submit in Create Discussion counts, since it also publishes; the graph (DISC-DRAFT-UI) says publishing "cannot be undone". Wanted: the owner's answer. Did: Submit and edits do not ask; recorded in POL-ASK-IRREVERSIBLE.
- **Request, guess (minor):** closed drafts, permission refusal vs 409 for members who edit, whether the API's comment count is capped. Decided and listed in the commit body.
- **Repo (minor):** `prettier --write src` also rewrote the untouched `src/index.css`. Reverted.
- **Tests (minor):** a new test timed out because it navigated while the comment drawer was still closing and its leave guard held the navigation. Now waits for the dialog to go.
- **Repo, not changed (minor for this task):** DELETE discussion and DELETE comment handlers do not check the caller's team, and GET /comments returns any discussion's comments to any signed-in user.
