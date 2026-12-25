# Work log

- **Guess, major:** "somebody else commented most recently" / "who wrote last": if I commented after somebody else, is the discussion still news, and who is named? Wanted a rule in the request. Chose: it stays, naming the latest comment by somebody else (DOM-HOME).
- **Graph vs request, minor:** the request lists the fields of `GET /home`, but POL-CLOSED forbids offering Reply at a closed discussion, which those fields cannot tell. Added `closed` to each news item (API-HOME).
- **Graph vs request, minor:** POL-UNSAVED is implemented only for forms in drawers (`FormDrawer`). An inline form also needs a guard for navigation, reload and Sign Out; built `InlineForm` and `UnsavedInlineFormsGuard`.
- **Repository, minor:** in a test file the auth cookie and the in-memory mock db outlive each test (`resetDb` clears localStorage only). My "401 when not signed in" test got 200. Wanted isolated tests; removed the cookie in that test.
- **Environment, minor:** `playwright.config.ts` does not point at the preinstalled Chromium. Ran e2e with a temporary config setting `executablePath`, then deleted it.
