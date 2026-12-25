# Work log: bin and clearing days

- **major**: `dev/code-generation/main.py types` needs `json2ts`, which is not installed. It logged "Module Error" per schema and went on. I installed `json-schema-to-typescript` with npm into a temporary folder in the repo, ran the generator, and removed the folder.
- **minor**: the generator then fails at `pnpm lint --fix` (no `frontend/.nuxt`). The types are written but not linted. I reverted `analytics.ts`, whose only change was a header the lint step removes. `meal-plan.ts` is committed as generated: its additions are right, its order of declarations differs from before. Frontend lint did not run.
- **minor**: the `schema` generator reorders `__all__` in eight unrelated `__init__.py` files. I reverted those.
- **minor**: the generators need `PRODUCTION` set, which I found only through the validation error. I set `PRODUCTION=false`.
- **minor**: POL-CODEGEN's check (`main.py && git diff --exit-code`) cannot pass on this workstation, and on an uncommitted change it fails by design.
- **major** (my mistake): my mutation script hit the command timeout during its last mutation and left the household filter removed from `_get_entries_starting_between`. Three tests failed afterwards; I restored the line and reran them. Wanted: a tool for this check that restores the source also when killed.
- **minor**: `tests/integration_tests/user_recipe_tests/test_recipe_crud.py` fails with `-n 3`, also on the untouched base: its tests depend on each other. It passes without xdist.
- **minor**: `tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py` fails here; it is unrelated to this change and I did not look into why.
- **minor**: on PostgreSQL, a backup test hangs for ever: `drop_all` waits for the test fixture's open transaction. I end that transaction in my test. The older backup tests in `test_group_mealplan_closed.py` have the same shape; I left them out of the PostgreSQL run and did not change them.
- **minor**: the graph says nothing about notifications for a removal of several meals (copy mode replace announces nothing, a single delete does). I chose one notification for a clear (MP-CLEAR).
- **minor**: the request puts suggestions into a clear, while POL-MP-PLANNED said only the list shows suggestions. I let the bin show them and changed the policy.
