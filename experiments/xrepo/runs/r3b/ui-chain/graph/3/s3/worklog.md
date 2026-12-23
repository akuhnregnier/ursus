# Work log: Activity

- **Playwright e2e** (minor): `yarn playwright test` with the repo's Playwright wants browser build 1217; only 1243 is preinstalled. Wanted: it to run as is. Did: temporary config with `launchOptions.executablePath=/opt/pw-browsers/chromium` (deleted afterwards).
- **Flaky existing test** (minor): in the first full `yarn vitest run`, `discussions.test.tsx` failed waiting for the new table row; it passed in the following full runs without a change to it. Not investigated.
- **Guess: drafts** (major): "whatever anybody does" versus DOM-DRAFT. Did: draft actions appear in the author's activity only; publishing replaces them with one `discussion_created`.
- **Guess: pinning** (major): the request lists six types "so far", none for pin/unpin, and pinning is done from the list. Did: not recorded, stated in DOM-ACT.
- **Guess: smaller points** (minor): an edit that changes nothing is not recorded; entries show the current title; unmuting brings back what happened meanwhile; a later (future) time reads as a full date.
