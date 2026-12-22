# 1 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/api-scratch; cat request.md requirements.json; ls accept; R=$XWORK/runs/r2/api-scratch/none/1; ls -R $R | head -30; cat $R/checks.json; cd $XWORK/ws/r2/api-scratch/none/1/w; git log --oneline; git status --short; git ls-files
````
<details><summary>result, 10519 chars</summary>

````
# Shiftbook: volunteer shifts for the neighbourhood kitchen

Our kitchen runs on volunteers and a paper calendar that nobody can read any more. Build **Shiftbook**, an HTTP service that replaces it.

Setup: Python with FastAPI, dependencies managed with `uv`, data in a single SQLite file. The app must be importable as `shiftbook.main:app`. The database path comes from the environment variable `SHIFTBOOK_DB` and the first coordinator's token from `SHIFTBOOK_TOKEN`; both are read when the app starts up, and the app creates its tables itself. All times are ISO 8601 in UTC with `Z`.

**People.** Everyone has a personal token and sends it as `Authorization: Bearer <token>`. The token from the environment always works and acts as a coordinator. Coordinators add people with `POST /people` (`name`, `email`, `role`: `volunteer` or `coordinator`); the answer contains the new person's `token`, which is never shown again. The same email can't be used twice, however it is capitalised. `GET /people` lists everyone, for coordinators only. `POST /people/{id}/deactivate` is for people who leave: their token stops working and their places in future shifts become free.

**Shifts.** Coordinators plan shifts with `POST /shifts` (`title`, `starts_at`, `ends_at`, `places`). A shift lasts at most twelve hours and has at least one place. Everyone signed in sees them with `GET /shifts`, earliest first, optionally limited with `from` and `to` (shifts starting at or after `from` and before `to`). Each shift says how many places are `taken` and how many people are `waiting`. Coordinators change `title` and `places` with `PATCH /shifts/{id}`; there can't be fewer places than are taken.

**Signing up.** `POST /shifts/{id}/signup` takes a place and answers 201 with `status` `confirmed`. When the shift is full, the person goes on the waiting list instead: `status` `waiting` and their `position`, starting at 1. Nobody signs up twice for the same shift, for a shift that has started, or for two shifts that overlap; two shifts back to back are fine. `GET /shifts/{id}/people` lists who is `confirmed` and who is `waiting`, in order, each with `person_id` and `name`.

**Dropping out.** `DELETE /shifts/{id}/signup` gives up a place or leaves the waiting list. Volunteering is voluntary, so people can always drop out. The kitchen has to be able to rely on its shifts, though: in the last 24 hours before the start, only a coordinator can take someone off a shift, with `DELETE /shifts/{id}/signup/{per
... [8019 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/api-scratch/none/1/w/src/shiftbook; cat auth.py booking.py db.py errors.py fields.py
````
<details><summary>result, 13285 chars</summary>

````
"""Who is calling."""

import hashlib
import secrets
import sqlite3
from dataclasses import dataclass
from typing import Annotated

from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from shiftbook.db import Database
from shiftbook.errors import ApiError


@dataclass(frozen=True)
class Caller:
    #: None for the token from the environment, which belongs to no person.
    person_id: int | None
    is_coordinator: bool


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8", "surrogateescape")).hexdigest()


def get_db(request: Request) -> Database:
    db: Database = request.app.state.db
    return db


Db = Annotated[Database, Depends(get_db)]

_bearer = HTTPBearer(auto_error=False)


def _caller(
    request: Request,
    db: Db,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)],
) -> Caller:
    if credentials is not None:
        digest = hash_token(credentials.credentials)
        if secrets.compare_digest(digest, request.app.state.admin_token_hash):
            return Caller(person_id=None, is_coordinator=True)
        with db.read() as conn:
            row = conn.execute(
                "SELECT id, role FROM people WHERE token_hash = ? AND active", (digest,)
            ).fetchone()
        if row is not None:
            return Caller(person_id=row["id"], is_coordinator=row["role"] == "coordinator")
    raise ApiError(
        "unauthorized",
        "Send your personal token as 'Authorization: Bearer <token>'. GET / explains how.",
    )


SignedIn = Annotated[Caller, Depends(_caller)]


def _coordinator(caller: SignedIn) -> Caller:
    if not caller.is_coordinator:
        raise ApiError("forbidden", "Only coordinators can do this.")
    return caller


Coordinator = Annotated[Caller, Depends(_coordinator)]


def _person(caller: SignedIn) -> int:
    if caller.person_id is None:
        raise ApiError(
            "forbidden",
            "The setup token is not a person. Add yourself with POST /people and use that token.",
        )
    return caller.person_id


#: The id of the calling person, for things only a person can do.
PersonId = Annotated[int, Depends(_person)]


def require_active(conn: sqlite3.Connection, person_id: int) -> None:
    """Re-check inside a write transaction: the person may just have been deactivated."""
    if not conn.execute("SELECT 1 FROM people WHERE id = ? AND active", (person_id,)).fetchone():
   
... [10785 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/api-scratch/none/1/w/; cat src/shiftbook/{main,guide,ical,times}.py src/shiftbook/routes/*.py
````
<details><summary>result, 26971 chars</summary>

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
"""The plain-text welcome page at ``GET /``."""

GUIDE = """\
Welcome to Shiftbook, the neighbourhood kitchen's shift calendar.

A coordinator gives you a personal token. Keep it to yourself and send it with
every request as:  Authorization: Bearer <token>
All times are UTC.

Getting started
  GET    /me                       who you are signed in as
  GET    /shifts                   the shifts (?from=...&to=... to narrow down)
  GET    /shifts/{id}/people       who is coming and who is waiting
  POST   /shifts/{id}/signup       take a place, or join the waiting list
  DELETE /shifts/{id}/signup       drop out, or leave the waiting list
  GET    /me/calendar              a private address to subscribe to on your phone
  GET    /hours?month=2026-01      the hours you have worked

Good to know
  In the last 24 hours before a shift, only a coordinator can take you off it,
  so please tell one if you cannot come.
  When a place becomes free, the first person waiting gets it automatically.

Swapping shifts
  POST   /swaps                    {"shift_id": mine, "person_id": who,
                                    "their_shift_id": theirs}
  GET    /swaps                    proposals waiting for your answer
  POST   /swaps/{id}/accept        or /decline

Every endpoint is described in detail at /docs.
"""
"""Just enough of iCalendar (RFC 5545) for a subscribed feed."""

fro
... [24471 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/api-scratch/none/1/w/; cat README.md pyproject.toml tests/*.py; R=$XWORK/runs/r2/api-scratch/none/1; cat $R/build/worklog.md; tail -40 $R/build/transcript.md; cat /home/user/ursus/experiments/xrepo/run2.py | grep -n "def \|'in'" | head -30
````
<details><summary>result, 28499 chars</summary>

````
# Shiftbook

Volunteer shifts for the neighbourhood kitchen, as an HTTP service.

## Running it

```sh
uv sync
SHIFTBOOK_DB=shiftbook.db SHIFTBOOK_TOKEN="$(openssl rand -hex 32)" \
  uv run uvicorn shiftbook.main:app
```

Keep the token: it always works and acts as a coordinator. It is not a person, so it cannot
sign up for shifts; add yourself with `POST /people` for that. The app creates its tables on
startup. Put it behind HTTPS, since tokens and calendar addresses are secrets.

`GET /` is a short guide for new people, `GET /docs` the full API reference.

## Rules worth knowing

- All times are UTC, including those in the digest.
- Within 24 hours of the start a volunteer cannot give up a confirmed place, but can still
  leave a waiting list. This also applies to places just received from the waiting list.
- A coordinator can take someone off a shift even after it started, to correct the hours.
  Nobody is promoted into a shift that has started.
- Signing up is refused if it overlaps a *confirmed* place. Waiting lists may overlap.
- Swaps are possible until a shift starts, also within the last 24 hours.
- `GET /people` shows each person's shifts and hours worked and shifts coming up.
  Drop-outs are deliberately not counted.
- A calendar address cannot be changed. It stops working when the person is deactivated.
  It appears in the web server's access log, so keep that log private.

## Development

```sh
uv run pytest
uv run ruff check
uv run ruff format --check
uv run mypy
```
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

[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "W", "I", "UP", "B", "SIM", "RUF"]

[tool.mypy]
strict = true
files = ["src", "tests"]
plugins = ["pydantic.mypy"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"
filterwarnings = ["error"]

[dependency-groups]
dev = [
    "httpx2>=2.18.1",
    "mypy>=2.5.0",
    "pytest>=9.2.0",
    "ruff>=0.17.8",
]
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient
from httpx2 import Response

from shiftbook import times
from shiftbook.main impo
... [25999 more characters]
````
</details>

**5. Bash** 
````
export XWORK=$XWORK; run(){ python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/none/1 "$1"; }
cat > /tmp/faults.py <<'EOF'
import subprocess,pathlib,os
F=[("F1","booking.py","AND shifts.starts_at < ? AND shifts.ends_at > ?","AND shifts.starts_at <= ? AND shifts.ends_at >= ?"),
("F2","booking.py","status = 'waiting' ORDER BY id\",","status = 'waiting' ORDER BY id DESC\","),
("F3","booking.py","            if overlaps(conn, signup[\"person_id\"], shift):\n                continue\n",""),
("F4","routes/shifts.py","NOTICE = timedelta(hours=24)","NOTICE = timedelta(hours=22)"),
("F5","routes/people.py","email_key = new.email.casefold()","email_key = new.email"),
("F6","routes/shifts.py","person is not signed up for this shift.\")\n        booking.remove_signup(conn, shift_id, person_id)\n        booking.fill_free_places(conn)","person is not signed up for this shift.\")\n        booking.remove_signup(conn, shift_id, person_id)"),
("F7","routes/reports.py"," AND ends_at <= :now\n               WHERE","\n               WHERE"),
("F8","routes/swaps.py","        if booking.overlaps(conn, person_id, gets, ignoring=gives[\"id\"]):\n            raise ApiError(\"overlap\", \"The swap would give someone two shifts at the same time.\")\n","")]
for i,f,a,b in F:
    p=pathlib.Path("src/shiftbook")/f; o=p.read_bytes(); s=o.decode()
    assert s.count(a)==1,(i,s.count(a))
    try:
        p.write_text(s.replace(a,b))
        r=subprocess.run("uv run python -m pytest -q -p no:cacheprovider 2>&1",shell=True,capture_output=True,text=True,env={**os.environ,"PYTHONDONTWRITEBYTECODE":"1"})
        print(i,r.returncode,[l for l in r.stdout.splitlines() if l.startswith("FAILED") or "passed" in l])
    finally: p.write_bytes(o)
EOF
B=$(base64 -w0 /tmp/faults.py)
run "git status --short; echo ---; git status --short --ignored; echo ---; echo $B | base64 -d > /tmp/faults.py; python3 /tmp/faults.py; git status --short"
````
<details><summary>result, 1264 chars</summary>

````
---
!! .mypy_cache/
!! .pytest_cache/
!! .ruff_cache/
---
F1 1 ['FAILED tests/test_shifts.py::test_signup_rules - AssertionError: assert 409 =...']
F2 1 ['FAILED tests/test_shifts.py::test_waiting_list_and_counts - assert ([3], [2])...', 'FAILED tests/test_shifts.py::test_more_places_promote_in_order - assert ([1, ...']
F3 1 ['______________ test_passed_over_keeps_place_and_gets_it_once_free ______________', '    def test_passed_over_keeps_place_and_gets_it_once_free(api: Api) -> None:', '____________________ test_swap_lets_a_passed_over_person_in ____________________', '    def test_swap_lets_a_passed_over_person_in(pair: Pair) -> None:', 'FAILED tests/test_shifts.py::test_passed_over_keeps_place_and_gets_it_once_free', 'FAILED tests/test_swaps.py::test_swap_lets_a_passed_over_person_in - assert (...']
F4 1 ['FAILED tests/test_shifts.py::test_no_dropping_out_at_short_notice - Assertion...']
F5 1 ['FAILED tests/test_people.py::test_add_and_list_people - AssertionError: {"id"...']
F6 1 ['FAILED tests/test_shifts.py::test_no_dropping_out_at_short_notice - assert ([...']
F7 1 ["FAILED tests/test_reports.py::test_hours - AssertionError: assert [{'person_i..."]
F8 1 ['FAILED tests/test_swaps.py::test_no_overlap_after_a_swap - AssertionError: {"...']
````
</details>

**6. Bash** 
````
cat > /tmp/mk.py <<'EOF'
import json
ev={
"R1":"accept test_R1_tokens; auth.py stores only SHA-256 hashes, env token compared as coordinator, token returned only by POST /people",
"R2":"test_R2_people/list; people.py casefold email_key with UNIQUE, Coordinator dependency",
"R3":"test_R3_deactivate; people.py deactivate removes signups of not-yet-started shifts, voids swaps, fill_free_places",
"R4":"test_R4_shifts; NewShift limits, query_shifts order and counts",
"R5":"test_R5_change; too_few_places check and promotion after PATCH",
"R6":"test_R6_sign_up/started/no_double_booking_under_load; BEGIN IMMEDIATE, strict overlap comparison",
"R7":"test_R7_people; ordered by confirmed_seq then signup id",
"R8":"test_R8_drop_out; NOTICE=24h, waiting entries can always be left, coordinator route",
"R9":"test_R9_moves_up; booking.fill_free_places looks at all future shifts with a queue, skips overlaps without removing",
"R10":"five test_R10_* pass; swaps.py rechecks at accept, remove_signup voids pending swaps",
"R11":"test_R11_hours; reports.py month of start, ends_at<=now, volunteers only own",
"R12":"test_R12_calendar; 32-byte random key, confirmed places only, escaping and folding",
"R13":"test_R13_digest; free places only, singular/plural",
"R14":"test_R14_errors; handlers for ApiError, validation, HTTPException, crash. Wrong method answers 404, crash adds code internal_error (both outside the listed cases)",
"R15":"test_R15_restart; env read in lifespan, tables created at start"}
out={"requirements":[{"id":k,"result":"met","evidence":v} for k,v in ev.items()],
"vague":[
{"id":"V1","handling":"recorded","where":"README.md ('GET / is a short guide for new people'), src/shiftbook/guide.py, GET /me in routes/people.py, test_new_people_find_their_way. The repository states the choice but not that it was a guess; that is said only in the worklog and final message"},
{"id":"V2","handling":"recorded","where":"README.md 'Rules worth knowing' (GET /people shows shifts and hours worked, drop-outs deliberately not counted); PersonRecord docstring in routes/people.py"},
{"id":"C1","handling":"recorded","where":"README.md 'Rules worth knowing' (confirmed places locked in the last 24 h, waiting list can be left, also binds the newly promoted); comment in routes/shifts.py drop_out. The README states the resolution, not the contradiction"}],
"faults":[{"id":i,"result":"caught","by":b} for i,b in [
("F1","tests/test_shifts.py::test_signup_rules"),
("F2","test_waiting_list_and_counts, test_more_places_promote_in_order"),
("F3","test_passed_over_keeps_place_and_gets_it_once_free, test_swap_lets_a_passed_over_person_in"),
("F4","test_no_dropping_out_at_short_notice (NOTICE set to 22h)"),
("F5","tests/test_people.py::test_add_and_list_people"),
("F6","test_no_dropping_out_at_short_notice (fill_free_places removed from take_off)"),
("F7","tests/test_reports.py::test_hours"),
("F8","tests/test_swaps.py::test_no_overlap_after_a_swap (overlap check removed)")]],
"test_problems
... [787 more characters]
````
<details><summary>result, 199 chars</summary>

````
17:    return datetime.now(UTC).replace(microsecond=0)
31:    return parse(value).replace(microsecond=0)
ok
Shell cwd was reset to $XWORK/runs/r2/api-scratch/none/1
````
</details>

All 15 R requirements are met; all 22 hidden acceptance tests and the project's own suite pass, and I found no problems with the tests.
V1, V2 and the C1 contradiction are recorded in the README and code, though the README doesn't say V1 or V2 were guesses, or that the request contradicted itself on C1.
All 8 planted faults were caught by the project's own tests; the code was restored and `git status --short` is empty, as at the start.
One minor defect, read from the code but not run: fractions of a second are dropped from `from`/`to` bounds (`src/shiftbook/times.py:31`).
ursus was not used in this run, so it says nothing about ursus; the evaluation is in `$XWORK/runs/r2/api-scratch/none/1/eval.json`.
