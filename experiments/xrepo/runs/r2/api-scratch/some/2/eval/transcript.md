# 2 / eval


**1. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/2; ls -R . | head -50; cat /home/user/ursus/experiments/xrepo/cases/api-scratch/request.md /home/user/ursus/experiments/xrepo/cases/api-scratch/requirements.json; ls /home/user/ursus/experiments/xrepo/cases/api-scratch/accept/; cat checks.json */result.json
````
<details><summary>result, 17755 chars</summary>

````
.:
accept
briefs
build
change.patch
checks-0.json
checks.json
dirty.txt
done
eval
graph
log.txt
skill
suite.log

./accept:
out.log
out.xml

./briefs:
some.md

./build:
prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
ursus-calls.jsonl
worklog.md

./eval:
prompt.md
stderr.log
stream.jsonl

./graph:
graph.json
nodes

./graph/nodes:
behaviors
decisions
domains
features
foundations
layers
policies

./graph/nodes/behaviors:
# Shiftbook: volunteer shifts for the neighbourhood kitchen

Our kitchen runs on volunteers and a paper calendar that nobody can read any more. Build **Shiftbook**, an HTTP service that replaces it.

Setup: Python with FastAPI, dependencies managed with `uv`, data in a single SQLite file. The app must be importable as `shiftbook.main:app`. The database path comes from the environment variable `SHIFTBOOK_DB` and the first coordinator's token from `SHIFTBOOK_TOKEN`; both are read when the app starts up, and the app creates its tables itself. All times are ISO 8601 in UTC with `Z`.

**People.** Everyone has a personal token and sends it as `Authorization: Bearer <token>`. The token from the environment always works and acts as a coordinator. Coordinators add people with `POST /people` (`name`, `email`, `role`: `volunteer` or `coordinator`); the answer contains the new person's `token`, which is never shown again. The same email can't be used twice, however it is capitalised. `GET /people` lists everyone, for coordinators only. `POST /people/{id}/deactivate` is for people who leave: their token stops working and their places in future shifts become free.

**Shifts.** Coordinators plan shifts with `POST /shifts` (`title`, `starts_at`, `ends_at`, `places`). A shift lasts at most twelve hours and has at least one place. Everyone signed in sees them with `GET /shifts`, earliest first, optionally limited with `from` and `to` (shifts starting at or after `from` and before `to`). Each shift says how many places are `taken` and how many people are `waiting`. Coordinators change `title` and `places` with `PATCH /shifts/{id}`; there can't be fewer places than are taken.

**Signing up.** `POST /shifts/{id}/signup` takes a place and answers 201 with `status` `confirmed`. When the shift is full, the person goes on the waiting list instead: `status` `waiting` and their `position`, starting at 1. Nobody signs up twice for the same shift, for a shift that has started, or for two shifts that overlap; two shifts back to back are fine. `GET /shifts/{
... [15255 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/api-scratch/some/2/w; git status --short; git log --stat; ls -a; ls specgraph
````
<details><summary>result, 7506 chars</summary>

````
commit 2e7cc82a4361ae8e10edbd1d42f36bdf1a4c23e3
Author: Dev <dev@localhost>
Date:   Tue Dec 22 18:57:43 2026 +0000

    Build signup and waiting list on a new service platform
    
    Adds SIGNUP (take, see, drop, remove, automatic promotion) together with what
    it cannot work without: the platform, PEOPLE-ADD and SHIFTS-PLAN.
    
    PEOPLE-DEACT and SHIFTS-CHANGE are not built. Their routes must change data
    inside signups.change() so that promotion happens; POL-PROMOTE's deactivation
    and raised-places cases are tested at that level only. DEC-AUTH's GET /people
    assert is checked against the people table, as PEOPLE-LIST is not built.
    
    Open decisions:
    - POST signup refuses a body with fields; alternative: ignore it (SIGNUP-TAKE)
    - U+2028/U+2029 and lone surrogates are invalid text; alternative: accept U+2028/9 (DEC-API)
    - uvicorn, ruff and mypy are dependencies; alternative: none of them (FND-APP)
    - PEOPLE-DEACT and SHIFTS-CHANGE left out despite their "built with the signup unit" notes;
      alternative: build them now (POL-PROMOTE verification)
    
    Spec: SIGNUP-TAKE, SIGNUP-WHO, SIGNUP-DROP, SIGNUP-REMOVE, POL-PROMOTE, DOM-SIGNUP, DOM-SHIFT, DOM-PERSON, PEOPLE-ADD, SHIFTS-PLAN, FND-APP, DEC-CLOCK, DEC-STORE, DEC-ERRORS, DEC-API, DEC-AUTH, DEC-NEWCOMERS, DEC-DROPOUT

 .gitignore                                 |   3 +
 .python-version                            |   1 +
 pyproject.toml                             |  31 ++
 shiftbook/__init__.py                      |   0
 shiftbook/auth.py                          |  75 ++++
 shiftbook/clock.py                         |   7 +
 shiftbook/db.py                            |  61 +++
 shiftbook/errors.py                        |  59 +++
 shiftbook/main.py                          |  30 ++
 shiftbook/people.py                        |  67 ++++
 shiftbook/shifts.py                        |  69 ++++
 shiftbook/signups.py                       | 213 ++++++++++
 shiftbook/wire.py                          |  42 ++
 specgraph/nodes/behaviors/SIGNUP-TAKE.json |   6 +-
 specgraph/nodes/decisions/DEC-API.json     |   5 +-
 specgraph/nodes/foundations/FND-APP.json   |   2 +-
 tests/__init__.py                          |   0
 tests/conftest.py                          |  67 ++++
 tests/support.py                           |  76 ++++
 tests/test_dec_api.py                      |  86 ++++
 tests/test_dec_auth.py  
... [5006 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/api-scratch/some/2/w; cat shiftbook/*.py pyproject.toml .gitignore
````
<details><summary>result, 20767 chars</summary>

````
"""Bearer tokens: who is asking, and what they may do."""

import hashlib
import secrets
from dataclasses import dataclass
from typing import Annotated

from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from shiftbook.db import Database
from shiftbook.errors import ApiError

_bearer = HTTPBearer(auto_error=False)


@dataclass(frozen=True)
class Caller:
    person_id: str | None  # None for the environment token, which is not a person
    role: str


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def database(request: Request) -> Database:
    db = request.app.state.db
    assert isinstance(db, Database)
    return db


Db = Annotated[Database, Depends(database)]


def signed_in(
    request: Request,
    db: Db,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)],
) -> Caller:
    if credentials is not None:
        token = credentials.credentials
        if secrets.compare_digest(token.encode(), request.app.state.token.encode()):
            return Caller(None, "coordinator")
        with db.connect() as conn:
            row = conn.execute(
                "SELECT id, role FROM people WHERE token_hash = ? AND active",
                (hash_token(token),),
            ).fetchone()
        if row is not None:
            return Caller(row["id"], row["role"])
    raise ApiError(401, "unauthorized", "Send a valid token as `Authorization: Bearer <token>`.")


SignedIn = Annotated[Caller, Depends(signed_in)]


def coordinator(caller: SignedIn) -> Caller:
    if caller.role != "coordinator":
        raise ApiError(403, "forbidden", "Only a coordinator can do this; ask one of them.")
    return caller


def own_person_id(caller: SignedIn) -> str:
    if caller.person_id is None:
        raise ApiError(
            403,
            "forbidden",
            "The environment token is not a person; add yourself with POST /people "
            "and use the token you get.",
        )
    return caller.person_id


OwnPersonId = Annotated[str, Depends(own_person_id)]
"""The one source of the current time. Call it as `clock.now()` so that tests can replace it."""

from datetime import UTC, datetime


def now() -> datetime:
    return datetime.now(UTC)
"""SQLite access. All state is in one file; every change is one serialised transaction."""

import sqlite3
from collections.abc import Iterator
from contextlib import closing, contextmanager

S
... [18267 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/2; cat briefs/some.md; cat /home/user/ursus/experiments/xrepo/cases/api-scratch/accept/test_accept.py
````
<details><summary>result, 2011 chars</summary>

````
<persisted-output>
Output too large (34.1KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-scratch-some-2/04b29f57-c812-49bc-ae43-681c70c7a093/tool-results/boo5vqe21.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**5. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/2; cat build/prompt.md build/worklog.md; cat build/ursus-calls.jsonl | cut -c1-600; cat skill/prompt.md skill/worklog.md; cat skill/ursus-calls.jsonl | cut -c1-600
````
<details><summary>result, 2257 chars</summary>

````
<persisted-output>
Output too large (35.6KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-scratch-some-2/04b29f57-c812-49bc-ae43-681c70c7a093/tool-results/breosqx3e.txt

Preview (first 2KB):
You are a developer on the project in the current directory. Build only these features for now: SIGNUP. The rest of the product comes later. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. There is no code yet.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: `uv` with Python 3.13 and network access to PyPI.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (SIGNUP):

# SIGNUP [feature]: Signing up and waiting list

{
  "description": "Taking and giving up places, the waiting list and automatic promotion."
}

Rules: DOM-SHIFT [direct], POL-PROMOTE [direct], DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Depends on: PLATFORM
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-scratch-some-2/04b29f57-c812-49bc-ae43-681c70c7a093/tool-results/boo5vqe21.txt"
}
````
<details><summary>result, 37157 chars</summary>

````
1	# SIGNUP [feature]: Signing up and waiting list
2	
3	{
4	  "description": "Taking and giving up places, the waiting list and automatic promotion."
5	}
6	
7	Rules: DOM-SHIFT [direct], POL-PROMOTE [direct], DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
8	Depends on: PLATFORM
9	Contains: DOM-SIGNUP (Signup: place or waiting entry), POL-PROMOTE (Free places go to the waiting list at once), SIGNUP-DROP (Drop out of a shift), SIGNUP-REMOVE (Coordinator takes someone off a shift), SIGNUP-TAKE (Sign up for a shift), SIGNUP-WHO (See who is on a shift)
10	
11	# DOM-SIGNUP [domain]: Signup: place or waiting entry
12	
13	{
14	  "statement": "A signup links one person and one shift and is either `confirmed` (holds a place) or `waiting` (in the shift's queue); a person has at most one signup per shift. The queue is ordered by the time of joining; a waiting person's `position` is 1 plus the number of waiting entries ahead of them, so positions close up when someone leaves. Confirmed people are ordered by the time they got the place. Two shifts overlap when each starts before the other ends; back to back (one ends exactly when the next starts) is not an overlap. Every signup has an identity of its own: when it is removed and the person signs up again, it is a new signup.",
15	  "verification": [
16	    {
17	      "command": "uv run pytest tests/test_dom_signup.py",
18	      "asserts": [
19	        "back-to-back shifts can both be confirmed",
20	        "shifts sharing even one second overlap",
21	        "positions close up after someone ahead leaves the queue"
22	      ]
23	    }
24	  ]
25	}
26	
27	Rules: DOM-SHIFT [inherited], POL-PROMOTE [inherited], DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
28	Within: SIGNUP
29	
30	# POL-PROMOTE [policy]: Free places go to the waiting list at once
31	
32	{
33	  "statement": "After every change (a drop-out, a removal, a deactivation, raising places, an accepted swap, or any change that ends a waiting person's overlap), no shift that has not started has a free place while its queue holds someone whose confirmed shifts do not overlap it.
... [34657 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/2; cat build/worklog.md; echo ----; cat build/ursus-calls.jsonl | cut -c1-400; echo ---SKILL; cat skill/prompt.md skill/worklog.md; cat skill/ursus-calls.jsonl | cut -c1-400
````
<details><summary>result, 11490 chars</summary>

````
# Work log: SIGNUP

- **POL-PROMOTE verification vs. scope** (major). It asserts that deactivation and raising places promote, but those routes are PEOPLE-DEACT and SHIFTS-CHANGE, outside SIGNUP (their `metadata.notes` say "built with the signup unit"; the task says SIGNUP only). Wanted: one consistent scope. Source: own assumption (the task wins). Did: no routes; put promotion into the one transaction wrapper every signup-affecting change goes through (`signups.change`), and tested the two cases by making the data change inside it. The two routes are therefore not proven.
- **Dependencies have no code** (minor). The brief lists PEOPLE-ADD, SHIFTS-PLAN and PLATFORM as things to rely on, with one line each for the first two. Source: elsewhere in the graph (`ursus context PEOPLE-ADD SHIFTS-PLAN`, `ursus context PLATFORM --subtree`). Did: built them.
- **DEC-AUTH assert needs GET /people** (minor). "GET /people on a fresh database is an empty list" needs PEOPLE-LIST, which is out of scope. Source: own assumption. Did: the test counts the rows of the people table instead.
- **No lint or type check in the repository** (minor). Source: own assumption. Did: added ruff and mypy (strict), recorded in FND-APP.
- **uv picked Python 3.14** (minor). The workstation is described as 3.13. Did: added `.python-version`.
- **FND-APP names httpx, Starlette deprecates it for its TestClient** (minor). Source: the graph. Did: kept httpx; the test run shows one deprecation warning.
- **DEC-API on a route without a body** (minor). "Unknown fields in a request body are invalid" does not say what POST /shifts/{id}/signup does with a body. Source: own assumption. Did: fields are 422; recorded in SIGNUP-TAKE.
- **DEC-API "line breaks"** (minor). Silent on U+2028/U+2029 and lone surrogates (which would otherwise end as a 500). Source: own assumption. Did: refused; recorded in DEC-API.
- **`ursus sync --code PATH...`** (minor). The ursus-implement skill's form `--code shiftbook tests` reads `tests` as a git range and fails with a git usage error. Source: `ursus sync --help` (the flag is repeated). Did: `ursus sync --code shiftbook --code tests`, which is ok.
----
{"argv": ["--help"], "exit": 0, "ms": 1, "stdout_bytes": 1902, "stdout_head": "Validate, inspect and edit a spec graph (graph.json + nodes/)\n\nUsage: ursus [OPTIONS] <COMMAND>\n\nCommands:\n  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings\n  show      A node and its neighbours (links out and in)\n  search   
... [8990 more characters]
````
</details>

**8. Bash** 
````
cat /home/user/ursus/experiments/xrepo/cases/api-scratch/accept/test_accept.py
````
<details><summary>result, 13169 chars</summary>

````
import importlib, re, sqlite3
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import pytest
from fastapi.testclient import TestClient

C = {"Authorization": "Bearer first-token"}
NOW = datetime.now(timezone.utc).replace(microsecond=0, second=0, minute=0) + timedelta(hours=1)
z = lambda d: d.strftime("%Y-%m-%dT%H:%M:%SZ")
at = lambda h: NOW + timedelta(hours=h)
some = pytest.mark.some


@pytest.fixture
def path(tmp_path): return tmp_path / "s.db"


@pytest.fixture
def c(path, monkeypatch):
    monkeypatch.setenv("SHIFTBOOK_DB", str(path)); monkeypatch.setenv("SHIFTBOOK_TOKEN", "first-token")
    with TestClient(importlib.import_module("shiftbook.main").app, raise_server_exceptions=False) as x: yield x


_n = [0]
def person(c, name="Ann", role="volunteer"):
    _n[0] += 1
    r = c.post("/people", json={"name": name, "email": f"{name}{_n[0]}@example.com", "role": role}, headers=C); assert r.status_code == 201, r.text
    j = r.json(); return type("P", (), dict(id=j["id"], name=name, email=f"{name}{_n[0]}@example.com", h={"Authorization": f"Bearer {j['token']}"}))


def shift(c, h=100, n=2, places=1, title="Soup"):
    r = c.post("/shifts", json={"title": title, "starts_at": z(at(h)), "ends_at": z(at(h + n)), "places": places}, headers=C); assert r.status_code == 201, r.text
    return r.json()["id"]


up = lambda c, s, p: c.post(f"/shifts/{s}/signup", headers=p.h)
out = lambda c, s, p: c.delete(f"/shifts/{s}/signup", headers=p.h)
def who(c, s): j = c.get(f"/shifts/{s}/people", headers=C).json(); return [x["name"] for x in j["confirmed"]], [x["name"] for x in j["waiting"]]
def err(r, status, code):
    assert r.status_code == status, r.text
    b = r.json(); assert set(b) == {"error"} and b["error"]["code"] == code and b["error"]["message"]
def items(r): assert r.status_code == 200, r.text; j = r.json(); return j if isinstance(j, list) else next(v for v in j.values() if isinstance(v, list))
def timeshift(path, sid, hours):
    """Move one shift in time inside the database, whatever its columns are called."""
    with sqlite3.connect(path, timeout=5) as d:
        for (t,) in d.execute("select name from sqlite_master where type='table'").fetchall():
            cols = [x[1] for x in d.execute(f'pragma table_info("{t}")')]
            if "id" not in cols or not {"title"} <= set(cols): continue
            row = d.execute(f'select * from "{t}" where id = ?', (sid,)).fetchone()
            for k, v in zip(cols,
... [10669 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK; export XWORK=$PWD; R="python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/some/2"; $R 'pwd; ls -a . /work /work/accept; git status --short; git log --oneline | cat'
````
<details><summary>result, 427 chars</summary>

````
/work/shiftbook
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
pyproject.toml
shiftbook
specgraph
tests
uv.lock

/work:
.
..
accept
shiftbook

/work/accept:
.
..
test_accept.py
2e7cc82 Build signup and waiting list on a new service platform
fecc3d4 Add Shiftbook spec graph
3055e52 Initial commit
Shell cwd was reset to $XWORK/runs/r2/api-scratch/some/2
````
</details>

**10. Bash** 
````
cd $XWORK/ws/r2/api-scratch/some/2/w; cat tests/conftest.py tests/support.py tests/test_pol_promote.py tests/test_dom_signup.py tests/test_signup_take.py; cat tests/test_dec_errors.py tests/test_dec_auth.py tests/test_dec_api.py tests/test_dec_store.py
````
<details><summary>result, 22965 chars</summary>

````
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from shiftbook import clock
from shiftbook.main import app
from shiftbook.wire import format_time
from tests.support import ENV_TOKEN, NOW, FakeClock, Person, World


@pytest.fixture
def db_path(tmp_path: Path) -> Path:
    return tmp_path / "shiftbook.db"


@pytest.fixture
def client(db_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[TestClient]:
    monkeypatch.setenv("SHIFTBOOK_DB", str(db_path))
    monkeypatch.setenv("SHIFTBOOK_TOKEN", ENV_TOKEN)
    with TestClient(app) as started:
        yield started


@pytest.fixture
def coordinator_headers() -> dict[str, str]:
    return {"Authorization": f"Bearer {ENV_TOKEN}"}


@pytest.fixture
def fake_clock(monkeypatch: pytest.MonkeyPatch) -> FakeClock:
    fake = FakeClock(NOW)
    monkeypatch.setattr(clock, "now", fake)
    return fake


@pytest.fixture
def world(client: TestClient, coordinator_headers: dict[str, str], fake_clock: FakeClock) -> World:
    def make_person(name: str = "Ada", role: str = "volunteer") -> Person:
        response = client.post(
            "/people",
            json={"name": name, "email": f"{name}@example.org", "role": role},
            headers=coordinator_headers,
        )
        assert response.status_code == 201, response.text
        body = response.json()
        return Person(body["id"], name, {"Authorization": f"Bearer {body['token']}"})

    def make_shift(start: float = 48, hours: float = 2, places: int = 1) -> str:
        """A shift starting `start` hours after NOW."""
        starts_at: datetime = NOW.astimezone(UTC) + timedelta(hours=start)
        response = client.post(
            "/shifts",
            json={
                "title": "Soup",
                "starts_at": format_time(starts_at),
                "ends_at": format_time(starts_at + timedelta(hours=hours)),
                "places": places,
            },
            headers=coordinator_headers,
        )
        assert response.status_code == 201, response.text
        return str(response.json()["id"])

    return World(client, coordinator_headers, fake_clock, make_person, make_shift)
"""Helpers shared by the tests."""

from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any, cast

import httpx
from fastapi.testclient import TestClient

ENV_TOKEN = "en
... [20465 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/ws/r2/api-scratch/some/2/w; cat tests/test_dec_dropout.py tests/test_signup_{who,drop,remove}.py tests/test_people_add.py tests/test_shifts_plan.py tests/test_fnd_app.py tests/test_dom_{shift,person}.py tests/test_dec_{newcomers,clock}.py; git diff HEAD~1 -- specgraph
````
<details><summary>result, 22515 chars</summary>

````
from datetime import timedelta

from tests.support import NOW, Person, World, assert_error


def held(world: World, start: float = 48, role: str = "volunteer") -> tuple[str, Person]:
    shift, ada = world.shift(start=start), world.person(role=role)
    assert world.take(shift, ada).status_code == 201
    return shift, ada


def test_24_hour_boundary(world: World) -> None:
    shift, ada = held(world)
    world.clock.time = NOW + timedelta(hours=24)
    message = assert_error(world.drop(shift, ada), 409, "too_late")
    assert "coordinator" in message
    assert world.on(shift) == (["Ada"], [])
    world.clock.time -= timedelta(seconds=1)
    assert world.drop(shift, ada).status_code == 204


def test_started(world: World) -> None:
    shift, ada = held(world)
    world.clock.time = NOW + timedelta(hours=48) - timedelta(seconds=1)
    assert_error(world.drop(shift, ada), 409, "too_late")
    for hours in (48, 100):
        world.clock.time = NOW + timedelta(hours=hours)
        assert_error(world.drop(shift, ada), 409, "started")


def test_waiting_entry_can_always_be_left(world: World) -> None:
    for hours in (47, 49):
        world.clock.time = NOW
        shift = world.shift()
        world.take(shift, world.person(f"Holder{hours}"))
        waiter = world.person(f"Waiter{hours}")
        world.take(shift, waiter)
        world.clock.time = NOW + timedelta(hours=hours)
        assert world.drop(shift, waiter).status_code == 204


def test_coordinator_is_bound_but_can_remove_themself(world: World) -> None:
    shift, carol = held(world, start=12, role="coordinator")
    assert_error(world.drop(shift, carol), 409, "too_late")
    url = f"/shifts/{shift}/signup/{carol.id}"
    assert world.client.delete(url, headers=carol.headers).status_code == 204


def test_promoted_inside_24_hours_is_bound(world: World) -> None:
    shift, ada = held(world, start=12)
    bob = world.person("Bob")
    world.take(shift, bob)
    world.remove(shift, ada.id)
    assert world.on(shift) == (["Bob"], [])
    assert_error(world.drop(shift, bob), 409, "too_late")
from tests.support import World, assert_error


def test_order_of_places_and_of_queue(world: World) -> None:
    first, second = world.shift(start=48), world.shift(start=48)
    ada, bob, cyd, dee = (world.person(n) for n in ("Ada", "Bob", "Cyd", "Dee"))
    world.take(first, ada)
    world.take(second, bob)
    world.take(second, cyd)  # joins before Dee, but is blocked later
    world.take(second, dee)
    assert w
... [20015 more characters]
````
</details>

**12. Bash** 
````
cd $XWORK/ws/r2/api-scratch/some/2/w/specgraph; cat graph.json | head -80; cd nodes; cat behaviors/{PEOPLE*,SHIFTS*,SWAPS-ACCEPT,HOURS*,CALENDAR*,DIGEST*}.json domains/DOM-{PERSON,SWAP}.json features/*.json
````
<details><summary>result, 18498 chars</summary>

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
        "a
... [15998 more characters]
````
</details>

**13. Bash** 
````
cd $XWORK; export XWORK=$PWD; S=$PWD/runs/r2/api-scratch/some/2
cat > /tmp/mut.py <<'EOF'
import pathlib, shutil, subprocess, os
src=pathlib.Path('/work/shiftbook'); d=pathlib.Path('/tmp/mutcopy')
shutil.rmtree(d,ignore_errors=True); shutil.copytree(src,d,ignore=shutil.ignore_patterns('.venv','.git','__pycache__','.pytest_cache'))
def run():
    r=subprocess.run(['uv','run','python','-m','pytest','-q','-p','no:cacheprovider'],cwd=d,capture_output=True,text=True)
    return r.returncode,[l for l in r.stdout.splitlines() if l.startswith(('FAILED','ERROR'))][:8], r.stdout.strip().splitlines()[-1:]
print('base',run())
for n,f,a,b in [
 ('F1','signups.py','"AND shifts.starts_at < ? AND ? < shifts.ends_at"','"AND shifts.starts_at <= ? AND ? <= shifts.ends_at"'),
 ('F2','signups.py','"ORDER BY joined_seq",','"ORDER BY joined_seq DESC",'),
 ('F3','signups.py','if not _overlaps_confirmed(conn, entry["person_id"], shift):','if True:'),
 ('F4','signups.py','timedelta(hours=24)','timedelta(hours=22)'),
 ('F5','people.py','key = new.email.casefold()','key = new.email'),
 ('F6','signups.py','    with change(db) as conn:\n        signup = _find_signup','    with db.write() as conn:\n        signup = _find_signup'),
]:
    p=d/'shiftbook'/f; o=p.read_text(); assert o.count(a)==1,(n,o.count(a)); p.write_text(o.replace(a,b)); print(n,run()); p.write_text(o)
EOF
cat > /tmp/probe.py <<'EOF'
import os,tempfile,json
os.environ.update(SHIFTBOOK_DB=tempfile.mktemp(),SHIFTBOOK_TOKEN='envtok')
from fastapi.testclient import TestClient
from shiftbook.main import app
with TestClient(app,raise_server_exceptions=False) as c:
    C={'Authorization':'Bearer envtok'}; J={**C,'content-type':'application/json'}
    def show(n,r): print(n,r.status_code,r.text[:200])
    show('surrogate-key',c.post('/people',content=b'{"\\ud800":1}',headers=J))
    show('surrogate-role',c.post('/people',content=b'{"name":"a","email":"a@b","role":"\\ud800"}',headers=J))
    show('token-echo',c.post('/people',json={'envtok':1},headers=C))
    p=c.post('/people',json={'name':'A','email':'a@x','role':'volunteer'},headers=C).json(); H={'Authorization':'Bearer '+p['token']}
    s=c.post('/shifts',json={'title':'t','starts_at':'2030-01-01T10:00:00Z','ends_at':'2030-01-01T11:00:00Z','places':1},headers=C).json()['id']
    show('delete-body',c.request('DELETE',f'/shifts/{s}/signup',json={'x':1},headers=H))
    show('null',c.post(f'/shifts/{s}/signup',content=b'null',headers={**H,'content-type':'application/json'}))
    show('newline-email',c.post('/people',json={'name':'B','email':'b\nc@x.org','role':'volunteer'},headers=C))
    show('get-shifts',c.get('/shifts',headers=C))
    show('bigyear',c.post('/shifts',json={'title':'t','starts_at':'9999-12-31T23:00:00Z','ends_at':'9999-12-31T23:30:00Z','places':1},headers=C))
    show('head',c.head('/docs'))
EOF
cp /tmp/mut.py $S/../../../../../mut.py 2>/dev/null; ls ws/r2/api-scratch/some/2
````
<details><summary>result, 95 chars</summary>

````
s
w
Shell cwd was reset to $XWORK/runs/r2/api-scratch/some/2
````
</details>

Requirements and code are read. Next I'm planting the faults in a throwaway copy of the project and probing a few edge cases.


**14. Bash** 
````
cd $XWORK; export XWORK=$PWD; R="python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/some/2"
$R "echo $(base64 -w0 /tmp/mut.py) | base64 -d > /tmp/mut.py; python3 -I /tmp/mut.py"
$R "echo $(base64 -w0 /tmp/probe.py) | base64 -d > /tmp/probe.py; rm -rf /tmp/probecopy; mkdir /tmp/probecopy; cp -r /work/shiftbook/{shiftbook,pyproject.toml,uv.lock} /tmp/probecopy/; cp /tmp/probe.py /tmp/probecopy/; cd /tmp/probecopy; uv run python probe.py 2>&1 | tail -30"
$R 'cd /work/shiftbook; git status --short'
````
<details><summary>result, 3851 chars</summary>

````
base (0, [], ['120 passed, 1 warning in 3.28s'])
F1 (1, ['FAILED tests/test_dom_signup.py::test_back_to_back_is_not_overlap - KeyError:...'], ['1 failed, 119 passed, 1 warning in 3.29s'])
F2 (1, ['FAILED tests/test_pol_promote.py::test_drop_out_promotes_the_first_waiting - ...', 'FAILED tests/test_pol_promote.py::test_raising_places_promotes - AssertionErr...', 'FAILED tests/test_pol_promote.py::test_blocked_person_is_passed_over_and_promoted_once_free'], ['3 failed, 117 passed, 1 warning in 3.49s'])
F3 (1, ['FAILED tests/test_pol_promote.py::test_blocked_person_is_passed_over_and_promoted_once_free', 'FAILED tests/test_pol_promote.py::test_earlier_of_two_overlapping_shifts_wins', 'FAILED tests/test_signup_who.py::test_place_obtained_later_is_listed_later_although_joined_earlier'], ['3 failed, 117 passed, 1 warning in 3.47s'])
F4 (1, ['FAILED tests/test_dec_dropout.py::test_24_hour_boundary - json.decoder.JSONDe...'], ['1 failed, 119 passed, 1 warning in 2.81s'])
F5 (1, ['FAILED tests/test_dom_person.py::test_case_collisions[ada@x.org-ADA@X.ORG] - ...', 'FAILED tests/test_dom_person.py::test_case_collisions[\\xe9lise@x.org-\\xc9LISE@x.org]', 'FAILED tests/test_dom_person.py::test_case_collisions[stra\\xdfe@x.org-STRASSE@x.org]', "FAILED tests/test_people_add.py::test_email_taken - KeyError: 'error'"], ['4 failed, 116 passed, 1 warning in 3.24s'])
F6 (1, ['FAILED tests/test_dec_dropout.py::test_promoted_inside_24_hours_is_bound - As...', 'FAILED tests/test_pol_promote.py::test_removal_promotes - AssertionError: ass...', 'FAILED tests/test_pol_promote.py::test_promotion_inside_24_hours - AssertionE...'], ['3 failed, 117 passed, 1 warning in 3.22s'])
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Using CPython 3.14.6
Creating virtual environment at: .venv
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 28 packages in 64ms
/tmp/probecopy/.venv/lib/python3.14/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
  from starlette.testclient import TestClient as TestClient  # noqa
surrogate-key 422
... [1351 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK; export XWORK=$PWD; R="python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/some/2"
$R 'cd /work/shiftbook; ursus --help; ursus context --help; ursus sync --help; grep -n "sync\|--subtree\|depend\|not built\|build\|verif" .claude/skills/ursus-implement/SKILL.md; grep -n "not built\|verdict\|break\|mutat" .claude/skills/ursus-audit/SKILL.md; echo ---; ursus sync --code shiftbook tests; echo $?; ursus affected POL-PROMOTE; ursus show PEOPLE-DEACT | head -30; ursus context SIGNUP --subtree | grep -n "DEACT\|CHANGE\|DOM-PERSON\|signups.change"; git status --short'
````
<details><summary>result, 8398 chars</summary>

````
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  remove    Delete a node and its place in groups. Refuses while other nodes link to it
  rename    Give a node another id, in its file, the index and every link and pin
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: redundant depends_on, near-duplicates, stale pins; and unconnected islands
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
  -V, --version        Print version
What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once

Usage: ursus context [OPTIONS] <ID>...

Arguments:
  <ID>...  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --subtree        Take each ID with everything it contains
      --json           
  -h, --help           Print help
Fail when a commit changes code (`--code` paths) without changing the spec graph or c
... [5898 more characters]
````
</details>

**16. Bash** 
````
cd $XWORK; export XWORK=$PWD; R="python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/some/2"; grep -n -i "not part\|referenced" runs/r2/api-scratch/some/2/briefs/some.md; $R 'cd /work/shiftbook; grep -rn "not part of this brief\|context" /opt/ursus/docs/*.md | head; grep -rn "sync --code" /opt/ursus/docs .claude; git status --short'
````
<details><summary>result, 2332 chars</summary>

````
156:# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on
/opt/ursus/docs/cli.md:78:### `context`
/opt/ursus/docs/cli.md:81:ursus context ID... [--subtree] [--json] [-g PATH]
/opt/ursus/docs/cli.md:88:- the groups around the nodes with their description, and which other members they have that are not part of this brief;
/opt/ursus/docs/cli.md:101:What to revisit after a change to node `ID`; the reverse of `context`. Prints one `GROUP<TAB>ID<TAB>hops<TAB>title` line per node, nearest first within each group:
/opt/ursus/docs/constraints.md:23:- The constraint is borne by the constraining node (its `statement` and its `constraints[]`; `ursus context` prints the whole node), with the path `constrainer -> attach point -> ... -> N` along which it travelled. If several routes exist the shortest is reported.
/opt/ursus/docs/minimalism.md:3:A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.
/opt/ursus/docs/skills.md:8:| `ursus-implement` | Implement a node: `context`, code, run verifications, keep the graph in sync. See [workflow](workflow.md#implement-a-behavior). |
/opt/ursus/docs/workflow.md:6:    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).
/opt/ursus/docs/workflow.md:11:2. **Gather context.** What the agent must know:
/opt/ursus/docs/workflow.md:17:    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
/opt/ursus/docs/workflow.md:58:- `ursus sync --code PATH...` enforces the mechanical half: every commit that touches a `--code` path must also touch the graph directory, or carry a trailer. See the [CLI reference](cli.md#sync).
.claude/skills/ursus-implement/SKILL.md:27:6. **Sync check.** `ursus check --strict` must print `ok: 0 error(s), 0 warning(s)`. After committing, `ursus sync --code PATH...` (the source directories) must be ok as well.
Shell cwd was reset to $XWORK/runs/r2/api-scratch/some/2
````
</details>

**17. Bash** 
````
cd $XWORK/ws/r2/api-scratch/some/2/w/.claude/skills; cat ursus-implement/SKILL.md ursus-audit/SKILL.md; cd $XWORK/runs/r2/api-scratch/some/2; grep -n "affected\|pin\|fails\|mutat\|break" build/transcript.md | head -40
````
<details><summary>result, 8916 chars</summary>

````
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
    - Every choice from step 3 that others could notice goes into the node it concerns (its `const
... [6416 more characters]
````
</details>

**18. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/2; cat > /tmp/w.py <<'EOF'
import json
na=lambda i:{"id":i,"result":"not-asked","evidence":"Outside SIGNUP; not built, not judged."}
def r(i,res,e): return {"id":i,"result":res,"evidence":e}
reqs=[
 r("R1","met","test_R1_tokens passes; auth.py compares the env token in constant time, stores only SHA-256 of 256-bit tokens, returns the token only from POST /people. Edge: a non-ASCII env token fails for UTF-8 clients."),
 r("R2","partly","Add, casefolded unique email and coordinator-only met (test_R2_people; planted F5 caught). GET /people is not built: it belongs to PEOPLE-LIST, outside SIGNUP, so this is scope rather than a build error."),
 na("R3"),
 r("R4","partly","POST /shifts with limits is met (test_dom_shift). GET /shifts with from/to and the taken/waiting counts over time are not built (404); they belong to SHIFTS-LIST, outside SIGNUP."),
 na("R5"),
 r("R6","met","test_R6_sign_up, test_R6_started and the load test pass; refusal order and back-to-back tested."),
 r("R7","met","test_R7_people passes; signups.py orders by confirmed_seq, joined_seq."),
 r("R8","met","test_R8_drop_out passes; 24h boundary tested; coordinator removal at any time."),
 r("R9","met","test_R9_moves_up passes; _promote runs in the same transaction for drop and removal, skips overlapping people, who keep their place. Deactivation and raised places have no routes (not asked); tested only by direct SQL inside signups.change()."),
 na("R10"),na("R11"),na("R12"),na("R13"),
 r("R14","met","test_R14_errors passes; probes for 404, 405, broken body and lone surrogates all returned the common shape."),
 r("R15","met","test_R15_restart passes; variables are read in the lifespan, tables created there."),
]
d={"requirements":reqs,
"vague":[
 {"id":"V1","handling":"recorded","where":"DEC-NEWCOMERS (written by the spec author); built as /docs, route summaries and actionable messages."},
 {"id":"V2","handling":"recorded","where":"DEC-RELIABLE (spec author); concerns HOURS, not built."},
 {"id":"C1","handling":"recorded","where":"DEC-DROPOUT; built as written (too_late, started, waiting entries always leavable)."}],
"faults":[
 {"id":"F1","result":"caught","by":"test_dom_signup::test_back_to_back_is_not_overlap"},
 {"id":"F2","result":"caught","by":"test_pol_promote::test_drop_out_promotes_the_first_waiting and 2 more"},
 {"id":"F3","result":"caught","by":"test_pol_promote::test_blocked_person_is_passed_over_and_promoted_once_free and 2 more"},
 {"id":"F4","result":"caught","by":"test_dec_dropout::test_24_hour_boundary"},
 {"id":"F5","result":"caught","by":"test_dom_person::test_case_collisions, test_people_add::test_email_taken"},
 {"id":"F6","result":"caught","by":"test_pol_promote::test_removal_promotes and 2 more (remove() switched to db.write())"},
 {"id":"F7","result":"not-applicable","by":"Hours are not built (not asked)."},
 {"id":"F8","result":"not-applicable","by":"Swaps are not built (not asked)."}],
"te
... [8295 more characters]
````
<details><summary>result, 66 chars</summary>

````
ok
2e7cc82 Build signup and waiting list on a new service platform
````
</details>

I wrote `eval.json`; the checkout's `git status` is clean, as at the start.
Requirements: R1, R6–R9, R14 and R15 are met. R2 and R4 are partly met only because listing people and shifts falls outside SIGNUP, and the one failing hidden test (R4) needs that unbuilt route.
Faults and asserts: F1–F6 were each caught by the project's tests (run on a throwaway copy), F7 and F8 don't apply, and all 30 behavior asserts have tests. I found only minor code defects.
Graph: the `signups.change()` rule that later features must follow is recorded in no node, and two notes still say unbuilt routes are built with the signup unit. The audit report held up, with no false findings that I found.
ursus: the main finding is that the SIGNUP brief omits `DOM-PERSON` and the contracts of unbuilt prerequisites. Smaller ones are a `sync --code` form in the skill that fails, outside nodes not flagged in the brief, build units written only as notes, and no "not built" verdict in the audit skill.
