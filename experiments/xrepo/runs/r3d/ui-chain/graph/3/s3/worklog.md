# Work log

- **Playwright browsers (minor).** Tried `yarn playwright test`. It wanted chromium_headless_shell-1217, but only build 1243 is preinstalled. Wanted the repo's version to match the workstation. Used a temporary config with `executablePath: /opt/pw-browsers/chromium` (not committed).
- **Prettier on `src` (minor).** `npx prettier --write src` also rewrote the untouched `src/index.css`. Restored it with git.
- **Guess: pin/unpin in the activity (minor).** The request lists six types "so far" and also says whatever anybody does in a discussion shows up. Added `discussion_pinned` and `discussion_unpinned`.
- **Guess: drafts in the activity (minor).** "Whatever anybody does" meets the draft-privacy rule. Drafts record nothing, not even for their author; publishing records `discussion_created`.
- **Rule conflict: closed discussions vs. muting (minor).** DOM-CLOSED said only delete and pin are possible on a closed discussion. Added that muting is a personal setting.
