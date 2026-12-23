# Work log: Activity

- Guess (major): the request lists six types "so far" and also says "whatever anybody does in a discussion shows up". Pin and unpin are not in the list. I added `discussion_pinned` and `discussion_unpinned`.
- Guess (minor): drafts record nothing (POL-DRAFT-PRIVATE); publishing records `discussion_created`.
- Guess (minor): "muted in all answers" read as: every answer that holds a discussion, not only those of the mute endpoints.
- Repo (minor): the mock database is not emptied between tests of one file (`resetDb` only clears localStorage) and the auth cookie stays. My first API tests failed (3 of them) on leftovers; I scoped the assertions to their own records and removed the cookie for the 401 cases.
- Repo (minor): the Playwright config names no browser path; to use the preinstalled Chromium I ran e2e through a temporary config with `executablePath`, deleted afterwards.
- Repo (minor, not changed): `DELETE /comments/:id` in the mock API does not check the team, so an admin of another team can delete a comment by id (it would show as deleted by "Former member"); `GET /comments` does not check visibility either. Both predate this change.
