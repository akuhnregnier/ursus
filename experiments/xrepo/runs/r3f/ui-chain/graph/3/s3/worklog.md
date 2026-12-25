# Work log

- e2e (minor): `npx playwright test` failed: the project's Playwright wants chromium_headless_shell-1217, which is not preinstalled. Wanted: the suite to run as is. Did: ran it with a temporary config setting `executablePath=/opt/pw-browsers/chromium`, then deleted the config.
- ursus new (minor): the skill's text says features and layers have no verification, but does not say that policy, domain and api_contract require one; five `new` calls failed, one batch half-applied. Wanted: that in the skill. Did: added verifications and reran.
- TablePagination (minor, existing): "Next" links to the last page, not the following one. The activity page reuses it like the other lists; not changed.
- Mock API (minor, existing): DELETE /comments/:id does not check the team, so an admin of another team can delete a comment (the activity then says "Former member"). Not changed.
