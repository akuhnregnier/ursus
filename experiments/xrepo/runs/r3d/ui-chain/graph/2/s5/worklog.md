# Work log

- [minor] `ursus new domain|api_contract --description ...` failed: these types take `--statement` and require `--verification`, unlike feature (`--description`). The author skill's example only shows a behavior; `ursus new --help` lists the flags, which I had not read. Re-ran with the right flags.
- [minor] Request and graph leave open whether a reply raises the existing `Comment Created` message (POL-QUIET-SUCCESS lists it, but also bans messages for anything new). Guessed: none; recorded in HOME-REPLY-UI.
- [minor] Request does not say how a closed discussion in News behaves; the listed API fields cannot tell the page that it is closed. Added `closed` to the news items (API-HOME).
- [minor] `yarn prettier --check src` reports `src/index.css`, which this change does not touch. Left as is.
- [minor] `yarn playwright test` failed: the project's Playwright wants a headless shell (build 1217) that is not preinstalled. Ran with a temporary config setting `launchOptions.executablePath=/opt/pw-browsers/chromium` (removed afterwards); all passed.
- [minor] `ursus edit ID --verification CMD --assert P` with a command and asserts the node already had appended the same asserts a second time, without warning (the help says such a command "only gets the --assert entries"). Wanted: duplicates ignored. Dropped the verification with `--drop-verification` and added it again.
- [minor] `ursus edit --drop-verification` refused to remove a behavior's only check, even to replace it. Added a placeholder check, dropped the real one, added it again, dropped the placeholder.
- [minor] `ursus context --rule-titles --checks` is rejected (the two flags exclude each other). Ran `--checks` alone.
