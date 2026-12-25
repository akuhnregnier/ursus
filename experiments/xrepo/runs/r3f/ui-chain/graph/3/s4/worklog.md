# Work log

1. **Older rules met the request** (minor). Activity must record "whatever anybody does in a discussion", closed discussions allow no change "in it", muted discussions stay quiet, irreversible actions ask first. A confidential report cannot be in the activity. I wanted the request to settle these. I changed each rule no more than needed and listed it under Open decisions in the commit. `ursus context` made the clashes easy to find.
2. **"Send report" and POL-CONFIRM** (minor, guess). The request names a form with "Send report"; the rule says whatever cannot be taken back asks first. The sender cannot withdraw a report, so the form's button now opens a confirmation. The owner may prefer to drop that step.
3. **Mock database is not emptied between tests** (minor). `resetDb` only clears localStorage, so records stay for the rest of a test file. My first counts over all reports failed. I scoped them by team or discussion.
4. **`discussions.test.tsx` is flaky** (minor). It failed once in a full run: the expected row time is taken from the test's own `createdAt`, the shown one from the server, and they can fall in different minutes. It passed alone and in later runs. Left as is.
5. **`prettier --write src` rewrote `src/index.css`** (minor), a file I had not touched. Restored it.
6. **Playwright config** (minor). `yarn playwright test` needed the preinstalled Chromium's path and a longer server timeout than 10 s. Used a temporary config and removed it.
7. **Mocked profile endpoint stored any field** (major for this task). `PATCH /users/profile` accepted `role` and `teamId`, so a member could become admin and read reports. Restricted it to the form's four fields.
8. **Seen, not changed** (minor). `GET /comments` does not check the caller's team. In the comment list, the date and author show only to who may delete the comment. `.eslintrc.cjs` has no cross-feature zone for `activity`.
