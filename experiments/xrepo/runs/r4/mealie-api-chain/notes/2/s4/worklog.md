# Work log

- (major) `uv run python dev/code-generation/main.py`: the TS type step ran `pnpm lint`, which began installing frontend dependencies into `./.pnpm-store` and `frontend/node_modules`. It failed and used up all inodes on the disk ("No space left on device" from ruff). Wanted: a clear "dependencies missing" error. Removed both directories (created by that run, gitignored).
- (minor) Code generation needs `PRODUCTION` set, else `AppSettings` fails validation. Ran with `PRODUCTION=false`.
- (minor) The schema generator reorders `__init__.py` files of unrelated packages (run without the `py:format` post step ordering). Kept only `mealie/schema/meal_plan/__init__.py`.
- (major) TS types need `json2ts` from the frontend dependencies, which are not installed. Installed `json-schema-to-typescript` into a temporary folder in the repo (removed afterwards) and skipped the `pnpm lint --fix` step. So `meal-plan.ts` is generated but not lint-formatted and its declaration order moved; an unrelated change to `analytics.ts` was reverted. CI or a full `mise run dev:generate` should confirm.
- (minor) `test_nlp_parser.py` fails here: the NLTK data is not installed (LookupError). Left out of the final run.
- (minor) `test_recipe_crud.py` fails under `-n 3` (tests depend on each other's order; `test_rename` and `test_delete` also fail without my change). Ran it serially: passes.
