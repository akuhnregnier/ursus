# Work log

- **e2e could not start** (minor): `yarn playwright test` wants `chromium_headless_shell-1217`, which is not on the workstation (the repo's Playwright differs from the preinstalled browsers). Wanted: the repo's e2e command to run as it is. Did: a temporary config with `executablePath: /opt/pw-browsers/chromium`, removed again; 3 repo tests and 1 temporary browser check passed.
- **Request vs. POL-CLOSED-FROZEN** (minor): the rule says nothing in a closed discussion changes, "nothing that is added later either", and lists what is still possible. Muting a closed discussion had to be added to that list. Did: reworded the rule (see commit, Open decisions).
- **The request's type list was not enough** (minor, guess): "whatever anybody does" includes pin and unpin, which have no type among those given. Added `discussion_pinned` and `discussion_unpinned`.
- **"Anywhere else where the app points out what is new"** (minor, guess): found no such place besides the activity. Wrote it as a rule for later places (POL-MUTED-QUIET).
- **Existing bug in the shared pagination** (minor): "Next" linked to the last page, not the following one. It would have broken paging on Activity; fixed, which also changes the discussion list.
- **renderApp had no loader for further routes** (minor): extended `src/testing/test-utils.tsx` so that `routes` entries may carry a `clientLoader`.
- **Noticed, not changed** (minor): the existing `DELETE /discussions/:id` handler does not check the team, so an admin can delete another team's discussion by id.
