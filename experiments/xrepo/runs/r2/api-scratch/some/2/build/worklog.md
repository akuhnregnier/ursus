# Work log: SIGNUP

- **POL-PROMOTE verification vs. scope** (major). It asserts that deactivation and raising places promote, but those routes are PEOPLE-DEACT and SHIFTS-CHANGE, outside SIGNUP (their `metadata.notes` say "built with the signup unit"; the task says SIGNUP only). Wanted: one consistent scope. Source: own assumption (the task wins). Did: no routes; put promotion into the one transaction wrapper every signup-affecting change goes through (`signups.change`), and tested the two cases by making the data change inside it. The two routes are therefore not proven.
- **Dependencies have no code** (minor). The brief lists PEOPLE-ADD, SHIFTS-PLAN and PLATFORM as things to rely on, with one line each for the first two. Source: elsewhere in the graph (`ursus context PEOPLE-ADD SHIFTS-PLAN`, `ursus context PLATFORM --subtree`). Did: built them.
- **DEC-AUTH assert needs GET /people** (minor). "GET /people on a fresh database is an empty list" needs PEOPLE-LIST, which is out of scope. Source: own assumption. Did: the test counts the rows of the people table instead.
- **No lint or type check in the repository** (minor). Source: own assumption. Did: added ruff and mypy (strict), recorded in FND-APP.
- **uv picked Python 3.14** (minor). The workstation is described as 3.13. Did: added `.python-version`.
- **FND-APP names httpx, Starlette deprecates it for its TestClient** (minor). Source: the graph. Did: kept httpx; the test run shows one deprecation warning.
- **DEC-API on a route without a body** (minor). "Unknown fields in a request body are invalid" does not say what POST /shifts/{id}/signup does with a body. Source: own assumption. Did: fields are 422; recorded in SIGNUP-TAKE.
- **DEC-API "line breaks"** (minor). Silent on U+2028/U+2029 and lone surrogates (which would otherwise end as a 500). Source: own assumption. Did: refused; recorded in DEC-API.
- **`ursus sync --code PATH...`** (minor). The ursus-implement skill's form `--code shiftbook tests` reads `tests` as a git range and fails with a git usage error. Source: `ursus sync --help` (the flag is repeated). Did: `ursus sync --code shiftbook --code tests`, which is ok.
