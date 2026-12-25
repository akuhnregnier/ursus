# Work log

- (major) Code generation for TypeScript types: `json2ts` is not installed (mise is unavailable) and `gen_ts_types.py` ends with `pnpm lint --fix`, which failed. That pnpm call also started an install into `.pnpm-store/` and `frontend/node_modules/` inside the repo. I wanted the generator to skip linting when the frontend is not set up. Did: installed json-schema-to-typescript 16.0.0 (the mise.toml version) into a temporary folder, ran the generator, reverted the header-only change to `analytics.ts`, removed the leftovers. The types are not eslint-formatted by the repo's tooling.
- (major) The next test run failed with "No space left on device": the volume had run out of inodes (not bytes), after my temporary npm install and the pnpm leftovers. The volume is shared with other mounts and had little headroom. Removed only what I had created.
- (minor) `gen_py_schema_exports.py` run without ruff's follow-up reorders `__all__`/imports in 8 unrelated `mealie/schema/*/__init__.py` files; reverted them and kept only `meal_plan`.
- (minor) The code generation needs `PRODUCTION=false` in the environment, otherwise settings validation fails with no hint in CLAUDE.md.
- (minor) Pre-existing test failures on this workstation: 20 in `test_nlp_parser.py` (NLTK data not installed) and `test_recipe_crud.py::test_read_update` (404, also without my change).
- (minor) Working around the inode limit by symlinking `tests/.temp` into /tmp causes 7 false failures (tests compare resolved paths). Removed the symlink and reran those files.
- (minor) The test database in `tests/.temp` survives between runs, so running the base revision after a new migration fails with "Can't locate revision"; delete `tests/.temp` first.
- (minor) The POL-CODEGEN check (`main.py && git diff --exit-code`) cannot run here: it needs json2ts and pnpm, and it rewrites unrelated files without ruff/eslint. Ran the generators one by one instead.
- (minor) My mutation-check script hit the command time limit and left one mutated line in the source; noticed it and restored the line before going on.
