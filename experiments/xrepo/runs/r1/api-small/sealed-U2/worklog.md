# Worklog, U2 (loans)

- DOM-MEMBER: the validity rules do not cover lone surrogates (JSON escape `\ud800`), which pass them
  but cannot be stored in SQLite (would be a 500). Source: own assumption, from DEC-INPUT/POL-ERRORS.
  Answered 422 invalid.
- DOM-MEMBER: does not say whether the 254-character limit applies before or after normalising.
  Source: own assumption. Applied to the normalised (stored) form.
- DEC-INPUT: the regex `^\d{4}-\d{2}-\d{2}$`, read as Python, also admits non-ASCII digits and a trailing
  newline. Source: own assumption. Matched `[0-9]` with `fullmatch`; both cases answer 422.
- Checks: the repository configures no lint rules and no type checker. Source: nowhere (the only hint is
  the ruff cache and `noqa` comments). Ran ruff with its defaults and mypy through `uvx` / `uv run --with`,
  without adding dependencies.
