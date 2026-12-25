# Work log

1. **Alembic without env** (minor): `uv run alembic ... revision --autogenerate` failed with a settings validation error. Wanted it to run like the `mise` task. Set `PRODUCTION=false` and it worked.
2. **Codegen, schema exports** (minor): the generator reordered `__all__` in eight `mealie/schema/*/__init__.py` files that I did not touch. Wanted a diff for notices only. Restored them and added the notice entries to `household/__init__.py` by hand.
3. **Codegen, TypeScript types** (major): `json2ts` was not installed. Installed `json-schema-to-typescript` into a temporary folder in the repo, then removed it. The final `pnpm lint --fix` step still failed (`frontend/.nuxt/eslint.config.mjs` is missing), so the frontend lint did not run. The crash also stops the later generators, so I ran `data-paths` and `routes` separately.
4. **Codegen, stale frontend types** (minor): the generator also changed `meal-plan.ts` and `analytics.ts`, unrelated to this task. Restored them; `meal-plan.ts` appears to be stale on `main`.
5. **Backup restore** (major, fixed): `AlchemyExporter` converts date columns from a fixed list of names, so `until` came back as a string and restore failed. The new tests did not show it; the wider backup tests did, only when notices existed in the database. Added `until` to the list and added a guard test for date columns.
