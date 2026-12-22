# U1 worklog

- DEC-STACK / FND-SCAFFOLD: `requires-python >=3.13` lets uv choose a newer interpreter (it
  built the venv with 3.14), while DEC-STACK says Python 3.13. Source: own assumption.
  Added `.python-version` = 3.13.
- DEC-INPUT: "a path {id} must be an integer" does not say which spellings count (`+1`, `1.0`,
  `1_0`, `007`); pydantic's lax int takes the first three. Source: own assumption. Accept ASCII
  digits only, at most 19 characters.
- DEC-API: "no endpoints beyond those the behaviors name" does not mention FastAPI's /docs,
  /redoc, /openapi.json or the trailing-slash redirect (307). Source: own assumption. All are
  off and answer 404 not_found.
- EQUIP-02: nothing says whether the `category` query value is stripped or length-checked.
  Source: the node's "exact match" constraint plus own assumption. Used as sent; an empty or
  unmatched value returns [].
- POL-AUTH: the encoding of a non-ASCII KITPOOL_STAFF_KEY is not given. Source: own
  assumption. Header bytes are compared with the key's UTF-8 bytes.
- DEC-STORAGE: its verification is a test in tests/test_loans.py, which belongs to a later unit,
  so it cannot be run now although the constraint binds the writes of this unit. Source:
  nowhere. Followed the statement (BEGIN IMMEDIATE); no test of locking yet. Minor.
- Tooling: the repository has no lint or type-check setup, and DEC-STACK lists the dev
  dependencies without one. Ran `uvx ruff check` and `uvx ruff format` with default settings,
  added no dependency; no type check run. Minor.
