# Work log

- **Code generation needs `json2ts`, which is not installed** (minor). `dev/code-generation/main.py` failed per module and then in `pnpm lint --fix`. Installed `json-schema-to-typescript` into a temporary folder in the repo, ran `nuxt prepare` for ESLint, removed the folder afterwards.
- **The schema export generator rewrote 8 unrelated `mealie/schema/*/__init__.py`** (minor). Import order in `__all__` changed without any schema change there. Wanted a no-op for untouched modules; reverted them by hand with `git checkout`.
- **My own mutation-check script was killed at the tool's 10 min limit and left one mutant in the source** (minor, caught). Verified every mutated line against the original, restored it, and reran in the background.
- **`pytest -k household` selects every test under `user_household_tests/`** (minor). I had used it in two node verifications, which then ran the whole file. Changed to `household_scoped`. `ursus check` cannot notice this; the existing `ursus-author` advice on test filters only covers filters that select nothing.
- **Full test run has 25 failures outside the meal plan** (minor): `test_nlp_parser.py` (20), `test_recipe_crud.py` (5). Compared against the base revision with a stash; not touched.
