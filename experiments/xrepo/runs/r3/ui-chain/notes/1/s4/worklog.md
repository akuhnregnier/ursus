# Work log

- **e2e: browser version mismatch** (minor). Ran `yarn playwright test`; the project's Playwright wanted `chromium_headless_shell-1217`, only 1243 is preinstalled. Wanted the e2e run to work as is. Used a temporary config with `executablePath: /opt/pw-browsers/chromium` (deleted afterwards, not committed); 3/3 passed.
- **Guess: activity vs. confidentiality** (minor). `docs/product.md` wants everything done in a discussion in the activity; reports must be known to nobody else. Reports leave no entry; written into the notes.
- **Guess: muting vs. the Reports page** (minor). Muted discussions must be left out wherever the app points out what is new. Treated Reports as a task list, not such a place; muted reports still show.
- **Guess: "Done" asks first** (minor). The request says `Done` removes; the notes say everything irreversible asks first. Added the confirmation dialog.
