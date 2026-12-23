# Work log

- **Unchanged form counted as changed** (major). Tried react-hook-form's `isDirty` for "Discard changes?". The Create Discussion form had no `defaultValues`, so typing and erasing still counted as a change. Wanted: compares against empty. Did: added `defaultValues` and a comment in `form.tsx`.
- **Enter key in tests published instead of saving a draft** (major). `userEvent` (jsdom) submits without a submitter when the buttons sit outside the `<form>`; Chromium uses the first button. Did: only an explicit "Submit" publishes, anything else saves a draft. Checked in both.
- **Mock DB survives between tests in one file** (minor). `resetDb` only clears localStorage, so an assertion on `db.discussion.getAll()` saw the previous test's row. Did: query by title.
- **Existing mock API holes** (major, guessed). PATCH of an unknown id answered 200 `null`, and DELETE ignored the team. A hidden draft has to answer like a missing one, so both now answer 404 "Discussion not found", as does commenting on an unknown discussion.
- **Cached data outlived the user** (major). The query cache was not cleared on logout/login, so the next user in the same tab could have seen cached drafts. Did: clear it in `lib/auth.tsx`.
- **E2E setup** (minor). AGENTS.md says `yarn test:e2e`; the script is `test-e2e` and needs pm2. Did: started the mock server by hand and used a temporary Playwright config pointing at `/opt/pw-browsers/chromium` (removed afterwards).
