# Work log

I wrote these entries at the end of the task, not at the moment each thing happened.

- **ursus new, decision category** (minor). I passed `--category data`. The CLI refused it and listed `"architecture", "stack" or 2 other candidates`, so two valid values were hidden. My batch script stopped halfway. I wanted the full list (or the values in `ursus new --help` next to the flag). I used `architecture` and ran the rest.
- **Graph contradicted the request** (minor). POL-MPCOPY said "No database migration ... is necessary". Undo needs stored state. I changed the policy and added DEC-MPUNDO-RECORD.
- **Request silent, guessed** (minor each). See "Open decisions" in the commit body. The least obvious ones: whether `skipped` includes week meals, what counts as "changed", and what undo does with entries whose recipe or owner is gone.
- **Schema generator** (minor). It reorders unrelated `mealie/schema/*/__init__.py` files. POL-MPCOPY warns about this; I reverted them.
- **Baseline test failures** (minor). 20 tests in `test_nlp_parser.py` fail with and without this change. I did not investigate the cause.
- **Missing tools** (minor). semgrep is not installed, so I did not run the authz/XSS rules. Frontend dependencies are not installed, so TypeScript types are not regenerated. No PostgreSQL, so the migration and undo ran on SQLite only.
