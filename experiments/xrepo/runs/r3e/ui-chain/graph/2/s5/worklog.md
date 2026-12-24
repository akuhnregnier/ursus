# Work log

- **Playwright e2e (minor).** Tried `yarn playwright test`; failed: the repository's Playwright wants `chromium_headless_shell-1217`, the machine has 1243 / `/opt/pw-browsers/chromium`. Wanted the preinstalled browser to be picked up. Used a temporary config with `launchOptions.executablePath` (removed afterwards).
- **One blocker per router (minor).** The repo's leave guard is built into the drawer form only; inline forms needed their own shared guard (`inline-form.tsx`), and sign-out, which is no blockable navigation, needed a hook into the dashboard layout.
- **Request vs. rules (minor, guessed).** The requested `GET /home` fields do not say whether a discussion is closed, but POL-CLOSED forbids offering a reply there; added `closed`.
