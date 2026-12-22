# 2 / build-U4


**1. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md && git log --oneline && git status && ls -R . | grep -v '\.venv' | head -60 && cat /work/handoff/worklog.md; ls /opt/ursus/docs
````
<details><summary>result, 4729 chars</summary>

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
... [2229 more characters]
````
</details>

**2. Bash** 
````
cat shiftbook/*.py; cat pyproject.toml; cat .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (41.2KB). Full output saved to: /root/.claude/projects/-work-shiftbook/0af44802-ad88-4a44-8362-8d3ec3b8b207/tool-results/b0iepqeow.txt

Preview (first 2KB):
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
        "unauthorized", "Send a valid token as 'Authorization: Bearer <token>'."
    )


def coordinator(user: Annotated[User, Depends(current_user)]) -> User:
    if user.role != "coordinator":
        raise ApiError(
            "forbidden", "Only a coordinator can do this; ask one to do it for you."
        )
    return user


def person(user: Annotated[User, Depends(current_user)]) -> str:
    """The id of the person signed in, for what needs one's own person."""
    if user.person_id is None:
        raise ApiError(
            "forbidden",
            "The SHIFTBOOK_TOKEN is not a person; add yourself with POST /people"
            " and use that token.",
        )
    return user.person_id
...
</persisted-output>
````
</details>

**3. Bash** 
````
ls tests && cat tests/conftest.py tests/test_dec_errors.py tests/test_dec_newcomers.py tests/test_dec_clock.py tests/test_dec_auth.py; ursus check --strict; cat specgraph/nodes/behaviors/{HOURS,CALENDAR,DIGEST}*.json specgraph/nodes/behaviors/SWAPS-ACCEPT.json; cat specgraph/graph.json | head -80
````
<details><summary>result, 20699 chars</summary>

````
conftest.py
helpers.py
test_dec_api.py
test_dec_auth.py
test_dec_clock.py
test_dec_dropout.py
test_dec_errors.py
test_dec_newcomers.py
test_dec_store.py
test_dom_person.py
test_dom_shift.py
test_dom_signup.py
test_dom_swap.py
test_fnd_app.py
test_people_add.py
test_people_deact.py
test_people_list.py
test_pol_promote.py
test_shifts_change.py
test_shifts_list.py
test_shifts_plan.py
test_signup_drop.py
test_signup_remove.py
test_signup_take.py
test_signup_who.py
test_swaps_accept.py
test_swaps_decline.py
test_swaps_inbox.py
test_swaps_propose.py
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
            "title": "Soup kitc
... [18199 more characters]
````
</details>

**4. Bash** 
````
cat shiftbook/{db,errors,main,wire}.py
````
<details><summary>result, 9241 chars</summary>

````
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
    # seq gives the order of proposing. A proposal is void once one of the two
    # signups it was made for is gone.
    """
    CREATE TABLE IF NOT EXISTS swaps (
        seq INTEGER PRIMARY KEY AUTOINCREMENT,
        id TEXT NOT NULL UNIQUE,
        proposer_id TEXT NOT NULL,
        shift_id TEXT NOT NULL,
        person_id TEXT NOT NULL,
        their_shift_id TEXT NOT NULL,
        signup_id INTEGER NOT NULL,
        their_signup_id INTEGER NOT NULL,
        status TEXT NOT NULL CHECK (status IN ('open', 'accepted', 'declined'))
    )
    """,
)


def connect(path: str) -> sqlite3.Connection:
    # isolation_level=None: transactions are only the ones opened explicitly.
    connection = sqlite3.connect(
        path, timeout=BUSY_TIMEOUT_SECONDS, isolation_level=None
    )
    connection.row_factory = sqlite3.Row
    return connection


@contextmanager
def read(path: str) -> Iterator[sqlite3.Connection]:
    connection = connect(path)
    try:
        yield connection
    finally:
        connection.close()


@contextmanager
def write(path: str) -> Iterator[sqlite3.Connection]:
    """One transaction holding the write lock; any exception rolls it back."""
    with read(path) as conn
... [6741 more characters]
````
</details>

**5. Bash** 
````
cat shiftbook/{people,shifts,signups,clock}.py
````
<details><summary>result, 18297 chars</summary>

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
       
... [15797 more characters]
````
</details>

**6. Bash** 
````
cat tests/helpers.py tests/test_signup_take.py | head -80; sed -n 1,80p shiftbook/swaps.py; cat specgraph/nodes/decisions/DEC-RELIABLE.json; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/minimalism.md
````
<details><summary>result, 20832 chars</summary>

````
def assert_error(response, status, code):
    """The response is an error in the one common shape."""
    assert response.status_code == status, response.text
    body = response.json()
    assert set(body) == {"error"}
    assert set(body["error"]) == {"code", "message"}
    assert body["error"]["code"] == code
    assert body["error"]["message"]


def shift_body(**changes):
    return {
        "title": "Soup kitchen",
        "starts_at": "2026-02-01T10:00:00Z",
        "ends_at": "2026-02-01T12:00:00Z",
        "places": 3,
    } | changes


def person_body(**changes):
    return {"name": "Ada", "email": "ada@example.org", "role": "volunteer"} | changes
import sqlite3
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta

import pytest
from helpers import assert_error

from shiftbook import signups


def signup(client, shift_id, person):
    return client.post(f"/shifts/{shift_id}/signup", headers=person[1])


def test_free_place(client, make_person, plan, fake_clock):
    shift, ada = plan(), make_person()
    response = signup(client, shift, ada)
    assert response.status_code == 201
    body = response.json()
    assert body.pop("id")
    assert body == {
        "shift_id": shift,
        "person_id": ada[0]["id"],
        "status": "confirmed",
    }


def test_full_shift_queues(client, make_person, plan, join, fake_clock):
    shift = plan()
    join(shift, make_person())
    for position in [1, 2]:
        entry = join(shift, make_person())
        assert (entry["status"], entry["position"]) == ("waiting", position)


@pytest.mark.parametrize("others", [0, 1])
def test_already_signed_up(client, make_person, plan, join, fake_clock, others):
    shift, ada = plan(), make_person()
    for _ in range(others):
        join(shift, make_person())
    join(shift, ada)  # confirmed without others, waiting otherwise
    assert_error(signup(client, shift, ada), 409, "already_signed_up")
    fake_clock.set(fake_clock.time + timedelta(days=30))
    # already_signed_up comes before started (and overlap)
    assert_error(signup(client, shift, ada), 409, "already_signed_up")


def test_started(client, make_person, plan, fake_clock):
    shift = plan(start=1)
    fake_clock.set(fake_clock.time + timedelta(hours=1) - timedelta(seconds=1))
    assert signup(client, shift, make_person()).status_code == 201
    fake_clock.set(fake_clock.time + timedelta(seconds=1))
    assert_error(signup(client, shift, make_person()), 409, "s
... [18332 more characters]
````
</details>

**7. Bash** 
````
cat pyproject.toml; ls; cat README* 2>/dev/null; which localedef locale; locale -a; ls /usr/share/i18n/locales | head; uv pip list 2>/dev/null | grep -iE 'uvicorn|ruff|mypy|pyright'; cat specgraph/nodes/features/{CALENDAR,HOURS}.json
````
<details><summary>result, 1092 chars</summary>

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
pyproject.toml
shiftbook
specgraph
tests
uv.lock
/usr/bin/localedef
/usr/bin/locale
C
C.utf8
POSIX
C
POSIX
aa_DJ
aa_ER
aa_ET
ab_GE
af_ZA
agr_PE
ak_GH
am_ET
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
````
</details>

**8. Bash** 
````
cat > shiftbook/hours.py <<'EOF'
"""The monthly report of worked hours."""

from datetime import timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Request
from pydantic import AfterValidator, BaseModel

from shiftbook import auth, clock, db
from shiftbook.wire import format_time, parse_time

router = APIRouter()


def _month(value: str) -> str:
    year, dash, month = value[:4], value[4:5], value[5:]
    digits = year + month
    if not (
        len(value) == 7
        and dash == "-"
        and digits.isascii()
        and digits.isdigit()
        and 1 <= int(month) <= 12
    ):
        raise ValueError("expected a month like 2026-01")
    return value


class Hours(BaseModel):
    person_id: str
    name: str
    hours: float


def _hours(worked: timedelta) -> float:
    """Rounded to two decimals, halves up; in integers, as floats cannot hold halves."""
    hundredths = (int(worked.total_seconds()) * 100 + 1800) // 3600
    return hundredths / 100


@router.get(
    "/hours",
    summary="Report the hours worked in a month: everyone's to coordinators, else your own.",
)
def worked_hours(
    month: Annotated[
        str,
        AfterValidator(_month),
        Query(description="The month (UTC) in which the shifts started, as YYYY-MM."),
    ],
    request: Request,
    user: Annotated[auth.User, Depends(auth.current_user)],
) -> list[Hours]:
    everyone = user.role == "coordinator"
    with db.read(request.app.state.db_path) as connection:
        # One row per worked shift, and one with NULL times for who has none.
        rows = connection.execute(
            "SELECT people.id, people.name, people.active,"
            " shifts.starts_at, shifts.ends_at FROM people"
            " LEFT JOIN signups ON signups.person_id = people.id"
            " AND signups.status = 'confirmed'"
            " LEFT JOIN shifts ON shifts.id = signups.shift_id"
            " AND substr(shifts.starts_at, 1, 7) = :month AND shifts.ends_at <= :now"
            " WHERE :everyone OR people.id = :own",
            {
                "month": month,
                "now": format_time(clock.now()),
                "everyone": everyone,
                "own": user.person_id,
            },
        ).fetchall()
    people = {row["id"]: row for row in rows}
    worked = dict.fromkeys(people, timedelta())
    for row in rows:
        if row["starts_at"] is not None:
            worked[row["id"]] += parse_time(row["ends_at"]) - parse_time(
                row["starts_at"]
            )
    report = [
        Hours(person_id=key, name=row["name"], hours=_hours(worked[key]))
        for key, row in people.items()
    ]
    if everyone:
        report = [e for e in report if people[e.person_id]["active"] or e.hours > 0]
    report.sort(key=lambda e: (-e.hours, e.name.casefold(), e.person_id))
    return report
EOF
cat > shiftbook/feed.py <<'EOF'
"""The personal iCalendar (RFC 5545) feed and its secret address."""

import secrets
import 
... [24646 more characters]
````
<details><summary>result (error), 6375 chars</summary>

````
Exit code 1
                    ]
E                   KeyError: 'application/json'

tests/test_dec_newcomers.py:23: KeyError
___________________________ test_deactivated_people ____________________________

client = <starlette.testclient.TestClient object at 0x7fdf0585a360>
coordinator = {'Authorization': 'Bearer first-coordinator-token'}
make_person = <function make_person.<locals>.make at 0x7fdf0475b420>
shift = <function shift.<locals>.shift at 0x7fdf04759d00>
join = <function join.<locals>.join at 0x7fdf04758fe0>
report = <function report.<locals>.report at 0x7fdf0475b560>

    def test_deactivated_people(client, coordinator, make_person, shift, join, report):
        worked, idle, brief, active = [make_person() for _ in range(4)]
        join(shift(JAN), worked)
        join(shift(JAN + timedelta(days=1), timedelta(seconds=1)), brief)
        one = shift(JAN + timedelta(days=60))  # upcoming at the deactivation
        join(one, idle)
        for person in [worked, idle, brief]:
            client.post(f"/people/{person[0]['id']}/deactivate", headers=coordinator)
>       assert report() == {worked[0]["id"]: 2.0, active[0]["id"]: 0.0}
E       AssertionError: assert {'11eb136f805...c04705b': 0.0} == {'f0cc6393f05...c04705b': 0.0}
E         
E         Omitting 1 identical items, use -vv to show
E         Right contains 1 more item:
E         {'f0cc6393f0544bd3985e5b4933fa67c7': 2.0}
E         Use -v to get more diff

tests/test_hours_month.py:96: AssertionError
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/fastapi/testclient.py:1
  /work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_dec_newcomers.py::test_errors_are_documented_in_the_common_shape
FAILED tests/test_hours_month.py::test_deactivated_people - AssertionError: a...
2 failed, 330 passed, 1 warning in 12.49s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
  /work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `ht
... [3875 more characters]
````
</details>

The first run had 330 passing and 2 failing: the new text routes broke the documented error shape, and one of my tests deactivated people at the wrong fake time. I'm fixing both.


**9. Bash** 
````
python3 - <<'EOF'
def sub(p, a, b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
p='shiftbook/digest.py'
sub(p,'from fastapi import APIRouter, Depends, Request\n','from fastapi import APIRouter, Depends, Request, Response\n')
sub(p,'    response_class=PlainTextResponse,\n','''    # The bare class keeps the documented errors JSON; the answer itself is text.
    response_class=Response,
    responses={200: {"content": {"text/plain": {}}}},
''')
p='shiftbook/feed.py'
sub(p,'    response_class=CalendarResponse,\n','''    # The bare class keeps the documented errors JSON.
    response_class=Response,
    responses={200: {"content": {"text/calendar": {}}}},
''')
p='tests/test_hours_month.py'
sub(p,'''    join(one, idle)
    for person''','''    join(one, idle)
    fake_clock.set(JAN + timedelta(days=30))
    for person''')
sub(p,'shift, join, report):\n    worked','shift, join, report, fake_clock):\n    worked') if False else sub(p,'def test_deactivated_people(client, coordinator, make_person, shift, join, report):','def test_deactivated_people(\n    client, coordinator, make_person, shift, join, report, fake_clock\n):')
p='tests/test_calendar_feed.py'
sub(p,'re.S)','re.DOTALL)')
EOF
uv run pytest -q 2>&1 | tail -5; uvx ruff format . ; uvx ruff check --isolated .; git stash -q -u; uvx ruff check . 2>&1 | tail -3; git stash pop -q; git status --short
uv run python -c "
from fastapi.testclient import TestClient
import os;os.environ.update(SHIFTBOOK_DB='/tmp/x.db',SHIFTBOOK_TOKEN='t')
from shiftbook.main import app
with TestClient(app) as c:
    p=c.get('/openapi.json').json()['paths']
    for k in ['/digest','/calendar/{secret}.ics']: print(p[k]['get']['responses'])
"; rm /tmp/x.db
````
<details><summary>result, 3537 chars</summary>

````
  /work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
332 passed, 1 warning in 12.63s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
2 files reformatted, 46 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
SIM905 [*] Consider using a list literal instead of `str.split`
  --> shiftbook/digest.py:17:17
   |
15 | # Spelled out, because strftime's names follow the locale.
16 | _DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
17 | _MONTHS = tuple("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())
   |                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with list literal
   |
16 | _DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
   - _MONTHS = tuple("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())
17 + _MONTHS = tuple(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
18 |
   |

PLW1510 `subprocess.run` without explicit `check` argument
   --> tests/test_digest_week.py:100:13
    |
 98 |     if shutil.which("localedef") is None:
 99 |         pytest.skip("localedef is not available to build a locale")
100 |     built = subprocess.run(
    |             ^^^^^^^^^^^^^^
101 |         ["localedef", "-i", "de_DE", "-f", "UTF-8", str(tmp_path / "de_DE.UTF-8")],
102 |         capture_output=True,
    |
help: Add explicit `check=False`

DTZ001 `datetime.datetime()` called without a `tzinfo` argument
   --> tests/test_digest_week.py:110:16
    |
108 |     try:
109 |         locale.setlocale(locale.LC_TIME, "de_DE.UTF-8")
110 |         assert datetime(2026, 3, 1).strftime("%a %b") != "Sun Mar"
    |                ^^^^^^^^^^^^^^^^^^^^
111 |         yield
112 |     finally:
    |
help: Pass a `datetime.timezone` object to the `tzinfo` parameter

Found 3 errors.
[*] 1 fixable with the `--fix` option.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 M shiftbook/db.py
 M shiftbook/main.py
?? shiftbo
... [1037 more characters]
````
</details>

The base commit passes `ruff check` cleanly, so I'll clear the three new findings, then record the choices in the graph.


**10. Bash** 
````
python3 - <<'EOF'
import json
def sub(p, a, b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
sub('shiftbook/digest.py','tuple("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())',
 '("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")')
p='tests/test_digest_week.py'
sub(p,'        capture_output=True,\n','        capture_output=True,\n        check=False,\n')
sub(p,'datetime(2026, 3, 1).strftime','datetime(2026, 3, 1, tzinfo=UTC).strftime')

def node(path, constraints=(), asserts=(), statement=None):
    s=open(path).read(); d=json.loads(s)
    if constraints: d.setdefault('constraints',[]).extend(constraints)
    d['verification'][0]['asserts'].extend(asserts)
    if statement: d['statement']=statement(d['statement'])
    open(path,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+("\n" if s.endswith("\n") else ""))
B='specgraph/nodes/behaviors/'
node(B+'HOURS-MONTH.json',
 ["The person's total is rounded once, halves up. 'More than 0' and the order of the list refer to the rounded number."],
 ["the total, not each shift, is rounded, halves up; a deactivated person whose hours round to 0 is not listed"])
node(B+'CALENDAR-URL.json',
 ["The secret is made on the first request and stored unhashed, so that the same url can be answered again."])
node(B+'CALENDAR-FEED.json',
 ["Without a confirmed shift the VCALENDAR has no component; this departs from RFC 5545, which asks for at least one, rather than adding a placeholder."],
 ["without a confirmed shift the answer is a VCALENDAR without components",
  "the application's log records and output do not contain the secret"])
node(B+'DIGEST-WEEK.json',
 ["Ties by title compare titles ignoring case (Unicode casefold)."],
 ["shifts starting together are ordered by title ignoring case, then id"])
node('specgraph/nodes/decisions/DEC-RELIABLE.json',
 statement=lambda s: s.replace("ordered by hours, most first","ordered by the reported (rounded) hours, most first"))
EOF
git diff --stat specgraph; uvx ruff check . 2>&1|tail -1; uvx ruff format --check . | tail -1; uv run pytest -q 2>&1 | tail -1
for i in HOURS-MONTH CALENDAR-URL CALENDAR-FEED DIGEST-WEEK DEC-RELIABLE; do echo "== $i"; ursus affected $i; done; ursus check --strict
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
M = [
 ('hours','+ 1800)','+ 0)','hours_month'),
 ('hours',"AND signups.status = 'confirmed'",'','hours_month'),
 ('hours','AND shifts.ends_at <= :now"','AND shifts.ends_at >= \'\' AND :now = :now"','hours_month'),
 ('hours','shifts.ends_at <= :now','shifts.ends_at < :now','hours_month'),
 ('hours','substr(shifts.starts_at, 1, 7)','substr(shifts.ends_at, 1, 7)','hours_month'),
 ('hours','or e.hours > 0','','hours_month'),
 ('hours','or e.hours > 0','or True','hours_month'),
 ('hours',':everyone OR people.id = :own',':everyone OR people.id = :own OR 1','hours_month'),
 ('hours','1 <= int(month) <= 12','True','hours_month'),
 ('hours','digits.isascii()','True','hou
... [2442 more characters]
````
<details><summary>result, 3578 chars</summary>

````
 specgraph/nodes/behaviors/CALENDAR-FEED.json | 7 +++++--
 specgraph/nodes/behaviors/CALENDAR-URL.json  | 5 ++++-
 specgraph/nodes/behaviors/DIGEST-WEEK.json   | 8 ++++++--
 specgraph/nodes/behaviors/HOURS-MONTH.json   | 8 ++++++--
 specgraph/nodes/decisions/DEC-RELIABLE.json  | 2 +-
 5 files changed, 22 insertions(+), 8 deletions(-)
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file would be reformatted, 47 files already formatted
332 passed, 1 warning in 13.35s
== HOURS-MONTH
== CALENDAR-URL
dependents	CALENDAR-FEED	1	Serve the personal iCalendar feed
== CALENDAR-FEED
== DIGEST-WEEK
== DEC-RELIABLE
constrained	HOURS-MONTH	0	Monthly worked hours
ok: 0 error(s), 0 warning(s)
caught hours '+ 1800)' -> '+ 0)'
caught hours "AND signups.status = 'confirmed'" -> ''
caught hours 'AND shifts.ends_at <= :now"' -> 'AND shifts.ends_at >= \'\' AND :now = :now"'
caught hours 'shifts.ends_at <= :now' -> 'shifts.ends_at < :now'
caught hours 'substr(shifts.starts_at, 1, 7)' -> 'substr(shifts.ends_at, 1, 7)'
caught hours 'or e.hours > 0' -> ''
caught hours 'or e.hours > 0' -> 'or True'
caught hours ':everyone OR people.id = :own' -> ':everyone OR people.id = :own OR 1'
caught hours '1 <= int(month) <= 12' -> 'True'
caught hours 'digits.isascii()' -> 'True'
caught hours '-e.hours,' -> 'e.hours,'
caught hours 'e.name.casefold()' -> 'e.name'
caught hours ', e.person_id))' -> ', ))'
caught feed 'url=f"/calendar' -> 'url=f"http://x/calendar'
caught feed 'secret = row["secret"]' -> 'secret = secrets.token_urlsafe(32)'
caught feed 'token_urlsafe(32)\n' -> 'token_urlsafe(8)\n'
caught feed 'secret = secrets.token_urlsafe(32)\n' -> 'secret = person_id * 2\n'
caught feed '_LINE = 75' -> '_LINE = 76'
caught feed 'width = len(char.encode())' -> 'width = 1'
caught feed 'part, size = " ", 1' -> 'part, size = " ", 0'
caught feed '"\\r\\n".join(parts)' -> '"\\n".join(parts)'
caught feed '.replace(";", "\\\\;")' -> ''
caught feed '.replace(",", "\\\\,")' -> ''
caught feed 'value.replace("\\\\", "\\\\\\\\")' -> 'value'
caught feed "UID:{shift['id']}" -> "UID:{now}{shift['id']}"
caught feed " AND signups.status = 'confirmed'" -> ''
caught feed ' AND people.active = 1' -> ''
caught feed '    with db.read(request.app.state.db_path) as connection:\n        connection' -> '    __import__("logging").warning(secret)\n    with db.read(request.app.state.db_path) as connection:\n        conn
... [1078 more characters]
````
</details>

One mutation survived: if waiting entries were counted as taken places in the digest, no test would notice. I'm adding that case, then committing.


**11. Bash** 
````
python3 - <<'EOF'
def sub(p, a, b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
p='tests/test_digest_week.py'
sub(p,'def test_one_place_and_no_waiting_entries_counted','def test_one_place')
sub(p,'def test_empty(digest):','''def test_waiting_entries_take_no_place(client, add, make_person, join, digest):
    start = NOW + timedelta(days=2)
    other = add(start, "Other", places=1)
    shift = add(start)
    first, second, ada = make_person(), make_person(), make_person()
    join(shift, first)
    join(shift, second)
    join(shift, ada)  # waits
    join(other, ada)  # so ada cannot be promoted into the place freed next
    client.delete(f"/shifts/{shift}/signup", headers=first[1])
    assert digest() == "Wed 07 Jan 09:00 Soup kitchen: 1 place free\\n"


def test_empty(digest):''')
EOF
uvx ruff format . >/dev/null 2>&1; uvx ruff check . 2>&1|tail -1; uvx ruff format --check . 2>&1| tail -1; uv run pytest -q -rs 2>&1 | tail -2
python3 /tmp/mut.py 2>&1 | grep -E "digest|SURV"; uv run pytest -q tests/test_digest_week.py 2>&1|tail -1; ursus check --strict
# new tests against the base source
git stash push -q -- shiftbook/db.py shiftbook/main.py && uv run pytest -q tests/test_{hours_month,dec_reliable,calendar_url,calendar_feed,digest_week}.py 2>&1 | tail -3; git stash pop -q; git status --short
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log, U4

- CALENDAR-FEED: "200 VCALENDAR with one VEVENT per confirmed shift, and no other" vs RFC 5545, which requires at least one component. Wanted: what to answer with no shifts. Source: own assumption. Emit an empty VCALENDAR; recorded as constraint. Minor.
- CALENDAR-FEED constraint "secret is not logged by the application": unclear whether the server's access log counts (the project ships no server, but e.g. uvicorn logs request paths). Source: own assumption (it does not). No log filter added; a deployment must disable or redact access logs. Minor.
- HOURS-MONTH: did not say how halves round, whether the total or each shift is rounded, or whether "more than 0" and the ordering (DEC-RELIABLE) use raw or rounded hours. Source: own assumption; recorded on HOURS-MONTH and DEC-RELIABLE. Minor.
- DIGEST-WEEK "ties by title": case rule not stated. Source: code convention (names are sorted by casefold); recorded as constraint. Minor.
- DEC-ERRORS / existing test_dec_newcomers: not a spec gap, but FastAPI documents the shared 422 body under the route's response_class media type, so text routes broke the documented error shape. Source: code (failing test). Used `response_class=Response` with an explicit 200 content type. Minor.
EOF
git add -A && git commit -qF - <<'EOF'
Add monthly hours, the calendar feed and the hallway digest

GET /hours, GET /me/calendar, the feed at /calendar/{secret}.ics and
GET /digest. Calendar secrets live in a new table, created on startup.

Open decisions:
- Hours: the total is rounded once, halves up (alternative: per shift or h
... [718 more characters]
````
<details><summary>result, 1639 chars</summary>

````
All checks passed!
48 files already formatted
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
333 passed, 1 warning in 13.52s
caught digest 'now < parse_time' -> 'now <= parse_time'
caught digest '< now + AHEAD' -> '<= now + AHEAD'
caught digest 'row["free"] > 0 and' -> ''
caught digest " AND status = 'confirmed'" -> ''
caught digest 'row["title"].casefold()' -> 'row["title"]'
caught digest ', row["id"]))' -> ', ))'
caught digest '"place" if row["free"] == 1 else "places"' -> '"places"'
caught digest '{_DAYS[start.weekday()]} {start.day:02} {_MONTHS[start.month - 1]}' -> '{start:%a %d %b}'
caught digest 'dependencies=[Depends(auth.coordinator)]' -> 'dependencies=[Depends(auth.current_user)]'
9 passed, 1 warning in 1.28s
ok: 0 error(s), 0 warning(s)
FAILED tests/test_digest_week.py::test_english_whatever_the_locale - Assertio...
FAILED tests/test_digest_week.py::test_volunteer_is_403 - AssertionError: {"e...
53 failed, 1 warning in 1.95s
 M shiftbook/db.py
 M shiftbook/main.py
 M specgraph/nodes/behaviors/CALENDAR-FEED.json
 M specgraph/nodes/behaviors/CALENDAR-URL.json
 M specgraph/nodes/behaviors/DIGEST-WEEK.json
 M specgraph/nodes/behaviors/HOURS-MONTH.json
 M specgraph/nodes/decisions/DEC-RELIABLE.json
?? shiftbook/digest.py
?? shiftbook/feed.py
?? shiftbook/hours.py
?? tests/test_calendar_feed.py
?? tests/test_calendar_url.py
?? tests/test_dec_reliable.py
?? tests/test_digest_week.py
?? tests/test_hours_month.py
ok: 0 of 1 change(s) break the spec/code rule
1da32b8 Add monthly hours, the calendar feed and the hallway digest
ced5197 Add swap proposals: propose, list, accept and decline
````
</details>

I built the four U4 features and committed them as one commit (`1da32b8`): monthly hours (`GET /hours`), the calendar address and feed (`GET /me/calendar`, `/calendar/{secret}.ics`) and the hallway digest (`GET /digest`). The new code is in `shiftbook/hours.py`, `feed.py` and `digest.py`, plus one new table, `calendars`, created on startup.

**Check results**
- **Tests:** all 333 pass with none skipped.
- **Against the old code:** the new test files failed (53 failures) with the old `main.py` and `db.py`.
- **Deliberate breakage:** I broke individual lines to confirm the tests notice. One case slipped through at first (waiting entries counted as taken places in the digest); I added a test and it is now caught.
- **Lint and format:** `ruff check` and `ruff format --check` are clean. The repository configures no linter or type checker, so no type check was run.
- **Spec graph:** `ursus check --strict` reports 0 errors and 0 warnings, and `ursus sync --code shiftbook` is ok.

**Nodes changed**
I recorded choices the spec left open in `HOURS-MONTH`, `CALENDAR-URL`, `CALENDAR-FEED`, `DIGEST-WEEK` and `DEC-RELIABLE`, and listed them under `Open decisions` in the commit message so you can overrule them:
- Hours are totalled first, then rounded once, with halves rounding up. Sorting, and whether a deactivated person has "more than 0", use the rounded number.
- The calendar secret is stored unhashed, so the same address can be returned every time.
- Digest ties by title ignore case.

**Where I departed from the spec**
- A feed with no confirmed shifts returns an empty calendar. The calendar standard (RFC 5545) requires at least one entry, and I chose this over adding a fake one.

**Check before deploying**
The application never logs the calendar secret, but a web server's access log (uvicorn's, for example) will record it as part of the request path. I took that to be outside "not logged by the application" and added no filter, so turn access logging off or redact it wherever you deploy.

The work log is in `/work/handoff/worklog.md`.
