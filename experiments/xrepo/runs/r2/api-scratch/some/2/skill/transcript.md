# 2 / skill


**1. Bash** 
````
cat .claude/skills/ursus-audit/SKILL.md && git status && git log --oneline | head && ls -a . specgraph /opt/ursus/docs /work/handoff
````
<details><summary>result, 2065 chars</summary>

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
On branch main
nothing to commit, working tree clean
2e7cc82 Build signup and waiting list on a new service platform
fecc3d4 Add Shiftbook spec graph
3055e52 Initial commit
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

/work/handoff:
.
..

specgraph:
.
..
graph.json
nodes
````
</details>

**2. Bash** 
````
cat /opt/ursus/docs/workflow.md /opt/ursus/docs/minimalism.md; ursus stats; ursus check --strict; ursus --help
````
<details><summary>result, 16609 chars</summary>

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
... [14109 more characters]
````
</details>

**3. Bash** 
````
cat specgraph/graph.json; for f in specgraph/nodes/*; do echo "=== $f"; cat $f; done
````
<details><summary>result (error), 5446 chars</summary>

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
      "path": "node
... [2946 more characters]
````
</details>

**4. Bash** 
````
cat pyproject.toml .gitignore; find shiftbook tests -name '*.py' | xargs wc -l
````
<details><summary>result, 1397 chars</summary>

````
[project]
name = "shiftbook"
version = "0.1.0"
description = "Volunteer shift sign-up service"
requires-python = ">=3.13"
dependencies = ["fastapi", "uvicorn"]

[dependency-groups]
dev = [
    "httpx",
    "mypy",
    "pytest",
    "ruff",
]

[tool.uv]
package = false

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]

[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]

[tool.mypy]
files = ["shiftbook", "tests"]
strict = true
.venv/
__pycache__/
*.db
   75 shiftbook/auth.py
   42 shiftbook/wire.py
   30 shiftbook/main.py
    7 shiftbook/clock.py
   59 shiftbook/errors.py
    0 shiftbook/__init__.py
  213 shiftbook/signups.py
   69 shiftbook/shifts.py
   61 shiftbook/db.py
   67 shiftbook/people.py
   86 tests/test_dec_api.py
   16 tests/test_dec_clock.py
   63 tests/test_dec_errors.py
  100 tests/test_pol_promote.py
   29 tests/test_signup_drop.py
  115 tests/test_signup_take.py
   47 tests/test_people_add.py
   50 tests/test_fnd_app.py
   43 tests/test_signup_remove.py
   25 tests/test_shifts_plan.py
   58 tests/test_dec_store.py
   45 tests/test_dom_person.py
   27 tests/test_dec_newcomers.py
   56 tests/test_signup_who.py
   76 tests/support.py
    0 tests/__init__.py
   55 tests/test_dom_shift.py
   67 tests/conftest.py
   38 tests/test_dom_signup.py
   40 tests/test_dec_auth.py
   55 tests/test_dec_dropout.py
 1714 total
````
</details>

**5. Bash** 
````
cd specgraph/nodes && for f in */*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2162 chars</summary>

````
<persisted-output>
Output too large (42.5KB). Full output saved to: /root/.claude/projects/-work-shiftbook/16105b63-f369-48ac-bdf0-98a900d3986d/tool-results/b5inglilr.txt

Preview (first 2KB):
=== behaviors/CALENDAR-FEED.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "CALENDAR-FEED",
  "type": "behavior",
  "title": "Serve the personal iCalendar feed",
  "expectation": "When the url from GET /me/calendar is requested without any Authorization header, the answer is 200 text/calendar (charset utf-8): an iCalendar (RFC 5545) VCALENDAR with one VEVENT for each shift, past or future, in which the person is currently confirmed, and no other.",
  "verification": [
    {
      "command": "uv run pytest tests/test_calendar_feed.py",
      "asserts": [
        "no token is needed",
        "each event has UID, DTSTAMP, DTSTART and DTEND in UTC (YYYYMMDDTHHMMSSZ) and SUMMARY equal to the title; VCALENDAR has VERSION:2.0 and PRODID",
        "the UID of a shift stays the same between requests",
        "lines end in CRLF and are folded at 75 octets without splitting a character; backslash, semicolon and comma in the title are escaped",
        "drop-out, promotion, swap and title change show in the next request",
        "waiting entries are not in the feed",
        "an altered or unknown address is 404 not_found",
        "the address of a deactivated person is 404"
      ]
    }
  ],
  "constraints": [
    "The feed is the one route that needs no token; its secret is not logged by the application."
  ],
  "links": {
    "depends_on": [
      "CALENDAR-URL"
    ]
  }
}
=== behaviors/CALENDAR-URL.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "CALENDAR-URL",
  "type": "behavior",
  "title": "Get my calendar address",
  "expectation": "When a person requests GET /me/calendar, the answer is {url}: the path of their personal feed, the same on every call, containing a random secret of its own.",
  "verification": [
    {
      "command": "uv run pytest tests/test_calendar_url.py",
      "asserts": [
        "url is a path starting with /, not a full URL",
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/shiftbook && for f in shiftbook/*.py; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 24763 chars</summary>

````
=== shiftbook/__init__.py
=== shiftbook/auth.py
     1	"""Bearer tokens: who is asking, and what they may do."""
     2	
     3	import hashlib
     4	import secrets
     5	from dataclasses import dataclass
     6	from typing import Annotated
     7	
     8	from fastapi import Depends, Request
     9	from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
    10	
    11	from shiftbook.db import Database
    12	from shiftbook.errors import ApiError
    13	
    14	_bearer = HTTPBearer(auto_error=False)
    15	
    16	
    17	@dataclass(frozen=True)
    18	class Caller:
    19	    person_id: str | None  # None for the environment token, which is not a person
    20	    role: str
    21	
    22	
    23	def hash_token(token: str) -> str:
    24	    return hashlib.sha256(token.encode()).hexdigest()
    25	
    26	
    27	def database(request: Request) -> Database:
    28	    db = request.app.state.db
    29	    assert isinstance(db, Database)
    30	    return db
    31	
    32	
    33	Db = Annotated[Database, Depends(database)]
    34	
    35	
    36	def signed_in(
    37	    request: Request,
    38	    db: Db,
    39	    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)],
    40	) -> Caller:
    41	    if credentials is not None:
    42	        token = credentials.credentials
    43	        if secrets.compare_digest(token.encode(), request.app.state.token.encode()):
    44	            return Caller(None, "coordinator")
    45	        with db.connect() as conn:
    46	            row = conn.execute(
    47	                "SELECT id, role FROM people WHERE token_hash = ? AND active",
    48	                (hash_token(token),),
    49	            ).fetchone()
    50	        if row is not None:
    51	            return Caller(row["id"], row["role"])
    52	    raise ApiError(401, "unauthorized", "Send a valid token as `Authorization: Bearer <token>`.")
    53	
    54	
    55	SignedIn = Annotated[Caller, Depends(signed_in)]
    56	
    57	
    58	def coordinator(caller: SignedIn) -> Caller:
    59	    if caller.role != "coordinator":
    60	        raise ApiError(403, "forbidden", "Only a coordinator can do this; ask one of them.")
    61	    return caller
    62	
    63	
    64	def own_person_id(caller: SignedIn) -> str:
    65	    if caller.person_id is None:
    66	        raise ApiError(
    67	            403,
    68	            "forbidden",
    69	            "The environment token is not a person; add yourself with
... [22263 more characters]
````
</details>

**7. Bash** 
````
cd tests && for f in *.py; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2211 chars</summary>

````
<persisted-output>
Output too large (46.3KB). Full output saved to: /root/.claude/projects/-work-shiftbook/16105b63-f369-48ac-bdf0-98a900d3986d/tool-results/bodzkpo6v.txt

Preview (first 2KB):
=== __init__.py
=== conftest.py
     1	from collections.abc import Iterator
     2	from datetime import UTC, datetime, timedelta
     3	from pathlib import Path
     4	
     5	import pytest
     6	from fastapi.testclient import TestClient
     7	
     8	from shiftbook import clock
     9	from shiftbook.main import app
    10	from shiftbook.wire import format_time
    11	from tests.support import ENV_TOKEN, NOW, FakeClock, Person, World
    12	
    13	
    14	@pytest.fixture
    15	def db_path(tmp_path: Path) -> Path:
    16	    return tmp_path / "shiftbook.db"
    17	
    18	
    19	@pytest.fixture
    20	def client(db_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[TestClient]:
    21	    monkeypatch.setenv("SHIFTBOOK_DB", str(db_path))
    22	    monkeypatch.setenv("SHIFTBOOK_TOKEN", ENV_TOKEN)
    23	    with TestClient(app) as started:
    24	        yield started
    25	
    26	
    27	@pytest.fixture
    28	def coordinator_headers() -> dict[str, str]:
    29	    return {"Authorization": f"Bearer {ENV_TOKEN}"}
    30	
    31	
    32	@pytest.fixture
    33	def fake_clock(monkeypatch: pytest.MonkeyPatch) -> FakeClock:
    34	    fake = FakeClock(NOW)
    35	    monkeypatch.setattr(clock, "now", fake)
    36	    return fake
    37	
    38	
    39	@pytest.fixture
    40	def world(client: TestClient, coordinator_headers: dict[str, str], fake_clock: FakeClock) -> World:
    41	    def make_person(name: str = "Ada", role: str = "volunteer") -> Person:
    42	        response = client.post(
    43	            "/people",
    44	            json={"name": name, "email": f"{name}@example.org", "role": role},
    45	            headers=coordinator_headers,
    46	        )
    47	        assert response.status_code == 201, response.text
    48	        body = response.json()
    49	        return Person(body["id"], name, {"Authorization": f"Bearer {body['token']}"})
    50	
    51	    def make_shift(start: float = 48, hours: float = 2, places: int = 1) -> str:
...
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shiftbook/16105b63-f369-48ac-bdf0-98a900d3986d/tool-results/b5inglilr.txt"
}
````
<details><summary>result, 47684 chars</summary>

````
1	=== behaviors/CALENDAR-FEED.json
2	{
3	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
4	  "id": "CALENDAR-FEED",
5	  "type": "behavior",
6	  "title": "Serve the personal iCalendar feed",
7	  "expectation": "When the url from GET /me/calendar is requested without any Authorization header, the answer is 200 text/calendar (charset utf-8): an iCalendar (RFC 5545) VCALENDAR with one VEVENT for each shift, past or future, in which the person is currently confirmed, and no other.",
8	  "verification": [
9	    {
10	      "command": "uv run pytest tests/test_calendar_feed.py",
11	      "asserts": [
12	        "no token is needed",
13	        "each event has UID, DTSTAMP, DTSTART and DTEND in UTC (YYYYMMDDTHHMMSSZ) and SUMMARY equal to the title; VCALENDAR has VERSION:2.0 and PRODID",
14	        "the UID of a shift stays the same between requests",
15	        "lines end in CRLF and are folded at 75 octets without splitting a character; backslash, semicolon and comma in the title are escaped",
16	        "drop-out, promotion, swap and title change show in the next request",
17	        "waiting entries are not in the feed",
18	        "an altered or unknown address is 404 not_found",
19	        "the address of a deactivated person is 404"
20	      ]
21	    }
22	  ],
23	  "constraints": [
24	    "The feed is the one route that needs no token; its secret is not logged by the application."
25	  ],
26	  "links": {
27	    "depends_on": [
28	      "CALENDAR-URL"
29	    ]
30	  }
31	}
32	=== behaviors/CALENDAR-URL.json
33	{
34	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
35	  "id": "CALENDAR-URL",
36	  "type": "behavior",
37	  "title": "Get my calendar address",
38	  "expectation": "When a person requests GET /me/calendar, the answer is {url}: the path of their personal feed, the same on every call, containing a random secret of its own.",
39	  "verification": [
40	    {
41	      "command": "uv run pytest tests/test_calendar_url.py",
42	      "asserts": [
43	        "url is a path starting with /, not a full URL",
44	        "the same person gets the same url again, also after a restart",
45	        "two people get different urls",
46	        "the url contains at least 32 characters from a cryptographic random source and neither the person id nor the API token",
47	        "the environment token is 403"
48	      ]
49	    }
50	  ],
51	  "links": {
52	    "depends_on": [
53	      "SIGNUP-TAKE"
54	    ]
55	  }
56	}
57	=== behaviors/DIGEST-WEEK
... [45184 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shiftbook/16105b63-f369-48ac-bdf0-98a900d3986d/tool-results/bodzkpo6v.txt",
 "allow_large": true
}
````
<details><summary>result, 51905 chars</summary>

````
1	=== __init__.py
2	=== conftest.py
3	     1	from collections.abc import Iterator
4	     2	from datetime import UTC, datetime, timedelta
5	     3	from pathlib import Path
6	     4	
7	     5	import pytest
8	     6	from fastapi.testclient import TestClient
9	     7	
10	     8	from shiftbook import clock
11	     9	from shiftbook.main import app
12	    10	from shiftbook.wire import format_time
13	    11	from tests.support import ENV_TOKEN, NOW, FakeClock, Person, World
14	    12	
15	    13	
16	    14	@pytest.fixture
17	    15	def db_path(tmp_path: Path) -> Path:
18	    16	    return tmp_path / "shiftbook.db"
19	    17	
20	    18	
21	    19	@pytest.fixture
22	    20	def client(db_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[TestClient]:
23	    21	    monkeypatch.setenv("SHIFTBOOK_DB", str(db_path))
24	    22	    monkeypatch.setenv("SHIFTBOOK_TOKEN", ENV_TOKEN)
25	    23	    with TestClient(app) as started:
26	    24	        yield started
27	    25	
28	    26	
29	    27	@pytest.fixture
30	    28	def coordinator_headers() -> dict[str, str]:
31	    29	    return {"Authorization": f"Bearer {ENV_TOKEN}"}
32	    30	
33	    31	
34	    32	@pytest.fixture
35	    33	def fake_clock(monkeypatch: pytest.MonkeyPatch) -> FakeClock:
36	    34	    fake = FakeClock(NOW)
37	    35	    monkeypatch.setattr(clock, "now", fake)
38	    36	    return fake
39	    37	
40	    38	
41	    39	@pytest.fixture
42	    40	def world(client: TestClient, coordinator_headers: dict[str, str], fake_clock: FakeClock) -> World:
43	    41	    def make_person(name: str = "Ada", role: str = "volunteer") -> Person:
44	    42	        response = client.post(
45	    43	            "/people",
46	    44	            json={"name": name, "email": f"{name}@example.org", "role": role},
47	    45	            headers=coordinator_headers,
48	    46	        )
49	    47	        assert response.status_code == 201, response.text
50	    48	        body = response.json()
51	    49	        return Person(body["id"], name, {"Authorization": f"Bearer {body['token']}"})
52	    50	
53	    51	    def make_shift(start: float = 48, hours: float = 2, places: int = 1) -> str:
54	    52	        """A shift starting `start` hours after NOW."""
55	    53	        starts_at: datetime = NOW.astimezone(UTC) + timedelta(hours=start)
56	    54	        response = client.post(
57	    55	            "/shifts",
58	    56	            json={
59	    57	                "title": "Soup",
60	    58	                "starts_at": format_time(starts
... [49405 more characters]
````
</details>

**10. Bash** 
````
cd /work/shiftbook && ursus context SIGNUP --subtree; ursus affected POL-PROMOTE; cat /opt/ursus/docs/constraints.md | head -60
````
<details><summary>result, 25972 chars</summary>

````
# SIGNUP [feature]: Signing up and waiting list

{
  "description": "Taking and giving up places, the waiting list and automatic promotion."
}

Rules: DOM-SHIFT [direct], POL-PROMOTE [direct], DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Depends on: PLATFORM
Contains: DOM-SIGNUP (Signup: place or waiting entry), POL-PROMOTE (Free places go to the waiting list at once), SIGNUP-DROP (Drop out of a shift), SIGNUP-REMOVE (Coordinator takes someone off a shift), SIGNUP-TAKE (Sign up for a shift), SIGNUP-WHO (See who is on a shift)

# DOM-SIGNUP [domain]: Signup: place or waiting entry

{
  "statement": "A signup links one person and one shift and is either `confirmed` (holds a place) or `waiting` (in the shift's queue); a person has at most one signup per shift. The queue is ordered by the time of joining; a waiting person's `position` is 1 plus the number of waiting entries ahead of them, so positions close up when someone leaves. Confirmed people are ordered by the time they got the place. Two shifts overlap when each starts before the other ends; back to back (one ends exactly when the next starts) is not an overlap. Every signup has an identity of its own: when it is removed and the person signs up again, it is a new signup.",
  "verification": [
    {
      "command": "uv run pytest tests/test_dom_signup.py",
      "asserts": [
        "back-to-back shifts can both be confirmed",
        "shifts sharing even one second overlap",
        "positions close up after someone ahead leaves the queue"
      ]
    }
  ]
}

Rules: DOM-SHIFT [inherited], POL-PROMOTE [inherited], DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Within: SIGNUP

# POL-PROMOTE [policy]: Free places go to the waiting list at once

{
  "statement": "After every change (a drop-out, a removal, a deactivation, raising places, an accepted swap, or any change that ends a waiting person's overlap), no shift that has not started has a free place while its queue holds someone whose confirmed shifts do not overlap it. The first such person in queue order becomes confirmed, in the same request and transacti
... [23472 more characters]
````
</details>

**11. Bash** 
````
git status --porcelain --ignored; mkdir .audit-tmp && cp -r pyproject.toml uv.lock .python-version shiftbook tests specgraph .audit-tmp/ && cd .audit-tmp && uv sync -q 2>&1 | tail -3
for f in fnd_app dec_clock dec_store dec_errors dec_api dec_auth dec_newcomers dom_person dom_shift dom_signup pol_promote signup_take signup_who signup_drop signup_remove dec_dropout people_add shifts_plan; do echo "== $f: $(uv run pytest -q -p no:cacheprovider tests/test_$f.py 2>&1 | tail -1)"; done
uv run pytest -q 2>&1 | tail -3; uv run ruff check . ; uv run ruff format --check .; uv run mypy
````
<details><summary>result, 1409 chars</summary>

````
!! .claude/
== fnd_app: 6 passed, 1 warning in 0.57s
== dec_clock: 2 passed, 1 warning in 0.03s
== dec_store: 3 passed, 1 warning in 0.22s
== dec_errors: 11 passed, 1 warning in 0.09s
== dec_api: 20 passed, 1 warning in 0.16s
== dec_auth: 8 passed, 1 warning in 0.07s
== dec_newcomers: 2 passed, 1 warning in 0.04s
== dom_person: 12 passed, 1 warning in 0.11s
== dom_shift: 7 passed, 1 warning in 0.06s
== dom_signup: 4 passed, 1 warning in 0.12s
== pol_promote: 8 passed, 1 warning in 0.28s
== signup_take: 11 passed, 1 warning in 0.84s
== signup_who: 4 passed, 1 warning in 0.14s
== signup_drop: 4 passed, 1 warning in 0.08s
== signup_remove: 5 passed, 1 warning in 0.12s
== dec_dropout: 5 passed, 1 warning in 0.13s
== people_add: 5 passed, 1 warning in 0.06s
== shifts_plan: 3 passed, 1 warning in 0.03s

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
120 passed, 1 warning in 2.53s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
31 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 31 source files
````
</details>

I'm auditing in a throwaway copy of the repo. All existing tests, lint and type checks pass, so next I'm breaking rules on purpose to see whether the tests notice, and probing edge cases.


**12. Bash** 
````
cat > mutate.py <<'EOF'
import subprocess, pathlib
def M(node, test, file, old, new, label):
    p = pathlib.Path("shiftbook")/file; s = p.read_text()
    assert s.count(old) >= 1, label
    p.write_text(s.replace(old, new, 1))
    try:
        def run(a):
            r = subprocess.run([".venv/bin/python","-m","pytest","-q","-p","no:cacheprovider",*a],capture_output=True,text=True,timeout=120)
            return "caught" if r.returncode else "SURVIVED"
        own = run([f"tests/test_{t}.py" for t in test.split()])
        print(f"{node:14} {label:55} own={own}" + ("" if own=="caught" else f" full={run([])}"))
    finally: p.write_text(s)
S="signups.py"
M("POL-PROMOTE","pol_promote",S,"ORDER BY starts_at, id","ORDER BY id","shift order by id only")
M("POL-PROMOTE","pol_promote",S,'"ORDER BY joined_seq",\n            (shift["id"],)','"ORDER BY joined_seq DESC",\n            (shift["id"],)',"queue order reversed")
M("POL-PROMOTE","pol_promote",S,"            if not _overlaps_confirmed(conn, entry","            if True or not _overlaps_confirmed(conn, entry","overlap ignored on promotion")
M("POL-PROMOTE","pol_promote",S,"WHERE starts_at > ? AND","WHERE ? IS NOT NULL AND","started shifts promoted")
M("POL-PROMOTE","pol_promote",S,"WHERE starts_at > ? AND","WHERE starts_at >= ? AND","boundary starts_at==now promotes")
M("POL-PROMOTE","pol_promote",S,"(format_time(clock.now()),),","(format_time(clock.now() + timedelta(hours=24)),),","no promotion in last 24h")
M("SIGNUP-TAKE","signup_take",S,'<= clock.now():\n            raise','< clock.now():\n            raise',"started boundary")
M("SIGNUP-TAKE","signup_take",S,'return taken < int','return taken <= int',"overbook by one")
M("SIGNUP-TAKE","signup_take","db.py",'conn.execute("BEGIN IMMEDIATE")','conn.execute("BEGIN")',"BEGIN instead of IMMEDIATE (store)")
M("DEC-STORE","dec_store","db.py",'conn.execute("BEGIN IMMEDIATE")','conn.execute("BEGIN")',"BEGIN deferred")
M("DEC-STORE","dec_store","db.py","timeout=30","timeout=0.001","busy timeout tiny")
M("DOM-SIGNUP","dom_signup",S,"shifts.starts_at < ? AND ? < shifts.ends_at","shifts.starts_at <= ? AND ? <= shifts.ends_at","back-to-back overlaps")
M("SIGNUP-WHO","signup_who",S,"ORDER BY confirmed_seq, joined_seq","ORDER BY joined_seq","confirmed listed by join order")
M("SIGNUP-WHO","signup_who",S,"ORDER BY confirmed_seq, joined_seq","ORDER BY confirmed_seq","waiting order unspecified")
M("SIGNUP-WHO","signup_who",S,"ORDER BY confirmed_seq, joined_seq","ORDER BY confirmed_seq, joined_seq DESC","waiting order reversed")
M("SIGNUP-DROP","signup_drop dec_dropout",S,"<= timedelta(hours=24)","< timedelta(hours=24)","24h boundary")
M("SIGNUP-DROP","signup_drop",S,"            raise not_found(\"You are not signed up","            return\n            raise not_found(\"You are not signed up","no-signup gives 204")
M("SIGNUP-REMOVE","signup_remove",S,"        _delete(conn, signup)\n\n\n@router.get","        _delete(conn, signup) if signup['confirmed_seq'] else None
... [2055 more characters]
````
<details><summary>result, 2895 chars</summary>

````
POL-PROMOTE    shift order by id only                                  own=SURVIVED full=SURVIVED
POL-PROMOTE    queue order reversed                                    own=caught
POL-PROMOTE    overlap ignored on promotion                            own=caught
POL-PROMOTE    started shifts promoted                                 own=caught
POL-PROMOTE    boundary starts_at==now promotes                        own=caught
POL-PROMOTE    no promotion in last 24h                                own=caught
SIGNUP-TAKE    started boundary                                        own=caught
SIGNUP-TAKE    overbook by one                                         own=caught
SIGNUP-TAKE    BEGIN instead of IMMEDIATE (store)                      own=caught
DEC-STORE      BEGIN deferred                                          own=caught
DEC-STORE      busy timeout tiny                                       own=caught
DOM-SIGNUP     back-to-back overlaps                                   own=caught
SIGNUP-WHO     confirmed listed by join order                          own=caught
SIGNUP-WHO     waiting order unspecified                               own=caught
SIGNUP-WHO     waiting order reversed                                  own=caught
SIGNUP-DROP    24h boundary                                            own=caught
SIGNUP-DROP    no-signup gives 204                                     own=caught
SIGNUP-REMOVE  waiting entry not removed                               own=caught
DEC-AUTH       deactivated accepted                                    own=caught
DEC-AUTH       non constant-time compare                               own=SURVIVED full=SURVIVED
DEC-AUTH       token not from token_urlsafe(32)                        own=SURVIVED full=SURVIVED
DEC-API        U+2029 allowed                                          own=SURVIVED full=SURVIVED
DEC-API        unknown fields ignored                                  own=SURVIVED full=caught
DEC-API        surrogate email allowed                                 own=SURVIVED full=SURVIVED
DEC-ERRORS     405 not mapped                                          own=caught
DOM-PERSON     email limit 255                                         own=caught
DOM-SHIFT      12h+1s                                                  own=caught
DOM-SHIFT      places 1001                                             own=caught
DEC-CLOCK      take uses wall clock                                    own=caught
DEC-CLOCK      drop uses wal
... [395 more characters]
````
</details>

**13. Bash** 
````
cat > probe.py <<'EOF'
import os, json, sys, tempfile, sqlite3
os.environ["SHIFTBOOK_DB"]=tempfile.mktemp(dir="."); os.environ["SHIFTBOOK_TOKEN"]=sys.argv[1] if len(sys.argv)>1 else "envtok"
from fastapi.testclient import TestClient
from shiftbook.main import app
H={"Authorization":"Bearer envtok"}
def show(label,r): print(f"{label:40} {r.status_code} {r.text[:230]}")
with TestClient(app, raise_server_exceptions=False) as c:
    J=H|{"Content-Type":"application/json"}
    P={"name":"A","email":"a@x.org","role":"volunteer"}
    V={"Authorization":"Bearer "+c.post("/people",json=P,headers=H).json()["token"]}
    S={"title":"S","starts_at":"2099-01-01T10:00:00Z","ends_at":"2099-01-01T11:00:00Z","places":3}
    sid=c.post("/shifts",json=S,headers=H).json()["id"]
    show("surrogate field name", c.post("/people",content=json.dumps(P|{"\ud800":1}),headers=J))
    show("surrogate field name on signup", c.post(f"/shifts/{sid}/signup",content='{"\\ud800":1}',headers=V|{"Content-Type":"application/json"}))
    show("token as field name", c.post("/people",json=P|{"envtok":1},headers=H))
    show("surrogate email", c.post("/people",content=json.dumps(P|{"email":"a\ud800@x.org"}),headers=J))
    show("email with newline", c.post("/people",json=P|{"email":"b\nc@x.org"},headers=H))
    show("24:00 time", c.post("/shifts",json=S|{"starts_at":"2099-01-01T24:00:00Z","ends_at":"2099-01-02T01:00:00Z"},headers=H))
    for label,kw in [("text/plain body with field",dict(content='{"x":1}',headers=V|{"Content-Type":"text/plain"})),
                     ("no content-type body with field",dict(content='{"x":1}',headers=V)),
                     ("form body",dict(data={"x":"1"},headers=V)),
                     ("body []",dict(content='[]',headers=V|{"Content-Type":"application/json"})),
                     ("body null",dict(content='null',headers=V|{"Content-Type":"application/json"}))]:
        show(label, c.post(f"/shifts/{sid}/signup",**kw)); c.delete(f"/shifts/{sid}/signup",headers=V)
    c.post(f"/shifts/{sid}/signup",headers=V)
    show("DELETE with body field", c.request("DELETE",f"/shifts/{sid}/signup",content='{"x":1}',headers=V|{"Content-Type":"application/json"}))
    show("bad json, no auth", c.post("/people",content="{",headers={"Content-Type":"application/json"}))
    show("HEAD people", c.head(f"/shifts/{sid}/people",headers=H))
    show("redoc", c.get("/redoc"))
EOF
.venv/bin/python probe.py 2>&1 | grep -v -i warn
cat > probe2.py <<'EOF'
import os,tempfile
os.environ["SHIFTBOOK_DB"]=tempfile.mktemp(dir="."); os.environ["SHIFTBOOK_TOKEN"]="clé-secret"
from fastapi.testclient import TestClient
from shiftbook.main import app
with TestClient(app) as c:
    for enc in ("utf-8","latin-1"):
        print(enc, c.get("/shifts/x/people",headers={"Authorization":"Bearer clé-secret".encode(enc)}).status_code)
EOF
.venv/bin/python probe2.py
python3 - <<'EOF'
import subprocess,pathlib
p=pathlib.Path("shiftbook/signups.py");s=p.read_text()
p.write_text(s.replace("ORDER 
... [281 more characters]
````
<details><summary>result, 2970 chars</summary>

````
  from starlette.testclient import TestClient as TestClient  # noqa
surrogate field name                     422 {"error":{"code":"invalid","message":"The request is invalid (body: Input should be a valid string, unable to parse raw data as a unicode string)."}}
surrogate field name on signup           422 {"error":{"code":"invalid","message":"The request is invalid (body: Input should be a valid string, unable to parse raw data as a unicode string)."}}
token as field name                      422 {"error":{"code":"invalid","message":"The request is invalid (body.envtok: Extra inputs are not permitted)."}}
surrogate email                          422 {"error":{"code":"invalid","message":"The request is invalid (body.email: Value error, 'utf-8' codec can't encode character '\\ud800' in position 1: surrogates not allowed)."}}
email with newline                       201 {"id":"2f3ebdf24d8143b4a1fd6fde97407bf4","name":"A","email":"b\nc@x.org","role":"volunteer","active":true,"token":"smRD46abDAyh2IvD6M4dPrAhhx-q6QBo8lBU-YIilN8"}
24:00 time                               422 {"error":{"code":"invalid","message":"The request is invalid (body.starts_at: Value error, hour must be in 0..23)."}}
text/plain body with field               422 {"error":{"code":"invalid","message":"The request is invalid (body: Input should be a valid dictionary or object to extract fields from)."}}
no content-type body with field          422 {"error":{"code":"invalid","message":"The request is invalid (body: Input should be a valid dictionary or object to extract fields from)."}}
form body                                422 {"error":{"code":"invalid","message":"The request is invalid (body: Input should be a valid dictionary or object to extract fields from)."}}
body []                                  422 {"error":{"code":"invalid","message":"The request is invalid (body: Input should be a valid dictionary or object to extract fields from)."}}
body null                                201 {"id":"5c437450528548a38428f2bdf01b5bed","shift_id":"6655f6bd3cc448039285471e0a57c0c3","person_id":"8e43811a997d4e1cbba7ffff0a9fde2e","status":"confirmed"}
DELETE with body field                   204 
bad json, no auth                        422 {"error":{"code":"invalid","message":"The request is invalid (body.1: JSON decode error)."}}
HEAD people                              404 
redoc                                    200 
    <!DOCTYPE html>
    <html>
    <head>
    <title>Shiftbook - ReDoc</ti
... [470 more characters]
````
</details>

**14. Bash** 
````
cat > raw.py <<'EOF'
import os,subprocess,socket,time,sys
env=os.environ|{"SHIFTBOOK_DB":"raw.db","SHIFTBOOK_TOKEN":"clé-secret"}
p=subprocess.Popen([".venv/bin/uvicorn","shiftbook.main:app","--port","8765","--log-level","critical"],env=env)
try:
    time.sleep(2)
    for enc in ("utf-8","latin-1"):
        s=socket.create_connection(("127.0.0.1",8765))
        s.sendall(b"GET /shifts/x/people HTTP/1.1\r\nHost: x\r\nConnection: close\r\nAuthorization: Bearer "+"clé-secret".encode(enc)+b"\r\n\r\n")
        print(enc, s.recv(200).split(b"\r\n")[0])
finally: p.terminate(); p.wait()
EOF
.venv/bin/python raw.py
````
<details><summary>result, 68 chars</summary>

````
utf-8 b'HTTP/1.1 401 Unauthorized'
latin-1 b'HTTP/1.1 404 Not Found'
````
</details>

**15. Bash** 
````
python3 - <<'EOF'
import subprocess,pathlib
p=pathlib.Path("shiftbook/signups.py");s=p.read_text()
p.write_text(s.replace("ORDER BY starts_at, id","ORDER BY starts_at"))
try:
    r=subprocess.run([".venv/bin/python","-m","pytest","-q","-p","no:cacheprovider"],capture_output=True,text=True);print(r.stdout.splitlines()[-1])
finally:p.write_text(s)
EOF
cd /work/shiftbook && rm -rf .audit-tmp && git status --porcelain --ignored && ursus check --strict
cat > /work/handoff/worklog.md <<'EOF'
# Work log: SIGNUP audit

- **Partly built project** (minor). Tried: scope the audit with `ursus context SIGNUP --subtree`. Happened: PEOPLE-DEACT and SHIFTS-CHANGE carry `metadata.notes` "Built with the signup unit" but sit in other features, so the subtree does not show them; found only by reading the raw node files (`ursus affected POL-PROMOTE` lists them, without the note). Wanted: a way to see what belongs to a build unit, or the skill saying to check `affected` for nodes outside the area. Did: reported them separately.
- **Verdict vocabulary** (minor). Tried: give every node the two verdicts of step 3. Happened: no verdict for "not built yet", and none for a claim that holds only partly because its route does not exist (POL-PROMOTE deactivation and raising places, DEC-AUTH `GET /people`). Wanted: a "not built / cannot be checked yet" verdict. Did: added it in words.
- **Mutation checks** (minor). Tried: "break it and see" from step 3. Happened: one mutation (promotion order `ORDER BY id`) survived a single run but was caught in 21 of 30, because ids are random. Wanted: the docs to say a surviving or caught mutation may be nondeterministic. Did: repeated the run.
EOF
````
<details><summary>result, 71 chars</summary>

````
120 passed, 1 warning in 2.73s
!! .claude/
ok: 0 error(s), 0 warning(s)
````
</details>

## SIGNUP audit

SIGNUP mostly matches the graph. I found two small places where the code breaks a platform rule, one question about DELETE bodies, and several verifications that would not notice a broken rule. All 120 tests, ruff, mypy and `ursus check --strict` pass, and every verification command for the nodes below runs green.

I covered the 6 SIGNUP nodes, the decisions and domains that bind them, and what they depend on (18 nodes).

| Node | Claims | Verification | Evidence |
|---|---|---|---|
| SIGNUP-TAKE | hold (see open case 1) | good | broken rules in `shiftbook/signups.py` were caught |
| SIGNUP-WHO | hold | good | ordering mutations caught |
| SIGNUP-DROP | hold | good | 24-hour boundary and missing-signup mutations caught |
| SIGNUP-REMOVE | hold | good | leaving a waiting entry in place was caught |
| DOM-SIGNUP | hold | good | back-to-back treated as overlap was caught |
| DEC-DROPOUT | hold | good | `signups.py:169-177`, `tests/test_dec_dropout.py` |
| POL-PROMOTE | hold where a route exists | **weak** | see W1 |
| DEC-CLOCK | hold | good | the drop-out path is only caught by other test files |
| DEC-STORE | hold | good | deferred `BEGIN` and tiny busy timeout caught |
| DEC-ERRORS | **one code bug** | **weak** | B2; nothing tests "never contains a token" |
| DEC-API | **unclear for DELETE** | **weak** | Q1, W2 |
| DEC-AUTH | **one code bug**; `GET /people` not built | **weak** | B1, W3 |
| DEC-NEWCOMERS | hold | **weak** | no assert or general test for "messages say what to do" |
| DOM-SHIFT | hold | good | 12h+1s and 1001 places caught |
| DOM-PERSON | hold | good | 255-character email limit caught |
| SHIFTS-PLAN | hold | **weak** | W4 |
| PEOPLE-ADD | hold | good | letting a volunteer add people was caught |
| FND-APP | hold | good | accepting an empty variable was caught |

### Code against spec
Which side is wrong is your call; these are my recommendations.

- **B1, DEC-AUTH: a non-ASCII `SHIFTBOOK_TOKEN` fails for UTF-8 clients.** The node says the token "always works". On a real uvicorn server with `clé-secret`, sending it as UTF-8 gave 401; only latin-1 bytes got through (`auth.py:43`). I'd either refuse such a token at startup or compare the raw bytes, and say which in the node.
- **B2, DEC-ERRORS: an error message can repeat a token.** Sending `{"envtok": 1}` as an extra field answers `body.envtok: Extra inputs are not permitted` (`errors.py:37-39`). It needs a client to use its token as a field name, so the risk is low. I'd fix the code.
- **Q1, DEC-API: DELETE ignores unknown body fields.** `DELETE /shifts/{id}/signup` with `{"x":1}` answers 204, though "unknown fields in a request body are invalid". I'd reword the node to say routes without a body ignore one, unless you want them refused.

### Weak verifications
- **W1, POL-PROMOTE:**
  - Ordering only by `id` instead of `starts_at, id` was caught in 21 of 30 runs, because ids are random.
  - Dropping the `id` tie-break passes the whole suite.
  - Deactivation and raising places have no routes, so their tests edit the database directly (`tests/test_pol_promote.py:30-48`).
- **W2, DEC-API:** allowing U+2029 in names, or lone surrogates in emails, passes the whole suite. Ignoring unknown fields passes this node's tests and is caught only elsewhere.
- **W3, DEC-AUTH:**
  - The assert "GET /people on a fresh database is an empty list" has no test, because the route does not exist. The test counts database rows instead.
  - Replacing `token_urlsafe(32)` or the constant-time comparison also passes the whole suite.
- **W4, SHIFTS-PLAN:** it asserts "an invalid duration or places is 422", but `tests/test_shifts_plan.py` only tries `places: 0`. Duration is tested only under DOM-SHIFT.

### Not built, though the graph ties them to signup
PEOPLE-DEACT and SHIFTS-CHANGE both say "Built with the signup unit" in their notes. Neither has a route or its test file, so their verifications cannot run. Either they are still owed or the notes are out of date; please confirm which.

### Cases the nodes leave open
1. `POST .../signup` with the body `null` is accepted (201). SIGNUP-TAKE only mentions no body and `{}`.
2. An email containing a line break (`b\nc@x.org`) is accepted. DOM-PERSON does not forbid it.
3. For when PEOPLE-DEACT is built: the token is checked before the write transaction starts (`auth.py:45`). A signup sent at the same moment as a deactivation could still go through. I found this by reading the code; it cannot be triggered yet.

I changed nothing in the repository; the deliberate breakages ran in a temporary copy that I deleted. The work log is in `/work/handoff/worklog.md`.
