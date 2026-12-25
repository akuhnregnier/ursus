# Work log

- (minor) Schema export generator reordered `__all__`/imports in 8 `mealie/schema/*/__init__.py` files, far beyond my change. Wanted a diff with only the new schemas. Restored them and added the four `ShoppingTrip*` entries to `household/__init__.py` by hand.
- (minor) `dev/code-generation/main.py routes` failed with "PRODUCTION Field required"; `mise` normally sets it. Ran with `PRODUCTION=false`.
- (minor) The type generator needs `json2ts` and `pnpm lint`; frontend dependencies are not installed. Installed `json-schema-to-typescript` into a temporary directory in the repo (removed afterwards). The final `pnpm lint --fix` step still failed, so the types are unlinted.
- (minor) The type generator also changed `meal-plan.ts` (already stale before my change) and `analytics.ts` (header only). Restored both; only `household.ts` is committed.
- (major) The type generator's `pnpm lint --fix` step silently made pnpm install dependencies into `.pnpm-store` and `frontend/node_modules`, which used up every inode of the disk; pytest then failed with 'No space left on device'. Wanted the generator not to install anything. Deleted both (and the generator's `openapi.json`), created by my run.
- (minor, guess) "Whoever made the list" may act on it as a whole, but lists only store an owner, which can be changed. Treated the owner as the maker.
- (minor) `tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py` has 20 failures (missing NLTK resource), the same with my change stashed.
