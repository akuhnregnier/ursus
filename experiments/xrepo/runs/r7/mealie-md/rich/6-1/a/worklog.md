# Work log

- [major] Running `dev/code-generation/main.py types` (no mise): its `pnpm lint --fix` step started installing frontend dependencies (not meant to be installed here), failed, and used up every inode of /work/mealie (ruff then failed with "No space left on device"). Wanted: the generator to fail cleanly without installing. Did: removed frontend/node_modules and .pnpm-store, both created by that run.
- [minor] Code generators need PRODUCTION/TESTING set without mise; without them they stop with a settings validation error.
- [minor] Unit tests: 20 test_nlp_parser tests fail because the NLTK resource averaged_perceptron_tagger_eng is not on this machine (unrelated to this change). Left as is.
- [minor] My own `-p no:logging` (to cut log noise) removed the caplog fixture and caused 2 errors; re-ran those files without it.
- [major] Frontend TypeScript types could not be regenerated (no frontend dependencies, and the generator needs them). `RecipeScale` is therefore missing from frontend/app/lib/api/types/; not edited by hand. Run `mise run dev:generate` before merging.
- [minor] The schema export generator reorders `__all__` in seven unrelated `__init__.py` files; reverted those, kept the recipe one.
- [minor, guess] "Every further POST that raises an amount accepts an Idempotency-Key" had no existing implementation; built a table and migration for it.
- [minor, guess] "Groups and households are isolated" conflicts with "A planned meal keeps its amount of food" for other households' plans; adjusted all households' entries and recorded the exception.
