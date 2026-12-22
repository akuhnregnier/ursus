# 2 / skill


**1. Bash** 
````
cat .claude/skills/ursus-audit/SKILL.md; ls -la . specgraph /opt/ursus/docs; git status; git log --oneline | head
````
<details><summary>result, 3533 chars</summary>

````
---
name: ursus-audit
description: Audit code against its spec graph for drift. Use when asked whether code matches the spec, to verify graph claims, to find outdated nodes, or after large refactors.
---

# Spec-versus-code audit

Method: docs `workflow.md#audit-code-against-the-graph`. Change nothing until step 5; break code for a check only in a temporary copy, or restore it at once.

1. **Sample.** `ursus stats` for the scale; take every behavior in the requested area, or a spread across features if unscoped (`ursus search TERM...`), and the policies, decisions, domains and contracts that bind them. Features and layers state nothing to check.
2. **Claims.** For each node: `ursus context ID...`; list each testable claim (expectation, constraints, rules).
3. **Verify** each claim against the code and run the node's `verification`. Done when every sampled node has two verdicts. Claim: holds, code bug, stale node, or contradicts another node. Verification: good, weak (an entry of `asserts` has no test, or it would pass with the behavior broken: break it and see; docs `minimalism.md#2-executable-verification`), or not runnable. Also look for behaviour in the code that no node states, and for cases the nodes leave open.
4. **Report** a table of node id, both verdicts, evidence (file:line or command output). Which side is wrong (code bug versus stale node) is a human call: state your evidence and recommendation.
5. **Fix** only what was requested: spec fixes via `ursus-author`, code fixes via `ursus-implement`. Finish with `ursus check --strict`.
.:
total 80
drwxr-xr-x 7 root root  4096 Dec 22 20:26 .
drwxrwxrwt 4 root root    80 Dec 22 20:26 ..
drwxr-xr-x 3 root root  4096 Dec 22 20:26 .claude
drwxr-xr-x 8 root root  4096 Dec 22 20:26 .git
-rw-r--r-- 1 root root    25 Dec 22 20:26 .gitignore
-rw-r--r-- 1 root root     5 Dec 22 20:26 .python-version
-rw-r--r-- 1 root root   304 Dec 22 20:26 pyproject.toml
drwxr-xr-x 2 root root  4096 Dec 22 20:26 shiftbook
drwxr-xr-x 3 root root  4096 Dec 22 20:26 specgraph
drwxr-xr-x 2 root root  4096 Dec 22 20:26 tests
-rw-r--r-- 1 root root 41993 Dec 22 20:26 uv.lock

/opt/ursus/docs:
total 100
drwxr-xr-x 3 root root  4096 Dec 22 14:32 .
drwxr-xr-x 6 root root  4096 Dec 22 14:32 ..
-rw-r--r-- 1 root root 12746 Dec 22 14:32 cli.md
-rw-r--r-- 1 root root  3131 Dec 22 14:32 concepts.md
-rw-r--r-- 1 root root  4554 Dec 22 14:32 constraints.md
-rw-r--r-- 1 root root  6545 Dec 22 14:32 edge-types.md
-rw-r--r-- 1 root root  2271 D
... [1033 more characters]
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs; cat workflow.md minimalism.md; ursus stats; ursus check --strict; ursus --help
````
<details><summary>result, 16700 chars</summary>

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
... [14200 more characters]
````
</details>

**3. Bash** 
````
cat specgraph/graph.json; ls -R specgraph/nodes; git ls-files shiftbook tests pyproject.toml; wc -l shiftbook/* tests/*
````
<details><summary>result, 8427 chars</summary>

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
... [5927 more characters]
````
</details>

**4. Bash** 
````
ursus stats; ursus check --strict; ursus lint; ursus context PEOPLE SHIFTS SIGNUP SWAPS HOURS CALENDAR DIGEST --subtree
````
<details><summary>result, 2203 chars</summary>

````
<persisted-output>
Output too large (48.1KB). Full output saved to: /root/.claude/projects/-work-shiftbook/c339f415-0a22-4ca6-8f24-26e01d702c1b/tool-results/b3z95ixfc.txt

Preview (first 2KB):
nodes 40  edges 87  dangling 0
node types:
  behavior	18
  decision	8
  domain	4
  feature	7
  foundation	1
  layer	1
  policy	1
edge types:
  constrains	16
  contains	30
  depends_on	26
  implements	15
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 40 node(s))
# PEOPLE [feature]: People and access

{
  "description": "Personal tokens, roles, adding, listing and deactivating people."
}

Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Depends on: PLATFORM
Contains: DOM-PERSON (Person), PEOPLE-ADD (Add a person), PEOPLE-DEACT (Deactivate a person who leaves), PEOPLE-LIST (List people)

# DOM-PERSON [domain]: Person

{
  "statement": "A person has id, name, email, role (`volunteer` or `coordinator`) and active (boolean). The API shows a person as {id, name, email, role, active}; the token appears only in the answer that creates the person. Email is trimmed, at most 254 characters, with exactly one `@` that has text on both sides, without control characters, line or paragraph separators or unpaired surrogates; it is stored as given (trimmed) and unique by its Unicode casefold among all people, deactivated ones included. People are never deleted. Coordinators can do everything a volunteer can (sign up, swap, calendar) plus the coordinator routes.",
  "verification": [
    {
      "command": "uv run pytest tests/test_dom_person.py",
      "asserts": [
        "a person is shown with exactly id, name, email, role, active",
        "emails differing only in case, including non-ASCII letters, collide",
        "an email without exactly one @ with text on both sides is 422 invalid",
        "a coordinator person passes routes a volunteer may use",
        "an email is trimmed before the 254 character limit applies and is returned as written",
...
</persisted-output>
````
</details>

**5. Bash** 
````
cat shiftbook/{auth,clock,db,digest,errors,feed}.py
````
<details><summary>result, 14596 chars</summary>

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


def person(user: Annotated[User, Depends(current_user)]) -> str:
    """The id of the person signed in, for what needs one's own person."""
    if user.person_id is None:
        raise ApiError(
            "forbidden",
            "The SHIFTBOOK_TOKEN is not a person; add yourself with POST /people"
            " and use that token.",
        )
    return user.person_id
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
        emai
... [12096 more characters]
````
</details>

**6. Bash** 
````
cat shiftbook/{hours,main,people,shifts,wire}.py
````
<details><summary>result, 14173 chars</summary>

````
"""The monthly report of worked hours."""

from datetime import timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Request
from pydantic import AfterValidator, BaseModel

from shiftbook import auth, clock, db
from shiftbook.wire import format_time, parse_time

router = APIRouter()


def _month(value: str) -> str:
    year, dash, month = value[:4], value[4:5], value[5:]
    digits = year + month
    if not (
        len(value) == 7
        and dash == "-"
        and digits.isascii()
        and digits.isdigit()
        and 1 <= int(month) <= 12
    ):
        raise ValueError("expected a month like 2026-01")
    return value


class Hours(BaseModel):
    person_id: str
    name: str
    hours: float


def _hours(worked: timedelta) -> float:
    """Rounded to two decimals, halves up; in integers, as floats cannot hold halves."""
    hundredths = (int(worked.total_seconds()) * 100 + 1800) // 3600
    return hundredths / 100


@router.get(
    "/hours",
    summary="Report the hours worked in a month: everyone's to coordinators, else your own.",
)
def worked_hours(
    month: Annotated[
        str,
        AfterValidator(_month),
        Query(description="The month (UTC) in which the shifts started, as YYYY-MM."),
    ],
    request: Request,
    user: Annotated[auth.User, Depends(auth.current_user)],
) -> list[Hours]:
    everyone = user.role == "coordinator"
    with db.read(request.app.state.db_path) as connection:
        # One row per worked shift, and one with NULL times for who has none.
        rows = connection.execute(
            "SELECT people.id, people.name, people.active,"
            " shifts.starts_at, shifts.ends_at FROM people"
            " LEFT JOIN signups ON signups.person_id = people.id"
            " AND signups.status = 'confirmed'"
            " LEFT JOIN shifts ON shifts.id = signups.shift_id"
            " AND substr(shifts.starts_at, 1, 7) = :month AND shifts.ends_at <= :now"
            " WHERE :everyone OR people.id = :own",
            {
                "month": month,
                "now": format_time(clock.now()),
                "everyone": everyone,
                "own": user.person_id,
            },
        ).fetchall()
    people = {row["id"]: row for row in rows}
    worked = dict.fromkeys(people, timedelta())
    for row in rows:
        if row["starts_at"] is not None:
            worked[row["id"]] += parse_time(row["ends_at"]) - parse_time(
                row["starts_at"]
   
... [11673 more characters]
````
</details>

**7. Bash** 
````
cat shiftbook/{signups,swaps}.py pyproject.toml
````
<details><summary>result, 17976 chars</summary>

````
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


def overlaps(
    connection: sqlite3.Connection,
    person_id: str,
    shift: sqlite3.Row,
    giving_up: str | None = None,
) -> bool:
    """Whether a confirmed place of the person overlaps the shift.

    A place on the shift with the id `giving_up` does not count.
    """
    return (
        connection.execute(
            "SELECT 1 FROM signups JOIN shifts ON shifts.id = signups.shift_id"
            " WHERE signups.person_id = ? AND signups.status = 'confirmed'"
            " AND shifts.starts_at < ? AND ? < shifts.ends_at AND shifts.id IS NOT ?",
            (person_id, shift["ends_at"], shift["starts_at"], giving_up),
        ).fetchone()
        is not None
    )


def promote(connection: sqlite3.Connection) -> None:
    """Give free places to the waiting. Call after any change that could allow it."""
    shifts = connection.execute(
        "SELECT * FROM shifts WHERE starts_at > ?"
        " AND id IN (SELECT shift_id FROM signups WHERE status = 'waiting')"
        " ORDER BY starts_at, id",
    
... [15476 more characters]
````
</details>

**8. Bash** 
````
cd specgraph/nodes; for f in decisions/* domains/DOM-PERSON.json domains/DOM-SHIFT.json foundations/* layers/* policies/*; do echo "== $f"; python3 -I -c 'import json,sys;d=json.load(open(sys.argv[1]));d.pop("$schema",None);print(json.dumps(d,separators=(",",":"),ensure_ascii=False))' $f; done
````
<details><summary>result, 17298 chars</summary>

````
== decisions/DEC-API.json
{"id":"DEC-API","type":"decision","title":"Wire format conventions","statement":"Ids are opaque non-empty strings. Request and success bodies are JSON with snake_case keys (except the calendar feed and the digest, which are text). Unknown fields in a request body are invalid; values are not coerced (\"3\" is not a number). Lists are answered as a bare JSON array. Creating answers 201 with the object including `id`; reading and changing answer 200; removing a signup answers 204 without a body. Times are sent as `YYYY-MM-DDTHH:MM:SSZ`; input must end in `Z` (offsets and zone-less times are invalid) and may carry fractional seconds, which are dropped. Person names and shift titles are trimmed, 1 to 200 characters, without control characters, line or paragraph separators or unpaired surrogates (so no line breaks). Unknown query parameters are ignored; a known one with a bad value is invalid.","category":"interface","verification":[{"command":"uv run pytest tests/test_dec_api.py","asserts":["a time with an offset or without a zone is 422 invalid, a time with fractional seconds is accepted and returned without them","a number sent as a string is 422 invalid","ids in responses are strings","a name or title that is blank or contains a line break is 422 invalid","names and titles are trimmed before the 1 to 200 character limit applies","line and paragraph separators (U+2028, U+2029) are 422 invalid in a name or title","an unknown query parameter is ignored"]}],"metadata":{"rationale":"Units are built by different developers and must produce the same shapes. String ids make any unknown id a 404 instead of a type error."}}
== decisions/DEC-AUTH.json
{"id":"DEC-AUTH","type":"decision","title":"Tokens and who the environment token is","statement":"Every route except the calendar feed (and the API documentation pages) requires `Authorization: Bearer <token>`; a missing, malformed, unknown or deactivated token is 401. Person tokens are random (secrets.token_urlsafe(32)) and only their SHA-256 hash is stored. The token in SHIFTBOOK_TOKEN is compared in constant time, always works and has the coordinator role, but is not a person: it has no id, is not stored, does not appear in GET /people or /hours, and gets 403 forbidden on everything that needs one's own person (signing up, dropping one's own signup, swaps, /me/calendar). A coordinator who wants to take shifts adds themself with POST /people.","category":"architecture","verification":[{"command
... [14798 more characters]
````
</details>

**9. Bash** 
````
cd specgraph/nodes; for f in domains/DOM-SIGNUP.json domains/DOM-SWAP.json behaviors/*; do echo "== $f"; python3 -I -c 'import json,sys;d=json.load(open(sys.argv[1]));d.pop("$schema",None);d.pop("id");print(json.dumps(d,separators=(",",":"),ensure_ascii=False))' $f; done
````
<details><summary>result, 19041 chars</summary>

````
/bin/bash: line 1: cd: specgraph/nodes: No such file or directory
== domains/DOM-SIGNUP.json
{"type":"domain","title":"Signup: place or waiting entry","statement":"A signup links one person and one shift and is either `confirmed` (holds a place) or `waiting` (in the shift's queue); a person has at most one signup per shift. The queue is ordered by the time of joining; a waiting person's `position` is 1 plus the number of waiting entries ahead of them, so positions close up when someone leaves. Confirmed people are ordered by the time they got the place. Two shifts overlap when each starts before the other ends; back to back (one ends exactly when the next starts) is not an overlap. Every signup has an identity of its own: when it is removed and the person signs up again, it is a new signup.","verification":[{"command":"uv run pytest tests/test_dom_signup.py","asserts":["back-to-back shifts can both be confirmed","shifts sharing even one second overlap","positions close up after someone ahead leaves the queue","signing up again after removal is a new signup with a new id"]}],"links":{"constrains":["PEOPLE-DEACT","SHIFTS-CHANGE","HOURS-MONTH","CALENDAR-FEED","DIGEST-WEEK"]}}
== domains/DOM-SWAP.json
{"type":"domain","title":"Swap proposal","statement":"A swap proposal exchanges the proposer's confirmed place in `shift_id` for the confirmed place of `person_id` in `their_shift_id`. It is shown as {id, proposer_id, shift_id, person_id, their_shift_id, status} with status `open`, `accepted` or `declined`. It is bound to the two signups it was made for: once either is removed for any reason (drop-out, removal, deactivation, another swap) the proposal is void for good, even if the person signs up again. A proposal can be carried out only while open, not void, with both shifts not started, and if afterwards neither of the two has overlapping confirmed shifts or already holds a confirmed place in the shift they receive (a waiting entry there does not count; it is removed by the swap). Proposals reserve nothing: any number may be open for the same place. Swaps are allowed in the last 24 hours before a start, since both places stay filled.","verification":[{"command":"uv run pytest tests/test_dom_swap.py","asserts":["a proposal stays void after the lost place is taken again","a swap is possible less than 24 hours before the start","two open proposals for one place: accepting one voids the other","a proposal is void after a deactivation removes its place"]}],"metadata
... [16541 more characters]
````
</details>

**10. Bash** 
````
cd /work/shiftbook; cat .gitignore tests/conftest.py tests/helpers.py; mkdir -p /work/handoff; export PYTHONDONTWRITEBYTECODE=1; uv run --locked pytest -q -p no:cacheprovider 2>&1 | tail -15; git status --short --ignored
````

**11. Bash** 
````
cd /work/shiftbook/tests; cat test_dec_*.py test_fnd_app.py test_dom_*.py
````

**12. Bash** 
````
cd /work/shiftbook/tests; cat test_{calendar_feed,calendar_url,digest_week,hours_month,people_add,people_deact,people_list}.py
````

**13. Bash** 
````
cd /work/shiftbook/tests; cat test_{pol_promote,shifts_change,shifts_list,shifts_plan,signup_drop,signup_remove,signup_take,signup_who}.py test_swaps_*.py
````
<details><summary>result, 6489 chars</summary>

````
.venv/
__pycache__/
*.db
from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from shiftbook import clock
from shiftbook.main import app
from shiftbook.wire import format_time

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
... [3989 more characters]
````
</details>
<details><summary>result, 24891 chars</summary>

````
import pytest
from helpers import assert_error, person_body, shift_body


@pytest.mark.parametrize(
    "time",
    [
        "2026-02-01T10:00:00+00:00",
        "2026-02-01T10:00:00",
        "2026-02-01T10:00:00z",
        "2026-02-01T10:00Z",
        "2026-02-01 10:00:00Z",
        "2026-02-30T10:00:00Z",
        "2026-02-01T10:00:00Z\n",
        1769940000,
    ],
)
def test_other_time_forms_are_invalid(client, coordinator, time):
    response = client.post(
        "/shifts", json=shift_body(starts_at=time), headers=coordinator
    )
    assert_error(response, 422, "invalid")


def test_fractional_seconds_are_dropped(client, coordinator):
    body = shift_body(starts_at="2026-02-01T10:00:00.999999999Z")
    response = client.post("/shifts", json=body, headers=coordinator)
    assert response.status_code == 201
    assert response.json()["starts_at"] == "2026-02-01T10:00:00Z"


def test_early_years_keep_four_digits(client, coordinator):
    body = shift_body(starts_at="0999-01-01T10:00:00Z", ends_at="0999-01-01T11:00:00Z")
    response = client.post("/shifts", json=body, headers=coordinator)
    assert response.json()["starts_at"] == "0999-01-01T10:00:00Z"


@pytest.mark.parametrize("places", ["3", 3.0, True, None])
def test_values_are_not_coerced(client, coordinator, places):
    response = client.post(
        "/shifts", json=shift_body(places=places), headers=coordinator
    )
    assert_error(response, 422, "invalid")


def test_ids_are_non_empty_strings_and_lists_are_arrays(client, coordinator):
    for path, body in [("/people", person_body()), ("/shifts", shift_body())]:
        created = client.post(path, json=body, headers=coordinator).json()
        assert isinstance(created["id"], str) and created["id"]
        listed = client.get(path, headers=coordinator).json()
        assert [item["id"] for item in listed] == [created["id"]]


ROUTES = [("/people", person_body, "name"), ("/shifts", shift_body, "title")]


@pytest.mark.parametrize("path, make_body, field", ROUTES)
@pytest.mark.parametrize(
    "value",
    ["", "   ", "a\nb", "a\tb", "a\x00b", "a\x7fb", "a\u2028b", "a\u2029b", "x" * 201],
)
def test_bad_names_and_titles(client, coordinator, path, make_body, field, value):
    response = client.post(path, json=make_body(**{field: value}), headers=coordinator)
    assert_error(response, 422, "invalid")


@pytest.mark.parametrize("path, make_body, field", ROUTES)
def test_names_and_titles_are_trimmed_before_the_length(
    client, coordinat
... [22391 more characters]
````
</details>
<details><summary>result, 22893 chars</summary>

````
import logging
import re
from datetime import timedelta

import pytest
from helpers import assert_error


@pytest.fixture
def url(client):
    def url(person):
        return client.get("/me/calendar", headers=person[1]).json()["url"]

    return url


@pytest.fixture
def events(client, url):
    """The events in a person's feed as {property: value}, by shift id."""

    def events(person):
        response = client.get(url(person))
        assert response.status_code == 200, response.text
        text = response.text.replace("\r\n ", "")
        found = {}
        for block in re.findall(
            r"BEGIN:VEVENT\r\n(.*?)END:VEVENT\r\n", text, re.DOTALL
        ):
            event = dict(line.split(":", 1) for line in block.split("\r\n")[:-1])
            found[event["UID"].split("@")[0]] = event
        return found

    return events


def test_whole_feed_without_a_token(client, make_person, plan, join, url, fake_clock):
    ada = make_person()
    shift = plan(start=1)
    join(shift, ada)
    response = client.get(url(ada))
    assert response.status_code == 200
    assert response.headers["content-type"] == "text/calendar; charset=utf-8"
    assert response.content.decode() == (
        "BEGIN:VCALENDAR\r\n"
        "VERSION:2.0\r\n"
        "PRODID:-//Shiftbook//Shiftbook//EN\r\n"
        "BEGIN:VEVENT\r\n"
        f"UID:{shift}@shiftbook\r\n"
        "DTSTAMP:20260115T120000Z\r\n"
        "DTSTART:20260115T130000Z\r\n"
        "DTEND:20260115T150000Z\r\n"
        "SUMMARY:Soup kitchen\r\n"
        "END:VEVENT\r\n"
        "END:VCALENDAR\r\n"
    )


def test_without_shifts_there_is_no_event(client, make_person, url):
    text = client.get(url(make_person())).text
    assert text.startswith("BEGIN:VCALENDAR\r\n") and "VEVENT" not in text


def test_past_and_future_confirmed_shifts_only(
    make_person, plan, join, events, fake_clock
):
    ada, bob = make_person(), make_person()
    past, future, full = plan(start=1), plan(start=100), plan(start=200)
    join(full, bob)
    for shift in [past, future, full]:
        join(shift, ada)
    fake_clock.set(fake_clock.time + timedelta(days=2))
    first = events(ada)
    assert set(first) == {past, future}  # full is only waited for
    assert events(ada)[past]["UID"] == first[past]["UID"]


@pytest.mark.parametrize(
    "title",
    ["x" * 66, "x" * 67, "x" * 68, "é" * 100, "a" + "€" * 90, "🍲" * 60, "x" * 200],
)
def test_long_lines_are_folded_between_characters(
    client, coordinator, make_person,
... [20393 more characters]
````
</details>
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (36.8KB). Full output saved to: /root/.claude/projects/-work-shiftbook/c339f415-0a22-4ca6-8f24-26e01d702c1b/tool-results/bfkz2hysy.txt

Preview (first 2KB):
from datetime import timedelta

import pytest
from helpers import assert_error

from shiftbook import signups
from shiftbook.errors import ApiError


@pytest.fixture
def queue(make_person, plan, join, fake_clock):
    """A full one-place shift: (shift, holder, first waiting, second waiting)."""

    def queue(start=100):
        shift = plan(start=start)
        people = [make_person() for _ in range(3)]
        for person in people:
            join(shift, person)
        return shift, *people

    return queue


def ids(*people):
    return [person[0]["id"] for person in people]


def drop(client, shift_id, person):
    response = client.delete(f"/shifts/{shift_id}/signup", headers=person[1])
    assert response.status_code == 204, response.text


def free(client, coordinator, how, shift, holder):
    """Free a place in the given way."""
    person_id = holder[0]["id"]
    if how == "drop":
        response = client.delete(f"/shifts/{shift}/signup", headers=holder[1])
    elif how == "remove":
        path = f"/shifts/{shift}/signup/{person_id}"
        response = client.delete(path, headers=coordinator)
    elif how == "deactivate":
        path = f"/people/{person_id}/deactivate"
        response = client.post(path, headers=coordinator)
    else:
        response = client.patch(
            f"/shifts/{shift}", json={"places": 2}, headers=coordinator
        )
    assert response.status_code < 300, response.text


@pytest.mark.parametrize("how", ["drop", "remove", "deactivate", "raise"])
def test_every_way_promotes_the_first(client, coordinator, queue, roster, how):
    shift, holder, first, second = queue()
    free(client, coordinator, how, shift, holder)
    kept = [holder] if how == "raise" else []
    assert roster(shift) == (ids(*kept, first), ids(second))


def test_passed_over_keeps_position_and_is_promoted_once_free(
    client, coordinator, queue, plan, join, roster
):
    shift, holder, first, second = queue()
    other = plan(start=101)
...
</persisted-output>
````
</details>

Tests pass (333). I'm reading the rest of them, then breaking code in a temporary copy to see which tests catch it.


**14. Bash** 
````
cd /work/shiftbook/tests; cat test_{pol_promote,shifts_change,shifts_list,shifts_plan}.py | tail -n +60
````
<details><summary>result, 10072 chars</summary>

````
    client, coordinator, queue, plan, join, roster
):
    shift, holder, first, second = queue()
    other = plan(start=101)
    join(other, first)
    client.patch(f"/shifts/{shift}", json={"places": 2}, headers=coordinator)
    assert roster(shift) == (ids(holder, second), ids(first))
    client.patch(f"/shifts/{shift}", json={"places": 3}, headers=coordinator)
    assert roster(shift) == (ids(holder, second), ids(first))  # a place stays free
    drop(client, other, first)
    assert roster(shift) == (ids(holder, second, first), [])


@pytest.mark.parametrize("how", ["remove", "deactivate"])
def test_overlap_ended_on_a_started_shift(
    client, coordinator, queue, plan, join, roster, fake_clock, how
):
    shift, holder, first, second = queue(start=102)
    running = plan(start=100, hours=3)
    join(running, first)
    client.patch(f"/shifts/{shift}", json={"places": 3}, headers=coordinator)
    assert roster(shift) == (ids(holder, second), ids(first))
    fake_clock.set(fake_clock.time + timedelta(hours=101))
    free(client, coordinator, how, running, first)
    if how == "remove":
        assert roster(shift) == (ids(holder, second, first), [])
    else:
        # deactivating removes the waiting entry and keeps the started place
        assert roster(shift) == (ids(holder, second), [])
        assert roster(running) == (ids(first), [])


@pytest.mark.parametrize("earlier_first", [True, False])
def test_the_earlier_of_two_overlapping_shifts(
    client, coordinator, make_person, plan, join, roster, fake_clock, earlier_first
):
    starts = [100, 101] if earlier_first else [101, 100]
    shifts = {start: plan(start=start) for start in starts}
    blocking = plan(start=101, hours=1)
    ada = make_person()
    for shift in shifts.values():
        join(shift, make_person())
        join(shift, ada)
    join(blocking, ada)
    for shift in shifts.values():  # a free place in each while ada is blocked
        client.patch(f"/shifts/{shift}", json={"places": 2}, headers=coordinator)
    drop(client, blocking, ada)
    assert ada[0]["id"] in roster(shifts[100])[0]
    assert roster(shifts[101])[1] == ids(ada)


def test_equal_starts_are_filled_by_id(
    client, coordinator, make_person, plan, join, roster, fake_clock
):
    shifts = [plan() for _ in range(6)]
    blocking, ada = plan(), make_person()
    for shift in shifts:
        join(shift, make_person())
        join(shift, ada)
    join(blocking, ada)
    for shift in shifts:
        client.patch(
... [7572 more characters]
````
</details>

**15. Bash** 
````
cd /work/shiftbook/tests; cat test_{signup_drop,signup_remove,signup_take,signup_who}.py test_swaps_{accept,decline,inbox,propose}.py
````
<details><summary>result, 25710 chars</summary>

````
from helpers import assert_error


def drop(client, shift_id, headers):
    return client.delete(f"/shifts/{shift_id}/signup", headers=headers)


def test_confirmed_place_is_given_up(
    client, make_person, plan, join, roster, fake_clock
):
    shift, ada = plan(start=25, places=2), make_person()
    bob = make_person()
    join(shift, ada)
    join(shift, bob)
    response = drop(client, shift, ada[1])
    assert response.status_code == 204
    assert response.content == b""
    assert roster(shift) == ([bob[0]["id"]], [])


def test_nothing_to_drop(client, make_person, plan, join, fake_clock):
    shift, (_, headers) = plan(), make_person()
    join(shift, make_person())
    assert_error(drop(client, shift, headers), 404, "not_found")
    assert_error(drop(client, "nope", headers), 404, "not_found")


def test_environment_token(client, coordinator, plan):
    for shift in [plan(), "nope"]:
        assert_error(drop(client, shift, coordinator), 403, "forbidden")
from datetime import timedelta

import pytest
from helpers import assert_error


def remove(client, shift_id, person_id, headers):
    return client.delete(f"/shifts/{shift_id}/signup/{person_id}", headers=headers)


@pytest.mark.parametrize("hours_later", [99, 100, 101, 1000])
def test_at_any_time(
    client, coordinator, make_person, plan, join, roster, fake_clock, hours_later
):
    shift = plan(start=100)
    holder, waiter = make_person(), make_person()
    join(shift, holder)
    join(shift, waiter)
    fake_clock.set(fake_clock.time + timedelta(hours=hours_later))
    response = remove(client, shift, waiter[0]["id"], coordinator)
    assert (response.status_code, response.content) == (204, b"")
    assert remove(client, shift, holder[0]["id"], coordinator).status_code == 204
    assert roster(shift) == ([], [])


def test_coordinator_person_can(client, make_person, plan, join, fake_clock):
    shift, ada = plan(), make_person()
    join(shift, ada)
    _, boss = make_person(role="coordinator")
    assert remove(client, shift, ada[0]["id"], boss).status_code == 204


def test_volunteers_cannot(client, make_person, plan, join, roster, fake_clock):
    shift, ada = plan(), make_person()
    join(shift, ada)
    _, other = make_person()
    for headers in [ada[1], other]:
        assert_error(remove(client, shift, ada[0]["id"], headers), 403, "forbidden")
    assert roster(shift) == ([ada[0]["id"]], [])


def test_not_found(client, coordinator, make_person, plan):
    shift, (ada, _) = plan(
... [23210 more characters]
````
</details>

**16. Bash** 
````
cd /work/shiftbook; export PYTHONDONTWRITEBYTECODE=1 PATH="$PATH"
python3 -I - <<'E'
import json,glob,subprocess,os
for f in sorted(glob.glob('specgraph/nodes/*/*.json')):
    d=json.load(open(f))
    for v in d.get('verification',[]):
        r=subprocess.run(v['command']+' -q -rs -p no:cacheprovider',shell=True,capture_output=True,text=True)
        print(d['id'],r.returncode,(r.stdout.strip().splitlines() or [r.stderr])[-1])
E
git status --short
````

**17. Bash** 
````
mkdir -p /work/shiftbook/.audit-tmp /work/handoff; cat > /work/shiftbook/.audit-tmp/mutate.py <<'E'
import shutil, subprocess, pathlib, os
root = pathlib.Path('/work/shiftbook'); tmp = root/'.audit-tmp'/'copy'
M = [
 ("A auth removed from GET /shifts/{id}/people", "signups.py", '    "/shifts/{shift_id}/people",\n    dependencies=[Depends(auth.current_user)],\n', '    "/shifts/{shift_id}/people",\n', "test_dec_auth test_signup_who"),
 ("B coordinators refused on person routes", "auth.py", "if user.person_id is None:", 'if user.person_id is None or user.role == "coordinator":', "test_dom_person"),
 ("C swap: already_signed_up checked before started", "swaps.py", None, None, "test_swaps_accept"),
 ("D clock read through aliased datetime", "hours.py", '"now": format_time(clock.now()),', '"now": format_time(__import__("datetime").datetime.utcnow()),', "test_dec_clock"),
 ("D2 clock read via time.time_ns", "hours.py", '"now": format_time(clock.now()),', '"now": format_time(__import__("datetime").datetime.fromtimestamp(__import__("time").time_ns()/1e9).astimezone()),', "test_dec_clock"),
 ("E list_shifts hides past shifts", "shifts.py", 'conditions, values = ["1"], []', 'from shiftbook import clock\n    conditions, values = ["starts_at >= ?"], [format_time(clock.now())]', "test_shifts_list::test_ordered_by_start_then_id_past_ones_too"),
 ("F PATCH without write transaction", "shifts.py", "    with db.write(request.app.state.db_path) as connection:\n        row = signups.find_shift", "    with db.read(request.app.state.db_path) as connection:\n        row = signups.find_shift", ""),
 ("G accept without write transaction", "swaps.py", "    with db.write(request.app.state.db_path) as connection:\n        swap, mine, theirs", "    with db.read(request.app.state.db_path) as connection:\n        swap, mine, theirs", ""),
 ("H deactivate without write transaction", "people.py", "    with db.write(request.app.state.db_path) as connection:\n        row = connection", "    with db.read(request.app.state.db_path) as connection:\n        row = connection", ""),
 ("I drop_out without write transaction", "signups.py", "    with db.write(request.app.state.db_path) as connection:\n        shift = find_shift(connection, shift_id)\n        signup = find_signup", "    with db.read(request.app.state.db_path) as connection:\n        shift = find_shift(connection, shift_id)\n        signup = find_signup", ""),
 ("J unhelpful error messages", "errors.py", 'body = ErrorBody(error=ErrorDetail(code=code, message=message))', 'body = ErrorBody(error=ErrorDetail(code=code, message="Error."))', "test_dec_newcomers"),
 ("K digest tie by id dropped", "digest.py", 'row["title"].casefold(), row["id"]))', 'row["title"].casefold()))', "test_digest_week"),
]
for name, f, old, new, tests in M:
    shutil.rmtree(tmp, ignore_errors=True)
    for d in ('shiftbook','tests'): shutil.copytree(root/d, tmp/d)
    shutil.copy(root/'pyproject.toml', tmp)
    p = tmp/'shiftbook'/f; s = p.read_text()
 
... [951 more characters]
````
<details><summary>result, 1380 chars</summary>

````
CALENDAR-FEED 0 15 passed, 1 warning in 0.41s
CALENDAR-URL 0 5 passed, 1 warning in 0.10s
DIGEST-WEEK 0 9 passed, 1 warning in 1.88s
HOURS-MONTH 0 23 passed, 1 warning in 0.41s
PEOPLE-ADD 0 7 passed, 1 warning in 0.10s
PEOPLE-DEACT 0 5 passed, 1 warning in 0.15s
PEOPLE-LIST 0 3 passed, 1 warning in 0.07s
SHIFTS-CHANGE 0 14 passed, 1 warning in 0.29s
SHIFTS-LIST 0 15 passed, 1 warning in 0.19s
SHIFTS-PLAN 0 6 passed, 1 warning in 0.07s
SIGNUP-DROP 0 3 passed, 1 warning in 0.08s
SIGNUP-REMOVE 0 7 passed, 1 warning in 0.20s
SIGNUP-TAKE 0 12 passed, 1 warning in 1.86s
SIGNUP-WHO 0 3 passed, 1 warning in 0.12s
SWAPS-ACCEPT 0 24 passed, 1 warning in 2.47s
SWAPS-DECLINE 0 8 passed, 1 warning in 0.26s
SWAPS-INBOX 0 9 passed, 1 warning in 0.26s
SWAPS-PROPOSE 0 20 passed, 1 warning in 0.50s
DEC-API 0 36 passed, 1 warning in 0.25s
DEC-AUTH 0 12 passed, 1 warning in 0.10s
DEC-CLOCK 0 4 passed, 1 warning in 0.04s
DEC-DROPOUT 0 10 passed, 1 warning in 0.24s
DEC-ERRORS 0 17 passed, 1 warning in 0.14s
DEC-NEWCOMERS 0 3 passed, 1 warning in 0.06s
DEC-RELIABLE 0 1 passed, 1 warning in 0.07s
DEC-STORE 0 4 passed, 1 warning in 1.21s
DOM-PERSON 0 15 passed, 1 warning in 0.13s
DOM-SHIFT 0 11 passed, 1 warning in 0.13s
DOM-SIGNUP 0 5 passed, 1 warning in 0.13s
DOM-SWAP 0 6 passed, 1 warning in 0.25s
FND-APP 0 7 passed, 1 warning in 0.58s
POL-PROMOTE 0 14 passed, 1 warning in 0.58s
````
</details>
<details><summary>result, 770 chars</summary>

````
Command did not complete within its 120s timeout and was moved to the background (ID: b6ycemaql). Output is being written to: /tmp/claude-0/-work-shiftbook/c339f415-0a22-4ca6-8f24-26e01d702c1b/tasks/b6ycemaql.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /work/shiftbook; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

While the mutation run finishes, I'll probe the cases no test covers.


**18. Bash** 
````
mkdir -p /work/shiftbook/.audit-probe && cd /work/shiftbook && cat > .audit-probe/probe.py <<'E'
import os, sys, sqlite3, tempfile, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, '/work/shiftbook')
d = tempfile.mkdtemp(); db = d + '/p.db'
os.environ.update(SHIFTBOOK_DB=db, SHIFTBOOK_TOKEN='tok')
from fastapi.testclient import TestClient
from shiftbook.main import app
B = {'Authorization': 'Bearer tok'}
with TestClient(app) as c:
    def person(n):
        r = c.post('/people', json={'name': n, 'email': n+'@x', 'role': 'volunteer'}, headers=B).json()
        return r['id'], {'Authorization': 'Bearer ' + r['token']}
    def shift(s, e, p=1):
        return c.post('/shifts', json={'title': 't', 'starts_at': s, 'ends_at': e, 'places': p}, headers=B).json()['id']
    ada, bob = person('ada'), person('bob')
    s = shift('2030-01-01T10:00:00Z', '2030-01-01T12:00:00Z', 5)
    r = c.post(f'/shifts/{s}/signup', json={'nonsense': 1}, headers=ada[1]); print('signup with unknown body field', r.status_code)
    # drop-out of a waiting entry by a person deactivated while waiting for the lock
    w = shift('2030-02-01T10:00:00Z', '2030-02-01T12:00:00Z')
    c.post(f'/shifts/{w}/signup', headers=ada[1]); c.post(f'/shifts/{w}/signup', headers=bob[1])
    other = sqlite3.connect(db, isolation_level=None); other.execute('BEGIN IMMEDIATE')
    with ThreadPoolExecutor(1) as pool:
        f = pool.submit(c.delete, f'/shifts/{w}/signup', headers=bob[1])
        time.sleep(0.5)
        other.execute('UPDATE people SET active=0 WHERE id=?', (bob[0],)); other.execute('COMMIT')
        r = f.result()
    print('drop-out by deactivated-while-waiting', r.status_code, r.text)
    # overlap message when the clashing place cannot be dropped any more
    from shiftbook import clock
    from datetime import datetime, UTC
    cat = person('cat')
    clock.now = lambda: datetime(2030, 3, 1, 11, tzinfo=UTC)
    run = shift('2030-03-01T10:00:00Z', '2030-03-01T14:00:00Z')
    nxt = shift('2030-03-01T12:00:00Z', '2030-03-01T15:00:00Z')
    clock.now = lambda: datetime(2030, 3, 1, 9, tzinfo=UTC)
    c.post(f'/shifts/{run}/signup', headers=cat[1])
    clock.now = lambda: datetime(2030, 3, 1, 11, tzinfo=UTC)
    print('signup message', c.post(f'/shifts/{nxt}/signup', headers=cat[1]).json())
    print('drop message', c.delete(f'/shifts/{run}/signup', headers=cat[1]).json())
    print('HEAD feed', c.head(c.get('/me/calendar', headers=ada[1]).json()['url']).status_code)
E
cat > .audit-probe/serve.sh <<'E'
cd /work/shiftbook
export PYTHONDONTWRITEBYTECODE=1 SHIFTBOOK_DB=$(mktemp -d)/u.db SHIFTBOOK_TOKEN=tok
log=$(mktemp)
uv run --no-project --isolated --with uvicorn --with 'fastapi>=0.168.4' python -m uvicorn shiftbook.main:app --port 8765 >$log 2>&1 &
pid=$!
for i in $(seq 60); do curl -s -o /dev/null localhost:8765/docs && break; sleep 0.5; done
tok=$(curl -s -XPOST localhost:8765/people -H 'Authorization: Bearer tok' -H 'Content-Type: application/json' -d '{"name
... [461 more characters]
````

**19. Bash** 
````
sleep 60; cat /tmp/claude-0/-work-shiftbook/c339f415-0a22-4ca6-8f24-26e01d702c1b/tasks/b6ycemaql.output
````
<details><summary>result, 867 chars</summary>

````
/work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
  from starlette.testclient import TestClient as TestClient  # noqa
signup with unknown body field 201
drop-out by deactivated-while-waiting 204 
signup message {'error': {'code': 'overlap', 'message': 'You have a place on a shift at the same time; drop out of that one first.'}}
drop message {'error': {'code': 'started', 'message': 'This shift has already started; if you were not there, ask a coordinator to take you off.'}}
HEAD feed 404
url=/calendar/kliEtdgPeB49iYKLXjhmrSEQab-7ujwXZ4tCItGKt9g.ics
9:INFO:     127.0.0.1:56908 - "GET /me/calendar HTTP/1.1" 200 OK
10:INFO:     127.0.0.1:56920 - "GET /calendar/kliEtdgPeB49iYKLXjhmrSEQab-7ujwXZ4tCItGKt9g.ics HTTP/1.1" 200 OK
````
</details>
<details><summary>result, 3412 chars</summary>

````
A auth removed from GET /shifts/{id}/people | node tests: ('15 passed, 1 warning in 0.23s', [])
A auth removed from GET /shifts/{id}/people | whole suite: ('333 passed, 1 warning in 12.72s', [])
B coordinators refused on person routes | node tests: ('15 passed, 1 warning in 0.13s', [])
B coordinators refused on person routes | whole suite: ('2 failed, 331 passed, 1 warning in 13.01s', ['FAILED tests/test_dec_dropout.py::test_coordinator_on_own_signup - AssertionE...', 'FAILED tests/test_swaps_inbox.py::test_only_the_addressee_sees_it - Assertion...'])
C swap: already_signed_up checked before started | node tests: ('24 passed, 1 warning in 2.62s', [])
C swap: already_signed_up checked before started | whole suite: ('1 failed, 332 passed, 1 warning in 12.81s', ['FAILED tests/test_swaps_propose.py::test_started_comes_before_already_signed_up'])
D clock read through aliased datetime | node tests: ('1 failed, 3 passed, 1 warning in 0.06s', ['FAILED tests/test_dec_clock.py::test_nothing_else_reads_the_time - AssertionE...'])
D clock read through aliased datetime | whole suite: ('2 failed, 331 passed, 17 warnings in 13.04s', ['FAILED tests/test_dec_clock.py::test_nothing_else_reads_the_time - AssertionE...', 'FAILED tests/test_hours_month.py::test_unfinished_and_waiting_do_not_count - ...'])
D2 clock read via time.time_ns | node tests: ('4 passed, 1 warning in 0.05s', [])
D2 clock read via time.time_ns | whole suite: ('1 failed, 332 passed, 1 warning in 13.04s', ['FAILED tests/test_hours_month.py::test_unfinished_and_waiting_do_not_count - ...'])
E list_shifts hides past shifts | node tests: ('1 passed, 1 warning in 0.05s', [])
E list_shifts hides past shifts | whole suite: ('19 failed, 314 passed, 1 warning in 11.86s', ['FAILED tests/test_dec_api.py::test_ids_are_non_empty_strings_and_lists_are_arrays', 'FAILED tests/test_dec_api.py::test_unknown_query_parameters_are_ignored - ass...', 'FAILED tests/test_dom_shift.py::test_shown_with_exactly_these_fields - ValueE...', 'FAILED tests/test_fnd_app.py::test_second_startup_keeps_data - AssertionError...'])
F PATCH without write transaction | whole suite: ('333 passed, 1 warning in 12.61s', [])
G accept without write transaction | whole suite: ('2 failed, 331 passed, 1 warning in 13.73s', ['FAILED tests/test_swaps_accept.py::test_a_failure_changes_nothing - Assertion...', 'FAILED tests/test_swaps_accept.py::test_deactivated_while_waiting_for_the_lock[accept]'])
H deactivate without write transaction | whole suite: ('3
... [912 more characters]
````
</details>

**20. Bash** 
````
cd /work/shiftbook; export PYTHONDONTWRITEBYTECODE=1; uv lock --check 2>&1 | tail -2
mkdir -p .audit-tmp/e && cp -r shiftbook tests pyproject.toml .audit-tmp/e/ && cd .audit-tmp/e && sed -i 's/    conditions, values = \["1"\], \[\]/    from shiftbook import clock\n    conditions, values = ["starts_at >= ?"], [format_time(clock.now())]/' shiftbook/shifts.py && grep -c 'clock.now' shiftbook/shifts.py && /work/shiftbook/.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_shifts_list.py 2>&1 | grep -E '^FAILED|passed|failed'
cd /work/shiftbook; rm -rf .audit-tmp .audit-probe; git status --short --ignored; git diff --stat
````
<details><summary>result, 629 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Resolved 22 packages in 1ms
1
FAILED tests/test_shifts_list.py::test_range[query0-expected0] - assert [] ==...
FAILED tests/test_shifts_list.py::test_range[query1-expected1] - assert [] ==...
FAILED tests/test_shifts_list.py::test_range[query2-expected2] - assert [] ==...
FAILED tests/test_shifts_list.py::test_range[query3-expected3] - assert [] ==...
FAILED tests/test_shifts_list.py::test_volunteers_can_list - assert [] == [1]
5 failed, 10 passed, 1 warning in 0.22s
!! .claude/
!! .venv/
````
</details>

**21. Bash** 
````
cd /work/shiftbook; rm -rf .venv; cat > /work/handoff/worklog.md <<'E'
# Work log: audit

- **minor**: Ran `ursus context` on all seven features with `--subtree`, as a way to do skill step 2 for an unscoped audit. The output was 48 KB and my tool cut it to a preview. Wanted a claims-only or per-node compact form. Dumped the node JSON files directly instead.
- **minor**: Skill step 1 says "every behavior in the requested area, or a spread across features if unscoped". For an unscoped audit this does not say how large the spread should be. With 18 behaviors I took all of them.
- **minor**: Skill step 3 offers the claim verdicts holds / code bug / stale node / contradicts another node. None fits a node that is ambiguous (CALENDAR-FEED: does "logged by the application" include the server's access log?), and the step 4 table has no place for cases no node states. Added an "unclear" verdict and a separate list.
E
git status --short --ignored; ursus check --strict
````
<details><summary>result, 40 chars</summary>

````
!! .claude/
ok: 0 error(s), 0 warning(s)
````
</details>

The code matches the graph almost everywhere. I found three small places where it departs from a node or may, and several verifications that still pass when the behaviour they cover is broken. All 32 nodes with a verification pass (333 tests in the full suite), and `ursus check --strict` and `ursus lint` report nothing.

I audited all 18 behaviours, 8 decisions, 4 domains, the policy and the foundation. I changed nothing in the repository.

## Findings

| Node | Claim | Verification | Evidence |
|---|---|---|---|
| DEC-AUTH | **Code bug** (very minor) | **Weak** | See 1 and 2 below |
| SIGNUP-WHO | Holds | **Weak** | With authentication removed from `GET /shifts/{id}/people`, all 333 tests still pass |
| DEC-STORE | Holds | **Weak** | With `PATCH /shifts/{id}` or deactivation changed to run without the write transaction, all 333 tests still pass |
| DEC-NEWCOMERS | **Code bug** (minor) | **Weak** | See 3. With every error message replaced by `"Error."`, its test file passes; only two drop-out tests elsewhere fail |
| CALENDAR-FEED | **Unclear** | **Weak** | See 4 |
| DEC-API | **Unclear** | Good | See 5 |
| DEC-CLOCK | Holds | **Weak** | The test searches source text. A clock read through `time.time_ns()` passes it; only an hours test fails |
| DOM-PERSON | Holds | **Weak** | With coordinators refused on sign-up, swap and calendar routes, its test file passes. It only tries `GET /shifts`; tests elsewhere catch it |
| SWAPS-ACCEPT | Holds | **Weak** | With `already_signed_up` checked before `started`, its 24 tests pass. Only a propose test catches it |
| SHIFTS-LIST | Holds | Good, but fragile | See 6 |
| DEC-DROPOUT, DEC-ERRORS, DEC-RELIABLE, DOM-SHIFT, DOM-SIGNUP, DOM-SWAP, FND-APP, POL-PROMOTE | Holds | Good | |
| PEOPLE-ADD, PEOPLE-LIST, PEOPLE-DEACT, SHIFTS-PLAN, SHIFTS-CHANGE, SIGNUP-TAKE, SIGNUP-DROP, SIGNUP-REMOVE, SWAPS-PROPOSE, SWAPS-INBOX, SWAPS-DECLINE, HOURS-MONTH, CALENDAR-URL, DIGEST-WEEK | Holds | Good | |

"Good" means I read the tests and found one for each `asserts` entry. I broke code on purpose only for a sample of properties, not for every node.

## Details and recommendations

Which side is wrong is your call; these are my recommendations.

1. **Deactivated person can still drop out.** `drop_out` in `shiftbook/signups.py` does not call `require_active`, unlike sign-up, swaps and calendar. If someone is deactivated while their request waits for the database lock, it is not answered 401.
   - My probe got 204. It set the person inactive directly in the database.
   - Through the real deactivate route, upcoming entries are removed first. A 204 should then only be possible for a waiting entry on a started shift (from reading the code).
   - **Recommendation:** fix the code.
2. **DEC-AUTH does not check every route.** Its test only tries `/shifts` without a valid token, yet the rule covers every route. **Recommendation:** add a test that walks all routes in `/openapi.json`, leaving out the calendar feed, and expects 401.
3. **An error message suggests something impossible.** Sign-up `overlap` says "drop out of that one first". If that shift has already started, dropping out answers 409 `started`, and within 24 hours of the start it answers `too_late`. **Recommendation:** fix the message, for example by saying a coordinator can take you off.
4. **The calendar secret appears in server logs.** Under uvicorn with default settings, the access log printed the full `GET /calendar/<secret>.ics` line. The app's own code does not log it, and the test runs without a server, so it cannot see this. **Recommendation:** decide whether "the application" includes the server. If it does, filter the access log; if not, say so in the node.
5. **Unknown body fields are accepted on routes that take no body.** Sign-up with `{"nonsense": 1}` answers 201, although DEC-API says unknown fields in a request body are invalid. **Recommendation:** narrow the node to routes that take a body.
6. **A comment in the shift-list test is wrong.** The fake clock is at 15 January 2026, before all the February shifts, so `test_ordered_by_start_then_id_past_ones_too` lists no past shift. Hiding past shifts is still caught, but only because other tests use the real date, which is now later. **Recommendation:** set the fake clock between the shifts.

For the other weak verifications, add the missing case to that node's own test file: an atomicity test for `PATCH` and deactivate (DEC-STORE), message assertions (DEC-NEWCOMERS), a no-token test (SIGNUP-WHO), coordinator sign-up, swap and calendar (DOM-PERSON), and the refusal order on accept (SWAPS-ACCEPT).

The work log is in `/work/handoff/worklog.md`, with three minor entries.
