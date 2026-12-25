# Work log

- **Guess (major): which actions count.** The request lists six types "so far" and also says whatever anybody does must show up. Pinning and unpinning fit no listed type. Added `discussion_pinned` / `discussion_unpinned` (POL-ACTIVITY).
- **Guess (major): drafts.** "Whatever anybody does" meets POL-DRAFT-PRIVATE. Draft create/edit are not recorded, not even for the author; publishing records `discussion_created`.
- **Guess (minor): "anywhere else where the app points out what is new".** I found no such place besides the new page. Wrote it as a rule for later ones (POL-MUTE).
- **Repo (minor):** the @mswjs/data db keeps its rows between tests of one file (`resetDb` only clears localStorage). Expected a clean db; two new tests counted rows of other tests. Scoped the assertions by id.
- **Repo (minor):** e2e needs the preinstalled Chromium path. Used a temporary Playwright config, removed afterwards.
- **Repo (minor, not changed):** `DELETE /comments/:id` does not check the team, so an admin of another team who knows an id can delete a comment. Such a deletion now shows up as "Former member deleted a comment on …". Older than this change.
