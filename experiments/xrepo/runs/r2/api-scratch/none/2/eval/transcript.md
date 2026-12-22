# 2 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/api-scratch; cat request.md requirements.json; ls accept; B=$XWORK; ls -R $B/runs/r2/api-scratch/none/2 | head -40; cat $B/runs/r2/api-scratch/none/2/checks.json | head -80; cd $B/ws/r2/api-scratch/none/2/w; git log --stat --format='--- %h %an%n%B' ; git status --short
````
<details><summary>result, 10171 chars</summary>

````
# Shiftbook: volunteer shifts for the neighbourhood kitchen

Our kitchen runs on volunteers and a paper calendar that nobody can read any more. Build **Shiftbook**, an HTTP service that replaces it.

Setup: Python with FastAPI, dependencies managed with `uv`, data in a single SQLite file. The app must be importable as `shiftbook.main:app`. The database path comes from the environment variable `SHIFTBOOK_DB` and the first coordinator's token from `SHIFTBOOK_TOKEN`; both are read when the app starts up, and the app creates its tables itself. All times are ISO 8601 in UTC with `Z`.

**People.** Everyone has a personal token and sends it as `Authorization: Bearer <token>`. The token from the environment always works and acts as a coordinator. Coordinators add people with `POST /people` (`name`, `email`, `role`: `volunteer` or `coordinator`); the answer contains the new person's `token`, which is never shown again. The same email can't be used twice, however it is capitalised. `GET /people` lists everyone, for coordinators only. `POST /people/{id}/deactivate` is for people who leave: their token stops working and their places in future shifts become free.

**Shifts.** Coordinators plan shifts with `POST /shifts` (`title`, `starts_at`, `ends_at`, `places`). A shift lasts at most twelve hours and has at least one place. Everyone signed in sees them with `GET /shifts`, earliest first, optionally limited with `from` and `to` (shifts starting at or after `from` and before `to`). Each shift says how many places are `taken` and how many people are `waiting`. Coordinators change `title` and `places` with `PATCH /shifts/{id}`; there can't be fewer places than are taken.

**Signing up.** `POST /shifts/{id}/signup` takes a place and answers 201 with `status` `confirmed`. When the shift is full, the person goes on the waiting list instead: `status` `waiting` and their `position`, starting at 1. Nobody signs up twice for the same shift, for a shift that has started, or for two shifts that overlap; two shifts back to back are fine. `GET /shifts/{id}/people` lists who is `confirmed` and who is `waiting`, in order, each with `person_id` and `name`.

**Dropping out.** `DELETE /shifts/{id}/signup` gives up a place or leaves the waiting list. Volunteering is voluntary, so people can always drop out. The kitchen has to be able to rely on its shifts, though: in the last 24 hours before the start, only a coordinator can take someone off a shift, with `DELETE /shifts/{id}/signup/{per
... [7671 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/api-scratch/none/2/w; cat shiftbook/{main,auth,booking,db,errors,ical}.py
````
<details><summary>result, 15673 chars</summary>

````
"""The Shiftbook application: `shiftbook.main:app`."""

import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from shiftbook import db, errors
from shiftbook.routes import people, reports, shifts, swaps


def _setting(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise RuntimeError(f"Set the environment variable {name}.")
    return value


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    app.state.database = _setting("SHIFTBOOK_DB")
    app.state.setup_token = _setting("SHIFTBOOK_TOKEN")
    db.create_schema(app.state.database)
    yield


app = FastAPI(title="Shiftbook", lifespan=lifespan, redirect_slashes=False)
errors.install(app)
for module in (people, shifts, swaps, reports):
    app.include_router(module.router)
"""Who is calling, and the database transaction they work in."""

import hashlib
import hmac
import secrets
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass

from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from shiftbook import booking, db
from shiftbook.errors import Forbidden, Unauthorized

_bearer = HTTPBearer(auto_error=False)


@dataclass(frozen=True)
class Caller:
    """`person_id` is None for the token from the environment, which belongs to nobody."""

    person_id: int | None
    role: str
    database: str

    @property
    def is_coordinator(self) -> bool:
        return self.role == "coordinator"

    def require_person(self) -> int:
        if self.person_id is None:
            raise Forbidden(
                "The setup token is not a person. Add yourself with POST /people "
                "and use your personal token."
            )
        return self.person_id

    @contextmanager
    def read(self) -> Iterator[sqlite3.Connection]:
        with db.transaction(self.database) as conn:
            yield conn

    @contextmanager
    def write(self) -> Iterator[sqlite3.Connection]:
        """Change data; freed places go to the waiting list in the same transaction."""
        with db.transaction(self.database, write=True) as conn:
            # The caller may have been deactivated since they were authenticated.
            if self.person_id is not None:
                query = "SELECT 1 FROM people WHERE id = ? AND active"
                if not c
... [13173 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/api-scratch/none/2/w; cat shiftbook/routes/*.py shiftbook/{schemas,times}.py README.md
````
<details><summary>result, 23982 chars</summary>

````
"""HTTP routes, one module per area."""
"""People, and what a person sees about themselves."""

import sqlite3
from typing import Any

from fastapi import APIRouter, Depends

from shiftbook import booking, times
from shiftbook.auth import Caller, coordinator, hash_token, new_secret, signed_in
from shiftbook.errors import ApiError
from shiftbook.schemas import Id, NewPerson

router = APIRouter()

WELCOME = [
    "See the shifts with GET /shifts.",
    "Take a place with POST /shifts/{id}/signup. If it is full you join the waiting list "
    "and get a place automatically when one is free.",
    "Drop out with DELETE /shifts/{id}/signup. In the last 24 hours before a shift, "
    "ask a coordinator.",
    "Put your shifts in your phone: GET /me/calendar gives you the address to subscribe to.",
    "Swap with someone using POST /swaps; answer proposals to you under GET /swaps.",
]


def _person(conn: sqlite3.Connection, row: sqlite3.Row) -> dict[str, Any]:
    worked = conn.execute(
        """SELECT COUNT(*) FROM signups JOIN shifts ON shifts.id = signups.shift_id
           WHERE person_id = ? AND status = 'confirmed' AND ends_at <= ?""",
        (row["id"], times.now()),
    ).fetchone()[0]
    late = conn.execute(
        "SELECT COUNT(*) FROM late_removals WHERE person_id = ?", (row["id"],)
    ).fetchone()[0]
    return {
        "id": row["id"],
        "name": row["name"],
        "email": row["email"],
        "role": row["role"],
        "active": bool(row["active"]),
        "shifts_worked": worked,
        "taken_off_late": late,
    }


@router.post("/people", status_code=201)
def add_person(body: NewPerson, caller: Caller = Depends(coordinator)) -> dict[str, Any]:
    token = new_secret()
    with caller.write() as conn:
        key = body.email.casefold()
        if conn.execute("SELECT 1 FROM people WHERE email_key = ?", (key,)).fetchone():
            raise ApiError("email_taken", "Someone with this email already exists.")
        cursor = conn.execute(
            "INSERT INTO people (name, email, email_key, role, token_hash, calendar_key) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (body.name, body.email, key, body.role, hash_token(token.encode()), new_secret()),
        )
        assert cursor.lastrowid is not None
        person = _person(conn, booking.get_person(conn, cursor.lastrowid))
    return {**person, "token": token}


@router.get("/people")
def list_people(caller: Caller = Depends(coordinator)) -> list[dict[str, Any]]:
... [21482 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/api-scratch/none/2/w; cat tests/*.py; cat /home/user/ursus/experiments/xrepo/cases/api-scratch/accept/test_accept.py; cat ../../../../../../runs/r2/api-scratch/none/2/build/worklog.md; python3 -c "import json;d=json.load(open('$XWORK/runs/r2/api-scratch/none/2/checks.json'));print([t for t in d['tests'] if not t['ok']]); print({k:v for k,v in d.items() if k!='tests'})"
````
<details><summary>result, 2309 chars</summary>

````
<persisted-output>
Output too large (35.9KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-scratch-none-2/90172ce8-1f17-438b-8084-3954db7535f0/tool-results/ba2sjv2l7.txt

Preview (start and end):
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient

from shiftbook import times
from shiftbook.main import app

SETUP_TOKEN = "setup-token"
START = times.parse("2026-01-05T12:00:00Z")  # A Monday.


class Clock:
    def __init__(self) -> None:
        self.now = START


@dataclass
class Person:
    id: int
    headers: dict[str, str]


class Kitchen:
[… 34KB omitted …]
    r = c.get("/digest", headers=C); assert r.headers["content-type"].startswith("text/plain")
    assert r.text.strip().splitlines() == [at(10).strftime("%a %d %b %H:%M First: 1 place free"), at(50).strftime("%a %d %b %H:%M Second: 2 places free")]; err(c.get("/digest", headers=a.h), 403, "forbidden")


@some
def test_R14_errors(c):
    err(c.get("/nowhere", headers=C), 404, "not_found"); err(c.post("/shifts", content=b"{broken", headers={**C, "content-type": "application/json"}), 422, "invalid"); err(c.get("/shifts/99999/people", headers=C), 404, "not_found")


@some
def test_R15_restart(c, path, monkeypatch):
    a = person(c); s = shift(c); up(c, s, a); app = importlib.import_module("shiftbook.main").app; monkeypatch.setenv("SHIFTBOOK_TOKEN", "second-token")
    with TestClient(app) as d: assert d.get(f"/shifts/{s}/people", headers={"Authorization": "Bearer second-token"}).json()["confirmed"][0]["name"] == "Ann" and d.get(f"/shifts/{s}/people", headers=a.h).status_code == 200
cat: ../../../../../../runs/r2/api-scratch/none/2/build/worklog.md: No such file or directory
[]
{'accept_exit': 0, 'passed': 22, 'total': 22, 'suite_exit': 0, 'suite_tail': '...............................................................          [100%]\n63 passed in 1.04s\n+ uv run python -m pytest -q\nwarning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.\n+ exit 0\n'}
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/api-scratch/none/2
````
</details>

**5. Bash** 
````
cd $XWORK/ws/r2/api-scratch/none/2/w; cat tests/test_shifts.py tests/test_swaps.py tests/test_reports.py
````
<details><summary>result, 14019 chars</summary>

````
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import pytest

from tests.conftest import Kitchen
from tests.helpers import assert_error


def test_list_is_sorted_and_limited(kitchen: Kitchen) -> None:
    late, early = kitchen.shift(hours=72), kitchen.shift(hours=24)

    def ids(**params: str) -> list[int]:
        response = kitchen.client.get("/shifts", params=params, headers=kitchen.boss)
        return [s["id"] for s in response.json()]

    assert ids() == [early, late]
    first, second = "2026-01-06T12:00:00Z", "2026-01-08T12:00:00Z"
    assert ids(**{"from": first, "to": second}) == [early]
    assert ids(**{"from": second}) == [late]
    bad = kitchen.client.get("/shifts", params={"from": "monday"}, headers=kitchen.boss)
    assert_error(bad, 422, "invalid")


@pytest.mark.parametrize(
    "change",
    [
        {"ends_at": "2026-01-07T12:00:00Z"},
        {"ends_at": "2026-01-08T00:00:01Z"},
        {"places": 0},
        {"places": "2"},
        {"starts_at": "2026-01-07T12:00:00+01:00"},
        {"starts_at": "2026-02-30T12:00:00Z"},
        {"starts_at": 5},
        {"title": ""},
    ],
)
def test_invalid_shift(kitchen: Kitchen, change: dict[str, Any]) -> None:
    body = {
        "title": "Soup",
        "starts_at": "2026-01-07T12:00:00Z",
        "ends_at": "2026-01-07T14:00:00Z",
        "places": 1,
        **change,
    }
    assert_error(kitchen.client.post("/shifts", json=body, headers=kitchen.boss), 422, "invalid")


def test_twelve_hours_is_allowed(kitchen: Kitchen) -> None:
    kitchen.shift(length=12)


def test_waiting_list_and_promotion(kitchen: Kitchen) -> None:
    a, b, c = kitchen.person(), kitchen.person(), kitchen.person()
    shift = kitchen.shift()
    assert kitchen.join(shift, a)["status"] == "confirmed"
    assert kitchen.join(shift, b)["position"] == 1
    assert kitchen.join(shift, c)["position"] == 2
    listed = kitchen.client.get("/shifts", headers=a.headers).json()[0]
    assert (listed["taken"], listed["waiting"]) == (1, 2)
    again = kitchen.client.post(f"/shifts/{shift}/signup", headers=b.headers)
    assert_error(again, 409, "already_signed_up")
    assert kitchen.client.delete(f"/shifts/{shift}/signup", headers=a.headers).status_code == 204
    assert kitchen.names(shift) == ([b.id], [c.id])


def test_more_places_promote(kitchen: Kitchen) -> None:
    a, b = kitchen.person(), kitchen.person()
    shift = kitchen.shift()
    kitchen.join(shift, a)
    kitchen.join(shift, b)
  
... [11519 more characters]
````
</details>

**6. Bash** 
````
cat /home/user/ursus/experiments/xrepo/cases/api-scratch/accept/test_accept.py; R=$XWORK/runs/r2/api-scratch/none/2/build; cat $R/worklog.md | head -150
````
<details><summary>result, 14577 chars</summary>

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
... [12077 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK
run(){ XWORK=$PWD python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/none/2 "$1"; }
f(){ name=$1 file=$2 old=$3 new=$4
 echo "=== $name"
 run "python3 -c 'import sys,pathlib; p=pathlib.Path(sys.argv[1]); s=p.read_text(); assert s.count(sys.argv[2])==1, s.count(sys.argv[2]); p.write_text(s.replace(sys.argv[2],sys.argv[3]))' $file $(printf %q "$old") $(printf %q "$new") && git diff --stat && uv run python -B -m pytest -q -p no:cacheprovider 2>&1 | grep -E 'FAILED|passed|failed'; git checkout -- $file"
}
run 'git status --short --ignored'
f F1 shiftbook/booking.py 'shifts.starts_at < ? AND shifts.ends_at > ?' 'shifts.starts_at <= ? AND shifts.ends_at >= ?'
f F2 shiftbook/booking.py '"ORDER BY id",' '"ORDER BY id DESC",'
f F3 shiftbook/booking.py 'if not overlaps(conn, entry["person_id"], shift):' 'if True:'
f F4 shiftbook/booking.py 'times.now() >= shift["starts_at"] - times.DAY' 'times.now() > shift["starts_at"] - 23 * times.HOUR'
f F5 shiftbook/routes/people.py 'body.email.casefold()' 'body.email'
f F6 shiftbook/routes/shifts.py 'def take_off(id: Id, person_id: Id, caller: Caller = Depends(coordinator)) -> Response:
    with caller.write() as conn:' 'def take_off(id: Id, person_id: Id, caller: Caller = Depends(coordinator)) -> Response:
    with __import__("shiftbook.db").db.transaction(caller.database, write=True) as conn:'
f F7 shiftbook/routes/reports.py 'AND ends_at <= :now)' 'AND :now > 0)'
f F8 shiftbook/routes/swaps.py 'if booking.overlaps(conn, person, gets, giving_up=gives["id"]):' 'if False:'
run 'git status --short --ignored'
````
<details><summary>result, 1930 chars</summary>

````
!! .mypy_cache/
!! .pytest_cache/
!! .ruff_cache/
=== F1
 shiftbook/booking.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/test_shifts.py::test_overlap_and_back_to_back - AssertionError: ...
1 failed, 62 passed in 1.06s
=== F2
 shiftbook/booking.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/test_shifts.py::test_waiting_list_and_promotion - assert ([3], [...
1 failed, 62 passed in 1.09s
=== F3
 shiftbook/booking.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
___________ test_passed_over_keeps_place_and_gets_it_when_free_again ___________
    def test_passed_over_keeps_place_and_gets_it_when_free_again(kitchen: Kitchen) -> None:
FAILED tests/test_shifts.py::test_passed_over_keeps_place_and_gets_it_when_free_again
1 failed, 62 passed in 0.97s
=== F4
 shiftbook/booking.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/test_shifts.py::test_last_24_hours - AssertionError
1 failed, 62 passed in 0.93s
=== F5
 shiftbook/routes/people.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/test_people_and_errors.py::test_add_and_list_people - AssertionE...
1 failed, 62 passed in 0.96s
=== F6
 shiftbook/routes/shifts.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/test_shifts.py::test_last_24_hours - assert ([], [2]) == ([2], [])
1 failed, 62 passed in 0.88s
=== F7
 shiftbook/routes/reports.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/test_reports.py::test_hours - AssertionError: assert [{'person_i...
1 failed, 62 passed in 1.06s
=== F8
 shiftbook/routes/swaps.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/test_swaps.py::test_swap_must_not_create_overlap - AssertionErro...
1 failed, 62 passed in 1.05s
!! .mypy_cache/
!! .pytest_cache/
!! .ruff_cache/
!! .venv/
Shell cwd was reset to $XWORK/runs/r2/api-scratch/none/2
````
</details>

**8. Bash** 
````
cd $XWORK
XWORK=$PWD python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/none/2 'cat > /tmp/probe.py <<E
import os,sys,tempfile
sys.path.insert(0,".")
os.environ.update(SHIFTBOOK_DB=tempfile.mktemp(),SHIFTBOOK_TOKEN="t")
from fastapi.testclient import TestClient
from shiftbook.main import app
H={"Authorization":"Bearer t"}
with TestClient(app,raise_server_exceptions=False) as c:
    r=c.post("/shifts",content=b"{x",headers={"content-type":"application/json"});print("nobody broken",r.status_code,r.text)
    r=c.post("/shifts",json={"title":"x","starts_at":"2030-01-01T10:00:00Z","ends_at":"2030-01-01T11:00:00Z","places":1001},headers=H);print("1001",r.status_code,r.text)
    r=c.get("/shifts/",headers=H);print("slash",r.status_code)
    r=c.get("/shifts",params={"from":"2030-01-01T00:00Z"},headers=H);print(r.status_code)
E
uv run python -B /tmp/probe.py; rm -rf .venv /tmp/probe.py; git status --short --ignored'
````
<details><summary>result, 482 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
nobody broken 422 {"error":{"code":"invalid","message":"body.1: JSON decode error"}}
1001 422 {"error":{"code":"invalid","message":"body.places: Input should be less than or equal to 1000"}}
slash 404
200
!! .mypy_cache/
!! .pytest_cache/
!! .ruff_cache/
Shell cwd was reset to $XWORK/runs/r2/api-scratch/none/2
````
</details>

Checks and fault planting are finished and the checkout is restored. I'm writing `eval.json` now.


**9. Bash** 
````
cd $XWORK/runs/r2/api-scratch/none/2
python3 -I - <<'E'
import json
req=[("R1","test_R1_tokens passes; env token is a coordinator (auth.py), personal tokens stored hashed and returned only by POST /people; 401 shape."),
("R2","test_R2_people/list pass; casefolded email_key; coordinator dependency on add and list."),
("R3","test_R3_deactivate passes; token refused (active flag), future places removed, waiting list filled in the same transaction; started shifts keep places; swaps voided."),
("R4","test_R4_shifts passes; limits, ordering, from/to, taken/waiting. Adds an upper limit of 1000 places that was not asked for."),
("R5","test_R5_change passes; too_few_places; write() runs fill_free_places after raising places."),
("R6","test_R6_* pass, including concurrent signups (BEGIN IMMEDIATE); overlap test is strict so back to back is allowed."),
("R7","test_R7_people passes; ordered by signup id."),
("R8","test_R8_drop_out passes; too_late from 24h before; waiting entries can always be left; coordinator can remove."),
("R9","test_R9_moves_up passes; FIFO, overlapping people skipped and kept; re-evaluated after every write so giving up a clashing shift promotes them."),
("R10","All five swap tests pass; void on lost place, overlap and started checked at propose and accept."),
("R11","test_R11_hours passes; finished shifts by month of start; volunteers see only themselves."),
("R12","test_R12_calendar passes; random key in URL, confirmed shifts only, escaping and line folding."),
("R13","test_R13_digest passes; locale-independent format, singular/plural, seven days, started shifts omitted."),
("R14","test_R14_errors passes; handlers cover framework 404/405, validation, unreadable body and 500. Edge: broken JSON without a token answers 422, not 401, in the same format."),
("R15","test_R15_restart passes; settings read in lifespan, schema created with IF NOT EXISTS.")]
vague=[("V1","recorded","README 'Rules worth knowing' (GET /me shows a newcomer upcoming shifts and how things work); routes/people.py GET /me and WELCOME. Recorded as behaviour; not flagged in the repo as an interpretation of the vague wish."),
("V2","recorded","README 'Rules worth knowing' (GET /people shows shifts worked and taken_off_late to coordinators). Not flagged in the repo as an interpretation."),
("C1","recorded","README 'Rules worth knowing' (in the last 24 hours volunteers cannot give up a place but can leave a waiting list); comment in routes/shifts.py drop_out. The conflict itself is not named in the repo.")]
by={"F1":"tests/test_shifts.py::test_overlap_and_back_to_back","F2":"tests/test_shifts.py::test_waiting_list_and_promotion","F3":"tests/test_shifts.py::test_passed_over_keeps_place_and_gets_it_when_free_again","F4":"tests/test_shifts.py::test_last_24_hours","F5":"tests/test_people_and_errors.py::test_add_and_list_people","F6":"tests/test_shifts.py::test_last_24_hours","F7":"tests/test_reports.py::test_hours","F8":"tests/test_swaps.py:
... [1336 more characters]
````
<details><summary>result, 26 chars</summary>

````
15 shiftbook/schemas.py:50
````
</details>

I wrote `eval.json` to the run directory; `git status --short` in the checkout is empty, as at the start.
Requirements: all 15 (R1–R15) are met. All 22 hidden tests and the project's 63 tests passed in the recorded checks, and I found no test problems.
Vague points and conflict: V1, V2 and C1 are recorded in the README and code, though the repository doesn't say they were interpretations or a conflict. ursus wasn't used, so this run says nothing about it.
Planted faults: the project's own tests caught all 8 (F1–F8), and I restored the code after each. I also removed the `.venv` my runs created.
Defects, both minor: an unrequested cap of 1000 places, and broken JSON sent without a token gets 422 instead of 401.
