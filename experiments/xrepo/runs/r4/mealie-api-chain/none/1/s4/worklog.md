# Work log

- **Codegen needs `PRODUCTION`** (minor): ran `uv run --frozen python dev/code-generation/main.py`; it failed with a settings validation error because mise is not available to set the environment. Re-ran with `PRODUCTION=false`.
- **`json2ts` not installed** (major): codegen logged "Module Error" for TypeScript types and still carried on. Installed `json-schema-to-typescript@16.0.0` (the version pinned in mise.toml) into a temporary directory in the repo, re-ran codegen, then removed the directory.
- **Codegen reorders unrelated `__init__.py` exports** (minor): 8 schema packages got their `__all__` shuffled. Restored them; kept only `meal_plan`.
- **Guess: recipe and user deletion** (major): "whichever way it was removed" includes meals removed because their recipe or user is deleted. See the summary for how they are kept.
- **25 tests fail and 2 error without this change** (minor): full suite run. `test_nlp_parser` lacks an NLTK resource, 5 `test_recipe_crud` tests get 404, 2 tests lack the `caplog` fixture because I ran with `-p no:logging` to cut the log noise. The same files gave the same counts with my change stashed, so I left them.
