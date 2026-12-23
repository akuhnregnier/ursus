# Work log: home page

- **e2e browser mismatch** (minor). Tried `yarn playwright test`; the repo's Playwright wants `chromium_headless_shell-1217`, which is not under /opt/pw-browsers. Wanted it to use the preinstalled Chromium. Used a temporary config with `executablePath: /opt/pw-browsers/chromium` (removed afterwards); the e2e tests then passed.
- **Checks outran the command timeout** (minor). Ran Vitest, type check and lint in one command; it passed the 120 s default and went to the background. Waited and re-ran type check and lint alone to see their exit codes.
- **Guess: "who wrote last"** (major, product meaning). Could be the last comment by somebody else or the last comment of all. Chose the last of all (order still by others' comments), so a sent reply shows on the page.
- **Request against product rule: Reply on closed discussions** (major). "Each has a button Reply" vs. "the app does not offer what the API would refuse". Kept the rule: added `closed` to the news items of `GET /home`, show `Closed` instead of `Reply`.
- **No inline closable form in the repo** (minor). The unsaved-changes rule names `FormDrawer`, but the request wants the form in place. Added `InlineForm`; because a router allows one blocker, only one reply form is open at a time.
