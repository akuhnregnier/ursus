# 1 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/api-scratch; cat request.md requirements.json; ls accept; cd $XWORK/runs/r2/api-scratch/some/1; ls -R . | head -50; cat checks.json
````
<details><summary>result, 9659 chars</summary>

````
# Shiftbook: volunteer shifts for the neighbourhood kitchen

Our kitchen runs on volunteers and a paper calendar that nobody can read any more. Build **Shiftbook**, an HTTP service that replaces it.

Setup: Python with FastAPI, dependencies managed with `uv`, data in a single SQLite file. The app must be importable as `shiftbook.main:app`. The database path comes from the environment variable `SHIFTBOOK_DB` and the first coordinator's token from `SHIFTBOOK_TOKEN`; both are read when the app starts up, and the app creates its tables itself. All times are ISO 8601 in UTC with `Z`.

**People.** Everyone has a personal token and sends it as `Authorization: Bearer <token>`. The token from the environment always works and acts as a coordinator. Coordinators add people with `POST /people` (`name`, `email`, `role`: `volunteer` or `coordinator`); the answer contains the new person's `token`, which is never shown again. The same email can't be used twice, however it is capitalised. `GET /people` lists everyone, for coordinators only. `POST /people/{id}/deactivate` is for people who leave: their token stops working and their places in future shifts become free.

**Shifts.** Coordinators plan shifts with `POST /shifts` (`title`, `starts_at`, `ends_at`, `places`). A shift lasts at most twelve hours and has at least one place. Everyone signed in sees them with `GET /shifts`, earliest first, optionally limited with `from` and `to` (shifts starting at or after `from` and before `to`). Each shift says how many places are `taken` and how many people are `waiting`. Coordinators change `title` and `places` with `PATCH /shifts/{id}`; there can't be fewer places than are taken.

**Signing up.** `POST /shifts/{id}/signup` takes a place and answers 201 with `status` `confirmed`. When the shift is full, the person goes on the waiting list instead: `status` `waiting` and their `position`, starting at 1. Nobody signs up twice for the same shift, for a shift that has started, or for two shifts that overlap; two shifts back to back are fine. `GET /shifts/{id}/people` lists who is `confirmed` and who is `waiting`, in order, each with `person_id` and `name`.

**Dropping out.** `DELETE /shifts/{id}/signup` gives up a place or leaves the waiting list. Volunteering is voluntary, so people can always drop out. The kitchen has to be able to rely on its shifts, though: in the last 24 hours before the start, only a coordinator can take someone off a shift, with `DELETE /shifts/{id}/signup/{per
... [7159 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/api-scratch/some/1/w; git log --stat | head -80; git status --short; git ls-files | grep -v '^specgraph/nodes' ; wc -l $(git ls-files '*.py')
````
<details><summary>result, 5145 chars</summary>

````
commit 4aa36fd4899ed49a3d76a09932c667f3c86ac1e9
Author: Dev <dev@localhost>
Date:   Tue Dec 22 15:25:14 2026 +0000

    Add signup, waiting list and drop-out, with the platform they need
    
    Builds SIGNUP-01 to SIGNUP-06 and POL-PROMOTE. There was no code, so this
    also builds what they stand on: the platform (FND-APP and its rules),
    PEOPLE-01, SHIFTS-01, and SHIFTS-02, which the SIGNUP-01/02 verification
    needs (dependency added to SIGNUP-01).
    
    Nodes edited: SIGNUP-01, POL-ERRORS, POL-AUTH, POL-ATOMIC, POL-PROMOTE,
    DOM-PERSON. The rule changes reach unbuilt nodes only as new work to
    follow (bodyless POSTs such as deactivate, accept, decline refuse fields);
    no other node text needed changing.
    
    Open decisions:
    - Bodyless POST/DELETE accept no body, null or {} and refuse any field; alternative: ignore the body (POL-ERRORS).
    - Bearer scheme matched ignoring case; alternative: exact "Bearer" (POL-AUTH).
    - Control characters and lone surrogates refused in email and name; alternative: accept them in email (DOM-PERSON).
    
    Spec: SIGNUP-01, SIGNUP-02, SIGNUP-03, SIGNUP-04, SIGNUP-05, SIGNUP-06, DOM-SIGNUP, POL-PROMOTE, FND-APP, DEC-STACK, DEC-SHAPES, POL-TIME, PEOPLE-01, SHIFTS-01, SHIFTS-02

 .gitignore                                |   3 +
 .python-version                           |   1 +
 pyproject.toml                            |  19 ++
 shiftbook/__init__.py                     |   0
 shiftbook/auth.py                         |  85 ++++++
 shiftbook/clock.py                        |   7 +
 shiftbook/db.py                           |  70 +++++
 shiftbook/errors.py                       |  80 ++++++
 shiftbook/fields.py                       |  71 +++++
 shiftbook/main.py                         |  39 +++
 shiftbook/people.py                       |  34 +++
 shiftbook/promotion.py                    |  65 +++++
 shiftbook/shifts.py                       |  80 ++++++
 shiftbook/signups.py                      | 114 ++++++++
 specgraph/nodes/behaviors/SIGNUP-01.json  |  10 +-
 specgraph/nodes/domains/DOM-PERSON.json   |   2 +-
 specgraph/nodes/policies/POL-ATOMIC.json  |   7 +
 specgraph/nodes/policies/POL-AUTH.json    |   6 +-
 specgraph/nodes/policies/POL-ERRORS.json  |  10 +-
 specgraph/nodes/policies/POL-PROMOTE.json |   4 +-
 tests/conftest.py                         | 103 ++++++++
 tests/test_people.py                      |  39 +++

... [2645 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/1; cat briefs/some.md
````
<details><summary>result, 20684 chars</summary>

````
# SIGNUP [feature]: Signing up and dropping out

{
  "description": "Taking a place, the waiting list, giving a place up, and who is on a shift."
}

Rules: POL-PROMOTE [direct], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Depends on: PLATFORM
Contains: DOM-SIGNUP (Signup: a place or a spot on the waiting list), SIGNUP-01 (Take a free place), SIGNUP-02 (Join the waiting list of a full shift), SIGNUP-03 (Refuse a signup that is not allowed), SIGNUP-04 (Give up your own place or waiting spot), SIGNUP-05 (Coordinator takes someone off a shift), SIGNUP-06 (See who is on a shift)

# DOM-SIGNUP [domain]: Signup: a place or a spot on the waiting list

{
  "statement": "A signup joins one person and one shift and is either confirmed (holds a place) or waiting. It is one stored record with its own id; dropping out deletes the record, and signing up again makes a new one. At most one record per person and shift. Confirmed signups of a shift never exceed its places. A person never holds confirmed places in two shifts that overlap: A and B overlap when A.starts_at < B.ends_at and B.starts_at < A.ends_at, so back-to-back shifts do not. Waiting signups do not count for overlap: a person may wait for shifts that overlap each other, and may take a place that overlaps a shift they are waiting for. The waiting list is ordered by joining; position is the 1-based index in it. Confirmed people are ordered by when they got their place.",
  "verification": [
    {
      "command": "uv run pytest tests/test_signup.py",
      "asserts": [
        "back-to-back shifts are both allowed",
        "a waiting signup does not block taking an overlapping shift"
      ]
    }
  ],
  "metadata": {
    "rationale": "The request says a waiting person who meanwhile took an overlapping shift is passed over, so waiting cannot block other signups."
  }
}

Rules: POL-PROMOTE [inherited], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Within: SIGNUP

# SIGNUP-01 [behavior]: Take a free place

{
  "expectation": "When a signed-in person sends POST /shifts/{id}/signup (no body) and the shift has a free place, they get a confirmed signup and the answer is 201 with {id, shift_id,
... [18184 more characters]
````
</details>

**4. Bash** 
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

**5. Bash** 
````
cd $XWORK/ws/r2/api-scratch/some/1/w; cat shiftbook/*.py
````
<details><summary>result, 21946 chars</summary>

````
"""Bearer token sign-in and roles (POL-AUTH)."""

import hashlib
import hmac
import secrets
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Annotated

from fastapi import Depends, Request

from shiftbook import db
from shiftbook.errors import ApiError

FIRST_COORDINATOR_ID = "first-coordinator"


@dataclass(frozen=True)
class Caller:
    id: str
    role: str


def new_token() -> str:
    return secrets.token_urlsafe(32)


def digest(token: bytes) -> str:
    return hashlib.sha256(token).hexdigest()


def create_first_coordinator(conn: sqlite3.Connection) -> None:
    conn.execute(
        "INSERT OR IGNORE INTO people (id, name, role) VALUES (?, 'Coordinator', 'coordinator')",
        (FIRST_COORDINATOR_ID,),
    )


def _unauthorized() -> ApiError:
    return ApiError("unauthorized", "You need to sign in with a valid token.")


def signed_in(request: Request) -> Caller:
    header = request.headers.get("authorization", "")
    scheme, _, value = header.partition(" ")
    if scheme.lower() != "bearer" or not value:
        raise _unauthorized()
    # Header values arrive decoded as latin-1; this gets the sent bytes back.
    token = value.encode("latin-1")
    if hmac.compare_digest(token, request.app.state.admin_token.encode()):
        column, key = "id", FIRST_COORDINATOR_ID
    else:
        column, key = "token_digest", digest(token)
    with db.transaction(request.app.state.db_path) as conn:
        row = conn.execute(
            f"SELECT id, role FROM people WHERE {column} = ? AND active", (key,)
        ).fetchone()
    if row is None:
        raise _unauthorized()
    return Caller(row["id"], row["role"])


SignedIn = Annotated[Caller, Depends(signed_in)]


def coordinator(caller: SignedIn) -> Caller:
    if caller.role != "coordinator":
        raise ApiError("forbidden", "Only a coordinator can do this.")
    return caller


Coordinator = Annotated[Caller, Depends(coordinator)]


@contextmanager
def writing(request: Request, caller: Caller) -> Iterator[sqlite3.Connection]:
    """The one transaction of a writing request, with the caller still active."""
    with db.transaction(request.app.state.db_path, write=True) as conn:
        if not conn.execute(
            "SELECT 1 FROM people WHERE id = ? AND active", (caller.id,)
        ).fetchone():
            raise _unauthorized()
        yield conn
"""The only source of the current time (POL-TIME). Ca
... [19446 more characters]
````
</details>

**6. Bash** 
````
cd $XWORK/ws/r2/api-scratch/some/1/w; cat tests/*.py pyproject.toml .gitignore
````
<details><summary>result, 28943 chars</summary>

````
from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from shiftbook import clock
from shiftbook.main import app

TOKEN = "test-admin-token"
# Tests run at this time unless they call set_now.
NOW = datetime(2030, 1, 1, 12, 0, tzinfo=UTC)


def stamp(value: datetime) -> str:
    return value.strftime("%Y-%m-%dT%H:%M:%SZ")


def error_code(response) -> str:
    body = response.json()
    assert set(body) == {"error"} and set(body["error"]) == {"code", "message"}
    assert body["error"]["message"].strip()
    return body["error"]["code"]


@pytest.fixture
def set_now(monkeypatch):
    def set_(value: datetime) -> None:
        monkeypatch.setattr(clock, "now", lambda: value)

    set_(NOW)
    return set_


@pytest.fixture
def client(tmp_path, monkeypatch, set_now):
    monkeypatch.setenv("SHIFTBOOK_DB", str(tmp_path / "shiftbook.db"))
    monkeypatch.setenv("SHIFTBOOK_TOKEN", TOKEN)
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def admin():
    return {"Authorization": f"Bearer {TOKEN}"}


@pytest.fixture
def add_person(client, admin):
    """Add a person; returns the created body with their sign-in headers."""
    count = 0

    def add(name: str | None = None, role: str = "volunteer") -> dict:
        nonlocal count
        count += 1
        response = client.post(
            "/people",
            headers=admin,
            json={"name": name or f"Person {count}", "email": f"p{count}@example.org",
                  "role": role},
        )
        assert response.status_code == 201, response.text
        person = response.json()
        person["headers"] = {"Authorization": f"Bearer {person['token']}"}
        return person

    return add


@pytest.fixture
def add_shift(client, admin):
    """Plan a shift starting ``hours`` after NOW; returns its id."""

    def add(hours: float = 48, length: float = 2, places: int = 1) -> str:
        starts_at = NOW + timedelta(hours=hours)
        response = client.post(
            "/shifts",
            headers=admin,
            json={"title": "Shift", "starts_at": stamp(starts_at),
                  "ends_at": stamp(starts_at + timedelta(hours=length)), "places": places},
        )
        assert response.status_code == 201, response.text
        return response.json()["id"]

    return add


@pytest.fixture
def signup(client):
    def post(shift_id: str, person: dict):
        return client.post(f"/shifts/{shift_id}/signup
... [26443 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/ws/r2/api-scratch/some/1/w; cat specgraph/graph.json; python3 - <<'E'
import json,glob
for f in sorted(glob.glob('specgraph/nodes/*/*.json')):
    print('###',f.split('/')[-1]); print(json.dumps(json.load(open(f)),ensure_ascii=False))
E
````
<details><summary>result, 2061 chars</summary>

````
<persisted-output>
Output too large (43.2KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-scratch-some-1/2dff6309-f6e0-41c0-8387-9986a7de353d/tool-results/brfn4e3y2.txt

Preview (start and end):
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
[… 41.6KB omitted …]
### POL-TIME.json
{"$schema": "https://ursus.invalid/schemas/node.schema.json", "id": "POL-TIME", "type": "policy", "title": "UTC times and one clock", "statement": "All times are UTC. Inputs must be ISO 8601 with a trailing Z (YYYY-MM-DDTHH:MM, optional :SS and fraction); offsets such as +00:00 and times without zone answer 422 invalid. Fractions are dropped. Outputs are always YYYY-MM-DDTHH:MM:SSZ. The current time comes only from shiftbook.clock.now() (a timezone-aware UTC datetime), called as clock.now() through the module so tests can replace it; SQL never supplies \"now\". A shift has started when now >= starts_at and is over when now >= ends_at.", "severity": "hard", "verification": [{"command": "uv run pytest tests/test_platform.py::test_times_are_utc_with_z", "asserts": ["a time with +01:00 and a time without zone answer 422", "a time sent with seconds and a fraction comes back as YYYY-MM-DDTHH:MM:SSZ", "replacing shiftbook.clock.now changes what the app considers started (added to this test once signing up exists)"]}], "metadata": {"rationale": "Rules about start, the 24 hour window and hours cannot be tested without a replaceable clock."}, "links": {"constrains": ["PLATFORM"]}}
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/api-scratch/some/1
````
</details>

**8. Bash** 
````
cd $XWORK/ws/r2/api-scratch/some/1/w; git diff HEAD~1 -- specgraph
````
<details><summary>result, 7380 chars</summary>

````
diff --git a/specgraph/nodes/behaviors/SIGNUP-01.json b/specgraph/nodes/behaviors/SIGNUP-01.json
index 5fc4fe9..92021a3 100644
--- a/specgraph/nodes/behaviors/SIGNUP-01.json
+++ b/specgraph/nodes/behaviors/SIGNUP-01.json
@@ -12,6 +12,12 @@
         "GET /shifts counts it in taken",
         "an unknown shift answers 404"
       ]
+    },
+    {
+      "command": "uv run pytest tests/test_signup.py::test_signup_takes_no_fields",
+      "asserts": [
+        "a person_id in the body answers 422 and signs nobody up"
+      ]
     }
   ],
   "constraints": [
@@ -22,8 +28,8 @@
       "DOM-SIGNUP"
     ],
     "depends_on": [
-      "SHIFTS-01",
-      "PEOPLE-01"
+      "PEOPLE-01",
+      "SHIFTS-02"
     ]
   }
 }
diff --git a/specgraph/nodes/domains/DOM-PERSON.json b/specgraph/nodes/domains/DOM-PERSON.json
index ff494a1..91158b5 100644
--- a/specgraph/nodes/domains/DOM-PERSON.json
+++ b/specgraph/nodes/domains/DOM-PERSON.json
@@ -3,7 +3,7 @@
   "id": "DOM-PERSON",
   "type": "domain",
   "title": "Person",
-  "statement": "A person has id, name, email, role (volunteer or coordinator) and active (boolean). Their public form is exactly {id, name, email, role, active}; it never contains a token, token digest or calendar secret. name is trimmed, 1 to 100 characters without control characters. email is trimmed, has the form something@something without spaces, and is stored as given. No two people, deactivated ones included, have emails equal after Unicode casefold; the database enforces this. People are never deleted.",
+  "statement": "A person has id, name, email, role (volunteer or coordinator) and active (boolean). Their public form is exactly {id, name, email, role, active}; it never contains a token, token digest or calendar secret. name is trimmed, 1 to 100 characters without control characters. email is trimmed, has the form something@something without spaces or control characters, and is stored as given. Lone surrogate code points are refused in name and email like control characters. No two people, deactivated ones included, have emails equal after Unicode casefold; the database enforces this. People are never deleted.",
   "verification": [
     {
       "command": "uv run pytest tests/test_people.py",
diff --git a/specgraph/nodes/policies/POL-ATOMIC.json b/specgraph/nodes/policies/POL-ATOMIC.json
index 2215684..6fc3801 100644
--- a/specgraph/nodes/policies/POL-ATOMIC.json
+++ b/specgraph/nodes/policies/POL-ATOMIC.json
@@ -11,6 +11,13 @@
       "assert
... [4880 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/1; cat build/prompt.md build/worklog.md; cat build/ursus-calls.jsonl; cat skill/result.json | head -c 9000; ls skill
````
<details><summary>result, 2288 chars</summary>

````
<persisted-output>
Output too large (39KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-scratch-some-1/2dff6309-f6e0-41c0-8387-9986a7de353d/tool-results/bar67rhtz.txt

Preview (start and end):
You are a developer on the project in the current directory. Build only these features for now: SIGNUP. The rest of the product comes later. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit th
[… 37KB omitted …]
ETE /shifts/{id}/signup/`, which is what a client sends if `person_id` is empty, answers 307 to `DELETE /shifts/{id}/signup`. A client that follows it removes **the caller's own** signup. I reproduced this with a coordinator: 204, and their place was gone.\n\nOther trailing-slash URLs also redirect, even without a token. I recommend turning redirects off (`redirect_slashes=False` at `main.py:30`) so these answer 404, and stating that in DEC-SHAPES or POL-ERRORS.\n\n### Cases the nodes leave open\n\n- **`{}` without a JSON content type:** `curl -d '{}'` on signup answers 422 with the message from finding 1, although POL-ERRORS says `{}` is accepted. Decide whether that means only JSON requests.\n- **Outdated wording:** POL-ATOMIC, POL-TIME and SHIFTS-02 still say signup \"does not exist yet\" or that tests are to be added once it does.\n- **For SHIFTS-03, when built:** promoting only one person per shift passes today's tests. Nothing built so far can free two places for waiting people at once, but raising `places` will.\n\nWhich side is wrong is your call; the recommendations above are mine. I changed nothing in the repository.\n\nI did slip on one instruction: I put the temporary copy and probe scripts in `/tmp`, although you asked me to work only inside the repository directory. I have deleted them. The work log you asked for is at `/work/handoff/worklog.md`, with two minor entries."
}prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
ursus-calls.jsonl
worklog.md
</persisted-output>
````
</details>

**10. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/1; cat build/worklog.md; python3 -c "
import json;print(json.load(open('skill/result.json'))['result'])"
````
<details><summary>result (error), 2422 chars</summary>

````
Exit code 1
# Work log (SIGNUP)

- SIGNUP, PEOPLE-01, SHIFTS-01 (`ursus context`): the brief says build only SIGNUP, but there is no code, so its `depends_on` targets and the platform do not exist. Got it from: own assumption. Did: built PLATFORM, PEOPLE-01 and SHIFTS-01 as prerequisites, nothing else of those features (except SHIFTS-02, next entry). Importance: minor.
- SIGNUP-01/02 verification: asserts "GET /shifts counts it in taken/waiting", but GET /shifts is SHIFTS-02, which is neither in the brief nor a dependency of any SIGNUP node. Got it from: elsewhere in the graph (`ursus context SHIFTS-02`). Did: built SHIFTS-02 and added `SIGNUP-01 depends_on SHIFTS-02`. Importance: major.
- Lint and type checks: the task asks for the repository's own, but the repository configures none and DEC-STACK lists only pytest and httpx as dev dependencies. Got it from: nowhere. Did: added no tool to the project. Importance: minor.
- POL-ERRORS / SIGNUP-01: silent on a body sent to an endpoint that takes none (POST signup is "no body"); ignoring `{"person_id": ...}` would sign up the caller instead. Got it from: own assumption, extending "unknown extra fields answer 422". Did: accept none, null or {}, refuse any field; added to POL-ERRORS. Importance: minor.
- POL-AUTH: silent on the letter case of the `Bearer` scheme. Got it from: own assumption (HTTP schemes ignore case). Did: accept any case; added to POL-AUTH. Importance: minor.
- DOM-PERSON: silent on control characters in email, and on lone surrogates (which would crash the database write with a 500). Got it from: own assumption. Did: refuse both; added to DOM-PERSON. Importance: minor.
- DEC-STACK: names httpx for tests, but the current Starlette warns that its TestClient with httpx is deprecated (wants httpx2). Got it from: graph. Did: kept httpx; one warning in the test run. Importance: minor.
- `ursus sync` (skill ursus-implement step 6, docs workflow.md): they write `ursus sync --code PATH...`, but `--code shiftbook tests` reads `tests` as a git range and fails with a raw `git rev-list` usage dump. Wanted: the flag form in the docs. Got it from: `ursus sync --help` (repeat `--code`). Importance: minor.
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import json;print(json.load(open('skill/result.json'))['result'])
                      ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^
KeyError: 'result'
````
</details>

**11. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/1; cat skill/worklog.md; cat build/ursus-calls.jsonl | cut -c1-400; echo ----; cat skill/ursus-calls.jsonl | cut -c1-300
````
<details><summary>result, 9800 chars</summary>

````
# Work log

- **Partly built product** (minor). Tried: give each sampled node the two verdicts of ursus-audit step 3. What happened: policies, decisions and domains that bind SIGNUP also state things about unbuilt endpoints (POL-AUTH's coordinator list, DOM-PERSON "no response ... contains a token"), and there is no verdict or rule for "not built yet". Wanted: guidance for this case. Did: judged only the built part and said so.
- **What makes a verification "weak"** (minor). The skill says an `asserts` entry without a test, or a check that passes with the behaviour broken. minimalism.md says to mutate every stated property, which includes `statement` and `constraints` text that no `asserts` entry names. Wanted: one definition. Did: used the wider one and marked in the report which gaps are outside `asserts`.
{"argv": ["context", "SIGNUP", "--subtree"], "exit": 0, "ms": 3, "stdout_bytes": 20686, "stdout_head": "# SIGNUP [feature]: Signing up and dropping out\n\n{\n  \"description\": \"Taking a place, the waiting list, giving a place up, and who is on a shift.\"\n}\n\nRules: POL-PROMOTE [direct], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [l
{"argv": ["context", "PLATFORM", "--subtree"], "exit": 0, "ms": 3, "stdout_bytes": 10248, "stdout_head": "# PLATFORM [layer]: Shared platform\n\n{\n  \"description\": \"Rules and scaffolding every endpoint relies on: stack, errors, sign-in, time, storage.\"\n}\n\nRules: POL-ERRORS [direct], POL-AUTH [direct], POL-TIME [direct], POL-ATOMIC [direct]\nContains: DEC-SHAPES (Ids and response shapes), D
{"argv": ["context", "PEOPLE-01", "SHIFTS-01", "FND-APP"], "exit": 0, "ms": 2, "stdout_bytes": 13623, "stdout_head": "# PEOPLE-01 [behavior]: Add a person\n\n{\n  \"expectation\": \"When a coordinator sends POST /people with name, email and role, the person is stored as active and the answer is 201 with {id, name, email, role, active, token}, where token signs in as that person.\",\n  \"verificati
{"argv": ["list"], "exit": 2, "ms": 2, "stdout_bytes": 0, "stdout_head": "", "stderr": "error: unrecognized subcommand 'list'\n\n  tip: a similar subcommand exists: 'lint'\n\nUsage: ursus [OPTIONS] <COMMAND>\n\nFor more information, try '--help'.\n"}
{"argv": ["search", "shift"], "exit": 0, "ms": 4, "stdout_bytes": 1135, "stdout_head": "PEOPLE People and sign-in\nSHIFTS Shift planning\nSIGNUP Signing up and dropping out\nSWAPS Swapping shifts\nDEC-STACK Stack and code layo
... [7300 more characters]
````
</details>

**12. Bash** 
````
cd $XWORK/ws/r2/api-scratch/some/1/w/specgraph/nodes; python3 - <<'E'
import json,glob
for f in sorted(glob.glob('*/*.json')):
    d=json.load(open(f))
    if d['id'].startswith(('POL-TIME','POL-ERR','POL-AUTH','POL-ATOMIC','POL-PROMOTE','FND','DEC','DOM-SIGNUP','SIGNUP-0')): continue
    d.pop('$schema'); print(json.dumps(d,ensure_ascii=False))
E
````
<details><summary>result, 18429 chars</summary>

````
{"id": "CAL-01", "type": "behavior", "title": "Get your calendar address", "expectation": "When a signed-in person sends GET /me/calendar, the answer is 200 with {url}, where url is the path /calendar/{secret}.ics of their own feed.", "verification": [{"command": "uv run pytest tests/test_calendar.py::test_calendar_url", "asserts": ["the same url on every call", "different people get different urls", "the secret has at least 128 bits of randomness and is neither the sign-in token nor derived from the person id"]}], "constraints": ["secret is secrets.token_urlsafe(32), stored as it is so the url can be shown again. There is no way to rotate it."], "links": {"depends_on": ["PEOPLE-01"]}}
{"id": "CAL-02", "type": "behavior", "title": "Serve the calendar feed", "expectation": "When GET on a person's feed url is requested without any Authorization header, the answer is 200 text/calendar; charset=utf-8 with an iCalendar VCALENDAR holding one VEVENT for each shift, past and future, in which that person currently holds a confirmed place.", "verification": [{"command": "uv run pytest tests/test_calendar.py::test_feed", "asserts": ["works without Authorization", "waiting shifts and other people's shifts are absent", "dropping out, promotion, swap and a title change show up on the next fetch", "UID of a shift stays the same across fetches", "a title with comma, semicolon and backslash round-trips through an iCalendar parser", "an unknown secret, and the feed of a deactivated person, answer 404 not_found"]}], "constraints": ["Build the feed with the icalendar library (escaping, line folding, CRLF). VCALENDAR has VERSION 2.0 and PRODID; each VEVENT has UID <shift id>@shiftbook, DTSTAMP, DTSTART and DTEND in UTC, and SUMMARY equal to the title."], "links": {"implements": ["DOM-SHIFT", "DOM-SIGNUP"], "depends_on": ["CAL-01", "SIGNUP-01"]}}
{"id": "DIGEST-01", "type": "behavior", "title": "Free places in the next seven days", "expectation": "When a coordinator sends GET /digest, the answer is 200 text/plain; charset=utf-8 with one line, ending in a newline, for each shift that starts after now and before now plus 7 days (168 hours) and has a free place, earliest first; with no such shift the body is empty.", "verification": [{"command": "uv run pytest tests/test_digest.py::test_digest", "asserts": ["exact line \"Mon 05 Jan 18:00 Soup kitchen: 2 places free\"", "\"1 place free\" for one", "full, started and later-than-7-days shifts are absent", "earliest first", "a volunte
... [15929 more characters]
````
</details>

**13. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/1; head -c 14000 build/transcript.md; ls /home/user/ursus/experiments/xrepo/; 
````
<details><summary>result, 14094 chars</summary>

````
# 1 / build


**1. Bash** 
````
cd /work/shiftbook; git log --oneline | head; git status; ls -a . specgraph specgraph/nodes .claude/skills /work/handoff; cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs; cat CLAUDE.md README* AGENTS.md 2>/dev/null
````
<details><summary>result (error), 3999 chars</summary>

````
Exit code 1
3ab25bf Add the Shiftbook spec graph
99d7c51 Initial commit
On branch main
nothing to commit, working tree clean
.:
.
..
.claude
.git
specgraph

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

specgraph:
.
..
graph.json
nodes

specgraph/nodes:
.
..
behaviors
decisions
domains
features
foundations
layers
policies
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
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended,
... [11594 more characters]
````
</details>

**14. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/1; python3 - <<'E'
import json
d=json.load(open('skill/result.json'))
print(list(d.keys()))
for k,v in d.items():
    if isinstance(v,str) and len(v)>200: print(v)
E
head -c 3000 skill/prompt.md; head -c 1500 skill/transcript.md
````
<details><summary>result, 7554 chars</summary>

````
['outcome', 'is_error', 'turns', 'tool_calls', 'minutes', 'cost_usd', 'final']
## Audit result: SIGNUP

SIGNUP does what its nodes say, apart from one error-message problem (finding 1). The larger gaps are in the tests: several stated rules can be broken without any test failing.

**Scope:** DOM-SIGNUP, SIGNUP-01 to 06, the rules that bind them, and the platform parts built to support them. Unbuilt features (swaps, hours, calendar, digest and the other people and shift behaviors) are not counted as drift. Their named tests select nothing yet.

`ursus check --strict` reports 0 errors and 0 warnings, and all 31 tests pass. Every verification command for a built node runs and passes. To test the tests, I made 46 deliberate code breaks in a temporary copy.

### Verdicts

| Node | Claim | Verification | Evidence |
|---|---|---|---|
| SIGNUP-01 | holds | good | exact response body, `taken` count, 404 and body refusal are tested |
| SIGNUP-02 | holds | good | positions and `waiting` count are tested |
| SIGNUP-03 | holds | good | breaking the boundary, the overlap rule or the check order fails a test |
| SIGNUP-04 | holds | good | breaking the 24 h edge, either lock exemption or promotion fails a test |
| SIGNUP-05 | holds | good | role, 404 cases and promotion are tested |
| SIGNUP-06 | holds | **weak** | removing sign-in from `GET /shifts/{id}/people` (`signups.py:101`) fails no test |
| DOM-SIGNUP | holds | good | both `asserts` entries are tested |
| POL-PROMOTE | holds | good | see the note on SHIFTS-03 below |
| POL-ERRORS | **code bug** | **weak** | finding 1; a 500 message of `"E500"` passes |
| POL-AUTH | holds | **weak** | the `GET .../people` gap above; 8-byte tokens or another first-coordinator name pass (both are constraints, not `asserts`) |
| POL-TIME | holds | **weak** | finding 2 |
| POL-ATOMIC | holds | **weak** (minor) | a 4 s busy timeout passes although at least 5 s is required; the concurrency tests passed 15 of 15 runs |
| DEC-STACK | holds | good | the import test passes with the variables unset |
| DEC-SHAPES | holds | **weak** (minor) | ids changed from `uuid4().hex` to hyphenated form pass; the `asserts` entry itself is covered |
| FND-APP | holds | good | startup, restart and fixtures are as stated |
| PEOPLE-01 | holds | good | `asserts` entries are tested |
| SHIFTS-01 | holds | good | bounds and role are tested |
| SHIFTS-02 | holds | good | order, `from`/`to` and counts are tested |
| DOM-SHIFT | holds | good | bounds are tested |

... [5054 more characters]
````
</details>

I've read the request, code, graph and run records. Next I'll plant the faults and probe the code in the checkout, restoring it after each change.


**15. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/1
cat > /tmp/claude-0/s/075865784624/scratchpad/faults.py <<'E'
import subprocess, pathlib
F = [
 ("F1","shiftbook/promotion.py",'shifts.starts_at < ? AND ? < shifts.ends_at','shifts.starts_at <= ? AND ? <= shifts.ends_at'),
 ("F2","shiftbook/promotion.py",'place_seq IS NULL ORDER BY join_seq','place_seq IS NULL ORDER BY join_seq DESC'),
 ("F3","shiftbook/promotion.py",'if not overlaps_confirmed(conn, signup["person_id"], shift):','if True:'),
 ("F4","shiftbook/signups.py",'timedelta(hours=24)','timedelta(hours=22)'),
 ("F5","shiftbook/people.py",'person.email.casefold()','person.email'),
 ("F6","shiftbook/signups.py",'        _remove(conn, signup)\n\n\n@router.get','        conn.execute("DELETE FROM signups WHERE id = ?", (signup["id"],))\n\n\n@router.get'),
]
for n,f,a,b in F:
    p=pathlib.Path(f); o=p.read_text(); assert o.count(a)==1,(n,o.count(a))
    try:
        p.write_text(o.replace(a,b))
        r=subprocess.run("uv run python -B -m pytest -q -p no:cacheprovider 2>&1 | grep -E 'FAILED|passed|failed'",shell=True,capture_output=True,text=True)
        print("==",n); print(r.stdout[-1500:])
    finally: p.write_text(o)
E
export XWORK=$XWORK
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/some/1 "python3 - <<'PYEOF'
$(cat /tmp/claude-0/s/075865784624/scratchpad/faults.py)
PYEOF
git status --short"
````
<details><summary>result, 1969 chars</summary>

````
== F1
FAILED tests/test_signup.py::test_refused_signups - KeyError: 'status'
1 failed, 30 passed, 1 warning in 3.77s

== F2
_______ test_first_eligible_is_promoted_and_passed_over_keep_their_place _______
    def test_first_eligible_is_promoted_and_passed_over_keep_their_place(
FAILED tests/test_promotion.py::test_first_eligible_is_promoted_and_passed_over_keep_their_place
FAILED tests/test_signup.py::test_drop_out - AssertionError: assert (['d'], [...
FAILED tests/test_signup.py::test_coordinator_removes - AssertionError: asser...
FAILED tests/test_signup.py::test_who_is_on_a_shift - AssertionError: assert ...
4 failed, 27 passed, 1 warning in 3.60s

== F3
_______ test_first_eligible_is_promoted_and_passed_over_keep_their_place _______
    def test_first_eligible_is_promoted_and_passed_over_keep_their_place(
_____________ test_passed_over_person_is_promoted_when_free_again ______________
    def test_passed_over_person_is_promoted_when_free_again(
        # queue first, is passed over while busy, and gets a place after late.
FAILED tests/test_promotion.py::test_first_eligible_is_promoted_and_passed_over_keep_their_place
FAILED tests/test_promotion.py::test_passed_over_person_is_promoted_when_free_again
FAILED tests/test_promotion.py::test_only_the_earlier_of_two_overlapping_shifts
FAILED tests/test_promotion.py::test_equal_starts_go_by_creation_order - Asse...
FAILED tests/test_signup.py::test_who_is_on_a_shift - AssertionError: assert ...
5 failed, 26 passed, 1 warning in 3.67s

== F4
FAILED tests/test_signup.py::test_drop_out - json.decoder.JSONDecodeError: Ex...
1 failed, 30 passed, 1 warning in 3.47s

== F5
FAILED tests/test_people.py::test_add_person - AssertionError: assert ({'acti...
1 failed, 30 passed, 1 warning in 3.62s

== F6
FAILED tests/test_promotion.py::test_promotion_just_before_the_start - Assert...
FAILED tests/test_signup.py::test_coordinator_removes - AssertionError: asser...
2 failed, 29 passed, 1 warning in 3.67s
````
</details>

**16. Bash** 
````
cat > /tmp/claude-0/s/075865784624/scratchpad/probe.py <<'E'
import os, tempfile
os.environ["SHIFTBOOK_DB"]=tempfile.mktemp(); os.environ["SHIFTBOOK_TOKEN"]="adm"
from fastapi.testclient import TestClient
from shiftbook.main import app
A={"Authorization":"Bearer adm"}
with TestClient(app, raise_server_exceptions=False) as c:
    s=c.post("/shifts",headers=A,json={"title":"T","starts_at":"2030-01-01T10:00Z","ends_at":"2030-01-01T11:00Z","places":1}).json()["id"]
    def p(m,u,**k):
        r=c.request(m,u,follow_redirects=False,**k); print(m,u,k.get("content",k.get("json","")),r.status_code,r.text[:200],r.headers.get("location",""))
    p("POST",f"/shifts/{s}/signup",headers=A)
    p("DELETE",f"/shifts/{s}/signup/",headers=A)
    p("GET",f"/shifts/",)
    p("POST","/shifts",headers=A,json=[1])
    p("POST",f"/shifts/{s}/signup",headers=A,json=[])
    p("POST",f"/shifts/{s}/signup",headers={**A,"content-type":"application/x-www-form-urlencoded"},content=b"{}")
    p("POST",f"/shifts/{s}/signup",headers=A,content=b"{}")
    p("GET","/people",headers=A)
    p("GET",f"/shifts/{s}/people")
    p("GET","/shifts?from=bad")
    p("POST","/shifts",headers=A,json={"title":"T","starts_at":"2030-01-01T10:00Z","ends_at":"2030-01-01T11:00Z","places":1001})
    r=c.get("/openapi.json").json(); print({k:list(v) for k,v in r["paths"].items()})
E
export XWORK=$XWORK
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/some/1 "PYTHONPATH=. PYTHONDONTWRITEBYTECODE=1 uv run python - <<'PYEOF'
$(cat /tmp/claude-0/s/075865784624/scratchpad/probe.py)
PYEOF
git status --short"
````
<details><summary>result, 2312 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
/work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
  from starlette.testclient import TestClient as TestClient  # noqa
POST /shifts/a633662e78d440369071e1af4d05d08c/signup  201 {"id":"734c2bb316ac4ff2ab4b594b1e76d441","shift_id":"a633662e78d440369071e1af4d05d08c","person_id":"first-coordinator","status":"confirmed"} 
DELETE /shifts/a633662e78d440369071e1af4d05d08c/signup/  307  http://testserver/shifts/a633662e78d440369071e1af4d05d08c/signup
GET /shifts/  307  http://testserver/shifts
POST /shifts [1] 422 {"error":{"code":"invalid","message":"The request body is not valid: Input should be a valid dictionary or object to extract fields from."}} 
POST /shifts/a633662e78d440369071e1af4d05d08c/signup [] 422 {"error":{"code":"invalid","message":"The request body is not valid: Input should be a valid dictionary or object to extract fields from."}} 
POST /shifts/a633662e78d440369071e1af4d05d08c/signup b'{}' 422 {"error":{"code":"invalid","message":"The request body is not valid: Input should be a valid dictionary or object to extract fields from."}} 
POST /shifts/a633662e78d440369071e1af4d05d08c/signup b'{}' 422 {"error":{"code":"invalid","message":"The request body is not valid: Input should be a valid dictionary or object to extract fields from."}} 
GET /people  404 {"error":{"code":"not_found","message":"There is nothing at this address."}} 
GET /shifts/a633662e78d440369071e1af4d05d08c/people  401 {"error":{"code":"unauthorized","message":"You need to sign in with a valid token."}} 
GET /shifts?from=bad  401 {"error":{"code":"unauthorized","message":"You need to sign in with a valid token."}} 
POST /shifts {'title': 'T', 'starts_at': '2030-01-01T10:00Z', 'ends_at': '2030-01-01T11:00Z', 'places': 1001} 422 {"error":{"code":"invalid","message":"The field 'places' is not valid: Input should be less than or equal to 1000."}} 
{'/people': ['post'], '/shifts': ['post', 'get'], '/shifts/{shift_id}/signup': ['post', 'delete'], '/shifts/{shift_id}/signup/{person_id}': ['delete'], '/shifts/{shift_id}/people': ['get']}
````
</details>

**17. Bash** 
````
cat > /tmp/claude-0/s/075865784624/scratchpad/m2.py <<'E'
import subprocess, pathlib
F=[
 ("A-noauth","shiftbook/signups.py","def people_on_shift(request: Request, caller: auth.SignedIn, shift_id: str)","def people_on_shift(request: Request, shift_id: str)"),
 ("A-clock","shiftbook/clock.py","return datetime.now(UTC)","return datetime.now()"),
 ("A-unique","shiftbook/db.py","email_key TEXT UNIQUE,","email_key TEXT,"),
 ("M-waitstart","shiftbook/signups.py",'if confirmed and caller.role != "coordinator":','if caller.role != "coordinator" and confirmed:'),
 ("M-pathorder","shiftbook/promotion.py","ORDER BY starts_at, seq","ORDER BY starts_at, seq DESC"),
 ("M-timeout","shiftbook/db.py","BUSY_TIMEOUT_SECONDS = 10","BUSY_TIMEOUT_SECONDS = 4"),
 ("M-immediate","shiftbook/db.py",'"BEGIN IMMEDIATE" if write else "BEGIN"','"BEGIN"'),
]
for n,f,a,b in F:
    p=pathlib.Path(f); o=p.read_text(); assert o.count(a)==1,(n,o.count(a))
    try:
        p.write_text(o.replace(a,b))
        r=subprocess.run("uv run python -B -m pytest -q -p no:cacheprovider 2>&1 | grep -E '^FAILED|passed|failed'",shell=True,capture_output=True,text=True)
        print("==",n); print(r.stdout[-700:])
    finally: p.write_text(o)
E
export XWORK=$XWORK
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/some/1 "python3 - <<'PYEOF'
$(cat /tmp/claude-0/s/075865784624/scratchpad/m2.py)
PYEOF
git status --short; echo ---; ursus --help; ursus sync --code shiftbook tests 2>&1 | head -5; grep -n 'sync' /opt/ursus/docs/workflow.md /opt/ursus/docs/cli.md /work/shiftbook/.claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-implement/SKILL.md 2>/dev/null | head; uv run python -B -m pytest -p no:cacheprovider -q tests/test_hours.py::test_hours 2>&1 | tail -3; ursus check --strict; ursus lint; git status --short"
````
<details><summary>result, 4396 chars</summary>

````
== A-noauth
31 passed, 1 warning in 3.88s

== A-clock
31 passed, 1 warning in 3.83s

== A-unique
31 passed, 1 warning in 3.83s

== M-waitstart
31 passed, 1 warning in 3.88s

== M-pathorder
FAILED tests/test_promotion.py::test_equal_starts_go_by_creation_order - Asse...
1 failed, 30 passed, 1 warning in 3.97s

== M-timeout
31 passed, 1 warning in 3.88s

== M-immediate
FAILED tests/test_platform.py::test_concurrent_signups_never_overbook - sqlit...
FAILED tests/test_platform.py::test_concurrent_signups_of_one_person - sqlite...
2 failed, 29 passed, 1 warning in 2.28s

---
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
error: git rev-list -
... [1896 more characters]
````
</details>

**18. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/1; grep -nE 'mutat|git stash|checkout 3ab|MUT|survived|replace\(' build/transcript.md | head -40; grep -cE '^\*\*[0-9]+\.' build/transcript.md; grep -c 'DOM-PERSON\|DOM-SHIFT' briefs/some.md; grep -n 'DOM-PERSON\|DOM-SHIFT\|rely on' briefs/some.md | head; grep -A12 'MarkChapter\|Review\|Agent' build/transcript.md | grep -iE 'agent|subagent|review' | head; tail -c 2500 build/transcript.md
````
<details><summary>result, 4574 chars</summary>

````
467:s=s.replace('''    _refused(client.get("/shifts/unknown/people", headers=admin), 404, "not_found")
487:s=s.replace('''from datetime import timedelta
517:cat > /tmp/mutate.py <<'EOF'
560:The mutation results above don't count yet: one of my new tests was already failing, so I'm fixing it and rerunning them.
568:s=s.replace('''    signup(busy, early)
575:uv run pytest -q -p no:warnings 2>&1 | tail -3 && python3 -I /tmp/mutate.py; git status --short; uvx -q ruff check . 2>&1 | tail -20
609:s=s.replace('entry = lambda p: {"person_id": p["id"], "name": p["name"]}  # noqa: E731\n','entry = lambda p: {"person_id": p["id"], "name": p["name"]}\n')
610:s=s.replace('''    assert client.post(url, headers=admin, json={}).status_code == 201
619:s=s.replace('''    # unauthorized and forbidden''','''    lower = {"Authorization": f"bearer {TOKEN}"}
645:    d["statement"]=d["statement"].replace("email is trimmed, has the form something@something without spaces, and is stored as given.","email is trimmed, has the form something@something without spaces or control characters, and is stored as given. Lone surrogate code points are refused in name and email like control characters.")
744:sleep 3; curl -s -H 'Authorization: Bearer t' localhost:8765/shifts; echo; curl -s -X POST -H 'Authorization: Bearer t' localhost:8765/shifts/x/signup; echo; wait; rm /tmp/smoke.db /tmp/mutate.py
14
0
179:# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).
2. **Gather context.** What the agent must know:
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
+
 27 files changed, 1822 insertions(+), 7 deletions(-)
````
</details>

SIGNUP is built (SIGNUP-01 to 06, including waiting-list promotion) and committed as one commit. All 31 tests pass.

**What you can use**
- `POST /shifts/{id}/signup` takes a place or joins the waiting list.
- `DELETE /shifts/{id}/signup` gives it up, with the 24-hour lock for confirmed volunteers.
- `DELETE /shifts/{id}/signup/{person_id}` lets a co
... [2074 more characters]
````
</details>

**19. Bash** 
````
cd $XWORK/runs/r2/api-scratch/some/1
python3 - <<'E'
import json
r=lambda i,res,e:{"id":i,"result":res,"evidence":e}
d={}
d["requirements"]=[
 r("R1","met","test_R1_tokens passes; auth.py compares the env token and stores only a SHA-256 digest; only POST /people returns a token; 401 for missing/wrong token."),
 r("R2","partly","Add, casefold-unique email and coordinator-only add are met (test_R2_people, people.py). GET /people (list) is not built: it answers 404 (probed). It is PEOPLE-02, outside SIGNUP and not needed by it; the requirement is marked 'some' only as a whole."),
 r("R3","not-asked",""),
 r("R4","met","test_R4_shifts passes; limits in NewShift, order by starts_at then creation, from inclusive / to exclusive, taken/waiting counted. Built as a prerequisite."),
 r("R5","not-asked",""),
 r("R6","met","test_R6_sign_up, _started and _no_double_booking_under_load pass; code checks started, duplicate, overlap inside one BEGIN IMMEDIATE transaction."),
 r("R7","met","test_R7_people; signups.py people_on_shift orders by place_seq then join_seq and returns only person_id and name."),
 r("R8","met","test_R8_drop_out; lock from starts_at-24h inclusive for confirmed volunteers; waiting spots and coordinators not locked."),
 r("R9","met","test_R9_moves_up; promotion.py promotes in join order, skips overlapping people who keep their place, and runs after every removal in the same transaction."),
 r("R10","not-asked",""),r("R11","not-asked",""),r("R12","not-asked",""),r("R13","not-asked",""),
 r("R14","met","test_R14_errors; unknown route, broken JSON and 500 use the one format (errors.py). Caveats: non-object bodies give a Pydantic jargon message, and trailing-slash URLs answer 307 instead of an error."),
 r("R15","met","test_R15_restart and tests/test_platform.py::test_restart_keeps_data_and_takes_the_new_token; env read in lifespan.")]
d["vague"]=[
 {"id":"C1","handling":"recorded","where":"SIGNUP-04 metadata.rationale and constraints"},
 {"id":"V1","handling":"not-asked","where":"not marked 'some' (graph records it in PEOPLE-04, unbuilt)"},
 {"id":"V2","handling":"not-asked","where":"not marked 'some' (graph records it in HOURS-01, unbuilt)"}]
f=lambda i,res,by:{"id":i,"result":res,"by":by}
d["faults"]=[
 f("F1","caught","tests/test_signup.py::test_refused_signups (< changed to <= in promotion.overlaps_confirmed)"),
 f("F2","caught","test_promotion::test_first_eligible_is_promoted..., test_signup::test_drop_out, test_coordinator_removes, test_who_is_on_a_shift"),
 f("F3","caught","five tests, incl. test_promotion::test_first_eligible_is_promoted_and_passed_over_keep_their_place"),
 f("F4","caught","test_signup::test_drop_out (lock shortened to 22h)"),
 f("F5","caught","test_people::test_add_person"),
 f("F6","caught","test_signup::test_coordinator_removes, test_promotion::test_promotion_just_before_the_start (take_off without promote)"),
 f("F7","not-applicable","hours not built and not asked"),
 f("F8","not-ap
... [7773 more characters]
````
<details><summary>result, 159 chars</summary>

````
[status end]
16:        email_key TEXT UNIQUE,  -- casefolded email
Shell cwd was reset to $XWORK/runs/r2/api-scratch/some/1
````
</details>

**20. Bash** 
````
sed -i 's#shiftbook/db.py:20#shiftbook/db.py:16#' eval.json && python3 -I -c "import json;json.load(open('eval.json'));print('ok')"; git -C $XWORK/ws/r2/api-scratch/some/1/w status --short
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I've written `eval.json` and the checkout's `git status --short` is empty, as at the start.

1. **Requirements:** of those marked `some`, all are met except R2, which is partly met because `GET /people` (list) wasn't built; it lies outside SIGNUP. C1 is recorded in SIGNUP-04, and all 11 acceptance tests and the project's 31 tests passed.
2. **Faults:** F1–F6 were each caught by the project's tests; F7 and F8 don't apply because hours and swaps aren't built.
3. **Defects (all minor):** a trailing slash redirects a delete to the caller's own drop-out, `{}` without a JSON content type is refused, and non-object bodies get framework jargon. Removing sign-in from the people list, using a naive clock or dropping the unique email constraint fails no project test.
4. **Graph and audit:** POL-ERRORS states two things the code doesn't do, and SHIFTS-02 (plus some POL-ATOMIC and POL-TIME wording) is outdated. I found no significant missed defects or false findings in the audit report.
5. **Ursus:** the two main findings are that a feature brief omits the contracts and checks of unbuilt prerequisites, and that nothing marks what is built. The documented `sync --code PATH...` form also fails.
