# U3 worklog

- MEM-01 / DOM-MEMBER: a valid email may contain "/", which an ordinary path parameter cannot match (even as %2F); the brief does not address this. Source: own assumption that every valid email must be queryable. Did: custom path convertor in `kitpool/statements.py` that accepts any characters.
- LOAN-05 / FND-SCAFFOLD: the brief cites DOM-OCCUPANCY (what blocks an item after a return) but does not include it. Source: code (`_is_taken` in `kitpool/loans.py`). Did: left that rule unchanged and tested against it.
- Rules (lint and type checks): the repository configures no linter or type checker. Source: own assumption from the `.ruff_cache` and `.mypy_cache` directories. Did: ran ruff (check, format) and mypy with default settings via `uv run --with`, without adding dependencies.
- Rules (lint): current ruff defaults report RUF100 on the existing `# noqa: DTZ011` comments (2 from earlier units, 2 new ones following them). Source: code convention. Did: kept the comments; `ruff check --extend-select DTZ` is clean.
