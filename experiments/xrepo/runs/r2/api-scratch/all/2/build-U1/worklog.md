# Work log: U1

- **DEC-CLOCK, assert "replacing shiftbook.clock.now changes what the service regards as now"** (minor). No behavior in this unit depends on the current time, so there is nothing in the service to observe. Wanted: an observable time-dependent behavior. Source: own assumption. Did: tested that the fake clock replaces `clock.now()` and added a source scan (and assert) that no other module reads the time. The original assert should be re-covered by the signup unit.
- **DEC-API / DEC-ERRORS, unknown query parameter** (minor). "Bad query parameter" is 422, but it is not said whether an unknown one is bad. Source: own assumption. Did: ignored (FastAPI default); wrote it into DEC-API.
- **DEC-API, "no line breaks"** (minor). U+2028/U+2029 and unpaired surrogates are not control characters. Source: own assumption. Did: rejected them; wrote it into DEC-API.
- **DOM-PERSON, control characters in email** (minor). Not specified. Source: own assumption. Did: rejected them; wrote it into DOM-PERSON.
- **FND-APP, ASGI server** (minor). No server dependency is named, so the project cannot be served from its own lockfile. Source: nowhere. Did: added none; `uv run --with uvicorn uvicorn shiftbook.main:app`.
- **FND-APP, httpx** (minor). The current Starlette TestClient warns that httpx is deprecated in favour of httpx2. Source: elsewhere in the graph (FND-APP names httpx). Did: kept httpx; the warning shows in test runs.
- **`uv add`** (minor). Picked Python 3.14 for `>=3.13`, although the workstation is described as 3.13. Did: added `.python-version` with 3.13.
- **Lint and type checks** (minor). The repository had none configured. Source: own assumption. Did: ran ruff (check, format) and mypy through `uvx` with defaults; added no configuration.
- **PEOPLE-LIST, DEC-AUTH, deactivated people** (minor). Deactivation is not part of this unit. Did: the tests set `active = 0` directly in the database; the deactivation unit can use its route instead.
