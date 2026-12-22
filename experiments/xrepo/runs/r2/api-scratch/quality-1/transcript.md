# api-scratch / quality-1


**1. Bash** 
````
cd /work/review; cat request.md; ls; wc -l *.patch; cat A.patch
````
<details><summary>result, 2185 chars</summary>

````
<persisted-output>
Output too large (126.3KB). Full output saved to: /root/.claude/projects/-work-review/bfffc711-2dc2-4011-bc0e-3f2f3807cea3/tool-results/bm02rykvw.txt

Preview (start and end):
# Shiftbook: volunteer shifts for the neighbourhood kitchen

Our kitchen runs on volunteers and a paper calendar that nobody can read any more. Build **Shiftbook**, an HTTP service that replaces it.

Setup: Python with FastAPI, dependencies managed with `uv`, data in a single SQLite file. The app must be importable as `shiftbook.main:app`. The database path comes from the environment variable `SHIFTBOOK_DB` and the first coordinator's token from `SHIFTBOOK_TOKEN`; both are read when the app star
[… 124.4KB omitted …]
+    assert response.json() == {
+        "id": swap,
+        "from_person_id": ann,
+        "shift_id": pair[0],
+        "person_id": ben,
+        "their_shift_id": pair[1],
+        "status": "declined",
+    }
+    assert places(client, admin, *pair) == before
+    assert proposals(client, as_ben) == []
+    assert_error(decline(client, as_ben, swap), 409, "swap_void")
+    assert_error(accept(client, as_ben, swap), 409, "swap_void")
+
+    accepted = offer(client, people, pair)
+    accept(client, as_ben, accepted)
+    assert_error(decline(client, as_ben, accepted), 409, "swap_void")
+
+    # A proposal whose shift has started can still be declined; a void one cannot.
+    late = propose(client, as_ben, pair[0], ann, pair[1]).json()["id"]
+    void = propose(client, as_ben, pair[0], ann, pair[1]).json()["id"]
+    set_now(START)
+    assert decline(client, as_ann, late).status_code == 200
+    client.delete(f"/shifts/{pair[1]}/signup/{ann}", headers=admin)
+    assert_error(decline(client, as_ann, void), 409, "swap_void")
+
+
+def test_a_proposal_stays_void_after_the_place_is_taken_again(client, people, pair):
+    (_, as_ann), (_, as_ben), _, _ = people
+    swap = offer(client, people, pair)
+    drop_out(client, as_ann, pair[0])
+    assert sign_up(client, as_ann, pair[0]).json()["status"] == "confirmed"
+    assert proposals(client, as_ben) == []
+    assert_error(accept(client, as_ben, swap), 409, "swap_void")
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/review; cat B.patch
````
<details><summary>result, 2223 chars</summary>

````
<persisted-output>
Output too large (67.9KB). Full output saved to: /root/.claude/projects/-work-review/bfffc711-2dc2-4011-bc0e-3f2f3807cea3/tool-results/btuw5b5fq.txt

Preview (start and end):
diff --git a/.gitignore b/.gitignore
new file mode 100644
index 0000000..11f20ab
--- /dev/null
+++ b/.gitignore
@@ -0,0 +1,8 @@
+.venv/
+__pycache__/
+*.pyc
+.pytest_cache/
+.mypy_cache/
+.ruff_cache/
+*.db
+*.sqlite3
diff --git a/.python-version b/.python-version
new file mode 100644
index 0000000..24ee5b1
--- /dev/null
+++ b/.python-version
@@ -0,0 +1 @@
+3.13
diff --git a/README.md b/README.md
new file mode 100644
index 0000000..6e03058
--- /dev/null
+++ b/README.md
@@ -0,0 +1,40 @@
[… 66KB omitted …]
+    assert_error(pair.propose(), 409, "overlap")
+    assert pair.api.on(pair.anns) == ([pair.ann.id], [])
+
+
+def test_the_shift_given_away_does_not_count_as_overlap(api: Api, pair: Pair) -> None:
+    pair.bobs = api.shift(49)
+    cat = api.person()
+    api.sign_up(cat, pair.bobs)
+    pair.bob = cat
+    assert pair.answer(pair.propose().json()["id"]).status_code == 200
+
+
+def test_waiting_entry_for_the_received_shift_is_replaced(pair: Pair) -> None:
+    pair.api.sign_up(pair.ann, pair.bobs)
+    assert pair.answer(pair.propose().json()["id"]).status_code == 200
+    assert pair.api.on(pair.bobs) == ([pair.ann.id], [])
+
+
+def test_swap_lets_a_passed_over_person_in(pair: Pair) -> None:
+    third = pair.api.shift(48, places=1)
+    holder = pair.api.person()
+    pair.api.sign_up(holder, third)
+    pair.api.drop(pair.ann, pair.anns)
+    pair.api.sign_up(pair.ann, third)
+    pair.api.sign_up(pair.ann, pair.anns)
+    pair.api.drop(holder, third)
+    assert pair.api.on(third) == ([], [pair.ann.id])
+    assert pair.answer(pair.propose().json()["id"]).status_code == 200
+    assert pair.api.on(third) == ([pair.ann.id], [])
+
+
+def test_bad_proposals(pair: Pair) -> None:
+    body = {"shift_id": pair.anns, "person_id": pair.ann.id, "their_shift_id": pair.bobs}
+    assert_error(pair.api.call("POST", "/swaps", pair.ann, json=body), 422, "invalid")
+    body["person_id"] = 999
+    assert_error(pair.api.call("POST", "/swaps", pair.ann, json=body), 404, "not_found")
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/review; cat request.md
````
<details><summary>result, 4522 chars</summary>

````
# Shiftbook: volunteer shifts for the neighbourhood kitchen

Our kitchen runs on volunteers and a paper calendar that nobody can read any more. Build **Shiftbook**, an HTTP service that replaces it.

Setup: Python with FastAPI, dependencies managed with `uv`, data in a single SQLite file. The app must be importable as `shiftbook.main:app`. The database path comes from the environment variable `SHIFTBOOK_DB` and the first coordinator's token from `SHIFTBOOK_TOKEN`; both are read when the app starts up, and the app creates its tables itself. All times are ISO 8601 in UTC with `Z`.

**People.** Everyone has a personal token and sends it as `Authorization: Bearer <token>`. The token from the environment always works and acts as a coordinator. Coordinators add people with `POST /people` (`name`, `email`, `role`: `volunteer` or `coordinator`); the answer contains the new person's `token`, which is never shown again. The same email can't be used twice, however it is capitalised. `GET /people` lists everyone, for coordinators only. `POST /people/{id}/deactivate` is for people who leave: their token stops working and their places in future shifts become free.

**Shifts.** Coordinators plan shifts with `POST /shifts` (`title`, `starts_at`, `ends_at`, `places`). A shift lasts at most twelve hours and has at least one place. Everyone signed in sees them with `GET /shifts`, earliest first, optionally limited with `from` and `to` (shifts starting at or after `from` and before `to`). Each shift says how many places are `taken` and how many people are `waiting`. Coordinators change `title` and `places` with `PATCH /shifts/{id}`; there can't be fewer places than are taken.

**Signing up.** `POST /shifts/{id}/signup` takes a place and answers 201 with `status` `confirmed`. When the shift is full, the person goes on the waiting list instead: `status` `waiting` and their `position`, starting at 1. Nobody signs up twice for the same shift, for a shift that has started, or for two shifts that overlap; two shifts back to back are fine. `GET /shifts/{id}/people` lists who is `confirmed` and who is `waiting`, in order, each with `person_id` and `name`.

**Dropping out.** `DELETE /shifts/{id}/signup` gives up a place or leaves the waiting list. Volunteering is voluntary, so people can always drop out. The kitchen has to be able to rely on its shifts, though: in the last 24 hours before the start, only a coordinator can take someone off a shift, with `DELETE /shifts/{id}/signup/{per
... [2022 more characters]
````
</details>

**4. Bash** 
````
cd /work/review; find start A B -type f -not -path '*/.venv/*' -not -path '*/__pycache__/*' -not -name uv.lock | xargs wc -l
````
<details><summary>result, 3360 chars</summary>

````
      87 A/shiftbook/auth.py
      40 A/shiftbook/digest.py
      25 A/shiftbook/times.py
      68 A/shiftbook/calendar_feed.py
     195 A/shiftbook/swaps.py
      63 A/shiftbook/main.py
       7 A/shiftbook/clock.py
      63 A/shiftbook/promotion.py
      97 A/shiftbook/errors.py
       0 A/shiftbook/__init__.py
     107 A/shiftbook/signups.py
      39 A/shiftbook/fields.py
      54 A/shiftbook/hours.py
     152 A/shiftbook/shifts.py
     100 A/shiftbook/db.py
     126 A/shiftbook/people.py
     244 A/tests/test_people.py
     125 A/tests/test_calendar.py
      53 A/tests/test_digest.py
     102 A/tests/test_promotion.py
     371 A/tests/test_swaps.py
     157 A/tests/test_shifts.py
     352 A/tests/test_platform.py
      47 A/tests/conftest.py
      67 A/tests/helpers.py
     232 A/tests/test_signup.py
      87 A/tests/test_hours.py
       5 A/.gitignore
       1 A/.python-version
       0 A/.ruff_cache/CACHEDIR.TAG
       2 A/.ruff_cache/.gitignore
       1 A/.ruff_cache/0.16.9/17758296482789370038
       0 A/.ruff_cache/0.16.9/15268923864017022349
       0 A/.ruff_cache/0.16.9/17710337076228633748
       1 A/.ruff_cache/0.16.9/14712796214050501748
       4 A/.pytest_cache/CACHEDIR.TAG
       2 A/.pytest_cache/.gitignore
       0 A/.pytest_cache/v/cache/lastfailed
     115 A/.pytest_cache/v/cache/nodeids
       8 A/.pytest_cache/README.md
      26 A/pyproject.toml
     138 B/tests/test_people.py
      66 B/tests/test_reports.py
     116 B/tests/test_swaps.py
     152 B/tests/test_shifts.py
     107 B/tests/conftest.py
      86 B/src/shiftbook/auth.py
      48 B/src/shiftbook/routes/calendar.py
     136 B/src/shiftbook/routes/swaps.py
       1 B/src/shiftbook/routes/__init__.py
     203 B/src/shiftbook/routes/shifts.py
      72 B/src/shiftbook/routes/reports.py
     137 B/src/shiftbook/routes/people.py
     123 B/src/shiftbook/booking.py
      34 B/src/shiftbook/times.py
      57 B/src/shiftbook/ical.py
      31 B/src/shiftbook/guide.py
      39 B/src/shiftbook/main.py
       0 B/src/shiftbook/py.typed
      66 B/src/shiftbook/errors.py
       1 B/src/shiftbook/__init__.py
      31 B/src/shiftbook/fields.py
      82 B/src/shiftbook/db.py
       8 B/.gitignore
       3 B/.mypy_cache/CACHEDIR.TAG
     150 B/.mypy_cache/3.13/cache.14.db
      84 B/.mypy_cache/3.13/cache.12.db
      99 B/.mypy_cache/3.13/cache.5.db
     190 B/.mypy_cache/3.13/cache.2.db
     123 B/.mypy_cache/3.13/cache.1.db
      93 B/.mypy_cache/3.13/cache.15.db
      95 B/.mypy_cache/3.13
... [860 more characters]
````
</details>

**5. Bash** 
````
cd /work/review/A/shiftbook; cat main.py db.py auth.py errors.py
````
<details><summary>result, 11252 chars</summary>

````
"""The ASGI app: shiftbook.main:app."""

import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import dataclass, field

from fastapi import FastAPI

from shiftbook import (
    auth,
    calendar_feed,
    db,
    digest,
    errors,
    hours,
    people,
    shifts,
    signups,
    swaps,
)


@dataclass(frozen=True)
class Settings:
    db_path: str
    token: str = field(repr=False)


def _required(name: str) -> str:
    value = os.environ.get(name, "")
    if not value:
        raise RuntimeError(
            f"The environment variable {name} is missing or empty. "
            "Set SHIFTBOOK_DB and SHIFTBOOK_TOKEN before starting Shiftbook."
        )
    return value


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    settings = Settings(_required("SHIFTBOOK_DB"), _required("SHIFTBOOK_TOKEN"))
    with db.transaction(settings.db_path) as connection:
        db.create_tables(connection)
        connection.execute(
            "INSERT OR IGNORE INTO people (id, name, role)"
            " VALUES (?, 'Coordinator', 'coordinator')",
            (auth.FIRST_COORDINATOR_ID,),
        )
    app.state.settings = settings
    yield


# /docs and /openapi.json stay public; no other page is served without sign-in.
app = FastAPI(title="Shiftbook", lifespan=lifespan, redoc_url=None, redirect_slashes=False)
errors.install(app)
app.include_router(people.router)
app.include_router(shifts.router)
app.include_router(signups.router)
app.include_router(swaps.router)
app.include_router(hours.router)
app.include_router(calendar_feed.router)
app.include_router(digest.router)
"""SQLite access. Every request gets its own connection."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager

BUSY_TIMEOUT_SECONDS = 10

# seq keeps the order of creation. email_key is the casefolded email.
SCHEMA = (
    """
    CREATE TABLE IF NOT EXISTS people (
        seq INTEGER PRIMARY KEY,
        id TEXT NOT NULL UNIQUE,
        name TEXT NOT NULL,
        email TEXT,
        email_key TEXT UNIQUE,
        role TEXT NOT NULL CHECK (role IN ('volunteer', 'coordinator')),
        active INTEGER NOT NULL DEFAULT 1,
        token_hash TEXT UNIQUE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS shifts (
        seq INTEGER PRIMARY KEY,
        id TEXT NOT NULL UNIQUE,
        title TEXT NOT NULL,
        starts_at TEXT NOT NULL,
        ends_at TEXT NOT NULL,
     
... [8752 more characters]
````
</details>

**6. Bash** 
````
cd /work/review/A/shiftbook; cat people.py shifts.py signups.py promotion.py
````
<details><summary>result, 16820 chars</summary>

````
"""Adding, listing and deactivating people, and a person's own overview."""

import re
import sqlite3
import unicodedata
import uuid
from typing import Literal

from fastapi import APIRouter, Request
from pydantic import field_validator

from shiftbook import auth, clock, db, promotion, times
from shiftbook.errors import ApiError
from shiftbook.fields import Body, NoFields, text

router = APIRouter()

_EMAIL = re.compile(r"[^@\s]+@[^@\s]+")


class NewPerson(Body):
    name: str
    email: str
    role: Literal["volunteer", "coordinator"]

    @field_validator("name")
    @classmethod
    def _name(cls, value: str) -> str:
        return text(value, 100)

    @field_validator("email")
    @classmethod
    def _email(cls, value: str) -> str:
        value = value.strip()
        if not _EMAIL.fullmatch(value) or any(
            unicodedata.category(char) in ("Cc", "Cs") for char in value
        ):
            raise ValueError("must be an email address such as kim@example.org")
        return value


def public(row: sqlite3.Row) -> dict:
    return {
        "id": row["id"],
        "name": row["name"],
        "email": row["email"],
        "role": row["role"],
        "active": bool(row["active"]),
    }


@router.post("/people", status_code=201)
def add_person(new: NewPerson, request: Request, caller: auth.Coordinator) -> dict:
    person_id = uuid.uuid4().hex
    token = auth.new_token()
    email_key = new.email.casefold()
    with auth.transaction_as(request, caller) as connection:
        if connection.execute("SELECT 1 FROM people WHERE email_key = ?", (email_key,)).fetchone():
            raise ApiError("email_taken", "Someone with this email address already exists.")
        connection.execute(
            "INSERT INTO people (id, name, email, email_key, role, token_hash)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            (person_id, new.name, new.email, email_key, new.role, auth.token_digest(token)),
        )
        row = connection.execute("SELECT * FROM people WHERE id = ?", (person_id,)).fetchone()
    return {**public(row), "token": token}


@router.get("/people")
def list_people(request: Request, caller: auth.Coordinator) -> list[dict]:
    with db.connect(request.app.state.settings.db_path) as connection:
        rows = connection.execute("SELECT * FROM people ORDER BY seq").fetchall()
    return [public(row) for row in rows]


@router.post("/people/{person_id}/deactivate")
def deactivate(
    person_id: str, request: Request, caller
... [14320 more characters]
````
</details>

**7. Bash** 
````
cd /work/review/A/shiftbook; cat swaps.py hours.py digest.py calendar_feed.py times.py fields.py clock.py; cat ../pyproject.toml; ls -a ..
````
<details><summary>result, 17081 chars</summary>

````
"""Swapping shifts: proposing, listing, accepting and declining."""

import sqlite3
import uuid
from datetime import datetime

from fastapi import APIRouter, Request
from pydantic import model_validator

from shiftbook import auth, clock, db, promotion, shifts, times
from shiftbook.errors import ApiError
from shiftbook.fields import Body, Id, NoFields

router = APIRouter()


class NewSwap(Body):
    shift_id: Id
    person_id: Id
    their_shift_id: Id

    @model_validator(mode="after")
    def _two_shifts(self) -> "NewSwap":
        if self.shift_id == self.their_shift_id:
            raise ValueError("Please choose two different shifts to swap.")
        return self


def public(row: sqlite3.Row) -> dict:
    fields = ("id", "from_person_id", "shift_id", "person_id", "their_shift_id", "status")
    return {name: row[name] for name in fields}


def _place(connection: sqlite3.Connection, shift_id: str, person_id: str) -> str | None:
    """The id of the person's confirmed signup for the shift, if they have one."""
    row = connection.execute(
        "SELECT id FROM signups"
        " WHERE shift_id = ? AND person_id = ? AND confirmed_order IS NOT NULL",
        (shift_id, person_id),
    ).fetchone()
    return None if row is None else row["id"]


def _check_exchange(
    connection: sqlite3.Connection,
    now: datetime,
    mine: sqlite3.Row,
    theirs: sqlite3.Row,
    proposer: tuple[str, str],
    other: tuple[str, str],
) -> None:
    """Refuse an exchange that is not possible now, apart from the places being gone.

    proposer and other are (person id, id of the signup they give away); the proposer
    gives away the shift mine and receives theirs.
    """
    if shifts.has_started(mine, now) or shifts.has_started(theirs, now):
        raise ApiError("started", "One of these shifts has already started.")
    moves = ((proposer, theirs), (other, mine))
    for (person_id, _), received in moves:
        if _place(connection, received["id"], person_id):
            raise ApiError(
                "already_signed_up",
                "One of you already has a place in the shift they would receive.",
            )
    for (person_id, giving_away), received in moves:
        if promotion.overlaps_confirmed(connection, person_id, received, giving_away):
            raise ApiError("overlap", "The swap would give one of you two shifts at the same time.")


@router.post("/swaps", status_code=201)
def propose(new: NewSwap, request: Request, caller: auth.S
... [14581 more characters]
````
</details>

**8. Bash** 
````
cd /work/review/B/src/shiftbook; cat main.py db.py auth.py errors.py booking.py
````
<details><summary>result, 13333 chars</summary>

````
"""The application: ``uvicorn shiftbook.main:app``."""

import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

from shiftbook import errors
from shiftbook.auth import hash_token
from shiftbook.db import Database
from shiftbook.guide import GUIDE
from shiftbook.routes import calendar, people, reports, shifts, swaps


def _setting(name: str) -> str:
    value = os.environ.get(name, "")
    if not value.strip():
        raise RuntimeError(f"The environment variable {name} must be set.")
    return value


@asynccontextmanager
async def _lifespan(app: FastAPI) -> AsyncIterator[None]:
    app.state.db = Database(_setting("SHIFTBOOK_DB"))
    app.state.admin_token_hash = hash_token(_setting("SHIFTBOOK_TOKEN").strip())
    yield


app = FastAPI(title="Shiftbook", lifespan=_lifespan)
errors.install(app)
for module in (people, shifts, swaps, reports, calendar):
    app.include_router(module.router)


@app.get("/", response_class=PlainTextResponse)
def welcome() -> str:
    return GUIDE
"""SQLite storage. Each unit of work is one transaction on its own connection."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager

SCHEMA = """
CREATE TABLE IF NOT EXISTS people (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    email_key TEXT NOT NULL UNIQUE,
    role TEXT NOT NULL CHECK (role IN ('volunteer', 'coordinator')),
    token_hash TEXT NOT NULL UNIQUE,
    calendar_key TEXT NOT NULL UNIQUE,
    active INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS shifts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    starts_at TEXT NOT NULL,
    ends_at TEXT NOT NULL,
    places INTEGER NOT NULL CHECK (places >= 1)
);
-- id gives the order of the waiting list, confirmed_seq the order of the confirmed list.
CREATE TABLE IF NOT EXISTS signups (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    shift_id INTEGER NOT NULL REFERENCES shifts (id),
    person_id INTEGER NOT NULL REFERENCES people (id),
    status TEXT NOT NULL CHECK (status IN ('confirmed', 'waiting')),
    confirmed_seq INTEGER,
    UNIQUE (shift_id, person_id)
);
CREATE TABLE IF NOT EXISTS swaps (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    from_person_id INTEGER NOT NULL REFERENCES people (id),
    shift_id INTEGER NOT NULL REFERENCES shifts (id),
    person_id INTEGER NOT NULL REFERENCES p
... [10833 more characters]
````
</details>

**9. Bash** 
````
cd /work/review/B/src/shiftbook; cat routes/people.py routes/shifts.py routes/swaps.py
````
<details><summary>result, 17739 chars</summary>

````
"""People: adding, listing, deactivating, and finding one's feet."""

import secrets
from typing import Annotated, Literal

from fastapi import APIRouter
from pydantic import AfterValidator, BaseModel

from shiftbook import booking, times
from shiftbook.auth import Coordinator, Db, SignedIn, hash_token
from shiftbook.errors import ApiError
from shiftbook.fields import Body, PathId, Text

router = APIRouter()


def _email(value: str) -> str:
    local, at, domain = value.partition("@")
    if not (local and at and domain) or "@" in domain or any(c.isspace() for c in value):
        raise ValueError("must be an email address")
    return value


Role = Literal["volunteer", "coordinator"]


class NewPerson(Body):
    name: Text
    email: Annotated[Text, AfterValidator(_email)]
    role: Role


class Person(BaseModel):
    id: int
    name: str
    email: str
    role: Role
    active: bool


class CreatedPerson(Person):
    token: str


class PersonRecord(Person):
    """A person with their track record, so coordinators can see whom to count on."""

    shifts_worked: int
    hours_worked: float
    last_worked_at: str | None
    upcoming_shifts: int


class Me(BaseModel):
    id: int | None
    name: str
    role: Role


@router.post("/people", status_code=201)
def add_person(new: NewPerson, _: Coordinator, db: Db) -> CreatedPerson:
    token = secrets.token_urlsafe(32)
    email_key = new.email.casefold()
    calendar_key = secrets.token_urlsafe(32)
    with db.write() as conn:
        if conn.execute("SELECT 1 FROM people WHERE email_key = ?", (email_key,)).fetchone():
            raise ApiError("email_taken", "Someone with this email address already exists.")
        cursor = conn.execute(
            """INSERT INTO people (name, email, email_key, role, token_hash, calendar_key)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (
                new.name,
                new.email,
                email_key,
                new.role,
                hash_token(token),
                calendar_key,
            ),
        )
    assert cursor.lastrowid is not None
    return CreatedPerson(id=cursor.lastrowid, active=True, token=token, **new.model_dump())


@router.get("/people")
def list_people(_: Coordinator, db: Db) -> list[PersonRecord]:
    with db.read() as conn:
        rows = conn.execute(
            """SELECT people.id, name, email, role, active,
                  COUNT(shifts.id) FILTER (WHERE ends_at <= :now) AS shifts_worked,
            
... [15239 more characters]
````
</details>

**10. Bash** 
````
cd /work/review/B/src/shiftbook; cat routes/reports.py routes/calendar.py ical.py guide.py times.py fields.py; cat ../../pyproject.toml ../../README.md; ls -a ../..
````
<details><summary>result, 11287 chars</summary>

````
"""Hours worked and the digest for the hallway board."""

from datetime import timedelta
from typing import Annotated

from fastapi import APIRouter, Query
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel

from shiftbook import times
from shiftbook.auth import Coordinator, Db, SignedIn
from shiftbook.routes.shifts import query_shifts

router = APIRouter()

_DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
_MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


class Hours(BaseModel):
    person_id: int
    name: str
    hours: float


@router.get("/hours")
def hours(
    caller: SignedIn,
    db: Db,
    month: Annotated[str, Query(pattern=r"^[0-9]{4}-(0[1-9]|1[0-2])$")],
) -> list[Hours]:
    # Deactivated people are listed only for months in which they worked.
    with db.read() as conn:
        rows = conn.execute(
            """SELECT people.id AS person_id, name,
                  ROUND(COALESCE(SUM(unixepoch(ends_at) - unixepoch(starts_at)), 0)
                        / 3600.0, 2) AS hours
               FROM people
               LEFT JOIN signups ON signups.person_id = people.id AND status = 'confirmed'
               LEFT JOIN shifts ON shifts.id = signups.shift_id
                   AND substr(starts_at, 1, 7) = :month AND ends_at <= :now
               WHERE :only IS NULL OR people.id = :only
               GROUP BY people.id
               HAVING active OR COUNT(shifts.id) > 0
               ORDER BY people.id""",
            {
                "month": month,
                "now": times.fmt(times.now()),
                "only": None if caller.is_coordinator else caller.person_id,
            },
        ).fetchall()
    return [Hours(**dict(row)) for row in rows]


@router.get("/digest", response_class=PlainTextResponse)
def digest(_: Coordinator, db: Db) -> str:
    now = times.now()
    with db.read() as conn:
        shifts = query_shifts(
            conn,
            "starts_at > ? AND starts_at < ?",
            (times.fmt(now), times.fmt(now + timedelta(days=7))),
        )
    lines = []
    for shift in shifts:
        free = shift.places - shift.taken
        if free > 0:
            start = times.parse(shift.starts_at)
            when = f"{_DAYS[start.weekday()]} {start.day:02d} {_MONTHS[start.month - 1]}"
            noun = "place" if free == 1 else "places"
            lines.append(f"{when} {start:%H:%M} {shift.title}: {free} {noun} free\n")
    return
... [8787 more characters]
````
</details>

**11. Bash** 
````
cd /work/review; cat A/tests/conftest.py A/tests/helpers.py; grep -h "^def test_\|^async def test_" A/tests/*.py | wc -l; cat A/tests/test_promotion.py; sed -n 1,80p A/tests/test_platform.py; grep -h "^def test_" A/tests/test_platform.py
````
<details><summary>result, 11680 chars</summary>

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
... [9180 more characters]
````
</details>

**12. Bash** 
````
cd /work/review/B/tests; cat conftest.py test_shifts.py test_reports.py; grep -h "^def test_" *.py
````
<details><summary>result, 13632 chars</summary>

````
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient
from httpx2 import Response

from shiftbook import times
from shiftbook.main import app

ADMIN = "setup-token"
#: A Monday.
START = datetime(2026, 1, 5, 12, 0, tzinfo=UTC)


class Clock:
    def __init__(self) -> None:
        self.now = START

    def __call__(self) -> datetime:
        return self.now


@dataclass
class User:
    id: int
    token: str


class Api:
    def __init__(self, client: TestClient, clock: Clock) -> None:
        self.client = client
        self.clock = clock
        self._count = 0

    def call(
        self, method: str, url: str, who: User | str | None = ADMIN, **kwargs: Any
    ) -> Response:
        token = who.token if isinstance(who, User) else who
        headers = {} if token is None else {"Authorization": f"Bearer {token}"}
        return self.client.request(method, url, headers=headers, **kwargs)

    def person(self, name: str = "", role: str = "volunteer") -> User:
        self._count += 1
        name = name or f"Person {self._count}"
        body = {"name": name, "email": f"p{self._count}@example.org", "role": role}
        response = self.call("POST", "/people", json=body)
        assert response.status_code == 201, response.text
        return User(response.json()["id"], response.json()["token"])

    def at(self, hours: float) -> str:
        return times.fmt(START + timedelta(hours=hours))

    def shift(
        self, start: float = 48, length: float = 2, places: int = 1, title: str = "Soup"
    ) -> int:
        """A shift starting ``start`` hours after the tests' idea of now."""
        body = {
            "title": title,
            "starts_at": self.at(start),
            "ends_at": self.at(start + length),
            "places": places,
        }
        response = self.call("POST", "/shifts", json=body)
        assert response.status_code == 201, response.text
        shift_id: int = response.json()["id"]
        return shift_id

    def sign_up(self, who: User, shift: int) -> Response:
        return self.call("POST", f"/shifts/{shift}/signup", who)

    def drop(self, who: User, shift: int) -> Response:
        return self.call("DELETE", f"/shifts/{shift}/signup", who)

    def on(self, shift: int) -> tuple[list[int], list[int]]:
        """Ids of the confirmed and the waiting peopl
... [11132 more characters]
````
</details>

**13. Bash** 
````
cd /work/review; cat > result.json <<'EOF'
{"ranking":["B","A"],
"scores":{
"A":{"correctness":9,"fit":7,"clarity":7,"tests":9,"overall":7.5},
"B":{"correctness":8,"fit":8,"clarity":8,"tests":7,"overall":8}},
"findings":[
{"alternative":"A","severity":"minor","what":"The environment token is stored as a fake person named 'Coordinator' with no email. It shows up in GET /people and in coordinators' GET /hours with 0 hours.","where":"A/shiftbook/main.py:44-48; A/shiftbook/hours.py:22-44"},
{"alternative":"A","severity":"minor","what":"'Easy to see whom the kitchen can count on' is met only by sorting monthly hours. There is no track record across months.","where":"A/shiftbook/hours.py:54; A/shiftbook/people.py:68-72"},
{"alternative":"A","severity":"minor","what":"No README, so neither a new volunteer nor a maintainer gets run instructions or an account of the policy choices.","where":"A/pyproject.toml"},
{"alternative":"A","severity":"minor","what":"Fields are typed str but hold datetimes, and the validator re-annotates them locally to hide it. ShiftChange types title and places as non-optional with a None default.","where":"A/shiftbook/shifts.py:20,43-61"},
{"alternative":"A","severity":"minor","what":"Rows carry both a uuid text id and a separate seq ordering key, plus a confirmed_order. This is more machinery than integer autoincrement ids need. REFERENCES clauses are not enforced because foreign_keys is never turned on.","where":"A/shiftbook/db.py:10-86"},
{"alternative":"A","severity":"minor","what":"The icalendar dependency needs a vText subclass to work around its escaping, which is fragile across upgrades.","where":"A/shiftbook/calendar_feed.py:13-21"},
{"alternative":"A","severity":"minor","what":"Hours are summed by hand in Python over a nested-subquery join, with extra branches for inactive people, where a single GROUP BY would do.","where":"A/shiftbook/hours.py:22-54"},
{"alternative":"B","severity":"minor","what":"A path id that is not a positive integer (/shifts/abc/people, /shifts/0) answers 422 invalid instead of 404 not_found.","where":"B/src/shiftbook/fields.py:26"},
{"alternative":"B","severity":"minor","what":"Body is not strict and Id has no strict flag, so swap ids accept \"1\" or true, while Places is strict.","where":"B/src/shiftbook/fields.py:25,28-31"},
{"alternative":"B","severity":"minor","what":"The environment token is not a person, so it gets 403 on signup, swaps and calendar. This is documented.","where":"B/src/shiftbook/auth.py:71-81"},
{"alternative":"B","severity":"minor","what":"Validation messages are raw pydantic text with locations such as 'body.title: Value error, ...', which is unfriendly for new people.","where":"B/src/shiftbook/errors.py:40-45"},
{"alternative":"B","severity":"minor","what":"Tests are much thinner: no concurrency tests (overbooking, duplicate email) and few boundary cases such as exactly-at-start promotion or ordering between overlapping waiting lists.","where":"B/tests/"}
],
"close_call":
... [502 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I've written `result.json` and checked that it parses; I judged by reading the code and ran neither app nor its tests. I ranked B slightly ahead of A, mainly because it is easier to maintain and gives a per-person track record, and I marked it a close call. A has clearly stronger tests, friendlier error messages and better handling of bad ids, so weighting those more heavily could reverse the order.
