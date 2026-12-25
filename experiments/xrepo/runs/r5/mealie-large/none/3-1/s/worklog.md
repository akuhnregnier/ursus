# Work log: cookbook copy

- **Codegen, routes step (minor).** `python dev/code-generation/main.py` failed on a missing `PRODUCTION` setting. I ran it with `PRODUCTION=false`.
- **Codegen, types step (major).** `json2ts` was not installed. The script logged an error for each module, then ran `pnpm lint --fix` with no files, which failed. The last error did not name the cause. I installed `json-schema-to-typescript@16.0.0` (the `mise.toml` version) in a temporary directory in the repo, then removed it. Lint also needed `pnpm exec nuxt prepare`.
- **Frontend dependencies (minor).** The task said they were not installed, but `frontend/node_modules` was there. The local pnpm (11.28.12) differs from the project pin (12.30.0) and only warned.
- **Codegen drift (minor).** The generators also changed files that have no relation to this task: import order in several `mealie/schema/*/__init__.py` files and missing meal plan copy types in `types/meal-plan.ts`. I reverted them.
- **Existing bug in cookbook create (major).** After 11 cookbooks with the same name in a group, the next one failed (`RuntimeError: No active exception to reraise`). Copies keep the original name by default, so I fixed it in `repository_cookbooks.py`. `update` has the same pattern; I did not change it.
- **Guess: `public` (minor).** The request takes over only description and filter, so a copy is not public.
- **Guess: default name (minor).** "Named after the original" means the same name, with no "(copy)" suffix.
