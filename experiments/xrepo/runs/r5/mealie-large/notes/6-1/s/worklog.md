# Work log

- (major) Code generation: tried `dev/code-generation/main.py`. The TypeScript step failed (`pnpm lint` and `json2ts` are not available, frontend dependencies are not installed). Wanted: generated `RecipeScale` type. Did: left `frontend/app/lib/api/types/` unchanged (no hand edits). Someone must run `mise run dev:generate` with frontend dependencies.
- (minor) Code generation: the schema export step reordered all `mealie/schema/*/__init__.py` files (unrelated churn). Did: restored them and added only the `RecipeScale` export to `recipe/__init__.py` by hand.
- (minor) Code generation: the route helper step failed with "PRODUCTION Field required". Did: ran `data-paths routes` with `PRODUCTION=false`.
- (minor) Tests: two reads of a recipe differed. Cause: an ingredient saved by PATCH without `referenceId` gets a new random id on each read (existing behaviour). Did: the tests send `referenceId`; did not change the behaviour.
- (minor) Tests: `test_recipe_crud.py` fails 1 to 5 tests under `-n 3`, also without this change (stash run). It passes serially (94 passed).
- (major) Product rules conflicted: "A planned meal keeps its amount of food" against "a request never changes what is outside the requester's scope" (meal plans of other households). Guessed: adjust all households' entries and record the exception in `general.md` and `meal-plan.md`. The owner should confirm.
