# Work log

- (minor) Codegen: tried `uv run python dev/code-generation/main.py`. TypeScript step failed: `json2ts` not installed, `pnpm lint --fix` has no config (no `.nuxt`), and it needs `PRODUCTION=false`. Wanted a full run. Installed `json-schema-to-typescript` in a temporary folder in the repo, deleted it after. Kept the `recipe.ts` diff (only the new types), not linted.
- (minor) Codegen rewrote the `__all__` order in many `mealie/schema/*/__init__.py` files, and `ruff format` did not restore it. It also changed `analytics.ts` and `meal-plan.ts` (drift not from this work). Reverted these; added the two new names to `schema/recipe/__init__.py` by hand.
- (minor) Codegen for test routes exits 1 without `PRODUCTION=false`, and `mise.toml` (which sets it) cannot run here. Ran it with the variable set. Repo also sets warnings as errors, which caught a deprecated `Result.tuples()` call.
