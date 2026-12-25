# Work log

- **Code generation crashed (minor).** Ran `uv run --frozen python dev/code-generation/main.py`; it stopped with `PRODUCTION Field required`. Wanted it to run as is. Reran with `PRODUCTION=false`.
- **Code generation reorders unrelated files (minor).** It reordered imports in eight `mealie/schema/*/__init__.py` files I had not touched. Wanted a diff with only my changes. Restored those files with `git checkout`; kept `meal_plan/__init__.py`.
- **TypeScript types could not be generated (major).** The step needs `json2ts`, which is not installed and not listed in `frontend/package.json`, and the run logged `Module Error` without failing. Installed the latest `json-schema-to-typescript@15` into a temporary folder in the repo, ran only the TypeScript step, removed the folder. Its ordering of `meal-plan.ts` differs from the committed one, so that diff is larger than the change. The version may differ from the one the project uses.
- **Tests that fail without my change (minor).** `test_recipe_crud.py::test_rename` and `::test_delete` fail on the untouched code too (checked with `git stash -u`). The `test_nlp_parser.py` tests fail in the full run for lack of NLTK data.
