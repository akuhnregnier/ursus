# Work log

- **minor**: `dev/code-generation/main.py types` needs `json2ts` and `pnpm lint`, which are not available without mise. Tried the generator, got "json2ts must be installed". Installed json-schema-to-typescript 16.0.0 (version from mise.toml) into a temporary folder in the repo, ran the generator, removed the folder. `pnpm lint --fix` still failed, so the types are unlinted.
- **minor**: The generators also rewrote files my change does not touch (`__all__` order in seven schema `__init__.py`, `analytics.ts`, `meal-plan.ts`; the latter was already out of date with the schemas). Reverted those and kept only `household.ts` and the household `__init__.py` (whose `__all__` order was reshuffled too).
- **minor**: The semgrep scan only looks at files tracked by git, so a first run skipped the new files. Staged them and ran it again (0 findings).
- **minor**: The full `tests/unit_tests` run has 20 failures (`test_nlp_parser`) that also happen without my change (checked with `git stash -u`). The two errors in that run came from my own `-p no:logging` flag, which removes `caplog`.
- **minor (guess)**: The rule for whole-list actions says "whoever made the list". Only the current owner is stored, so I took "made" to mean owner and wrote that into the rule.
- **minor (guess)**: The general rule that deleting never takes along what others wrote does not say what happens to household records when an empty household is deleted. Trips go with the household, like its cookbooks and integrations.
