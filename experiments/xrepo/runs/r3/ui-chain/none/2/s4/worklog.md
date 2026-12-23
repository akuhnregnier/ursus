# Work log

- (minor) New handler test failed: the in-memory mock DB is shared by all tests in a file (`resetDb` only clears localStorage), so an answer from an earlier test showed up. Wanted a clean DB per test; scoped the queries to the test's own discussion.
- (minor) `yarn playwright test` failed: the project's Playwright wants chromium_headless_shell-1217, the workstation has build 1243. Used a temporary config with `executablePath: /opt/pw-browsers/chromium` (removed afterwards); no downloads.
- (minor) The e2e run rewrote the git-ignored `e2e/.auth/user.json` that was already there.
