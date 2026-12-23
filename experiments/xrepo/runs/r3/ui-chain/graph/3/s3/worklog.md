# Work log

- (minor) Vitest: rendering the real `AppRouter` failed with "useLocation() may be used only in the context of a <Router>": `react-router/dom` loads a second copy of the router. Wanted to render the app router as is. Mocked `react-router/dom` with `react-router` in that one test file.
- (minor) Test setup: the mock DB models and the auth cookie carry over between tests of one file (`resetDb` clears localStorage only), so global counts and "signed out" tests failed at first. Filtered counts by id and removed the cookie in those tests; left the setup alone.
- (minor) Request vs. graph, guessed: the listed activity types leave out pin and unpin, though the request says "whatever anybody does". Added `discussion_pinned` / `discussion_unpinned`.
- (minor) Request vs. graph, guessed: "complete" conflicts with draft secrecy (DOM-DRAFT). Drafts record nothing; publishing records `discussion_created`.
- (minor) "Anywhere else where the app points out what is new": the app has no such other place. Wrote it as a binding policy (POL-MUTE) rather than inventing one.
- (minor) `ursus affected --since HEAD` after linking three new policies lists nearly every node under "bound by a changed rule", which says little about what to reread. Read the "built on a change" list and checked the rest by the test suite.
- (minor) `ursus lint` reports one redundant_edge on DRAFT-API that predates this change. Left it.
