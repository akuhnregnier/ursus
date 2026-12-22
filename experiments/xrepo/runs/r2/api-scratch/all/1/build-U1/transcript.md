# 1 / build-U1


**1. Bash** 
````
git log --oneline | head; git status; ls -la; cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs specgraph /work/handoff
````
<details><summary>result, 4025 chars</summary>

````
3ab25bf Add the Shiftbook spec graph
99d7c51 Initial commit
On branch main
nothing to commit, working tree clean
total 16
drwxr-xr-x 5 root root 4096 Dec 22 15:42 .
drwxrwxrwt 4 root root   80 Dec 22 15:42 ..
drwxr-xr-x 3 root root 4096 Dec 22 15:42 .claude
drwxr-xr-x 8 root root 4096 Dec 22 15:42 .git
drwxr-xr-x 3 root root 4096 Dec 22 15:42 specgraph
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

 
... [1525 more characters]
````
</details>

**2. Bash** 
````
cat /opt/ursus/docs/{workflow,constraints,cli,validation}.md; cat .claude/skills/ursus-author/SKILL.md; uv --version
````
<details><summary>result, 2125 chars</summary>

````
<persisted-output>
Output too large (36.6KB). Full output saved to: /root/.claude/projects/-work-shiftbook/68767c74-edbe-4d9f-9392-bd0d5f023c48/tool-results/bu8knfnqf.txt

Preview (first 2KB):
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat specgraph/graph.json; ls specgraph/nodes; ursus check --strict; cd specgraph/nodes; cat PEOPLE-03* PEOPLE-04* SHIFTS-03* SHIFTS-01* DOM-PERSON* SIGN* 2>/dev/null
````
<details><summary>result (error), 4982 chars</summary>

````
Exit code 1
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
      "id": "PLATFORM",
      "path": "nodes/layers/PLATFORM.json",
      "expectedType": "layer"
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
      "id": "DEC-STACK",
      "path": "nodes/decisions/DEC-STACK.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-SHAPES",
      "path": "nodes/decisions/DEC-SHAPES.json",
      "expectedType": "decision"
    },
    {
      "id": "POL-ERRORS",
      "path": "nodes/policies/POL-ERRORS.json",
      "expectedType": "policy"
    },
    {
      "id": "POL-AUTH",
      "path": "nodes/policies/POL-AUTH.json",
      "expectedType": "policy"
    },
    {
      "id": "POL-TIME",
      "path": "nodes/policies/POL-TIME.json",
      "expectedType": "policy"
    },
    {
      "id": "POL-ATOMIC",
      "path": "nodes/policies/POL-ATOMIC.json",
      "expectedType": "policy"
    },
    {
      "id": "FND-APP",
      "path": "nodes/foundations/FND-APP.json",
      "expectedType": "foundation"
    },
    {
      "id": "DOM-PERSON",
      "path": "nodes/domains/DOM-PERSON.json",
      "expectedType": "domain"
    },
    {
      "id": "DOM-SHIFT",
      "path": "nodes/domains/DOM-SHIFT.json",
      "expectedType": "domain"
    },
    {
      "id": "DOM-SIGNUP",
      "path": "nodes/domains/DOM-SIGNUP.json",
      "expectedType": "domain"
    },
    {
      "id": "POL-PROMOTE",
      "path": "nodes/policies/POL-PROMOTE.json",
      "expectedType": "policy"
    },
    {
      "id": "DOM-SWAP",
      "path": "nodes/domains/DOM-SWAP.json",
      "expectedType": "domain"
    },
    {
      "id": "PEOPLE-01",
      "path": "nodes/behaviors/PEOPLE-01.json",
      
... [2482 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shiftbook/68767c74-edbe-4d9f-9392-bd0d5f023c48/tool-results/bu8knfnqf.txt"
}
````
<details><summary>result, 39611 chars</summary>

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
... [37111 more characters]
````
</details>

**5. Bash** 
````
cd /work/shiftbook/specgraph/nodes; cat behaviors/{PEOPLE-0[34],SHIFTS-0*,SIGNUP-01}.json foundations/*.json; cat ../../.claude/skills/ursus-coherence/SKILL.md | head -30
````
<details><summary>result, 11321 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "PEOPLE-03",
  "type": "behavior",
  "title": "Deactivate a person who leaves",
  "expectation": "When a coordinator sends POST /people/{id}/deactivate, the person becomes inactive, all their signups (confirmed and waiting) for shifts that have not started are deleted, and the answer is 200 with their public form.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people.py::test_deactivate",
      "asserts": [
        "their token answers 401 afterwards",
        "their confirmed places in future shifts are free and go to the waiting list",
        "they are gone from future waiting lists",
        "signups in shifts that have already started stay",
        "repeating the call answers 200",
        "deactivating first-coordinator answers 403 forbidden",
        "an unknown id answers 404",
        "their open swap proposals, in both directions, can no longer be accepted"
      ]
    }
  ],
  "constraints": [
    "There is no reactivation. The email stays taken.",
    "A coordinator may deactivate themselves (except first-coordinator)."
  ],
  "links": {
    "implements": [
      "DOM-PERSON",
      "DOM-SIGNUP"
    ],
    "depends_on": [
      "SWAP-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "PEOPLE-04",
  "type": "behavior",
  "title": "See who you are and what you are signed up for",
  "expectation": "When a signed-in person sends GET /me, the answer is 200 with {id, name, email, role, shifts}, where shifts lists their signups for shifts that are not over, earliest first, each as {shift_id, title, starts_at, ends_at, status} plus position when status is waiting.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people.py::test_me",
      "asserts": [
        "a new person gets their name, role and an empty shifts array",
        "confirmed and waiting signups appear with status and position",
        "shifts that are over do not appear"
      ]
    }
  ],
  "metadata": {
    "rationale": "Decision for the owner: \"New people shouldn't feel lost\" is met by this one overview endpoint and by plain-language error messages; no onboarding flow, e-mails or help pages."
  },
  "links": {
    "implements": [
      "DOM-PERSON",
      "DOM-SIGNUP"
    ],
    "depends_on": [
      "SIGNUP-02"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SHIFTS-01",
  "type": "behavi
... [8821 more characters]
````
</details>

**6. MarkChapter** 
````
{
 "title": "Implementation"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**7. Bash** 
````
mkdir -p /work/shiftbook/shiftbook /work/shiftbook/tests && cd /work/shiftbook
cat > pyproject.toml <<'EOF'
[project]
name = "shiftbook"
version = "0.1.0"
description = "Shift planning and sign-ups for volunteers"
requires-python = ">=3.12"
dependencies = []

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
EOF
printf '__pycache__/\n*.pyc\n.venv/\n.pytest_cache/\n*.db\n' > .gitignore
uv add fastapi uvicorn icalendar && uv add --dev pytest httpx && cat pyproject.toml

touch shiftbook/__init__.py
cat > shiftbook/clock.py <<'EOF'
"""The only source of the current time. Call as clock.now() so tests can replace it."""

from datetime import UTC, datetime


def now() -> datetime:
    return datetime.now(UTC)
EOF

cat > shiftbook/times.py <<'EOF'
"""Reading and writing the UTC times of the API."""

import re
from datetime import UTC, datetime

_PATTERN = re.compile(
    r"([0-9]{4})-([0-9]{2})-([0-9]{2})T([0-9]{2}):([0-9]{2})(?::([0-9]{2})(?:\.[0-9]+)?)?Z"
)
MESSAGE = "must be a UTC time such as 2026-05-01T18:00Z, ending in Z"


def parse(text: str) -> datetime:
    """Parse an input time; fractions of a second are dropped."""
    match = _PATTERN.fullmatch(text)
    if not match:
        raise ValueError(MESSAGE)
    try:
        return datetime(*(int(part or 0) for part in match.groups()), tzinfo=UTC)
    except ValueError:
        raise ValueError(MESSAGE) from None


def format(moment: datetime) -> str:
    """YYYY-MM-DDTHH:MM:SSZ. These strings sort in time order."""
    return moment.astimezone(UTC).replace(tzinfo=None).isoformat(timespec="seconds") + "Z"
EOF

cat > shiftbook/errors.py <<'EOF'
"""The one error format, {"error": {"code": ..., "message": ...}}, for every failure."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

STATUSES = {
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
    "internal": 500,
}


class ApiError(Exception):
    """Raised by route code; the status follows from the code."""

    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


def _response(code: str, message: str) -> JSONResponse:
    headers = {"WWW-Authenticate": "Bearer"} if code == "unauthorized" else None
    return JSONResponse(
        {"error": {"code": code, "message": message}},
        status_code=STATUSES[code],
        headers=headers,
    )


def _describe(error: dict) -> str:
    """Turn one pydantic error into a sentence a new volunteer understands."""
    kind = error["type"]
    if kind == "json_invalid":
        return "The request body is not valid JSON."
    # loc starts with where the value came from, such as
... [14497 more characters]
````
<details><summary>result, 2063 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Using CPython 3.14.6
Creating virtual environment at: .venv
Resolved 18 packages in 100ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 17 packages in 31ms
 + annotated-doc==0.0.7
 + annotated-types==0.8.0
 + anyio==4.16.0
 + click==8.5.1
 + fastapi==0.168.4
 + h11==0.16.0
 + icalendar==7.3.3
 + idna==3.22
 + opentelemetry-api==1.46.2
 + pydantic==2.14.4
 + pydantic-core==2.50.5
 + python-dateutil==4.0.0
 + starlette==1.11.2
 + typing-extensions==4.16.0
 + typing-inspection==0.4.5
 + tzdata==2026.6
 + uvicorn==0.58.0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Resolved 27 packages in 124ms
Downloading pygments (1.2MiB)
 Downloaded pygments
Prepared 1 package in 56ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 8 packages in 17ms
 + certifi==2026.11.20
 + httpcore==1.0.9
 + httpx==0.29.0
 + iniconfig==2.3.1
 + packaging==26.4
 + pluggy==1.7.0
 + pygments==2.21.1
 + pytest==9.2.0
[project]
name = "shiftbook"
version = "0.1.0"
description = "Shift planning and sign-ups for volunteers"
requires-python = ">=3.12"
dependencies = [
    "fastapi>=0.168.4",
    "icalendar>=7.3.3",
    "uvicorn>=0.58.0",
]

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]

[dependency-groups]
dev = [
    "httpx>=0.29.0",
    "pytest>=9.2.0",
]
````
</details>

**8. Bash** 
````
python3 - <<'EOF'
import re
p='shiftbook/shifts.py'; s=open(p).read()
s=s.replace('''            # A model-wide error has no field of its own to be reported under.
            raise ApiError("invalid", "A shift must end after it starts, at most 12 hours later.")''','''            raise ValueError("A shift must end after it starts, at most 12 hours later.")''')
open(p,'w').write(s)
p='shiftbook/errors.py'; s=open(p).read()
s=s.replace('''    if not field:
        if kind''','''    context = error.get("ctx", {})
    if not field:
        if kind == "value_error":  # about the body as a whole, worded by our validator
            return str(context.get("error"))
        if kind''')
s=s.replace('''        return f"The field '{field}' is not allowed here."
    context = error.get("ctx", {})
''','''        return f"The field '{field}' is not allowed here."
''')
open(p,'w').write(s)
EOF
echo 3.13 > .python-version; rm -rf .venv; uv sync 2>&1 | tail -3; uv run python -V
cat > tests/conftest.py <<'EOF'
import pytest
from fastapi.testclient import TestClient

from shiftbook import clock
from shiftbook.main import app

ADMIN_TOKEN = "test-admin-token"


@pytest.fixture
def client(tmp_path, monkeypatch):
    """A running app on a fresh database."""
    monkeypatch.setenv("SHIFTBOOK_DB", str(tmp_path / "shiftbook.db"))
    monkeypatch.setenv("SHIFTBOOK_TOKEN", ADMIN_TOKEN)
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def admin():
    return {"Authorization": f"Bearer {ADMIN_TOKEN}"}


@pytest.fixture
def volunteer(client, admin):
    """Headers of a freshly added volunteer."""
    response = client.post(
        "/people",
        headers=admin,
        json={"name": "Vera", "email": "vera@example.org", "role": "volunteer"},
    )
    return {"Authorization": f"Bearer {response.json()['token']}"}


@pytest.fixture
def set_now(monkeypatch):
    def _set_now(moment):
        monkeypatch.setattr(clock, "now", lambda: moment)

    return _set_now
EOF
cat > tests/helpers.py <<'EOF'
def assert_error(response, status, code):
    """The POL-ERRORS shape: exactly a code and a non-empty message."""
    assert response.status_code == status, response.text
    body = response.json()
    assert list(body) == ["error"]
    assert sorted(body["error"]) == ["code", "message"]
    assert body["error"]["code"] == code
    assert body["error"]["message"].strip()
EOF
cat > tests/test_platform.py <<'EOF'
import hashlib
import os
import sqlite3
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from helpers import assert_error

from shiftbook import auth, db, errors
from shiftbook.main import app

ROOT = Path(__file__).resolve().parent.parent
SHIFT = {
    "title": "Kitchen",
    "starts_at": "2026-05-01T10:00Z",
    "ends_at": "2026-05-01T12:00Z",
    "places": 2,
}


def bearer(token):
    return {"Authorization": f"Bearer {token}"}
... [16282 more characters]
````
<details><summary>result (error), 2201 chars</summary>

````
Exit code 1
 + typing-inspection==0.4.5
 + tzdata==2026.6
 + uvicorn==0.58.0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Python 3.13.18
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
.................................................................        [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/fastapi/testclient.py:1
  /work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
65 passed, 1 warning in 1.28s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
E501 Line too long (101 > 100)
  --> shiftbook/main.py:35:101
   |
33 |         db.create_tables(connection)
34 |         connection.execute(
35 |             "INSERT OR IGNORE INTO people (id, name, role) VALUES (?, 'Coordinator', 'coordinator')",
   |                                                                                                     ^
36 |             (auth.FIRST_COORDINATOR_ID,),
37 |         )
   |

Found 1 error.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
unformatted: File would be reformatted
  --> shiftbook/people.py:58:31
   |
57 |     with auth.transaction_as(request, caller) as connection:
   -         if connection.execute(
   -             "SELECT 1 FROM people WHERE email_key = ?", (email_key,)
   -         ).fetchone():
58 +         if connection.execute("SELECT 1 FROM people WHERE email_key = ?", (email_key,)).fetchone():
59 |             raise ApiError("email_taken", "Someone with this email address already exists.")
   |

1 file would be reformatted, 14 files already formatted
````
</details>

Core code and 65 tests pass. Next I'm fixing lint, running mutation checks, then updating the spec graph and committing.


**9. Bash** 
````
export UV_SYSTEM_CERTS=1; unset UV_NATIVE_TLS
python3 - <<'EOF'
p='shiftbook/main.py'; s=open(p).read()
s=s.replace('''            "INSERT OR IGNORE INTO people (id, name, role) VALUES (?, 'Coordinator', 'coordinator')",''','''            "INSERT OR IGNORE INTO people (id, name, role)"
            " VALUES (?, 'Coordinator', 'coordinator')",''')
open(p,'w').write(s)
p='tests/test_platform.py'; s=open(p).read()
s=s.replace('''def test_a_transaction_locks''','''def test_set_now_replaces_the_clock(set_now):
    moment = datetime(2001, 2, 3, 4, 5, tzinfo=UTC)
    set_now(moment)
    assert clock.now() == moment


def test_a_transaction_locks''')
s=s.replace("from concurrent.futures import ThreadPoolExecutor\n","from concurrent.futures import ThreadPoolExecutor\nfrom datetime import UTC, datetime\n")
s=s.replace("import auth, db, errors\n","import auth, clock, db, errors\n")
open(p,'w').write(s)
EOF
cat >> pyproject.toml <<'EOF'

[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "W"]
EOF
uvx ruff format . ; uvx ruff check . ; uv run pytest -q 2>&1 | tail -3
git add -A; 
cat > /tmp/mutate.py <<'EOF'
import subprocess, pathlib
M = [
 ("shiftbook/main.py", 'value = os.environ.get(name, "")', 'value = os.environ.get(name, "x")', "platform"),
 ("shiftbook/main.py", "if not value:", "if value is None:", "platform"),
 ("shiftbook/main.py", "db.create_tables(connection)", "connection.execute('DROP TABLE IF EXISTS shifts'); db.create_tables(connection)", "platform"),
 ("shiftbook/main.py", ", redirect_slashes=False", "", "platform"),
 ("shiftbook/main.py", ", redoc_url=None", "", "platform"),
 ("shiftbook/errors.py", "(404, 405)", "(404,)", "platform"),
 ("shiftbook/errors.py", "== 400:", "== 499:", "platform"),
 ("shiftbook/errors.py", "app.add_exception_handler(Exception, _unexpected_error)", "pass", "platform"),
 ("shiftbook/auth.py", ' AND active", (value,)', '", (value,)', "platform"),
 ("shiftbook/auth.py", 'if caller.role != "coordinator":', "if False:", "platform people shifts"),
 ("shiftbook/auth.py", "if active is None:", "if False:", "platform"),
 ("shiftbook/auth.py", "return hashlib.sha256(token.encode()).hexdigest()", "return token", "platform"),
 ("shiftbook/db.py", '"BEGIN IMMEDIATE"', '"BEGIN"', "platform"),
 ("shiftbook/db.py", 'connection.execute("ROLLBACK")', 'connection.execute("COMMIT")', "platform"),
 ("shiftbook/db.py", "email_key TEXT UNIQUE", "email_key TEXT", "people"),
 ("shiftbook/times.py", r"(?:\.[0-9]+)?)?Z", r"(?:\.[0-9]+)?)?(?:Z|\+01:00)?", "platform"),
 ("shiftbook/people.py", "email_key = new.email.casefold()", "email_key = new.email.lower()", "people"),
 ("shiftbook/people.py", "email_key = new.email.casefold()", "email_key = new.email", "people"),
 ("shiftbook/people.py", 'r"[^@\\s]+@[^@\\s]+"', 'r".+@.+"', "people"),
 ("shiftbook/people.py", "return text(value, 100)", "return text(value, 101)", "people"),
 ("shiftbook/people.py", 'ORDER BY seq', 'ORDER BY name', "people"),
 ("shiftbook/pe
... [1550 more characters]
````
<details><summary>result, 4534 chars</summary>

````
1 file reformatted, 14 files left unchanged
All checks passed!

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
66 passed, 1 warning in 1.28s
caught  shiftbook/main.py value = os.environ.get(name, "") -> value = os.environ.get(name, "x") | 2 failed, 15 passed, 1 warning in 0.87s
caught  shiftbook/main.py if not value: -> if value is None: | 4 failed, 13 passed, 1 warning in 0.97s
caught  shiftbook/main.py db.create_tables(connection) -> connection.execute('DROP TABLE IF EXISTS shifts'); db.create_tables(connection) | 1 failed, 16 passed, 1 warning in 0.98s
caught  shiftbook/main.py , redirect_slashes=False ->  | 1 failed, 16 passed, 1 warning in 0.81s
caught  shiftbook/main.py , redoc_url=None ->  | 1 failed, 16 passed, 1 warning in 0.84s
caught  shiftbook/errors.py (404, 405) -> (404,) | 1 failed, 16 passed, 1 warning in 0.84s
caught  shiftbook/errors.py == 400: -> == 499: | 1 failed, 16 passed, 1 warning in 0.85s
caught  shiftbook/errors.py app.add_exception_handler(Exception, _unexpected_error) -> pass | 1 failed, 16 passed, 1 warning in 0.82s
caught  shiftbook/auth.py  AND active", (value,) -> ", (value,) | 1 failed, 16 passed, 1 warning in 0.79s
caught  shiftbook/auth.py if caller.role != "coordinator": -> if False: | 5 failed, 61 passed, 1 warning in 1.19s
caught  shiftbook/auth.py if active is None: -> if False: | 1 failed, 16 passed, 1 warning in 0.78s
caught  shiftbook/auth.py return hashlib.sha256(token.encode()).hexdigest() -> return token | 1 failed, 16 passed, 1 warning in 0.80s
caught  shiftbook/db.py "BEGIN IMMEDIATE" -> "BEGIN" | 2 failed, 15 passed, 1 warning in 0.94s
caught  shiftbook/db.py connection.execute("ROLLBACK") -> connection.execute("COMMIT") | 1 failed, 16 passed, 1 warning in 0.82s
caught  shiftbook/db.py email_key TEXT UNIQUE -> email_key TEXT | 1 failed, 24 passed, 1 warning in 0.24s
caught  shiftbook/times.py (?:\.[0-9]+)?)?Z -> (?:\.[0-9]+)?)?(?:Z|\+01:00)? | 1 failed, 16 passed, 1 warning in 0.81s
caught  shiftbook/people.py email_key = new.email.casefold() -> email_key = new.email.lower() | 1 failed, 24 passed, 1 warning in 0.25s
caught  shiftbook/people.py email_key = new.email.casefold() -> email_key = new.email | 4 failed, 21 passed, 1 warning in 0.25s
caught  shiftbook/people.py r"[^@\s]+@[^@\s]+" -> r".+@.+" | 2 failed, 23 passed, 1 warning in 0.25s
caught  shiftbook/people.py return text(value, 100) -> return text(value, 101) | 1 failed, 24 passed, 1 warning in 0.26s
caught  shiftbook/people
... [2034 more characters]
````
</details>

**10. Bash** 
````
head -c 15 x; echo; rm x
python3 - <<'EOF'
p='tests/test_people.py'; s=open(p).read()
head = s[:s.index('@pytest.mark.parametrize("role"')]
start = s.index('def test_add_person(client, admin, role):')
body = s[start:s.index('def test_add_person_compares')]
rest = s[s.index('def test_add_person_compares'):]
cases = rest[rest.index('@pytest.mark.parametrize(\n    "changes"'):rest.index('def test_add_person_refuses')]
listing = cases[cases.index('    [\n'):cases.rindex('    ],\n')+len('    ],\n')]
items = listing.strip().rstrip(',').strip()[1:-1]
bad = "BAD_PEOPLE = [" + items.replace("\n        ", "\n    ").rstrip() + "\n]\n"
refuse_start = rest.index('@pytest.mark.parametrize(\n    "changes"')
refuse_end = rest.index('def test_list_people')
rest = rest[:refuse_start] + rest[rest.index('def test_add_person_accepts'):rest.index('def test_add_person_is_for')] + rest[refuse_end:]
new = '''def test_add_person(client, admin):
    for number, role in enumerate(["volunteer", "coordinator"]):
        email = f"Kim{number}@Example.org"
        response = add(client, admin, name="  Kim Lee ", email=f" {email} ", role=role)
        assert response.status_code == 201
        person = response.json()
        token = person.pop("token")
        person_id = person.pop("id")
        assert person_id and person_id != "first-coordinator"
        assert person == {"name": "Kim Lee", "email": email, "role": role, "active": True}

        headers = {"Authorization": f"Bearer {token}"}
        assert client.get("/shifts", headers=headers).status_code == 200
        expected = 200 if role == "coordinator" else 403
        assert client.get("/people", headers=headers).status_code == expected
        if role == "volunteer":
            assert_error(add(client, headers, email="new@example.org"), 403, "forbidden")

    assert_error(add(client, admin, email="kIM0@eXAMPLE.ORG"), 409, "email_taken")
    for changes in BAD_PEOPLE:
        # Sent as text so that lone surrogates reach the app as JSON escapes.
        response = client.post(
            "/people",
            headers={**admin, "Content-Type": "application/json"},
            content=json.dumps({**KIM, **changes}),
        )
        assert_error(response, 422, "invalid")
    assert len(everyone(client, admin)) == 3


'''
open(p,'w').write(head + bad + "\n\n" + new + rest)

p='tests/test_shifts.py'; s=open(p).read()
start=s.index('def test_plan_shift(client, admin):'); within=s.index('@pytest.mark.parametrize', start)
happy=s[start:within]
bad_start=s.index('@pytest.mark.parametrize', within+10)
bad_end=s.index('def test_plan_shift_refuses')
block=s[bad_start:bad_end]
items=block[block.index('    [\n')+6:block.rindex('    ],')]
items=items.replace("\n        ", "\n    ").strip()
bad="BAD_SHIFTS = [\n    "+items+"\n]\n\n\n"
happy=happy.rstrip()+'''

    for changes in BAD_SHIFTS:
        assert_error(plan(client, admin, **changes), 422, "invalid")
    assert titles(client, admin) == ["Kitchen"]


'''
within_block=s[wi
... [1884 more characters]
````
<details><summary>result, 10168 chars</summary>

````
SQLite format 3
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
15 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
29 passed, 1 warning in 1.04s
import pytest
from helpers import assert_error

SHIFT = {
    "title": "Kitchen",
    "starts_at": "2026-05-01T10:00Z",
    "ends_at": "2026-05-01T12:00Z",
    "places": 2,
}


def plan(client, headers, **changes):
    return client.post("/shifts", headers=headers, json={**SHIFT, **changes})


def titles(client, headers, **params):
    response = client.get("/shifts", headers=headers, params=params)
    assert response.status_code == 200, response.text
    return [shift["title"] for shift in response.json()]


BAD_SHIFTS = [
    {"ends_at": "2026-05-01T22:00:01Z"},
    {"ends_at": "2026-05-01T10:00Z"},
    {"ends_at": "2026-05-01T09:59Z"},
    {"places": 0},
    {"places": 1001},
    {"places": 1.5},
    {"places": 2.0},
    {"places": "2"},
    {"places": True},
    {"title": "   "},
    {"title": "T" * 201},
    {"title": "two\nlines"},
    {"title": "two\u2028lines"},
    {"title": "two\u2029lines"},
    {"title": "bell\u0007"},
]


def test_plan_shift(client, admin, volunteer):
    assert_error(plan(client, volunteer), 403, "forbidden")
    response = plan(client, admin, title="  Kitchen ")
    assert response.status_code == 201
    shift = response.json()
    assert shift.pop("id")
    assert shift == {
        "title": "Kitchen",
        "starts_at": "2026-05-01T10:00:00Z",
        "ends_at": "2026-05-01T12:00:00Z",
        "places": 2,
        "taken": 0,
        "waiting": 0,
    }

    longest = plan(client, admin, ends_at="2026-05-01T22:00:00Z")
    assert longest.status_code == 201

    for changes in BAD_SHIFTS:
        assert_error(plan(client, admin, **changes), 422, "invalid")
    assert titles(client, admin) == ["Kitchen", "Kitchen"]


@pytest.mark.parametrize(
    "changes",
    [
        {"ends_at": "2026-05-01T10:00:01Z"},
        {"places": 1},
        {"places": 1000},
        {"title": "T" * 200},
        {"starts_at": "0999-01-01T10:00Z", "ends_at": "0999-01-01T11:00Z"},
    ],
)
def test_plan_shift_within_the_bounds(client, admin, changes):
    response = plan(client, admin, **changes)
    assert response.s
... [7668 more characters]
````
</details>

**11. Bash** 
````
rm x && git add tests && git status --short | grep -v '^A ' ; 
python3 - <<'EOF'
import json
def edit(path, constraint, asserts, command):
    d=json.load(open(path))
    d.setdefault("constraints",[]).extend(constraint)
    v=[v for v in d["verification"] if v["command"]==command][0]
    v["asserts"].extend(asserts)
    out={}
    for k in d:
        out[k]=d[k]
    # keep constraints next to the text they refine
    order=["$schema","id","type","title","statement","severity","category","verification","constraints","metadata","links"]
    out={k:d[k] for k in order if k in d}|{k:d[k] for k in d if k not in order}
    open(path,"w").write(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
base="specgraph/nodes/"
edit(base+"domains/DOM-PERSON.json",
 ["The email has exactly one @ with something on both sides, and contains no whitespace or control characters."],
 ["an email with a second @ or a control character answers 422"],"uv run pytest tests/test_people.py")
edit(base+"policies/POL-AUTH.json",
 ["The word Bearer is matched without regard to capitals, as HTTP defines schemes.",
  "The framework's /redoc page is switched off: /docs and /openapi.json are the only public framework pages."],
 ["bearer in lower case signs in","/docs and /openapi.json answer without a token"],
 "uv run pytest tests/test_platform.py::test_sign_in_and_roles")
edit(base+"policies/POL-ERRORS.json",
 ["A path with an added or missing trailing slash is an unknown path (no redirect), and /redoc is one too."],
 ["a known path with a trailing slash and /redoc answer 404 not_found"],
 "uv run pytest tests/test_platform.py::test_every_error_has_the_same_shape")
EOF
ursus fmt; git diff --stat specgraph; git diff specgraph; for i in DOM-PERSON POL-AUTH POL-ERRORS; do echo "== $i"; ursus affected $i; done; ursus check --strict; ursus fmt --check
````
<details><summary>result, 8197 chars</summary>

````
0 file(s) changed
 specgraph/nodes/domains/DOM-PERSON.json  | 6 +++++-
 specgraph/nodes/policies/POL-AUTH.json   | 8 ++++++--
 specgraph/nodes/policies/POL-ERRORS.json | 6 ++++--
 3 files changed, 15 insertions(+), 5 deletions(-)
diff --git a/specgraph/nodes/domains/DOM-PERSON.json b/specgraph/nodes/domains/DOM-PERSON.json
index ff494a1..fd6defe 100644
--- a/specgraph/nodes/domains/DOM-PERSON.json
+++ b/specgraph/nodes/domains/DOM-PERSON.json
@@ -9,8 +9,12 @@
       "command": "uv run pytest tests/test_people.py",
       "asserts": [
         "emails differing only in capitals collide",
-        "no response other than the creation answer contains a token"
+        "no response other than the creation answer contains a token",
+        "an email with a second @ or a control character answers 422"
       ]
     }
+  ],
+  "constraints": [
+    "The email has exactly one @ with something on both sides, and contains no whitespace or control characters."
   ]
 }
diff --git a/specgraph/nodes/policies/POL-AUTH.json b/specgraph/nodes/policies/POL-AUTH.json
index c93efac..43dbeff 100644
--- a/specgraph/nodes/policies/POL-AUTH.json
+++ b/specgraph/nodes/policies/POL-AUTH.json
@@ -11,14 +11,18 @@
       "asserts": [
         "no token and a wrong token answer 401",
         "a volunteer on a coordinator-only endpoint answers 403",
-        "the SHIFTBOOK_TOKEN value signs in as a coordinator"
+        "the SHIFTBOOK_TOKEN value signs in as a coordinator",
+        "bearer in lower case signs in",
+        "/docs and /openapi.json answer without a token"
       ]
     }
   ],
   "constraints": [
     "The SHIFTBOOK_TOKEN value signs in as the first coordinator: a stored person with id first-coordinator, name Coordinator, email null, role coordinator, created at startup if absent. They are an ordinary person (listed, can sign up, have a calendar) but can never be deactivated.",
     "The SHIFTBOOK_TOKEN value is compared with the value read at this startup and is not stored: after a restart with another value the old one no longer works.",
-    "Personal tokens are secrets.token_urlsafe(32); only their SHA-256 hex digest is stored."
+    "Personal tokens are secrets.token_urlsafe(32); only their SHA-256 hex digest is stored.",
+    "The word Bearer is matched without regard to capitals, as HTTP defines schemes.",
+    "The framework's /redoc page is switched off: /docs and /openapi.json are the only public framework pages."
   ],
   "metadata": {
     "rationale": "\"
... [5697 more characters]
````
</details>

**12. Bash** 
````
sed -i 's/A path with an added or missing trailing slash is/A path with an added trailing slash is/' specgraph/nodes/policies/POL-ERRORS.json
cat > /work/handoff/worklog.md <<'EOF'
# Work log, U1

- DOM-PERSON: "something@something" does not say whether a second @ or control characters are allowed. Wanted an exact rule. Own assumption: exactly one @, no control characters; recorded in the node. Minor.
- POL-AUTH: says nothing about FastAPI's /redoc (public by default) or the capitals of "Bearer". Own assumption: /redoc off, scheme case-insensitive; recorded in the node. Minor.
- POL-ERRORS: trailing slashes not mentioned; FastAPI redirects them by default. Elsewhere in the node ("unknown path is 404"): no redirect; recorded. Minor.
- POL-ATOMIC vs POL-ERRORS: all checks of a write belong in its transaction, but the 401/403-before-422 order needs sign-in before body validation. Own assumption: sign in first, check again under the write lock (auth.transaction_as). Minor.
- PEOPLE-01, SHIFTS-01 (verification): the command selects one test function, so all of the node's asserts must sit in that function; easy to miss. Found by rereading the commands; moved the asserts. Minor.
- DEC-STACK: names httpx as dev dependency, but the current Starlette TestClient warns that httpx is deprecated in favour of httpx2. Followed the spec; one warning remains. Minor.
- No lint or type checker is configured and none is named in the spec. Own assumption: ran ruff through uvx, settings in pyproject.toml, no new dependency; no type check. Minor.
EOF
ursus fmt --check; ursus check --strict; export UV_SYSTEM_CERTS=1; unset UV_NATIVE_TLS; uv run pytest -q 2>&1 | tail -3; uvx ruff check .; uvx ruff format --check .; uv lock --check
git add -A; git status --short; git commit -q -F - <<'EOF'
Add the project skeleton, sign-in, people and shift planning

Implements FND-APP, PEOPLE-01, PEOPLE-02, SHIFTS-01 and SHIFTS-02, with
the shared error, sign-in, time and transaction rules.

Open decisions:
- An email has exactly one @ and no control characters; alternative: any something@something (DOM-PERSON)
- "Bearer" is matched in any capitals; alternative: exact spelling (POL-AUTH)
- /redoc is switched off; alternative: public like /docs (POL-AUTH)
- A trailing slash answers 404; alternative: redirect (POL-ERRORS)

Spec: FND-APP, PEOPLE-01, PEOPLE-02, SHIFTS-01, SHIFTS-02
EOF
ursus sync --code shiftbook --code tests; git status --short; git log --oneline | head -1
````
<details><summary>result, 848 chars</summary>

````
ok: 0 error(s), 0 warning(s)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
29 passed, 1 warning in 1.15s
All checks passed!
15 files already formatted
Resolved 27 packages in 1ms
A  .gitignore
A  .python-version
A  pyproject.toml
A  shiftbook/__init__.py
A  shiftbook/auth.py
A  shiftbook/clock.py
A  shiftbook/db.py
A  shiftbook/errors.py
A  shiftbook/fields.py
A  shiftbook/main.py
A  shiftbook/people.py
A  shiftbook/shifts.py
A  shiftbook/times.py
M  specgraph/nodes/domains/DOM-PERSON.json
M  specgraph/nodes/policies/POL-AUTH.json
M  specgraph/nodes/policies/POL-ERRORS.json
A  tests/conftest.py
A  tests/helpers.py
A  tests/test_people.py
A  tests/test_platform.py
A  tests/test_shifts.py
A  uv.lock
ok: 0 of 1 change(s) break the spec/code rule
c4158db Add the project skeleton, sign-in, people and shift planning
````
</details>

I built U1 (skeleton, sign-in, people and shift planning) and committed it as one commit, `c4158db`.

**What's in it**
- The app in `shiftbook/`, with startup checks for `SHIFTBOOK_DB` and `SHIFTBOOK_TOKEN`, the single error format, Bearer sign-in with roles, UTC time handling and SQLite transactions.
- `POST /people`, `GET /people`, `POST /shifts` and `GET /shifts`. `taken` and `waiting` are 0 until signups exist, as SHIFTS-02 says.
- Tests and the shared fixtures in `tests/`, on Python 3.13 (pinned in `.python-version`).

**Checks**

| Check | Result |
|---|---|
| `uv run pytest` | 29 passed, 1 warning (Starlette says `httpx` is deprecated; I kept it because DEC-STACK names it) |
| `ruff check` and `ruff format --check` (run through `uvx`) | clean; the repository had no linter, so I added the settings to `pyproject.toml` |
| Type check | not run; none is configured |
| Mutation checks (break one line, expect a failing test) | every change was caught by the test files. Against PEOPLE-01's single-test command, two email-uniqueness changes slipped through; DOM-PERSON's whole-file command catches both |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync --code shiftbook --code tests` | all ok |

**Nodes changed**, to record choices the spec left open. Overrule any you disagree with:
- **DOM-PERSON:** an email has exactly one `@` and no whitespace or control characters.
- **POL-AUTH:** "Bearer" is accepted in any capitals, and FastAPI's `/redoc` page is switched off.
- **POL-ERRORS:** an added trailing slash gives 404 instead of a redirect.

**Not done yet, because it needs later units**
- POL-ATOMIC's test with 20 simultaneous signups needs the signup endpoints. For now, tests cover the write lock, rollback and 20 simultaneous additions of the same email.
- DEC-SHAPES's unknown-id test needs an endpoint with a shift id in its path.
- POL-TIME's "replacing the clock changes what counts as started" needs signups. For now, a test only checks that the clock can be replaced.

The work log is in `/work/handoff/worklog.md`.
