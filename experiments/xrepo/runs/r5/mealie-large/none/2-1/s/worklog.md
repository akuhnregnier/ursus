# Work log

- **Schema export codegen reorders files** (minor). `dev/code-generation/main.py schema` rewrote `__all__` order in 8 `__init__.py` files that I did not touch. Wanted a diff for the new names only. Reverted the unrelated files and kept the generator output for `schema/recipe`.
- **TS type codegen failed: no `json2ts`** (minor). The installed frontend dependencies do not include it, and `eslint` needed `nuxt prepare` first. Installed `json-schema-to-typescript` in a temporary directory in the repo, ran the generator, removed the directory.
- **Codegen failures look quiet** (minor). Without `json2ts`, each module logs an error, then `pnpm lint --fix` runs on the whole frontend. The last lines of output do not name the cause.
- **Codegen needs `PRODUCTION=false`** (minor). The `routes` generator stopped on a settings validation error without it.
- **Old drift in generated types** (minor). Codegen also changed `meal-plan.ts` (copy-plan types). Reverted it, because it is not part of this change.
- **`test_recipe_crud.py` fails with `-n 3`** (minor). The tests depend on order. It also fails without my change (3 to 5 failures per run). A serial run passes (94 tests).
