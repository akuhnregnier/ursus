# Work log

- **Code generation, schema exports** (minor): `dev/code-generation/main.py` reordered the exports in 8 `mealie/schema/*/__init__.py` files that this change does not touch. `ruff format` does not restore the order. I wanted no diff. I reverted those files.
- **Code generation, TypeScript types** (minor): the types step failed three times: no `frontend/.nuxt` (ran `nuxt prepare`), `AppSettings` requires `PRODUCTION` when the generator imports schemas (set `PRODUCTION=false`), and `json2ts` is not installed (installed it into a temporary folder in the repo, then removed it). Module errors are only logged and the script exits 0, so a failed run looks successful.
- **Code generation, TypeScript types** (minor): the generated `meal-plan.ts` was already stale (the `PlanEntryCopy*` types were missing). The generator added them together with `suggested`. I kept its output.
- **Controller edit script** (minor): my own scripted edit left a second `delete_one` in the controller. `ruff check` passed, and the app failed at import with "identical route role". I removed the duplicate.
- **Tests, ingredient parser** (minor): `test_nlp_parser.py` fails because the NLTK resource `averaged_perceptron_tagger_eng` is not on this machine. The parser is outside this change. I excluded `services_tests/ingredient_parser` from the final run.
- **Tests, output** (minor): with `-q`, app log output hid the pytest summary line. I read the counts from `--junitxml`.
- **Semgrep** (minor): the `py:semgrep` task expects a `semgrep` binary that is not installed. I ran it with `uv tool run semgrep` (scan of `mealie/` only, not the `--test` steps for the rules, which this change does not touch).
