# Work log

(Entries were written down together near the end, not at the moment each happened.)

- **minor, repo:** `yarn playwright test` could not launch: the project's Playwright wants `chromium_headless_shell-1217`, which is not installed. Wanted: run e2e as is. Did: temporary config with `executablePath: /opt/pw-browsers/chromium`, removed afterwards.
- **minor, repo:** next, `page.goto('/')` failed with "invalid URL" because `baseURL` is commented out in `playwright.config.ts`. Did: set it in the same temporary config; left the repo config alone.
- **minor, repo:** `prettier --write src` also reformatted `src/index.css`, which lint does not cover. Did: reverted it.
- **minor, repo:** an existing comment list wrapped date and author in the "may delete" check, so members saw neither on others' comments. A closed discussion would have lost them for everyone. Did: moved the check to the delete button only; recorded in CLOSE-UI.
- **minor, own slip:** I wrote throwaway helper scripts to `/tmp`, outside the working directory; removed them.
- **guess:** "can't be taken back" = publish (new dialog) and the three deletes (had one). Submit of Create Discussion also publishes at once but can be deleted, so it does not ask (POL-CONFIRM). Most likely point to be overruled.
- **guess:** drafts cannot be closed (400) (DOM-DISC-CLOSE).
- **not fixed, noticed:** the mocked API lets an admin delete comments of another team, lets any signed-in user read any discussion's comments by id, and lets POST /comments override `authorId`. Older than this task.
