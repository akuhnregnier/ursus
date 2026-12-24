# Work log

- **minor** (repo/workstation): `yarn playwright test` failed at launch: the project's Playwright wants `chromium_headless_shell-1217`, which is not installed. Wanted: the e2e command in the graph (`yarn playwright test drafts.spec.ts`) to run as written. Did: ran it with a temporary, uncommitted config setting `launchOptions.executablePath=/opt/pw-browsers/chromium`.
