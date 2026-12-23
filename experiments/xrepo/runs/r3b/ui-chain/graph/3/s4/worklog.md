# Work log

1. **Graph vs request: activity.** DOM-ACT says everything done in a discussion is recorded, also new kinds of action; a report is confidential. Wanted: a rule saying which wins. Did: reporting and `Done` record nothing, exception written into DOM-ACT. Major.
2. **Graph silent: muting and the Reports page.** DOM-MUTE binds anything later that "points out what is new". Unclear whether a moderation list is such a place. Did: reports from muted discussions are shown; written into DOM-MUTE. Major.
3. **Graph silent: does `Send report` ask first?** POL-CONFIRM asks for what cannot be taken back; the sender cannot withdraw a report, but `Done` removes it. Did: no question for sending (like adding a comment), `Done` asks. Major.
4. **Existing code: comment header.** For a USER the date and author of other people's comments are hidden (the header sits inside the delete permission). Not asked for, left as it was. Minor.
5. **Existing mock API.** POST /comments spread the whole request body into the record (author could be spoofed, and `isAnswer` could have been set): fixed, since it affected this task. DELETE /comments/:id does not check the team of an admin, and deleting a discussion keeps its comment records: left as they are (reports are deleted in both cases). Minor.
6. **Existing tests' helper.** The login cookie carries over between tests of a file; my first 401 assertions got 404 until I cleared it in `beforeEach`. Minor.
7. **Playwright.** `yarn playwright test` failed: the local version wants a headless shell that is not preinstalled. Did: a temporary config with `executablePath: /opt/pw-browsers/chromium` (removed afterwards). Minor.
