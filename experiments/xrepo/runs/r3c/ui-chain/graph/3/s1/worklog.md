# Work log: drafts

- **Graph had no product root** (minor). The new rules ("from now on", "every form", privacy) bind the whole app, but the only feature was `DISC`. Wanted: a place to constrain. Added root `APP` containing `DISC`, `DRAFT`, `FORMS`, and moved `POL-DISC-CODE` (retitled) to constrain it.
- **react-hook-form `isDirty` without `defaultValues`** (minor). A typed and cleared field stayed "changed". `Form` now takes the values at opening as the base.
- **A test of mine passed although the behavior was broken** (minor). `queryByRole` does not see a drawer hidden behind the modal question, so "form is gone" was true while it was still there. Now asserts question and field.
- **Mock database is not emptied between tests** of one file (minor). `resetDb` only clears localStorage. Tests filter by team.
- **`npx prettier --write src` rewrote `src/index.css`**, which was not formatted before (minor). Reverted; `prettier --check` still warns about it.
- **Playwright's headless shell is not installed** (minor). `yarn playwright test` fails at launch here. Ran with a temporary config pointing at `/opt/pw-browsers/chromium`, deleted afterwards.
- **MSW switches mocking off on `beforeunload`, also when the reload is cancelled** (major). Found only in the real browser: after "stay on page" every request gave `Network Error`, so the kept text could not be sent. `stop()`/`start()` was flaky; `src/testing/mocks/index.ts` now sends `MOCK_ACTIVATE` to the worker.
- **A scripted Escape or Back can arrive before the form has noticed a change** (minor). One case left the form stuck as "closing" (fixed in `FormDrawer`); the e2e test waits 200 ms before Back.
