# Work log

- **In-memory mock DB is not reset between tests** (minor). `resetDb` only clears localStorage, so records leak between tests of one file. My first count assertions failed on other tests' data. Wanted: a fresh DB per test. Did: count by discussion id.
- **`prettier --write src` rewrites the untouched `src/index.css`** (minor). Restored it with git.
- **Table pagination renders list items even for one page** (minor). It broke `listitem` queries. Did: named the entry list and queried inside it.
- **Playwright** (minor). The browser is global and the repo pins another Playwright version. Ran e2e with a temporary config setting `executablePath`, then removed it.
- **Guess: publishing and pinning** (major). The request's list of types has no entry for pin/unpin but asks for completeness. Added `discussion_pinned` / `discussion_unpinned`; publishing is `discussion_created`.
- **Guess: drafts** (major). "Whatever anybody does" meets POL-DRAFT-PRIVATE. Nothing done to a draft is recorded, not even for its author.
- **Graph: POL-CLOSED-FROZEN vs muting** (minor). "Every way of changing a discussion or what belongs to it" could be read to forbid muting a closed one. Added a sentence saying muting is a person's own setting.
- **"Anywhere else where the app points out what is new"** (minor). Nothing else does so today; wrote it as a rule for later (POL-MUTED-SILENT).
- **Noticed, not changed** (minor for this task). `DELETE /comments/:id` has no team check (an admin can delete another team's comment) and `GET /comments` has no visibility check. `POST /comments` spreads the request body, so a client can set `authorId`.
