# Work log: Drafts
- (minor) ursus: `--link implements:<policy>` from a behavior is rejected (correct per docs, the error said what to do). It stopped my batch script halfway; I removed the link and relied on the policy constraining the root.
- (minor) graph: it described only the discussions list and pinning, with no product root and no nodes for create/edit/forms/messages. I added a root feature APP so app-wide rules (discard dialog, no success messages, draft privacy) bind future features.
- (minor) repo tests: the MSW in-memory db is not reset between tests of one file (resetDb only clears localStorage), which made a new test read a previous test's row. Used distinct titles.
- (minor) e2e: the repo's Playwright config needed the variables from .env.example-e2e, a separately started mock server and a temporary config pointing at /opt/pw-browsers Chromium. Temporary files removed afterwards.
