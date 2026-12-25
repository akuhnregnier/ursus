# Work log

- (minor) Ran the code generator: `gen_py_schema_exports` only reordered `mealie/schema/*/__init__.py` (no new names). Wanted no noise. Reverted those files.
- (minor) The `routes` generator failed without `PRODUCTION=False`. Wanted it to run with defaults outside `mise`. Set the variable.
- (major) TypeScript types need `pnpm lint --fix`, but frontend deps are not installed and `pnpm install` failed with ENOSPC (it also put `.pnpm-store` inside the repo). Removed the leftovers, installed only json2ts in a temp dir, ran `gen_ts_types` with the lint step skipped, and kept only `meal-plan.ts`. That file is therefore not ESLint-formatted, and frontend lint/type checks did not run.
- (minor) The committed `meal-plan.ts` was already stale: it lacked the copy types, which the generator now adds along with `suggested`.
- (minor, guess) The request does not say whether reorder sees suggestions, what happens to suggestions in a `replace` copy, or whether recipe deletion counts as "removing a meal". Decided: reorder ignores them, `replace` keeps them, recipe deletion still removes entries. Documented in `docs/product.md`.
