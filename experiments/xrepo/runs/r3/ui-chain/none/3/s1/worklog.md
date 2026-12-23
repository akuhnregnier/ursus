# Work log

- (minor) Chromium check: a Vite server I had started stayed on port 3000 with no visible process and kept serving
  old code, so one browser run "failed" to show a fix. Wanted: stop it. Did: used other ports (3123, 3124).
  A process may still be listening on port 3000.
- (major) jsdom tests passed, but real Chromium showed two defects: a click outside directly after the first
  keystroke closed the drawer without asking (dirty state arrived one render late), and focus fell to <body>
  after an outside click. Both fixed and re-checked in Chromium.
- (minor) user-event's implicit submission sends no submitter, which in my first version published instead of
  saving a draft. Changed so that only the Submit button publishes.
- (minor) `yarn test-e2e` needs pm2 and port 3000. Ran `playwright test` with a temporary config instead
  (other port, preinstalled Chromium); deleted the config afterwards.
- (guess) "Every form that can be closed": took the four form drawers; also guarded browser back and reload.
- (guess) Commenting on a discussion that does not exist returned 200 and stored the comment. A hidden draft
  must answer like a missing one, so both now return 404 (also for other teams' discussions).
