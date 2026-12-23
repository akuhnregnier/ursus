# Work log

- **Playwright browser version mismatch** (minor). Tried `yarn playwright test`; the project's Playwright wants `chromium_headless_shell-1217`, the preinstalled one is 1243. Wanted the e2e suite to run as configured. Ran it with a temporary config setting `executablePath: /opt/pw-browsers/chromium` (removed afterwards). 3/3 passed.
- **Prettier changes an untouched file** (minor). `prettier --write src` also reformatted `src/index.css`. Reverted it.
- **"Anywhere else the app points out what is new"** (minor, guess). Searched for badges, unread marks or similar and found none, so muting only affects the activity; the rule for future places is in `docs/product.md`.
- **Whether pinning counts as something done "in a discussion"** (minor, guess). It is not among the listed types, and the notes treat pinning as separate from changing what is in a discussion. No entry for pin/unpin.
