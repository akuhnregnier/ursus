# 2 / build-U2


**1. Bash** 
````
cd /work/shiftbook; git log --oneline; git status; ls -a . .claude .claude/skills shiftbook tests specgraph /work/handoff; cat .claude/skills/ursus-implement/SKILL.md; cat CLAUDE.md README* pyproject.toml
````
<details><summary>result (error), 4727 chars</summary>

````
Exit code 1
3877ef1 Add scaffolding, platform conventions, people and shift planning
fecc3d4 Add Shiftbook spec graph
3055e52 Initial commit
On branch main
nothing to commit, working tree clean
.:
.
..
.claude
.git
.gitignore
.mypy_cache
.pytest_cache
.python-version
.ruff_cache
.venv
pyproject.toml
shiftbook
specgraph
tests
uv.lock

.claude:
.
..
skills

.claude/skills:
.
..
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/work/handoff:
.
..

shiftbook:
.
..
__init__.py
auth.py
clock.py
db.py
errors.py
main.py
people.py
shifts.py
wire.py

specgraph:
.
..
graph.json
nodes

tests:
.
..
conftest.py
helpers.py
test_dec_api.py
test_dec_auth.py
test_dec_clock.py
test_dec_errors.py
test_dec_newcomers.py
test_dec_store.py
test_dom_person.py
test_dom_shift.py
test_fnd_app.py
test_people_add.py
test_people_list.py
test_shifts_list.py
test_shifts_plan.py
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
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each 
... [2227 more characters]
````
</details>

**2. Bash** 
````
cd /work/shiftbook; cat shiftbook/*.py
````
<details><summary>result, 15543 chars</summary>

````
"""Bearer tokens and roles."""

import hashlib
import hmac
import os
from dataclasses import dataclass
from typing import Annotated

from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from shiftbook import db
from shiftbook.errors import ApiError

_bearer = HTTPBearer(auto_error=False)


@dataclass(frozen=True)
class User:
    role: str
    person_id: str | None  # None for the environment token, which is not a person


def token_hash(token: bytes) -> str:
    return hashlib.sha256(token).hexdigest()


def current_user(
    request: Request,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)],
) -> User:
    if credentials is not None:
        token = credentials.credentials.encode("latin-1")  # the header's raw bytes
        if hmac.compare_digest(token, os.fsencode(request.app.state.token)):
            return User("coordinator", None)
        with db.read(request.app.state.db_path) as connection:
            row = connection.execute(
                "SELECT id, role FROM people WHERE token_hash = ? AND active = 1",
                (token_hash(token),),
            ).fetchone()
        if row is not None:
            return User(row["role"], row["id"])
    raise ApiError(
        "unauthorized", "Send a valid token as 'Authorization: Bearer <token>'."
    )


def coordinator(user: Annotated[User, Depends(current_user)]) -> User:
    if user.role != "coordinator":
        raise ApiError(
            "forbidden", "Only a coordinator can do this; ask one to do it for you."
        )
    return user
"""The one source of the current time. Call it as `clock.now()` so tests can replace it."""

from datetime import UTC, datetime


def now() -> datetime:
    return datetime.now(UTC)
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
        t
... [13043 more characters]
````
</details>

**3. Bash** 
````
cd /work/shiftbook; cat tests/conftest.py tests/helpers.py tests/test_dec_clock.py tests/test_dec_newcomers.py tests/test_dec_errors.py tests/test_dec_auth.py tests/test_dec_store.py tests/test_dom_shift.py tests/test_dom_person.py
````
<details><summary>result, 14545 chars</summary>

````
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
import re
from datetime import UTC, datetime, timedelta
from pathlib import Path

from shiftbook import clock

PACKAGE = Path(__file__).parent.parent / "shiftbook"


def test_default_is_aware_utc_now():
    before = datetime.now(UTC)
    now 
... [12045 more characters]
````
</details>

**4. Bash** 
````
cd /work/shiftbook; cat specgraph/graph.json; ls specgraph/nodes; cat .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs; ursus check --strict; uv run pytest -q 2>&1 | tail -5
````
<details><summary>result, 10226 chars</summary>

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
... [7726 more characters]
````
</details>

**5. Bash** 
````
cd /work/shiftbook/specgraph/nodes; for f in behaviors/{SIGNUP-*,SHIFTS-*,PEOPLE-*,SWAPS-*,HOURS*,CALENDAR*,DIGEST*}.json domains/DOM-SWAP.json policies/POL-PROMOTE.json layers/*; do echo "== $f"; cat $f; done; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/constraints.md; cat /opt/ursus/docs/minimalism.md
````
<details><summary>result, 2212 chars</summary>

````
<persisted-output>
Output too large (41.1KB). Full output saved to: /root/.claude/projects/-work-shiftbook/d00d661e-23a6-4c38-af03-33cf543bffcd/tool-results/baiesiu60.txt

Preview (start and end):
== behaviors/SIGNUP-DROP.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SIGNUP-DROP",
  "type": "behavior",
  "title": "Drop out of a shift",
  "expectation": "When a person sends DELETE /shifts/{id}/signup, their own place or waiting entry is removed and answered 204; a confirmed place can only be given up this way until 24 hours before the start.",
  "verification": [
    {
      "command": "uv run pytest tests/test_signup_drop.py",
      "asserts": [
[… 39.2KB omitted …]
Draft and approved come from version control. No status, date or progress fields in nodes.

## 7. Everything reachable and attached

Each behavior should sit in a feature (`contains`); each rule should constrain something. A node with no edges at all is an `orphan` error in `check` (except in a one-node graph). Separate small islands are reported by `ursus lint` (components).

## 8. Dependencies are real

`depends_on` expresses "cannot work or be built without", not "related to". Keep it acyclic and layered: features depend on layers, layers on foundations, never the other way round ([rules](edge-types.md#checks-on-depends_on)).

## 9. Pins track what they derive from

A node derived from an artifact or another node carries a pin; a stale or missing pin is surfaced by the checker (`--strict` for the latter).

## Checklist for a reviewer

- [ ] Every new node is needed: removing it would let an implementation diverge or a check disappear.
- [ ] Every behavior has a runnable verification that is not weak (it fails if the behavior breaks).
- [ ] No rule is stated twice; shared rules are constrainers on a grouping node. A behavior that `implements` a domain node may restate the domain invariant it makes testable (with its own verification); that is not a second statement of the rule.
- [ ] Each decision has a rationale and does not compete with another active decision that reaches the same nodes; if it does, one supersedes the other.
- [ ] `check --strict` passes.
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/shiftbook/specgraph/nodes; cat behaviors/SWAPS-*.json domains/DOM-SWAP.json behaviors/HOURS*.json behaviors/DIGEST*.json behaviors/CALENDAR-FEED.json layers/*
````
<details><summary>result, 9740 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SWAPS-ACCEPT",
  "type": "behavior",
  "title": "Accept a swap",
  "expectation": "When the addressee sends POST /swaps/{id}/accept, the two confirmed places change hands in one step and the proposal is answered 200 with status accepted.",
  "verification": [
    {
      "command": "uv run pytest tests/test_swaps_accept.py",
      "asserts": [
        "each of the two is confirmed in the other's shift and no longer in their own; taken counts are unchanged",
        "a waiting entry of either on the shift they receive is removed",
        "nobody else in either queue is promoted into the exchanged places",
        "a passed-over waiting person whose overlap the swap ended is promoted into a free place",
        "a void or already answered proposal is 409 swap_void",
        "a started shift is 409 started",
        "an overlap or double signup that arose since the proposal is 409 overlap or already_signed_up and changes nothing",
        "anyone but the addressee, coordinators and the proposer included, is 403; an unknown id is 404"
      ]
    }
  ],
  "links": {
    "implements": [
      "DOM-SWAP",
      "DOM-SIGNUP"
    ],
    "depends_on": [
      "SWAPS-PROPOSE"
    ]
  },
  "constraints": [
    "When several refusals apply, the first of swap_void, started, already_signed_up, overlap is answered."
  ]
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SWAPS-DECLINE",
  "type": "behavior",
  "title": "Decline a swap",
  "expectation": "When the addressee sends POST /swaps/{id}/decline on an open, non-void proposal, it is answered 200 with status declined and no places change.",
  "verification": [
    {
      "command": "uv run pytest tests/test_swaps_decline.py",
      "asserts": [
        "places unchanged and the proposal leaves GET /swaps",
        "a void or already answered proposal is 409 swap_void",
        "anyone but the addressee is 403, an unknown id is 404"
      ]
    }
  ],
  "links": {
    "implements": [
      "DOM-SWAP"
    ],
    "depends_on": [
      "SWAPS-PROPOSE"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SWAPS-INBOX",
  "type": "behavior",
  "title": "See proposals made to me",
  "expectation": "When a person requests GET /swaps, the open proposals addressed to them that are not void and whose two shifts have not started are listed, oldest first.",
  "verification": [
    {
      "command"
... [7240 more characters]
````
</details>

**7. Bash** 
````
cat /opt/ursus/docs/workflow.md; cd /work/shiftbook; cat tests/test_people_add.py tests/test_shifts_list.py .gitignore; ls -d .*cache; uv run ruff --version; uv run mypy --version; uvx ruff --version
````
<details><summary>result, 13509 chars</summary>

````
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
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only i
... [11009 more characters]
````
</details>

**8. MarkChapter** 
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

**9. Bash** 
````
cd /work/shiftbook
cat > shiftbook/signups.py <<'EOF'
"""Places and waiting lists: taking, showing and giving them up, and promotion."""

import sqlite3
from datetime import timedelta
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel

from shiftbook import auth, clock, db
from shiftbook.errors import ApiError
from shiftbook.wire import format_time, parse_time

router = APIRouter()

# Until this long before the start, people can give up their own place.
NOTICE = timedelta(hours=24)

# Numbers places in the order they are obtained.
_NEXT_PLACE = "(SELECT coalesce(max(place_order), 0) + 1 FROM signups)"


class Signup(BaseModel):
    id: str
    shift_id: str
    person_id: str
    status: Literal["confirmed", "waiting"]
    position: int | None = None  # only for waiting entries


class Entry(BaseModel):
    person_id: str
    name: str


class Roster(BaseModel):
    confirmed: list[Entry]
    waiting: list[Entry]


def find_shift(connection: sqlite3.Connection, shift_id: str) -> sqlite3.Row:
    row = connection.execute(
        "SELECT * FROM shifts WHERE id = ?", (shift_id,)
    ).fetchone()
    if row is None:
        raise ApiError("not_found", "There is no such shift; see GET /shifts.")
    return row


def count(connection: sqlite3.Connection, shift_id: str, status: str) -> int:
    return connection.execute(
        "SELECT count(*) FROM signups WHERE shift_id = ? AND status = ?",
        (shift_id, status),
    ).fetchone()[0]


def _overlaps(
    connection: sqlite3.Connection, person_id: str, shift: sqlite3.Row
) -> bool:
    """Whether a confirmed place of the person overlaps the shift."""
    return (
        connection.execute(
            "SELECT 1 FROM signups JOIN shifts ON shifts.id = signups.shift_id"
            " WHERE signups.person_id = ? AND signups.status = 'confirmed'"
            " AND shifts.starts_at < ? AND ? < shifts.ends_at",
            (person_id, shift["ends_at"], shift["starts_at"]),
        ).fetchone()
        is not None
    )


def promote(connection: sqlite3.Connection) -> None:
    """Give free places to the waiting. Call after any change that could allow it."""
    shifts = connection.execute(
        "SELECT * FROM shifts WHERE starts_at > ?"
        " AND id IN (SELECT shift_id FROM signups WHERE status = 'waiting')"
        " ORDER BY starts_at, id",
        (format_time(clock.now()),),
    ).fetchall()
    # One pass is enough: a promotion only adds overlaps, it never ends one.
    for shift in shifts:
        free = shift["places"] - count(connection, shift["id"], "confirmed")
        queue = connection.execute(
            "SELECT id, person_id FROM signups"
            " WHERE shift_id = ? AND status = 'waiting' ORDER BY id",
            (shift["id"],),
        ).fetchall()
        for entry in queue:
            if free > 0 and not _overlaps(connection, entry["person_id"], shift):
                connection.execute(
               
... [11082 more characters]
````
<details><summary>result, 2389 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 24 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
shiftbook/errors.py:6: error: Cannot find implementation or library stub for module named "fastapi"  [import-not-found]
shiftbook/errors.py:7: error: Cannot find implementation or library stub for module named "fastapi.exceptions"  [import-not-found]
shiftbook/errors.py:8: error: Cannot find implementation or library stub for module named "fastapi.responses"  [import-not-found]
shiftbook/auth.py:9: error: Cannot find implementation or library stub for module named "fastapi"  [import-not-found]
shiftbook/auth.py:10: error: Cannot find implementation or library stub for module named "fastapi.security"  [import-not-found]
shiftbook/auth.py:10: note: See https://mypy.readthedocs.io/en/stable/running_mypy.html#missing-imports
shiftbook/signups.py:7: error: Cannot find implementation or library stub for module named "fastapi"  [import-not-found]
shiftbook/shifts.py:8: error: Cannot find implementation or library stub for module named "fastapi"  [import-not-found]
shiftbook/shifts.py:39: error: Incompatible types in assignment (expression has type "None", variable has type "str")  [assignment]
shiftbook/shifts.py:40: error: Incompatible types in assignment (expression has type "None", variable has type "int")  [assignment]
shiftbook/people.py:8: error: Cannot find implementation or library stub for module named "fastapi"  [import-not-found]
shiftbook/main.py:7: error: Cannot find implementation or library stub for module named "fastapi"  [import-not-found]
Found 11 errors in 6 files (checked 10 source files)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
138 passed, 1 warning in 3.20s
 shiftbook/auth.py   | 11 +++++++++++
 shiftbook/db.py     | 12 ++++++++++++
 shiftbook/main.py   |  3 ++-
 shiftbook/people.py | 25 +++++++++++++++++++++++--
 shiftbook/shifts.py | 50 +++++++++++++++++++++++++++++++++++++++++---------
 5 files changed, 89 insertions(+), 12 deletions(-)
````
</details>

The code is in and the existing 138 tests pass. Next I'm fixing the type check and writing the new tests.


**10. Bash** 
````
cd /work/shiftbook
export UV_NATIVE_TLS= 2>/dev/null; unset UV_NATIVE_TLS
sed -i 's/    title: Label = Field(default_factory=lambda: None)/    title: Label = Field(None)/; s/    places: Places = Field(default_factory=lambda: None)/    places: Places = Field(None)/' shiftbook/shifts.py
uv run --with mypy mypy shiftbook; uvx ruff format --check .; git stash -q; uv run --with mypy mypy shiftbook; git stash pop -q; git status --short
````
<details><summary>result, 516 chars</summary>

````
shiftbook/shifts.py:39: error: Incompatible types in assignment (expression has type "None", variable has type "str")  [assignment]
shiftbook/shifts.py:40: error: Incompatible types in assignment (expression has type "None", variable has type "int")  [assignment]
Found 2 errors in 1 file (checked 10 source files)
25 files already formatted
Success: no issues found in 10 source files
 M shiftbook/auth.py
 M shiftbook/db.py
 M shiftbook/main.py
 M shiftbook/people.py
 M shiftbook/shifts.py
?? shiftbook/signups.py
````
</details>

**11. Bash** 
````
cd /work/shiftbook
sed -i 's/    title: Label = Field(None)/    title: Label = None  # type: ignore[assignment]/; s/    places: Places = Field(None)/    places: Places = None  # type: ignore[assignment]/' shiftbook/shifts.py

cat >> tests/conftest.py <<'EOF'


@pytest.fixture
def plan(client, coordinator):
    """Plan a shift, `start` hours after the fake clock's initial time; returns its id."""

    def plan(start=100, hours=2, places=1, length=None):
        starts_at = FakeClock().time + timedelta(hours=start)
        body = {
            "title": "Soup kitchen",
            "starts_at": format_time(starts_at),
            "ends_at": format_time(starts_at + (length or timedelta(hours=hours))),
            "places": places,
        }
        response = client.post("/shifts", json=body, headers=coordinator)
        assert response.status_code == 201, response.text
        return response.json()["id"]

    return plan


@pytest.fixture
def roster(client, coordinator):
    """The ids of the confirmed and of the waiting people of a shift, in order."""

    def roster(shift_id):
        response = client.get(f"/shifts/{shift_id}/people", headers=coordinator)
        assert response.status_code == 200, response.text
        body = response.json()
        return tuple(
            [entry["person_id"] for entry in body[key]]
            for key in ("confirmed", "waiting")
        )

    return roster


@pytest.fixture
def join(client):
    """Sign a person (as made by make_person) up; returns the signup."""

    def join(shift_id, person):
        response = client.post(f"/shifts/{shift_id}/signup", headers=person[1])
        assert response.status_code == 201, response.text
        return response.json()

    return join
EOF
sed -i 's/^from datetime import UTC, datetime$/from datetime import UTC, datetime, timedelta/; s/^from shiftbook.main import app$/from shiftbook.main import app\nfrom shiftbook.wire import format_time/' tests/conftest.py

cat > tests/test_signup_take.py <<'EOF'
import sqlite3
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta

import pytest
from helpers import assert_error

from shiftbook import signups


def signup(client, shift_id, person):
    return client.post(f"/shifts/{shift_id}/signup", headers=person[1])


def test_free_place(client, make_person, plan, fake_clock):
    shift, ada = plan(), make_person()
    response = signup(client, shift, ada)
    assert response.status_code == 201
    body = response.json()
    assert body.pop("id")
    assert body == {
        "shift_id": shift,
        "person_id": ada[0]["id"],
        "status": "confirmed",
    }


def test_full_shift_queues(client, make_person, plan, join, fake_clock):
    shift = plan()
    join(shift, make_person())
    for position in [1, 2]:
        entry = join(shift, make_person())
        assert (entry["status"], entry["position"]) == ("waiting", position)


@pytest.mark.parametrize("others", [0, 1])
def test_already
... [29025 more characters]
````
<details><summary>result, 2213 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
3 files reformatted, 31 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
RUF100 [*] Unused `noqa` directive (non-enabled: `E731`)
  --> tests/test_signup_who.py:16:72
   |
14 |     response = client.get(f"/shifts/{shift}/people", headers=coordinator)
15 |     assert response.status_code == 200
16 |     entry = lambda p: {"person_id": p[0]["id"], "name": p[0]["name"]}  # noqa: E731
   |                                                                        ^^^^^^^^^^^^
17 |     assert response.json() == {
18 |         "confirmed": [entry(b), entry(c)],
   |
help: Remove unused `noqa` directive
   |
15 |     assert response.status_code == 200
   -     entry = lambda p: {"person_id": p[0]["id"], "name": p[0]["name"]}  # noqa: E731
16 +     entry = lambda p: {"person_id": p[0]["id"], "name": p[0]["name"]}
17 |     assert response.json() == {
   |

Found 1 error.
[*] 1 fixable with the `--fix` option.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 10 source files
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
........................................................................ [ 33%]
........................................................................ [ 67%]
.....................................................................    [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/fastapi/testclient.py:1
  /work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
213 passed, 1 warning in 6.38s
````
</details>

Everything passes (213 tests). Next, the skill's check that the new tests can actually fail: first against the base source, then by breaking each stated rule one at a time.


**12. Bash** 
````
cd /work/shiftbook; unset UV_NATIVE_TLS
sed -i 's/  # noqa: E731//' tests/test_signup_who.py
# base-revision check
rm -rf /tmp/base && mkdir /tmp/base && git archive HEAD shiftbook | tar x -C /tmp/base && cp -r tests pyproject.toml /tmp/base/ && (cd /tmp/base && /work/shiftbook/.venv/bin/python -m pytest -q -p no:cacheprovider 2>&1 | grep -E "^ERROR|passed|failed" | grep -oE "^ERROR.*|[0-9]+ (passed|failed|errors?).*"; mv tests/test_pol_promote.py /tmp/base/pp; mv tests/test_signup_take.py /tmp/base/st; /work/shiftbook/.venv/bin/python -m pytest -q -p no:cacheprovider 2>&1 | tail -60 | grep -E "passed|failed")
cat > /tmp/mutate.py <<'EOF'
import subprocess, pathlib
M = [
 ("signups", 'if _find_signup(connection, shift_id, person_id):', 'if False:'),
 ("signups", 'if parse_time(shift["starts_at"]) <= clock.now():', 'if parse_time(shift["starts_at"]) < clock.now():'),
 ("signups", '        if _overlaps(connection, person_id, shift):', '        if False:'),
 ("signups", "signups.status = 'confirmed'\"", "signups.status != 'x'\""),
 ("signups", 'shifts.starts_at < ? AND ? < shifts.ends_at', 'shifts.starts_at <= ? AND ? <= shifts.ends_at'),
 ("signups", 'if not connection.execute(\n            "SELECT 1 FROM people', 'if False and connection.execute(\n            "SELECT 1 FROM people'),
 ("signups", 'free = count(connection, shift_id, "confirmed") < shift["places"]', 'free = True'),
 ("signups", 'position = None if free else count(connection, shift_id, "waiting")', 'position = None if free else 1'),
 ("signups", '"SELECT * FROM shifts WHERE starts_at > ?"', '"SELECT * FROM shifts WHERE ? IS NOT NULL"'),
 ("signups", '" ORDER BY starts_at, id",\n        (format', '" ORDER BY starts_at DESC, id",\n        (format'),
 ("signups", '" ORDER BY starts_at, id",\n        (format', '" ORDER BY starts_at, id DESC",\n        (format'),
 ("signups", "status = 'waiting' ORDER BY id", "status = 'waiting' ORDER BY id DESC"),
 ("signups", 'if free > 0 and not _overlaps(connection, entry["person_id"], shift):', 'if free > 0:'),
 ("signups", 'if free > 0 and not _overlaps', 'if _overlaps(connection, entry["person_id"], shift): break\n            if free > 0 and not _overlaps'),
 ("signups", 'ORDER BY signups.place_order, signups.id', 'ORDER BY signups.id'),
 ("signups", 'ORDER BY signups.place_order, signups.id', 'ORDER BY people.name'),
 ("signups", 'connection.execute("DELETE FROM signups WHERE id = ?", (signup["id"],))\n    promote(connection)', 'connection.execute("DELETE FROM signups WHERE id = ?", (signup["id"],))'),
 ("signups", '" AND shift_id IN (SELECT id FROM shifts WHERE starts_at > ?)",', '" AND ? IS NOT NULL",'),
 ("signups", '        (person_id, format_time(clock.now())),\n    )\n    promote(connection)', '        (person_id, format_time(clock.now())),\n    )'),
 ("signups", 'if signup["status"] == "confirmed":', 'if True:'),
 ("signups", 'if starts_at <= now:', 'if False:'),
 ("signups", 'if starts_at - NOTICE <= now:', 'if starts_at - NOTICE < now:'),
... [1873 more characters]
````
<details><summary>result, 5584 chars</summary>

````
ERROR tests/test_pol_promote.py
ERROR tests/test_signup_take.py
40 failed, 138 passed, 1 warning, 9 errors in 3.67s
killed signups 'if _find_signup(connection, shift_id, person_id):' -> 'if False:' ['test_signup_take.py']
killed signups 'if parse_time(shift["starts_at"]) <= clock.now():' -> 'if parse_time(shift["starts_at"]) < cloc' ['test_signup_take.py']
killed signups '        if _overlaps(connection, person_id, shift):' -> '        if False:' ['test_dom_signup.py', 'test_signup_take.py']
killed signups 'signups.status = \'confirmed\'"' -> 'signups.status != \'x\'"' ['test_dec_dropout.py', 'test_people_deact.py', 'test_pol_promote.py', 'test_shifts_change.py', 'test_signup_take.py']
killed signups 'shifts.starts_at < ? AND ? < shifts.ends_at' -> 'shifts.starts_at <= ? AND ? <= shifts.en' ['test_dom_signup.py']
killed signups 'if not connection.execute(\n            "SELECT 1 FROM people' -> 'if False and connection.execute(\n       ' ['test_signup_take.py']
killed signups 'free = count(connection, shift_id, "confirmed") < shift["pla' -> 'free = True' ['test_dec_dropout.py', 'test_dom_shift.py', 'test_dom_signup.py', 'test_people_deact.py', 'test_pol_promote.py']
killed signups 'position = None if free else count(connection, shift_id, "wa' -> 'position = None if free else 1' ['test_dom_signup.py', 'test_signup_take.py']
killed signups '"SELECT * FROM shifts WHERE starts_at > ?"' -> '"SELECT * FROM shifts WHERE ? IS NOT NUL' ['test_pol_promote.py']
killed signups '" ORDER BY starts_at, id",\n        (format' -> '" ORDER BY starts_at DESC, id",\n        ' ['test_pol_promote.py']
killed signups '" ORDER BY starts_at, id",\n        (format' -> '" ORDER BY starts_at, id DESC",\n        ' ['test_pol_promote.py']
killed signups "status = 'waiting' ORDER BY id" -> "status = 'waiting' ORDER BY id DESC" ['test_people_deact.py', 'test_pol_promote.py', 'test_shifts_change.py', 'test_signup_who.py']
killed signups 'if free > 0 and not _overlaps(connection, entry["person_id"]' -> 'if free > 0:' ['test_pol_promote.py', 'test_signup_who.py']
killed signups 'if free > 0 and not _overlaps' -> 'if _overlaps(connection, entry["person_i' ['test_pol_promote.py', 'test_signup_who.py']
killed signups 'ORDER BY signups.place_order, signups.id' -> 'ORDER BY signups.id' ['test_pol_promote.py', 'test_signup_who.py']
killed signups 'ORDER BY signups.place_order, signups.id' -> 'ORDER BY people.name' ['test_pol_promote.py', 'test_signup_who.py']
killed signups 'connection.execute("DE
... [3084 more characters]
````
</details>

All 38 deliberate breakages were caught. Now I'm recording the newly tested properties in the graph and reviewing which nodes those edits reach.


**13. Bash** 
````
cd /work/shiftbook; python3 - <<'EOF'
import json
def add(path, *asserts):
    d = json.load(open(path))
    d["verification"][0]["asserts"] += asserts
    json.dump(d, open(path, "w"), indent=2, ensure_ascii=False); open(path, "a").write("\n")
n = "specgraph/nodes/"
add(n+"domains/DOM-SHIFT.json", "taken counts the confirmed places and waiting the waiting list")
add(n+"domains/DOM-SIGNUP.json", "signing up again after removal is a new signup with a new id")
add(n+"policies/POL-PROMOTE.json",
    "of two overlapping waited shifts with the same start, the one with the smaller id is taken",
    "removing or deactivating someone on a started shift still promotes those whose overlap that ends into other shifts",
    "if the promotion fails, the change that caused it is rolled back")
add(n+"behaviors/SIGNUP-TAKE.json", "a person deactivated while their signup waits for the write lock is 401 and gets no place")
EOF
ursus fmt; ursus check --strict; for i in DOM-SHIFT DOM-SIGNUP POL-PROMOTE SIGNUP-TAKE; do echo "== $i"; ursus affected $i; done; git diff --stat specgraph
````
<details><summary>result, 2628 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
== DOM-SHIFT
constrained	SIGNUP	0	Signing up and waiting list
constrained	DOM-SIGNUP	0	Signup: place or waiting entry
constrained	POL-PROMOTE	0	Free places go to the waiting list at once
constrained	SIGNUP-TAKE	0	Sign up for a shift
constrained	SIGNUP-WHO	0	See who is on a shift
constrained	SIGNUP-DROP	0	Drop out of a shift
constrained	SIGNUP-REMOVE	0	Coordinator takes someone off a shift
constrained	HOURS-MONTH	0	Monthly worked hours
constrained	CALENDAR-FEED	0	Serve the personal iCalendar feed
constrained	DIGEST-WEEK	0	Hallway digest
implementers	SHIFTS-CHANGE	1	Change title or places
implementers	SHIFTS-LIST	1	List shifts
implementers	SHIFTS-PLAN	1	Plan a shift
== DOM-SIGNUP
constrained	PEOPLE-DEACT	0	Deactivate a person who leaves
constrained	SHIFTS-CHANGE	0	Change title or places
constrained	HOURS-MONTH	0	Monthly worked hours
constrained	CALENDAR-FEED	0	Serve the personal iCalendar feed
constrained	DIGEST-WEEK	0	Hallway digest
implementers	SIGNUP-DROP	1	Drop out of a shift
implementers	SIGNUP-REMOVE	1	Coordinator takes someone off a shift
implementers	SIGNUP-TAKE	1	Sign up for a shift
implementers	SIGNUP-WHO	1	See who is on a shift
implementers	SWAPS-ACCEPT	1	Accept a swap
== POL-PROMOTE
constrained	SIGNUP	0	Signing up and waiting list
constrained	PEOPLE-DEACT	0	Deactivate a person who leaves
constrained	SHIFTS-CHANGE	0	Change title or places
constrained	DOM-SIGNUP	0	Signup: place or waiting entry
constrained	SIGNUP-TAKE	0	Sign up for a shift
constrained	SIGNUP-WHO	0	See who is on a shift
constrained	SIGNUP-DROP	0	Drop out of a shift
constrained	SIGNUP-REMOVE	0	Coordinator takes someone off a shift
constrained	SWAPS-ACCEPT	0	Accept a swap
== SIGNUP-TAKE
dependents	CALENDAR-URL	1	Get my calendar address
dependents	DIGEST-WEEK	1	Hallway digest
dependents	HOURS-MONTH	1	Monthly worked hours
dependents	PEOPLE-DEACT	1	Deactivate a person who leaves
dependents	SHIFTS-CHANGE	1	Change title or places
dependents	SIGNUP-DROP	1	Drop out of a shift
dependents	SIGNUP-REMOVE	1	Coordinator takes someone off a shift
dependents	SIGNUP-WHO	1	See who is on a shift
dependents	SWAPS-PROPOSE	1	Propose a swap
dependents	CALENDAR-FEED	2	Serve the personal iCalendar feed
dependents	SWAPS-ACCEPT	2	Accept a swap
dependents	SWAPS-DECLINE	2	Decline a swap
dependents	SWAPS-INBOX	2	See proposals made to me
 specgraph/nodes/behaviors/SIGNUP-TAKE.json | 3 ++-
 specgraph/nodes/domains/DOM-SHIFT.json     | 3 ++-
 specgraph/nodes/domains/DOM
... [128 more characters]
````
</details>

**14. Bash** 
````
cd /work/shiftbook; unset UV_NATIVE_TLS
cat > /work/handoff/worklog.md <<'EOF'
# Work log: U2

- What: repository lint/type checks (`uv run mypy shiftbook`). The project declares neither ruff nor mypy (no dependency, no config); only the `.ruff_cache`/`.mypy_cache` directories show they were used. `uv run mypy` picked up a mypy outside the venv and reported `fastapi` as not installed.
  Wanted: the check commands stated in pyproject.toml or the graph. Got from: own assumption.
  Did: `uvx ruff format --check .`, `uvx ruff check .`, `uv run --with mypy mypy shiftbook`. Minor.
EOF
uvx ruff format --check . && uvx ruff check . && uv run --with mypy mypy shiftbook && uv run pytest -q 2>&1 | tail -1 && ursus check --strict && ursus fmt --check && git add -A && git status --short && git commit -q -F - <<'EOF'
Add signups, waiting list, shift changes and deactivation

People take and give up places, full shifts queue, and free places of
shifts that have not started go to the waiting list in the same
transaction. Coordinators can take people off, change a shift's title and
places, and deactivate people. The graph gains assertions for stated
properties that now have tests; no rule changes.

Open decisions: none

Spec: SIGNUP-TAKE, SIGNUP-WHO, SIGNUP-DROP, SIGNUP-REMOVE, SHIFTS-CHANGE, PEOPLE-DEACT, POL-PROMOTE, DOM-SIGNUP, DOM-SHIFT, DEC-DROPOUT
EOF
ursus sync --code shiftbook tests; git status --short; git log --oneline | head -1
````
<details><summary>result, 1720 chars</summary>

````
34 files already formatted
All checks passed!
Success: no issues found in 10 source files
213 passed, 1 warning in 6.84s
ok: 0 error(s), 0 warning(s)
M  shiftbook/auth.py
M  shiftbook/db.py
M  shiftbook/main.py
M  shiftbook/people.py
M  shiftbook/shifts.py
A  shiftbook/signups.py
M  specgraph/nodes/behaviors/SIGNUP-TAKE.json
M  specgraph/nodes/domains/DOM-SHIFT.json
M  specgraph/nodes/domains/DOM-SIGNUP.json
M  specgraph/nodes/policies/POL-PROMOTE.json
M  tests/conftest.py
M  tests/test_dec_auth.py
M  tests/test_dec_clock.py
A  tests/test_dec_dropout.py
M  tests/test_dom_shift.py
A  tests/test_dom_signup.py
A  tests/test_people_deact.py
A  tests/test_pol_promote.py
A  tests/test_shifts_change.py
A  tests/test_signup_drop.py
A  tests/test_signup_remove.py
A  tests/test_signup_take.py
A  tests/test_signup_who.py
error: git rev-list --no-merges --reverse tests: usage: git rev-list [<options>] <commit>... [--] [<path>...]

  limiting output:
    --max-count=<n>
    --max-age=<epoch>
    --min-age=<epoch>
    --sparse
    --no-merges
    --min-parents=<n>
    --no-min-parents
    --max-parents=<n>
    --no-max-parents
    --remove-empty
    --all
    --branches
    --tags
    --remotes
    --stdin
    --exclude-hidden=[fetch|receive|uploadpack]
    --quiet
  ordering output:
    --topo-order
    --date-order
    --reverse
  formatting output:
    --parents
    --children
    --objects | --objects-edge
    --disk-usage[=human]
    --unpacked
    --header | --pretty
    --[no-]object-names
    --abbrev=<n> | --no-abbrev
    --abbrev-commit
    --left-right
    --count
  special purpose:
    --bisect
    --bisect-vars
    --bisect-all
18b1a38 Add signups, waiting list, shift changes and deactivation
````
</details>

**15. Bash** 
````
cd /work/shiftbook; ursus sync --code shiftbook --code tests; grep -n -A12 "## sync\|### sync\|### \`sync" /opt/ursus/docs/cli.md | head -30
````
<details><summary>result, 1097 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
112:### `sync`
113-
114-```text
115-ursus sync [RANGE] --code PATH... [--staged MSGFILE] [-g PATH]
116-```
117-
118-Checks that code and spec change together, using git. Every commit in `RANGE` (a git range, default `HEAD^..HEAD`; merges skipped) that touches a `--code` path (repo-relative prefix, repeatable) must also touch the graph directory, or carry a trailer in its message:
119-
120-- `Spec: none (<reason>)`: the change alters no behaviour. The reason is required.
121-- `Spec: ID[, ID...]`: existing nodes already cover the change unedited. Every id must exist in the graph as of that commit, so removing or renaming a node later does not break older commits.
122-
123-With `--staged MSGFILE` it checks the staged change against that message file instead (lines starting with `#` ignored), so it can run as a `commit-msg` hook. Exit `0` ok, `1` with each offending commit and the reason on stderr, `2` on usage or git errors. Which paths are code is the project's call; ursus only checks that touching them is accompanied by the graph.
124-
````
</details>

**16. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- What: `ursus sync --code shiftbook tests` (the ursus-implement skill writes `ursus sync --code PATH...`). It read `tests` as the git range and failed with a `git rev-list` usage dump.
  Wanted: several paths after one `--code`, or a clear error. Got from: docs `cli.md#sync` (the flag is repeatable).
  Did: `ursus sync --code shiftbook --code tests`, which passed. Minor.
EOF
cd /work/shiftbook && git status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

U2 is built and committed as one commit (`18b1a38`): signing up, the waiting list, dropping out, coordinator removal, changing a shift's title or places, and deactivation. I know of no part of the brief that I didn't follow. Swaps aren't part of this unit, so they aren't built.

**What was built**
- `shiftbook/signups.py` holds the signup routes and waiting-list promotion. Promotion runs in the same transaction as the change that frees a place.
- `PATCH /shifts/{id}` and `POST /people/{id}/deactivate` are added, and shifts now report real `taken` and `waiting` counts.
- There is a new `signups` table, which is created automatically on an existing database file.

**Two edge cases worth knowing**
- If someone is deactivated while their signup is waiting for the database lock, they get 401 and no place.
- `{"title": null}` or `{"places": null}` in a `PATCH` is 422 `invalid`.

**Checks**

| Check | Result |
|---|---|
| `uv run pytest` | 213 passed, 1 deprecation warning from the test client |
| `uvx ruff format --check .` and `uvx ruff check .` | clean |
| `uv run --with mypy mypy shiftbook` | no issues |
| `ursus check --strict` and `ursus fmt --check` | clean |
| `ursus sync --code shiftbook --code tests` | ok |

To check that the tests can fail, I ran them against the old source (40 failed and 9 errored, and two files couldn't be imported). I also broke the new code in 38 separate places, and the tests caught every one.

**Graph changes**
I only added assertions for behaviour the nodes already state and that now has tests. No rule changed, so the nodes reached by `ursus affected` needed no edits.
- `DOM-SHIFT`: the `taken` and `waiting` counts.
- `DOM-SIGNUP`: signing up again creates a new signup.
- `POL-PROMOTE`: the tie-break by id, promotion after a removal on a started shift, and rollback if promotion fails.
- `SIGNUP-TAKE`: the deactivation race.

The work log at `/work/handoff/worklog.md` has two minor entries. The project doesn't declare its lint or type-check tools, and `ursus sync` needs `--code` repeated for each path.
