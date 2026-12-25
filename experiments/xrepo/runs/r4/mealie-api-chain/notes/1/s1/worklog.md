# Work log

- **Codegen (major).** Ran `uv run --frozen python dev/code-generation/main.py`. It failed: `json2ts` was not installed, `pnpm lint` needed `frontend/.nuxt`, and `mealie.schema.user` did not import without `PRODUCTION` set. Wanted one command that works. Installed `json-schema-to-typescript` in a temporary folder in the repo (removed afterwards), ran `pnpm exec nuxt prepare`, set `PRODUCTION=false`.
- **Codegen noise (minor).** Each run reorders `__all__` in `mealie/schema/*/__init__.py`. Reverted those files.
- **Stale types (minor).** The committed `meal-plan.ts` did not have the copy types. The new run adds them; kept.
- **NLP parser tests (minor).** 20 tests in `test_nlp_parser.py` fail with and without this change. Left as is.
- **Recipe CRUD tests (minor).** `test_recipe_crud.py` fails with `-n 3`, with different tests each time, also without this change. It passes serially.
- **PostgreSQL (minor).** Not available, so the migration ran on SQLite only.
- **Guess: `GET /{id}` of a suggestion (minor).** The request says only the list shows suggestions, so it answers 404.
- **Guess: recipe query filters (minor).** `mealEntries.*` filters read the plan, so the query builder hides suggestions there too.
- **Guess: recipe deletion (major).** It removes the meals of other people without a manager permission. The request is about the meal plan paths, so this stays as is.
- **Guess: place of an accepted meal (minor).** It goes into its list by meal type, like a new entry.
