# 2 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/api-scratch; cat request.md requirements.json; ls accept; cd $XWORK/runs/r2/api-scratch/all/2; ls -R . | head -60; cat checks.json
````
<details><summary>result, 11172 chars</summary>

````
# Shiftbook: volunteer shifts for the neighbourhood kitchen

Our kitchen runs on volunteers and a paper calendar that nobody can read any more. Build **Shiftbook**, an HTTP service that replaces it.

Setup: Python with FastAPI, dependencies managed with `uv`, data in a single SQLite file. The app must be importable as `shiftbook.main:app`. The database path comes from the environment variable `SHIFTBOOK_DB` and the first coordinator's token from `SHIFTBOOK_TOKEN`; both are read when the app starts up, and the app creates its tables itself. All times are ISO 8601 in UTC with `Z`.

**People.** Everyone has a personal token and sends it as `Authorization: Bearer <token>`. The token from the environment always works and acts as a coordinator. Coordinators add people with `POST /people` (`name`, `email`, `role`: `volunteer` or `coordinator`); the answer contains the new person's `token`, which is never shown again. The same email can't be used twice, however it is capitalised. `GET /people` lists everyone, for coordinators only. `POST /people/{id}/deactivate` is for people who leave: their token stops working and their places in future shifts become free.

**Shifts.** Coordinators plan shifts with `POST /shifts` (`title`, `starts_at`, `ends_at`, `places`). A shift lasts at most twelve hours and has at least one place. Everyone signed in sees them with `GET /shifts`, earliest first, optionally limited with `from` and `to` (shifts starting at or after `from` and before `to`). Each shift says how many places are `taken` and how many people are `waiting`. Coordinators change `title` and `places` with `PATCH /shifts/{id}`; there can't be fewer places than are taken.

**Signing up.** `POST /shifts/{id}/signup` takes a place and answers 201 with `status` `confirmed`. When the shift is full, the person goes on the waiting list instead: `status` `waiting` and their `position`, starting at 1. Nobody signs up twice for the same shift, for a shift that has started, or for two shifts that overlap; two shifts back to back are fine. `GET /shifts/{id}/people` lists who is `confirmed` and who is `waiting`, in order, each with `person_id` and `name`.

**Dropping out.** `DELETE /shifts/{id}/signup` gives up a place or leaves the waiting list. Volunteering is voluntary, so people can always drop out. The kitchen has to be able to rely on its shifts, though: in the last 24 hours before the start, only a coordinator can take someone off a shift, with `DELETE /shifts/{id}/signup/{per
... [8672 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/2/w; git log --stat --format='--- %h %an %s%n%b' | head -150; git status --short; git ls-files | head -80
````
<details><summary>result, 10993 chars</summary>

````
--- 1da32b8 Dev Add monthly hours, the calendar feed and the hallway digest
GET /hours, GET /me/calendar, the feed at /calendar/{secret}.ics and
GET /digest. Calendar secrets live in a new table, created on startup.

Open decisions:
- Hours: the total is rounded once, halves up (alternative: per shift or half-even) - HOURS-MONTH
- Hours: "more than 0" and the order use the rounded number (alternative: raw duration) - HOURS-MONTH, DEC-RELIABLE
- Calendar secret is stored unhashed, made on first request (alternative: derive it from a server key) - CALENDAR-URL
- A feed without shifts has no component, against RFC 5545 (alternative: placeholder component) - CALENDAR-FEED
- Server access logs are not the application's logging; no filter added (alternative: redact uvicorn's access log) - CALENDAR-FEED
- Digest title ties ignore case (alternative: code point order) - DIGEST-WEEK


 shiftbook/db.py                              |   7 ++
 shiftbook/digest.py                          |  64 +++++++++++
 shiftbook/feed.py                            | 120 ++++++++++++++++++++
 shiftbook/hours.py                           |  86 ++++++++++++++
 shiftbook/main.py                            |  15 ++-
 specgraph/nodes/behaviors/CALENDAR-FEED.json |   7 +-
 specgraph/nodes/behaviors/CALENDAR-URL.json  |   5 +-
 specgraph/nodes/behaviors/DIGEST-WEEK.json   |   8 +-
 specgraph/nodes/behaviors/HOURS-MONTH.json   |   8 +-
 specgraph/nodes/decisions/DEC-RELIABLE.json  |   2 +-
 tests/test_calendar_feed.py                  | 163 +++++++++++++++++++++++++++
 tests/test_calendar_url.py                   |  57 ++++++++++
 tests/test_dec_reliable.py                   |  25 ++++
 tests/test_digest_week.py                    | 139 +++++++++++++++++++++++
 tests/test_hours_month.py                    | 145 ++++++++++++++++++++++++
 15 files changed, 842 insertions(+), 9 deletions(-)
--- ced5197 Dev Add swap proposals: propose, list, accept and decline
Accepting replaces both signups with new ones in one transaction, which
voids every other proposal bound to them; promotion runs only afterwards.

Open decisions:
- An id in a swap body holding an unpaired surrogate is 422 invalid; alternative: 404 (SWAPS-PROPOSE).
- An open, non-void proposal for started shifts can still be declined; alternative: 409 started (SWAPS-DECLINE).


 shiftbook/db.py                              |
... [8493 more characters]
````
</details>

**3. Bash** 
````
cat /home/user/ursus/experiments/xrepo/cases/api-scratch/accept/test_accept.py; cat /home/user/ursus/experiments/xrepo/run2.py | head -120
````
<details><summary>result, 21722 chars</summary>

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
... [19222 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/2/w/shiftbook; cat main.py auth.py db.py wire.py errors.py clock.py
````
<details><summary>result, 11875 chars</summary>

````
"""The application: `shiftbook.main:app`."""

import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from shiftbook import (
    db,
    digest,
    errors,
    feed,
    hours,
    people,
    shifts,
    signups,
    swaps,
)


def _required(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(
            f"Set the environment variable {name} before starting Shiftbook."
        )
    return value


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    app.state.db_path = _required("SHIFTBOOK_DB")
    app.state.token = _required("SHIFTBOOK_TOKEN")
    db.create_tables(app.state.db_path)
    yield


app = FastAPI(
    title="Shiftbook",
    lifespan=lifespan,
    redirect_slashes=False,
    responses={
        422: {"model": errors.ErrorBody, "description": "The request is invalid."}
    },
)
errors.install(app)
app.include_router(people.router)
app.include_router(shifts.router)
app.include_router(signups.router)
app.include_router(swaps.router)
app.include_router(hours.router)
app.include_router(feed.router)
app.include_router(digest.router)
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
        "unauthori
... [9375 more characters]
````
</details>

**5. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/2/w/shiftbook; cat people.py shifts.py signups.py
````
<details><summary>result, 18206 chars</summary>

````
"""Adding, listing and deactivating people."""

import secrets
import sqlite3
import uuid
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Request
from pydantic import AfterValidator, BaseModel

from shiftbook import auth, db, signups
from shiftbook.errors import ApiError
from shiftbook.wire import Label, RequestBody, printable

router = APIRouter(dependencies=[Depends(auth.coordinator)])

Role = Literal["volunteer", "coordinator"]


def _email(value: str) -> str:
    value = printable(value.strip())
    local, at, domain = value.partition("@")
    if not (local and at and domain) or "@" in domain:
        raise ValueError(
            "expected an address with exactly one @ and text on both sides"
        )
    if len(value) > 254:
        raise ValueError("expected at most 254 characters")
    return value


class NewPerson(RequestBody):
    name: Label
    email: Annotated[str, AfterValidator(_email)]
    role: Role


class Person(BaseModel):
    id: str
    name: str
    email: str
    role: Role
    active: bool


class PersonWithToken(Person):
    token: str


def _person(row: sqlite3.Row) -> Person:
    return Person(
        id=row["id"],
        name=row["name"],
        email=row["email"],
        role=row["role"],
        active=bool(row["active"]),
    )


@router.post(
    "/people",
    status_code=201,
    summary="Add a person and get the token they sign in with, which is shown only this once.",
)
def add_person(new: NewPerson, request: Request) -> PersonWithToken:
    email_key = new.email.casefold()
    person_id = uuid.uuid4().hex
    with db.write(request.app.state.db_path) as connection:
        if connection.execute(
            "SELECT 1 FROM people WHERE email_key = ?", (email_key,)
        ).fetchone():
            raise ApiError(
                "email_taken",
                "Someone already has this email address; find them with GET /people.",
            )
        token = secrets.token_urlsafe(32)
        connection.execute(
            "INSERT INTO people (id, name, email, email_key, role, active, token_hash)"
            " VALUES (?, ?, ?, ?, ?, 1, ?)",
            (
                person_id,
                new.name,
                new.email,
                email_key,
                new.role,
                auth.token_hash(token.encode()),
            ),
        )
    return PersonWithToken(
        id=person_id,
        name=new.name,
        email=new.email,
        role=new.role,
       
... [15706 more characters]
````
</details>

**6. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/2/w/shiftbook; cat swaps.py hours.py feed.py digest.py ../pyproject.toml ../.gitignore; ls ..
````
<details><summary>result, 17011 chars</summary>

````
"""Swapping confirmed places by proposal and answer."""

import sqlite3
import uuid
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel

from shiftbook import auth, clock, db, signups
from shiftbook.errors import ApiError
from shiftbook.wire import Id, RequestBody, format_time

router = APIRouter()


class NewSwap(RequestBody):
    shift_id: Id
    person_id: Id
    their_shift_id: Id


class Swap(BaseModel):
    id: str
    proposer_id: str
    shift_id: str
    person_id: str
    their_shift_id: str
    status: Literal["open", "accepted", "declined"]


def _swap(row: sqlite3.Row) -> Swap:
    return Swap(**{field: row[field] for field in Swap.model_fields})


def _void(message: str) -> ApiError:
    return ApiError("swap_void", message)


def _check(
    connection: sqlite3.Connection,
    proposer_id: str,
    shift: sqlite3.Row,
    person_id: str,
    their_shift: sqlite3.Row,
) -> None:
    """Refuse a swap of two held places that cannot be carried out now."""
    now = format_time(clock.now())
    if shift["starts_at"] <= now or their_shift["starts_at"] <= now:
        raise ApiError(
            "started", "One of the two shifts has already started; swap later ones."
        )
    # Who would receive which shift, and which one they give up for it.
    moves = [(proposer_id, their_shift, shift), (person_id, shift, their_shift)]
    for receiver, received, _ in moves:
        held = signups.find_signup(connection, received["id"], receiver)
        if held is not None and held["status"] == "confirmed":
            raise ApiError(
                "already_signed_up",
                "One of you already has a place on the shift they would receive;"
                " pick another shift.",
            )
    for receiver, received, given in moves:
        if signups.overlaps(connection, receiver, received, giving_up=given["id"]):
            raise ApiError(
                "overlap",
                "One of you would have two shifts at the same time;"
                " pick another shift or drop the clashing one first.",
            )


@router.post(
    "/swaps",
    status_code=201,
    summary="Propose to swap your place on a shift for someone's place on another.",
)
def propose_swap(
    new: NewSwap,
    request: Request,
    proposer_id: Annotated[str, Depends(auth.person)],
) -> Swap:
    if new.shift_id == new.their_shift_id:
        raise ApiError("invalid", "Name two different shif
... [14511 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/2/w/specgraph; cat graph.json; for f in nodes/{layers,foundations,decisions}/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 20050 chars</summary>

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
... [17550 more characters]
````
</details>

**8. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/2/w/specgraph; for f in nodes/{features,domains,policies}/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 10914 chars</summary>

````
=== nodes/features/CALENDAR.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "CALENDAR",
  "type": "feature",
  "title": "Calendar feed",
  "description": "Personal iCalendar subscription of one's confirmed shifts.",
  "links": {
    "depends_on": [
      "PLATFORM"
    ],
    "contains": [
      "CALENDAR-URL",
      "CALENDAR-FEED"
    ]
  }
}
=== nodes/features/DIGEST.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DIGEST",
  "type": "feature",
  "title": "Hallway digest",
  "description": "Plain-text list of shifts in the coming week that still need people.",
  "links": {
    "depends_on": [
      "PLATFORM"
    ],
    "contains": [
      "DIGEST-WEEK"
    ]
  }
}
=== nodes/features/HOURS.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "HOURS",
  "type": "feature",
  "title": "Worked hours",
  "description": "Monthly report of hours worked.",
  "links": {
    "depends_on": [
      "PLATFORM"
    ],
    "contains": [
      "HOURS-MONTH"
    ]
  }
}
=== nodes/features/PEOPLE.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "PEOPLE",
  "type": "feature",
  "title": "People and access",
  "description": "Personal tokens, roles, adding, listing and deactivating people.",
  "links": {
    "depends_on": [
      "PLATFORM"
    ],
    "contains": [
      "DOM-PERSON",
      "PEOPLE-ADD",
      "PEOPLE-LIST",
      "PEOPLE-DEACT"
    ]
  }
}
=== nodes/features/SHIFTS.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SHIFTS",
  "type": "feature",
  "title": "Shifts",
  "description": "Coordinators plan shifts; everyone signed in sees them.",
  "links": {
    "depends_on": [
      "PLATFORM"
    ],
    "contains": [
      "DOM-SHIFT",
      "SHIFTS-PLAN",
      "SHIFTS-LIST",
      "SHIFTS-CHANGE"
    ]
  }
}
=== nodes/features/SIGNUP.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SIGNUP",
  "type": "feature",
  "title": "Signing up and waiting list",
  "description": "Taking and giving up places, the waiting list and automatic promotion.",
  "links": {
    "depends_on": [
      "PLATFORM"
    ],
    "contains": [
      "DOM-SIGNUP",
      "POL-PROMOTE",
      "SIGNUP-TAKE",
      "SIGNUP-WHO",
      "SIGNUP-DROP",
      "SIGNUP-REMOVE"
    ]
  }
}
=== nodes/features/SWAPS.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SWAPS",
  "type": "feature",
  "title
... [8414 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/2/w/specgraph; for f in nodes/behaviors/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 21058 chars</summary>

````
=== nodes/behaviors/CALENDAR-FEED.json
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
        "the address of a deactivated person is 404",
        "without a confirmed shift the answer is a VCALENDAR without components",
        "the application's log records and output do not contain the secret"
      ]
    }
  ],
  "constraints": [
    "The feed is the one route that needs no token; its secret is not logged by the application.",
    "Without a confirmed shift the VCALENDAR has no component; this departs from RFC 5545, which asks for at least one, rather than adding a placeholder."
  ],
  "links": {
    "depends_on": [
      "CALENDAR-URL"
    ]
  }
}
=== nodes/behaviors/CALENDAR-URL.json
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
        "the same person gets the same url again, also after a restart",
        "two people get different urls",
        "the url contains at least 32 characters from a cryptographic random source and neither the person id no
... [18558 more characters]
````
</details>

**10. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/2; ls skill eval graph author 2>/dev/null; cat units.json skill/result.json | head -150; for f in */worklog.md; do echo "=== $f"; cat $f; done
````
<details><summary>result, 11895 chars</summary>

````
eval:
prompt.md
stderr.log
stream.jsonl

graph:
graph.json
nodes

skill:
prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
ursus-calls.jsonl
worklog.md
{
 "units": [
  {
   "id": "U1",
   "title": "Scaffolding, platform conventions, people and shift planning",
   "nodes": [
    "FND-APP",
    "PEOPLE-ADD",
    "PEOPLE-LIST",
    "SHIFTS-PLAN",
    "SHIFTS-LIST"
   ]
  },
  {
   "id": "U2",
   "title": "Signing up, dropping out, waiting list, changing shifts, deactivation",
   "nodes": [
    "SIGNUP-TAKE",
    "SIGNUP-WHO",
    "SIGNUP-DROP",
    "SIGNUP-REMOVE",
    "SHIFTS-CHANGE",
    "PEOPLE-DEACT"
   ]
  },
  {
   "id": "U3",
   "title": "Swapping shifts",
   "nodes": [
    "SWAPS-PROPOSE",
    "SWAPS-INBOX",
    "SWAPS-ACCEPT",
    "SWAPS-DECLINE"
   ]
  },
  {
   "id": "U4",
   "title": "Hours, calendar feed and hallway digest",
   "nodes": [
    "HOURS-MONTH",
    "CALENDAR-URL",
    "CALENDAR-FEED",
    "DIGEST-WEEK"
   ]
  }
 ],
 "dropped": []
}{
 "outcome": "success",
 "is_error": false,
 "turns": 22,
 "tool_calls": 21,
 "minutes": 6.7,
 "cost_usd": 0.76,
 "final": "The code matches the graph almost everywhere. I found three small places where it departs from a node or may, and several verifications that still pass when the behaviour they cover is broken. All 32 nodes with a verification pass (333 tests in the full suite), and `ursus check --strict` and `ursus lint` report nothing.\n\nI audited all 18 behaviours, 8 decisions, 4 domains, the policy and the foundation. I changed nothing in the repository.\n\n## Findings\n\n| Node | Claim | Verification | Evidence |\n|---|---|---|---|\n| DEC-AUTH | **Code bug** (very minor) | **Weak** | See 1 and 2 below |\n| SIGNUP-WHO | Holds | **Weak** | With authentication removed from `GET /shifts/{id}/people`, all 333 tests still pass |\n| DEC-STORE | Holds | **Weak** | With `PATCH /shifts/{id}` or deactivation changed to run without the write transaction, all 333 tests still pass |\n| DEC-NEWCOMERS | **Code bug** (minor) | **Weak** | See 3. With every error message replaced by `\"Error.\"`, its test file passes; only two drop-out tests elsewhere fail |\n| CALENDAR-FEED | **Unclear** | **Weak** | See 4 |\n| DEC-API | **Unclear** | Good | See 5 |\n| DEC-CLOCK | Holds | **Weak** | The test searches source text. A clock read through `time.time_ns()` passes it; only an hours test fails |\n| DOM-PERSON | Holds | **Weak** | With coordinators refused on sign-up, swap and calendar routes, its test file pa
... [9395 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/2; for f in */ursus-calls.jsonl; do echo "=== $f"; cut -c1-300 $f; done; ls ../graph/; ls ../graph/*/author* ../graph/2/build* 2>/dev/null; ls ../graph/2 ; wc -c briefs/*
````
<details><summary>result, 10602 chars</summary>

````
=== build-U1/ursus-calls.jsonl
{"argv": ["check", "--strict"], "exit": 0, "ms": 4, "stdout_bytes": 29, "stdout_head": "ok: 0 error(s), 0 warning(s)\n", "stderr": ""}
{"argv": ["affected", "DEC-API"], "exit": 0, "ms": 2, "stdout_bytes": 1544, "stdout_head": "decided PEOPLE 1 People and access\ndecided SHIFTS 1 Shifts\ndecided SIGNUP 1 Signing up and waiting list\ndecided SWAPS 1 Swapping shifts\ndecided HOURS 1 Worked hours\ndecided CALENDAR 1 Calendar feed\ndeci
{"argv": ["affected", "DOM-PERSON"], "exit": 0, "ms": 2, "stdout_bytes": 184, "stdout_head": "constrained HOURS-MONTH 0 Monthly worked hours\nimplementers PEOPLE-ADD 1 Add a person\nimplementers PEOPLE-DEACT 1 Deactivate a person who leaves\nimplementers PEOPLE-LIST 1 List people\n", "stderr": ""}
{"argv": ["affected", "DEC-CLOCK"], "exit": 0, "ms": 2, "stdout_bytes": 1544, "stdout_head": "decided PEOPLE 1 People and access\ndecided SHIFTS 1 Shifts\ndecided SIGNUP 1 Signing up and waiting list\ndecided SWAPS 1 Swapping shifts\ndecided HOURS 1 Worked hours\ndecided CALENDAR 1 Calendar feed\nde
{"argv": ["affected", "DEC-STORE"], "exit": 0, "ms": 2, "stdout_bytes": 1529, "stdout_head": "decided PEOPLE 1 People and access\ndecided SHIFTS 1 Shifts\ndecided SIGNUP 1 Signing up and waiting list\ndecided SWAPS 1 Swapping shifts\ndecided HOURS 1 Worked hours\ndecided CALENDAR 1 Calendar feed\nde
{"argv": ["affected", "DEC-ERRORS"], "exit": 0, "ms": 2, "stdout_bytes": 1531, "stdout_head": "decided PEOPLE 1 People and access\ndecided SHIFTS 1 Shifts\ndecided SIGNUP 1 Signing up and waiting list\ndecided SWAPS 1 Swapping shifts\ndecided HOURS 1 Worked hours\ndecided CALENDAR 1 Calendar feed\nd
{"argv": ["affected", "DEC-AUTH"], "exit": 0, "ms": 2, "stdout_bytes": 1527, "stdout_head": "decided PEOPLE 1 People and access\ndecided SHIFTS 1 Shifts\ndecided SIGNUP 1 Signing up and waiting list\ndecided SWAPS 1 Swapping shifts\ndecided HOURS 1 Worked hours\ndecided CALENDAR 1 Calendar feed\ndec
{"argv": ["affected", "PEOPLE-LIST"], "exit": 0, "ms": 2, "stdout_bytes": 0, "stdout_head": "", "stderr": ""}
{"argv": ["affected", "SHIFTS-LIST"], "exit": 0, "ms": 2, "stdout_bytes": 0, "stdout_head": "", "stderr": ""}
{"argv": ["fmt"], "exit": 0, "ms": 3, "stdout_bytes": 18, "stdout_head": "0 file(s) changed\n", "stderr": ""}
{"argv": ["check", "--strict"], "exit": 0, "ms": 4, "stdout_bytes": 29, "stdout_head": "ok: 0 error(s), 0 warning(s)\n", "stderr": ""}
{"argv": ["fmt", "--check"], "exit": 0, "ms": 2, "stdout_bytes": 
... [8102 more characters]
````
</details>

**12. Bash** 
````
cd $XWORK/runs/r2/api-scratch; ls graph/2 graph/2/*; cat graph/2/author/worklog.md; cat graph/2/author/ursus-calls.jsonl | cut -c1-250; cat graph/2/author/result.json
````
<details><summary>result, 24252 chars</summary>

````
graph/2/change.patch
graph/2/dirty.txt
graph/2/done
graph/2/log.txt

graph/2:
author
change.patch
dirty.txt
done
graph
log.txt

graph/2/author:
prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
units.json
ursus-calls.jsonl
worklog.md

graph/2/graph:
graph.json
nodes
# Work log

- **`ursus new` cannot set every field** (minor). Tried to create nodes with their own `constraints`, `metadata.notes` and `rejected_alternatives` from the CLI; there are no flags for them. Wanted flags. Wrote a script that calls `ursus new` and then patches the JSON files, followed by `ursus fmt` and `check`.
{"argv": ["new", "--help"], "exit": 0, "ms": 1, "stdout_bytes": 969, "stdout_head": "Create a node (validated against the schema before writing) and index it\n\nUsage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>\n\nArguments:\n  <TY>  Node type, e.
{"argv": ["context", "--help"], "exit": 0, "ms": 1, "stdout_bytes": 513, "stdout_head": "What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once\n\nUsage:
{"argv": ["init", "PEOPLE", "--title", "People and access", "--description", "Personal tokens, roles, adding, listing and deactivating people."], "exit": 0, "ms": 3, "stdout_bytes": 20, "stdout_head": "started ./specgraph\n", "stderr": ""}
{"argv": ["new", "feature", "SHIFTS", "--title", "Shifts", "--description", "Coordinators plan shifts; everyone signed in sees them."], "exit": 0, "ms": 4, "stdout_bytes": 35, "stdout_head": "created nodes/features/SHIFTS.json\n", "stderr": ""}
{"argv": ["new", "feature", "SIGNUP", "--title", "Signing up and waiting list", "--description", "Taking and giving up places, the waiting list and automatic promotion."], "exit": 0, "ms": 3, "stdout_bytes": 35, "stdout_head": "created nodes/features
{"argv": ["new", "feature", "SWAPS", "--title", "Swapping shifts", "--description", "Two people exchange confirmed places by proposal and answer."], "exit": 0, "ms": 3, "stdout_bytes": 34, "stdout_head": "created nodes/features/SWAPS.json\n", "stderr
{"argv": ["new", "feature", "HOURS", "--title", "Worked hours", "--description", "Monthly report of hours worked."], "exit": 0, "ms": 3, "stdout_bytes": 34, "stdout_head": "created nodes/features/HOURS.json\n", "stderr": ""}
{"argv": ["new", "feature", "CALENDAR", "--title", "Calendar feed", "--description", "Personal iCalendar subscription of one's confirmed shifts."], "exit": 0, "ms": 3, "stdout_bytes"
... [21752 more characters]
````
</details>

**13. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/2/briefs; cat U2.md
````
<details><summary>result, 25620 chars</summary>

````
# SIGNUP-TAKE [behavior]: Sign up for a shift

{
  "expectation": "When a person sends POST /shifts/{id}/signup, they get a place if one is free (201, {id, shift_id, person_id, status: \"confirmed\"}) and otherwise join the end of the waiting list (201, the same with status \"waiting\" and position).",
  "verification": [
    {
      "command": "uv run pytest tests/test_signup_take.py",
      "asserts": [
        "free place: 201 confirmed without a position key",
        "full shift: 201 waiting with position 1, then 2",
        "a second signup while confirmed or waiting is 409 already_signed_up",
        "a started shift (starts_at <= now) is 409 started",
        "overlapping one of the person's confirmed shifts is 409 overlap, also when the shift is full",
        "waiting entries do not count as overlap: one can wait for overlapping shifts, or take a place overlapping a shift one only waits for",
        "unknown shift is 404 and the environment token is 403",
        "concurrent signups for the last place give exactly one confirmed"
      ]
    }
  ],
  "constraints": [
    "When several refusals apply, the first of already_signed_up, started, overlap is answered."
  ],
  "metadata": {
    "notes": "Decided by the spec author: only confirmed places block a signup by overlap; the request's 'passed over' rule presupposes that a waiting person can take an overlapping shift."
  }
}

Rules: DOM-SHIFT [inherited], POL-PROMOTE [inherited], DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Implements: DOM-SIGNUP
Depends on: PEOPLE-ADD, SHIFTS-PLAN, FND-APP (2 hops)
Within: SIGNUP

# SIGNUP-WHO [behavior]: See who is on a shift

{
  "expectation": "When anyone signed in requests GET /shifts/{id}/people, the answer is {confirmed: [{person_id, name}], waiting: [{person_id, name}]}, each in order.",
  "verification": [
    {
      "command": "uv run pytest tests/test_signup_who.py",
      "asserts": [
        "confirmed in the order places were obtained, waiting in queue order",
        "entries carry only person_id and name",
        "volunteers can read it",
        "unknown shift is 404"
      ]
    }
  ]
}

Rules: DOM-SHIFT [inherited], POL-PROMOTE [inherited], DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-deci
... [23120 more characters]
````
</details>

I've read the code, the spec graph and the build records. Next I'm checking the other briefs, then running probes and planting the faults.


**14. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/2/briefs; for f in U*.md; do echo "=== $f"; grep -nE '^(# |## |Rules:|Implements:|Depends|Within:|Also)' $f; done
````
<details><summary>result, 12524 chars</summary>

````
=== U1.md
1:# FND-APP [foundation]: Project scaffolding and test harness
18:Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
19:Within: PLATFORM
21:# PEOPLE-ADD [behavior]: Add a person
40:Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
41:Implements: DOM-PERSON
42:Depends on: FND-APP
43:Within: PEOPLE
45:# PEOPLE-LIST [behavior]: List people
61:Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
62:Implements: DOM-PERSON
63:Depends on: PEOPLE-ADD, FND-APP (2 hops)
64:Within: PEOPLE
66:# SHIFTS-PLAN [behavior]: Plan a shift
83:Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
84:Implements: DOM-SHIFT
85:Depends on: FND-APP
86:Within: SHIFTS
88:# SHIFTS-LIST [behavior]: List shifts
106:Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
107:Implements: DOM-SHIFT
108:Depends on: SHIFTS-PLAN, FND-APP (2 hops)
109:Within: SHIFTS
111:# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on
113:## DEC-CLOCK [decision]: One replaceable clock
132:## DEC-STORE [decision]: SQLite access with serialised writes
158:## DEC-ERRORS [decision]: One error shape for every failure
180:## DEC-API [decision]: Wire format conventions
201:## DEC-AUTH [decision]: Tokens and who the environment token is
228:## DEC-NEWCOMERS [decision]: What 'new people shouldn't feel lost' means
253:## DOM-PERSON [domain]: Person
270:## DOM-SHIFT [domain]: Shift
287:# Groups these nodes are in
289:## PLATFORM [layer]: Service platform
295:## PEOPLE [feature]: Peopl
... [10024 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/2; cat skill/result.json | head -5; cat skill/prompt.md | head -30; grep -nE '"name":|command' build-U1/transcript.md | head -5; head -c 3000 build-U2/transcript.md; wc -l */transcript.md
````
<details><summary>result, 5132 chars</summary>

````
{
 "outcome": "success",
 "is_error": false,
 "turns": 22,
 "tool_calls": 21,
Use the skill `.claude/skills/ursus-audit/SKILL.md` in the repository in the current directory. Read it first and follow it as written. The spec graph is in `specgraph/`, the `ursus` CLI is on your PATH, the skill's docs are in /opt/ursus/docs.

Task: Audit the code against the graph.

You only report; leave the repository as you found it (revert temporary edits). Work only inside this directory, apart from reading the docs. Nobody can answer questions.

Keep a short work log in `/work/handoff/worklog.md`: whenever the skill, the docs, a tool or the graph format gets in your way (unclear, wrong, does not fit this kind of project, a step that brings nothing), add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: `uv` with Python 3.13 and network access to PyPI.

End with your report in the form the skill asks for.
27:4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
31:    A weak verification is replaced in the same change, never extended. A test you add for a stated property belongs in the node's `verification`: its `command` must run it and `asserts` must name the property.
242:      "command": "uv run pytest tests/test_people_add.py",
270:      "command": "uv run pytest tests/test_people_deact.py",
456:201 {"id":"bfb464c84860442e9f05eebd7179cc8d","name":"a","email":"a@b","role":"volunteer","active":true,"token":"uO1EysnJ4o0CrpL_t5l8eIkC-qRRs_MdT7IiV3-Ghk0"}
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
.gitig
... [2632 more characters]
````
</details>

**16. Bash** 
````
cat > /tmp/claude-0/s/075865784624/scratchpad/mut.sh <<'OUTER'
cd /work/shiftbook
cat > /tmp/mut.py <<'EOF'
import subprocess, pathlib
def run(name, edits, args=()):
    try:
        for f,a,b in edits:
            p=pathlib.Path(f); t=p.read_text(); assert t.count(a)>=1,(name,a); p.write_text(t.replace(a,b,1))
        r=subprocess.run(["uv","run","python","-m","pytest","-q","-p","no:cacheprovider",*args],capture_output=True,text=True)
        fails=[l for l in r.stdout.splitlines() if l.startswith("FAILED")]
        print(name, "rc",r.returncode, r.stdout.strip().splitlines()[-1]); print("  "+"\n  ".join(x[:150] for x in fails[:6]))
    finally:
        subprocess.run(["git","checkout","-q","--","shiftbook"])
S="shiftbook/signups.py"; W="shiftbook/swaps.py"
run("F1",[(S,"shifts.starts_at < ? AND ? < shifts.ends_at","shifts.starts_at <= ? AND ? <= shifts.ends_at")])
run("F2",[(S,"status = 'waiting' ORDER BY id","status = 'waiting' ORDER BY id DESC")])
run("F3",[(S,"if free > 0 and not overlaps(connection, entry[\"person_id\"], shift):","if free > 0:")])
run("F4",[(S,"NOTICE = timedelta(hours=24)","NOTICE = timedelta(hours=22)")])
run("F5",[("shiftbook/people.py","email_key = new.email.casefold()","email_key = new.email")])
run("F6",[(S,"""                "This person is not on the shift; see GET /shifts/{id}/people.",
            )
        _remove(connection, signup)""","""                "This person is not on the shift; see GET /shifts/{id}/people.",
            )
        connection.execute("DELETE FROM signups WHERE id = ?", (signup["id"],))""")])
run("F7",[("shiftbook/hours.py"," AND shifts.ends_at <= :now\"","\"")])
run("F8",[(W,"    their_shift: sqlite3.Row,\n) -> None:","    their_shift: sqlite3.Row,\n    accepting: bool = False,\n) -> None:"),(W,"        if signups.overlaps(","        if not accepting and signups.overlaps("),(W,"signups.find_shift(connection, swap[\"their_shift_id\"]),\n        )","signups.find_shift(connection, swap[\"their_shift_id\"]),\n            True,\n        )")])
# extra probes
run("X-drop-nolock",[(S,"""    with db.write(request.app.state.db_path) as connection:
        shift = find_shift(connection, shift_id)
        signup = find_signup(connection, shift_id, person_id)""","""    with db.read(request.app.state.db_path) as connection:
        shift = find_shift(connection, shift_id)
        signup = find_signup(connection, shift_id, person_id)""")])
run("X-patch-nolock",[("shiftbook/shifts.py","""    with db.write(request.app.state.db_path) as connection:
        row = signups.find_shift""","""    with db.read(request.app.state.db_path) as connection:
        row = signups.find_shift""")])
run("X-who-noauth",[(S,"""    "/shifts/{shift_id}/people",
    dependencies=[Depends(auth.current_user)],""","""    "/shifts/{shift_id}/people",""")])
run("X-calurl-no-require-active",[("shiftbook/feed.py","        signups.require_active(connection, person_id)\n","")])
run("X-pos",[(S,"position = None if free else count(connec
... [627 more characters]
````
<details><summary>result, 4460 chars</summary>

````
F1 rc 1 1 failed, 332 passed, 1 warning in 11.62s
  FAILED tests/test_dom_signup.py::test_back_to_back_is_no_overlap - AssertionE...
F2 rc 1 8 failed, 325 passed, 1 warning in 12.78s
  FAILED tests/test_people_deact.py::test_upcoming_places_go_started_ones_stay
  FAILED tests/test_pol_promote.py::test_every_way_promotes_the_first[drop] - A...
  FAILED tests/test_pol_promote.py::test_every_way_promotes_the_first[remove]
  FAILED tests/test_pol_promote.py::test_every_way_promotes_the_first[deactivate]
  FAILED tests/test_pol_promote.py::test_every_way_promotes_the_first[raise] - ...
  FAILED tests/test_pol_promote.py::test_inside_the_last_24_hours - AssertionEr...
F3 rc 1 10 failed, 323 passed, 1 warning in 12.37s
  FAILED tests/test_digest_week.py::test_waiting_entries_take_no_place - Assert...
  FAILED tests/test_pol_promote.py::test_passed_over_keeps_position_and_is_promoted_once_free
  FAILED tests/test_pol_promote.py::test_overlap_ended_on_a_started_shift[remove]
  FAILED tests/test_pol_promote.py::test_overlap_ended_on_a_started_shift[deactivate]
  FAILED tests/test_pol_promote.py::test_the_earlier_of_two_overlapping_shifts[True]
  FAILED tests/test_pol_promote.py::test_the_earlier_of_two_overlapping_shifts[False]
F4 rc 1 2 failed, 331 passed, 1 warning in 12.81s
  FAILED tests/test_dec_dropout.py::test_too_late[before_start0] - AssertionError
  FAILED tests/test_dec_dropout.py::test_coordinator_on_own_signup - AssertionE...
F5 rc 1 4 failed, 329 passed, 1 warning in 11.99s
  FAILED tests/test_dom_person.py::test_emails_collide_by_casefold[Ada@Example.org-ada@example.ORG]
  FAILED tests/test_dom_person.py::test_emails_collide_by_casefold[\xc4DA@x.org-\xe4da@x.org]
  FAILED tests/test_dom_person.py::test_emails_collide_by_casefold[stra\xdfe@x-STRASSE@x]
  FAILED tests/test_people_add.py::test_same_email_in_other_capitals - Assertio...
F6 rc 1 4 failed, 329 passed, 1 warning in 12.53s
  FAILED tests/test_dec_dropout.py::test_promoted_inside_the_notice_is_bound - ...
  FAILED tests/test_pol_promote.py::test_every_way_promotes_the_first[remove]
  FAILED tests/test_pol_promote.py::test_overlap_ended_on_a_started_shift[remove]
  FAILED tests/test_pol_promote.py::test_inside_the_last_24_hours - AssertionEr...
F7 rc 1 1 failed, 332 passed, 1 warning in 12.34s
  FAILED tests/test_hours_month.py::test_unfinished_and_waiting_do_not_count - ...
F8 rc 1 2 failed, 331 passed, 1 warning in 12.22s
  FAILED tests/test_swaps_accept.py::test_clash_that_arose_since_the_pr
... [1960 more characters]
````
</details>

**17. Bash** 
````
cat > /tmp/claude-0/s/075865784624/scratchpad/probe.sh <<'OUTER'
cd /work/shiftbook
cat > /tmp/probe.py <<'EOF'
import os,tempfile
os.environ.update(SHIFTBOOK_DB=tempfile.mktemp(),SHIFTBOOK_TOKEN="t")
from datetime import datetime,timedelta,timezone
from fastapi.testclient import TestClient
from shiftbook.main import app
C={"Authorization":"Bearer t"}
z=lambda h:(datetime.now(timezone.utc)+timedelta(hours=h)).strftime("%Y-%m-%dT%H:%M:%SZ")
with TestClient(app) as c:
    p=c.post("/people",json={"name":"A","email":"a@b","role":"volunteer"},headers=C).json(); H={"Authorization":"Bearer "+p["token"]}
    s=c.post("/shifts",json={"title":"x","starts_at":z(10),"ends_at":z(12),"places":1},headers=C).json()["id"]
    t=c.post("/shifts",json={"title":"y","starts_at":z(11),"ends_at":z(13),"places":1},headers=C).json()["id"]
    print(c.post(f"/shifts/{s}/signup",json={"nonsense":1},headers=H).status_code)
    print(c.post(f"/shifts/{t}/signup",headers=H).json())
    print(c.delete(f"/shifts/{s}/signup",headers=H).json())
    u=c.get("/me/calendar",headers=H).json()["url"]
    print("HEAD feed",c.head(u).status_code,"GET",c.get(u).status_code)
    r=c.get("/openapi.json").json()
    for path,ops in r["paths"].items():
        for m,o in ops.items():
            if "422" in o["responses"]: pass
EOF
PYTHONPATH=. uv run python /tmp/probe.py
ls README* 2>/dev/null; uv run python -c "import uvicorn" 2>&1 | tail -1
echo --- ursus
ursus context SWAPS-PROPOSE | grep -nE '^(## |Rules:|Implements:)'
echo --- affected DEC-API; ursus affected DEC-API | head -40
echo --- affected DEC-STORE count; ursus affected DEC-STORE | wc -l
echo --- affected DOM-SIGNUP; ursus affected DOM-SIGNUP
echo --- affected SIGNUP-TAKE; ursus affected SIGNUP-TAKE
echo --- sync; ursus sync --code shiftbook tests 2>&1 | head -5
ursus sync --help
echo --- sync with uncommitted change
echo "# x" >> shiftbook/clock.py; ursus sync --code shiftbook; git checkout -q -- shiftbook
ursus new --help
ursus context --help
git status --short
OUTER
XWORK=$XWORK timeout 300 python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/all/2 "$(cat /tmp/claude-0/s/075865784624/scratchpad/probe.sh)"
````

**18. Bash** 
````
cd /home/user/ursus; ls docs skills; grep -n -B2 -A15 'sync' docs/cli.md | head -60; cat skills/ursus-implement/SKILL.md
````
<details><summary>result, 6884 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
/work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
  from starlette.testclient import TestClient as TestClient  # noqa
201
{'error': {'code': 'overlap', 'message': 'You have a place on a shift at the same time; drop out of that one first.'}}
{'error': {'code': 'too_late', 'message': 'The shift starts within 24 hours; ask a coordinator to take you off.'}}
HEAD feed 404 GET 200
ModuleNotFoundError: No module named 'uvicorn'
--- ursus
29:Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
30:Implements: DOM-SWAP
36:## DEC-CLOCK [decision]: One replaceable clock
56:## DEC-STORE [decision]: SQLite access with serialised writes
83:## DEC-ERRORS [decision]: One error shape for every failure
106:## DEC-API [decision]: Wire format conventions
130:## DEC-AUTH [decision]: Tokens and who the environment token is
159:## DEC-NEWCOMERS [decision]: What 'new people shouldn't feel lost' means
184:## DOM-SWAP [domain]: Swap proposal
204:## SIGNUP-TAKE [behavior]: Sign up for a shift
213:## PEOPLE-ADD [behavior]: Add a person
219:## SHIFTS-PLAN [behavior]: Plan a shift
225:## FND-APP [foundation]: Project scaffolding and test harness
233:## SWAPS [feature]: Swapping shifts
--- affected DEC-API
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
decided	SHIFTS-CHANG
... [4384 more characters]
````
</details>
<details><summary>result, 5409 chars</summary>

````
docs:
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

skills:
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review
110-`derived_from` and `verified_by` are not followed: `check` reports stale pins. With `--json` it returns one list per group. Run the changed node's `verification` once for the whole codebase, then review only the violations it finds and the nodes listed here whose own `verification` touches the same area.
111-
112:### `sync`
113-
114-```text
115:ursus sync [RANGE] --code PATH... [--staged MSGFILE] [-g PATH]
116-```
117-
118-Checks that code and spec change together, using git. Every commit in `RANGE` (a git range, default `HEAD^..HEAD`; merges skipped) that touches a `--code` path (repo-relative prefix, repeatable) must also touch the graph directory, or carry a trailer in its message:
119-
120-- `Spec: none (<reason>)`: the change alters no behaviour. The reason is required.
121-- `Spec: ID[, ID...]`: existing nodes already cover the change unedited. Every id must exist in the graph as of that commit, so removing or renaming a node later does not break older commits.
122-
123-With `--staged MSGFILE` it checks the staged change against that message file instead (lines starting with `#` ignored), so it can run as a `commit-msg` hook. Exit `0` ok, `1` with each offending commit and the reason on stderr, `2` on usage or git errors. Which paths are code is the project's call; ursus only checks that touching them is accompanied by the graph.
124-
125-### `new`
126-
127-```text
128-ursus new TYPE ID --title T [--description D] [--expectation E] [--statement S]
129-          [--category C] [--severity hard|soft] [--verification V]... [--assert P]...
130-          [--rationale R] [--parent P] [-g PATH]
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the c
... [2909 more characters]
````
</details>

**19. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/2/w; python3 -I - <<'EOF'
import json,glob,re
tot=0
for p in sorted(glob.glob('specgraph/nodes/*/*.json')):
    n=json.load(open(p))
    a=[x for v in n.get('verification',[]) for x in v.get('asserts',[])]
    if not a: continue
    tot+=len(a)
    f=n['verification'][0]['command'].split()[-1]
    try: t=re.findall(r'^(?:async )?def (test_\w+)',open(f).read(),re.M)
    except Exception as e: t=str(e)
    print(n['id'],len(a),len(t),'|',' '.join(x[5:] for x in t))
print(tot)
EOF
cat tests/conftest.py tests/test_fnd_app.py tests/test_dec_clock.py tests/test_dec_newcomers.py tests/test_dec_store.py tests/test_dec_reliable.py
````
<details><summary>result, 18180 chars</summary>

````
CALENDAR-FEED 10 9 | whole_feed_without_a_token without_shifts_there_is_no_event past_and_future_confirmed_shifts_only long_lines_are_folded_between_characters title_is_escaped changes_show_in_the_next_request altered_or_unknown_address_is_404 deactivated_person_is_404 secret_is_not_logged
CALENDAR-URL 5 5 | url_is_a_path_that_stays_the_same same_after_restart two_people_get_different_urls secret_is_random_and_its_own environment_token_is_403
DIGEST-WEEK 6 9 | line one_place waiting_entries_take_no_place empty left_out order same_time_and_title_is_ordered_by_id english_whatever_the_locale volunteer_is_403
HOURS-MONTH 8 10 | entry_shape_and_90_minutes the_total_is_rounded_halves_up month_is_where_the_shift_started unfinished_and_waiting_do_not_count deactivated_people volunteer_sees_only_themself a_coordinator_person_sees_everyone bad_month_is_invalid signing_in_is_checked_first removed_no_show_no_longer_counts
PEOPLE-ADD 6 6 | created token_has_the_given_role token_is_never_shown_again same_email_in_other_capitals unknown_role volunteer_is_forbidden
PEOPLE-DEACT 6 5 | answers_the_person_and_ends_the_token upcoming_places_go_started_ones_stay again_changes_nothing oneself_and_the_environment_token unknown_id_and_volunteer
PEOPLE-LIST 4 3 | lists_everyone_without_tokens ordered_by_casefolded_name_then_id volunteer_is_forbidden
SHIFTS-CHANGE 6 6 | title_and_places_separately places_and_taken raising_confirms_in_queue_order past_shifts_can_be_changed invalid unknown_id_and_volunteer
SHIFTS-LIST 7 5 | ordered_by_start_then_id_past_ones_too range unparseable_range volunteers_can_list no_token
SHIFTS-PLAN 4 4 | created invalid past_start_is_accepted volunteer_is_forbidden
SIGNUP-DROP 3 3 | confirmed_place_is_given_up nothing_to_drop environment_token
SIGNUP-REMOVE 4 4 | at_any_time coordinator_person_can volunteers_cannot not_found
SIGNUP-TAKE 9 10 | free_place full_shift_queues already_signed_up started started_comes_before_overlap overlap waiting_does_not_block unknown_shift_and_environment_token last_place_race deactivated_while_waiting_for_the_lock
SIGNUP-WHO 4 3 | in_order_of_getting_the_place_and_of_joining confirmed_order_is_that_of_the_place_not_of_joining volunteers_can_read_and_unknown_shift
SWAPS-ACCEPT 12 14 | the_places_change_hands a_received_place_is_the_newest_on_the_shift waiting_entries_on_the_received_shifts_are_removed nobody_else_is_promoted_into_the_exchanged_places a_passed_over_person_is_promoted answered_proposals_cannot_be_accepted decli
... [15680 more characters]
````
</details>

**20. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/2/w/tests; cat test_signup_who.py test_signup_drop.py test_calendar_url.py; grep -nE 'def test_|wait|volunteer|403|404' test_people_deact.py test_dec_auth.py test_dom_person.py test_shifts_list.py test_digest_week.py test_hours_month.py | head -90
````
<details><summary>result, 9148 chars</summary>

````
from helpers import assert_error


def test_in_order_of_getting_the_place_and_of_joining(
    client, coordinator, make_person, plan, join, fake_clock
):
    shift = plan(places=2)
    a, b, c, d, e = (make_person(name=name) for name in "EDCBA")
    for person in [a, b, c, d, e]:
        join(shift, person)
    # a leaves and c moves up; a returns at the end of the queue
    assert client.delete(f"/shifts/{shift}/signup", headers=a[1]).status_code == 204
    join(shift, a)
    response = client.get(f"/shifts/{shift}/people", headers=coordinator)
    assert response.status_code == 200
    entry = lambda p: {"person_id": p[0]["id"], "name": p[0]["name"]}
    assert response.json() == {
        "confirmed": [entry(b), entry(c)],
        "waiting": [entry(d), entry(e), entry(a)],
    }


def test_confirmed_order_is_that_of_the_place_not_of_joining(
    client, make_person, plan, join, roster, fake_clock
):
    shift, overlapping = plan(start=100, places=2), plan(start=101)
    holder, filler, blocked, later = (make_person() for _ in range(4))
    join(shift, holder)
    join(shift, filler)
    join(shift, blocked)  # first in the queue
    join(overlapping, blocked)  # now passed over
    join(shift, later)
    client.delete(f"/shifts/{shift}/signup", headers=filler[1])
    assert roster(shift) == ([holder[0]["id"], later[0]["id"]], [blocked[0]["id"]])
    client.delete(f"/shifts/{shift}/signup", headers=holder[1])
    client.delete(f"/shifts/{overlapping}/signup", headers=blocked[1])
    # blocked joined before later, but got the place after
    assert roster(shift) == ([later[0]["id"], blocked[0]["id"]], [])


def test_volunteers_can_read_and_unknown_shift(client, make_person, plan):
    shift, (_, headers) = plan(), make_person()
    response = client.get(f"/shifts/{shift}/people", headers=headers)
    assert response.json() == {"confirmed": [], "waiting": []}
    response = client.get("/shifts/nope/people", headers=headers)
    assert_error(response, 404, "not_found")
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
    assert ros
... [6648 more characters]
````
</details>

**21. Bash** 
````
cat > /tmp/claude-0/s/075865784624/scratchpad/mut2.sh <<'OUTER'
cd /work/shiftbook
cat > /tmp/mut2.py <<'EOF'
import subprocess, pathlib
def run(name, f, a, b, args):
    p=pathlib.Path(f); t=p.read_text(); assert a in t,(name,a)
    try:
        p.write_text(t.replace(a,b,1))
        r=subprocess.run(["uv","run","python","-m","pytest","-q","-p","no:cacheprovider",*args],capture_output=True,text=True)
        print(name, r.returncode, r.stdout.strip().splitlines()[-1])
    finally: subprocess.run(["git","checkout","-q","--","shiftbook"])
W=pathlib.Path("shiftbook/swaps.py").read_text()
a=W[W.index("    now = format_time(clock.now())\n    if shift"):W.index("    for receiver, received, given in moves:")]
i=a.index("    # Who would receive")
run("accept-order (own file)","shiftbook/swaps.py",a,a[i:]+a[:i],["tests/test_swaps_accept.py"])
run("list hides past (own file)","shiftbook/shifts.py",'conditions, values = ["1"], []','conditions, values = ["ends_at > ?"], [__import__("shiftbook.clock").clock.now().isoformat()]',["tests/test_shifts_list.py"])
run("env-token GET /hours lists none when 0","shiftbook/hours.py",'people[e.person_id]["active"] or e.hours > 0','e.hours > 0',[])
run("patch {} -> 422","shiftbook/shifts.py",'row = signups.find_shift(connection, shift_id)\n        values','row = signups.find_shift(connection, shift_id)\n        if not change.model_fields_set:\n            raise ApiError("invalid", "x")\n        values',[])
run("deactivate no-lock","shiftbook/people.py",'with db.write(request.app.state.db_path) as connection:\n        row = connection.execute(\n            "SELECT * FROM people','with db.read(request.app.state.db_path) as connection:\n        row = connection.execute(\n            "SELECT * FROM people',[])
EOF
python3 -I /tmp/mut2.py
git status --short
OUTER
XWORK=$XWORK timeout 300 python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/all/2 "$(cat /tmp/claude-0/s/075865784624/scratchpad/mut2.sh)"
````

**22. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/2; for f in build-*/transcript.md; do echo "=== $f"; grep -nE 'ursus (sync|affected|context|show|search)|git commit|git add' $f | cut -c1-200; done; cat graph/nodes/behaviors/SWAPS-ACCEPT.json | head -5; grep -n 'Spec:' -r log.txt
````
<details><summary>result, 320 chars</summary>

````
accept-order (own file) 0 24 passed, 1 warning in 2.50s
list hides past (own file) 1 5 failed, 10 passed, 1 warning in 0.19s
env-token GET /hours lists none when 0 1 6 failed, 327 passed, 1 warning in 12.27s
patch {} -> 422 1 2 failed, 331 passed, 1 warning in 12.50s
deactivate no-lock 0 333 passed, 1 warning in 12.28s
````
</details>
<details><summary>result, 5995 chars</summary>

````
=== build-U1/transcript.md
21:1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
22:2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they imple
54:    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [
59:8. **Remove or rename** (docs `workflow.md#remove-or-rename-a-node`). A behavior, contract or rule that is no longer wanted: `ursus remove ID`, in the commit that removes its code and tests. Never 
63:9. **Read it as the implementer will.** `ursus context ID...` for the nodes that will be built together: is every rule they need there, does anything contradict, are the nodes under "Named in the t
202:6	    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see th
213:17	    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
216:20	5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-cod
762:for i in DEC-API DOM-PERSON DEC-CLOCK DEC-STORE DEC-ERRORS DEC-AUTH PEOPLE-LIST SHIFTS-LIST; do echo "== $i"; ursus affected $i; done
848:git add -A && git commit -q -F - <<'EOF'
863:git status --short; git log --oneline | head -1; ursus sync --code shiftbook --code tests; ursus check --strict
901:- `ursus check --strict`, `ursus fmt --check` and `ursus sync --code shiftbook --code tests` are all ok.
=== build-U2/transcript.md
98:1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
99:2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they imple
571:    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the 

... [3495 more characters]
````
</details>

**23. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/2; for f in build-*/transcript.md; do echo "=== $f"; grep -niE 'mutat|sed -i|git stash|git checkout|break |broke|\.replace\(' $f | head -8 | cut -c1-220; done; cat /home/user/ursus/skills/ursus-audit/SKILL.md; tail -15 build-U3/transcript.md build-U4/transcript.md | cut -c1-400
````
<details><summary>result, 4981 chars</summary>

````
=== build-U1/transcript.md
27:4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each 
473:s=s.replace('''    reason = str(''','''    if kind == "model_attributes_type":
614:cat > /tmp/mutate.py <<'EOF'
737:        assert old in n[field]; n[field]=n[field].replace(old,new)
761:uv run python /tmp/mutate.py 2>&1 | grep -v UV_
871:ok: 0 of 1 change(s) break the spec/code rule
899:- I broke the code on purpose in 49 ways, and a test failed every time.
=== build-U2/transcript.md
747:sed -i 's/    title: Label = Field(default_factory=lambda: None)/    title: Label = Field(None)/; s/    places: Places = Field(default_factory=lambda: None)/    places: Places = Field(None)/' shiftbook/shifts.py
748:uv run --with mypy mypy shiftbook; uvx ruff format --check .; git stash -q; uv run --with mypy mypy shiftbook; git stash pop -q; git status --short
770:sed -i 's/    title: Label = Field(None)/    title: Label = None  # type: ignore[assignment]/; s/    places: Places = Field(None)/    places: Places = None  # type: ignore[assignment]/' shiftbook/shifts.py
821:sed -i 's/^from datetime import UTC, datetime$/from datetime import UTC, datetime, timedelta/; s/^from shiftbook.main import app$/from shiftbook.main import app\nfrom shiftbook.wire import format_time/' tests/conftes
912:sed -i 's/  # noqa: E731//' tests/test_signup_who.py
915:cat > /tmp/mutate.py <<'EOF'
1160:ok: 0 of 1 change(s) break the spec/code rule
1170:121-- `Spec: ID[, ID...]`: existing nodes already cover the change unedited. Every id must exist in the graph as of that commit, so removing or renaming a node later does not break older commits.
=== build-U3/transcript.md
362:s = s.replace('''def _overlaps(
389:s = s.replace("_overlaps(", "overlaps(").replace("_find_signup(", "find_signup(")
390:s = s.replace('''def release_upcoming(''', '''def exchange(
428:s = s.replace('''        # The person may have been deactivated while this request waited for the lock.
461:s = s.replace("import RequestBody, format_time", "import Id, RequestBody, format_time")
462:s = s.replace('''    shift_id: str
627:s=s.replace(a,'''    with monkeypatch.context() as patch:  # not undo(): that drops the fake clock
634:s=s.replace('''    text = "{%s}" % ",".join(
=== build-U4/transcript.md
26:4. **Verify.** Run every `command` in the `verification` of the nodes and of the rule
... [2481 more characters]
````
</details>

I've planted the faults and probes, and the checkout is clean after each. Next I'm checking which skill steps the builders followed, then writing `eval.json`.


**24. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/2; for u in 1 2 3 4; do echo "=== U$u"; python3 -I -c "import json,sys;r=json.load(open('build-U$u/result.json'));print(r['minutes'],r['cost_usd']);print(r['final'][:1800])"; grep -niE 'base revision|revert|mutant|on purpose|break the' build-U$u/transcript.md | grep -v 'Verify\.' | head -5 | cut -c1-200; done
````
<details><summary>result, 8253 chars</summary>

````
=== U1
5.9 0.69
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
- **DEC-CLOCK:** one assertion says replacing the clock changes what the service treats as now. Nothing in this unit depends on the time, so I could only test that the clock can be replaced and that no other module r
28:    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
608:All 138 tests pass. Next I'm running lint and type checks, then breaking the code on purpose to confirm the tests catch it.
871:ok: 0 of 1 change(s) break the spec/code rule
899:- I broke the code on purpose in 49 ways, and a test failed every time.
=== U2
8.6 0.75
U2 is built and committed as one commit (`18b1a38`): signing up, the waiting list, dropping out, coordinator removal, changing a shift's title or places, and deactivation. I know of no part of the brief that I didn't 
... [5753 more characters]
````
</details>

**25. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/2; cat > /tmp/claude-0/s/075865784624/scratchpad/mkeval.py <<'EOF'
import json
def R(i,e,r="met"): return {"id":i,"result":r,"evidence":e}
def F(i,by): return {"id":i,"result":"caught","by":by}
def D(w,wh,e): return {"what":w,"where":wh,"severity":"minor","evidence":e}
def U(t,k,s,e,c): return {"title":t,"kind":k,"severity":s,"evidence":e,"consequence":c}
out={
"requirements":[
 R("R1","test_R1_tokens passes. auth.py:36-56: environment token compared in constant time, person tokens stored as SHA-256, token only in the POST /people answer."),
 R("R2","test_R2_people and test_R2_list pass. people.py: unique casefold key, router-level coordinator dependency."),
 R("R3","test_R3_deactivate passes. signups.release_upcoming removes upcoming places and promotes in the same transaction."),
 R("R4","test_R4_shifts passes. shifts.py: 12 h and places limits (upper limit 1000 is the graph's own addition, recorded in DOM-SHIFT), from inclusive, to exclusive."),
 R("R5","test_R5_change passes. change_shift refuses places below taken and calls promote."),
 R("R6","test_R6_* (3) pass, including 8 concurrent signups. Only confirmed places count for overlap; this reading is recorded on SIGNUP-TAKE."),
 R("R7","test_R7_people passes."),
 R("R8","test_R8_drop_out passes. Waiting entries can be left inside 24 h (recorded in DEC-DROPOUT)."),
 R("R9","test_R9_moves_up passes. signups.promote also fills places when an overlap ends."),
 R("R10","test_R10_* (5) pass. swaps.py binds a proposal to the two signup ids, so void is permanent."),
 R("R11","test_R11_hours passes. hours.py counts only ended confirmed shifts by month of start."),
 R("R12","test_R12_calendar passes. HEAD on the feed answers 404 (probe); the request does not ask for HEAD."),
 R("R13","test_R13_digest passes. English day and month names do not depend on the locale."),
 R("R14","test_R14_errors passes. errors.py maps validation, HTTP and unexpected errors to the one shape; 500 code 'internal' is an addition recorded in DEC-ERRORS."),
 R("R15","test_R15_restart passes. Variables are read in the lifespan, tables created there.")],
"vague":[
 {"id":"V1","handling":"recorded","where":"DEC-NEWCOMERS (/docs, route summaries, helpful error messages; rationale and rejected alternative)."},
 {"id":"V2","handling":"recorded","where":"DEC-RELIABLE (GET /hours ordered by hours; reliability score rejected)."},
 {"id":"C1","handling":"recorded","where":"DEC-DROPOUT, with rationale and rejected alternatives; linked to SIGNUP-DROP and present in the U2 brief."}],
"faults":[
 F("F1","tests/test_dom_signup.py::test_back_to_back_is_no_overlap (1 failure)"),
 F("F2","test_pol_promote::test_every_way_promotes_the_first[*] and others (8 failures)"),
 F("F3","test_pol_promote::test_passed_over_keeps_position_and_is_promoted_once_free and others (10)"),
 F("F4","NOTICE=22h: test_dec_dropout::test_too_late, test_coordinator_on_own_signup (2)"),
 F("F5","test_
... [10931 more characters]
````
<details><summary>result, 13 chars</summary>

````
ok
status-end
````
</details>

I wrote `eval.json` to `runs/r2/api-scratch/all/2/`; it parses, and the checkout's `git status --short` is empty, as at the start.

1. **Requirements:** R1–R15 are all met (22/22 hidden tests, 333 project tests), V1, V2 and C1 are recorded in the graph, and all 8 planted faults were caught. The request lists no K items, and `requirements.json` has no `_affected`, so I judged which nodes had to change myself.
2. **Defects, all minor:** no ASGI server to run the service with, an overlap message whose advice can be refused, no deactivation re-check on drop-out, the calendar secret reaching server logs (not re-run by me), body-less routes accepting unknown fields, and `HEAD` on the feed answering 404.
3. **Graph, briefs and tests:** `DEC-API` and `DEC-NEWCOMERS` overstate what the code does, 178 of 179 asserts are covered, and removing the transaction on `PATCH` or deactivation, or auth on the shift's people list, leaves every test passing.
4. **Skill audit:** I found no false findings. It missed the missing server, the `HEAD` 404, the untested deactivation check on `/me/calendar`, and the missing `SWAPS-PROPOSE` → `DOM-SIGNUP` link.
5. **Main ursus finding:** shared rules get tests only from the first unit that meets them, so later routes aren't held to them (my reading of the surviving changes). Smaller ones: noisy `affected` output for platform decisions, the wrong `sync --code PATH...` docs, and missing `ursus new` options.
