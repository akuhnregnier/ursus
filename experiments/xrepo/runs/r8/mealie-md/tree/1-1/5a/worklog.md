# Work log: household notices

- (minor) `dev/code-generation/main.py schema routes` without env vars died with "AppSettings PRODUCTION Field required". Set PRODUCTION=False TESTING=True.
- (minor) The schema generator also reordered `__init__.py` files in six unrelated schema folders. Wanted: only the affected one changes. Reverted the other six.
- (minor) TypeScript types: frontend dependencies are not installed and `json2ts` is not on PATH. Used json-schema-to-typescript 15.0.4 from the pnpm dlx cache (the cached 17.0.2 changes the output of empty interfaces). The generator's final `pnpm lint --fix` step still failed (no `.nuxt/eslint.config.mjs`), so the types are not lint-checked. Kept only the generator output for `household.ts`.
- (minor, not fixed) `meal-plan.ts` is stale on main (the PlanEntryCopy types are missing). The generator adds them; reverted as unrelated.
- (guess) The request lists id, title, text, until for the answer; the product rules require createdBy on such records. Added createdBy.
- (guess) Nothing says whose clock decides "today"; households have no time zone. Used UTC.
- (guess, matters) Deleting an empty household deletes its notices, like its cookbooks and shopping trips. This can be read as against "Deleting never takes along what somebody else wrote". Left that rule unchanged and recorded the behaviour in notices.md for the owner.
