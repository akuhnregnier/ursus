# Work log: drafts

- **Spec graph silent on mock holes that break draft privacy** (major). `DELETE /discussions/:id` did not check the team and `POST /comments` accepted any id, so a hidden draft could not answer "like a discussion that does not exist". Wanted: the graph to describe these endpoints. Did: team-scoped both, unknown id is now 404; recorded in DRAFT-API.
- **MSW switches off on `beforeunload`, even if the user stays** (major). Found in Chromium: after cancelling a reload the next save went to the real `api.bulletproofapp.com` (blocked here by the sandbox network). A capture-phase listener did not get ahead of MSW's. Did: `enableMocking` moves MSW's listener to `pagehide` (FORM-MOCK-STAY).
- **Storybook used `BrowserRouter`** (minor). `useBlocker` needs a data router; changed the preview decorator.
- **Playwright e2e** (minor). `yarn test-e2e` expects pm2 and downloaded browsers; ran `playwright test` with a temporary config pointing at /opt/pw-browsers/chromium (removed afterwards). The smoke test failed once (deleted comment still visible), passed 3/3 on rerun with the change and 1/1 on the base commit; cause not found.
- **Back pressed within milliseconds of the first keystroke** (minor). A script that types and goes back at once (<50 ms) gets past the guard before it registers; with 50 ms or more it held in 8/8 runs. Left as is.
