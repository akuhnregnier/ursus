# Work log

- **In-memory mock database is not reset between tests** (minor). `resetDb` only clears localStorage, so rows from earlier tests in a file stay. A `db.report.count()` assertion failed although the handler was right. Wanted: a clean database per test. Did: scoped counts to the test's own discussion.
- **Playwright version and preinstalled browser differ** (minor). `yarn playwright test` looked for `chromium_headless_shell-1217`, which is not in `/opt/pw-browsers`. Did: ran it with a temporary config setting `executablePath` to `/opt/pw-browsers/chromium`, removed afterwards.
- **Guess: activity rule against report confidentiality** (minor). The product notes say everything done in a discussion shows up in the activity, the request says nobody else learns of a report. Did: no activity for reports, noted as the exception in `docs/product.md`.
- **Guess: closed discussions** (minor). "Anything added to discussions later is refused too" could cover reports. Did: answers are refused, reports are accepted (they change nothing in the discussion).
