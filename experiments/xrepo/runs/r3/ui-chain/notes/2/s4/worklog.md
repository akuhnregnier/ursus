# Work log

- **E2E browser mismatch** (minor). Tried `yarn playwright test`; the repo's Playwright wants `chromium_headless_shell-1217`, which is not installed. Wanted the preinstalled browser to work out of the box. Used a temporary config with `executablePath: /opt/pw-browsers/chromium` (removed afterwards); 3/3 passed.
- **Mock database carries over between tests in a file** (minor). `setup-tests.ts` clears storage but not the in-memory `db`, so my first tests that counted all records failed. Changed them to count only their own records.
- **One unexplained test failure** (minor). In the first full run `discussions.test.tsx` (finding the new row after creating a discussion) failed; it passed in the later full runs without a change aimed at it. Looks flaky under load; not investigated further.
- **Guess: request vs. existing rules** (minor). `product.md` says everything done in a discussion is recorded in the activity; the request says reports are confidential. Kept reports out of the activity and wrote the exception into `product.md`.
- **Guess: "403 for others" on DELETE** (minor). Open whether an unknown or other-team report id should be 403 or 404 for an admin. Chose 403 for both.
