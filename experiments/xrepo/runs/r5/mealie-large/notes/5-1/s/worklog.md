# Work log

- (minor) Ran the code generator directly (no mise). It first failed with `PRODUCTION Field required`; set PRODUCTION=false as mise.toml does.
- (minor) The schema export generator reorders `__all__` in many unrelated `mealie/schema/*/__init__.py` (without `mise`, its ordering differs from what is committed). Reverted them and added only the notice exports to household/__init__.py by hand.
- (major) TypeScript generation failed: `json2ts` (a mise tool) is missing and `pnpm lint` needs `.nuxt`. Installed json-schema-to-typescript@16.0.0 into a temporary folder in the repo (removed afterwards) and ran `nuxt prepare`. Frontend dependencies turned out to be installed.
- (minor) Regeneration also changes `types/meal-plan.ts` (PlanEntryCopy* types missing in the committed file). Unrelated to this work, so reverted.
- (minor) Guessed: the request and the product rules differ slightly. The rules add `createdBy` to the answer and a 14-day default / 180-day limit for `until`; followed the rules.
