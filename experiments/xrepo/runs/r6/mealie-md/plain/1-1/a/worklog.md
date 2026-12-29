# Work log

- **Code generation, TypeScript step (minor).** Ran `dev/code-generation/main.py`; `json2ts` was missing (normally provided by `mise`). Installed the pinned `json-schema-to-typescript@16.0.0` into a temporary folder in the repo, ran `nuxt prepare` so the ESLint step works, removed the folder afterwards. A first try with the latest version (17.x) produced formatting noise in all type files; wanted the pinned version to be discoverable from the generator's error.
- **Code generation, unrelated changes (minor).** The generator also reordered `__all__` in several schema `__init__.py` files and added missing meal plan copy types to `meal-plan.ts` (stale before this change). Reverted those files; kept only the output for this feature.
- **semgrep not installed (minor).** `py:semgrep` could not run (`semgrep`: no such file). Wrote the route so that the owner/manager check sits in the service and `forbidden()` is used, as the rules ask; not machine-checked.
- **NLP parser tests fail (minor).** 20 tests in `test_nlp_parser.py` fail in the wider run, all in the ingredient parser, which this change does not touch. Presumably the parser model is missing on this workstation; not verified.
- **PostgreSQL not available (minor).** Migration and the lock against two people finishing at once were only exercised on SQLite.
- **Guess (minor).** Rules say added text has at most 2000 / names 100 characters and is never cut off. A trip only copies existing list names and item texts, which have no limit today, so nothing is refused.
- **Guess (minor).** "What the product picks for removal" (confirm flag, 14 days) does not apply to finishing: the person picks the items by checking them.
