# api-small / open-U1


**1. Bash** 
````
git log --oneline | head; git status; ls -la . specgraph specgraph/nodes .claude/skills/*; cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs /work/handoff
````
<details><summary>result, 4802 chars</summary>

````
55be98c Add spec graph for Kitpool
09e6e2f Initial commit
On branch main
nothing to commit, working tree clean
.:
total 16
drwxr-xr-x 5 root root 4096 Dec 22 12:00 .
drwxrwxrwt 4 root root   80 Dec 22 12:00 ..
drwxr-xr-x 3 root root 4096 Dec 22 12:00 .claude
drwxr-xr-x 8 root root 4096 Dec 22 12:00 .git
drwxr-xr-x 3 root root 4096 Dec 22 12:00 specgraph

.claude/skills/ursus-audit:
total 12
drwxrwxr-x 2 root root 4096 Dec 19 16:51 .
drwxr-xr-x 7 root root 4096 Dec 22 12:00 ..
-rw-rw-r-- 1 root root 1152 Dec 19 16:51 SKILL.md

.claude/skills/ursus-author:
total 12
drwxrwxr-x 2 root root 4096 Dec 19 16:51 .
drwxr-xr-x 7 root root 4096 Dec 22 12:00 ..
-rw-rw-r-- 1 root root 2640 Dec 19 16:51 SKILL.md

.claude/skills/ursus-coherence:
total 12
drwxrwxr-x 2 root root 4096 Dec 19 16:51 .
drwxr-xr-x 7 root root 4096 Dec 22 12:00 ..
-rw-rw-r-- 1 root root 2869 Dec 19 16:51 SKILL.md

.claude/skills/ursus-implement:
total 12
drwxrwxr-x 2 root root 4096 Dec 19 16:51 .
drwxr-xr-x 7 root root 4096 Dec 22 12:00 ..
-rw-rw-r-- 1 root root 2640 Dec 19 16:51 SKILL.md

.claude/skills/ursus-review:
total 12
drwxrwxr-x 2 root root 4096 Dec 19 16:51 .
drwxr-xr-x 7 root root 4096 Dec 22 12:00 ..
-rw-rw-r-- 1 root root 2091 Dec 19 16:51 SKILL.md

specgraph:
total 16
drwxr-xr-x  3 root root 4096 Dec 22 12:00 .
drwxr-xr-x  5 root root 4096 Dec 22 12:00 ..
-rw-r--r--  1 root root 3428 Dec 22 12:00 graph.json
drwxr-xr-x 10 root root 4096 Dec 22 12:00 nodes

specgraph/nodes:
total 40
drwxr-xr-x 10 root root 4096 Dec 22 12:00 .
drwxr-xr-x  3 root root 4096 Dec 22 12:00 ..
drwxr-xr-x  2 root root 4096 Dec 22 12:00 behaviors
drwxr-xr-x  2 root root 4096 Dec 22 12:00 data_models
drwxr-xr-x  2 root root 4096 Dec 22 12:00 decisions
drwxr-xr-x  2 root root 4096 Dec 22 12:00 domains
drwxr-xr-x  2 root root 4096 Dec 22 12:00 features
drwxr-xr-x  2 root root 4096 Dec 22 12:00 foundations
drwxr-xr-x  2 root root 4096 Dec 22 12:00 layers
drwxr-xr-x  2 root root 4096 Dec 22 12:00 policies
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID` prints the body, effective con
... [2302 more characters]
````
</details>

**2. Bash** 
````
cat specgraph/graph.json; for f in specgraph/nodes/*/*; do echo "== $f"; cat $f; echo; done; cat .claude/skills/ursus-author/SKILL.md; cat /opt/ursus/docs/workflow.md; uv --version; uv python list | head
````
<details><summary>result, 2221 chars</summary>

````
<persisted-output>
Output too large (39.9KB). Full output saved to: /root/.claude/projects/-work-kitpool/6a558beb-29ee-41d8-a4e3-a0ad98bfbf0e/tool-results/baab5hl64.txt

Preview (start and end):
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "PLATFORM",
      "path": "nodes/layers/PLATFORM.json",
      "expectedType": "layer"
    },
    {
      "id": "EQUIP",
      "path": "nodes/features/EQUIP.json",
      "expectedType": "feature"
    },
    {
      "id": "LOANS",
      "path": "nodes/features/LOANS.json",
      "expectedType": "feature"
    },
    {
      "id": "MEMBERS",
      "path": "nodes/features/MEMBERS.json",
      "expectedType": "feature"
    },
    {
[… 38KB omitted …]
| Person | Decides behaviors, decisions, policies; approves graph changes via the normal review (git). |
| Agent | Reads context, implements and verifies, proposes graph edits, runs checks. |
| Tooling | Validates shape and integrity, computes inverses and effective constraints, lists what a change reaches (`affected`), checks that code and graph changes travel together (`sync`). |

Status is never written into the graph: a node is "approved" when its change is merged.
uv 0.11.32 (x86_64-unknown-linux-gnu)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
cpython-3.15.0b4-linux-x86_64-gnu                 <download available>
cpython-3.15.0b4+freethreaded-linux-x86_64-gnu    <download available>
cpython-3.14.6-linux-x86_64-gnu                   /root/.local/share/uv/python/cpython-3.14-linux-x86_64-gnu/bin/python3.14
cpython-3.14.6+freethreaded-linux-x86_64-gnu      <download available>
cpython-3.13.18-linux-x86_64-gnu                  /usr/local/bin/python3.13
cpython-3.13.18-linux-x86_64-gnu                  /usr/local/bin/python3 -> python3.13
cpython-3.13.18-linux-x86_64-gnu                  /usr/local/bin/python -> python3.13
cpython-3.13.18-linux-x86_64-gnu                  /usr/bin/python3.13
cpython-3.13.18-linux-x86_64-gnu                  /usr/bin/python3 -> /etc/alternatives/python3
cpython-3.13.18-linux-x86_64-gnu                  /usr/bin/python -> /etc/alternatives/python
</persisted-output>
````
</details>

**3. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-kitpool/6a558beb-29ee-41d8-a4e3-a0ad98bfbf0e/tool-results/baab5hl64.txt"
}
````
<details><summary>result, 44086 chars</summary>

````
1	{
2	  "specgraphVersion": "1.0.0",
3	  "nodes": [
4	    {
5	      "id": "PLATFORM",
6	      "path": "nodes/layers/PLATFORM.json",
7	      "expectedType": "layer"
8	    },
9	    {
10	      "id": "EQUIP",
11	      "path": "nodes/features/EQUIP.json",
12	      "expectedType": "feature"
13	    },
14	    {
15	      "id": "LOANS",
16	      "path": "nodes/features/LOANS.json",
17	      "expectedType": "feature"
18	    },
19	    {
20	      "id": "MEMBERS",
21	      "path": "nodes/features/MEMBERS.json",
22	      "expectedType": "feature"
23	    },
24	    {
25	      "id": "DEC-STACK",
26	      "path": "nodes/decisions/DEC-STACK.json",
27	      "expectedType": "decision"
28	    },
29	    {
30	      "id": "FND-SCAFFOLD",
31	      "path": "nodes/foundations/FND-SCAFFOLD.json",
32	      "expectedType": "foundation"
33	    },
34	    {
35	      "id": "DATA-SCHEMA",
36	      "path": "nodes/data_models/DATA-SCHEMA.json",
37	      "expectedType": "data_model"
38	    },
39	    {
40	      "id": "DEC-STORAGE",
41	      "path": "nodes/decisions/DEC-STORAGE.json",
42	      "expectedType": "decision"
43	    },
44	    {
45	      "id": "DEC-API",
46	      "path": "nodes/decisions/DEC-API.json",
47	      "expectedType": "decision"
48	    },
49	    {
50	      "id": "DEC-INPUT",
51	      "path": "nodes/decisions/DEC-INPUT.json",
52	      "expectedType": "decision"
53	    },
54	    {
55	      "id": "POL-ERRORS",
56	      "path": "nodes/policies/POL-ERRORS.json",
57	      "expectedType": "policy"
58	    },
59	    {
60	      "id": "POL-AUTH",
61	      "path": "nodes/policies/POL-AUTH.json",
62	      "expectedType": "policy"
63	    },
64	    {
65	      "id": "DOM-MEMBER",
66	      "path": "nodes/domains/DOM-MEMBER.json",
67	      "expectedType": "domain"
68	    },
69	    {
70	      "id": "DOM-OCCUPANCY",
71	      "path": "nodes/domains/DOM-OCCUPANCY.json",
72	      "expectedType": "domain"
73	    },
74	    {
75	      "id": "DOM-CHARGE",
76	      "path": "nodes/domains/DOM-CHARGE.json",
77	      "expectedType": "domain"
78	    },
79	    {
80	      "id": "EQUIP-01",
81	      "path": "nodes/behaviors/EQUIP-01.json",
82	      "expectedType": "behavior"
83	    },
84	    {
85	      "id": "EQUIP-02",
86	      "path": "nodes/behaviors/EQUIP-02.json",
87	      "expectedType": "behavior"
88	    },
89	    {
90	      "id": "EQUIP-03",
91	      "path": "nodes/behaviors/EQUIP-03.json",
92	      "expectedType": "behavior"
93	    },
94	    {
95	      "id": "LOAN-01",
96	      "path": "nodes/behaviors/L
... [41586 more characters]
````
</details>

**4. Bash** 
````
cat > pyproject.toml <<'EOF'
[project]
name = "kitpool"
version = "0.1.0"
requires-python = ">=3.13"
dependencies = []

[tool.pytest.ini_options]
pythonpath = ["."]
EOF
uv add fastapi uvicorn 2>&1 | tail -8; uv add --dev pytest 2>&1 | tail -5; uv run python -c "import inspect, starlette.testclient as t; print(inspect.getsource(t)[:1500])"; uv pip list 2>/dev/null
````
<details><summary>result, 1440 chars</summary>

````
 + idna==3.22
 + opentelemetry-api==1.46.2
 + pydantic==2.14.4
 + pydantic-core==2.50.5
 + starlette==1.11.2
 + typing-extensions==4.16.0
 + typing-inspection==0.4.5
 + uvicorn==0.58.0
 + iniconfig==2.3.1
 + packaging==26.4
 + pluggy==1.7.0
 + pygments==2.21.0
 + pytest==9.2.0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import inspect, starlette.testclient as t; print(inspect.getsource(t)[:1500])
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/kitpool/.venv/lib/python3.14/site-packages/starlette/testclient.py", line 34, in <module>
    raise RuntimeError(
    ...<3 lines>...
    ) from None
RuntimeError: The starlette.testclient module requires the httpx2 package to be installed.
You can install this with:
    $ pip install httpx2

Package           Version
----------------- -------
annotated-doc     0.0.7
annotated-types   0.8.0
anyio             4.16.0
click             8.5.1
fastapi           0.168.4
h11               0.16.0
idna              3.22
iniconfig         2.3.1
opentelemetry-api 1.46.2
packaging         26.4
pluggy            1.7.0
pydantic          2.14.4
pydantic-core     2.50.5
pygments          2.21.0
pytest            9.2.0
starlette         1.11.2
typing-extensions 4.16.0
typing-inspection 0.4.5
uvicorn           0.58.0
````
</details>

**5. Bash** 
````
echo 3.13 > .python-version && rm -rf .venv && uv add --dev httpx2 2>&1 | tail -6; uv run python -V; cat pyproject.toml; printf '.venv/\n__pycache__/\n*.pyc\n.pytest_cache/\n.ruff_cache/\n*.db\n' > .gitignore; mkdir -p kitpool tests /work/handoff

cat > kitpool/__init__.py <<'EOF'
EOF
cat > kitpool/db.py <<'EOF'
"""SQLite access: one connection per request, writes serialised (DEC-STORAGE)."""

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
    """A connection in autocommit mode, closed on exit."""
    conn = sqlite3.connect(path, isolation_level=None, timeout=5.0)
    try:
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        yield conn
    finally:
        conn.close()


@contextmanager
def write_transaction(path: str) -> Iterator[sqlite3.Connection]:
    """Run state checks and writes under the write lock; any exception rolls back."""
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
    with connect(path) as conn:
        conn.executescript(SCHEMA)
EOF
cat > kitpool/errors.py <<'EOF'
"""The one error shape of the service (POL-ERRORS)."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

STATUS = {
    "unauthorized": 401,
    "not_found": 404,
    "invalid": 422,
    "overlap": 409,
    "loan_limit": 409,
    "already_returned": 409,
    "retired": 409,
    "internal": 500,
}

# Errors raised by FastAPI/Starlette themselves: their status -> our code.
FRAMEWORK_CODES = {
    400: ("invalid", "The request body could not be read."),
    404: ("not_found", "No such resource."),
    405: ("not_found", "No such resource."),
}


class ApiError(Exception):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def error_response(code: str, message: str) -> JSONResponse:
    return JSONResponse(
        {"error": {"code": code, "message": message}}, status_code=STATUS[code]
    )


async def _api_error(request: Request, exc: ApiError)
... [16331 more characters]
````
<details><summary>result, 779 chars</summary>

````
 + pytest==9.2.0
 + starlette==1.11.2
 + truststore==0.10.5
 + typing-extensions==4.16.0
 + typing-inspection==0.4.5
 + uvicorn==0.58.0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Python 3.13.18
[project]
name = "kitpool"
version = "0.1.0"
requires-python = ">=3.13"
dependencies = [
    "fastapi>=0.168.4",
    "uvicorn>=0.58.0",
]

[tool.pytest.ini_options]
pythonpath = ["."]

[dependency-groups]
dev = [
    "httpx2>=2.18.1",
    "pytest>=9.2.0",
]
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
..............                                                           [100%]
14 passed in 0.59s
````
</details>

The scaffold and equipment endpoints are written and all 14 tests pass. Next I'm checking that the tests fail without the code, then running the node verifications, lint and the graph check.


**6. Bash** 
````
mv kitpool /tmp/kp.bak && { uv run pytest -q 2>&1 | tail -4; mv /tmp/kp.bak kitpool; }
echo --- mutations
cp -r kitpool /tmp/kp.orig
m() { sed -i "$2" "kitpool/$1"; echo "## $3"; uv run pytest -q 2>&1 | grep -E "^FAILED|passed|failed" | cut -c1-110 | tail -6; cp /tmp/kp.orig/*.py kitpool/; }
m equipment.py 's/, dependencies=\[Depends(require_staff_key)\]//' "no auth"
m main.py 's/^install_error_handlers(app)/pass/' "no handlers"
m inputs.py 's/strict=True, strip/strict=False, strip/; s/pattern=r"\^\[0-9\]+\$", //' "lax id"
m equipment.py 's/int = Field(strict=True, /int = Field(/' "lax fee"
rm -rf /tmp/kp.orig; git diff --stat
echo --- verif
uv run python -c "from kitpool.main import app; print(app.title)"
for t in test_platform.py::test_startup_creates_tables_and_keeps_data test_platform.py::test_startup_requires_env test_platform.py::test_every_error_uses_envelope test_platform.py::test_writes_require_staff_key test_platform.py::test_strict_input_rejected test_equipment.py::test_add_equipment test_equipment.py::test_list_and_filter_equipment test_equipment.py::test_retire_equipment; do echo "$t: $(uv run pytest -q tests/$t 2>&1 | tail -1)"; done
uvx ruff check . 2>&1 | tail -15; uvx ruff format --check . 2>&1 | tail
echo --- smoke
KITPOOL_DB=/tmp/s.db KITPOOL_STAFF_KEY=k uv run uvicorn kitpool.main:app --port 8765 >/tmp/uv.log 2>&1 & P=$!; sleep 2
curl -s --noproxy '*' -XPOST localhost:8765/equipment -H 'X-Staff-Key: k' -H 'Content-Type: application/json' -d '{"name":"a","category":"b","daily_fee_cents":1}'; echo; curl -s --noproxy '*' -XPOST localhost:8765/equipment/1/retire -H 'X-Staff-Key: k'; echo; kill $P; rm /tmp/s.db
ursus check --strict; ursus fmt --check; echo $?
````
<details><summary>result, 2770 chars</summary>

````
ImportError while loading conftest '/work/kitpool/tests/conftest.py'.
tests/conftest.py:4: in <module>
    from kitpool.main import app
E   ModuleNotFoundError: No module named 'kitpool'
--- mutations
## no auth
FAILED tests/test_platform.py::test_every_error_uses_envelope - AssertionErro...
FAILED tests/test_platform.py::test_writes_require_staff_key[/equipment-body0]
FAILED tests/test_platform.py::test_writes_require_staff_key[/equipment/1/retire-None]
3 failed, 11 passed in 0.56s
## no handlers
FAILED tests/test_equipment.py::test_retire_equipment - kitpool.errors.ApiErr...
FAILED tests/test_platform.py::test_every_error_uses_envelope - AssertionErro...
FAILED tests/test_platform.py::test_writes_require_staff_key[/equipment-body0]
FAILED tests/test_platform.py::test_writes_require_staff_key[/equipment/1/retire-None]
FAILED tests/test_platform.py::test_strict_input_rejected - AssertionError: a...
6 failed, 8 passed in 1.12s
## lax id
FAILED tests/test_platform.py::test_strict_input_rejected - AssertionError: {...
1 failed, 13 passed in 0.63s
## lax fee
FAILED tests/test_equipment.py::test_add_equipment - assert 201 == 422
FAILED tests/test_platform.py::test_strict_input_rejected - AssertionError: {...
2 failed, 12 passed in 0.58s
--- verif
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Kitpool
test_platform.py::test_startup_creates_tables_and_keeps_data: 1 passed in 0.03s
test_platform.py::test_startup_requires_env: 4 passed in 0.03s
test_platform.py::test_every_error_uses_envelope: 1 passed in 0.05s
test_platform.py::test_writes_require_staff_key: 2 passed in 0.07s
test_platform.py::test_strict_input_rejected: 1 passed in 0.11s
test_equipment.py::test_add_equipment: 1 passed in 0.03s
test_equipment.py::test_list_and_filter_equipment: 1 passed in 0.05s
test_equipment.py::test_retire_equipment: 1 passed in 0.04s
76 |               pass
   |
help: Combine `with` statements
   |
73 |         monkeypatch.setenv(name, value)
   -     with pytest.raises(RuntimeError, match=name):
   -         with TestClient(app):
   -             pass
74 +     with pytest.raises(RuntimeError, match=name), TestClient(app):
75 +         pass
76 |
   |

Found 1 error.
[*] 1 fixable with the `--fix` option.
179 +         "%201",
180 +         "%D9%A1",
181 +         "1%0A",
182 +         str(2**63),
183 +         "9" * 30,
184 +     ):
185 |         response = client.post(f"/equipment/{bad_id
... [270 more characters]
````
</details>

**7. Bash** 
````
python - <<'EOF'
p='tests/test_platform.py'; s=open(p).read()
s=s.replace('''    with pytest.raises(RuntimeError, match=name):
        with TestClient(app):
            pass''','''    with pytest.raises(RuntimeError, match=name), TestClient(app):
        pass''')
open(p,'w').write(s)
EOF
uvx ruff format . && uvx ruff check . && uv run pytest -q | tail -2
cat > /work/handoff/worklog.md <<'EOF'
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
EOF
ursus check --strict; git add -A; git status --short
git commit -q -F - <<'EOF'
Add project scaffold, platform rules and equipment endpoints

Implements FND-SCAFFOLD, DATA-SCHEMA, the platform decisions and policies,
and EQUIP-01..03. No spec nodes changed.

Spec: FND-SCAFFOLD, DATA-SCHEMA, DEC-STACK, DEC-STORAGE, DEC-API, DEC-INPUT, POL-ERRORS, POL-AUTH, EQUIP-01, EQUIP-02, EQUIP-03

Open decisions:
- Path ids are ASCII digits only, max 19 characters; alternative: pydantic lax int (DEC-INPUT)
- /docs, /redoc, /openapi.json and slash redirects are off; alternative: FastAPI defaults (DEC-API)
- The category query is matched as sent, unstripped and unvalidated; alternative: validate like a body field (EQUIP-02)
- A non-ASCII staff key is matched against its UTF-8 bytes; alternative: latin-1 (POL-AUTH)
- PRAGMA foreign_keys is on; alternative: leave REFERENCES unenforced (DATA-SCHEMA)
- .python-version pins 3.13; alternative: any interpreter >=3.13 (DEC-STACK)
... [130 more characters]
````
<details><summary>result, 2353 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
2 files reformatted, 8 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
..............                                                           [100%]
14 passed in 0.65s
ok: 0 error(s), 0 warning(s)
A  .gitignore
A  .python-version
A  kitpool/__init__.py
A  kitpool/auth.py
A  kitpool/db.py
A  kitpool/equipment.py
A  kitpool/errors.py
A  kitpool/inputs.py
A  kitpool/main.py
A  pyproject.toml
A  tests/conftest.py
A  tests/test_equipment.py
A  tests/test_platform.py
A  uv.lock
    - .python-version pins 3.13; alternative: any interpreter >=3.13 (DEC-STACK)

 .gitignore              |   6 +
 .python-version         |   1 +
 kitpool/__init__.py     |   0
 kitpool/auth.py         |  18 +++
 kitpool/db.py           |  55 +++++++
 kitpool/equipment.py    |  65 +++++++++
 kitpool/errors.py       |  65 +++++++++
 kitpool/inputs.py       |  28 ++++
 kitpool/main.py         |  39 +++++
 pyproject.toml          |  17 +++
 tests/conftest.py       |  25 ++++
 tests/test_equipment.py |  54 +++++++
 tests/test_platform.py  | 197 +++++++++++++++++++++++++
 uv.lock                 | 377 ++++++++++++++++++++++++++++++++++++++++++++++++
 14 files changed, 947 insertions(+)
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/ [default: .]
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
````
</details>

**8. Bash** 
````
ursus sync -g . --code kitpool --code tests; git status --short
````
<details><summary>result, 45 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

U1 is built and committed as one commit: the project scaffold, the two database tables, the error and staff-key rules, strict input checks, and the three equipment endpoints (add, list with category filter, retire).

**Checks**
- **Tests:** 14 pass, and each node's named test also passes on its own.
- **Tests fail when they should:** none can run without the `kitpool` package. Removing the staff-key check or the error handlers, or loosening the ID or fee validation, each made tests fail.
- **Manual check:** adding and retiring an item worked against a real `uvicorn` server.
- **Graph:** `ursus check --strict`, `ursus fmt --check` and `ursus sync` are all clean.
- **Lint and types:** the repository has no lint or type-check setup. I ran `ruff check` and `ruff format` with default settings, which are clean after one fix and a reformat. I did not run a type check.

**Spec nodes changed:** none.

**Not followed or not verifiable**
- **Locking check:** the test that `DEC-STORAGE` names belongs to a later unit (`tests/test_loans.py`), so it can't run yet. Writes do use `BEGIN IMMEDIATE`, but no test proves the locking.
- I know of no other part of the spec for this unit that I didn't follow.

**Choices the spec didn't settle** (also listed in the commit message)
- **Path IDs:** only plain digits are accepted, so `+1`, `1.0` and `1_0` get a 422.
- **Extra routes:** `/docs`, `/redoc`, `/openapi.json` and the trailing-slash redirect are off; they all answer 404.
- **Category filter:** the value is matched exactly as sent, without stripping or validation.
- **Non-ASCII staff key:** it is compared as UTF-8 bytes.
- **Database:** foreign-key enforcement is turned on.
- **Python version:** I added `.python-version` set to 3.13, because `uv` otherwise picked 3.14.

The notes on spec gaps and tooling are in `/work/handoff/worklog.md`.
