# Work log

- **Playwright e2e (minor):** ran `yarn playwright test`; the repo's `@playwright/test` wants `chromium_headless_shell-1217`, which is not installed. Wanted the preinstalled Chromium to be picked up. Ran with a temporary config setting `executablePath`, then removed it: 3 passed.
- **Mocked DB in tests (minor):** counted rows with `db.report.count()`; `resetDb` only clears localStorage, so records stay across tests of one file and 7 new tests failed. Scoped all counts to the test's own records.
- **Graph rule vs. request, POL-ACT-COMPLETE (minor, guessed):** "everything done in a discussion shows in the activity" would publish reports, which the request calls confidential. Exempted sending and finishing reports.
- **Graph rule, POL-MUTED (minor, guessed):** unclear whether the Reports page "points out what is new". Decided it is a work list and shows reports from muted discussions too.
- **Self-made weak test (minor):** the first member test for the Reports link rendered the page without the layout, so "no link" could never fail. Caught because the admin test found no navigation; both now render inside `DashboardLayout`.
