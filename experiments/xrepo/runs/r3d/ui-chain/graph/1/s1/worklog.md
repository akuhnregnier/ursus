# Work log

- (minor) `npx prettier --write src` also reformatted `apps/react-vite/src/index.css`, which I had not touched. Restored it with git.
- (minor) `yarn playwright test` failed: the project's Playwright wants chromium_headless_shell-1217, the workstation has 1243. Ran the e2e tests through a temporary config with `executablePath`, deleted afterwards.
- (minor) The graph had no product-wide node: its root feature was only "Find and pin discussions", so rules for every form and message had nowhere to hang. Added root `APP` and moved `POL-DISC-CODE` onto it.
- (minor) Guess: "every form that can be closed" also covers leaving by Back and reload/tab close (the latter can only show the browser's own dialog).
- (minor) Guess: Enter in the create form, which used to submit, now saves a draft.
