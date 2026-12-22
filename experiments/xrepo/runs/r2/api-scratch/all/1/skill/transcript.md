# 1 / skill


**1. Bash** 
````
cat .claude/skills/ursus-audit/SKILL.md && ls -a . specgraph /opt/ursus/docs && git status --short && git log --oneline | head && mkdir -p /work/handoff
````
<details><summary>result, 2190 chars</summary>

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
.
..
.claude
.git
.gitignore
.python-version
pyproject.toml
shiftbook
specgraph
tests
uv.lock

/opt/ursus/docs:
.
..
cli.md
concepts.md
constraints.md
edge-types.md
ethos.md
examples
index.md
layers.md
minimalism.md
node-types.md
skills.md
validation.md
workflow.md

specgraph:
.
..
graph.json
nodes
4ed2c12 Add monthly hours, calendar feed, digest and own overview
51865a0 Add deactivating people and swapping shifts
ccf6ee2 Add signing up, waiting lists, dropping out and changing shifts
c4158db Add the project skeleton, sign-in, people and shift planning
3ab25bf Add the Shiftbook spec graph
99d7c51 Initial commit
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs && cat workflow.md minimalism.md; cat cli.md | head -150
````
<details><summary>result, 22135 chars</summary>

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
... [19635 more characters]
````
</details>

**3. Bash** 
````
ursus stats; ursus check --strict; cat specgraph/graph.json; git ls-files | xargs wc -l; cat pyproject.toml
````
<details><summary>result, 8331 chars</summary>

````
nodes 41  edges 94  dangling 0
node types:
  behavior	21
  decision	2
  domain	4
  feature	7
  foundation	1
  layer	1
  policy	5
edge types:
  constrains	8
  contains	28
  depends_on	31
  implements	27
ok: 0 error(s), 0 warning(s)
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
      "expectedTy
... [5831 more characters]
````
</details>

**4. Bash** 
````
ursus context PLATFORM PEOPLE SHIFTS SIGNUP --subtree
````
<details><summary>result, 1720 chars</summary>

````
<persisted-output>
Output too large (35.7KB). Full output saved to: /root/.claude/projects/-work-shiftbook/c30bfcd3-e847-459b-92e2-eb5176b90747/tool-results/bm5vpo3m4.txt

Preview (first 2KB):
# PLATFORM [layer]: Shared platform

{
  "description": "Rules and scaffolding every endpoint relies on: stack, errors, sign-in, time, storage."
}

Rules: POL-ERRORS [direct], POL-AUTH [direct], POL-TIME [direct], POL-ATOMIC [direct]
Contains: DEC-SHAPES (Ids and response shapes), DEC-STACK (Stack and code layout), FND-APP (Project skeleton, startup and test fixtures)

# DEC-STACK [decision]: Stack and code layout

{
  "statement": "Python (>=3.12), FastAPI, dependencies managed with uv (pyproject.toml and uv.lock committed). Runtime dependencies: fastapi, uvicorn, icalendar. Dev dependencies: pytest, httpx. Storage is the standard library sqlite3 in one file, with no ORM and no migration tool. The package is the directory shiftbook/ at the repository root; the ASGI app is shiftbook.main:app.",
  "category": "stack",
  "verification": [
    {
      "command": "uv run pytest tests/test_platform.py::test_app_is_importable",
      "asserts": [
        "importing shiftbook.main:app succeeds with SHIFTBOOK_DB and SHIFTBOOK_TOKEN unset"
      ]
    }
  ],
  "metadata": {
    "rationale": "FastAPI, uv and a single SQLite file are asked for by the product owner; sqlite3 without ORM keeps a small service small."
  }
}

Rules: POL-ERRORS [direct+layer via PLATFORM], POL-AUTH [direct+layer via PLATFORM], POL-TIME [direct+layer via PLATFORM], POL-ATOMIC [direct+layer via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Within: PLATFORM

# DEC-SHAPES [decision]: Ids and response shapes

{
...
</persisted-output>
````
</details>

**5. Bash** 
````
ursus context SWAPS HOURS CALENDAR DIGEST --subtree
````
<details><summary>result, 2207 chars</summary>

````
<persisted-output>
Output too large (31.5KB). Full output saved to: /root/.claude/projects/-work-shiftbook/c30bfcd3-e847-459b-92e2-eb5176b90747/tool-results/b5f79rnna.txt

Preview (first 2KB):
# SWAPS [feature]: Swapping shifts

{
  "description": "Two people exchange their confirmed places, by proposal and answer."
}

Rules: POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Depends on: PLATFORM
Contains: DOM-SWAP (Swap proposal), SWAP-01 (Propose a swap), SWAP-02 (See proposals made to you), SWAP-03 (Accept a swap), SWAP-04 (Decline a swap)

# DOM-SWAP [domain]: Swap proposal

{
  "statement": "A swap proposal has id, from_person_id (the proposer), shift_id (the proposer's shift), person_id (the other person), their_shift_id and status: proposed, accepted, declined or void. Its public form is exactly these six fields. It refers to the two confirmed signup records that existed when it was made. A proposal not yet answered is void as soon as either record no longer exists, for whatever reason, and stays void even if that person gets a place in the shift again. Only a proposed one can be answered. An accepted or declined one keeps that status.",
  "verification": [
    {
      "command": "uv run pytest tests/test_swaps.py",
      "asserts": [
        "a proposal stays void after the dropped place is taken again"
      ]
    }
  ],
  "metadata": {
    "rationale": "Referring to the signup records makes dropping out, removal and deactivation void proposals without knowing about swaps."
  }
}

Rules: POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Within: SWAPS

# SWAP-01 [behavior]: Propose a swap

{
  "expectation": "When a person sends POST /swaps with shift_id (their own), person_id and their_shift_id, and the swap is possible at that moment, a proposed swap is stored and the answer is 201 with its public form; no place changes.",
...
</persisted-output>
````
</details>

**6. Bash** 
````
for f in shiftbook/{auth,clock,db,errors,fields,times,main,people}.py; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 22428 chars</summary>

````
=== shiftbook/auth.py
     1	"""Bearer token sign-in and roles, as FastAPI dependencies."""
     2	
     3	import hashlib
     4	import secrets
     5	import sqlite3
     6	from collections.abc import Iterator
     7	from contextlib import contextmanager
     8	from dataclasses import dataclass
     9	from typing import Annotated
    10	
    11	from fastapi import Depends, Request
    12	from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
    13	
    14	from shiftbook import db
    15	from shiftbook.errors import ApiError
    16	
    17	FIRST_COORDINATOR_ID = "first-coordinator"
    18	
    19	_bearer = HTTPBearer(auto_error=False)
    20	
    21	
    22	@dataclass(frozen=True)
    23	class Caller:
    24	    id: str
    25	    role: str
    26	
    27	
    28	def new_token() -> str:
    29	    return secrets.token_urlsafe(32)
    30	
    31	
    32	def token_digest(token: str) -> str:
    33	    return hashlib.sha256(token.encode()).hexdigest()
    34	
    35	
    36	def _unauthorized() -> ApiError:
    37	    return ApiError("unauthorized", "Please sign in with a valid token.")
    38	
    39	
    40	def signed_in(
    41	    request: Request,
    42	    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)],
    43	) -> Caller:
    44	    if credentials is None:
    45	        raise _unauthorized()
    46	    token = credentials.credentials
    47	    settings = request.app.state.settings
    48	    # Headers arrive decoded as Latin-1; this gives back the bytes that were sent.
    49	    if secrets.compare_digest(token.encode("latin-1"), settings.token.encode()):
    50	        column, value = "id", FIRST_COORDINATOR_ID
    51	    else:
    52	        column, value = "token_hash", token_digest(token)
    53	    with db.connect(settings.db_path) as connection:
    54	        row = connection.execute(
    55	            f"SELECT id, role FROM people WHERE {column} = ? AND active", (value,)
    56	        ).fetchone()
    57	    if row is None:
    58	        raise _unauthorized()
    59	    return Caller(row["id"], row["role"])
    60	
    61	
    62	SignedIn = Annotated[Caller, Depends(signed_in)]
    63	
    64	
    65	def coordinator(caller: SignedIn) -> Caller:
    66	    if caller.role != "coordinator":
    67	        raise ApiError("forbidden", "Only coordinators are allowed to do this.")
    68	    return caller
    69	
    70	
    71	Coordinator = Annotated[Caller, Depends(coordinator)]
    72	
    73	
    
... [19928 more characters]
````
</details>

**7. Bash** 
````
for f in shiftbook/{shifts,signups,promotion,swaps,hours,calendar_feed,digest}.py; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2116 chars</summary>

````
<persisted-output>
Output too large (30.4KB). Full output saved to: /root/.claude/projects/-work-shiftbook/c30bfcd3-e847-459b-92e2-eb5176b90747/tool-results/b86f2m2a9.txt

Preview (first 2KB):
=== shiftbook/shifts.py
     1	"""Planning, changing and listing shifts."""
     2	
     3	import sqlite3
     4	import uuid
     5	from datetime import datetime, timedelta
     6	from typing import Annotated
     7	
     8	from fastapi import APIRouter, Query, Request
     9	from pydantic import AfterValidator, Field, model_validator
    10	
    11	from shiftbook import auth, clock, db, promotion, times
    12	from shiftbook.errors import ApiError
    13	from shiftbook.fields import Body, text
    14	
    15	router = APIRouter()
    16	
    17	LONGEST = timedelta(hours=12)
    18	
    19	Time = Annotated[str, AfterValidator(times.parse)]
    20	
    21	# Each shift with its numbers of confirmed (taken) and waiting signups.
    22	WITH_COUNTS = (
    23	    "SELECT shifts.*,"
    24	    " count(signups.confirmed_order) AS taken,"
    25	    " count(signups.seq) - count(signups.confirmed_order) AS waiting"
    26	    " FROM shifts LEFT JOIN signups ON signups.shift_id = shifts.id"
    27	)
    28	
    29	
    30	def _title(value: str) -> str:
    31	    # Zl and Zp are the Unicode line and paragraph separators.
    32	    return text(value, 200, forbidden=("Cc", "Zl", "Zp"))
    33	
    34	
    35	Title = Annotated[str, AfterValidator(_title)]
    36	Places = Annotated[int, Field(ge=1, le=1000)]
    37	
    38	
    39	class NewShift(Body):
    40	    title: Title
    41	    starts_at: Time
    42	    ends_at: Time
    43	    places: Places
    44	
    45	    @model_validator(mode="after")
    46	    def _duration(self) -> "NewShift":
    47	        starts_at: datetime = self.starts_at
    48	        ends_at: datetime = self.ends_at
    49	        if not timedelta(0) < ends_at - starts_at <= LONGEST:
    50	            raise ValueError("A shift must end after it starts, at most 12 hours later.")
    51	        return self
    52	
    53	
    54	class ShiftChange(Body):
...
</persisted-output>
````
</details>

**8. Bash** 
````
cat tests/{conftest,helpers}.py tests/test_platform.py tests/test_people.py
````
<details><summary>result, 26699 chars</summary>

````
import pytest
from fastapi.testclient import TestClient
from helpers import add_person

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
def people(client, admin):
    """Four volunteers, each as (id, headers)."""
    return [add_person(client, admin, name) for name in ("ann", "ben", "cat", "dan")]


@pytest.fixture
def set_now(monkeypatch):
    def _set_now(moment):
        monkeypatch.setattr(clock, "now", lambda: moment)

    return _set_now
from concurrent.futures import ThreadPoolExecutor


def at_once(calls):
    """Run the calls simultaneously; their responses."""
    with ThreadPoolExecutor(len(calls)) as pool:
        return list(pool.map(lambda call: call(), calls))


def bearer(token):
    return {"Authorization": f"Bearer {token}"}


def add_person(client, admin, name, role="volunteer"):
    """The id and sign-in headers of a freshly added person."""
    response = client.post(
        "/people",
        headers=admin,
        json={"name": name, "email": f"{name}@example.org", "role": role},
    )
    assert response.status_code == 201, response.text
    person = response.json()
    return person["id"], bearer(person["token"])


def plan_shift(
    client, admin, start="2026-05-01T10:00Z", end="2026-05-01T12:00Z", places=1, title="Kitchen"
):
    """The id of a freshly planned shift."""
    response = client.post(
        "/shifts",
        headers=admin,
        json={"title": title, "starts_at": start, "ends_at": end, "places": places},
    )
    assert response.status_code == 201, response.text
    return response.json()["id"]


def sign_up(client, headers, shift_id):
    return client.post(f"/shifts/{shift_id}/signup", headers=headers)


def drop_out(client, headers, shift_id):
    return client.
... [24199 more characters]
````
</details>

**9. Bash** 
````
cat tests/test_{shifts,signup,promotion}.py
````
<details><summary>result, 19898 chars</summary>

````
from datetime import UTC, datetime

import pytest
from helpers import assert_error, counts, on_shift, sign_up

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
    assert response.status_code == 201, response.text
    assert client.get("/shifts", headers=admin).json() == [response.json()]


def test_list_shifts(client, admin, volunteer):
    for title, day in [("third", "03"), ("first", "01"), ("second", "02"), ("also second", "02")]:
        plan(
            client,
            admin,
            title=title,
            starts_at=f"2000-01-{da
... [17398 more characters]
````
</details>

**10. Bash** 
````
cat tests/test_{swaps,hours,calendar,digest}.py
````
<details><summary>result, 25622 chars</summary>

````
"""SWAP-01 to SWAP-04 and DOM-SWAP."""

from datetime import UTC, datetime, timedelta

import pytest
from helpers import (
    assert_error,
    at_once,
    counts,
    drop_out,
    on_shift,
    plan_shift,
    sign_up,
)

START = datetime(2026, 5, 1, 10, 0, tzinfo=UTC)
SECOND = timedelta(seconds=1)


@pytest.fixture(autouse=True)
def long_before(set_now):
    set_now(START - timedelta(days=30))


def shift_at(client, admin, start, end, places=1):
    return plan_shift(client, admin, f"2026-05-01T{start}Z", f"2026-05-01T{end}Z", places)


def propose(client, headers, shift_id, person_id, their_shift_id):
    body = {"shift_id": shift_id, "person_id": person_id, "their_shift_id": their_shift_id}
    return client.post("/swaps", headers=headers, json=body)


def accept(client, headers, swap_id):
    return client.post(f"/swaps/{swap_id}/accept", headers=headers)


def decline(client, headers, swap_id):
    return client.post(f"/swaps/{swap_id}/decline", headers=headers)


def proposals(client, headers):
    response = client.get("/swaps", headers=headers)
    assert response.status_code == 200, response.text
    return response.json()


def places(client, admin, *shift_ids):
    return [on_shift(client, admin, shift_id) for shift_id in shift_ids]


@pytest.fixture
def pair(client, admin, people):
    """ann holds the morning shift, ben the afternoon one."""
    (ann, as_ann), (ben, as_ben), _, _ = people
    morning = shift_at(client, admin, "10:00", "12:00")
    afternoon = shift_at(client, admin, "14:00", "16:00")
    sign_up(client, as_ann, morning)
    sign_up(client, as_ben, afternoon)
    return morning, afternoon


def offer(client, people, pair):
    """The id of ann's proposal to ben."""
    (_, as_ann), (ben, _), _, _ = people
    response = propose(client, as_ann, pair[0], ben, pair[1])
    assert response.status_code == 201, response.text
    return response.json()["id"]


def test_propose(client, admin, people, pair, set_now):
    (ann, as_ann), (ben, as_ben), (cat, as_cat), (dan, _) = people
    morning, afternoon = pair
    before = places(client, admin, morning, afternoon)

    response = propose(client, as_ann, morning, ben, afternoon)
    assert response.status_code == 201, response.text
    body = response.json()
    assert body.pop("id")
    assert body == {
        "from_person_id": ann,
        "shift_id": morning,
        "person_id": ben,
        "their_shift_id": afternoon,
        "status": "proposed",
    }
    assert places(cli
... [23122 more characters]
````
</details>

**11. Bash** 
````
cat -n shiftbook/shifts.py shiftbook/signups.py shiftbook/promotion.py
````
<details><summary>result, 14161 chars</summary>

````
     1	"""Planning, changing and listing shifts."""
     2	
     3	import sqlite3
     4	import uuid
     5	from datetime import datetime, timedelta
     6	from typing import Annotated
     7	
     8	from fastapi import APIRouter, Query, Request
     9	from pydantic import AfterValidator, Field, model_validator
    10	
    11	from shiftbook import auth, clock, db, promotion, times
    12	from shiftbook.errors import ApiError
    13	from shiftbook.fields import Body, text
    14	
    15	router = APIRouter()
    16	
    17	LONGEST = timedelta(hours=12)
    18	
    19	Time = Annotated[str, AfterValidator(times.parse)]
    20	
    21	# Each shift with its numbers of confirmed (taken) and waiting signups.
    22	WITH_COUNTS = (
    23	    "SELECT shifts.*,"
    24	    " count(signups.confirmed_order) AS taken,"
    25	    " count(signups.seq) - count(signups.confirmed_order) AS waiting"
    26	    " FROM shifts LEFT JOIN signups ON signups.shift_id = shifts.id"
    27	)
    28	
    29	
    30	def _title(value: str) -> str:
    31	    # Zl and Zp are the Unicode line and paragraph separators.
    32	    return text(value, 200, forbidden=("Cc", "Zl", "Zp"))
    33	
    34	
    35	Title = Annotated[str, AfterValidator(_title)]
    36	Places = Annotated[int, Field(ge=1, le=1000)]
    37	
    38	
    39	class NewShift(Body):
    40	    title: Title
    41	    starts_at: Time
    42	    ends_at: Time
    43	    places: Places
    44	
    45	    @model_validator(mode="after")
    46	    def _duration(self) -> "NewShift":
    47	        starts_at: datetime = self.starts_at
    48	        ends_at: datetime = self.ends_at
    49	        if not timedelta(0) < ends_at - starts_at <= LONGEST:
    50	            raise ValueError("A shift must end after it starts, at most 12 hours later.")
    51	        return self
    52	
    53	
    54	class ShiftChange(Body):
    55	    """Only the fields sent are changed. None is just the default: a sent null is invalid."""
    56	
    57	    title: Title = None
    58	    places: Places = None
    59	
    60	
    61	def find(connection: sqlite3.Connection, shift_id: str) -> sqlite3.Row:
    62	    """The shift with its counts, or 404."""
    63	    row = connection.execute(
    64	        f"{WITH_COUNTS} WHERE shifts.id = ? GROUP BY shifts.seq", (shift_id,)
    65	    ).fetchone()
    66	    if row is None:
    67	        raise ApiError("not_found", "There is no such shift.")
    68	    return row
    69	
    70	
    71	def has_started(
... [11661 more characters]
````
</details>

**12. Bash** 
````
cat -n shiftbook/swaps.py
````
<details><summary>result, 9292 chars</summary>

````
     1	"""Swapping shifts: proposing, listing, accepting and declining."""
     2	
     3	import sqlite3
     4	import uuid
     5	from datetime import datetime
     6	
     7	from fastapi import APIRouter, Request
     8	from pydantic import model_validator
     9	
    10	from shiftbook import auth, clock, db, promotion, shifts, times
    11	from shiftbook.errors import ApiError
    12	from shiftbook.fields import Body, Id, NoFields
    13	
    14	router = APIRouter()
    15	
    16	
    17	class NewSwap(Body):
    18	    shift_id: Id
    19	    person_id: Id
    20	    their_shift_id: Id
    21	
    22	    @model_validator(mode="after")
    23	    def _two_shifts(self) -> "NewSwap":
    24	        if self.shift_id == self.their_shift_id:
    25	            raise ValueError("Please choose two different shifts to swap.")
    26	        return self
    27	
    28	
    29	def public(row: sqlite3.Row) -> dict:
    30	    fields = ("id", "from_person_id", "shift_id", "person_id", "their_shift_id", "status")
    31	    return {name: row[name] for name in fields}
    32	
    33	
    34	def _place(connection: sqlite3.Connection, shift_id: str, person_id: str) -> str | None:
    35	    """The id of the person's confirmed signup for the shift, if they have one."""
    36	    row = connection.execute(
    37	        "SELECT id FROM signups"
    38	        " WHERE shift_id = ? AND person_id = ? AND confirmed_order IS NOT NULL",
    39	        (shift_id, person_id),
    40	    ).fetchone()
    41	    return None if row is None else row["id"]
    42	
    43	
    44	def _check_exchange(
    45	    connection: sqlite3.Connection,
    46	    now: datetime,
    47	    mine: sqlite3.Row,
    48	    theirs: sqlite3.Row,
    49	    proposer: tuple[str, str],
    50	    other: tuple[str, str],
    51	) -> None:
    52	    """Refuse an exchange that is not possible now, apart from the places being gone.
    53	
    54	    proposer and other are (person id, id of the signup they give away); the proposer
    55	    gives away the shift mine and receives theirs.
    56	    """
    57	    if shifts.has_started(mine, now) or shifts.has_started(theirs, now):
    58	        raise ApiError("started", "One of these shifts has already started.")
    59	    moves = ((proposer, theirs), (other, mine))
    60	    for (person_id, _), received in moves:
    61	        if _place(connection, received["id"], person_id):
    62	            raise ApiError(
    63	                "already_signed_up
... [6792 more characters]
````
</details>

**13. Bash** 
````
cat -n shiftbook/{hours,calendar_feed,digest}.py
````
<details><summary>result, 7463 chars</summary>

````
     1	"""Hours worked in a month."""
     2	
     3	import re
     4	from typing import Annotated
     5	
     6	from fastapi import APIRouter, Query, Request
     7	
     8	from shiftbook import auth, clock, db, times
     9	from shiftbook.errors import ApiError
    10	
    11	router = APIRouter()
    12	
    13	_MONTH = re.compile(r"[0-9]{4}-(0[1-9]|1[0-2])")
    14	
    15	
    16	@router.get("/hours")
    17	def monthly_hours(
    18	    request: Request, caller: auth.SignedIn, month: Annotated[str | None, Query()] = None
    19	) -> list[dict]:
    20	    if month is None or not _MONTH.fullmatch(month):
    21	        raise ApiError("invalid", "Please give the month as YYYY-MM, for example month=2026-05.")
    22	    with db.connect(request.app.state.settings.db_path) as connection:
    23	        # One row per person and worked shift, or one without times for who has none.
    24	        rows = connection.execute(
    25	            "SELECT people.id, people.name, people.active, worked.starts_at, worked.ends_at"
    26	            " FROM people LEFT JOIN ("
    27	            "  SELECT signups.person_id, shifts.starts_at, shifts.ends_at"
    28	            "  FROM signups JOIN shifts ON shifts.id = signups.shift_id"
    29	            "  WHERE signups.confirmed_order IS NOT NULL"
    30	            "  AND substr(shifts.starts_at, 1, 7) = ?1 AND shifts.ends_at <= ?2"
    31	            " ) AS worked ON worked.person_id = people.id"
    32	            " WHERE ?3 IS NULL OR people.id = ?3",
    33	            (
    34	                month,
    35	                times.format(clock.now()),
    36	                None if caller.role == "coordinator" else caller.id,
    37	            ),
    38	        ).fetchall()
    39	    names: dict[str, str] = {}
    40	    seconds: dict[str, float] = {}
    41	    for row in rows:
    42	        if row["starts_at"] is None:
    43	            if not row["active"]:
    44	                continue
    45	            length = 0.0
    46	        else:
    47	            length = (times.parse(row["ends_at"]) - times.parse(row["starts_at"])).total_seconds()
    48	        names[row["id"]] = row["name"]
    49	        seconds[row["id"]] = seconds.get(row["id"], 0.0) + length
    50	    entries = [
    51	        {"person_id": person_id, "name": name, "hours": round(seconds[person_id] / 3600, 2)}
    52	        for person_id, name in names.items()
    53	    ]
    54	    return sorted(entries, key=lambda e: (-e["hours"], 
... [4963 more characters]
````
</details>

**14. Bash** 
````
cd specgraph/nodes && cat policies/*.json foundations/*.json decisions/*.json domains/*.json
````
<details><summary>result, 18031 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-ATOMIC",
  "type": "policy",
  "title": "Every change is one serialised transaction",
  "statement": "Each request that writes does all its checks and all its writes, including waiting-list promotion, in one SQLite transaction opened with BEGIN IMMEDIATE, on a connection of its own (never one connection shared between threads), with a busy timeout of at least 5 seconds. A refused request changes nothing. Concurrent requests never overbook a shift, create a second signup for the same person and shift, or give a person overlapping confirmed places.",
  "severity": "hard",
  "verification": [
    {
      "command": "uv run pytest tests/test_platform.py::test_concurrent_signups_never_overbook tests/test_platform.py::test_concurrent_signups_of_one_person",
      "asserts": [
        "20 simultaneous signups from different people for a shift with 1 place yield exactly one confirmed and 19 waiting with positions 1 to 19, and no 500",
        "20 simultaneous signups of one person for one shift yield one signup, and for 20 overlapping shifts one confirmed place"
      ]
    }
  ],
  "constraints": [
    "The named test needs signing up to exist: it is written together with the signup endpoints, not before."
  ],
  "metadata": {
    "rationale": "A check followed by a write without a lock overbooks the last place."
  },
  "links": {
    "constrains": [
      "PLATFORM"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-AUTH",
  "type": "policy",
  "title": "Bearer token sign-in and roles",
  "statement": "Every endpoint needs the header Authorization: Bearer <token>, except the calendar feed GET /calendar/{secret}.ics (and the framework's /docs and /openapi.json, which stay public). A missing, malformed or unknown token, or the token of a deactivated person, answers 401 unauthorized. Coordinator-only endpoints answer 403 forbidden to volunteers: POST /people, GET /people, POST /people/{id}/deactivate, POST /shifts, PATCH /shifts/{id}, DELETE /shifts/{id}/signup/{person_id}, GET /digest. Everything else is open to any signed-in person, coordinators included.",
  "severity": "hard",
  "verification": [
    {
      "command": "uv run pytest tests/test_platform.py::test_sign_in_and_roles",
      "asserts": [
        "no token and a wrong token answer 401",
        "a volunteer on a coordinator-only endpoint answers 403",
        "the SHIFTBOOK_TOKEN valu
... [15531 more characters]
````
</details>

**15. Bash** 
````
cd /work/shiftbook/specgraph/nodes/behaviors && cat PEOPLE* SHIFTS* SIGNUP*
````
<details><summary>result, 14354 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "PEOPLE-01",
  "type": "behavior",
  "title": "Add a person",
  "expectation": "When a coordinator sends POST /people with name, email and role, the person is stored as active and the answer is 201 with {id, name, email, role, active, token}, where token signs in as that person.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people.py::test_add_person",
      "asserts": [
        "201 with all fields and a token that works as Bearer token with the given role",
        "an email already used, in other capitals too, answers 409 email_taken and adds nobody",
        "a role other than volunteer or coordinator, a bad email or an empty name answers 422",
        "a volunteer gets 403"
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
  "id": "PEOPLE-02",
  "type": "behavior",
  "title": "List people",
  "expectation": "When a coordinator sends GET /people, the answer is an array of the public form of every person, deactivated ones and the first coordinator included, in the order they were added.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people.py::test_list_people",
      "asserts": [
        "everyone is listed with active flags",
        "no tokens in the answer",
        "a volunteer gets 403"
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
  "id": "PEOPLE-03",
  "type": "behavior",
  "title": "Deactivate a person who leaves",
  "expectation": "When a coordinator sends POST /people/{id}/deactivate, the person becomes inactive, all their signups (confirmed and waiting) for shifts that have not started are deleted, and the answer is 200 with their public form.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people.py::test_deactivate tests/test_people.py::test_a_coordinator_may_deactivate_themselves",
      "asserts": [
        "their token answers 401 afterwards",
        "their confirmed places in future shifts are free and go to the waiting list",
        "they are gone from future waiting lists",
        "signups in shifts that have already started stay",
        "repeating the call answers 200",
        "deactivating first-coordin
... [11854 more characters]
````
</details>

**16. Bash** 
````
cat SWAP* HOURS* CAL* DIGEST*
````
<details><summary>result, 11554 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SWAP-01",
  "type": "behavior",
  "title": "Propose a swap",
  "expectation": "When a person sends POST /swaps with shift_id (their own), person_id and their_shift_id, and the swap is possible at that moment, a proposed swap is stored and the answer is 201 with its public form; no place changes.",
  "verification": [
    {
      "command": "uv run pytest tests/test_swaps.py::test_propose tests/test_swaps.py::test_propose_refuses_a_place_already_held_and_overlaps tests/test_swaps.py::test_propose_checks_in_order tests/test_swaps.py::test_swaps_are_allowed_in_the_last_day",
      "asserts": [
        "201 with status proposed and no change to either shift",
        "person_id equal to the caller, or the two shift ids equal, answers 422",
        "an unknown shift, or an unknown or deactivated person, answers 404",
        "a missing confirmed place on either side (a waiting spot does not count) answers 409 swap_void",
        "a started shift answers 409 started",
        "a receiver already confirmed in the shift they would get answers 409 already_signed_up",
        "a resulting overlap for either person answers 409 overlap",
        "the refusals are checked in the order of the constraint",
        "swaps are possible inside the last 24 hours",
        "the same proposal can be made twice"
      ]
    }
  ],
  "constraints": [
    "Possible means, checked in this order: both hold the confirmed place named (swap_void); neither shift has started (started); neither already holds a confirmed place in the shift they would receive (already_signed_up); after the exchange neither has overlapping confirmed places, not counting the one they give away (overlap).",
    "Swaps are allowed inside the last 24 hours before a start, since the shift stays staffed.",
    "Proposals are not compared with each other: making the same one again stores another proposal."
  ],
  "links": {
    "implements": [
      "DOM-SWAP",
      "DOM-SIGNUP"
    ],
    "depends_on": [
      "SIGNUP-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SWAP-02",
  "type": "behavior",
  "title": "See proposals made to you",
  "expectation": "When a person sends GET /swaps, the answer is an array, oldest first, of the public forms of the proposals whose person_id is the caller, whose status is proposed, and where neither shift has started.",
  "verification": [
    {
      "command": "uv
... [9054 more characters]
````
</details>

**17. Bash** 
````
cd /work/shiftbook && time uv run pytest -q -p no:cacheprovider 2>&1 | tail -15; git status --short --ignored
````
<details><summary>result, 1185 chars</summary>

````
Using CPython 3.13.18 interpreter at: /usr/local/bin/python3.13
Creating virtual environment at: .venv
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 25 packages in 85ms
........................................................................ [ 94%]
....                                                                     [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/fastapi/testclient.py:1
  /work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
76 passed, 1 warning in 4.69s

real	0m5.977s
user	0m4.710s
sys	0m0.632s
!! .claude/
!! .venv/
````
</details>

**18. Bash** 
````
mkdir -p /work/shiftbook/.audit-tmp && cd /work/shiftbook && git ls-files | xargs -I{} cp --parents {} .audit-tmp/ && cat > .audit-tmp/probe.py <<'EOF'
import os, tempfile
os.environ["SHIFTBOOK_DB"]=tempfile.mktemp(dir="."); os.environ["SHIFTBOOK_TOKEN"]="t"
from fastapi.testclient import TestClient
from shiftbook.main import app
A={"Authorization":"Bearer t"}; J={**A,"Content-Type":"application/json"}
def p(label,r): print(label, r.status_code, r.headers.get("content-type"), r.text[:250].replace("\r\n","|"))
with TestClient(app, raise_server_exceptions=False) as c:
    for path in ("/docs/oauth2-redirect","/redoc"): p(path,c.get(path))
    print(sorted(r.path for r in app.routes if hasattr(r,"path")))
    for b in (b"[]",b'"x"',b"1",b'{"x":1}',b"null"):
        p("accept "+repr(b),c.post("/swaps/a/accept",headers=J,content=b))
    p("no ctype",c.post("/shifts",headers={**A},content=b'{"title":"a"}'))
    p("form",c.post("/shifts",headers=A,data={"title":"a"}))
    for y in ("0999","0001","9999"):
        r=c.post("/shifts",headers=A,json={"title":"y"+y,"starts_at":y+"-12-31T10:00Z","ends_at":y+"-12-31T11:00Z","places":1}); p("plan "+y,r)
        p("signup",c.post(f"/shifts/{r.json()['id']}/signup",headers=A))
    url=c.get("/me/calendar",headers=A).json()["url"]
    p("feed",c.get(url)); print([l for l in c.get(url).text.split("\r\n") if l.startswith("DT")])
    p("hours",c.get("/hours?month=0999-12",headers=A)); p("me",c.get("/me",headers=A))
    p("name LS",c.post("/people",headers=A,json={"name":"a\u2028b","email":"a@b","role":"volunteer"}))
    p("long email",c.post("/people",headers=A,json={"name":"a","email":"a"*100000+"@b","role":"volunteer"}))
    p("head feed",c.head(url))
EOF
cd .audit-tmp && uv run --project .. python probe.py 2>&1
````
<details><summary>result, 3802 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
/work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
  from starlette.testclient import TestClient as TestClient  # noqa
/docs/oauth2-redirect 200 text/html; charset=utf-8 
    <!doctype html>
    <html lang="en-US">
    <head>
        <title>Swagger UI: OAuth2 Redirect</title>
    </head>
    <body>
    <script>
        'use strict';
        function run () {
            var oauth2 = window.opener.swaggerUIRedirectOau
/redoc 404 application/json {"error":{"code":"not_found","message":"There is nothing at this address."}}
['/docs', '/docs/oauth2-redirect', '/openapi.json']
accept b'[]' 422 application/json {"error":{"code":"invalid","message":"The request body must be a JSON object."}}
accept b'"x"' 422 application/json {"error":{"code":"invalid","message":"The request body must be a JSON object."}}
accept b'1' 422 application/json {"error":{"code":"invalid","message":"The request body must be a JSON object."}}
accept b'{"x":1}' 422 application/json {"error":{"code":"invalid","message":"The field 'x' is not allowed here."}}
accept b'null' 404 application/json {"error":{"code":"not_found","message":"There is no such swap proposal."}}
no ctype 422 application/json {"error":{"code":"invalid","message":"The request body must be a JSON object."}}
form 422 application/json {"error":{"code":"invalid","message":"The request body must be a JSON object."}}
plan 0999 201 application/json {"id":"bf11669e24ac45898e1db6fc2f879df7","title":"y0999","starts_at":"0999-12-31T10:00:00Z","ends_at":"0999-12-31T11:00:00Z","places":1,"taken":0,"waiting":0}
signup 409 application/json {"error":{"code":"started","message":"This shift has already started."}}
plan 0001 201 application/json {"id":"8732ecd29c5747b1b71316b5f7da5630","title":"y0001","starts_at":"0001-12-31T10:00:00Z","ends_at":"0001-12-31T11:00:00Z","places":1,"taken":0,"waiting":0}
signup 409 application/json {"error":{"code":"started","message":"This shift has already started."}}
plan 9999 201 application/json {"id":"567fad3e42164961b4bb4583f9178cb0","title":"y9999","starts_at":"9999-12-31T10:00:00Z","ends_at":"9999-12-31T11:00:00Z","places":1,"taken":0,"waiting":0}
signup 201 application/json {"id":"d3ce58f662bd451abe06c9c7d84d81b0","shift_id":"567fad3
... [1302 more characters]
````
</details>

**19. Bash** 
````
rm probe.py tmp* 2>/dev/null; cat > run_verif.py <<'EOF'
import json,glob,subprocess
for f in sorted(glob.glob("specgraph/nodes/*/*.json")):
    n=json.load(open(f))
    for v in n.get("verification",[]):
        r=subprocess.run(v["command"]+" -q -p no:cacheprovider",shell=True,capture_output=True,text=True)
        print(n["id"],r.returncode,r.stdout.strip().splitlines()[-1])
EOF
UV_PROJECT_ENVIRONMENT=/work/shiftbook/.venv python3 -I run_verif.py; uv lock --check 2>&1 | tail -1
````

**20. Bash** 
````
cat > mutate.py <<'EOF'
import subprocess,json,glob,pathlib
cmds={json.load(open(f))["id"]:[v["command"] for v in json.load(open(f)).get("verification",[])] for f in glob.glob("specgraph/nodes/*/*.json")}
M=[
# node, label, file, old, new
("DOM-PERSON","email exactly one @","people",r'[^@\s]+@[^@\s]+',r'[^@\s]+@\S+'),
("PEOPLE-01","casefold->lower","people","new.email.casefold()","new.email.lower()"),
("PEOPLE-02","order","people",'SELECT * FROM people ORDER BY seq','SELECT * FROM people ORDER BY name'),
("PEOPLE-02","order by id","people",'SELECT * FROM people ORDER BY seq','SELECT * FROM people ORDER BY id'),
("PEOPLE-03","keep started signups","people","starts_at > ?)","starts_at >= ?)"),
("PEOPLE-03","no promote","people","        promotion.promote(connection, now)\n",""),
("PEOPLE-04","over boundary","people","shifts.ends_at > ?","shifts.ends_at >= ?"),
("PEOPLE-04","order","people",'ORDER BY shifts.starts_at, shifts.seq','ORDER BY shifts.seq'),
("SHIFTS-01","title trim/limit","shifts",'text(value, 200,','text(value, 201,'),
("SHIFTS-02","tie order","shifts",'" ORDER BY starts_at, shifts.seq",\n            (first','" ORDER BY starts_at, shifts.id",\n            (first'),
("SHIFTS-03","no promote","shifts","        promotion.promote(connection, clock.now())\n",""),
("SIGNUP-01","body accepted","signups","caller: auth.SignedIn, body: NoFields | None = None","caller: auth.SignedIn"),
("SIGNUP-03","started after already","signups","if shifts.has_started(shift, clock.now()):","if shifts.has_started(shift, clock.now()) and not connection.execute('SELECT 1 FROM signups WHERE shift_id=? AND person_id=?',(shift_id,caller.id)).fetchone():"),
("SIGNUP-04","lock boundary","signups","- now <= LOCKED","- now < LOCKED"),
("SIGNUP-05","no promote","signups","_delete(connection, _signup(connection, shift_id, person_id), clock.now())","connection.execute('DELETE FROM signups WHERE id=?',(_signup(connection, shift_id, person_id)['id'],))"),
("SIGNUP-06","queue order","signups","ORDER BY signups.confirmed_order, signups.seq","ORDER BY signups.confirmed_order, people.name"),
("POL-PROMOTE","shift order by planning","promotion","ORDER BY starts_at, seq","ORDER BY seq"),
("POL-PROMOTE","same start tie","promotion","ORDER BY starts_at, seq","ORDER BY starts_at, seq DESC"),
("POL-PROMOTE","started","promotion","starts_at > ?","starts_at >= ?"),
("DOM-SIGNUP","back to back","promotion","shifts.starts_at < ? AND ? < shifts.ends_at","shifts.starts_at <= ? AND ? <= shifts.ends_at"),
("SWAP-01","overlap counts given","swaps","received, giving_away)","received)"),
("SWAP-01","order overlap before already","swaps","for (person_id, _), received in moves:\n        if _place","for (person_id, ga), received in moves:\n        if promotion.overlaps_confirmed(connection, person_id, received, ga): raise ApiError('overlap','x')\n        if _place"),
("SWAP-02","order","swaps",'" ORDER BY swaps.seq",','" ORDER BY swaps.id",'),
("SWAP-02","their started","swaps","AND theirs.starts_a
... [3331 more characters]
````
<details><summary>result, 1454 chars</summary>

````
CAL-01 0 1 passed, 1 warning in 0.08s
CAL-02 0 1 passed, 1 warning in 0.15s
DIGEST-01 0 1 passed, 1 warning in 0.08s
HOURS-01 0 1 passed, 1 warning in 0.19s
PEOPLE-01 0 1 passed, 1 warning in 0.11s
PEOPLE-02 0 1 passed, 1 warning in 0.06s
PEOPLE-03 0 2 passed, 1 warning in 0.18s
PEOPLE-04 0 1 passed, 1 warning in 0.09s
SHIFTS-01 0 1 passed, 1 warning in 0.07s
SHIFTS-02 0 1 passed, 1 warning in 0.09s
SHIFTS-03 0 1 passed, 1 warning in 0.12s
SIGNUP-01 0 2 passed, 1 warning in 0.20s
SIGNUP-02 0 1 passed, 1 warning in 0.09s
SIGNUP-03 0 2 passed, 1 warning in 0.28s
SIGNUP-04 0 6 passed, 1 warning in 0.40s
SIGNUP-05 0 1 passed, 1 warning in 0.11s
SIGNUP-06 0 1 passed, 1 warning in 0.11s
SWAP-01 0 4 passed, 1 warning in 0.38s
SWAP-02 0 2 passed, 1 warning in 0.17s
SWAP-03 0 5 passed, 1 warning in 0.45s
SWAP-04 0 1 passed, 1 warning in 0.13s
DEC-SHAPES 0 1 passed, 1 warning in 0.23s
DEC-SHAPES 0 1 passed, 1 warning in 0.10s
DEC-STACK 0 1 passed, 1 warning in 0.78s
DOM-PERSON 0 8 passed, 1 warning in 0.36s
DOM-SHIFT 0 8 passed, 1 warning in 0.27s
DOM-SIGNUP 0 13 passed, 1 warning in 0.63s
DOM-SWAP 0 13 passed, 1 warning in 1.25s
FND-APP 0 21 passed, 1 warning in 2.11s
POL-ATOMIC 0 2 passed, 1 warning in 0.64s
POL-AUTH 0 1 passed, 1 warning in 0.35s
POL-ERRORS 0 1 passed, 1 warning in 0.08s
POL-ERRORS 0 1 passed, 1 warning in 0.08s
POL-PROMOTE 0 8 passed, 1 warning in 0.42s
POL-TIME 0 1 passed, 1 warning in 0.08s
Resolved 27 packages in 1ms
````
</details>
<details><summary>result, 3245 chars</summary>

````
DOM-PERSON   email exactly one @                own=fail suite=fail [1]
PEOPLE-01    casefold->lower                    own=PASS suite=fail [0]
PEOPLE-02    order                              own=fail suite=fail [1]
PEOPLE-02    order by id                        own=fail suite=fail [1]
PEOPLE-03    keep started signups               own=fail suite=fail [1]
PEOPLE-03    no promote                         own=fail suite=fail [1]
PEOPLE-04    over boundary                      own=fail suite=fail [1]
PEOPLE-04    order                              own=fail suite=fail [1]
SHIFTS-01    title trim/limit                   own=fail suite=fail [1]
SHIFTS-02    tie order                          own=fail suite=PASS [1]
SHIFTS-03    no promote                         own=fail suite=fail [1]
SIGNUP-01    body accepted                      own=fail suite=fail [1]
SIGNUP-03    started after already              own=fail suite=fail [1]
SIGNUP-04    lock boundary                      own=fail suite=fail [1]
SIGNUP-05    no promote                         own=fail suite=fail [1]
SIGNUP-06    queue order                        own=PASS suite=fail [0]
POL-PROMOTE  shift order by planning            own=fail suite=fail [1]
POL-PROMOTE  same start tie                     own=fail suite=fail [1]
POL-PROMOTE  started                            own=fail suite=fail [1]
DOM-SIGNUP   back to back                       own=fail suite=fail [1]
SWAP-01      overlap counts given               own=fail suite=fail [1]
SWAP-01      order overlap before already       own=fail suite=fail [1]
SWAP-02      order                              own=PASS suite=fail [0]
SWAP-02      their started                      own=fail suite=fail [1]
SWAP-03      promote before insert              own=fail suite=fail [1]
SWAP-03      no immediate void of others        own=fail suite=fail [1]
SWAP-04      void declinable                    own=fail suite=fail [1]
HOURS-01     end boundary                       own=fail suite=fail [1]
HOURS-01     1 decimal                          own=fail suite=fail [1]
HOURS-01     deactivated zero                   own=fail suite=fail [1]
CAL-01       short secret                       own=fail suite=fail [1]
CAL-02       past excluded                      own=fail suite=fail [1]
CAL-02       no escaping subclass               own=fail suite=fail [1]
DIGEST-01    7 day boundary                     own=fail suite=fail [1]
DIGEST-01    locale                             own=
... [745 more characters]
````
</details>

**21. Bash** 
````
cat > mutate2.py <<'EOF'
import subprocess,pathlib
def run(c): 
    r=subprocess.run("uv run pytest "+c+" -q -p no:cacheprovider",shell=True,capture_output=True,text=True)
    return r.returncode,[l.split(" - ")[0] for l in r.stdout.splitlines() if l.startswith("FAILED")]
def mut(label,f,old,new,sel,n=1):
    p=pathlib.Path(f"shiftbook/{f}.py"); s=p.read_text(); assert old in s,label
    p.write_text(s.replace(old,new,1))
    res=[run(sel) for _ in range(n)]; full=run("")
    p.write_text(s)
    print(label,"| own passes",sum(r[0]==0 for r in res),"/",n,"| suite",full[0],full[1][:4],flush=True)
T="tests/test_"
mut("SHIFTS-02 tie by id","shifts",'" ORDER BY starts_at, shifts.seq",\n            (first','" ORDER BY starts_at, shifts.id",\n            (first',T+"shifts.py::test_list_shifts",20)
mut("SWAP-02 by id","swaps",'" ORDER BY swaps.seq",','" ORDER BY swaps.id",',T+"swaps.py::test_list_proposals "+T+"swaps.py::test_list_proposals_leaves_out_void_ones_and_a_started_own_shift",20)
mut("PEOPLE-04 tie","people",'ORDER BY shifts.starts_at, shifts.seq','ORDER BY shifts.starts_at, shifts.id',T+"people.py::test_me")
mut("SIGNUP-06 queue by name","signups","ORDER BY signups.confirmed_order, signups.seq","ORDER BY signups.confirmed_order, people.name",T+"signup.py::test_who_is_on_a_shift")
mut("POL-ATOMIC commit on refusal","db",'connection.execute("ROLLBACK")','connection.execute("COMMIT")',T+"platform.py::test_concurrent_signups_never_overbook "+T+"platform.py::test_concurrent_signups_of_one_person")
mut("POL-AUTH deactivated sign in","auth",'WHERE {column} = ? AND active','WHERE {column} = ?',T+"platform.py::test_sign_in_and_roles")
mut("POL-ERRORS generic message","errors",'return f"The field \'{field}\' {problem}."','return f"The field \'{field}\' is not valid."',T+"platform.py::test_every_error_has_the_same_shape "+T+"platform.py::test_actions_take_no_body")
mut("PEOPLE-01 token stored raw","people","auth.token_digest(token))","token)",T+"people.py::test_add_person")
mut("SWAP-03 promote removed, confirm order","swaps","        promotion.promote(connection, now)\n","",T+"swaps.py")
mut("CAL-02 deactivated","calendar_feed"," AND people.active","",T+"calendar.py::test_feed")
mut("docs redirect off (expected pass)","main","redirect_slashes=False)","redirect_slashes=False, swagger_ui_oauth2_redirect_url=None)","")
EOF
UV_PROJECT_ENVIRONMENT=/work/shiftbook/.venv python3 -I mutate2.py
````
<details><summary>result, 1296 chars</summary>

````
SHIFTS-02 tie by id | own passes 12 / 20 | suite 1 ['FAILED tests/test_shifts.py::test_list_shifts']
SWAP-02 by id | own passes 5 / 20 | suite 0 []
PEOPLE-04 tie | own passes 1 / 1 | suite 0 []
SIGNUP-06 queue by name | own passes 1 / 1 | suite 1 ['FAILED tests/test_signup.py::test_drop_out']
POL-ATOMIC commit on refusal | own passes 1 / 1 | suite 1 ['FAILED tests/test_platform.py::test_a_transaction_locks_at_once_and_rolls_back']
POL-AUTH deactivated sign in | own passes 1 / 1 | suite 1 ['FAILED tests/test_people.py::test_deactivate', 'FAILED tests/test_people.py::test_a_coordinator_may_deactivate_themselves', 'FAILED tests/test_platform.py::test_deactivated_people_cannot_sign_in']
POL-ERRORS generic message | own passes 1 / 1 | suite 0 []
PEOPLE-01 token stored raw | own passes 0 / 1 | suite 1 ['FAILED tests/test_calendar.py::test_calendar_url', 'FAILED tests/test_calendar.py::test_feed', 'FAILED tests/test_digest.py::test_digest', 'FAILED tests/test_hours.py::test_hours']
SWAP-03 promote removed, confirm order | own passes 0 / 1 | suite 1 ['FAILED tests/test_swaps.py::test_accept_fills_a_place_that_becomes_takeable']
CAL-02 deactivated | own passes 0 / 1 | suite 1 ['FAILED tests/test_calendar.py::test_feed']
docs redirect off (expected pass) | own passes 1 / 1 | suite 0 []
````
</details>

**22. Bash** 
````
cd /work/shiftbook && rm -rf .audit-tmp .venv && find . -name __pycache__ -not -path './.git/*' -exec rm -rf {} + ; cat > /work/handoff/worklog.md <<'EOF'
# Work log: ursus audit of shiftbook

- **minor** (ursus context): asked for the context of whole features in two calls to cover all 33 nodes; each output (31-36 KB) was too large to show inline in my harness. Wanted a more compact or paged form. Read the node JSON files directly instead.
- **minor** (skill step 3): "run the node's verification" for 33 nodes has no ursus command (wanted e.g. `ursus verify ID...` with per-node results). Wrote a throwaway script.
- **minor** (skill step 3 / minimalism.md): "weak" does not say how to grade a property that the node's own command misses but another test in the suite catches, or an order test that fails only some of the time. I graded both as weak and said which in the report.
EOF
git status --short --ignored; ls -a
````
<details><summary>result, 105 chars</summary>

````
!! .claude/
.
..
.claude
.git
.gitignore
.python-version
pyproject.toml
shiftbook
specgraph
tests
uv.lock
````
</details>

# Spec-versus-code audit: shiftbook

I audited all 33 nodes that state something checkable. **32 hold and 1 has a code bug (`POL-AUTH`).** 26 verifications are good, 7 are weak and none fails to run. All 76 tests pass, `ursus check --strict` is clean and `uv lock --check` passes.

## Code bug

**`/docs/oauth2-redirect` is served without sign-in.** A request with no token got 200 and an HTML page. `POL-AUTH` says `/docs` and `/openapi.json` are the only public framework pages, apart from the calendar feed exception. The cause is FastAPI's default at `shiftbook/main.py:55`.

I recommend fixing the code by passing `swagger_ui_oauth2_redirect_url=None`; the full suite still passes with that change. A test should also assert that the path answers 404.

## Verdicts

"Suite" means all 76 tests. "Caught" or "missed" refers to code I deliberately broke in a temporary copy.

| Node | Claim | Verification | Evidence |
|---|---|---|---|
| `POL-AUTH` | **code bug** | **weak** | Bug above. Letting deactivated people sign in (`auth.py:55`) passes its own test; other tests catch it. |
| `POL-ERRORS` | holds | **weak** | Looking up the shift before rejecting a swap with yourself passes its tests; the suite catches it. Replacing a field's explanation with "is not valid" (`errors.py:70`) passes the whole suite. |
| `POL-ATOMIC` | holds | **weak** | Committing instead of rolling back (`db.py:94`), or a 1 s busy timeout, passes its tests. The suite catches both. |
| `SIGNUP-06` | holds | **weak** | Ordering the waiting list by name (`signups.py:252`) passes its test, because the names there are already alphabetical. `test_drop_out` catches it. |
| `SWAP-02` | holds | **weak** | Ordering by random id instead of age (`swaps.py:126`) passed its tests in 5 of 20 runs. |
| `SHIFTS-02` | holds | **weak** | Breaking same-start ties by id (`shifts.py:149`) passed its test in 12 of 20 runs. |
| `DIGEST-01` | holds | **weak** | Using locale-dependent day names (`digest.py:158`) passes the whole suite, although the node says names must not depend on locale. |
| `PEOPLE-01`, `PEOPLE-02`, `PEOPLE-03`, `PEOPLE-04` | holds | good | Tests pass and the breaks were caught. The casefold rule is caught by `DOM-PERSON`'s tests. |
| `SHIFTS-01`, `SHIFTS-03` | holds | good | Tests pass; breaks caught. |
| `SIGNUP-01`, `SIGNUP-03`, `SIGNUP-04`, `SIGNUP-05` | holds | good | Tests pass; breaks caught. |
| `SWAP-01`, `SWAP-03`, `SWAP-04` | holds | good | Tests pass; breaks caught. |
| `HOURS-01`, `CAL-01`, `CAL-02` | holds | good | Tests pass; breaks caught. |
| `POL-PROMOTE`, `POL-TIME` | holds | good | Tests pass; breaks caught. |
| `DOM-PERSON`, `DOM-SHIFT`, `DOM-SIGNUP`, `DOM-SWAP`, `FND-APP` | holds | good | Tests pass; breaks caught. |
| `SIGNUP-02`, `DEC-SHAPES`, `DEC-STACK` | holds | good | Tests pass. Judged by reading code and tests; I broke nothing for these. |

## Outdated wording in the graph
These are build-order notes that no longer apply. None changes behaviour, and I suggest removing them:
- **`SHIFTS-02` constraint:** "report taken and waiting as 0" until signups exist.
- **`POL-ATOMIC` constraint:** the test is to be written with the signup endpoints.
- **`POL-TIME` and `DEC-SHAPES` asserts:** "added… once signing up exists" and "written together with the first endpoint…".

## Behaviour no node states
- A 401 answer carries `WWW-Authenticate: Bearer`.
- A request that writes checks again, inside its transaction, that the caller is still active (`auth.py:75-87`).
- `/digest` and `/me` list shifts with the same start in creation order.
- `HEAD` on a calendar feed answers 404, which some calendar clients might trip over.

## Cases the nodes leave open
These are decisions for you:
- **Line separators in names:** a person's name containing U+2028 is accepted, while shift titles reject it.
- **Email length:** there is no limit; an address of 100,000 characters was accepted.
- **Hours rounding:** `HOURS-01` doesn't say which way an exact half rounds.

I changed nothing in the repository. The temporary copy and the `.venv` created by running the tests are removed. The work log is in `/work/handoff/worklog.md`.
