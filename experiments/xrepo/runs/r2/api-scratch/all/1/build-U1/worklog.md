# Work log, U1

- DOM-PERSON: "something@something" does not say whether a second @ or control characters are allowed. Wanted an exact rule. Own assumption: exactly one @, no control characters; recorded in the node. Minor.
- POL-AUTH: says nothing about FastAPI's /redoc (public by default) or the capitals of "Bearer". Own assumption: /redoc off, scheme case-insensitive; recorded in the node. Minor.
- POL-ERRORS: trailing slashes not mentioned; FastAPI redirects them by default. Elsewhere in the node ("unknown path is 404"): no redirect; recorded. Minor.
- POL-ATOMIC vs POL-ERRORS: all checks of a write belong in its transaction, but the 401/403-before-422 order needs sign-in before body validation. Own assumption: sign in first, check again under the write lock (auth.transaction_as). Minor.
- PEOPLE-01, SHIFTS-01 (verification): the command selects one test function, so all of the node's asserts must sit in that function; easy to miss. Found by rereading the commands; moved the asserts. Minor.
- DEC-STACK: names httpx as dev dependency, but the current Starlette TestClient warns that httpx is deprecated in favour of httpx2. Followed the spec; one warning remains. Minor.
- No lint or type checker is configured and none is named in the spec. Own assumption: ran ruff through uvx, settings in pyproject.toml, no new dependency; no type check. Minor.
