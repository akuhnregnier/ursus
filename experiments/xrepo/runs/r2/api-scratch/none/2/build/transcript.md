# 2 / build


**1. Bash** 
````
cd /work/shiftbook; ls -la; git log --oneline | head; ls /work /work/handoff; cat *.md pyproject.toml 2>/dev/null; uv --version
````
<details><summary>result, 242 chars</summary>

````
total 8
drwxr-xr-x 3 root root 4096 Dec 22 17:41 .
drwxrwxrwt 4 root root   80 Dec 22 17:41 ..
drwxr-xr-x 8 root root 4096 Dec 22 17:41 .git
6c8fb50 Initial commit
/work:
handoff
shiftbook

/work/handoff:
uv 0.11.32 (x86_64-unknown-linux-gnu)
````
</details>

**2. Bash** 
````
cd /work/shiftbook; git show --stat HEAD; git ls-files; git config -l; ls ~/.claude 2>/dev/null; python3 --version
````
<details><summary>result, 1232 chars</summary>

````
commit 6c8fb50cdff0ac0d875c1b0a45d32ab7fddc32db
Author: Dev <dev@localhost>
Date:   Tue Dec 22 17:41:02 2026 +0000

    Initial commit
filter.lfs.process=git-lfs filter-process --skip
filter.lfs.required=true
filter.lfs.clean=git-lfs clean -- %f
filter.lfs.smudge=git-lfs smudge --skip -- %f
user.name=Claude
user.email=noreply@anthropic.com
user.signingkey=/home/claude/.ssh/commit_signing_key.pub
gpg.format=ssh
gpg.ssh.program=/tmp/code-sign
commit.gpgsign=true
http.proxyauthmethod=basic
core.checkstat=minimal
core.trustctime=false
push.negotiate=true
core.repositoryformatversion=0
core.filemode=true
core.bare=false
core.logallrefupdates=true
user.name=Dev
user.email=dev@localhost
commit.gpgsign=false
credential.interactive=false
url.https://github.com/.insteadof=git@github.com:
url.https://github.com/.insteadof=ssh://git@github.com/
backups
cache
environment-manager
file-history
launcher-settings.json
plugins
policy-limits.json
policy-limits.json.signature.json
policy-limits.json.stamp.json
projects
remote-settings.json
remote-settings.json.synced-at
rm-guard
session-env
session-start-setup-script-failure.sh
sessions
shell-snapshots
skills
stop-hook-git-check.sh
user-prompt-submit-reply-reminder.py
Python 3.13.18
````
</details>

**3. Bash** 
````
mkdir -p /work/shiftbook/shiftbook/routes /work/shiftbook/tests
cd /work/shiftbook
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **No conventions to follow (minor).** Tried to read the repository's layout, lint and type setup; it holds only an empty "Initial commit". Wanted existing conventions and checks. Chose uv, a flat `shiftbook/` package, pytest, ruff and mypy (strict).
EOF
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

[tool.uv.build-backend]
module-root = ""

[tool.pytest.ini_options]
testpaths = ["tests"]

[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "W", "I", "UP", "B", "SIM"]

[tool.ruff.lint.flake8-bugbear]
extend-immutable-calls = ["fastapi.Depends", "fastapi.Query", "fastapi.Path"]

[tool.mypy]
strict = true
files = ["shiftbook", "tests"]
plugins = ["pydantic.mypy"]
EOF
printf '__pycache__/\n.venv/\n*.db\n*.sqlite\n.pytest_cache/\n.mypy_cache/\n.ruff_cache/\n' > .gitignore
echo 3.13 > .python-version
touch README.md shiftbook/__init__.py
echo '"""HTTP routes, one module per area."""' > shiftbook/routes/__init__.py

cat > shiftbook/errors.py <<'EOF'
"""One error shape for everything: {"error": {"code": ..., "message": ...}}."""

import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

log = logging.getLogger("shiftbook")


class ApiError(Exception):
    status = 409

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


class Unauthorized(ApiError):
    status = 401

    def __init__(self) -> None:
        super().__init__("unauthorized", "A valid bearer token is required.")


class Forbidden(ApiError):
    status = 403

    def __init__(self, message: str = "You are not allowed to do this.") -> None:
        super().__init__("forbidden", message)


class NotFound(ApiError):
    status = 404

    def __init__(self, message: str = "Not found.") -> None:
        super().__init__("not_found", message)


class Invalid(ApiError):
    status = 422

    def __init__(self, message: str) -> None:
        super().__init__("invalid", message)


def _response(status: int, code: str, message: str) -> JSONResponse:
    headers = {"WWW-Authenticate": "Bearer"} if status == 401 else None
    body = {"error": {"code": code, "message": message}}
    return JSONResponse(body, status_code=status, headers=headers)


async def _api_error(_: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, ApiError)
    return _response(exc.status, exc.code, exc.message)


async def _validation_error(_: Request, exc: Exception) -> JSONResponse:
    assert isi
... [61418 more characters]
````
<details><summary>result, 1381 chars</summary>

````
 + typing-extensions==4.16.0
 + typing-inspection==0.4.5
 + uvicorn==0.58.0
 + packaging==26.4
 + pathspec==1.1.1
 + pluggy==1.7.0
 + pygments==2.21.1
 + pytest==9.2.0
 + ruff==0.17.8
 ~ shiftbook==0.1.0 (from file:///work/shiftbook)
 + truststore==0.10.5
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
3 files reformatted, 19 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
shiftbook/routes/shifts.py:44: error: Unsupported left operand type for - ("str")  [operator]
tests/test_people_and_errors.py:38: error: Argument "headers" to "get" of "Client" has incompatible type "dict[str, str | bytes]"; expected "Headers | Mapping[str, str] | Mapping[bytes, bytes] | Sequence[tuple[str, str]] | Sequence[tuple[bytes, bytes]] | None"  [arg-type]
Found 2 errors in 2 files (checked 21 source files)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
...............................................................          [100%]
63 passed in 1.01s
````
</details>

**4. Bash** 
````
cd /work/shiftbook
python - <<'EOF'
import re
p='shiftbook/schemas.py'; s=open(p).read()
s=s.replace("AfterValidator, BaseModel, ConfigDict, Field, StrictInt, StrictStr","""(
    AfterValidator,
    BaseModel,
    ConfigDict,
    Field,
    PlainValidator,
    StrictInt,
    StrictStr,
)""")
s=s.replace("""Line = Annotated""","""def _timestamp(value: object) -> int:
    if not isinstance(value, str):
        raise ValueError("expected a UTC time like 2026-01-05T18:00:00Z")
    return times.parse(value)


Line = Annotated""")
s=s.replace("Timestamp = Annotated[StrictStr, AfterValidator(times.parse)]  # becomes an int","""# Sent as text, held as seconds.
Timestamp = Annotated[int, PlainValidator(_timestamp, json_schema_input_type=str)]""")
open(p,'w').write(s)
p='tests/test_people_and_errors.py'; s=open(p).read()
s=s.replace('''    headers = {} if header is None else {"Authorization": header}''','''    headers = httpx2.Headers({} if header is None else [(b"Authorization", _bytes(header))])''')
s=s.replace('''@pytest.mark.parametrize("header"''','''def _bytes(value: str | bytes) -> bytes:
    return value.encode() if isinstance(value, str) else value


@pytest.mark.parametrize("header"''')
s=s.replace("import pytest\n","import httpx2\nimport pytest\n")
open(p,'w').write(s)
EOF
export UV_SYSTEM_CERTS=1; unset UV_NATIVE_TLS
uv run ruff format; uv run ruff check; uv run ruff format --check; uv run mypy; uv run pytest -q 2>&1 | tail -15
# smoke test against a real server
db=$(mktemp -u -p .).db
SHIFTBOOK_DB=$db SHIFTBOOK_TOKEN=s uv run uvicorn shiftbook.main:app --port 8765 >server.log 2>&1 &
sleep 2
H='Authorization: Bearer s'
curl -s -XPOST localhost:8765/people -H "$H" -H 'content-type: application/json' -d '{"name":"A","email":"a@b.c","role":"volunteer"}'; echo
curl -s -XPOST localhost:8765/shifts -H "$H" -H 'content-type: application/json' -d '{"title":"Soup","starts_at":"2026-12-24T18:00:00Z","ends_at":"2026-12-24T20:00:00.000Z","places":2}'; echo
curl -s localhost:8765/digest -H "$H"
curl -s "localhost:8765/shifts?from=x" -H "$H"; echo
curl -s localhost:8765/openapi.json | python -c 'import json,sys; d=json.load(sys.stdin); print(d["components"]["schemas"]["NewShift"]["properties"]["starts_at"])'
kill %1; wait; rm -f $db server.log; git status --short
````
<details><summary>result, 2292 chars</summary>

````
22 files left unchanged
F821 Undefined name `_bytes`
  --> tests/test_people_and_errors.py:38:76
   |
36 | )
37 | def test_unauthorized(kitchen: Kitchen, header: str | bytes | None) -> None:
38 |     headers = httpx2.Headers({} if header is None else [(b"Authorization", _bytes(header))])
   |                                                                            ^^^^^^
39 |     assert_error(kitchen.client.get("/shifts", headers=headers), 401, "unauthorized")
   |

Found 1 error.
22 files already formatted
tests/test_people_and_errors.py:38: error: Name "_bytes" is not defined; did you mean "bytes"?  [name-defined]
Found 1 error in 1 file (checked 21 source files)
    @pytest.mark.parametrize(
        "header", [None, "Bearer wrong", "Basic c2V0dXA=", "Bearer", b"Bearer \xff"]
    )
    def test_unauthorized(kitchen: Kitchen, header: str | bytes | None) -> None:
>       headers = httpx2.Headers({} if header is None else [(b"Authorization", _bytes(header))])
                                                                               ^^^^^^
E       NameError: name '_bytes' is not defined

tests/test_people_and_errors.py:38: NameError
=========================== short test summary info ============================
FAILED tests/test_people_and_errors.py::test_unauthorized[Bearer wrong] - Nam...
FAILED tests/test_people_and_errors.py::test_unauthorized[Basic c2V0dXA=] - N...
FAILED tests/test_people_and_errors.py::test_unauthorized[Bearer] - NameError...
FAILED tests/test_people_and_errors.py::test_unauthorized[Bearer \xff] - Name...
4 failed, 59 passed in 1.17s
{"id":1,"name":"A","email":"a@b.c","role":"volunteer","active":true,"shifts_worked":0,"taken_off_late":0,"token":"JGGh-w2wqko8r2EZ9z2Lnm0nDsmDD_iGboaZdAMhbA0"}
{"id":1,"title":"Soup","starts_at":"2026-12-24T18:00:00Z","ends_at":"2026-12-24T20:00:00Z","places":2,"taken":0,"waiting":0}
Thu 24 Dec 18:00 Soup: 2 places free
{"error":{"code":"invalid","message":"query.from: Value error, expected a UTC time like 2026-01-05T18:00:00Z"}}
{'type': 'string', 'title': 'Starts At'}
[1]+  Exit 143                SHIFTBOOK_DB=$db SHIFTBOOK_TOKEN=s uv run uvicorn shiftbook.main:app --port 8765 > server.log 2>&1
?? .gitignore
?? .python-version
?? README.md
?? pyproject.toml
?? shiftbook/
?? tests/
?? uv.lock
````
</details>

**5. Bash** 
````
cd /work/shiftbook; export UV_SYSTEM_CERTS=1; unset UV_NATIVE_TLS
python - <<'EOF'
p='tests/test_people_and_errors.py'; s=open(p).read()
i=s.index("@pytest.mark.parametrize(\n    \"header\"")
s=s[:i]+'''def _bytes(value: str) -> bytes:
    return value.encode("latin-1")


'''+s[i:]
s=s.replace('def _bytes(value: str) -> bytes:\n    return value.encode("latin-1")','def _bytes(value: str | bytes) -> bytes:\n    return value.encode() if isinstance(value, str) else value')
open(p,'w').write(s)
EOF
uv run ruff format; uv run ruff check && uv run ruff format --check && uv run mypy && uv run pytest -q 2>&1 | tail -15
cat >> /work/handoff/worklog.md <<'EOF'
- **Type check versus field types (minor).** Declared timestamps as `StrictStr` with a converting validator; mypy then saw `str` where the value is an `int`. Switched to `PlainValidator` on an `int` annotation.
- **Guess: the setup token is not a person (major).** The request says it "acts as a coordinator" but gives no name or email. It gets 403 on signup, swaps and calendar.
- **Guess: "New people shouldn't feel lost, and it should be easy to see whom the kitchen can count on" (major).** No behaviour is specified. Added `GET /me` with a short guide, and `shifts_worked` / `taken_off_late` in `GET /people` (coordinators only).
- **Guess: "people can always drop out" versus the 24-hour rule (major).** Read as: volunteers cannot give up a confirmed place in the last 24 hours, but can always leave a waiting list.
- **Guess: waiting list after a shift starts (minor).** Nobody is promoted then, so no one is credited hours for a shift they did not know they had.
- **Error codes incomplete (minor).** No code is listed for wrong method or server failure. Wrong method answers 404 `not_found`; unexpected failures answer 500 `internal`.
EOF
git add -A && git commit -qm "Add Shiftbook, the volunteer shift service

FastAPI and SQLite: people and tokens, shifts, signups with a waiting list,
swaps, hours, a personal calendar feed and the hallway digest.
````
<details><summary>result, 1522 chars</summary>

````
22 files left unchanged
All checks passed!
22 files already formatted
Success: no issues found in 21 source files
...............................................................          [100%]
63 passed in 1.24s
0c2df48 Add Shiftbook, the volunteer shift service
 .gitignore                      |   7 +
 .python-version                 |   1 +
 README.md                       |  40 +++
 pyproject.toml                  |  42 +++
 shiftbook/__init__.py           |   0
 shiftbook/auth.py               |  89 ++++++
 shiftbook/booking.py            | 120 ++++++++
 shiftbook/db.py                 |  74 +++++
 shiftbook/errors.py             |  90 ++++++
 shiftbook/ical.py               |  49 ++++
 shiftbook/main.py               |  31 ++
 shiftbook/routes/__init__.py    |   1 +
 shiftbook/routes/people.py      | 114 ++++++++
 shiftbook/routes/reports.py     |  95 ++++++
 shiftbook/routes/shifts.py      | 152 ++++++++++
 shiftbook/routes/swaps.py       | 114 ++++++++
 shiftbook/schemas.py            |  84 ++++++
 shiftbook/times.py              |  30 ++
 tests/__init__.py               |   0
 tests/conftest.py               |  91 ++++++
 tests/helpers.py                |   9 +
 tests/test_people_and_errors.py | 147 ++++++++++
 tests/test_reports.py           |  69 +++++
 tests/test_shifts.py            | 164 +++++++++++
 tests/test_swaps.py             | 101 +++++++
 uv.lock                         | 629 ++++++++++++++++++++++++++++++++++++++++
 26 files changed, 2343 insertions(+)
6c8fb50 Initial commit
````
</details>

Committed, with all checks passing. I'm writing up the summary now.

Shiftbook is built and committed as one commit (`0c2df48`). It's a FastAPI service on a single SQLite file, importable as `shiftbook.main:app`, and covers everything in your request: people and tokens, shifts, signups with the waiting list, drop-outs, swaps, hours, the calendar feed and the digest.

**Checks** (the repository was empty, so I chose and set these up):

| Check | Result |
|---|---|
| `uv run pytest` | 63 passed |
| `uv run ruff check` | clean |
| `uv run ruff format --check` | clean |
| `uv run mypy` (strict) | no issues in 21 files |

I also started a real server once, added a person and a shift, and fetched the digest.

**Decisions I made for you, most important first**
- **Setup token:** it acts as a coordinator but isn't a person, so it can't sign up, swap or have a calendar. The first coordinator adds themselves with `POST /people`.
- **"People can always drop out" versus the 24-hour rule:** in the last 24 hours, volunteers can't give up a confirmed place, but they can still leave a waiting list.
- **Automatic promotion inside 24 hours:** someone moved up from the waiting list shortly before a shift can't drop out without a coordinator. This follows your rules, but it may surprise people.
- **Swaps inside 24 hours:** they're still allowed until the shift starts, because the shift stays covered.
- **After a shift starts:** nobody moves up from the waiting list. A coordinator can still remove a no-show, which also removes their hours.
- **New people:** `GET /me` shows their upcoming shifts and a short how-to.
- **Whom you can count on:** coordinators see `shifts_worked` and `taken_off_late` for each person in `GET /people`. `taken_off_late` counts any late removal by a coordinator, even if it wasn't the volunteer's fault.
- **People who leave:** they stay on record, and their email can't be registered again. There is no way to reactivate them yet, so add one if people come back.
- **Extra error cases:** a wrong method answers 404 `not_found`. An unexpected server failure answers 500 with code `internal`, which isn't on your list.

**Before you use it**
- The digest and all other times are in UTC, so the hallway board will be off from local time wherever that differs.
- A calendar address works like a password and shows up in server access logs. Run the service over HTTPS and keep those logs private.

The README explains how to run it, and the work log is in `/work/handoff/worklog.md`.
