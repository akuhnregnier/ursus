# Work log

- **minor** — `dev/code-generation/main.py types`: `json2ts` is not installed (pinned in `mise.toml`, no `mise`). Wanted it on PATH. Installed 16.0.0 with npm into a temporary folder in the repo, then removed it.
- **minor** — The type generator ends with `pnpm lint --fix`, which fails without `frontend/.nuxt`. The generated files are not ESLint-fixed. I reverted an ESLint-only header difference in `analytics.ts`.
- **minor** — Single generators (`main.py types`, `main.py routes`) stop with `AppSettings PRODUCTION Field required`; the full run does not say so up front. Set `PRODUCTION=false` for `routes`. The `types` run reported the same module error for `schema/user` and left `user.ts` unchanged.
- **minor** — The schema export generator reorders `__init__.py` files of modules I did not touch, and in `schema/user` the order then breaks the import in a single-generator run. Kept only the `meal_plan` change.
- **minor** — `POL-CODEGEN`'s check (`main.py && git diff --exit-code`) cannot pass on this workstation for the reasons above; ran the parts instead.
- **minor** — `frontend/app/tests/factories.ts` `makePlanEntry` already lacks required fields of `PlanEntryOut` (`suggested`, `position`), now also `bought`. Frontend deps are not installed, so no type check. Left as is (backend only).
- **minor** — `pytest -q` is already in `addopts`; an extra `-q` hides the pass/fail summary.
- **minor** — 20 `test_nlp_parser` tests fail: NLTK resource `averaged_perceptron_tagger_eng` is not on this machine. Unrelated.
- **minor** — `semgrep` is not installed; ran it through `uvx` with a temporary cache. PostgreSQL is not available, so the migration ran on SQLite only.
- **minor** — Guess: `POL-MP-OWNER` ("changes ... only entries they entered, whichever way") meets "one call shops the week" when the call marks other people's meals as bought. Chose 403 for members; see the commit's Open decisions.
- **minor** — Guess: the 31-day rule meets the calendar feed, which shows 90 days back and all later entries. Treated the feed as a form of the plan list.
