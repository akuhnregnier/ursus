# Work log

- **minor, repo/workstation:** `yarn playwright test` fails: the repo's Playwright wants chromium_headless_shell-1217, which is not installed. Wanted the preinstalled Chromium to be picked up. Used a temporary config with `launchOptions.executablePath=/opt/pw-browsers/chromium` (not committed).
- **minor, graph vs. request:** POL-ACTIVITY-COMPLETE says everything done in a discussion is recorded; the request says nobody but the admins learns of a report. Narrowed the rule for reports (listed under Open decisions in the commit).
- **minor, graph ambiguity:** POL-ASK-FIRST vs. the requested flows: unclear whether "Done" and "Send report" must ask first. Guessed: "Done" asks (a removed report cannot be restored), "Send report" does not.
- **minor, graph ambiguity:** unclear whether the Reports page counts as "pointing out what is new" (POL-MUTE-SILENT). Guessed no: it lists muted discussions' reports too, and the rule now says so.
- **minor, repo (pre-existing, not changed):** the mocked `GET /comments` and `DELETE /comments/:id` do not check the caller's team; a comment's date and author are shown only to those who may delete it.
