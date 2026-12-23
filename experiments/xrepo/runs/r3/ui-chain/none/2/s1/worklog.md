# Work log

## Port 3000 was taken by a server that was not mine (major)
- Tried: run the e2e tests and a throwaway browser check with the repository's `playwright.config.ts` (port 3000, `reuseExistingServer` when not on CI).
- Happened: Playwright silently reused a server already on port 3000 that serves a different version of this app (it imports files that do not exist here). It is not visible in this process list. All browser results up to then, including "3 passed", tested foreign code, and I spent several rounds debugging a focus problem in it.
- Wanted: a failure, or a note that an existing server was being reused.
- Did: stopped using port 3000, left that server alone, reran everything on my own port with reuse off. I saw a few import lines of its served module while identifying it; nothing from it was used.

## Mocked API stops working after a cancelled reload (minor to fix, major if missed)
- Tried: reload with an unsent form, stay on the page, then send.
- Happened: "Network Error". MSW 2.2.14 switches mocking off on `beforeunload`, even if the user then stays. jsdom tests cannot show this.
- Wanted: mocking to survive a cancelled unload.
- Did: `src/testing/mocks/index.ts` re-activates the worker from a timer, which only runs if the page stays. It relies on MSW's internal `MOCK_ACTIVATE` message.

## jsdom did not show a focus bug (minor)
- Happened: after a click outside the form, the "Discard changes?" dialog had no keyboard focus in Chromium; the jsdom tests passed.
- Did: found it with a throwaway Playwright script (not committed) and fixed it in `form-drawer.tsx`.
