# api-scratch / quality-2


**1. Bash** 
````
cd /work/review; cat request.md; ls; wc -l *.patch; cat A.patch
````
<details><summary>result, 1898 chars</summary>

````
<persisted-output>
Output too large (149KB). Full output saved to: /root/.claude/projects/-work-review/6c4f94d1-f420-4639-986d-7276b1117c1d/tool-results/bxpqbvf77.txt

Preview (first 2KB):
# Shiftbook: volunteer shifts for the neighbourhood kitchen

Our kitchen runs on volunteers and a paper calendar that nobody can read any more. Build **Shiftbook**, an HTTP service that replaces it.

Setup: Python with FastAPI, dependencies managed with `uv`, data in a single SQLite file. The app must be importable as `shiftbook.main:app`. The database path comes from the environment variable `SHIFTBOOK_DB` and the first coordinator's token from `SHIFTBOOK_TOKEN`; both are read when the app starts up, and the app creates its tables itself. All times are ISO 8601 in UTC with `Z`.

**People.** Everyone has a personal token and sends it as `Authorization: Bearer <token>`. The token from the environment always works and acts as a coordinator. Coordinators add people with `POST /people` (`name`, `email`, `role`: `volunteer` or `coordinator`); the answer contains the new person's `token`, which is never shown again. The same email can't be used twice, however it is capitalised. `GET /people` lists everyone, for coordinators only. `POST /people/{id}/deactivate` is for people who leave: their token stops working and their places in future shifts become free.

**Shifts.** Coordinators plan shifts with `POST /shifts` (`title`, `starts_at`, `ends_at`, `places`). A shift lasts at most twelve hours and has at least one place. Everyone signed in sees them with `GET /shifts`, earliest first, optionally limited with `from` and `to` (shifts starting at or after `from` and before `to`). Each shift says how many places are `taken` and how many people are `waiting`. Coordinators change `title` and `places` with `PATCH /shifts/{id}`; there can't be fewer places than are taken.

...
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/review; cat B.patch
````
<details><summary>result, 2160 chars</summary>

````
<persisted-output>
Output too large (67.4KB). Full output saved to: /root/.claude/projects/-work-review/6c4f94d1-f420-4639-986d-7276b1117c1d/tool-results/b3so3wbpd.txt

Preview (first 2KB):
diff --git a/.gitignore b/.gitignore
new file mode 100644
index 0000000..db66ed6
--- /dev/null
+++ b/.gitignore
@@ -0,0 +1,7 @@
+__pycache__/
+.venv/
+*.db
+*.sqlite
+.pytest_cache/
+.mypy_cache/
+.ruff_cache/
diff --git a/.python-version b/.python-version
new file mode 100644
index 0000000..24ee5b1
--- /dev/null
+++ b/.python-version
@@ -0,0 +1 @@
+3.13
diff --git a/README.md b/README.md
new file mode 100644
index 0000000..1cd91f9
--- /dev/null
+++ b/README.md
@@ -0,0 +1,40 @@
+# Shiftbook
+
+Volunteer shifts for the neighbourhood kitchen, as an HTTP service.
+
+## Run
+
+```sh
+SHIFTBOOK_DB=shiftbook.db SHIFTBOOK_TOKEN=<long random secret> \
+    uv run uvicorn shiftbook.main:app
+```
+
+Interactive API documentation is at `/docs`. All times are UTC (`2026-01-05T18:00:00Z`).
+
+The setup token acts as a coordinator but is not a person: it cannot sign up, swap or have a
+calendar. Use it to add yourself with `POST /people`, then use your own token.
+
+A calendar address is a password: anyone who has it can read that person's shifts. It appears
+in web server access logs, so keep those private, and serve the app over HTTPS.
+
+## Check
+
+```sh
+uv run pytest
+uv run ruff check && uv run ruff format --check
+uv run mypy
+```
+
+## Rules worth knowing
+
+- The overlap rule counts confirmed places. You may wait for a shift that clashes with another
+  waiting-list entry; you are passed over while you hold a clashing place.
+- Nobody moves up from a waiting list once the shift has started.
+- In the last 24 hours, volunteers cannot give up a place (they can still leave a waiting list).
+  Swaps stay possible until the start, since the shift remains covered.
+- A coordinator can also take someone off after the start, for example after a no-show, which
+  removes those hours.
+- `GET /people` shows coordinators how many shifts each person has worked and how often a
+  coordinator took them off late (`taken_off_late`).
...
</persisted-output>
````
</details>

**3. Read** 
````
{
 "file_path": "/work/review/request.md"
}
````
<details><summary>result, 4604 chars</summary>

````
1	# Shiftbook: volunteer shifts for the neighbourhood kitchen
2	
3	Our kitchen runs on volunteers and a paper calendar that nobody can read any more. Build **Shiftbook**, an HTTP service that replaces it.
4	
5	Setup: Python with FastAPI, dependencies managed with `uv`, data in a single SQLite file. The app must be importable as `shiftbook.main:app`. The database path comes from the environment variable `SHIFTBOOK_DB` and the first coordinator's token from `SHIFTBOOK_TOKEN`; both are read when the app starts up, and the app creates its tables itself. All times are ISO 8601 in UTC with `Z`.
6	
7	**People.** Everyone has a personal token and sends it as `Authorization: Bearer <token>`. The token from the environment always works and acts as a coordinator. Coordinators add people with `POST /people` (`name`, `email`, `role`: `volunteer` or `coordinator`); the answer contains the new person's `token`, which is never shown again. The same email can't be used twice, however it is capitalised. `GET /people` lists everyone, for coordinators only. `POST /people/{id}/deactivate` is for people who leave: their token stops working and their places in future shifts become free.
8	
9	**Shifts.** Coordinators plan shifts with `POST /shifts` (`title`, `starts_at`, `ends_at`, `places`). A shift lasts at most twelve hours and has at least one place. Everyone signed in sees them with `GET /shifts`, earliest first, optionally limited with `from` and `to` (shifts starting at or after `from` and before `to`). Each shift says how many places are `taken` and how many people are `waiting`. Coordinators change `title` and `places` with `PATCH /shifts/{id}`; there can't be fewer places than are taken.
10	
11	**Signing up.** `POST /shifts/{id}/signup` takes a place and answers 201 with `status` `confirmed`. When the shift is full, the person goes on the waiting list instead: `status` `waiting` and their `position`, starting at 1. Nobody signs up twice for the same shift, for a shift that has started, or for two shifts that overlap; two shifts back to back are fine. `GET /shifts/{id}/people` lists who is `confirmed` and who is `waiting`, in order, each with `person_id` and `name`.
12	
13	**Dropping out.** `DELETE /shifts/{id}/signup` gives up a place or leaves the waiting list. Volunteering is voluntary, so people can always drop out. The kitchen has to be able to rely on its shifts, though: in the last 24 hours before the start, only a coordinator can take someone off a shift, with `D
... [2104 more characters]
````
</details>

**4. Bash** 
````
cd /work/review; find start A B -type f -not -path '*/.venv/*' -not -path '*cache*' -not -name uv.lock | xargs wc -l
````
<details><summary>result, 2374 chars</summary>

````
    64 A/shiftbook/auth.py
    64 A/shiftbook/digest.py
   120 A/shiftbook/feed.py
   213 A/shiftbook/swaps.py
    76 A/shiftbook/wire.py
    54 A/shiftbook/main.py
     7 A/shiftbook/clock.py
    92 A/shiftbook/errors.py
     0 A/shiftbook/__init__.py
   280 A/shiftbook/signups.py
    86 A/shiftbook/hours.py
   139 A/shiftbook/shifts.py
   102 A/shiftbook/db.py
   128 A/shiftbook/people.py
   145 A/tests/test_hours_month.py
   138 A/tests/test_swaps_propose.py
    81 A/tests/test_dec_api.py
    41 A/tests/test_dec_clock.py
   139 A/tests/test_digest_week.py
    73 A/tests/test_dec_errors.py
   154 A/tests/test_pol_promote.py
    30 A/tests/test_signup_drop.py
   125 A/tests/test_signup_take.py
    72 A/tests/test_people_deact.py
    51 A/tests/test_people_add.py
    54 A/tests/test_fnd_app.py
    46 A/tests/test_signup_remove.py
    30 A/tests/test_shifts_plan.py
    69 A/tests/test_dec_store.py
    90 A/tests/test_shifts_change.py
    55 A/tests/test_dom_person.py
    26 A/tests/test_dec_newcomers.py
    64 A/tests/test_dom_swap.py
    25 A/tests/test_dec_reliable.py
    51 A/tests/test_swaps_decline.py
   216 A/tests/test_swaps_accept.py
    39 A/tests/test_people_list.py
    46 A/tests/test_signup_who.py
    71 A/tests/test_shifts_list.py
    45 A/tests/test_dom_shift.py
   168 A/tests/conftest.py
    21 A/tests/helpers.py
    39 A/tests/test_dom_signup.py
   163 A/tests/test_calendar_feed.py
    67 A/tests/test_dec_auth.py
    73 A/tests/test_dec_dropout.py
    51 A/tests/test_swaps_inbox.py
    57 A/tests/test_calendar_url.py
     3 A/.gitignore
     1 A/.python-version
    18 A/pyproject.toml
    89 B/shiftbook/auth.py
   114 B/shiftbook/routes/swaps.py
     1 B/shiftbook/routes/__init__.py
   152 B/shiftbook/routes/shifts.py
    95 B/shiftbook/routes/reports.py
   114 B/shiftbook/routes/people.py
   120 B/shiftbook/booking.py
    84 B/shiftbook/schemas.py
    30 B/shiftbook/times.py
    49 B/shiftbook/ical.py
    31 B/shiftbook/main.py
    90 B/shiftbook/errors.py
     0 B/shiftbook/__init__.py
    74 B/shiftbook/db.py
   147 B/tests/test_people_and_errors.py
    69 B/tests/test_reports.py
   101 B/tests/test_swaps.py
   164 B/tests/test_shifts.py
     0 B/tests/__init__.py
    91 B/tests/conftest.py
     9 B/tests/helpers.py
     7 B/.gitignore
     1 B/.python-version
    42 B/pyproject.toml
    40 B/README.md
  5776 total
````
</details>

**5. Bash** 
````
cd /work/review/A/shiftbook; cat main.py db.py auth.py clock.py wire.py errors.py
````
<details><summary>result, 11784 chars</summary>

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
        title TEXT NOT NULL,
        starts_at TEXT NOT NULL,
        ends_at TEXT NOT NULL,
        places INTEGER NOT NULL
    )
    """,
    # AUTOINCREMENT: an id is never used again, and ids give the queue order.
    # place_order is set exactly when the signup is confirmed.
    """
    CREATE TABLE IF NOT EXISTS signups (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        shift_id TEXT NOT NULL,
        person_id TEXT NOT NULL,
        status TEXT NOT NULL CHECK (status IN ('confirmed', 'waiting')),
        place_order INTEGER,
        UNIQUE (shift_id, person_id)
    )
    """,
    
... [9284 more characters]
````
</details>

**6. Bash** 
````
cd /work/review/A/shiftbook; cat people.py shifts.py signups.py
````
<details><summary>result, 18115 chars</summary>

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
       
... [15615 more characters]
````
</details>

**7. Bash** 
````
cd /work/review/A/shiftbook; cat swaps.py hours.py feed.py digest.py
````
<details><summary>result, 16542 chars</summary>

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
... [14042 more characters]
````
</details>

**8. Bash** 
````
cd /work/review/B/shiftbook; cat main.py db.py auth.py times.py schemas.py errors.py
````
<details><summary>result, 12163 chars</summary>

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
"""The SQLite file: schema and transactions."""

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
    starts_at INTEGER NOT NULL,
    ends_at INTEGER NOT NULL,
    places INTEGER NOT NULL
);
-- A person's confirmed place or waiting-list entry. The id gives the queue order.
CREATE TABLE IF NOT EXISTS signups (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    shift_id INTEGER NOT NULL REFERENCES shifts (id),
    person_id INTEGER NOT NULL REFERENCES people (id),
    status TEXT NOT NULL CHECK (status IN ('confirmed', 'waiting')),
    UNIQUE (shift_id, person_id)
);
CREATE TABLE IF NOT EXISTS swaps (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    from_person_id INTEGER NOT NULL REFERENCES people (id),
    shift_id INTEGER NOT NULL REFERENCES shifts (id),
    person_id INTEGER NOT NULL REFERENCES people (id),
    their_shift_id INTEGER NOT NULL REFERENCES shifts (id),
    status TEXT NOT NULL CHECK (status IN ('pending', 'accepted', 'declined', 'void'))
);
-- Confirmed places a coordinator freed less than 24 hours before the start, or later.
CREATE TABLE IF NOT EXISTS late_removals (
    person_id INTEGER N
... [9663 more characters]
````
</details>

**9. Bash** 
````
cd /work/review/B/shiftbook; cat booking.py ical.py routes/*.py
````
<details><summary>result, 25725 chars</summary>

````
"""The rules about who holds which place."""

import sqlite3

from shiftbook import times
from shiftbook.errors import ApiError, NotFound


def get_shift(conn: sqlite3.Connection, shift_id: int) -> sqlite3.Row:
    row: sqlite3.Row | None = conn.execute(
        "SELECT * FROM shifts WHERE id = ?", (shift_id,)
    ).fetchone()
    if row is None:
        raise NotFound("No such shift.")
    return row


def get_person(conn: sqlite3.Connection, person_id: int) -> sqlite3.Row:
    row: sqlite3.Row | None = conn.execute(
        "SELECT * FROM people WHERE id = ?", (person_id,)
    ).fetchone()
    if row is None:
        raise NotFound("No such person.")
    return row


def has_started(shift: sqlite3.Row) -> bool:
    return bool(times.now() >= shift["starts_at"])


def is_late(shift: sqlite3.Row) -> bool:
    """Within the last 24 hours before the start, or after it."""
    return bool(times.now() >= shift["starts_at"] - times.DAY)


def status_of(conn: sqlite3.Connection, shift_id: int, person_id: int) -> str | None:
    row = conn.execute(
        "SELECT status FROM signups WHERE shift_id = ? AND person_id = ?", (shift_id, person_id)
    ).fetchone()
    return None if row is None else str(row["status"])


def taken(conn: sqlite3.Connection, shift_id: int) -> int:
    query = "SELECT COUNT(*) FROM signups WHERE shift_id = ? AND status = 'confirmed'"
    return int(conn.execute(query, (shift_id,)).fetchone()[0])


def overlaps(
    conn: sqlite3.Connection, person_id: int, shift: sqlite3.Row, giving_up: int | None = None
) -> bool:
    """Whether the person holds another place during `shift`. Back to back is fine."""
    row = conn.execute(
        """SELECT 1 FROM signups JOIN shifts ON shifts.id = signups.shift_id
           WHERE signups.person_id = ? AND signups.status = 'confirmed'
             AND shifts.id != ? AND shifts.id IS NOT ?
             AND shifts.starts_at < ? AND shifts.ends_at > ?""",
        (person_id, shift["id"], giving_up, shift["ends_at"], shift["starts_at"]),
    ).fetchone()
    return row is not None


def sign_up(conn: sqlite3.Connection, shift_id: int, person_id: int) -> tuple[int, str]:
    """Take a place, or queue for one. Returns the signup id and its status."""
    shift = get_shift(conn, shift_id)
    if status_of(conn, shift_id, person_id):
        raise ApiError("already_signed_up", "You are already signed up for this shift.")
    if has_started(shift):
        raise ApiError("started", "This shift has already start
... [23225 more characters]
````
</details>

**10. Bash** 
````
cd /work/review/; cat B/README.md B/pyproject.toml A/pyproject.toml B/tests/conftest.py B/tests/helpers.py; ls A A/tests B start
````
<details><summary>result, 6817 chars</summary>

````
# Shiftbook

Volunteer shifts for the neighbourhood kitchen, as an HTTP service.

## Run

```sh
SHIFTBOOK_DB=shiftbook.db SHIFTBOOK_TOKEN=<long random secret> \
    uv run uvicorn shiftbook.main:app
```

Interactive API documentation is at `/docs`. All times are UTC (`2026-01-05T18:00:00Z`).

The setup token acts as a coordinator but is not a person: it cannot sign up, swap or have a
calendar. Use it to add yourself with `POST /people`, then use your own token.

A calendar address is a password: anyone who has it can read that person's shifts. It appears
in web server access logs, so keep those private, and serve the app over HTTPS.

## Check

```sh
uv run pytest
uv run ruff check && uv run ruff format --check
uv run mypy
```

## Rules worth knowing

- The overlap rule counts confirmed places. You may wait for a shift that clashes with another
  waiting-list entry; you are passed over while you hold a clashing place.
- Nobody moves up from a waiting list once the shift has started.
- In the last 24 hours, volunteers cannot give up a place (they can still leave a waiting list).
  Swaps stay possible until the start, since the shift remains covered.
- A coordinator can also take someone off after the start, for example after a no-show, which
  removes those hours.
- `GET /people` shows coordinators how many shifts each person has worked and how often a
  coordinator took them off late (`taken_off_late`).
- `GET /me` shows a newcomer their upcoming shifts and how things work.
- Deactivated people stay on record; their email address cannot be registered again.
[project]
name = "shiftbook"
version = "0.1.0"
description = "Volunteer shifts for the neighbourhood kitchen"
readme = "README.md"
requires-python = ">=3.13"
dependencies = [
    "fastapi>=0.168.4",
    "uvicorn>=0.58.0",
]

[build-system]
requires = ["uv_build>=0.11,<0.12"]
build-backend = "uv_build"

[tool.uv.build-backend]
module-root = ""

[tool.pytest.ini_options]
testpaths = ["tests"]

[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "W", "I", "UP", "B", "SIM"]

[tool.ruff.lint.flake8-bugbear]
extend-immutable-calls = ["fastapi.Depends", "fastapi.Query", "fastapi.Path"]

[tool.mypy]
strict = true
files = ["shiftbook", "tests"]
plugins = ["pydantic.mypy"]

[dependency-groups]
dev = [
    "httpx2>=2.18.1",
    "mypy>=2.5.0",
    "pytest>=9.2.0",
    "ruff>=0.17.8",
]
[project]
name = "shiftbook"
version = "0.1.0"
description = "Shift planning for volunteers"
requires-python = ">=3.
... [4317 more characters]
````
</details>

**11. Bash** 
````
cd /work/review/; cat A/tests/conftest.py A/tests/helpers.py A/tests/test_dec_store.py A/tests/test_dec_errors.py A/tests/test_pol_promote.py
````
<details><summary>result, 15914 chars</summary>

````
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
        response = clien
... [13414 more characters]
````
</details>

**12. Bash** 
````
cd /work/review/B/tests; cat test_shifts.py test_swaps.py
````
<details><summary>result, 10771 chars</summary>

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
  
... [8271 more characters]
````
</details>

**13. Bash** 
````
cd /work/review; cat A/pyproject.toml; grep -c . A/uv.lock; grep -n '^name = "uvicorn"' A/uv.lock B/uv.lock; cat A/tests/test_dec_newcomers.py A/tests/test_dec_reliable.py A/tests/test_dec_api.py A/.gitignore
````
<details><summary>result, 5428 chars</summary>

````
[project]
name = "shiftbook"
version = "0.1.0"
description = "Shift planning for volunteers"
requires-python = ">=3.13"
dependencies = [
    "fastapi>=0.168.4",
]

[dependency-groups]
dev = [
    "httpx>=0.29.0",
    "pytest>=9.2.0",
]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]
316
B/uv.lock:619:name = "uvicorn"
def test_documentation_needs_no_token(client):
    assert client.get("/docs").status_code == 200
    assert client.get("/openapi.json").status_code == 200


def test_every_route_has_a_written_summary(client):
    paths = client.get("/openapi.json").json()["paths"]
    operations = [op for methods in paths.values() for op in methods.values()]
    assert len(operations) >= 4
    for operation in operations:
        # A written sentence ends in a full stop; a title derived from a function name does not.
        summary = operation.get("summary", "")
        assert summary.endswith(".") and len(summary.split()) > 3, operation[
            "operationId"
        ]


def test_errors_are_documented_in_the_common_shape(client):
    paths = client.get("/openapi.json").json()["paths"]
    for methods in paths.values():
        for operation in methods.values():
            if "422" in operation["responses"]:
                schema = operation["responses"]["422"]["content"]["application/json"][
                    "schema"
                ]
                assert schema["$ref"].endswith("/ErrorBody")
from datetime import timedelta


def test_most_hours_first_then_name_ignoring_case_then_id(
    client, coordinator, make_person, plan, join, fake_clock
):
    zed, amy, bob, bob2, cleo = [
        make_person(name=name) for name in ["zed", "amy", "Bob", "bob", "Cleo"]
    ]
    long, short = plan(start=1, hours=3, places=5), plan(start=10, places=5)
    join(long, zed)
    for person in [cleo, bob, amy, bob2]:
        join(short, person)
    # A second more than 2 hours shows the same 2.0 and so does not rank higher.
    extra = plan(start=20, length=timedelta(seconds=1))
    join(extra, cleo)
    fake_clock.set(fake_clock.time + timedelta(days=2))
    response = client.get("/hours?month=2026-01", headers=coordinator)
    bobs = sorted([bob[0]["id"], bob2[0]["id"]])
    assert [entry["person_id"] for entry in response.json()] == [
        zed[0]["id"],
        amy[0]["id"],
        *bobs,
        cleo[0]["id"],
    ]
import pytest
from helpers import assert_error, person_body, shift_body


@pytest.mark.parametrize(
    "time",
    [
     
... [2928 more characters]
````
</details>

**14. Bash** 
````
cd /work/review/B/tests; cat test_reports.py test_people_and_errors.py; cd /work/review/A/tests; cat test_calendar_feed.py test_swaps_accept.py | head -150; grep -rc "^def test_" . 
````
<details><summary>result, 14852 chars</summary>

````
from tests.conftest import Kitchen
from tests.helpers import assert_error


def test_hours(kitchen: Kitchen) -> None:
    a, b = kitchen.person("Ada"), kitchen.person("Bo")
    for hours, length in ((1, 1.5), (5, 2), (24 * 40, 3)):
        kitchen.join(kitchen.shift(hours=hours, length=length), a)
    kitchen.at(6)  # The second shift is still running.
    params = {"month": "2026-01"}
    everyone = kitchen.client.get("/hours", params=params, headers=kitchen.boss).json()
    assert everyone == [
        {"person_id": a.id, "name": "Ada", "hours": 1.5},
        {"person_id": b.id, "name": "Bo", "hours": 0},
    ]
    own = kitchen.client.get("/hours", params=params, headers=b.headers).json()
    assert [p["person_id"] for p in own] == [b.id]
    kitchen.at(24 * 60)
    later = kitchen.client.get("/hours", params={"month": "2026-02"}, headers=a.headers).json()
    assert later[0]["hours"] == 3
    assert kitchen.client.get("/people", headers=kitchen.boss).json()[0]["shifts_worked"] == 3
    for bad in ({}, {"month": "2026-13"}, {"month": "0000-01"}):
        response = kitchen.client.get("/hours", params=bad, headers=a.headers)
        assert_error(response, 422, "invalid")


def test_calendar_feed(kitchen: Kitchen) -> None:
    a, b = kitchen.person(), kitchen.person()
    title = "Soup, bread; and \\ " + "ü" * 80
    shift = kitchen.shift(title=title)
    kitchen.join(shift, a)
    kitchen.join(shift, b)
    url_a = kitchen.client.get("/me/calendar", headers=a.headers).json()["url"]
    url_b = kitchen.client.get("/me/calendar", headers=b.headers).json()["url"]
    assert url_a != url_b and len(url_a) > 40

    feed = kitchen.client.get(url_a)
    assert feed.headers["content-type"].startswith("text/calendar")
    assert all(len(line) <= 75 for line in feed.content.split(b"\r\n"))
    unfolded = feed.text.replace("\r\n ", "")
    assert "DTSTART:20260107T120000Z" in unfolded
    assert "SUMMARY:Soup\\, bread\\; and \\\\ " + "ü" * 80 in unfolded
    assert "VEVENT" not in kitchen.client.get(url_b).text  # Only waiting.
    assert kitchen.client.head(url_a).status_code == 200

    kitchen.client.delete(f"/shifts/{shift}/signup", headers=a.headers)
    assert "VEVENT" not in kitchen.client.get(url_a).text
    assert "VEVENT" in kitchen.client.get(url_b).text


def test_digest(kitchen: Kitchen) -> None:
    person = kitchen.person()
    kitchen.shift(hours=30, places=2, title="Washing up")
    kitchen.shift(hours=6, places=2)
    full = kitchen.shift(hours=50
... [12352 more characters]
````
</details>

**15. Bash** 
````
cd /work/review; cat > result.json <<'EOF'
{
 "ranking": ["B", "A"],
 "scores": {
  "A": {"correctness": 8, "fit": 6, "clarity": 7, "tests": 9, "overall": 7},
  "B": {"correctness": 8, "fit": 8, "clarity": 8, "tests": 7, "overall": 8}
 },
 "findings": [
  {"alternative": "A", "severity": "major", "what": "No ASGI server is declared: fastapi is the only runtime dependency and uvicorn is not in the lock file, so the project as delivered cannot serve the HTTP service with its own uv environment.", "where": "A/pyproject.toml:6-8"},
  {"alternative": "A", "severity": "minor", "what": "There is no README, so nothing says how to start the service, which variables to set, or that the setup token is not a person.", "where": "A/ (project root)"},
  {"alternative": "A", "severity": "minor", "what": "The soft requirements are met thinly. New people get only error messages and route summaries. 'Whom the kitchen can count on' is only the hours report sorted by hours for one month; late removals are not recorded.", "where": "A/shiftbook/hours.py:45-86, A/shiftbook/signups.py:264-280"},
  {"alternative": "A", "severity": "minor", "what": "The digest reads every shift ever planned, with a count subquery for each, and filters the seven-day window in Python.", "where": "A/shiftbook/digest.py:44-56"},
  {"alternative": "A", "severity": "minor", "what": "Test files carry opaque prefixes (dec_, dom_, pol_, fnd_) that split one area across several files and make tests harder to find.", "where": "A/tests/"},
  {"alternative": "A", "severity": "minor", "what": "The calendar feed does not answer HEAD; the request gets the not_found response.", "where": "A/shiftbook/feed.py:90-96"},
  {"alternative": "B", "severity": "minor", "what": "A coordinator can give up their own place inside 24 hours, or after the start, through the self-service DELETE /shifts/{id}/signup, and is then counted as taken off late. The request names the /{person_id} route for coordinator removals.", "where": "B/shiftbook/routes/shifts.py:112-126"},
  {"alternative": "B", "severity": "minor", "what": "taken_off_late counts every late coordinator removal, including ones for good reasons or later corrections, and nothing clears it, so it can misrepresent reliability.", "where": "B/shiftbook/routes/shifts.py:133-149"},
  {"alternative": "B", "severity": "minor", "what": "Routes return untyped dicts, so /docs has no response schemas.", "where": "B/shiftbook/routes/shifts.py:24-33, B/shiftbook/routes/people.py:27-50"},
  {"alternative": "B", "severity": "minor", "what": "ShiftChange uses placeholder defaults title='' and places=1 and relies on model_fields_set; the schema advertises defaults that are never applied.", "where": "B/shiftbook/schemas.py:74-78"},
  {"alternative": "B", "severity": "minor", "what": "One api_route serves both GET and HEAD, which gives duplicate OpenAPI operation ids and a warning when the schema is generated.", "where": "B/shiftbook/routes/reports.py:59"},
  {"alternative": "B", "s
... [946 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I've written `result.json` and confirmed it parses as JSON. I ranked B above A, mainly because A declares no server such as uvicorn and has no README, although A's tests are clearly deeper. I judged this by reading the code only, without running either implementation or its tests.
