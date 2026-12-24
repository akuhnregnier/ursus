# Work log

- **e2e browser mismatch (minor).** `yarn playwright test` failed: the repo's Playwright wants chromium_headless_shell-1217, which is not preinstalled. Wanted: the repo's e2e to run on the workstation as is. Did: ran it once with a temporary config pointing `executablePath` at /opt/pw-browsers/chromium (removed afterwards); 3/3 passed.
- **Mock DB is shared by the tests of a file (minor).** `resetDb` only clears localStorage, not the in-memory db, so my first `count()`/`getAll()` assertions saw earlier tests' records. Did: scoped the queries to the test's own discussions.
- **Pagination "Next" goes to the last page (minor, not fixed).** `TablePagination` links `Next` to `totalPages`, not `currentPage + 1`. The Activity page reuses the component and so behaves like the discussion list. Left as is: outside this request.
