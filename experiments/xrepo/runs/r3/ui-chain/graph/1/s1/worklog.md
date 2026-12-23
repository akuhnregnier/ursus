# Work log: Drafts

1. **MSW stops mocking on `beforeunload`** (minor, but would have broken the app). Tried: warn before reload while a form has changes. Happened: after "stay on page" every request failed with `Network Error`; only the real-browser check showed it. Wanted: a cancelled unload leaves the mock running. Did: `keepMockingWhenStaying` in `src/testing/mocks/index.ts`.
2. **jsdom and Chromium order `window` listeners differently** (minor). My first fix for 1 relied on a capture listener running first; its unit test passed in jsdom, Chromium ran the listeners in the order added. Did: a shared "unsaved input" flag instead of relying on order.
3. **`user-event` implicit submit ignores buttons tied by `form=`** (minor). Enter in a field sends no submitter in jsdom, while a browser uses the first such button. Did: publish only when the submitter is the Submit button; checked Enter in Chromium.
4. **The mocked db is not reset between tests of a file** (minor). `resetDb` clears only localStorage, so a lookup by title found an earlier test's row. Did: the test takes the newest match.
5. **Prettier over `src/**` cannot be limited by habit** (minor). `prettier --write src` also rewrote the untouched `src/index.css`. Did: restored it.
6. **e2e does not start with the preinstalled browser** (minor). The repo's `@playwright/test` wants `chromium_headless_shell-1217`, which is not installed. Did: a temporary config with `executablePath: /opt/pw-browsers/chromium`, removed afterwards; 3/3 passed.
