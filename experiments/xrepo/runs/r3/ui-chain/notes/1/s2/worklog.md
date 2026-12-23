# Work log

- **Port 3000 already taken** (minor). Tried to run e2e; something was already listening on 3000, and `playwright.config.ts` would have reused it (`docs/product.md` warns about this). Wanted a server from this checkout. Used a temporary config on port 3107, then removed it.
- **e2e browser version** (minor). The global `playwright` CLI fails in this repo ("two different versions of @playwright/test"); the local 1.59.1 expects Chromium build 1217, but 1243 is preinstalled. Wanted e2e to run as configured. Pointed `executablePath` at the installed Chromium in the temporary config.
- **e2e writes `e2e/.auth/user.json`** (minor). The setup test overwrites the existing ignored file; backed it up and restored it.
- **Mock DB persists between tests in one file** (minor). `resetDb` clears only localStorage, so my first global comment counts in the new handler test were wrong. Counted per discussion instead.
- **Ambiguity: `Submit` in "Create Discussion"** (minor). It publishes at once. "Everything that can't be taken back asks first" could cover it; decided it does not, as the discussion can be deleted.
- **Ambiguity: `Discard changes?`** (minor). It has `Keep editing` instead of the `Cancel` the new rule names; kept the specified buttons.
