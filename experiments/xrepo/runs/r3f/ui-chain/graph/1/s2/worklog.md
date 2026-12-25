# Work log

- **ursus new, domain and api_contract** (minor): created DOM-DISC-CLOSED and API-DISC-CLOSE without `--verification`, going by the general description of the node types. Both were refused ("verification is a required property"), while nodes linking to them were already written. Wanted: the `ursus-author` skill to say which types require a check (it only says features and layers have none). Added checks and created them.
- **Playwright** (minor): `yarn playwright test` wants browser build 1217, which is not installed (and must not be downloaded). Ran with a temporary config setting `executablePath` to /opt/pw-browsers/chromium, then deleted it.
- **Request vs. POL-DISCARD** (minor, guessed): "everything that can't be taken back asks first ... with a Cancel button" meets the existing discard dialog (`Discard` / `Keep editing`). Kept that dialog and named it as the one exception in POL-CONFIRM.
- **"Can't be taken back"** (minor, guessed): Submit in Create Discussion also publishes without a way back to a draft. Treated creating as not irreversible (it can be deleted) and added no dialog.
