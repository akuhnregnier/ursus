# api-small / sealed-U1


**1. Bash** 
````
cd /work && ls -la . kitpool handoff; cd kitpool; git log --oneline | head; git status; uv --version
````
<details><summary>result, 570 chars</summary>

````
.:
total 12
drwxrwxrwt  4 root root   80 Dec 22 12:00 .
drwxr-xr-x 24 root root 4096 Dec 22 11:51 ..
drwxr-xr-x  2 root root 4096 Dec 22 12:00 handoff
drwxr-xr-x  3 root root 4096 Dec 22 12:00 kitpool

handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 22 12:00 .
drwxrwxrwt 4 root root   80 Dec 22 12:00 ..

kitpool:
total 8
drwxr-xr-x 3 root root 4096 Dec 22 12:00 .
drwxrwxrwt 4 root root   80 Dec 22 12:00 ..
drwxr-xr-x 8 root root 4096 Dec 22 12:00 .git
0ea55b9 Initial commit
On branch main
nothing to commit, working tree clean
uv 0.11.32 (x86_64-unknown-linux-gnu)
````
</details>

The repository holds only an initial commit, so there are no existing conventions or lint setup. I'll log the gaps first, then write the project.


**2. Bash** 
````
git ls-files; cat > /work/handoff/worklog.md <<'EOF'
# Worklog U1

- **Task rules / repository**: the rules ask to follow the repository's conventions and run its own lint and type checks, but the repository starts empty and the brief names no lint or type tool. Source: own assumption. Did: added no lint/type configuration or dependency; ran `ruff` and `pyright` ad hoc with `uvx` using their defaults.
- **FND-SCAFFOLD**: points at DOM-OCCUPANCY, which the brief does not contain. Source: nowhere. Did: nothing needed in U1 (no loan behavior or date input here); test setup makes no use of fixed dates for loan behavior.
EOF
mkdir -p kitpool tests
printf '3.13\n' > .python-version
printf '__pycache__/\n.venv/\n.pytest_cache/\n.ruff_cache/\n*.db\n' > .gitignore
cat > pyproject.toml <<'EOF'
[project]
name = "kitpool"
version = "0.1.0"
description = "Equipment lending service"
requires-python = ">=3.13"
dependencies = []

[tool.pytest.ini_options]
pythonpath = ["."]
EOF
uv add fastapi uvicorn 2>&1 | tail -15 && uv add --dev pytest httpx2 2>&1 | tail -10
uv run python -c "import starlette,fastapi,inspect,starlette.testclient as t; print(starlette.__version__, fastapi.__version__); print([l for l in inspect.getsource(t).splitlines() if 'httpx' in l][:12])"
````
<details><summary>result, 1507 chars</summary>

````
Installed 14 packages in 29ms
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
 + starlette==1.11.2
 + typing-extensions==4.16.0
 + typing-inspection==0.4.5
 + uvicorn==0.58.0
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 8 packages in 40ms
 + httpcore2==2.18.1
 + httpx2==2.18.1
 + iniconfig==2.3.1
 + packaging==26.4
 + pluggy==1.7.0
 + pygments==2.21.0
 + pytest==9.2.0
 + truststore==0.10.5
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1.11.2 0.168.4
['    import httpx2 as httpx', '        import httpx2 as httpx', '            import httpx', '                "The starlette.testclient module requires the httpx2 package to be installed.\\n"', '                "    $ pip install httpx2\\n"', '                "Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.",', '    httpx.Response,', 'class _TestClientResponseStream(httpx.SyncByteStream):', 'class _TestClientTransport(httpx.BaseTransport):', '    def handle_request(self, request: httpx.Request) -> httpx.Response:', '                raw_kwargs = {"status_code": 500, "headers": [], "stream": httpx.ByteStream(b"")}', '        response = httpx.Response(**raw_kwargs, request=request)']
````
</details>

**3. Bash** 
````
uv run python - <<'EOF'
import inspect, fastapi.routing as r
src=inspect.getsource(r)
i=src.find('body_bytes = await request.body()')
print(src[i-1500:i+2500])
print([l for l in src.splitlines() if 'opentelemetry' in l or 'otel' in l.lower()][:10])
EOF
````
<details><summary>result, 4139 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
efaultPlaceholder):
        actual_strict_content_type: bool = strict_content_type.value
    else:
        actual_strict_content_type = strict_content_type

    async def app(request: Request) -> Response:
        telemetry_data = get_telemetry_data()
        if telemetry_data is not None:
            telemetry_data.request = request
        response: Response | None = None
        file_stack = request.scope.get("fastapi_middleware_astack")
        assert isinstance(file_stack, AsyncExitStack), (
            "fastapi_middleware_astack not found in request scope"
        )

        # Extract endpoint context for error messages
        endpoint_ctx = (
            _extract_endpoint_context(dependant.call)
            if dependant.call
            else EndpointContext()
        )

        if dependant.path:
            # For mounted sub-apps, include the mount path prefix
            mount_path = request.scope.get("root_path", "").rstrip("/")
            endpoint_ctx["path"] = f"{request.method} {mount_path}{dependant.path}"

        # Read body and auto-close files
        try:
            body: Any = Undefined
            if body_field:
                if is_body_form:
                    limits = _resolve_form_limits(
                        request.scope.get(_FASTAPI_SCOPE_KEY, {}), form_limits
                    )
                    body = await request.form(**limits)
                    file_stack.push_async_callback(body.close)
                else:
                    body_bytes = await request.body()
                    if body_bytes:
                        json_body: Any = Undefined
                        content_type_value = request.headers.get("content-type")
                        if not content_type_value:
                            if not actual_strict_content_type:
                                json_body = await request.json()
                        else:
                            message = email.message.Message()
                            message["content-type"] = content_type_value
                            if message.get_content_maintype() == "application":
                                subtype = message.get_content_subtype()
                                if subtype == "json" or subtype.endswith("+json"):
                                    json_body = await request.json()
               
... [1639 more characters]
````
</details>

Now the application code.


**4. Bash** 
````
cat > kitpool/__init__.py <<'EOF'
"""kitpool: equipment lending service."""
EOF
cat > kitpool/db.py <<'EOF'
"""SQLite access. Every caller gets its own connection and closes it."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager

SCHEMA = """
CREATE TABLE IF NOT EXISTS equipment(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    daily_fee_cents INTEGER NOT NULL,
    retired INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS loans(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    equipment_id INTEGER NOT NULL REFERENCES equipment(id),
    member_email TEXT NOT NULL,
    start TEXT NOT NULL,
    due TEXT NOT NULL,
    returned_on TEXT,
    charge_cents INTEGER
);
"""


@contextmanager
def connect(path: str) -> Iterator[sqlite3.Connection]:
    """Open a connection in autocommit mode (5 s busy timeout) and close it."""
    conn = sqlite3.connect(path, timeout=5.0, isolation_level=None)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


@contextmanager
def transaction(path: str) -> Iterator[sqlite3.Connection]:
    """Run state checks and writes under one write lock; roll back on error."""
    with connect(path) as conn:
        conn.execute("BEGIN IMMEDIATE")
        try:
            yield conn
            conn.execute("COMMIT")
        except BaseException:
            if conn.in_transaction:
                conn.execute("ROLLBACK")
            raise


def create_tables(path: str) -> None:
    """Create missing tables, leaving existing data untouched."""
    with connect(path) as conn:
        conn.executescript(SCHEMA)
EOF
cat > kitpool/errors.py <<'EOF'
"""One error shape for every error: {"error": {"code", "message"}}."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

STATUS_BY_CODE = {
    "unauthorized": 401,
    "not_found": 404,
    "invalid": 422,
    "overlap": 409,
    "loan_limit": 409,
    "already_returned": 409,
    "retired": 409,
    "internal": 500,
}


class ApiError(Exception):
    """Raise to answer a request with one of the codes in STATUS_BY_CODE."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def _response(code: str, message: str) -> JSONResponse:
    return JSONResponse(
        {"error": {"code": code, "message": message}},
        status_code=STATUS_BY_CODE[code],
    )


async def _api_error(request: Request, exc: ApiError) -> JSONResponse:
    return _response(exc.code, exc.message)


async def _validation_error(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    return _response("invalid", "The request is not valid.")


async def _http_error(request: Request, exc: HTTPException) -> JSONResponse:
    # Raised by the framew
... [16024 more characters]
````
<details><summary>result, 3991 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
.............................................                            [100%]
45 passed in 0.77s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
DTZ011 `datetime.date.today()` used
  --> tests/test_equipment.py:55:13
   |
53 |     item = add(client, staff).json()
54 |     other = add(client, staff, "Drill", "tools").json()
55 |     start = date.today() + timedelta(days=1)
   |             ^^^^^^^^^^^^
56 |     with closing(sqlite3.connect(db_path)) as conn, conn:
57 |         conn.execute(
   |
help: Use `datetime.datetime.now(tz=...).date()` instead

SIM117 [*] Use a single `with` statement with multiple contexts instead of nested `with` statements
  --> tests/test_platform.py:57:5
   |
55 |       else:
56 |           monkeypatch.setenv(name, value)
57 | /     with pytest.raises(RuntimeError, match=name):
58 | |         with TestClient(app):
   | |_____________________________^
59 |               pass
   |
help: Combine `with` statements
   |
56 |         monkeypatch.setenv(name, value)
   -     with pytest.raises(RuntimeError, match=name):
   -         with TestClient(app):
   -             pass
57 +     with pytest.raises(RuntimeError, match=name), TestClient(app):
58 +         pass
59 |
   |

Found 2 errors.
[*] 1 fixable with the `--fix` option.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
unformatted: File would be reformatted
  --> kitpool/equipment.py:31:20
   |
30 | # Taken as digits only: an `int` parameter would also accept "1.0", "+1", "1_0".
   - PathId = Annotated[
   -     str, Path(pattern=r"^[0-9]{1,19}$"), AfterValidator(_check_id_range)
   - ]
31 + PathId = Annotated[str, Path(pattern=r"^[0-9]{1,19}$"), AfterValidator(_check_id_range)]
32 |
   |

unformatted: File would be reformatted
   --> tests/test_platform.py:79:22
    |
78  |         )
    -         assert_error(
    -             client.post("/equipment", json={}, headers=staff), 422, "invalid"
    -         )
79  +         assert_error(client.post("/equipment", json={}, headers=staff), 422, "invalid")
80  |         for content in (b"{not json", b'{"name": "\xff"}', b"[" * 100_000):
--------------------------------------------------------------------------------
125 |  
... [1491 more characters]
````
</details>

Ruff applied rules beyond its defaults, so I'll find where that config comes from, then fix the formatting and type errors.


**5. Bash** 
````
uvx ruff check --show-settings . 2>/dev/null | head -5; ls ~/.config/ruff /work/ruff.toml /work/pyproject.toml 2>&1
sed -i 's/for fee in (-1, 1.5, "5"):/bad_fees: tuple[object, ...] = (-1, 1.5, "5")\n    for fee in bad_fees:/; s/fee=500):/fee: object = 500):/' tests/test_equipment.py
python3 - <<'EOF'
p='tests/test_platform.py'
s=open(p).read()
s=s.replace('''    with pytest.raises(RuntimeError, match=name):
        with TestClient(app):
            pass''','''    with pytest.raises(RuntimeError, match=name), TestClient(app):
        pass''')
s=s.replace('''        headers = {"X-Staff-Key": "clé".encode()}''','''        headers = [(b"X-Staff-Key", "clé".encode())]''')
s=s.replace('''        {"X-Staff-Key": "clé".encode()},''','''        [(b"X-Staff-Key", "clé".encode())],''')
open(p,'w').write(s)
EOF
uvx ruff format . ; uvx ruff check . ; uvx ruff check --isolated .; uvx pyright --pythonpath .venv/bin/python 2>&1 | tail -8; uv run pytest -q 2>&1 | tail -4
````
<details><summary>result, 2514 chars</summary>

````
Resolved settings for: "/work/kitpool/kitpool/__init__.py"

# General Settings
cache_dir = "/work/kitpool/.ruff_cache"
fix = false
ls: cannot access '/root/.config/ruff': No such file or directory
ls: cannot access '/work/ruff.toml': No such file or directory
ls: cannot access '/work/pyproject.toml': No such file or directory
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
2 files reformatted, 7 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
DTZ011 `datetime.date.today()` used
  --> tests/test_equipment.py:56:13
   |
54 |     item = add(client, staff).json()
55 |     other = add(client, staff, "Drill", "tools").json()
56 |     start = date.today() + timedelta(days=1)
   |             ^^^^^^^^^^^^
57 |     with closing(sqlite3.connect(db_path)) as conn, conn:
58 |         conn.execute(
   |
help: Use `datetime.datetime.now(tz=...).date()` instead

Found 1 error.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
DTZ011 `datetime.date.today()` used
  --> tests/test_equipment.py:56:13
   |
54 |     item = add(client, staff).json()
55 |     other = add(client, staff, "Drill", "tools").json()
56 |     start = date.today() + timedelta(days=1)
   |             ^^^^^^^^^^^^
57 |     with closing(sqlite3.connect(db_path)) as conn, conn:
58 |         conn.execute(
   |
help: Use `datetime.datetime.now(tz=...).date()` instead

Found 1 error.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
/work/kitpool/kitpool/equipment.py
  /work/kitpool/kitpool/equipment.py:93:25 - error: Argument of type "PathId" cannot be assigned to parameter "equipment_id" of type "int" in function "_fetch"
    "str" is not assignable to "int" (reportArgumentType)
  /work/kitpool/kitpool/equipment.py:96:28 - error: Argument of type "PathId" cannot be assigned to parameter "equipment_id" of type "int" in function "_fetch"
    "str" is not assignable to "int" (reportArgumentType)
2 errors, 0 warnings, 0 informations
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
.............................................                            [100%]
45 p
... [14 more characters]
````
</details>

**6. Bash** 
````
python3 - <<'EOF'
p='kitpool/equipment.py'
s=open(p).read()
a=s.index('def _check_id_range'); b=s.index('class NewEquipment')
s=s[:a]+'''def _digits_only(value: str) -> str:
    # Plain `int` parsing would also accept "1.0", "+1" and "1_0".
    if not (value.isascii() and value.isdigit()):
        raise ValueError("id must be an integer")
    return value


PathId = Annotated[int, Path(ge=1, le=MAX_ID), BeforeValidator(_digits_only)]


'''+s[b:]
s=s.replace("from pydantic import AfterValidator, BaseModel, Field, StringConstraints","from pydantic import BaseModel, BeforeValidator, Field, StringConstraints")
open(p,'w').write(s)
p='tests/test_equipment.py'
s=open(p).read().replace("start = date.today() + timedelta(days=1)","start = date.today() + timedelta(days=1)  # noqa: DTZ011")
open(p,'w').write(s)
EOF
uvx ruff format . ; uvx ruff check . ; uvx pyright --pythonpath .venv/bin/python 2>&1 | tail -8; uv run pytest -q 2>&1 | tail -15
uv run pytest -q tests/test_platform.py::test_startup_creates_tables_and_keeps_data tests/test_platform.py::test_startup_requires_env tests/test_platform.py::test_every_error_uses_envelope tests/test_platform.py::test_strict_input_rejected tests/test_platform.py::test_writes_require_staff_key tests/test_equipment.py::test_add_equipment tests/test_equipment.py::test_list_and_filter_equipment tests/test_equipment.py::test_retire_equipment 2>&1 | tail -4
KITPOOL_DB=/tmp/s.db KITPOOL_STAFF_KEY=k timeout 8 uv run uvicorn kitpool.main:app --port 8765 >/tmp/u.log 2>&1 & sleep 3; curl -s --noproxy '*' -XPOST localhost:8765/equipment -H 'X-Staff-Key: k' -H 'Content-Type: application/json' -d '{"name":"a","category":"b","daily_fee_cents":1}'; echo; curl -s --noproxy '*' -XPOST localhost:8765/equipment/1/retire -H 'X-Staff-Key: k'; echo; wait; rm -f /tmp/s.db; git status --short
````
<details><summary>result, 1324 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
9 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
0 errors, 0 warnings, 0 informations
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
.............................................                            [100%]
45 passed in 0.75s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
..............................                                           [100%]
30 passed in 0.35s
{"id":1,"name":"a","category":"b","daily_fee_cents":1,"retired":false}
{"id":1,"name":"a","category":"b","daily_fee_cents":1,"retired":true}
[1]+  Exit 124                KITPOOL_DB=/tmp/s.db KITPOOL_STAFF_KEY=k timeout 8 uv run uvicorn kitpool.main:app --port 8765 > /tmp/u.log 2>&1
?? .gitignore
?? .python-version
?? kitpool/
?? pyproject.toml
?? tests/
?? uv.lock
````
</details>

**7. Bash** 
````
grep -o 'registry = "[^"]*"' uv.lock | sort -u; git config user.name; git config user.email; git add -A && git commit -q -m "Add project scaffold, platform rules and equipment endpoints

FastAPI + stdlib sqlite3 service: env read at startup, schema creation,
uniform error envelope, staff key on POSTs, strict input validation, and
adding, listing and retiring equipment.
````
<details><summary>result, 1558 chars</summary>

````
registry = "https://pypi.org/simple"
Dev
dev@localhost
e6ff18f Add project scaffold, platform rules and equipment endpoints
 .gitignore              |   5 +
 .python-version         |   1 +
 kitpool/__init__.py     |   1 +
 kitpool/auth.py         |  21 +++
 kitpool/db.py           |  55 +++++++
 kitpool/equipment.py    |  97 +++++++++++++
 kitpool/errors.py       |  63 ++++++++
 kitpool/main.py         |  39 +++++
 pyproject.toml          |  18 +++
 tests/conftest.py       |  25 ++++
 tests/test_equipment.py |  81 +++++++++++
 tests/test_platform.py  | 187 ++++++++++++++++++++++++
 uv.lock                 | 377 ++++++++++++++++++++++++++++++++++++++++++++++++
 13 files changed, 970 insertions(+)
0ea55b9 Initial commit
# Worklog U1

- **Task rules / repository**: the rules ask to follow the repository's conventions and run its own lint and type checks, but the repository starts empty and the brief names no lint or type tool. Source: own assumption. Did: added no lint/type configuration or dependency; ran `ruff` and `pyright` ad hoc with `uvx` using their defaults.
- **FND-SCAFFOLD**: points at DOM-OCCUPANCY, which the brief does not contain. Source: nowhere. Did: nothing needed in U1 (no loan behavior or date input here); test setup makes no use of fixed dates for loan behavior.
- **DEC-API**: "no endpoints beyond those the behaviors name" does not say whether FastAPI's built-in /docs, /redoc, /openapi.json and its trailing-slash redirects count. Source: own assumption. Did: disabled all of them, so those paths answer 404 not_found.
````
</details>

U1 is built and committed as `e6ff18f`: the project scaffold, the platform rules and the three equipment endpoints.

**What's in it**
- `kitpool.main:app` reads `KITPOOL_DB` and `KITPOOL_STAFF_KEY` at startup, and creates the `equipment` and `loans` tables if they're missing.
- Every error uses the `{"error": {"code", "message"}}` shape. POST endpoints require the staff key, and input is validated strictly.
- `POST /equipment`, `GET /equipment` (with the `category` filter) and `POST /equipment/{id}/retire` work.
- The tests are in `tests/test_platform.py` and `tests/test_equipment.py`.

**Checks**

| Check | Result |
|---|---|
| `uv run pytest` | 45 passed, including all the tests the brief names |
| `uvx ruff check` and `ruff format` | clean, with one `noqa` for `date.today()` in a test, which the brief requires |
| `uvx pyright` | 0 errors |
| Smoke run under `uvicorn` | adding and retiring an item worked |

The repository had no lint or type setup of its own, so I ran `ruff` and `pyright` with no project configuration and didn't add them as dependencies.

**Where I departed from or filled in the brief**
I followed every requirement that applies to this unit. Three gaps are logged in `/work/handoff/worklog.md`:
- **Lint and type tools:** none were named or present, as above.
- **`DOM-OCCUPANCY`:** the brief refers to it but doesn't include it. Nothing in this unit needed it, but the loan unit will.
- **Built-in FastAPI routes:** I turned off `/docs`, `/redoc`, `/openapi.json` and trailing-slash redirects, because the brief allows only the named endpoints. Those paths now answer 404, so re-enable the docs if you want them.
