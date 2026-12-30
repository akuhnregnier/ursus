# Work log: answering comments

- **major** Code generation (`dev/code-generation/main.py`): frontend types need `json2ts`, which is not installed. Installed the version pinned in `mise.toml` (16.0.0) from npm into a temporary folder in the repo, removed it afterwards. First run also needed `PRODUCTION=false`.
- **minor** The generator's final `pnpm lint --fix` fails without frontend dependencies and stops the run; ran the `data-paths` and `routes` generators separately. Frontend lint and type check were not run.
- **minor** The generator also produced changes unrelated to this work (stale `meal-plan.ts` types, a header in `analytics.ts`, reordered exports in other schema packages). Reverted those. `schema/recipe/__init__.py` is kept as generated, so it is reordered.
- **minor** `tests/integration_tests/user_recipe_tests/test_recipe_crud.py` fails at random with `-n 3` (404s), also without my change; 94/94 pass serially.
- **minor** New test households create recipes with comments switched off, so my first tests got 403.
- **guess, major** "Deleting never takes along what somebody else wrote" leaves open whether answers move up or an empty place stays. Chose move up.
- **guess, minor** "In the shape of a comment" (`user` with username and admin flag) pulls against "createdBy with exactly id and fullName". Kept the comment shape and widened the exception sentence in `docs/product/general.md`.
