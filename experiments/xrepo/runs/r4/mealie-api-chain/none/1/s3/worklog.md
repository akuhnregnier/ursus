# Work log

- **Codegen, TypeScript types (minor).** `uv run --frozen python dev/code-generation/main.py types` failed for every module because `json2ts` was not installed. I installed `json-schema-to-typescript` with npm into a temporary `.codegen-tmp/` in the repo, ran the generator again, and removed the folder. The pnpm lint step of the generator ran (pnpm warns: 11.28.12 installed, 12.30.0 configured).
- **Codegen, schema exports (minor).** The `schema` generator also reordered imports in 8 `mealie/schema/*/__init__.py` files that I did not change. I reverted them and kept only `meal_plan/__init__.py`.
- **App import needs `PRODUCTION` (minor).** `uv run --frozen python -c "import mealie.app"` failed with `PRODUCTION Field required`. The `mise` environment normally sets it. I set `PRODUCTION=false` for codegen and tests.
- **Test output (minor).** `pytest -q` adds to the `-q` in `addopts`, so the pass/fail count line disappears. I first thought the run had crashed. I ran again without `-q`.
- **NLP parser tests (minor).** 20 tests in `test_nlp_parser.py` fail with `LookupError` on this workstation, also with my changes stashed. I left them.
