# Work log: answering comments

- (minor) `dev/code-generation/main.py` types step failed: `json2ts` not installed, mise unavailable. Wanted `mise run dev:generate`. Installed json-schema-to-typescript 16.0.0 (the mise.toml pin) in a temporary folder inside the repo, removed afterwards.
- (minor) The generator then stopped at `pnpm lint --fix` (frontend `.nuxt` not prepared), and `user.ts` failed on a missing PRODUCTION variable. Ran the `routes` generator separately. TS files were not linted by ESLint.
- (minor) The generator reorders `__all__` in many schema `__init__.py` files and picks up unrelated drift in analytics.ts and meal-plan.ts. Reverted that noise; kept the generated comment types and added the three new schema exports in the existing order by script.
- (minor) 20 tests in test_nlp_parser.py fail for missing NLTK data, with and without this change.
- (minor) Running pytest with `-p no:logging` to shorten output broke two tests that use `caplog`; they pass without it.
- (minor) No PostgreSQL available: the migration was only run on SQLite (upgrade, downgrade, upgrade).
- (major, not fixed, older than this change) Saving a recipe with `"comments": []`, for instance from a copy loaded before the first comment, deletes all its comments, and now their answers too. Noticed when a test saved a stale recipe. Left as is; reported to the owner.
