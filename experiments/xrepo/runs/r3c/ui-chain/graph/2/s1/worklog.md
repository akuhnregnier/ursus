# Work log

- [minor] Graph: it had no product root, so app-wide rules ("every form", "whatever we add", privacy) had nowhere to hang. Added feature APP as root, with features DRAFT and FORMS. POL-DISC-CODE is titled for "the discussions work" but now also binds the new features.
- [minor] Request vs. existing API: keeping "same answer as a missing discussion" was impossible as the handlers were (PATCH/DELETE/comment on a missing id answered 200). They now answer 404, which also closes cross-team delete and comment.
- [minor] Guess: who may publish (author, ADMIN), publishing twice (no-op), Enter in the create form (saves a draft), no confirmation on Publish, form closing includes browser Back and tab reload.
- [major] react-hook-form: under React StrictMode an untouched form reports isDirty=true (and emptied fields stay in dirtyFields). Unit tests without StrictMode passed; only a real-browser run showed it. Now compares values itself; drawer tests run in StrictMode.
- [major] MSW 2.2.14: its worker stops mocking on any `beforeunload`, so cancelling the "leave page?" prompt left the app with "Network Error". Added a re-activation in src/testing/mocks/index.ts; covered by e2e/tests/drafts.spec.ts.
- [minor] Playwright: the project's version does not pick up the preinstalled Chromium; ran with a temporary config setting executablePath (not committed). The graph's `yarn playwright test` command relies on the normal browser install.
- [minor] .env points at a mocked external host; .env.example-e2e disables mocking. e2e was run against `yarn dev` with .env (browser mocks), not against mock-server.ts.
