# 1 / build


**1. Bash** 
````
git status && git log --oneline | head && ls -la . .. /work/handoff; uv --version; python3 --version
````
<details><summary>result, 588 chars</summary>

````
On branch main
nothing to commit, working tree clean
607d5fe Initial commit
.:
total 8
drwxr-xr-x 3 root root 4096 Dec 22 15:42 .
drwxrwxrwt 4 root root   80 Dec 22 15:42 ..
drwxr-xr-x 8 root root 4096 Dec 22 15:42 .git

..:
total 12
drwxrwxrwt  4 root root   80 Dec 22 15:42 .
drwxr-xr-x 24 root root 4096 Dec 22 11:51 ..
drwxr-xr-x  2 root root 4096 Dec 22 15:42 handoff
drwxr-xr-x  3 root root 4096 Dec 22 15:42 shiftbook

/work/handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 22 15:42 .
drwxrwxrwt 4 root root   80 Dec 22 15:42 ..
uv 0.11.32 (x86_64-unknown-linux-gnu)
Python 3.13.18
````
</details>

The repository is empty apart from the initial commit, so I'm setting the conventions myself: a `src` layout with `uv`, ruff, strict mypy and pytest.


**2. Bash** 
````
mkdir -p src/shiftbook/routes tests
cat > pyproject.toml <<'EOF'
[project]
name = "shiftbook"
version = "0.1.0"
description = "Volunteer shifts for the neighbourhood kitchen"
readme = "README.md"
requires-python = ">=3.13"
dependencies = []

[build-system]
requires = ["uv_build>=0.11,<0.12"]
build-backend = "uv_build"

[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "W", "I", "UP", "B", "SIM", "RUF"]

[tool.mypy]
strict = true
files = ["src", "tests"]
plugins = ["pydantic.mypy"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"
filterwarnings = ["error"]
EOF
printf '.venv/\n__pycache__/\n*.pyc\n.pytest_cache/\n.mypy_cache/\n.ruff_cache/\n*.db\n*.sqlite3\n' > .gitignore
echo 3.13 > .python-version
touch README.md src/shiftbook/py.typed
echo '"""Shiftbook: volunteer shifts for the neighbourhood kitchen."""' > src/shiftbook/__init__.py
echo '"""HTTP endpoints."""' > src/shiftbook/routes/__init__.py

cat > src/shiftbook/errors.py <<'EOF'
"""The one shape every error takes."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

_STATUS = {
    "unauthorized": 401,
    "forbidden": 403,
    "not_found": 404,
    "invalid": 422,
    "email_taken": 409,
    "already_signed_up": 409,
    "overlap": 409,
    "started": 409,
    "too_late": 409,
    "too_few_places": 409,
    "swap_void": 409,
}


class ApiError(Exception):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def _response(status: int, code: str, message: str) -> JSONResponse:
    # Messages can echo client input, which may not be encodable as UTF-8.
    message = message.encode("utf-8", "replace").decode("utf-8")
    headers = {"WWW-Authenticate": "Bearer"} if status == 401 else None
    return JSONResponse({"error": {"code": code, "message": message}}, status, headers)


async def _api_error(_: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, ApiError)
    return _response(_STATUS[exc.code], exc.code, exc.message)


async def _validation_error(_: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, RequestValidationError)
    problems = [
        f"{'.'.join(str(part) for part in error['loc'])}: {error['msg']}" for error in exc.errors()
    ]
    return _response(422, "invalid", "; ".join(problems))


async def _http_error(_: Request, exc: Exception) -> JSONResponse:
    """Errors raised by the framework itself: unknown path, wrong method, unreadable body."""
    assert isinstance(exc, HTTPException)
    if exc.status_code in (404, 405):
        return _response(404, "not_found", "There is nothing at this address.")
    return _response(422, "invalid", str(exc.detail))


async def _crash(_: Request, __: Exception) -> JSONResponse:
    return _response(500, "internal_error", "Something went wrong o
... [61495 more characters]
````
<details><summary>result, 605 chars</summary>

````
 + annotated-doc==0.0.7
 + annotated-types==0.8.0
 + anyio==4.16.0
 + click==8.5.1
 + fastapi==0.168.4
 + h11==0.16.0
 + idna==3.22
 + opentelemetry-api==1.46.2
 + pydantic==2.14.4
 + pydantic-core==2.50.5
 + shiftbook==0.1.0 (from file:///work/shiftbook)
 + starlette==1.11.2
 + typing-extensions==4.16.0
 + typing-inspection==0.4.5
 + uvicorn==0.58.0
 + httpx==0.29.0
 + iniconfig==2.3.1
 + librt==0.17.0
 + mypy==2.5.0
 + mypy-extensions==1.2.0
 + packaging==26.4
 + pathspec==1.1.1
 + pluggy==1.7.0
 + pygments==2.21.1
 + pytest==9.2.0
 + ruff==0.17.8
 ~ shiftbook==0.1.0 (from file:///work/shiftbook)
````
</details>

**3. Bash** 
````
uv run pytest 2>&1 | tail -40; uv run ruff check; uv run ruff format; uv run mypy; cat pyproject.toml | head -20
````
<details><summary>result, 2256 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
ImportError while loading conftest '/work/shiftbook/tests/conftest.py'.
tests/conftest.py:8: in <module>
    from fastapi.testclient import TestClient
.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: in <module>
    from starlette.testclient import TestClient as TestClient  # noqa
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.13/site-packages/starlette/testclient.py:40: in <module>
    warnings.warn(
E   starlette.exceptions.StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
E501 Line too long (101 > 100)
  --> src/shiftbook/routes/people.py:70:101
   |
68 |             """INSERT INTO people (name, email, email_key, role, token_hash, calendar_key)
69 |                VALUES (?, ?, ?, ?, ?, ?)""",
70 |             (new.name, new.email, email_key, new.role, hash_token(token), secrets.token_urlsafe(32)),
   |                                                                                                     ^
71 |         )
72 |     assert cursor.lastrowid is not None
   |

Found 1 error.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
3 files reformatted, 19 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/conftest.py:44: error: Returning Any from function declared to return "Response"  [no-any-return]
Found 1 error in 1 file (checked 21 source files)
[project]
name = "shiftbook"
version = "0.1.0"
description = "Volunteer shifts for the neighbourhood kitchen"
readme = "README.md"
requires-python = ">=3.13"
dependencies = [
    "fastapi>=0.168.4",
    "uvicorn>=0.58.0",
]

[build-system]
requires = ["uv_build>=0.11,<0.12"]
build-backend = "uv_build"

[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "W", "I", "UP", "B", "SIM", "RUF"]
````
</details>

Starlette's test client now deprecates `httpx` in favour of `httpx2`, and my warnings-as-errors setting caught it. I'll check what that package is before adding it.


**4. Bash** 
````
curl -s https://pypi.org/pypi/httpx2/json | python3 -I -c 'import json,sys; i=json.load(sys.stdin)["info"]; print(i["version"], i["summary"], i["author_email"], i["project_urls"])'; grep -n -B3 -A8 'httpx2' .venv/lib/python3.13/site-packages/starlette/testclient.py | head -30
````
<details><summary>result, 1282 chars</summary>

````
2.18.1 The next generation HTTP client. Tom Christie <tom@tomchristie.com> {'Changelog': 'https://github.com/pydantic/httpx2/blob/main/src/httpx2/CHANGELOG.md', 'Homepage': 'https://github.com/pydantic/httpx2', 'Source': 'https://github.com/pydantic/httpx2'}
23-from starlette.websockets import WebSocketDisconnect
24-
25-if TYPE_CHECKING:
26:    import httpx2 as httpx
27-else:
28-    try:
29:        import httpx2 as httpx
30-    except ModuleNotFoundError:  # pragma: no cover
31-        try:
32-            import httpx
33-        except ModuleNotFoundError:
34-            raise RuntimeError(
35:                "The starlette.testclient module requires the httpx2 package to be installed.\n"
36-                "You can install this with:\n"
37:                "    $ pip install httpx2\n"
38-            ) from None
39-        else:
40-            warnings.warn(
41:                "Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.",
42-                StarletteDeprecationWarning,
43-                stacklevel=2,
44-            )
45-
46-_PortalFactoryType = Callable[[], AbstractContextManager[anyio.from_thread.BlockingPortal]]
47-
48-ASGIInstance = Callable[[Receive, Send], Awaitable[None]]
49-ASGI2App = Callable[[Scope], ASGIInstance]
````
</details>

It's legitimate: Starlette imports it itself, and it's published by Pydantic. I'll switch to it, fix the two lint findings, and log the detour.


**5. Bash** 
````
export UV_NO_PROGRESS=1
uv remove --dev httpx 2>&1 | tail -3; uv add --dev httpx2 2>&1 | tail -5
sed -i 's/^from httpx import Response$/from httpx2 import Response/' tests/conftest.py tests/test_swaps.py
python3 - <<'EOF'
p='src/shiftbook/routes/people.py'
s=open(p).read()
s=s.replace('    email_key = new.email.casefold()\n','    email_key = new.email.casefold()\n    calendar_key = secrets.token_urlsafe(32)\n')
s=s.replace('hash_token(token), secrets.token_urlsafe(32)),','hash_token(token), calendar_key),')
open(p,'w').write(s)
p='tests/test_people.py'
s=open(p).read()
s=s.replace('from pathlib import Path\n','import json\nfrom pathlib import Path\n').replace('    import json\n\n','')
open(p,'w').write(s)
EOF
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

## Test client wants `httpx2`, not `httpx` (minor)
- Tried: `uv add --dev httpx` for FastAPI's `TestClient`, with pytest set to treat warnings as errors.
- Happened: the test run failed at import with `StarletteDeprecationWarning: ... install httpx2 instead`.
- Wanted: the usual FastAPI test setup to work without warnings.
- Did: checked `httpx2` on PyPI (Pydantic's repository, imported by Starlette itself) and replaced `httpx` with it.
EOF
uv run ruff check; uv run ruff format; uv run mypy; uv run pytest 2>&1 | tail -30
````
<details><summary>result, 1699 chars</summary>

````
 - httpcore==1.0.9
 - httpx==0.29.0
 ~ shiftbook==0.1.0 (from file:///work/shiftbook)
Installed 4 packages in 6ms
 + httpcore2==2.18.1
 + httpx2==2.18.1
 ~ shiftbook==0.1.0 (from file:///work/shiftbook)
 + truststore==0.10.5
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
F841 Local variable `calendar_key` is assigned to but never used
  --> src/shiftbook/routes/people.py:64:5
   |
62 |     token = secrets.token_urlsafe(32)
63 |     email_key = new.email.casefold()
64 |     calendar_key = secrets.token_urlsafe(32)
   |     ^^^^^^^^^^^^
65 |     with db.write() as conn:
66 |         if conn.execute("SELECT 1 FROM people WHERE email_key = ?", (email_key,)).fetchone():
   |
help: Remove assignment to unused variable `calendar_key`
   |
63 |     email_key = new.email.casefold()
   -     calendar_key = secrets.token_urlsafe(32)
64 +     secrets.token_urlsafe(32)
65 |     with db.write() as conn:
   |
note: This is an unsafe fix and may change runtime behavior

Found 1 error.
1 unsafe fix available with `--fix --unsafe-fixes`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
22 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 21 source files
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
...........................................................              [100%]
59 passed in 1.04s
````
</details>

All 59 tests and mypy pass. One lint error remains, because the formatter had rewrapped the line my patch was meant to replace. I'll fix it, then start the real server and exercise it end to end.


**6. Bash** 
````
export UV_NO_PROGRESS=1
python3 - <<'EOF'
p='src/shiftbook/routes/people.py'
s=open(p).read()
assert s.count('secrets.token_urlsafe(32),') == 1
s=s.replace('secrets.token_urlsafe(32),','calendar_key,')
open(p,'w').write(s)
EOF
uv run ruff check && uv run ruff format --check && uv run mypy && uv run pytest 2>&1 | tail -5
d=$(mktemp -d -p /work/shiftbook); SHIFTBOOK_DB=$d/s.db SHIFTBOOK_TOKEN=smoke uv run uvicorn shiftbook.main:app --port 8765 >$d/log 2>&1 & 
sleep 3
H='Authorization: Bearer smoke'; B=http://127.0.0.1:8765
T=$(curl -s -H "$H" -H 'Content-Type: application/json' -d '{"name":"Ada","email":"a@example.org","role":"volunteer"}' $B/people | python3 -I -c 'import json,sys;print(json.load(sys.stdin)["token"])')
curl -s -H "$H" -H 'Content-Type: application/json' -d '{"title":"Soup kitchen","starts_at":"2026-12-24T18:00:00Z","ends_at":"2026-12-24T20:00:00Z","places":2}' $B/shifts; echo
curl -s -X POST -H "Authorization: Bearer $T" $B/shifts/1/signup; echo
U=$(curl -s -H "Authorization: Bearer $T" $B/me/calendar | python3 -I -c 'import json,sys;print(json.load(sys.stdin)["url"])')
curl -s $B$U; curl -s -H "$H" $B/digest; curl -s -H "$H" "$B/hours?month=2026-12"; echo; curl -s $B/shifts; echo
kill %1; wait; grep -ci error $d/log; rm -rf "$d"; git status --short
````
<details><summary>result, 1642 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
22 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 21 source files
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
...........................................................              [100%]
59 passed in 1.22s
{"id":1,"title":"Soup kitchen","starts_at":"2026-12-24T18:00:00Z","ends_at":"2026-12-24T20:00:00Z","places":2,"taken":0,"waiting":0}
{"id":1,"shift_id":1,"person_id":1,"status":"confirmed"}
BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Shiftbook//EN
CALSCALE:GREGORIAN
X-WR-CALNAME:My kitchen shifts
BEGIN:VEVENT
UID:shift-1-person-1@shiftbook
DTSTAMP:20261222T154546Z
DTSTART:20261224T180000Z
DTEND:20261224T200000Z
SUMMARY:Soup kitchen
END:VEVENT
END:VCALENDAR
Thu 24 Dec 18:00 Soup kitchen: 1 place free
[{"person_id":1,"name":"Ada","hours":0.0}]
{"error":{"code":"unauthorized","message":"Send your personal token as 'Authorization: Bearer <token>'. GET / explains how."}}
[1]+  Exit 143                SHIFTBOOK_DB=$d/s.db SHIFTBOOK_TOKEN=smoke uv run uvicorn shiftbook.main:app --port 8765 > $d/log 2>&1
0
?? .gitignore
?? .python-version
?? README.md
?? pyproject.toml
?? src/
?? tests/
?? uv.lock
````
</details>

The server works end to end. The work log also needs the points where I had to guess, so I'll add those and then commit.


**7. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'

## Guesses about the request
I settled these while designing and wrote them up together before committing, not one at a time.

Format: what was open -> what I did (how much it mattered).

- "New people shouldn't feel lost" names no feature -> plain-text guide at `GET /`, `GET /me`, a hint in the 401 message (major).
- "See whom the kitchen can count on" names no feature or audience -> coordinator-only track record on `GET /people`; drop-outs not counted (major).
- "People can always drop out" vs. the 24-hour rule -> the 24-hour rule applies to confirmed places; waiting entries can always be left (major).
- Whether the setup token is a person -> it is not; signup, swaps and calendar answer 403 (minor).
- Whether waiting counts as "signed up" for the overlap rule -> only confirmed places block (minor).
- Promotion and removal after a shift started -> no promotion; coordinators may still remove, to correct hours (minor).
- Swaps in the last 24 hours -> allowed, since only "not started" is required (minor).
- No error code fits a crash or a wrong method -> `internal_error` (500), and `not_found` (404) for wrong methods (minor).
EOF
git add -A && git commit -qm "Add Shiftbook, the volunteer shift service

HTTP API for people, shifts, signups with a waiting list, swaps, hours,
personal calendar feeds and the weekly digest, stored in SQLite.
````
<details><summary>result, 1380 chars</summary>

````
c239e8d Add Shiftbook, the volunteer shift service
 .gitignore                       |   8 +
 .python-version                  |   1 +
 README.md                        |  40 +++
 pyproject.toml                   |  38 +++
 src/shiftbook/__init__.py        |   1 +
 src/shiftbook/auth.py            |  86 ++++++
 src/shiftbook/booking.py         | 123 ++++++++
 src/shiftbook/db.py              |  82 +++++
 src/shiftbook/errors.py          |  66 ++++
 src/shiftbook/fields.py          |  31 ++
 src/shiftbook/guide.py           |  31 ++
 src/shiftbook/ical.py            |  57 ++++
 src/shiftbook/main.py            |  39 +++
 src/shiftbook/py.typed           |   0
 src/shiftbook/routes/__init__.py |   1 +
 src/shiftbook/routes/calendar.py |  48 +++
 src/shiftbook/routes/people.py   | 137 +++++++++
 src/shiftbook/routes/reports.py  |  72 +++++
 src/shiftbook/routes/shifts.py   | 203 +++++++++++++
 src/shiftbook/routes/swaps.py    | 136 +++++++++
 src/shiftbook/times.py           |  34 +++
 tests/conftest.py                | 107 +++++++
 tests/test_people.py             | 138 +++++++++
 tests/test_reports.py            |  66 ++++
 tests/test_shifts.py             | 152 ++++++++++
 tests/test_swaps.py              | 116 ++++++++
 uv.lock                          | 629 +++++++++++++++++++++++++++++++++++++++
 27 files changed, 2442 insertions(+)
607d5fe Initial commit
````
</details>

I built Shiftbook as described in your request and committed it as a single commit (`c239e8d`). It covers people and tokens, shifts, signups with an automatic waiting list, swaps, hours, calendar feeds and the digest. Run instructions are in `README.md`.

**Checks**
- `pytest`: 59 passed.
- `ruff check` and `ruff format --check`: clean.
- `mypy` (strict, source and tests): no issues in 21 files.
- A short run on a real `uvicorn` server: adding a person, planning a shift, signing up, the calendar feed, the digest, hours and the unauthorised error all behaved.

**Decisions to check first**
- **New people:** `GET /` is a plain-text getting-started guide that needs no token, and `GET /me` shows who you're signed in as.
- **Whom you can count on:** for coordinators only, `GET /people` also shows shifts worked, hours worked, last shift worked and upcoming shifts. I don't count drop-outs, because volunteering is voluntary.
- **The 24-hour rule:** volunteers can't give up a confirmed place in the last 24 hours, but can still leave a waiting list. This also binds someone who has just been moved up from the waiting list, even though they may not know yet, since nothing notifies them.
- **Swaps:** these are allowed until the shift starts, including in the last 24 hours. A swap can therefore take someone off a shift without a coordinator, though someone else takes the place.

**Other choices**
- The setup token isn't a person, so it can't sign up, swap or have a calendar. Add yourself with `POST /people`.
- Only confirmed places count as overlapping, so you can wait for two shifts at the same time.
- Nobody is moved up into a shift that has started. Coordinators can still remove someone afterwards to correct the hours.
- Times in the digest are UTC, so the hallway board will be off from local time wherever local time differs.
- A wrong method on a real address answers 404 `not_found`. An unexpected crash answers 500 with `internal_error`, a code I added because none of yours fits.

**Before going live**
- Serve it over HTTPS.
- Keep the server's access log private, because calendar addresses appear in it.
- A leaked calendar address or personal token can't be replaced; deactivating the person is the only way to cut it off.

I used `httpx2` for the tests because the web framework's test client now warns against `httpx`. That and my guesses about the request are in `/work/handoff/worklog.md`; I wrote the guesses up together before committing rather than as each came up.
