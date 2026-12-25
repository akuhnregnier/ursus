# Work log: suggested meals

- **`mise run dev:generate` (minor).** `mise` is not available. I ran `dev/code-generation/main.py` directly. It needs `PRODUCTION=false` from `mise.toml`, or the route generator fails on settings validation.
- **TypeScript type generation (major).** `json2ts` was not installed. I installed `json-schema-to-typescript@16.0.0` (the version in `mise.toml`) into a temporary folder in the repo, then removed it.
- **Lint step of the type generator (minor).** `pnpm lint --fix` failed because the frontend dependencies are incomplete. The generated `meal-plan.ts` did not get an ESLint pass. I did not run frontend lint or tests.
- **Generator noise (minor).** The schema generator reordered `__all__` in many `mealie/schema/*/__init__.py` files, and the type generator changed a header in `analytics.ts`. I reverted both.
- **`py:semgrep` (minor).** `semgrep` is not installed. I did not run these rules.
- **Existing test failures (minor).** Tests in `test_recipe_crud.py` and `test_nlp_parser.py` fail without my change too (24 failures in each run). The exact names in `test_recipe_crud.py` differ between runs.
- **Guess: order within a day (minor).** A user without manage permission can change the order within one day, also around other people's meals. The request names changes, moves to another day, and removals.
- **Guess: recipe deletion (major).** To delete a recipe also removes its meal plan entries, including other people's. The request limits the work to meal plan paths, so I did not change this.
