# Work log

(Written at the end of the session from what happened during it, not entry by entry.)

- **Request vs. rule (minor, guessed).** The requested `news` fields have no "closed", but POL-APP-CLOSED forbids offering a reply on a closed discussion. Added `closed` to each news item (API-HOME).
- **Ambiguous request (minor, guessed).** "somebody else commented most recently" / "who wrote last": read as the latest comment of somebody else (DOM-HOME).
- **Repository (minor).** Signing out is not a navigation when clicked, so the existing leave guard did not cover it; no earlier form sat outside a modal drawer. Added `leaveAfterAsking` to the guard.
- **Repository (minor).** The mock db is shared by all tests of one file; a test that looked a user up by role got another test's user. Fixed the test.
- **Repository / workstation (minor).** `yarn playwright test` fails: the project's Playwright wants a headless shell that is not installed. Ran it with a temporary config pointing at /opt/pw-browsers/chromium (3/3 passed), then removed the config.
