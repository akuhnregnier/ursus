# Work log

- **Mock db and login cookie carry over between tests in one file** (minor). New handler tests assumed `resetDb` empties the mock database; it only clears localStorage. Three tests failed. Wanted: isolation per test. Did: counted relative to a baseline and removed the cookie for the signed-out case.
- **Default 5 s test timeout with the 200 ms mock delay** (minor). A handler test with many requests timed out. Did: longer timeout on the activity handler tests.
- **`prettier --write src` rewrites `src/index.css`** (minor), which no task touched. Did: restored it and formatted only ts/tsx.
- **e2e does not start as installed** (minor). `yarn playwright test` uses Playwright 1.59.1, which wants browser build 1217; `/opt/pw-browsers` has 1243. Did: ran it with a temporary config pointing `executablePath` at `/opt/pw-browsers/chromium`, then deleted the config.
- **Guess: pinning in the activity** (major if wrong). "Whatever anybody does in a discussion" against a list of six types without pin/unpin. Did: took pinning as arranging the list, not an action in a discussion; written into POL-ACTIVITY.
