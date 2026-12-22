# Work log: personal pins

- **Playwright browser mismatch (minor).** `yarn playwright test` failed: the project's Playwright wants `chromium_headless_shell-1217`, which is not installed. Wanted the e2e suite to run as configured. Ran it with a temporary config setting `executablePath: /opt/pw-browsers/chromium` (deleted afterwards): 3 passed.
- **Guess: what "clear that a pin is only their own" needs (minor).** No wording was given. Added one line of text above the list; kept the "Pin", "Unpin" and "Pinned" labels and the notifications.
- **Guess: which admins inherit today's pins (minor).** Took it as whoever is an admin of the team when the old data is first loaded by the new version.
