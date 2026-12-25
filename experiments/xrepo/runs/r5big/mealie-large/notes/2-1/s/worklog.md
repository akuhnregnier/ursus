# Work log

- (major) The full code generator stopped at `pnpm lint --fix` (no frontend dependencies). The types step ran before it wrote no change, and the later steps (routes) did not run.
- (major) `pnpm install` in `frontend/` failed with ENOSPC. I removed the partial `.pnpm-store` and `frontend/node_modules` that it created.
- (minor) The schema export generator writes `__all__` in a different order than the committed files. I reverted the files that had only that change.
- (minor) `json2ts` was missing. I installed `json-schema-to-typescript` in a temporary directory in the repo, ran the types generator with the ESLint step skipped, and removed the directory. The new type lines did not get ESLint.
- (minor) The types run also changed `analytics.ts` and `meal-plan.ts` (stale or lint-only differences, not from this task). I reverted them.
- (minor) Five tests in `test_recipe_crud.py` fail with 404 with and without my change. `test_init_superuser` failed once in the large run and passed in a smaller run.
- (minor) New test households have comments switched off, so the older create call and the new reply call behave differently in tests.
- (guess) The rules say answers must not be readable without sign-in, and deletion must keep other people's text. I chose an empty place instead of moving answers up.
