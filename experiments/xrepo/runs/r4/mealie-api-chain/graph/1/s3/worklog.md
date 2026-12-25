# Work log

- **Code generation without mise** (minor). `dev/code-generation/main.py` failed: it needs `PRODUCTION` set, `json2ts` (not installed) and `pnpm lint` with a prepared Nuxt (`frontend/.nuxt` missing). Wanted: one command that runs here. Did: installed `json-schema-to-typescript@16.0.0` (the version in mise.toml) from npm into a temporary folder in the repo, deleted it afterwards; ran the generators one by one with `PRODUCTION=false`.
- **Code generation noise** (minor). The schema export generator reordered eight `__init__.py` files I had not touched, and without the lint step `analytics.ts` changed one header line. Did: reverted these. So the POL-CODEGEN check (`main.py && git diff --exit-code`) cannot pass on this workstation, and the TypeScript lint did not run.
- **POL-MP-COUNT and closing** (minor, guess). Unclear whether `PUT /closed` "acts on several meals". Did: it answers `mealCount`, the planned meals it closed or opened.
- **POL-MP-STRETCH and the summary** (major, owner should look). The request names no maximum, the hard rule allows 31 days. Did: kept the rule, so a year cannot be summarized in one call.
- **Existing test failures** (minor). 20 `test_nlp_parser` tests (NLTK data missing) and 2 OIDC logging tests fail with and without my change.
