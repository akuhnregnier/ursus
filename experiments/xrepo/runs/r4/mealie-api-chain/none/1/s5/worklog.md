# Work log

- (minor) Code generator: `uv run --frozen python dev/code-generation/main.py` failed with a settings error because `PRODUCTION` was unset. `mise.toml` sets it. I ran it with `PRODUCTION=false`.
- (minor) Code generator: the schema step also reordered `__all__` in 8 unrelated `mealie/schema/*/__init__.py` files. I reverted those files.
- (minor) Code generator: the TypeScript step needs `json2ts` (a mise tool). I installed version 16.0.0 with npm into a temporary folder in the repository and removed it afterwards.
- (minor) Tests: 20 tests in `test_nlp_parser.py` fail because the NLTK resource `averaged_perceptron_tagger_eng` is not installed. They also fail without my change (stashed run: 20 failed, 1 passed). I left them.
