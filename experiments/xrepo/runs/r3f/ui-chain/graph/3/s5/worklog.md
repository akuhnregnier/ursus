# Work log: home page

(Entries written together at the end of the work, not each at the moment it happened.)

- **Request vs. rule: Reply on closed discussions.** "Each has a button Reply", but POL-CLOSED-FROZEN forbids offering a comment there. Wanted: a word on closed discussions. Did: closed ones stay in the news without Reply. Major.
- **Request's API fields are not enough for that.** `news` has no way to say a discussion is closed. Did: added `closed` to each news entry. Major.
- **Guess: "somebody else commented most recently" / "who wrote last".** Read as the newest comment by somebody else; my own comments neither add, move nor get named. Major.
- **Guess: drafts and muting in the numbers.** DOM-DRAFT counts an author's own drafts in their lists; the home numbers leave all drafts out ("the team has"). So the home count can be lower than the list's. Muted discussions are not news but are counted. Minor.
- **Gap in existing forms code.** Discard protection lived only in `FormDrawer`; inline forms needed their own, including Sign Out, which a drawer covers but an inline form does not. A router allows one blocker, so one guard wraps all reply forms. Major.
- **Mock DB keeps records between tests of one file** (`resetDb` only clears localStorage). A lookup by title hit an earlier test's record; the test passed alone and failed in the file. Did: look up by id. Minor.
- **Playwright e2e does not start as configured**: the project's Playwright wants headless shell build 1217, which is not preinstalled. Did: temporary config with `executablePath=/opt/pw-browsers/chromium`, removed afterwards. Minor.
