# Work log

- (minor) `ruff check .` (the `py:lint` task): 137 E501 errors in `tests/`. The count is the same without my change. I wanted a clean run. I checked `mealie/` and my test files only for clean results.
- (minor) `test_nlp_parser.py`: 20 tests fail with `LookupError` for missing NLTK tagger weights. They also fail without my change. I left them.
- (minor) `ruff format --check .` wants to reformat `CLAUDE.md`, `AGENTS.md` and the lat `SKILL.md`. Lat owns these files, so I left them.
- (minor) pytest `-q` output ended with log lines and no pass count that I could find. I relied on the exit code and the `FAILED`/`ERROR` lines.
