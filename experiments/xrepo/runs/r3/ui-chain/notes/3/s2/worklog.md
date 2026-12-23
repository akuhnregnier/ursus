# Work log

- **Playwright browser mismatch** (minor). Tried `yarn playwright test` in `apps/react-vite`. It looks for `chromium_headless_shell-1217`, but `/opt/pw-browsers` only has build 1243. Wanted the preinstalled browser to match the project's Playwright version. Ran the tests with a temporary config setting `executablePath` to `chromium-1243` (deleted afterwards, not committed); all 3 passed.
- **Comment header hidden by the delete permission** (minor, guess). In `comments-list.tsx` the date and author of a comment are inside the `comment:delete` check, so a USER sees no name on other people's comments, former members included. Wanted to know whether that is intended. Left it as it was and noted it in `docs/product.md`.
