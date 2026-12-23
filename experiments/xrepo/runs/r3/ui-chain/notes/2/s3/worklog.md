# Work log

- Ran the new handler tests; `db.activity.count()` saw records of earlier tests: `resetDb` in the test setup only clears localStorage, the in-memory mock database lives on for the whole test file. Expected a clean database per test; counted by discussion id instead. Minor.
- `playwright test` failed to launch: the repo's Playwright 1.59.1 wants Chromium build 1217, preinstalled is 1243. Used a temporary config with `executablePath: /opt/pw-browsers/chromium` (deleted afterwards). Minor.
- e2e runs failed oddly (connection refused halfway; a page showing "No activity yet", text that is not in this code): `playwright.config.ts` reuses any server already on port 3000 outside CI, and some other server, apparently of another copy of the app, seems to have been there and was gone when I looked. Wanted the test to fail loudly on a foreign server. Ran on port 3917 with `reuseExistingServer: false`; 4/4 passed twice. Major (could have verified the wrong code).
