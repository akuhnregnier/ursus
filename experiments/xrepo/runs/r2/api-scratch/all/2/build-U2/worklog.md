# Work log: U2

- What: repository lint/type checks (`uv run mypy shiftbook`). The project declares neither ruff nor mypy (no dependency, no config); only the `.ruff_cache`/`.mypy_cache` directories show they were used. `uv run mypy` picked up a mypy outside the venv and reported `fastapi` as not installed.
  Wanted: the check commands stated in pyproject.toml or the graph. Got from: own assumption.
  Did: `uvx ruff format --check .`, `uvx ruff check .`, `uv run --with mypy mypy shiftbook`. Minor.
- What: `ursus sync --code shiftbook tests` (the ursus-implement skill writes `ursus sync --code PATH...`). It read `tests` as the git range and failed with a `git rev-list` usage dump.
  Wanted: several paths after one `--code`, or a clear error. Got from: docs `cli.md#sync` (the flag is repeatable).
  Did: `ursus sync --code shiftbook --code tests`, which passed. Minor.
