# Work log: Activity

- **Stray `cat` in my own script** (minor). A `cat > file` without input hung the command until I killed it, which cost about 10 minutes. My mistake, not the repo's.
- **Mock DB outlives a test** (minor). `src/testing/setup-tests.ts` calls `resetDb`, which only clears localStorage; the in-memory `db` keeps rows within a test file. Five new tests failed on global counts. Wanted: a clean db per test, or a note saying there is none. Scoped the assertions to each test's own ids.
- **Playwright browser mismatch** (minor). `yarn playwright test` looks for a headless shell (build 1217) that is not installed. Ran with a temporary config using `executablePath: /opt/pw-browsers/chromium`, deleted afterwards.
- **Port 3000 serves a different app version** (major). Something I did not start answers on :3000 with older source (`formatDate` in the old format, different `formatCount`). `playwright.config.ts` has `reuseExistingServer` outside CI, so the first two e2e runs (one meant as a base comparison) silently tested that server and said nothing about this code. Left it running; reran on a free port with `--strictPort`: 4/4 passed.
- **`ursus affected` for rules on features** (minor). Adding a policy lists every node under each feature as one long line, which is hard to act on. Wanted: only the nodes whose behaviour the rule could touch, or a count.
- **Guessed: which actions are "in a discussion"** (major). The request lists six types "so far" but demands completeness, and pin/unpin exist. Added `discussion_pinned`/`discussion_unpinned` (POL-ACT-RECORD).
