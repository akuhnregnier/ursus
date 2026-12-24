# Work log

- **Playwright browser** (minor): the repo's Playwright 1.49 does not use the preinstalled global browser by itself. Ran e2e with a temporary config that sets `executablePath: /opt/pw-browsers/chromium` (and a 60 s web server timeout, a precaution), then removed it.
- **One unexplained test failure** (minor): one full `yarn vitest run` reported 1 failed of 210. My output filter cut off the test name. 10 further full runs passed, so the cause is unknown.
- **API shape in the request** (minor, guess): `news` lists four fields, but the page cannot hide Reply on a closed discussion (POL-CLOSED-FROZEN) without knowing it is closed. Added a fifth field `closed`.
- **Graph: inline forms** (minor, guess): POL-KEEP-TEXT and FORM-LEAVE are built around drawers. An inline form is not modal, so Sign Out stays clickable and is not a navigation the router blocker can reliably hold. Added `askBeforeLeaving` and wrote the rule into HOME-REPLY.
