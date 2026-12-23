# Work log

- (guess, major) "Everything that can't be taken back asks first": I counted delete discussion, delete comment, delete user (already asked) and publish draft (added). "Submit" in Create Discussion also publishes at once, but the discussion can be deleted again, so I did not add a dialog there. Wanted: the owner's confirmation.
- (guess, minor) The request says nothing about closing a draft. The API refuses it (400 "A draft cannot be closed") and the app does not offer it.
- (guess, minor) "All numbers of things": the API keeps exact numbers; only the app shows "99+".
- (tool, minor) `prettier --write src` also reformatted the untouched `src/index.css`. Wanted only my files; reverted it with `git checkout`.
- (tool, minor) `yarn playwright test` failed: the project's Playwright expects a Chromium build that is not installed. Ran it with a temporary config pointing `executablePath` to /opt/pw-browsers/chromium (removed afterwards); 3/3 passed.
