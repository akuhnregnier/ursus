# Work log: recipe scale action

- **Code generation, environment (minor).** `dev/code-generation/main.py` failed at `pnpm lint`. A run of the `routes` generator alone failed on a missing `PRODUCTION` setting. Wanted: one `dev:generate` run. Did: ran `routes` and `types` with `PRODUCTION=false`.
- **Schema exports (minor).** The full generator rewrote `mealie/schema/*/__init__.py` and reordered many names that I did not change. Wanted: only the new export. Did: reverted these files and added `RecipeScale` by hand.
- **TypeScript types (minor).** `json2ts` was not installed. Did: installed it temporarily in the repository with npm, generated, then removed it. `pnpm lint --fix` still failed, so the output was not linted. I kept the `recipe.ts` change (only the new `RecipeScale` type) and reverted unrelated changes in `meal-plan.ts` and `analytics.ts`.
- **Stale generated types (minor).** `meal-plan.ts` on the base commit does not contain the meal plan copy types. I left this as it is.
- **Flaky tests (minor).** `test_recipe_crud.py` has 3 to 5 failures (404) with `-n 3`, also without my change (3 failures in one base run). It passes 94/94 in a serial run, with and without my change.
- **Test data (minor).** An ingredient that is patched without a `referenceId` gets a new random one on each read. The tests set the ids. I did not change this behaviour.
- **Guess: week entries.** "From today on" includes a week entry that started before today and still covers today. "Today" is the server's local date.
