# Work log

- **Code generation, TypeScript types (major).** Tried `uv run python dev/code-generation/main.py`. It failed: `json2ts` and the frontend dependencies are not installed. `pnpm install` then ran out of disk space (ENOSPC). Wanted a workstation with the frontend dependencies. I deleted the partial install, installed only `json-schema-to-typescript@15` in a temporary folder, and ran the types generator without its `pnpm lint --fix` step. ESLint did not run on `meal-plan.ts`, and the tool version can differ from the project's.
- **Stale generated types (minor).** `meal-plan.ts` did not have the types of earlier features (closed days, bin, shopping, summary). The regenerated file adds them too.
- **Types generator, `user` module (minor).** The generator reported `Failed Modules: user`. I did not change that schema, and `user.ts` stays as it was. I did not find the cause.
- **Schema export generator (minor).** It reordered the exports of eight `__init__.py` files that I did not touch, also after `ruff format`. I reverted those files and kept only `meal_plan/__init__.py`.
- **Route generator (minor).** `main.py routes` failed with "PRODUCTION Field required" until I set `PRODUCTION=false`.
- **Semgrep (minor).** Not installed. I ran it with `uvx semgrep`, with the cache in a temporary folder that I removed.
- **NLP parser tests (minor).** 20 tests in `test_nlp_parser.py` fail with `LookupError` (language data is missing on the workstation). The change does not touch the parser.
- **Guess: `replace` and suggestions (major).** The request says "everything on the days" is removed. The product notes say that a `replace` copy leaves suggestions, and that a suggestion counts for nothing. I followed the notes: template `replace` keeps suggestions. The owner should confirm this.
