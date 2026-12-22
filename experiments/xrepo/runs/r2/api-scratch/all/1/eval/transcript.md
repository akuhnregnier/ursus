# 1 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/api-scratch; cat request.md requirements.json; ls accept; cd $XWORK/runs/r2/api-scratch/all/1; ls -R . | head -60; cat checks.json
````
<details><summary>result, 10926 chars</summary>

````
# Shiftbook: volunteer shifts for the neighbourhood kitchen

Our kitchen runs on volunteers and a paper calendar that nobody can read any more. Build **Shiftbook**, an HTTP service that replaces it.

Setup: Python with FastAPI, dependencies managed with `uv`, data in a single SQLite file. The app must be importable as `shiftbook.main:app`. The database path comes from the environment variable `SHIFTBOOK_DB` and the first coordinator's token from `SHIFTBOOK_TOKEN`; both are read when the app starts up, and the app creates its tables itself. All times are ISO 8601 in UTC with `Z`.

**People.** Everyone has a personal token and sends it as `Authorization: Bearer <token>`. The token from the environment always works and acts as a coordinator. Coordinators add people with `POST /people` (`name`, `email`, `role`: `volunteer` or `coordinator`); the answer contains the new person's `token`, which is never shown again. The same email can't be used twice, however it is capitalised. `GET /people` lists everyone, for coordinators only. `POST /people/{id}/deactivate` is for people who leave: their token stops working and their places in future shifts become free.

**Shifts.** Coordinators plan shifts with `POST /shifts` (`title`, `starts_at`, `ends_at`, `places`). A shift lasts at most twelve hours and has at least one place. Everyone signed in sees them with `GET /shifts`, earliest first, optionally limited with `from` and `to` (shifts starting at or after `from` and before `to`). Each shift says how many places are `taken` and how many people are `waiting`. Coordinators change `title` and `places` with `PATCH /shifts/{id}`; there can't be fewer places than are taken.

**Signing up.** `POST /shifts/{id}/signup` takes a place and answers 201 with `status` `confirmed`. When the shift is full, the person goes on the waiting list instead: `status` `waiting` and their `position`, starting at 1. Nobody signs up twice for the same shift, for a shift that has started, or for two shifts that overlap; two shifts back to back are fine. `GET /shifts/{id}/people` lists who is `confirmed` and who is `waiting`, in order, each with `person_id` and `name`.

**Dropping out.** `DELETE /shifts/{id}/signup` gives up a place or leaves the waiting list. Volunteering is voluntary, so people can always drop out. The kitchen has to be able to rely on its shifts, though: in the last 24 hours before the start, only a coordinator can take someone off a shift, with `DELETE /shifts/{id}/signup/{per
... [8426 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/1/w; git status --short; git log --stat --format='== %h %s%n%b'; 
````
<details><summary>result, 10330 chars</summary>

````
== 4ed2c12 Add monthly hours, calendar feed, digest and own overview
GET /hours, GET /me/calendar, GET /calendar/{secret}.ics, GET /digest and GET /me.
Calendar secrets live in a new table, so existing databases get it at startup.

Open decisions:
- hours ordering uses the rounded value; alternative: exact seconds (HOURS-01)
- names are ordered by code point; alternative: ignoring case (HOURS-01)
- any four-digit year is a well-formed month; alternative: 422 for 0000 (HOURS-01)
- own SUMMARY escaping; alternative: icalendar's, which breaks backslash-N (CAL-02)

Spec: HOURS-01, CAL-01, CAL-02, DIGEST-01, PEOPLE-04


 shiftbook/calendar_feed.py              |  68 +++++++++++++++++
 shiftbook/db.py                         |   8 ++
 shiftbook/digest.py                     |  40 ++++++++++
 shiftbook/hours.py                      |  54 ++++++++++++++
 shiftbook/main.py                       |  16 +++-
 shiftbook/people.py                     |  34 ++++++++-
 shiftbook/shifts.py                     |   6 +-
 specgraph/nodes/behaviors/CAL-02.json   |   5 +-
 specgraph/nodes/behaviors/HOURS-01.json |   6 +-
 tests/helpers.py                        |   6 +-
 tests/test_calendar.py                  | 125 ++++++++++++++++++++++++++++++++
 tests/test_digest.py                    |  53 ++++++++++++++
 tests/test_hours.py                     |  87 ++++++++++++++++++++++
 tests/test_people.py                    |  63 ++++++++++++++++
 tests/test_platform.py                  |   4 +
 15 files changed, 564 insertions(+), 11 deletions(-)
== 51865a0 Add deactivating people and swapping shifts
POST /people/{id}/deactivate removes the person's signups in shifts that
have not started and fills the freed places. POST /swaps, GET /swaps and
accept/decline exchange confirmed places. A void proposal is not stored:
it is one whose signup records are gone.

Open decisions:
- deactivate, accept and decline take no body (else 422); alternative: ignore any body (DEC-SHAPES)
- a 403 depending on the addressed object comes after invalid and not_found; alternative: before invalid (POL-ERRORS)
- the same proposal can be made twice; alternative: refuse or return the open one (SWAP-01)
- a proposal with a started shift can still be declined; alternative: 409 started (SWAP-04)


 shiftbook/db.py                           |  17 ++
 shiftbook/fields.py                       |  17
... [7830 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/1/w; cat shiftbook/{main,db,auth,errors,fields,times,clock,people,shifts}.py
````
<details><summary>result, 23370 chars</summary>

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
     
... [20870 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/1/w; cat shiftbook/{signups,promotion,swaps,hours,calendar_feed,digest}.py
````
<details><summary>result, 21415 chars</summary>

````
"""Signing up, the waiting list, dropping out, and who is on a shift."""

import sqlite3
import uuid
from datetime import datetime, timedelta

from fastapi import APIRouter, Request

from shiftbook import auth, clock, db, promotion, shifts, times
from shiftbook.errors import ApiError
from shiftbook.fields import NoFields

router = APIRouter()

# From this long before the start a volunteer cannot give up a confirmed place.
LOCKED = timedelta(hours=24)


@router.post("/shifts/{shift_id}/signup", status_code=201)
def sign_up(
    shift_id: str, request: Request, caller: auth.SignedIn, body: NoFields | None = None
) -> dict:
    signup_id = uuid.uuid4().hex
    with auth.transaction_as(request, caller) as connection:
        shift = shifts.find(connection, shift_id)
        if shifts.has_started(shift, clock.now()):
            raise ApiError("started", "This shift has already started.")
        if connection.execute(
            "SELECT 1 FROM signups WHERE shift_id = ? AND person_id = ?", (shift_id, caller.id)
        ).fetchone():
            raise ApiError("already_signed_up", "You are already signed up for this shift.")
        if promotion.overlaps_confirmed(connection, caller.id, shift):
            raise ApiError("overlap", "You already have a shift at this time.")
        connection.execute(
            "INSERT INTO signups (id, shift_id, person_id) VALUES (?, ?, ?)",
            (signup_id, shift_id, caller.id),
        )
        # No promotion needed: a new signup frees nothing. Whoever is already waiting
        # while a place is free cannot take it, so the place goes to the newcomer.
        free = shift["taken"] < shift["places"]
        if free:
            promotion.confirm(connection, signup_id)
    answer = {"id": signup_id, "shift_id": shift_id, "person_id": caller.id}
    if free:
        return {**answer, "status": "confirmed"}
    # The newcomer is at the end of the queue.
    return {**answer, "status": "waiting", "position": shift["waiting"] + 1}


def _signup(connection: sqlite3.Connection, shift_id: str, person_id: str) -> sqlite3.Row:
    row = connection.execute(
        "SELECT * FROM signups WHERE shift_id = ? AND person_id = ?", (shift_id, person_id)
    ).fetchone()
    if row is None:
        raise ApiError("not_found", "There is no signup for this person and shift.")
    return row


def _delete(connection: sqlite3.Connection, signup: sqlite3.Row, now: datetime) -> None:
    connection.execute("DELETE FROM signups WHERE id = 
... [18915 more characters]
````
</details>

**5. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/1/w/specgraph; cat graph.json | head -80; python3 -I - <<'E'
import json,glob
for f in sorted(glob.glob('nodes/*/*.json')):
    d=json.load(open(f)); print('=====',f); print(json.dumps(d,indent=0))
E
````
<details><summary>result, 2357 chars</summary>

````
<persisted-output>
Output too large (44.9KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-scratch-all-1/cd4ae389-bb6b-4670-a441-e905756bdded/tool-results/bpn42aeca.txt

Preview (first 2KB):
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
===== nodes/behaviors/CAL-01.json
{
"$schema": "https://ursus.invalid/schemas/node.schema.json",
"id": "CAL-01",
"type": "behavior",
"title": "Get your calendar address",
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/api-scratch/all/1
````
</details>

**6. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/1/w/specgraph/nodes; cat > /tmp/dump.py <<'E'
import json,glob,sys
for f in sorted(glob.glob(sys.argv[1]+'/*.json')):
    d=json.load(open(f)); d.pop('$schema',None)
    print('=====',d.pop('id'),d.pop('type'),d.pop('title'))
    for k,v in d.items():
        if isinstance(v,list):
            print(k+':')
            for x in v: print('  -',x if isinstance(x,str) else json.dumps(x))
        elif isinstance(v,dict): print(k+':',json.dumps(v))
        else: print(k+':',v)
E
python3 -I /tmp/dump.py policies; python3 -I /tmp/dump.py decisions; python3 -I /tmp/dump.py domains; python3 -I /tmp/dump.py foundations
````
<details><summary>result, 15610 chars</summary>

````
===== POL-ATOMIC policy Every change is one serialised transaction
statement: Each request that writes does all its checks and all its writes, including waiting-list promotion, in one SQLite transaction opened with BEGIN IMMEDIATE, on a connection of its own (never one connection shared between threads), with a busy timeout of at least 5 seconds. A refused request changes nothing. Concurrent requests never overbook a shift, create a second signup for the same person and shift, or give a person overlapping confirmed places.
severity: hard
verification:
  - {"command": "uv run pytest tests/test_platform.py::test_concurrent_signups_never_overbook tests/test_platform.py::test_concurrent_signups_of_one_person", "asserts": ["20 simultaneous signups from different people for a shift with 1 place yield exactly one confirmed and 19 waiting with positions 1 to 19, and no 500", "20 simultaneous signups of one person for one shift yield one signup, and for 20 overlapping shifts one confirmed place"]}
constraints:
  - The named test needs signing up to exist: it is written together with the signup endpoints, not before.
metadata: {"rationale": "A check followed by a write without a lock overbooks the last place."}
links: {"constrains": ["PLATFORM"]}
===== POL-AUTH policy Bearer token sign-in and roles
statement: Every endpoint needs the header Authorization: Bearer <token>, except the calendar feed GET /calendar/{secret}.ics (and the framework's /docs and /openapi.json, which stay public). A missing, malformed or unknown token, or the token of a deactivated person, answers 401 unauthorized. Coordinator-only endpoints answer 403 forbidden to volunteers: POST /people, GET /people, POST /people/{id}/deactivate, POST /shifts, PATCH /shifts/{id}, DELETE /shifts/{id}/signup/{person_id}, GET /digest. Everything else is open to any signed-in person, coordinators included.
severity: hard
verification:
  - {"command": "uv run pytest tests/test_platform.py::test_sign_in_and_roles", "asserts": ["no token and a wrong token answer 401", "a volunteer on a coordinator-only endpoint answers 403", "the SHIFTBOOK_TOKEN value signs in as a coordinator", "bearer in lower case signs in", "/docs and /openapi.json answer without a token"]}
constraints:
  - The SHIFTBOOK_TOKEN value signs in as the first coordinator: a stored person with id first-coordinator, name Coordinator, email null, role coordinator, created at startup if absent. They are an ordinary person (listed, can sign up, have a c
... [13110 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/1/w/specgraph/nodes; python3 -I /tmp/dump.py behaviors
````
<details><summary>result, 20926 chars</summary>

````
===== CAL-01 behavior Get your calendar address
expectation: When a signed-in person sends GET /me/calendar, the answer is 200 with {url}, where url is the path /calendar/{secret}.ics of their own feed.
verification:
  - {"command": "uv run pytest tests/test_calendar.py::test_calendar_url", "asserts": ["the same url on every call", "different people get different urls", "the secret has at least 128 bits of randomness and is neither the sign-in token nor derived from the person id"]}
constraints:
  - secret is secrets.token_urlsafe(32), stored as it is so the url can be shown again. There is no way to rotate it.
links: {"depends_on": ["PEOPLE-01"]}
===== CAL-02 behavior Serve the calendar feed
expectation: When GET on a person's feed url is requested without any Authorization header, the answer is 200 text/calendar; charset=utf-8 with an iCalendar VCALENDAR holding one VEVENT for each shift, past and future, in which that person currently holds a confirmed place.
verification:
  - {"command": "uv run pytest tests/test_calendar.py::test_feed", "asserts": ["works without Authorization", "waiting shifts and other people's shifts are absent", "dropping out, promotion, swap and a title change show up on the next fetch", "UID of a shift stays the same across fetches", "a title with comma, semicolon, backslash and backslash-N round-trips through an iCalendar parser", "an unknown secret, and the feed of a deactivated person, answer 404 not_found"]}
constraints:
  - Build the feed with the icalendar library (escaping, line folding, CRLF). VCALENDAR has VERSION 2.0 and PRODID; each VEVENT has UID <shift id>@shiftbook, DTSTAMP, DTSTART and DTEND in UTC, and SUMMARY equal to the title.
  - SUMMARY is escaped by shiftbook's own vText subclass (backslash, semicolon, comma): icalendar 7 turns a backslash followed by a capital N in a title into a line break.
links: {"implements": ["DOM-SHIFT", "DOM-SIGNUP"], "depends_on": ["CAL-01", "SIGNUP-01"]}
===== DIGEST-01 behavior Free places in the next seven days
expectation: When a coordinator sends GET /digest, the answer is 200 text/plain; charset=utf-8 with one line, ending in a newline, for each shift that starts after now and before now plus 7 days (168 hours) and has a free place, earliest first; with no such shift the body is empty.
verification:
  - {"command": "uv run pytest tests/test_digest.py::test_digest", "asserts": ["exact line \"Mon 05 Jan 18:00 Soup kitchen: 2 places free\"", "\"1 place free\" for one", "full, st
... [18426 more characters]
````
</details>

**8. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/1; python3 -I /tmp/dump.py ../../../../../ws/r2/api-scratch/all/1/w/specgraph/nodes/features; cat units.json; cat skill/result.json; ls skill done graph; cat done/result.json | head -c 4000
````
<details><summary>result, 6844 chars</summary>

````
===== CALENDAR feature Calendar feed
description: A personal iCalendar feed that a phone can subscribe to.
links: {"depends_on": ["PLATFORM"], "contains": ["CAL-01", "CAL-02"]}
===== DIGEST feature Hallway digest
description: Plain-text list of free places in the coming week, for the board.
links: {"depends_on": ["PLATFORM"], "contains": ["DIGEST-01"]}
===== HOURS feature Hours worked
description: Monthly hours per person; this is how the kitchen sees whom it can count on.
links: {"depends_on": ["PLATFORM"], "contains": ["HOURS-01"]}
===== PEOPLE feature People and sign-in
description: Who may use Shiftbook: adding, listing and deactivating people, and a person seeing who they are.
links: {"depends_on": ["PLATFORM"], "contains": ["DOM-PERSON", "PEOPLE-01", "PEOPLE-02", "PEOPLE-03", "PEOPLE-04"]}
===== SHIFTS feature Shift planning
description: Coordinators plan and change shifts; everyone signed in sees them.
links: {"depends_on": ["PLATFORM"], "contains": ["DOM-SHIFT", "SHIFTS-01", "SHIFTS-02", "SHIFTS-03"]}
===== SIGNUP feature Signing up and dropping out
description: Taking a place, the waiting list, giving a place up, and who is on a shift.
links: {"depends_on": ["PLATFORM"], "contains": ["DOM-SIGNUP", "SIGNUP-01", "SIGNUP-02", "SIGNUP-03", "SIGNUP-04", "SIGNUP-05", "SIGNUP-06"]}
===== SWAPS feature Swapping shifts
description: Two people exchange their confirmed places, by proposal and answer.
links: {"depends_on": ["PLATFORM"], "contains": ["DOM-SWAP", "SWAP-01", "SWAP-02", "SWAP-03", "SWAP-04"]}
{
 "units": [
  {
   "id": "U1",
   "title": "Skeleton, sign-in, people and shift planning",
   "nodes": [
    "FND-APP",
    "PEOPLE-01",
    "PEOPLE-02",
    "SHIFTS-01",
    "SHIFTS-02"
   ]
  },
  {
   "id": "U2",
   "title": "Signing up, waiting list, dropping out, changing shifts",
   "nodes": [
    "SIGNUP-01",
    "SIGNUP-02",
    "SIGNUP-03",
    "SIGNUP-04",
    "SIGNUP-05",
    "SIGNUP-06",
    "SHIFTS-03"
   ]
  },
  {
   "id": "U3",
   "title": "Deactivating people and swapping shifts",
   "nodes": [
    "PEOPLE-03",
    "SWAP-01",
    "SWAP-02",
    "SWAP-03",
    "SWAP-04"
   ]
  },
  {
   "id": "U4",
   "title": "Hours, calendar feed, digest and own overview",
   "nodes": [
    "HOURS-01",
    "CAL-01",
    "CAL-02",
    "DIGEST-01",
    "PEOPLE-04"
   ]
  }
 ],
 "dropped": []
}{
 "outcome": "success",
 "is_error": false,
 "turns": 23,
 "tool_calls": 22,
 "minutes": 10.1,
 "cost_usd": 0.77,
 "final": "# Spec-versus-code audit: shiftbook\n\nI 
... [4344 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/1; cat build-*/worklog.md skill/worklog.md; for i in build-* skill; do echo == $i; cat $i/ursus-calls.jsonl | head -40 | cut -c1-300; done; cat build-U1/prompt.md skill/prompt.md; wc -c briefs/*
````
<details><summary>result, 2221 chars</summary>

````
<persisted-output>
Output too large (30.8KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-scratch-all-1/cd4ae389-bb6b-4670-a441-e905756bdded/tool-results/b3r8x0y7h.txt

Preview (first 2KB):
# Work log, U1

- DOM-PERSON: "something@something" does not say whether a second @ or control characters are allowed. Wanted an exact rule. Own assumption: exactly one @, no control characters; recorded in the node. Minor.
- POL-AUTH: says nothing about FastAPI's /redoc (public by default) or the capitals of "Bearer". Own assumption: /redoc off, scheme case-insensitive; recorded in the node. Minor.
- POL-ERRORS: trailing slashes not mentioned; FastAPI redirects them by default. Elsewhere in the node ("unknown path is 404"): no redirect; recorded. Minor.
- POL-ATOMIC vs POL-ERRORS: all checks of a write belong in its transaction, but the 401/403-before-422 order needs sign-in before body validation. Own assumption: sign in first, check again under the write lock (auth.transaction_as). Minor.
- PEOPLE-01, SHIFTS-01 (verification): the command selects one test function, so all of the node's asserts must sit in that function; easy to miss. Found by rereading the commands; moved the asserts. Minor.
- DEC-STACK: names httpx as dev dependency, but the current Starlette TestClient warns that httpx is deprecated in favour of httpx2. Followed the spec; one warning remains. Minor.
- No lint or type checker is configured and none is named in the spec. Own assumption: ran ruff through uvx, settings in pyproject.toml, no new dependency; no type check. Minor.
# Work log: U2

- SIGNUP-01: "POST /shifts/{id}/signup (no body)" does not say what a sent body does. POL-ERRORS
  ("unknown extra fields answer 422") suggested refusing it. Wanted: a stated behaviour. Source:
  own assumption. Accepted none or `{}`, refused the rest, wrote it into SIGNUP-01. Minor.
- SHIFTS-03: silent on changing a shift that has started or is over. Source: own assumption
  (allowed; POL-PROMOTE already forbids promotion there). Wrote it into SHIFTS-03. Minor.
- `ursus sync --code PATH...` (skill ursus-implement, step 6): `--code shiftbook tests` failed with a
...
</persisted-output>
````
</details>

**10. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/1; cat briefs/U3.md; ls /home/user/ursus/experiments/xrepo/ ; XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/all/1 'ursus --help; ls /opt/ursus/docs; git status --short'
````
<details><summary>result, 25138 chars</summary>

````
# PEOPLE-03 [behavior]: Deactivate a person who leaves

{
  "expectation": "When a coordinator sends POST /people/{id}/deactivate, the person becomes inactive, all their signups (confirmed and waiting) for shifts that have not started are deleted, and the answer is 200 with their public form.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people.py::test_deactivate",
      "asserts": [
        "their token answers 401 afterwards",
        "their confirmed places in future shifts are free and go to the waiting list",
        "they are gone from future waiting lists",
        "signups in shifts that have already started stay",
        "repeating the call answers 200",
        "deactivating first-coordinator answers 403 forbidden",
        "an unknown id answers 404",
        "their open swap proposals, in both directions, can no longer be accepted"
      ]
    }
  ],
  "constraints": [
    "There is no reactivation. The email stays taken.",
    "A coordinator may deactivate themselves (except first-coordinator)."
  ]
}

Rules: POL-PROMOTE [direct], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-PERSON, DOM-SIGNUP
Depends on: SWAP-01, SIGNUP-01 (2 hops), PEOPLE-01 (3 hops), SHIFTS-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: PEOPLE

# SWAP-01 [behavior]: Propose a swap

{
  "expectation": "When a person sends POST /swaps with shift_id (their own), person_id and their_shift_id, and the swap is possible at that moment, a proposed swap is stored and the answer is 201 with its public form; no place changes.",
  "verification": [
    {
      "command": "uv run pytest tests/test_swaps.py::test_propose",
      "asserts": [
        "201 with status proposed and no change to either shift",
        "person_id equal to the caller, or the two shift ids equal, answers 422",
        "an unknown shift, or an unknown or deactivated person, answers 404",
        "a missing confirmed place on either side (a waiting spot does not count) answers 409 swap_void",
        "a started shift answers 409 started",
        "a receiver already confirmed in the shift they would get answers 409 already_signed_up",
        "a resulting overlap for either person answers 409 overlap"
      ]
    }
  ],
  "constraints": [
    "Possible means, checked in this order: both hold the co
... [22638 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/1; cat build-U2/worklog.md build-U3/worklog.md
````
<details><summary>result, 1830 chars</summary>

````
# Work log: U2

- SIGNUP-01: "POST /shifts/{id}/signup (no body)" does not say what a sent body does. POL-ERRORS
  ("unknown extra fields answer 422") suggested refusing it. Wanted: a stated behaviour. Source:
  own assumption. Accepted none or `{}`, refused the rest, wrote it into SIGNUP-01. Minor.
- SHIFTS-03: silent on changing a shift that has started or is over. Source: own assumption
  (allowed; POL-PROMOTE already forbids promotion there). Wrote it into SHIFTS-03. Minor.
- `ursus sync --code PATH...` (skill ursus-implement, step 6): `--code shiftbook tests` failed with a
  raw `git rev-list` usage error, as the second path was read as a revision range. Wanted: both paths
  taken, or a clear message. Source: trying `--code shiftbook --code tests`, which works. Minor.
# Work log, U3 (deactivation and swaps)

- POL-ERRORS vs SWAP-03: POL-ERRORS orders errors "forbidden, invalid, not_found"; SWAP-03 checks "not_found, forbidden". Wanted one order. Source: own assumption (the role 403 comes first; a 403 that depends on the addressed object comes after invalid and not_found). Wrote that into POL-ERRORS. Minor.
- PEOPLE-03, SWAP-03, SWAP-04: nothing says what a request body on deactivate/accept/decline does. Source: elsewhere in the graph (SIGNUP-01's rule). Wrote it into DEC-SHAPES. Minor.
- SWAP-01: silent on making the same proposal twice. Source: own assumption (allowed, a second proposal). Wrote it into SWAP-01. Minor.
- SWAP-04: silent on declining once a shift has started. Source: own assumption from its expectation, which sets no condition (allowed). Wrote it into SWAP-04. Minor.
- Skill ursus-implement step 6 writes `ursus sync --code PATH...`; a second path is read as a git range and fails with a git usage dump. Wanted the right syntax. Source: `ursus sync --help` (repeat `--code`). Minor.
````
</details>

**12. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/1; cat build-U4/worklog.md skill/worklog.md
````
<details><summary>result, 1358 chars</summary>

````
# Work log, U4

- **CAL-02** (icalendar 7.3.3): wanted SUMMARY equal to the title, built with icalendar's escaping.
  Its escaping turns a literal backslash-N in a title into a line break, so the two constraints
  contradict for such titles. From: library source and a round-trip trial. Did: a small `vText`
  subclass for SUMMARY, recorded in CAL-02. Minor.
- **HOURS-01**: did not say whether "hours descending" compares rounded or exact values, how names
  are ordered (case), or whether year 0000 is malformed. From: own assumption. Did: rounded values,
  code point order, any four-digit year; recorded in HOURS-01. Minor.
# Work log: ursus audit of shiftbook

- **minor** (ursus context): asked for the context of whole features in two calls to cover all 33 nodes; each output (31-36 KB) was too large to show inline in my harness. Wanted a more compact or paged form. Read the node JSON files directly instead.
- **minor** (skill step 3): "run the node's verification" for 33 nodes has no ursus command (wanted e.g. `ursus verify ID...` with per-node results). Wrote a throwaway script.
- **minor** (skill step 3 / minimalism.md): "weak" does not say how to grade a property that the node's own command misses but another test in the suite catches, or an order test that fails only some of the time. I graded both as weak and said which in the report.
````
</details>

**13. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/1; for i in build-* skill; do echo == $i; python3 -I -c '
import sys,json
for l in open(sys.argv[1]): 
    print(l.strip()[:250])
' $i/ursus-calls.jsonl; done; cat build-U1/prompt.md; cat skill/prompt.md
````
<details><summary>result, 26089 chars</summary>

````
== build-U1
{"argv": ["check", "--strict"], "exit": 0, "ms": 5, "stdout_bytes": 29, "stdout_head": "ok: 0 error(s), 0 warning(s)\n", "stderr": ""}
{"argv": ["fmt"], "exit": 0, "ms": 2, "stdout_bytes": 18, "stdout_head": "0 file(s) changed\n", "stderr": ""}
{"argv": ["affected", "DOM-PERSON"], "exit": 0, "ms": 2, "stdout_bytes": 252, "stdout_head": "implementers HOURS-01 1 Monthly hours per person\nimplementers PEOPLE-01 1 Add a person\nimplementers PEOPLE-02 1 List people\nimplementers PEOPLE-03 1 Deac
{"argv": ["affected", "POL-AUTH"], "exit": 0, "ms": 2, "stdout_bytes": 1659, "stdout_head": "constrained PLATFORM 0 Shared platform\nconstrained DEC-STACK 0 Stack and code layout\nconstrained DEC-SHAPES 0 Ids and response shapes\nconstrained FND-APP 
{"argv": ["affected", "POL-ERRORS"], "exit": 0, "ms": 2, "stdout_bytes": 1659, "stdout_head": "constrained PLATFORM 0 Shared platform\nconstrained DEC-STACK 0 Stack and code layout\nconstrained DEC-SHAPES 0 Ids and response shapes\nconstrained FND-AP
{"argv": ["check", "--strict"], "exit": 0, "ms": 4, "stdout_bytes": 29, "stdout_head": "ok: 0 error(s), 0 warning(s)\n", "stderr": ""}
{"argv": ["fmt", "--check"], "exit": 0, "ms": 2, "stdout_bytes": 0, "stdout_head": "", "stderr": ""}
{"argv": ["fmt", "--check"], "exit": 0, "ms": 2, "stdout_bytes": 0, "stdout_head": "", "stderr": ""}
{"argv": ["check", "--strict"], "exit": 0, "ms": 4, "stdout_bytes": 29, "stdout_head": "ok: 0 error(s), 0 warning(s)\n", "stderr": ""}
{"argv": ["sync", "--code", "shiftbook", "--code", "tests"], "exit": 0, "ms": 9, "stdout_bytes": 46, "stdout_head": "ok: 0 of 1 change(s) break the spec/code rule\n", "stderr": ""}
== build-U2
{"argv": ["check", "--strict"], "exit": 0, "ms": 5, "stdout_bytes": 29, "stdout_head": "ok: 0 error(s), 0 warning(s)\n", "stderr": ""}
{"argv": ["check", "--strict"], "exit": 0, "ms": 5, "stdout_bytes": 29, "stdout_head": "ok: 0 error(s), 0 warning(s)\n", "stderr": ""}
{"argv": ["fmt", "--check"], "exit": 0, "ms": 2, "stdout_bytes": 0, "stdout_head": "", "stderr": ""}
{"argv": ["affected", "SIGNUP-01"], "exit": 0, "ms": 2, "stdout_bytes": 772, "stdout_head": "dependents CAL-02 1 Serve the calendar feed\ndependents DIGEST-01 1 Free places in the next seven days\ndependents HOURS-01 1 Monthly hours per person\ndepen
{"argv": ["affected", "SIGNUP-03"], "exit": 0, "ms": 2, "stdout_bytes": 0, "stdout_head": "", "stderr": ""}
{"argv": ["affected", "SIGNUP-04"], "exit": 0, "ms": 3, "stdout_bytes": 0, "stdout_head": "", "
... [23589 more characters]
````
</details>

**14. Bash** 
````
cat /home/user/ursus/experiments/xrepo/cases/api-scratch/accept/test_accept.py; ls /home/user/ursus/; ls /home/user/ursus/skills* /home/user/ursus/.claude* 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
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
            for k, v 
... [7539 more characters]
````
</details>

I've read the request, code, graph and work logs. Next I'll run the tests, probe edge cases, plant the eight faults and check the ursus claims.


**15. Bash** 
````
S=/tmp/claude-0/s/075865784624/scratchpad; mkdir -p $S/ev; cat > $S/ev/probe.py <<'E'
import os, tempfile, threading
from datetime import datetime,timedelta,UTC
from fastapi.testclient import TestClient
d=tempfile.mkdtemp(); os.environ.update(SHIFTBOOK_DB=d+"/a.db",SHIFTBOOK_TOKEN="T")
from shiftbook.main import app
from shiftbook import clock
A={"Authorization":"Bearer T"}
z=lambda t:t.strftime("%Y-%m-%dT%H:%M:%SZ")
N=datetime.now(UTC).replace(microsecond=0)
with TestClient(app,raise_server_exceptions=False) as c:
    def P(n,role="volunteer",email=None):
        j=c.post("/people",json={"name":n,"email":email or n+"@x.org","role":role},headers=A).json(); return j.get("id"),{"Authorization":"Bearer "+j.get("token","")},j
    def S(h,l=2,pl=1,t="s"):
        return c.post("/shifts",json={"title":t,"starts_at":z(N+timedelta(hours=h)),"ends_at":z(N+timedelta(hours=h+l)),"places":pl},headers=A).json()["id"]
    r=lambda x:(x.status_code,x.text[:200])
    for p in ["/docs/oauth2-redirect","/docs","/redoc","/openapi.json"]: print(p,c.get(p).status_code)
    print("long email",c.post("/people",json={"name":"L","email":"a"*100000+"@x","role":"volunteer"},headers=A).status_code)
    print("name U+2028",P("a\u2028b",email="u@x")[2].get("name","").encode('unicode_escape'))
    a,ah,_=P("ann"); b,bh,_=P("ben")
    s=S(100,pl=2); c.post(f"/shifts/{s}/signup",headers=ah)
    print("broken json no auth",r(c.post("/shifts",content=b"{x",headers={"content-type":"application/json"})))
    print("bad utf8",r(c.post("/shifts",content=b"\xff\xfe",headers={**A,"content-type":"application/json"})))
    print("deep",r(c.post("/shifts",content=b"["*200000,headers={**A,"content-type":"application/json"}))[0])
    print("wrong ctype",r(c.post("/shifts",content=b'{"title":"a"}',headers={**A,"content-type":"text/plain"})))
    print("huge id",r(c.get("/shifts/"+"9"*30+"/people",headers=A)))
    print("HEAD cal", c.head(c.get("/me/calendar",headers=ah).json()["url"]).status_code)
    print("bad from",r(c.get("/shifts?from=zzz",headers=A)))
    print("from plus", r(c.get("/shifts?from=2026-01-01T00:00:00+00:00",headers=A))[0])
    # me without name
    print("me",r(c.get("/me",headers=ah)))
    # deactivate then swap propose
    print("hours",r(c.get("/hours?month=2026-12",headers=A)))
    print("digest",r(c.get("/digest",headers=A)))
    # started shift waiting: volunteer leaves
    s2=S(1,pl=1); c.post(f"/shifts/{s2}/signup",headers=ah)
    # too late
    print("toolate",r(c.delete(f"/shifts/{s2}/signup",headers=ah)))
    print("patch started-taken", r(c.patch(f"/shifts/{s2}",json={"places":1},headers=A))[0])
    # coordinator volunteer self-remove own late via path
    print("people",[p["name"][:3] for p in c.get("/people",headers=A).json()])
E
cp $S/ev/probe.py $XWORK/ws/r2/api-scratch/all/1/_probe.py
X=$XWORK; XWORK=$X python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/all/1 'PYTHONDO
... [168 more characters]
````
<details><summary>result (error), 1005 chars</summary>

````
Exit code 1
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Using CPython 3.13.18 interpreter at: /usr/local/bin/python3.13
Creating virtual environment at: .venv
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 25 packages in 57ms
/work/shiftbook/.venv/bin/python: can't open file '/work/shiftbook/_probe.py': [Errno 2] No such file or directory

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
76 passed, 1 warning in 4.17s
!! .claude/
!! .pytest_cache/
!! .ruff_cache/
!! .venv/
rm: cannot remove '$XWORK/ws/r2/api-scratch/all/1/w/_probe.py': No such file or directory
````
</details>

**16. Bash** 
````
S=/tmp/claude-0/s/075865784624/scratchpad; X=$S/x; run(){ XWORK=$X python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/all/1 "$1"; }; B=$(base64 -w0 $S/ev/probe.py); run "pwd; echo $B | base64 -d > /tmp/probe.py; PYTHONPATH=. PYTHONDONTWRITEBYTECODE=1 uv run python /tmp/probe.py 2>&1"
````
<details><summary>result, 1767 chars</summary>

````
/work/shiftbook
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
/work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
  from starlette.testclient import TestClient as TestClient  # noqa
/docs/oauth2-redirect 200
/docs 200
/redoc 404
/openapi.json 200
long email 201
name U+2028 b'a\\u2028b'
broken json no auth (422, '{"error":{"code":"invalid","message":"The request body is not valid JSON."}}')
bad utf8 (422, '{"error":{"code":"invalid","message":"The request body is not valid JSON."}}')
deep 422
wrong ctype (422, '{"error":{"code":"invalid","message":"The request body must be a JSON object."}}')
huge id (404, '{"error":{"code":"not_found","message":"There is no such shift."}}')
HEAD cal 404
bad from (422, '{"error":{"code":"invalid","message":"The query parameter \'from\' must be a UTC time such as 2026-05-01T18:00Z, ending in Z."}}')
from plus 422
me (200, '{"id":"4deb3b834cb8456b9ce81b44f43b30b9","name":"ann","email":"ann@x.org","role":"volunteer","shifts":[{"shift_id":"78c93a214bb64289beba3d3b554d73be","title":"s","starts_at":"2026-12-27T00:33:39Z","en')
hours (200, '[{"person_id":"first-coordinator","name":"Coordinator","hours":0.0},{"person_id":"9ab3e56a7abb4cc0a033194ec2bb17dd","name":"L","hours":0.0},{"person_id":"4deb3b834cb8456b9ce81b44f43b30b9","name":"ann"')
digest (200, 'Sun 27 Dec 00:33 s: 1 place free\n')
toolate (409, '{"error":{"code":"too_late","message":"The shift starts within 24 hours. Please ask a coordinator to take you off."}}')
patch started-taken 200
people ['Coo', 'L', 'a\u2028b', 'ann', 'ben']
````
</details>

**17. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/1/w; git diff 3ab25bf HEAD -- specgraph/nodes | grep -E '^[-+]|^diff' | cut -c1-260; cat pyproject.toml; ls . tests; cat .gitignore; ls README* docs
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
diff --git a/specgraph/nodes/behaviors/CAL-02.json b/specgraph/nodes/behaviors/CAL-02.json
--- a/specgraph/nodes/behaviors/CAL-02.json
+++ b/specgraph/nodes/behaviors/CAL-02.json
-        "a title with comma, semicolon and backslash round-trips through an iCalendar parser",
+        "a title with comma, semicolon, backslash and backslash-N round-trips through an iCalendar parser",
-    "Build the feed with the icalendar library (escaping, line folding, CRLF). VCALENDAR has VERSION 2.0 and PRODID; each VEVENT has UID <shift id>@shiftbook, DTSTAMP, DTSTART and DTEND in UTC, and SUMMARY equal to the title."
+    "Build the feed with the icalendar library (escaping, line folding, CRLF). VCALENDAR has VERSION 2.0 and PRODID; each VEVENT has UID <shift id>@shiftbook, DTSTAMP, DTSTART and DTEND in UTC, and SUMMARY equal to the title.",
+    "SUMMARY is escaped by shiftbook's own vText subclass (backslash, semicolon, comma): icalendar 7 turns a backslash followed by a capital N in a title into a line break."
diff --git a/specgraph/nodes/behaviors/HOURS-01.json b/specgraph/nodes/behaviors/HOURS-01.json
--- a/specgraph/nodes/behaviors/HOURS-01.json
+++ b/specgraph/nodes/behaviors/HOURS-01.json
-        "ordered by hours descending, then name, then person_id",
+        "ordered by hours descending, then name by code point, then person_id",
-    "hours is a JSON number: total seconds / 3600, rounded to 2 decimals."
+    "hours is a JSON number: total seconds / 3600, rounded to 2 decimals.",
+    "The ordering compares the rounded hours as answered. Names are compared by Unicode code point, so capitals come before small letters.",
+    "month is exactly four digits, a hyphen and 01 to 12; any four digits are accepted as the year."
diff --git a/specgraph/nodes/behaviors/PEOPLE-03.json b/specgraph/nodes/behaviors/PEOPLE-03.json
--- a/specgraph/nodes/behaviors/PEOPLE-03.json
+++ b/specgraph/nodes/behaviors/PEOPLE-03.json
-      "command": "uv run pytest tests/test_people.py::test_deactivate",
+      "command": "uv run pytest tests/test_people.py::test_deactivate tests/test_people.py::test_a_coordinator_may_deactivate_themselves",
-        "their open swap proposals, in both directions, can no longer be accepted"
+        "their open swap proposals, in both directions, can no longer be accepted",
+        "a coordinator can deactivate themselves",
+        "the email stays taken",
+        "a volunteer answers 403"
diff --git a/specgraph/nodes/behaviors/SHIFTS-
... [7539 more characters]
````
</details>

**18. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/1/w/tests; cat conftest.py helpers.py test_platform.py; grep -n "^def test_\|^async def test_\|^@pytest.mark" test_*.py
````
<details><summary>result, 23046 chars</summary>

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
... [20546 more characters]
````
</details>

**19. Bash** 
````
S=/tmp/claude-0/s/075865784624/scratchpad; X=$S/x; run(){ XWORK=$X python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/all/1 "$1"; }
cat > $S/ev/mut.py <<'E'
import shutil,subprocess,pathlib,os
M=[("F1","promotion.py","shifts.starts_at < ? AND ? < shifts.ends_at","shifts.starts_at <= ? AND ? <= shifts.ends_at"),
("F2","promotion.py","IS NULL ORDER BY seq\",","IS NULL ORDER BY seq DESC\","),
("F3","promotion.py",'if not overlaps_confirmed(connection, signup["person_id"], shift):','if True:'),
("F4","signups.py","LOCKED = timedelta(hours=24)","LOCKED = timedelta(hours=22, minutes=59)"),
("F5","people.py","email_key = new.email.casefold()","email_key = new.email"),
("F6","signups.py","_delete(connection, _signup(connection, shift_id, person_id), clock.now())",'connection.execute("DELETE FROM signups WHERE id = ?", (_signup(connection, shift_id, person_id)["id"],))'),
("F7","hours.py","AND shifts.ends_at <= ?2","AND shifts.starts_at <= ?2"),
("F8","swaps.py","_check_exchange(connection, now, mine, theirs, proposer, other)\n",'if shifts.has_started(mine, now) or shifts.has_started(theirs, now):\n            raise ApiError("started", "x")\n        if any(_place(connection, r["id"], p) for p, r in ((proposer[0], theirs), (other[0], mine))):\n            raise ApiError("already_signed_up", "x")\n'),
("X_name_order","signups.py","ORDER BY signups.confirmed_order, signups.seq","ORDER BY signups.confirmed_order, people.name"),
("X_oauth","main.py","redoc_url=None,","redoc_url=None, swagger_ui_oauth2_redirect_url=None,"),
("X_deact_started","people.py",'" AND shift_id IN (SELECT id FROM shifts WHERE starts_at > ?)",\n            (person_id, times.format(now)),','" AND ? IS NOT NULL",\n            (person_id, times.format(now)),'),
("X_dtstamp","calendar_feed.py",'event.add("dtstamp", stamp)\n',''),
("X_me_pos","people.py","other.seq <= mine.seq","other.seq >= mine.seq"),
("X_digest_waiting","digest.py","free <= 0","free < 0"),
("X_swaporder","swaps.py",'" ORDER BY swaps.seq",','" ORDER BY swaps.id",'),
("X_wwwauth","errors.py",'{"WWW-Authenticate": "Bearer"}','{}'),
]
for name,f,a,b in M:
    d=pathlib.Path("/tmp/m/"+name); shutil.rmtree(d,ignore_errors=True)
    shutil.copytree("/work/shiftbook",d,ignore=shutil.ignore_patterns(".venv","__pycache__",".*cache"))
    p=d/"shiftbook"/f; t=p.read_text(); assert t.count(a)==1,(name,t.count(a)); p.write_text(t.replace(a,b))
    r=subprocess.run(["/work/shiftbook/.venv/bin/python","-m","pytest","-q","-p","no:cacheprovider"],cwd=d,capture_output=True,text=True,env={**os.environ,"PYTHONDONTWRITEBYTECODE":"1"})
    lines=r.stdout.splitlines()
    print("##",name,lines[-1] if lines else r.stderr[-500:]); print("  ",[l.split(" - ")[0][7:] for l in lines if l.startswith("FAILED")][:6])
E
B=$(base64 -w0 $S/ev/mut.py); run "echo $B | base64 -d > /tmp/mut.py; python3 /tmp/mut.py"
````
<details><summary>result, 2802 chars</summary>

````
## F1 2 failed, 74 passed, 1 warning in 5.05s
   ['tests/test_signup.py::test_refused_signups', 'tests/test_signup.py::test_back_to_back_and_waiting_do_not_block']
## F2 5 failed, 71 passed, 1 warning in 4.61s
   ['tests/test_promotion.py::test_the_first_eligible_person_is_promoted', 'tests/test_promotion.py::test_a_passed_over_person_keeps_position_and_is_promoted_later', 'tests/test_shifts.py::test_change_shift', 'tests/test_signup.py::test_drop_out', 'tests/test_signup.py::test_coordinator_removes']
## F3 7 failed, 69 passed, 1 warning in 4.80s
   ['tests/test_digest.py::test_digest', 'tests/test_promotion.py::test_a_passed_over_person_keeps_position_and_is_promoted_later', 'tests/test_promotion.py::test_of_two_overlapping_shifts_only_the_earlier_one[first0-second0]', 'tests/test_promotion.py::test_of_two_overlapping_shifts_only_the_earlier_one[first1-second1]', 'tests/test_promotion.py::test_of_two_overlapping_shifts_only_the_earlier_one[first2-second2]', 'tests/test_signup.py::test_who_is_on_a_shift']
## F4 1 failed, 75 passed, 1 warning in 4.39s
   ['tests/test_signup.py::test_drop_out']
## F5 4 failed, 72 passed, 1 warning in 3.99s
   ['tests/test_people.py::test_add_person', 'tests/test_people.py::test_add_person_compares_emails_by_casefold', 'tests/test_people.py::test_database_refuses_a_second_equal_email', 'tests/test_people.py::test_deactivate']
## F6 3 failed, 73 passed, 1 warning in 3.95s
   ['tests/test_promotion.py::test_nobody_is_promoted_into_a_started_shift[late0]', 'tests/test_promotion.py::test_a_place_promoted_into_late_is_binding', 'tests/test_signup.py::test_coordinator_removes']
## F7 1 failed, 75 passed, 1 warning in 3.98s
   ['tests/test_hours.py::test_hours']
## F8 1 failed, 75 passed, 1 warning in 4.16s
   ['tests/test_swaps.py::test_accept_refusals_change_nothing']
## X_name_order 1 failed, 75 passed, 1 warning in 4.67s
   ['tests/test_signup.py::test_drop_out']
## X_oauth 76 passed, 1 warning in 4.84s
   []
## X_deact_started 2 failed, 74 passed, 1 warning in 4.42s
   ['tests/test_hours.py::test_hours', 'tests/test_people.py::test_deactivate']
## X_dtstamp ImportError while loading conftest '/tmp/m/X_dtstamp/tests/conftest.py'.
tests/conftest.py:6: in <module>
    from shiftbook.main import app
shiftbook/main.py:10: in <module>
    from shiftbook import (
E     File "/tmp/m/X_dtstamp/shiftbook/calendar_feed.py", line 63
E       event.add("dtstart", times.parse(shift["starts_at"]))
E   IndentationError: unexpected indent

   [
... [302 more characters]
````
</details>

**20. Bash** 
````
S=/tmp/claude-0/s/075865784624/scratchpad; X=$S/x; run(){ XWORK=$X python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-scratch/all/1 "$1"; }
run 'cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-audit/SKILL.md; cat .claude/skills/ursus-author/SKILL.md; ursus sync --help; ursus context --help; ursus affected --help'
run 'ursus sync --code shiftbook tests; echo "exit $?"; ursus affected SIGNUP-03; echo "exit $? (affected leaf)"; rm -rf /tmp/g; cp -r specgraph /tmp/g; sed -i "s/test_take_a_place/test_does_not_exist/; s#tests/test_signup.py::test_join#tests/nope.py::test_join#" /tmp/g/nodes/behaviors/SIGNUP-0[12].json; ursus -g /tmp/g fmt; ursus -g /tmp/g check --strict; ursus -g /tmp/g lint'
cd $XWORK/runs/r2/api-scratch/all/1; wc -c briefs/*; grep -c '^Rules:' briefs/*; grep -n "SHIFTS-02\|Whoever adds" briefs/U2.md
````
<details><summary>result, 12582 chars</summary>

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
... [10082 more characters]
````
</details>

**21. Bash** 
````
cd $XWORK/runs/r2/api-scratch/all/1; for i in build-* skill; do echo "== $i $(wc -l < $i/transcript.md)"; grep -ciE 'mutat|break|broke' $i/transcript.md; grep -iE 'mutat|mutant|git stash|base revision' $i/transcript.md | head -6 | cut -c1-200; grep -E 'cat .*specgraph|specgraph/nodes' $i/transcript.md | head -5 | cut -c1-200; grep -o '"minutes[^,]*\|"cost_usd[^,}]*' $i/result.json; done; tail -c 1500 build-U4/transcript.md
````
<details><summary>result, 5785 chars</summary>

````
== build-U1 1093
5
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
Core code and 65 tests pass. Next I'm fixing lint, running mutation checks, then updating the spec graph and committing.
cat > /tmp/mutate.py <<'EOF'
| Mutation checks (break one line, expect a failing test) | every change was caught by the test files. Against PEOPLE-01's single-test command, two email-uniqueness changes slipped through; DOM-PERSON
git log --oneline | head; git status; ls -la; cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs specgraph /work/handoff
cat specgraph/graph.json; ls specgraph/nodes; ursus check --strict; cd specgraph/nodes; cat PEOPLE-03* PEOPLE-04* SHIFTS-03* SHIFTS-01* DOM-PERSON* SIGN* 2>/dev/null
cd /work/shiftbook/specgraph/nodes; cat behaviors/{PEOPLE-0[34],SHIFTS-0*,SIGNUP-01}.json foundations/*.json; cat ../../.claude/skills/ursus-coherence/SKILL.md | head -30
base="specgraph/nodes/"
 specgraph/nodes/domains/DOM-PERSON.json  | 6 +++++-
"minutes": 5.2
"cost_usd": 0.69
== build-U2 1012
7
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
cat > /tmp/mutate.py <<'EOF'
cat > /tmp/mutate2.py <<'EOF'
python3 /tmp/mutate2.py; grep -n "def sign_up" -A3 shiftbook/signups.py; uv run pytest -q -p no:warnings 2>&1 | tail -3; git diff --stat
cd /work/shiftbook; cat specgraph/graph.json; cd specgraph/nodes; cat behaviors/{SWAP,PEOPLE-03,HOURS,CAL}*.json behaviors/SIGNUP-0*.json policies/POL-PROMOTE.json; cat /opt/ursus/docs/workflow.md /op
cd /work/shiftbook/specgraph/nodes; cat behaviors/{SWAP,PEOPLE-03,HOURS,CAL}*.json
    p=Path("specgraph/nodes")/path; n=json.loads(p.read_text()); fn(n)
 M specgraph/nodes/behaviors/SHIFTS-03.json
 M specgraph/nodes/behaviors/SIGNUP-01.json
"minutes": 5.2
"cost_usd": 0.66
== build-U3 1092
6
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs; git log --oneline | head; git status --short; ls -R shiftbook tests specgraph /work/handoff; cat C
cat tests/{conftest,helpers,test_people,test_promotion,test_s
... [3285 more characters]
````
</details>

The tests caught all eight planted faults. Now I'm checking the spec's test assertions against the tests and confirming the remaining doubts.


**22. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/1/w; python3 -I - <<'E'
import json,glob
n=0
for f in glob.glob('specgraph/nodes/*/*.json'):
    for v in json.load(open(f)).get('verification',[]): n+=len(v['asserts'])
print(n)
E
cd tests; cat test_calendar.py; sed -n 100,215p test_people.py; cat test_hours.py test_digest.py; sed -n 100,200p test_shifts.py
````
<details><summary>result, 18395 chars</summary>

````
152
import base64
from datetime import UTC, datetime, timedelta

from fastapi.testclient import TestClient
from helpers import add_person, assert_error, drop_out, plan_shift, sign_up
from icalendar import Calendar

from shiftbook.main import app

NOW = datetime(2026, 4, 1, 8, 30, tzinfo=UTC)


def address(client, headers):
    response = client.get("/me/calendar", headers=headers)
    assert response.status_code == 200, response.text
    assert list(response.json()) == ["url"]
    return response.json()["url"]


def secret_of(url):
    assert url.startswith("/calendar/") and url.endswith(".ics")
    return url.removeprefix("/calendar/").removesuffix(".ics")


def test_calendar_url(client, admin, people):
    (ann, as_ann), (_, as_ben), _, _ = people
    url = address(client, as_ann)
    assert address(client, as_ann) == url
    urls = [url, address(client, as_ben), address(client, admin)]
    assert len(set(urls)) == 3

    secret = secret_of(url)
    # token_urlsafe(32): 32 random bytes.
    assert len(base64.urlsafe_b64decode(secret + "=")) == 32
    token = as_ann["Authorization"].removeprefix("Bearer ")
    assert secret != token
    assert ann not in secret


def test_calendar_secret_is_not_derived_from_the_person(tmp_path, monkeypatch, admin):
    """The same person id gets another secret on another database."""
    monkeypatch.setenv("SHIFTBOOK_TOKEN", admin["Authorization"].removeprefix("Bearer "))
    urls = []
    for name in ("one.db", "two.db"):
        monkeypatch.setenv("SHIFTBOOK_DB", str(tmp_path / name))
        with TestClient(app) as client:
            urls.append(address(client, admin))
    assert urls[0] != urls[1]


def events(client, url):
    response = client.get(url)
    assert response.status_code == 200, response.text
    assert response.headers["content-type"] == "text/calendar; charset=utf-8"
    calendar = Calendar.from_ical(response.content)
    assert str(calendar["VERSION"]) == "2.0"
    assert str(calendar["PRODID"])
    found = {}
    for event in calendar.walk("VEVENT"):
        assert event["DTSTAMP"].dt.utcoffset() == timedelta(0)
        start, end = event["DTSTART"].dt, event["DTEND"].dt
        assert start.utcoffset() == end.utcoffset() == timedelta(0)
        found[str(event["UID"])] = (str(event["SUMMARY"]), start, end)
    assert len(found) == len(calendar.walk("VEVENT"))
    return found


def at(day, hour):
    return datetime(2026, 5, day, hour, tzinfo=UTC)


def test_feed(client, admin, people, set_now):
 
... [15895 more characters]
````
</details>

**23. Bash** 
````
cd $XWORK/ws/r2/api-scratch/all/1/w/tests; cat test_signup.py test_swaps.py test_promotion.py; sed -n 1,99p test_people.py; sed -n 1,99p test_shifts.py
````
<details><summary>result, 2354 chars</summary>

````
<persisted-output>
Output too large (34.7KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-scratch-all-1/cd4ae389-bb6b-4670-a441-e905756bdded/tool-results/bjkmt9keu.txt

Preview (first 2KB):
from datetime import UTC, datetime, timedelta

import pytest
from helpers import (
    add_person,
    assert_error,
    counts,
    drop_out,
    on_shift,
    plan_shift,
    sign_up,
)

START = datetime(2026, 5, 1, 10, 0, tzinfo=UTC)
SECOND = timedelta(seconds=1)
DAY = timedelta(hours=24)


@pytest.fixture(autouse=True)
def long_before(set_now):
    set_now(START - timedelta(days=30))


def test_take_a_place(client, admin, people):
    (ann, as_ann), (ben, as_ben), _, _ = people
    shift = plan_shift(client, admin, places=2)

    response = sign_up(client, as_ann, shift)
    assert response.status_code == 201, response.text
    body = response.json()
    assert body.pop("id")
    assert body == {"shift_id": shift, "person_id": ann, "status": "confirmed"}
    assert counts(client, as_ann, shift) == (1, 0)

    # An empty object is as good as no body; coordinators sign up like anyone.
    response = client.post(f"/shifts/{shift}/signup", headers=admin, json={})
    assert response.json()["person_id"] == "first-coordinator"
    assert_error(sign_up(client, as_ann, "abc"), 404, "not_found")


def test_nobody_signs_up_someone_else(client, admin, people):
    (ann, _), _, _, _ = people
    shift = plan_shift(client, admin)
    for body in ({"person_id": ann}, []):
        response = client.post(f"/shifts/{shift}/signup", headers=admin, json=body)
        assert_error(response, 422, "invalid")
    assert counts(client, admin, shift) == (0, 0)


def test_join_waiting_list(client, admin, people):
    shift = plan_shift(client, admin)
    answers = [sign_up(client, headers, shift) for _, headers in people]
    assert [a.status_code for a in answers] == [201] * 4
    for (person, _), answer, position in zip(people[1:], answers[1:], (1, 2, 3), strict=True):
        body = answer.json()
        assert body.pop("id")
        assert body == {
            "shift_id": shift,
            "person_id": person,
            "status": "waiting",
            "position": position,
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/api-scratch/all/1
````
</details>

**24. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-scratch-all-1/cd4ae389-bb6b-4670-a441-e905756bdded/tool-results/bjkmt9keu.txt"
}
````
<details><summary>result, 39003 chars</summary>

````
1	from datetime import UTC, datetime, timedelta
2	
3	import pytest
4	from helpers import (
5	    add_person,
6	    assert_error,
7	    counts,
8	    drop_out,
9	    on_shift,
10	    plan_shift,
11	    sign_up,
12	)
13	
14	START = datetime(2026, 5, 1, 10, 0, tzinfo=UTC)
15	SECOND = timedelta(seconds=1)
16	DAY = timedelta(hours=24)
17	
18	
19	@pytest.fixture(autouse=True)
20	def long_before(set_now):
21	    set_now(START - timedelta(days=30))
22	
23	
24	def test_take_a_place(client, admin, people):
25	    (ann, as_ann), (ben, as_ben), _, _ = people
26	    shift = plan_shift(client, admin, places=2)
27	
28	    response = sign_up(client, as_ann, shift)
29	    assert response.status_code == 201, response.text
30	    body = response.json()
31	    assert body.pop("id")
32	    assert body == {"shift_id": shift, "person_id": ann, "status": "confirmed"}
33	    assert counts(client, as_ann, shift) == (1, 0)
34	
35	    # An empty object is as good as no body; coordinators sign up like anyone.
36	    response = client.post(f"/shifts/{shift}/signup", headers=admin, json={})
37	    assert response.json()["person_id"] == "first-coordinator"
38	    assert_error(sign_up(client, as_ann, "abc"), 404, "not_found")
39	
40	
41	def test_nobody_signs_up_someone_else(client, admin, people):
42	    (ann, _), _, _, _ = people
43	    shift = plan_shift(client, admin)
44	    for body in ({"person_id": ann}, []):
45	        response = client.post(f"/shifts/{shift}/signup", headers=admin, json=body)
46	        assert_error(response, 422, "invalid")
47	    assert counts(client, admin, shift) == (0, 0)
48	
49	
50	def test_join_waiting_list(client, admin, people):
51	    shift = plan_shift(client, admin)
52	    answers = [sign_up(client, headers, shift) for _, headers in people]
53	    assert [a.status_code for a in answers] == [201] * 4
54	    for (person, _), answer, position in zip(people[1:], answers[1:], (1, 2, 3), strict=True):
55	        body = answer.json()
56	        assert body.pop("id")
57	        assert body == {
58	            "shift_id": shift,
59	            "person_id": person,
60	            "status": "waiting",
61	            "position": position,
62	        }
63	    assert counts(client, admin, shift) == (1, 3)
64	
65	
66	def test_refused_signups(client, admin, people, set_now):
67	    (_, as_ann), (_, as_ben), (_, as_cat), _ = people
68	    shift = plan_shift(client, admin)
69	    overlapping = plan_shift(client, admin, "2026-05-01T11:59Z", "2026-05-01T13:00Z", places=5)
... [36503 more characters]
````
</details>

**25. Bash** 
````
cat > /tmp/claude-0/s/075865784624/scratchpad/ev/w.py <<'E'
import json
R=[("R1","Env token maps to stored first-coordinator, personal tokens token_urlsafe(32) stored as SHA-256 only, 401 shape (auth.py). test_R1_tokens passes."),
("R2","casefold email_key UNIQUE, coordinator-only add/list. test_R2_people, test_R2_list pass."),
("R3","deactivate deletes future signups and promotes in one transaction; token answers 401. test_R3_deactivate passes."),
("R4","Limits, from inclusive/to exclusive, taken/waiting counts. test_R4_shifts passes."),
("R5","too_few_places check, promotion after PATCH. test_R5_change passes."),
("R6","started/already_signed_up/overlap, strict-inequality overlap. test_R6_sign_up, _started, _no_double_booking_under_load pass."),
("R7","Confirmed by order of getting the place, waiting by joining order. test_R7_people passes."),
("R8","Volunteer's confirmed place locked from start-24h; coordinator removes any time. test_R8_drop_out passes."),
("R9","promotion.promote in queue order, passes over overlapping people, never into started shifts (recorded). test_R9_moves_up passes."),
("R10","Propose/list/accept/decline; void by signup-record ids; overlap and started rechecked at accept. All five test_R10_* pass."),
("R11","Finished shifts by start month; own or all. test_R11_hours passes."),
("R12","Random 32-byte secret, confirmed shifts only, deactivated 404. HEAD on the feed answers 404 (probed), not asked for by the request. test_R12_calendar passes."),
("R13","Exact line format, 7 days, singular/plural, locale-independent names. test_R13_digest passes."),
("R14","One handler module for 404/405/422/400/500; probed broken JSON, bad UTF-8, deep nesting, wrong content type, huge id: all in the shape. 500 uses the added code 'internal'. test_R14_errors passes."),
("R15","Variables read in lifespan, CREATE TABLE IF NOT EXISTS. test_R15_restart passes.")]
d={}
d["requirements"]=[{"id":i,"result":"met","evidence":e} for i,e in R]
d["vague"]=[{"id":"V1","handling":"recorded","where":"PEOPLE-04 metadata.rationale: GET /me plus plain error messages, no onboarding"},
{"id":"V2","handling":"recorded","where":"HOURS-01 metadata.rationale and HOURS feature description: hours ordering, no reliability score"},
{"id":"C1","handling":"recorded","where":"SIGNUP-04 constraints and metadata.rationale: the 24 h lock wins for a volunteer's confirmed place; waiting spots never locked"}]
F=[("F1","tests/test_signup.py::test_refused_signups, ::test_back_to_back_and_waiting_do_not_block (< made <=)"),
("F2","tests/test_promotion.py::test_the_first_eligible_person_is_promoted and 4 others (queue ORDER BY seq DESC)"),
("F3","tests/test_promotion.py::test_a_passed_over_person_keeps_position_and_is_promoted_later and others (overlap check removed in promote)"),
("F4","tests/test_signup.py::test_drop_out (LOCKED = 22 h 59 min)"),
("F5","tests/test_people.py::test_add_person, ::test_add_person_compares_emails_by_casefold and others (no casefold)"),
("F6","tests/t
... [10940 more characters]
````
<details><summary>result, 205 chars</summary>

````
ok
!! .claude/
!! .pytest_cache/
!! .ruff_cache/
4ed2c12 Add monthly hours, calendar feed, digest and own overview
Shell cwd was reset to $XWORK/runs/r2/api-scratch/all/1
````
</details>

I wrote the evaluation to `$XWORK/runs/r2/api-scratch/all/1/eval.json`; `git status` in the checkout is as clean as at the start.

1. **Product:** all 15 requirements are met, all 22 hidden tests and 76 project tests pass, and both vague wishes and the drop-out contradiction are recorded in the graph; the defects I found are minor (`/docs/oauth2-redirect` is public, the calendar feed rejects `HEAD`, email length is unlimited).
2. **Tests:** all 8 planted faults were caught, and 151 of 152 asserts are covered; the exception is the waiting position in `/me`, which can be counted wrongly with every test still passing.
3. **Graph:** several statements are false or outdated, including `DEC-SHAPES` claiming every id is a uuid and every body is JSON, and leftover build-order notes; the audit skill found the real code bug and the notes but passed `DEC-SHAPES`.
4. **ursus:** the main gap is that `check` and `lint` stay clean when a verification command names a test or file that doesn't exist; the implement skill also gives `sync --code` syntax that fails.
5. **Briefs:** they were largely sufficient but repeat the rule list under every node, and one obligation for later work (`SHIFTS-02` counts) did not reach the unit that had to meet it, without harm.
