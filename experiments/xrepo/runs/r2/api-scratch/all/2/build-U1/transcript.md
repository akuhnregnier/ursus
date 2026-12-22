# 2 / build-U1


**1. Bash** 
````
cd /work/shiftbook; cat .claude/skills/ursus-implement/SKILL.md; ls -a; git log --oneline|head; git status --short; ls specgraph specgraph/* /work/handoff /opt/ursus/docs; cat CLAUDE.md README.md .gitignore
````
<details><summary>result (error), 3998 chars</summary>

````
Exit code 1
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Read all of it; every rule is binding. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore.

    A weak verification is replaced in the same change, never extended. A test you add for a stated property belongs in the node's `verification`: its `command` must run it and `asserts` must name the property.
5. **Record**, in the same commit as the code:
    - Every choice from step 3 that others could notice goes into the node it concerns
... [1498 more characters]
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs; cat workflow.md constraints.md cli.md minimalism.md; cat /work/shiftbook/.claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 2047 chars</summary>

````
<persisted-output>
Output too large (35.6KB). Full output saved to: /root/.claude/projects/-work-shiftbook/4691790a-170f-4a16-a07b-5724ac33904a/tool-results/bfef0tylg.txt

Preview (start and end):
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

[… 33.9KB omitted …]
8. **Remove or rename** (docs `workflow.md#remove-or-rename-a-node`). A behavior, contract or rule that is no longer wanted: `ursus remove ID`, in the commit that removes its code and tests. Never leave it with a note that it is obsolete. A replaced decision stays and is superseded (step 4). Run `ursus affected ID` before removing, since nothing lists it afterwards.
    - `remove` refuses while other nodes link to the node: reword or relink each of them first. `--unlink` only for links that no longer mean anything.
    - `ursus rename OLD NEW` only when the id misleads.
    - Both print `text still names ID: NODE FIELD`: edit each of these texts. Then search the rest of the repository for the old id.
9. **Read it as the implementer will.** `ursus context ID...` for the nodes that will be built together: is every rule they need there, does anything contradict, are the nodes under "Named in the text above but not included" linked if they are needed?
10. **Done when** `ursus check --strict` prints `ok: 0 error(s), 0 warning(s)` and `ursus fmt --check` exits 0. A formatter of the repository that also rewrites JSON must leave the graph directory alone (docs `cli.md#fmt`). Fix each finding at its code (validation (docs `validation.md`)). Never add status fields.
</persisted-output>
Shell cwd was reset to /work/shiftbook
````
</details>

**3. Bash** 
````
cd /work/shiftbook; cat specgraph/graph.json; ls specgraph/nodes/*; cat specgraph/nodes/policies/*; ursus check --strict; uv --version; python3 --version
````
<details><summary>result, 7898 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/graph.schema.json",
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "PEOPLE",
      "path": "nodes/features/PEOPLE.json",
      "expectedType": "feature"
    },
    {
      "id": "SHIFTS",
      "path": "nodes/features/SHIFTS.json",
      "expectedType": "feature"
    },
    {
      "id": "SIGNUP",
      "path": "nodes/features/SIGNUP.json",
      "expectedType": "feature"
    },
    {
      "id": "SWAPS",
      "path": "nodes/features/SWAPS.json",
      "expectedType": "feature"
    },
    {
      "id": "HOURS",
      "path": "nodes/features/HOURS.json",
      "expectedType": "feature"
    },
    {
      "id": "CALENDAR",
      "path": "nodes/features/CALENDAR.json",
      "expectedType": "feature"
    },
    {
      "id": "DIGEST",
      "path": "nodes/features/DIGEST.json",
      "expectedType": "feature"
    },
    {
      "id": "PLATFORM",
      "path": "nodes/layers/PLATFORM.json",
      "expectedType": "layer"
    },
    {
      "id": "FND-APP",
      "path": "nodes/foundations/FND-APP.json",
      "expectedType": "foundation"
    },
    {
      "id": "DEC-CLOCK",
      "path": "nodes/decisions/DEC-CLOCK.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-STORE",
      "path": "nodes/decisions/DEC-STORE.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-ERRORS",
      "path": "nodes/decisions/DEC-ERRORS.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-API",
      "path": "nodes/decisions/DEC-API.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-AUTH",
      "path": "nodes/decisions/DEC-AUTH.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-NEWCOMERS",
      "path": "nodes/decisions/DEC-NEWCOMERS.json",
      "expectedType": "decision"
    },
    {
      "id": "DOM-PERSON",
      "path": "nodes/domains/DOM-PERSON.json",
      "expectedType": "domain"
    },
    {
      "id": "PEOPLE-ADD",
      "path": "nodes/behaviors/PEOPLE-ADD.json",
      "expectedType": "behavior"
    },
    {
      "id": "PEOPLE-LIST",
      "path": "nodes/behaviors/PEOPLE-LIST.json",
      "expectedType": "behavior"
    },
    {
      "id": "PEOPLE-DEACT",
      "path": "nodes/behaviors/PEOPLE-DEACT.json",
      "expectedType": "behavior"
    },
    {
      "id": "DOM-SHIFT",
      "path": "nodes/domains/DOM-SHIFT.json",
      "expectedType": "domain"
    },
    {
      "id": "SHIFTS-PLAN",
      "path": "nodes/behaviors/
... [5398 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shiftbook/4691790a-170f-4a16-a07b-5724ac33904a/tool-results/bfef0tylg.txt"
}
````
<details><summary>result, 38490 chars</summary>

````
1	# Workflow with agents
2	
3	The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.
4	
5	!!! note
6	    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).
7	
8	## Implement a behavior
9	
10	1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
11	2. **Gather context.** What the agent must know:
12	    - the node itself: `expectation`, own `constraints`, `verification`;
13	    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
14	    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
15	    - the foundations the work relies on (scaffolding).
16	
17	    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
18	3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
19	4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
20	5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
21	6. **Check the graph** with `--strict` if the work touched it.
22	
23	## Change the graph
24	
25	1. State the change as a node or an edge edit, never as prose in the code.
26	2. Prefer editing an existing n
... [35990 more characters]
````
</details>

**5. Bash** 
````
cd /work/shiftbook/specgraph/nodes; cat behaviors/PEOPLE-{ADD,DEACT}.json behaviors/SHIFTS-*.json behaviors/CALENDAR*.json layers/* features/P* features/SH* foundations/*
````
<details><summary>result, 9684 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "PEOPLE-ADD",
  "type": "behavior",
  "title": "Add a person",
  "expectation": "When a coordinator sends POST /people with name, email and role, the person is created active and answered 201 with the person plus `token`.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people_add.py",
      "asserts": [
        "201 with id, name, email, role, active true and token",
        "the returned token authenticates with the given role",
        "no later response contains the token",
        "the same email in another capitalisation is 409 email_taken",
        "an unknown role is 422 invalid",
        "a volunteer is answered 403 forbidden"
      ]
    }
  ],
  "links": {
    "implements": [
      "DOM-PERSON"
    ],
    "depends_on": [
      "FND-APP"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "PEOPLE-DEACT",
  "type": "behavior",
  "title": "Deactivate a person who leaves",
  "expectation": "When a coordinator sends POST /people/{id}/deactivate, the person becomes inactive, loses every confirmed place and waiting entry in shifts that have not started, and is answered 200 with the person.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people_deact.py",
      "asserts": [
        "their token is 401 afterwards",
        "confirmed places and waiting entries in not-started shifts are gone, also less than 24 hours before the start",
        "places in started or past shifts remain (still listed by GET /shifts/{id}/people)",
        "a freed place goes to the first eligible waiting person",
        "deactivating again answers 200 and changes nothing",
        "an unknown id is 404 and a volunteer is 403"
      ]
    }
  ],
  "links": {
    "implements": [
      "DOM-PERSON"
    ],
    "depends_on": [
      "SIGNUP-TAKE"
    ]
  },
  "metadata": {
    "notes": "Built with the signup unit, because it needs signups. Coordinators may deactivate anyone, themself included; the environment token keeps working regardless. There is no reactivation."
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SHIFTS-CHANGE",
  "type": "behavior",
  "title": "Change title or places",
  "expectation": "When a coordinator sends PATCH /shifts/{id} with title and/or places, those values change and the shift is answered 200; an empty object changes nothing. Any other field, the times included, is 422 i
... [7184 more characters]
````
</details>

**6. Bash** 
````
mkdir -p /work/shiftbook/shiftbook /work/shiftbook/tests && cd /work/shiftbook
cat > pyproject.toml <<'EOF'
[project]
name = "shiftbook"
version = "0.1.0"
description = "Shift planning for volunteers"
requires-python = ">=3.13"
dependencies = []

[dependency-groups]
dev = []

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]
EOF
printf '.venv/\n__pycache__/\n*.db\n' > .gitignore
uv add fastapi 2>&1 | tail -15; uv add --dev pytest httpx 2>&1 | tail -15
: > shiftbook/__init__.py

cat > shiftbook/clock.py <<'EOF'
"""The one source of the current time. Call it as `clock.now()` so tests can replace it."""

from datetime import UTC, datetime


def now() -> datetime:
    return datetime.now(UTC)
EOF

cat > shiftbook/db.py <<'EOF'
"""SQLite access: one connection per use, writes serialised with BEGIN IMMEDIATE."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager

BUSY_TIMEOUT_SECONDS = 10

SCHEMA = (
    """
    CREATE TABLE IF NOT EXISTS people (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        email_key TEXT NOT NULL UNIQUE,
        role TEXT NOT NULL CHECK (role IN ('volunteer', 'coordinator')),
        active INTEGER NOT NULL,
        token_hash TEXT NOT NULL UNIQUE
    )
    """,
    # Times are stored in the wire format, so text order is time order.
    """
    CREATE TABLE IF NOT EXISTS shifts (
        id TEXT PRIMARY KEY,
        title TEXT NOT NULL,
        starts_at TEXT NOT NULL,
        ends_at TEXT NOT NULL,
        places INTEGER NOT NULL
    )
    """,
)


def connect(path: str) -> sqlite3.Connection:
    # isolation_level=None: transactions are only the ones opened explicitly.
    connection = sqlite3.connect(path, timeout=BUSY_TIMEOUT_SECONDS, isolation_level=None)
    connection.row_factory = sqlite3.Row
    return connection


@contextmanager
def read(path: str) -> Iterator[sqlite3.Connection]:
    connection = connect(path)
    try:
        yield connection
    finally:
        connection.close()


@contextmanager
def write(path: str) -> Iterator[sqlite3.Connection]:
    """One transaction holding the write lock; any exception rolls it back."""
    with read(path) as connection:
        connection.execute("BEGIN IMMEDIATE")
        try:
            yield connection
            connection.execute("COMMIT")
        except BaseException:
            connection.rollback()
            raise


def create_tables(path: str) -> None:
    with write(path) as connection:
        for statement in SCHEMA:
            connection.execute(statement)
EOF

cat > shiftbook/errors.py <<'EOF'
"""The one error shape: {"error": {"code": ..., "message": ...}}."""

from collections.abc import Sequence
from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from starlette.exceptions import HTTPException

STATUS = {
    "unauth
... [14278 more characters]
````
<details><summary>result, 3450 chars</summary>

````
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 11 packages in 17ms
 + annotated-doc==0.0.7
 + annotated-types==0.8.0
 + anyio==4.16.0
 + fastapi==0.168.4
 + idna==3.22
 + opentelemetry-api==1.46.2
 + pydantic==2.14.4
 + pydantic-core==2.50.5
 + starlette==1.11.2
 + typing-extensions==4.16.0
 + typing-inspection==0.4.5
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Resolved 22 packages in 62ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 9 packages in 23ms
 + certifi==2026.11.20
 + h11==0.16.0
 + httpcore==1.0.9
 + httpx==0.29.0
 + iniconfig==2.3.1
 + packaging==26.4
 + pluggy==1.7.0
 + pygments==2.21.1
 + pytest==9.2.0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
/work/shiftbook/.venv/lib/python3.14/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
  from starlette.testclient import TestClient as TestClient  # noqa
201 {"id":"bfb464c84860442e9f05eebd7179cc8d","name":"a","email":"a@b","role":"volunteer","active":true,"token":"uO1EysnJ4o0CrpL_t5l8eIkC-qRRs_MdT7IiV3-Ghk0"}
422 {"error":{"code":"invalid","message":"The request body is invalid: Input should be a valid dictionary or object to extract fields from."}}
422 {"error":{"code":"invalid","message":"The body field 'name' is invalid: control characters and line breaks are not allowed."}}
422 {"error":{"code":"invalid","message":"The request body could not be read; send JSON in UTF-8."}}
422 {"error":{"code":"invalid","message":"The request body is not valid JSON; send a JSON object."}}
401 {"error":{"code":"unauthorized","message":"Send a valid token as 'Authorization: Bearer <token>'."}}
201 {"id":"2ee8e90e853d4467bdbdab63b642a9ca","title":"t","starts_at":"202
... [950 more characters]
````
</details>

**7. Bash** 
````
echo 3.13 > .python-version && rm -rf .venv && uv sync 2>&1 | tail -3
python3 - <<'EOF'
p='shiftbook/errors.py'
s=open(p).read()
s=s.replace('''    reason = str(''','''    if kind == "model_attributes_type":
        return "Send a JSON object with the header 'Content-Type: application/json'."
    reason = str(''')
open(p,'w').write(s)
EOF
cat > tests/conftest.py <<'EOF'
from datetime import UTC, datetime

import pytest
from fastapi.testclient import TestClient

from shiftbook import clock
from shiftbook.main import app

COORDINATOR_TOKEN = "first-coordinator-token"


@pytest.fixture
def db_path(tmp_path, monkeypatch):
    path = tmp_path / "shiftbook.db"
    monkeypatch.setenv("SHIFTBOOK_DB", str(path))
    monkeypatch.setenv("SHIFTBOOK_TOKEN", COORDINATOR_TOKEN)
    return path


@pytest.fixture
def client(db_path):
    with TestClient(app) as client:
        yield client


@pytest.fixture
def coordinator():
    return {"Authorization": f"Bearer {COORDINATOR_TOKEN}"}


@pytest.fixture
def make_person(client, coordinator):
    """Create a person; returns (the person without token, their headers)."""
    count = 0

    def make(role="volunteer", name=None, email=None):
        nonlocal count
        count += 1
        body = {
            "name": name or f"Person {count}",
            "email": email or f"person{count}@example.org",
            "role": role,
        }
        response = client.post("/people", json=body, headers=coordinator)
        assert response.status_code == 201, response.text
        person = response.json()
        token = person.pop("token")
        return person, {"Authorization": f"Bearer {token}"}

    return make


class FakeClock:
    def __init__(self):
        self.time = datetime(2026, 1, 15, 12, 0, tzinfo=UTC)

    def set(self, time):
        self.time = time


@pytest.fixture
def fake_clock(monkeypatch):
    fake = FakeClock()
    monkeypatch.setattr(clock, "now", lambda: fake.time)
    return fake
EOF
cat > tests/helpers.py <<'EOF'
def assert_error(response, status, code):
    """The response is an error in the one common shape."""
    assert response.status_code == status, response.text
    body = response.json()
    assert set(body) == {"error"}
    assert set(body["error"]) == {"code", "message"}
    assert body["error"]["code"] == code
    assert body["error"]["message"]


def shift_body(**changes):
    return {
        "title": "Soup kitchen",
        "starts_at": "2026-02-01T10:00:00Z",
        "ends_at": "2026-02-01T12:00:00Z",
        "places": 3,
    } | changes


def person_body(**changes):
    return {"name": "Ada", "email": "ada@example.org", "role": "volunteer"} | changes
EOF
cat > tests/test_fnd_app.py <<'EOF'
import os
import subprocess
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from helpers import shift_body

from shiftbook.main import app

ROOT = Path(__file__).parent.parent


def test_import_needs_no_environment(tmp_path):
    environment = {k: v
... [25185 more characters]
````
<details><summary>result, 1028 chars</summary>

````
 + starlette==1.11.2
 + typing-extensions==4.16.0
 + typing-inspection==0.4.5
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Python 3.13.18
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
........................................................................ [ 52%]
..................................................................       [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/fastapi/testclient.py:1
  /work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
138 passed, 1 warning in 2.85s
````
</details>

All 138 tests pass. Next I'm running lint and type checks, then breaking the code on purpose to confirm the tests catch it.


**8. Bash** 
````
uvx ruff check . 2>&1 | tail -20; uvx ruff format --diff --line-length 100 . 2>&1 | head -40; uvx --with-requirements <(uv export -q 2>/dev/null) mypy --python-executable .venv/bin/python shiftbook 2>&1 | tail
cat > /tmp/mutate.py <<'EOF'
import subprocess, sys, pathlib
M = [
 ("main","    db.create_tables(app.state.db_path)\n","    pass\n","fnd_app"),
 ("main","if not value:","if value is None:","fnd_app"),
 ("db",'"CREATE TABLE IF NOT EXISTS shifts','"CREATE TABLE IF NOT EXISTS shifts',None),
 ("db","    with write(path) as connection:\n        for","    pathlib_unused = 0\n    with write(path) as connection:\n        connection.execute('DROP TABLE IF EXISTS shifts')\n        for","fnd_app"),
 ("db",'execute("BEGIN IMMEDIATE")','execute("BEGIN")',"dec_store"),
 ("db","connection.rollback()","connection.commit()","dec_store"),
 ("db","BUSY_TIMEOUT_SECONDS = 10","BUSY_TIMEOUT_SECONDS = 0.1","dec_store"),
 ("clock","return datetime.now(UTC)","return datetime.now()","dec_clock"),
 ("errors","(404, 405)","(404,)","dec_errors"),
 ("errors","if error.status_code == 400:","if error.status_code == 0:","dec_errors"),
 ("errors","app.add_exception_handler(Exception, _unexpected)","pass","dec_errors"),
 ("errors",'"The request body has an unknown field;','f"The request body has an unknown field {location};',"dec_errors"),
 ("main","    redirect_slashes=False,\n","","dec_errors"),
 ("wire",'extra="forbid", ','',"dec_errors"),
 ("wire",', strict=True','',"dec_api"),
 ("wire",'(?:\\.[0-9]+)?Z','(?:\\.[0-9]+)?(?:Z|\\+00:00)?',"dec_api"),
 ("wire",'(?:\\.[0-9]+)?Z','Z',"dec_api"),
 ("wire",'"Cc", "Zl"','"Zl"',"dec_api"),
 ("wire",'"Zl", "Zp", ','',"dec_api"),
 ("wire","value = printable(value.strip())","value = printable(value)","dec_api"),
 ("wire","<= 200","<= 201","dec_api"),
 ("wire","not 1 <=","not 0 <=","dec_api"),
 ("auth","if credentials is not None:","if credentials is None:\n        return User('coordinator', None)\n    if credentials is not None:","dec_auth"),
 ("auth"," AND active = 1","","dec_auth"),
 ("auth",'User("coordinator", None)','User("coordinator", "env")',"dec_auth"),
 ("auth",'os.fsencode(request.app.state.token)','request.app.state.token.encode("latin-1")',"dec_auth"),
 ("auth","hashlib.sha256(token).hexdigest()","token.decode()","dec_auth"),
 ("people","token_urlsafe(32)","token_urlsafe(8)","dec_auth"),
 ("auth",'if user.role != "coordinator":','if False:',"people_add"),
 ("auth",'if user.role != "coordinator":','if False:',"people_list"),
 ("auth",'if user.role != "coordinator":','if False:',"shifts_plan"),
 ("people","email_key = new.email.casefold()","email_key = new.email.lower()","dom_person"),
 ("people","email_key = new.email.casefold()","email_key = new.email","people_add"),
 ("people",' or "@" in domain','',"dom_person"),
 ("people","local and at and domain","at","dom_person"),
 ("people","> 254","> 255","dom_person"),
 ("people","value = printable(value.strip())","value = value.strip()","dom_person"),
 ("people","(row[\"name\
... [1411 more characters]
````
<details><summary>result, 1610 chars</summary>

````
 9 |
10 |   _TIME = re.compile(r"([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2})(?:\.[0-9]+)?Z")
   |
help: Organize imports
   |
7  |
   - from pydantic import AfterValidator, BaseModel, ConfigDict, PlainSerializer, PlainValidator, WithJsonSchema
8  + from pydantic import (
9  +     AfterValidator,
10 +     BaseModel,
11 +     ConfigDict,
12 +     PlainSerializer,
13 +     PlainValidator,
14 +     WithJsonSchema,
15 + )
16 |
   |

Found 1 error.
[*] 1 fixable with the `--fix` option.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
--- shiftbook/wire.py
+++ shiftbook/wire.py
@@ -5,7 +5,14 @@
 from datetime import UTC, datetime
 from typing import Annotated
 
-from pydantic import AfterValidator, BaseModel, ConfigDict, PlainSerializer, PlainValidator, WithJsonSchema
+from pydantic import (
+    AfterValidator,
+    BaseModel,
+    ConfigDict,
+    PlainSerializer,
+    PlainValidator,
+    WithJsonSchema,
+)
 
 _TIME = re.compile(r"([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2})(?:\.[0-9]+)?Z")
 

1 file would be reformatted, 23 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Installed 25 packages in 18ms
Success: no issues found in 9 source files
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
done 50
?? .gitignore
?? .python-version
?? pyproject.toml
?? shiftbook/
?? tests/
?? uv.lock
````
</details>

**9. Bash** 
````
python3 - <<'EOF'
import json, pathlib, re
# move the query-parameter test to the node that states the rule
p=pathlib.Path('tests/test_shifts_list.py'); s=p.read_text()
a=s.index('def test_unknown_query'); b=s.index('def test_volunteers_can_list')
p.write_text(s[:a]+s[b:])
with open('tests/test_dec_api.py','a') as f:
    f.write('''

def test_unknown_query_parameters_are_ignored(client, coordinator):
    client.post("/shifts", json=shift_body(), headers=coordinator)
    response = client.get("/shifts?page=2", headers=coordinator)
    assert response.status_code == 200
    assert len(response.json()) == 1
''')

def edit(path, asserts, **replace):
    p=pathlib.Path('specgraph/nodes')/path
    n=json.loads(p.read_text())
    for field,(old,new) in replace.items():
        assert old in n[field]; n[field]=n[field].replace(old,new)
    n['verification'][0]['asserts']+=asserts
    p.write_text(json.dumps(n,indent=2,ensure_ascii=False)+'\n')

edit('decisions/DEC-API.json',
 ["names and titles are trimmed before the 1 to 200 character limit applies",
  "line and paragraph separators (U+2028, U+2029) are 422 invalid in a name or title",
  "an unknown query parameter is ignored"],
 statement=("without control characters (so no line breaks).",
  "without control characters, line or paragraph separators or unpaired surrogates (so no line breaks). Unknown query parameters are ignored; a known one with a bad value is invalid."))
edit('domains/DOM-PERSON.json',
 ["an email is trimmed before the 254 character limit applies and is returned as written",
  "an email with a control character or longer than 254 characters is 422 invalid"],
 statement=("with exactly one `@` that has text on both sides;",
  "with exactly one `@` that has text on both sides, without control characters, line or paragraph separators or unpaired surrogates;"))
edit('decisions/DEC-CLOCK.json',["no module other than shiftbook.clock reads the current time, in Python or SQL"])
edit('decisions/DEC-STORE.json',["a change waits for another writer's lock, with a busy timeout of at least 5 seconds"])
edit('decisions/DEC-ERRORS.json',["an error message does not repeat a token sent in the request"])
edit('decisions/DEC-AUTH.json',["the token of an inactive person is 401","the environment token has no person id"])
edit('behaviors/PEOPLE-LIST.json',["equal names are ordered by id"])
edit('behaviors/SHIFTS-LIST.json',["shifts with the same start are ordered by id","past shifts are listed"])
EOF
uvx ruff format . 2>&1 | tail -2; uvx ruff check . 2>&1 | tail -3; uvx ruff format --check . 2>&1|tail -1
uv run pytest -q 2>&1 | tail -3
uv run python /tmp/mutate.py 2>&1 | grep -v UV_
for i in DEC-API DOM-PERSON DEC-CLOCK DEC-STORE DEC-ERRORS DEC-AUTH PEOPLE-LIST SHIFTS-LIST; do echo "== $i"; ursus affected $i; done
ursus fmt; ursus check --strict; ursus fmt --check && echo fmtok; git diff --stat
````
<details><summary>result, 8970 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
18 files reformatted, 6 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
24 files already formatted

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
138 passed, 1 warning in 2.87s
done 50
== DEC-API
decided	PEOPLE	1	People and access
decided	SHIFTS	1	Shifts
decided	SIGNUP	1	Signing up and waiting list
decided	SWAPS	1	Swapping shifts
decided	HOURS	1	Worked hours
decided	CALENDAR	1	Calendar feed
decided	DIGEST	1	Hallway digest
decided	FND-APP	1	Project scaffolding and test harness
decided	DEC-CLOCK	1	One replaceable clock
decided	DEC-STORE	1	SQLite access with serialised writes
decided	DEC-ERRORS	1	One error shape for every failure
decided	DEC-AUTH	1	Tokens and who the environment token is
decided	DEC-NEWCOMERS	1	What 'new people shouldn't feel lost' means
decided	DOM-PERSON	2	Person
decided	PEOPLE-ADD	2	Add a person
decided	PEOPLE-LIST	2	List people
decided	PEOPLE-DEACT	2	Deactivate a person who leaves
decided	DOM-SHIFT	2	Shift
decided	SHIFTS-PLAN	2	Plan a shift
decided	SHIFTS-LIST	2	List shifts
decided	SHIFTS-CHANGE	2	Change title or places
decided	DOM-SIGNUP	2	Signup: place or waiting entry
decided	POL-PROMOTE	2	Free places go to the waiting list at once
decided	SIGNUP-TAKE	2	Sign up for a shift
decided	SIGNUP-WHO	2	See who is on a shift
decided	SIGNUP-DROP	2	Drop out of a shift
decided	SIGNUP-REMOVE	2	Coordinator takes someone off a shift
decided	DOM-SWAP	2	Swap proposal
decided	SWAPS-PROPOSE	2	Propose a swap
decided	SWAPS-INBOX	2	See proposals made to me
decided	SWAPS-ACCEPT	2	Accept a swap
decided	SWAPS-DECLINE	2	Decline a swap
decided	HOURS-MONTH	2	Monthly worked hours
decided	CALENDAR-URL	2	Get my calendar address
decided	CALENDAR-FEED	2	Serve the personal iCalendar feed
decided	DIGEST-WEEK	2	Hallway digest
== DOM-PERSON
constrained	HOURS-MONTH	0	Monthly worked hours
implementers	PEOPLE-ADD	1	Add a person
implementers	PEOPLE-DEACT	1	Deactivate a person who leaves
implementers	PEOPLE-LIST	1	List people
== DEC-CLOCK
decided	PEOPLE	1	People and access
decided	SHIFTS	1	Shifts
decided	SIGNUP	1	Signing up and waiting list
decided	SWAPS	1	Swapping shifts
decided	HOURS	1	Worked hours
decided	CALENDAR	1	Calendar feed
decided	DIGEST	1	Hallway digest
decided	FND-APP	1	Project sca
... [6470 more characters]
````
</details>

**10. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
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
EOF
rm -f /tmp/probe.py
git add -A && git commit -q -F - <<'EOF'
Add scaffolding, platform conventions, people and shift planning

Implements FND-APP, PEOPLE-ADD, PEOPLE-LIST, SHIFTS-PLAN and SHIFTS-LIST
with the platform decisions and the person and shift domains. taken and
waiting are 0 until signups exist.

Open decisions:
- unknown query parameters are ignored; alternative: 422 invalid (DEC-API)
- U+2028, U+2029 and surrogates are rejected in names and titles; alternative: only control characters (DEC-API)
- control characters and line breaks are rejected in email; alternative: accept (DOM-PERSON)
- no ASGI server among the dependencies; alternative: add uvicorn (FND-APP)
EOF
git status --short; git log --oneline | head -1; ursus sync --code shiftbook --code tests; ursus check --strict
for n in fnd_app people_add people_list shifts_plan shifts_list dec_clock dec_store dec_errors dec_api dec_auth dec_newcome
... [107 more characters]
````
<details><summary>result, 681 chars</summary>

````
3877ef1 Add scaffolding, platform conventions, people and shift planning
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
fnd_app: 7 passed, 1 warning in 0.61s
people_add: 7 passed, 1 warning in 0.08s
people_list: 3 passed, 1 warning in 0.07s
shifts_plan: 6 passed, 1 warning in 0.07s
shifts_list: 15 passed, 1 warning in 0.18s
dec_clock: 3 passed, 1 warning in 0.01s
dec_store: 4 passed, 1 warning in 1.20s
dec_errors: 17 passed, 1 warning in 0.13s
dec_api: 36 passed, 1 warning in 0.24s
dec_auth: 12 passed, 1 warning in 0.10s
dec_newcomers: 3 passed, 1 warning in 0.04s
dom_person: 15 passed, 1 warning in 0.12s
dom_shift: 10 passed, 1 warning in 0.09s
````
</details>

I've built U1 (scaffolding, platform conventions, people and shift planning) and committed it as `3877ef1`.

**What's in it**
- A uv project on Python 3.13, with the app at `shiftbook.main:app`.
- A replaceable clock, SQLite storage with serialised writes, the single error shape, bearer-token auth with roles, and the wire format rules.
- `POST /people`, `GET /people`, `POST /shifts` and `GET /shifts`.
- `taken` and `waiting` are always 0 until signups exist.

**Checks**
- `uv run pytest`: 138 passed. Each of the brief's verification files also passes on its own. There is one warning: Starlette says `httpx` is deprecated for its test client, but FND-APP names `httpx`, so I kept it.
- I broke the code on purpose in 49 ways, and a test failed every time.
- The repository had no lint or type setup, so I ran `ruff check`, `ruff format --check` and `mypy shiftbook` with default settings. All are clean.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync --code shiftbook --code tests` are all ok.

**Nodes changed**
- **Rules changed:**
  - DEC-API: unknown query parameters are ignored. Names and titles also reject Unicode line and paragraph separators and unpaired surrogates.
  - DOM-PERSON: emails reject those same characters and control characters.
- **Only test assertions added:** DEC-CLOCK, DEC-STORE, DEC-ERRORS, DEC-AUTH, PEOPLE-LIST and SHIFTS-LIST.

The rule changes were my own choices where the spec was silent, so overrule any you disagree with. They're also listed under `Open decisions:` in the commit message.

**Where I fell short of the spec**
- **DEC-CLOCK:** one assertion says replacing the clock changes what the service treats as now. Nothing in this unit depends on the time, so I could only test that the clock can be replaced and that no other module reads the time. The signup unit should test it properly.

**Before you run it:** no web server is among the dependencies because the spec names none. Start it with `SHIFTBOOK_DB=... SHIFTBOOK_TOKEN=... uv run --with uvicorn uvicorn shiftbook.main:app`; I didn't try this command, as the tests run the app in-process.

The work log is in `/work/handoff/worklog.md`.
