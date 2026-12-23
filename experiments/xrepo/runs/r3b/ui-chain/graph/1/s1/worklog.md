# Work log: Drafts

- **Playwright (minor).** The repo's `@playwright/test` wants a newer headless shell than the one preinstalled; `yarn playwright test` failed to launch. Wanted: it just runs. Used a temporary config with `executablePath: /opt/pw-browsers/chromium`, removed afterwards.
- **user-event vs. browser (minor).** In jsdom, `{Enter}` ignores submit buttons attached through `form="..."` and sends without a submitter, so the first implementation published on Enter in tests. Changed the code to publish only when the submitter is `Submit`, and checked Enter in real Chromium.
- **Storybook (minor).** Its preview used `BrowserRouter`; `useBlocker` (needed so Back does not drop a form) requires a data router. Changed the preview. Storybook itself was not started.
- **Graph without a root (minor).** Product-wide rules had nowhere to attach: added feature `APP` and set `"root"` in `graph.json` by hand, as the author skill describes (no CLI command for it).
- **Guesses (minor to major).** The request did not settle: what Enter does in the create form, whether Back/reload count as closing a form, when a form counts as "sent". Choices are in the graph and under `Open decisions:` in the commit.
- **Mock auth (minor, not changed).** The session cookie is unsigned base64 and `PATCH /users/profile` and register pass the whole body to the database, so draft privacy in the mock holds only against honest clients. A real backend must not copy this.
