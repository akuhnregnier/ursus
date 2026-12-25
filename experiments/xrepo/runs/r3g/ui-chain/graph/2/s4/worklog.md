# Work log

- Request vs. graph rules. "Nobody else learns about" a report contradicts POL-ACTIVITY-COMPLETE (whatever is done in a discussion shows up, "including what is added later"). Changed the rule to except reports. Also had to decide how POL-CLOSED-FROZEN, POL-MUTE-QUIET and POL-CONFIRM apply to reports (listed in the commit body). Major (owner should check).
- Mock database is not reset between tests of a file (`src/testing/setup-tests.ts`): assertions on `getAll()`/`count()` saw earlier tests' rows. Wanted a clean db per test; added `afterEach` deletes in the new tests. Minor.
- `yarn playwright test`: the project's Playwright wants a browser build (headless shell 1217) that is not the preinstalled one, and the config sets no `baseURL`. Ran with a temporary config (executablePath, baseURL), deleted afterwards. Minor.
- That temporary config used `defineConfig(base, override)`, which merges `webServer` entries and reported port 3000 as taken. My mistake; used object spread instead. Minor.
- `prettier --check src` warns about `src/index.css`, a file I did not touch. Left as is. Minor.
- Noticed, not changed: in the comment list, date and author are only shown to whoever may delete the comment (members do not see them on others' comments). Also `DELETE /comments/:id` does not check the team, so another team's admin can delete a comment (and with it its reports). Major for the second, not part of this request.
