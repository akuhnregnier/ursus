# Work log

- **Codegen without frontend deps (minor).** `dev/code-generation/main.py` ends the type step with `pnpm lint --fix`, which fails without `node_modules`, and needs `json2ts`, which was not installed. Wanted: a way to generate without the frontend. Did: installed `json-schema-to-typescript@16.0.0` into a temporary folder in the repo, removed it afterwards, and kept the unlinted output of `meal-plan.ts`.
- **Codegen noise (minor).** A full run reorders many unrelated `mealie/schema/*/__init__.py` files and changes `analytics.ts`. Reverted those. So the POL-CODEGEN check (`main.py && git diff --exit-code`) cannot pass on this machine, also for reasons unrelated to a change.
- **Route generator needs env (minor).** It failed with "PRODUCTION Field required"; ran with `PRODUCTION=false TESTING=true`.
- **Test output (minor).** The app's log lines bury pytest's summary, and `-p no:logging` with stderr hidden printed nothing. Used `--junitxml` or a log file.
- **NLP parser tests (minor).** 20 of 21 in `test_nlp_parser.py` fail here, also without my change (stashed and reran).
- **Own mistake (minor).** A mutation run hit the 590 s tool timeout and was killed before restoring `repository_meals.py`. Found the leftover break by grep, restored it, ran the remaining mutations.
- **Guess: suggestions on closed days (major).** POL-MP-PLANNED said acting on a suggestion stays possible; the request says nothing changes on closed days and names "accepted". Closed days now cover suggestions, and the policy says so.
- **Guess: 409 vs 403 (minor).** POL-MP-OTHERS demanded 403; on closed days the answer is now 409.
- **Guess: indirect changes (major).** The request says "whichever way it is tried": deleting a recipe or user and moving a user to another household are refused when a closed day would change.
- **Guess: summary length (major).** The request names no limit; POL-MP-RANGE (hard, covers later features) limits it to 31 days, so no yearly "what we eat most".
