# Work log: household notices

- **Codegen, TypeScript types (minor).** Ran `dev/code-generation/main.py`. `json2ts` was not installed and frontend dependencies are absent. I installed `json-schema-to-typescript@16.0.0` in a temporary folder in the repo, ran the step, then deleted the folder. The final `pnpm lint --fix` still failed (no `frontend/.nuxt/eslint.config.mjs`), so the types are not ESLint-checked.
- **Codegen, unrelated changes (minor).** The schema export step reordered `__all__` in 8 `__init__.py` files, and the types step changed `analytics.ts` and `meal-plan.ts` (the latter was out of date before this work). I restored those files. I added the notice exports to `mealie/schema/household/__init__.py` by hand. In `household.ts` I kept the generator output.
- **Alembic (minor).** Settings need `PRODUCTION=False` outside `mise`. My first codegen/migration runs left an unstamped `dev/data/mealie.db`, so `upgrade head` failed with "duplicate column name". I deleted that file (my run created it) and generated the migration against a temporary `DATA_DIR`.
- **Semgrep (minor).** `semgrep` is not installed and `uvx semgrep` did not finish within 100 s. `py:semgrep` did not run.
- **Guess: `createdBy` (minor).** The request lists `id, title, text, until`. The product rule requires `createdBy`, so responses have it too.
- **Guess: `until` (minor).** Past dates are accepted and the notice is not shown. `PUT` without `until` keeps the stored date. "Today" is the UTC date.
