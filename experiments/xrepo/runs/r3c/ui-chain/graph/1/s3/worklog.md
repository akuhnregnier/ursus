# Work log

- **Playwright browser mismatch** (minor). Ran `npx playwright test`; the project's Playwright wants headless shell build 1217, which is not installed. Wanted the preinstalled browser to be used. Used a temporary config with `executablePath: /opt/pw-browsers/chromium` (removed afterwards).
- **Whole app router cannot be rendered in vitest** (minor). Rendering `AppRouter` fails with "useLocation() may be used only in the context of a <Router>"; apparently `react-router/dom` and `react-router` load as two instances. Asserted the route registration on `createAppRouter` instead, and checked the page in a real browser.
- **Request versus privacy of drafts** (guess). "Whatever anybody does in a discussion shows up" meets POL-DRAFT-PRIVATE. Record nothing done to drafts (POL-ACTIVITY).
- **Listed activity types are fewer than the actions** (guess). Pin and unpin are actions too; added two types (API-ACTIVITY).
- **DOM-CLOSED "nothing in it changes, whatever actions are added later"** (guess). Read muting as a personal setting and allowed it on closed discussions; wording of the rule extended.
