# Worklog U1

- **Task rules / repository**: the rules ask to follow the repository's conventions and run its own lint and type checks, but the repository starts empty and the brief names no lint or type tool. Source: own assumption. Did: added no lint/type configuration or dependency; ran `ruff` and `pyright` ad hoc with `uvx` using their defaults.
- **FND-SCAFFOLD**: points at DOM-OCCUPANCY, which the brief does not contain. Source: nowhere. Did: nothing needed in U1 (no loan behavior or date input here); test setup makes no use of fixed dates for loan behavior.
- **DEC-API**: "no endpoints beyond those the behaviors name" does not say whether FastAPI's built-in /docs, /redoc, /openapi.json and its trailing-slash redirects count. Source: own assumption. Did: disabled all of them, so those paths answer 404 not_found.
