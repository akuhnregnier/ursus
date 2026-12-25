# Work log

- (minor) Ran `alembic heads` / `revision --autogenerate` directly, because `mise` is not available. Alembic failed with a pydantic "PRODUCTION Field required" error, also with `TESTING=true`. Wanted: the settings the `mise` task provides. Did: set `PRODUCTION=false TESTING=true`.
- (minor) Ran `dev/code-generation/main.py` (the `dev:generate` task). TypeScript generation failed: `json2ts` is not installed (`mise` provides it), then `pnpm lint` failed on a missing `.nuxt/eslint.config.mjs`. Did: `pnpm nuxt prepare`, installed `json-schema-to-typescript@16.0.0` into a temporary `.tools/` in the repo (removed afterwards), ran the `types` generator again.
- (minor) The generator also changed files unrelated to this work: it reordered eight `mealie/schema/*/__init__.py` files and changed `types/meal-plan.ts`. Wanted: a diff for the new schemas only. Did: restored those files and added the three new names to `schema/household/__init__.py` by hand.
