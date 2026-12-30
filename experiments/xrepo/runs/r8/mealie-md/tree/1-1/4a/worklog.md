# Work log: foods clean-up

- (minor) Tried `dev/code-generation/main.py schema routes`; failed with "PRODUCTION Field required". Wanted it to run without mise. Set PRODUCTION=false from mise.toml's [env].
- (minor) Schema export also reordered `__all__` in six unrelated `__init__.py` files. Wanted only my change. Reverted those. While reverting with `git checkout mealie/schema` I also discarded my own edit in recipe_ingredient.py and had to redo it (my mistake).
- (minor) TypeScript generator needs `json2ts`, not installed. Installed json-schema-to-typescript 16.0.0 (version from mise.toml) into a temporary folder in the repo and removed it afterwards.
- (minor) TypeScript generator then failed at `pnpm lint --fix` (frontend dependencies not installed), after writing the files. Kept recipe.ts, reverted unrelated drift in analytics.ts and meal-plan.ts. recipe.ts is therefore generated but not ESLint-fixed.
