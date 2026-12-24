# Work log
- ursus edit: `--assert` / `--drop-assert` on a node with one existing check failed with "asserts need exactly one verification: the command they belong to"; I expected them to apply to the node's only check. Repeated `--verification CMD` alongside. minor
- e2e: local @playwright/test wants browser build 1217, preinstalled is 1243; ran with a temporary config setting launchOptions.executablePath=/opt/pw-browsers/chromium, removed afterwards. minor
