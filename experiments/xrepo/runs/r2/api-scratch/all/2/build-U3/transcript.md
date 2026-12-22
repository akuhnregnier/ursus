# 2 / build-U3


**1. Skill** 
````
{
 "skill": "ursus-implement"
}
````
<details><summary>result, 32 chars</summary>

````
Launching skill: ursus-implement
````
</details>

**2. Bash** 
````
cd /work/shiftbook; git log --oneline; git status --short; git ls-files; cat /work/handoff/worklog.md; ls /opt/ursus/docs
````
<details><summary>result, 2911 chars</summary>

````
18b1a38 Add signups, waiting list, shift changes and deactivation
3877ef1 Add scaffolding, platform conventions, people and shift planning
fecc3d4 Add Shiftbook spec graph
3055e52 Initial commit
.gitignore
.python-version
pyproject.toml
shiftbook/__init__.py
shiftbook/auth.py
shiftbook/clock.py
shiftbook/db.py
shiftbook/errors.py
shiftbook/main.py
shiftbook/people.py
shiftbook/shifts.py
shiftbook/signups.py
shiftbook/wire.py
specgraph/graph.json
specgraph/nodes/behaviors/CALENDAR-FEED.json
specgraph/nodes/behaviors/CALENDAR-URL.json
specgraph/nodes/behaviors/DIGEST-WEEK.json
specgraph/nodes/behaviors/HOURS-MONTH.json
specgraph/nodes/behaviors/PEOPLE-ADD.json
specgraph/nodes/behaviors/PEOPLE-DEACT.json
specgraph/nodes/behaviors/PEOPLE-LIST.json
specgraph/nodes/behaviors/SHIFTS-CHANGE.json
specgraph/nodes/behaviors/SHIFTS-LIST.json
specgraph/nodes/behaviors/SHIFTS-PLAN.json
specgraph/nodes/behaviors/SIGNUP-DROP.json
specgraph/nodes/behaviors/SIGNUP-REMOVE.json
specgraph/nodes/behaviors/SIGNUP-TAKE.json
specgraph/nodes/behaviors/SIGNUP-WHO.json
specgraph/nodes/behaviors/SWAPS-ACCEPT.json
specgraph/nodes/behaviors/SWAPS-DECLINE.json
specgraph/nodes/behaviors/SWAPS-INBOX.json
specgraph/nodes/behaviors/SWAPS-PROPOSE.json
specgraph/nodes/decisions/DEC-API.json
specgraph/nodes/decisions/DEC-AUTH.json
specgraph/nodes/decisions/DEC-CLOCK.json
specgraph/nodes/decisions/DEC-DROPOUT.json
specgraph/nodes/decisions/DEC-ERRORS.json
specgraph/nodes/decisions/DEC-NEWCOMERS.json
specgraph/nodes/decisions/DEC-RELIABLE.json
specgraph/nodes/decisions/DEC-STORE.json
specgraph/nodes/domains/DOM-PERSON.json
specgraph/nodes/domains/DOM-SHIFT.json
specgraph/nodes/domains/DOM-SIGNUP.json
specgraph/nodes/domains/DOM-SWAP.json
specgraph/nodes/features/CALENDAR.json
specgraph/nodes/features/DIGEST.json
specgraph/nodes/features/HOURS.json
specgraph/nodes/features/PEOPLE.json
specgraph/nodes/features/SHIFTS.json
specgraph/nodes/features/SIGNUP.json
specgraph/nodes/features/SWAPS.json
specgraph/nodes/foundations/FND-APP.json
specgraph/nodes/layers/PLATFORM.json
specgraph/nodes/policies/POL-PROMOTE.json
tests/conftest.py
tests/helpers.py
tests/test_dec_api.py
tests/test_dec_auth.py
tests/test_dec_clock.py
tests/test_dec_dropout.py
tests/test_dec_errors.py
tests/test_dec_newcomers.py
tests/test_dec_store.py
tests/test_dom_person.py
tests/test_dom_shift.py
tests/test_dom_signup.py
tests/test_fnd_app.py
tests/test_people_add.py
tests/test_people_deact.py
tests/test_people_list.py
tests/test_po
... [411 more characters]
````
</details>

**3. Bash** 
````
cd /work/shiftbook; cat shiftbook/{auth,clock,db,errors,main,signups,shifts,wire,people}.py
````
<details><summary>result, 27333 chars</summary>

````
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
"""The one source of the current time. Call it as `clock.now()` so tests can replace it."""

from datetime import UTC, datetime


def now() -> datetime:
    return datetime.now(UTC)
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
        emai
... [24833 more characters]
````
</details>

**4. Bash** 
````
cd /work/shiftbook; cat tests/conftest.py tests/helpers.py tests/test_signup_take.py tests/test_dec_newcomers.py tests/test_dec_clock.py pyproject.toml .gitignore; cat specgraph/graph.json | head -80; cat specgraph/nodes/behaviors/SWAPS-*.json specgraph/nodes/domains/DOM-SWAP.json; ls -a . .claude
````
<details><summary>result, 18982 chars</summary>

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
... [16482 more characters]
````
</details>

**5. Bash** 
````
cd /work/shiftbook; cat specgraph/nodes/policies/POL-PROMOTE.json specgraph/nodes/behaviors/{SIGNUP-DROP,PEOPLE-DEACT,SHIFTS-CHANGE}.json specgraph/nodes/decisions/{DEC-DROPOUT,DEC-RELIABLE}.json; cat /opt/ursus/docs/workflow.md
````
<details><summary>result, 18013 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-PROMOTE",
  "type": "policy",
  "title": "Free places go to the waiting list at once",
  "statement": "After every change (a drop-out, a removal, a deactivation, raising places, an accepted swap, or any change that ends a waiting person's overlap), no shift that has not started has a free place while its queue holds someone whose confirmed shifts do not overlap it. The first such person in queue order becomes confirmed, in the same request and transaction. Someone with an overlapping confirmed shift is passed over and keeps their place in the queue. Shifts are filled in order of starts_at then id, so a person waiting for two overlapping shifts gets the earlier one. Once a shift has started nobody is promoted, although its queue stays listed. Promotion also happens in the last 24 hours before the start.",
  "severity": "hard",
  "verification": [
    {
      "command": "uv run pytest tests/test_pol_promote.py",
      "asserts": [
        "a drop-out, a coordinator removal, a deactivation and raising places each promote the first waiting person without further action",
        "a waiting person with an overlapping confirmed shift is passed over and keeps their position",
        "when the overlapping confirmed place is given up, the passed-over person is promoted into a still free place",
        "with two free waited shifts that overlap, the earlier one is taken",
        "removing someone from a started shift promotes nobody",
        "promotion happens less than 24 hours before the start",
        "of two overlapping waited shifts with the same start, the one with the smaller id is taken",
        "removing or deactivating someone on a started shift still promotes those whose overlap that ends into other shifts",
        "if the promotion fails, the change that caused it is rolled back"
      ]
    }
  ],
  "metadata": {
    "notes": "Decided by the spec author: the request says a place freed 'for whatever reason' is filled, but nobody can sign up for a started shift, and promoting then would credit hours nobody worked. Also decided: a place left free because everyone waiting was blocked is filled as soon as one of them is no longer blocked."
  },
  "links": {
    "constrains": [
      "SIGNUP",
      "PEOPLE-DEACT",
      "SHIFTS-CHANGE",
      "SWAPS-ACCEPT"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SIGNUP-DROP",
  "type": "behavior"
... [15513 more characters]
````
</details>

**6. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path

p = Path("shiftbook/signups.py")
s = p.read_text()

s = s.replace('''def _overlaps(
    connection: sqlite3.Connection, person_id: str, shift: sqlite3.Row
) -> bool:
    """Whether a confirmed place of the person overlaps the shift."""
    return (
        connection.execute(
            "SELECT 1 FROM signups JOIN shifts ON shifts.id = signups.shift_id"
            " WHERE signups.person_id = ? AND signups.status = 'confirmed'"
            " AND shifts.starts_at < ? AND ? < shifts.ends_at",
            (person_id, shift["ends_at"], shift["starts_at"]),
        ).fetchone()''', '''def overlaps(
    connection: sqlite3.Connection,
    person_id: str,
    shift: sqlite3.Row,
    giving_up: str | None = None,
) -> bool:
    """Whether a confirmed place of the person overlaps the shift.

    A place on the shift with the id `giving_up` does not count.
    """
    return (
        connection.execute(
            "SELECT 1 FROM signups JOIN shifts ON shifts.id = signups.shift_id"
            " WHERE signups.person_id = ? AND signups.status = 'confirmed'"
            " AND shifts.starts_at < ? AND ? < shifts.ends_at AND shifts.id IS NOT ?",
            (person_id, shift["ends_at"], shift["starts_at"], giving_up),
        ).fetchone()''')
s = s.replace("_overlaps(", "overlaps(").replace("_find_signup(", "find_signup(")
s = s.replace('''def release_upcoming(''', '''def exchange(
    connection: sqlite3.Connection, first: sqlite3.Row, second: sqlite3.Row
) -> None:
    """Let the holders of two confirmed places change shifts.

    Both get new signups, so whatever was bound to the old ones lapses.
    """
    moves = [
        (second["shift_id"], first["person_id"]),
        (first["shift_id"], second["person_id"]),
    ]
    connection.execute(
        "DELETE FROM signups WHERE id IN (?, ?)", (first["id"], second["id"])
    )
    for shift_id, person_id in moves:
        # A waiting entry on the received shift gives way to the place.
        connection.execute(
            "DELETE FROM signups WHERE shift_id = ? AND person_id = ?",
            (shift_id, person_id),
        )
        connection.execute(
            "INSERT INTO signups (shift_id, person_id, status, place_order)"
            f" VALUES (?, ?, 'confirmed', {_NEXT_PLACE})",
            (shift_id, person_id),
        )
    # Only now, so that nobody is promoted into the places being exchanged.
    promote(connection)


def require_active(connection: sqlite3.Connection, person_id: str) -> None:
    """The person may have been deactivated while the request waited for the lock."""
    if not connection.execute(
        "SELECT 1 FROM people WHERE id = ? AND active = 1", (person_id,)
    ).fetchone():
        raise ApiError("unauthorized", "This account has been deactivated.")


def release_upcoming(''')
s = s.replace('''        # The person may have been deactivated while this request waited for the lock.
        if not connection.e
... [9638 more characters]
````
<details><summary>result, 578 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
/work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
  from starlette.testclient import TestClient as TestClient  # noqa
500 {"error":{"code":"internal","message":"Something went wrong on the server; try again later."}}
404 {"error":{"code":"not_found","message":"There is no such shift; see GET /shifts."}}
````
</details>

**7. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p = Path("shiftbook/wire.py")
p.write_text(p.read_text() + '''

def _text(value: str) -> str:
    if any(unicodedata.category(char) == "Cs" for char in value):
        raise ValueError("unpaired surrogates are not allowed")
    return value


Id = Annotated[str, AfterValidator(_text)]
"""An id sent in a request body; whether something has it is for the route to say."""
''')
p = Path("shiftbook/swaps.py")
s = p.read_text()
s = s.replace("import RequestBody, format_time", "import Id, RequestBody, format_time")
s = s.replace('''    shift_id: str
    person_id: str
    their_shift_id: str


class Swap''', '''    shift_id: Id
    person_id: Id
    their_shift_id: Id


class Swap''')
p.write_text(s)

p = Path("tests/conftest.py")
p.write_text(p.read_text() + '''

@pytest.fixture
def propose(client):
    """Send POST /swaps for two people as made by make_person; returns the response."""

    def propose(proposer, shift_id, other, their_shift_id):
        body = {
            "shift_id": shift_id,
            "person_id": other[0]["id"],
            "their_shift_id": their_shift_id,
        }
        return client.post("/swaps", json=body, headers=proposer[1])

    return propose


@pytest.fixture
def pair(make_person, plan, join, fake_clock):
    """Two people with a place each: (ada, her shift, bob, his shift)."""
    ada, bob = make_person(), make_person()
    mine, theirs = plan(start=100), plan(start=200)
    join(mine, ada)
    join(theirs, bob)
    return ada, mine, bob, theirs


@pytest.fixture
def proposal(pair, propose):
    """An open proposal from ada to bob of `pair`."""
    response = propose(*pair)
    assert response.status_code == 201, response.text
    return response.json()


@pytest.fixture
def answer(client):
    """Accept or decline a proposal as the person; returns the response."""

    def answer(swap, person, verb="accept"):
        return client.post(f"/swaps/{swap['id']}/{verb}", headers=person[1])

    return answer


@pytest.fixture
def inbox(client):
    """The proposals GET /swaps lists for the person."""

    def inbox(person):
        response = client.get("/swaps", headers=person[1])
        assert response.status_code == 200, response.text
        return response.json()

    return inbox
''')
EOF
cat > tests/test_swaps_propose.py <<'EOF'
from datetime import timedelta

import pytest
from helpers import assert_error


def test_creates_an_open_proposal_and_changes_no_places(pair, propose, roster, inbox):
    ada, mine, bob, theirs = pair
    before = roster(mine), roster(theirs)
    response = propose(*pair)
    assert response.status_code == 201
    body = response.json()
    assert isinstance(body["id"], str) and body["id"]
    assert body == {
        "id": body["id"],
        "proposer_id": ada[0]["id"],
        "shift_id": mine,
        "person_id": bob[0]["id"],
        "their_shift_id": theirs,
        "status": "open",
    }
    assert (roster(mine), roster(theirs)) == be
... [19010 more characters]
````
<details><summary>result, 9403 chars</summary>

````
 specgraph/nodes/behaviors/SWAPS-DECLINE.json | 8 ++++++--
 specgraph/nodes/behaviors/SWAPS-PROPOSE.json | 6 ++++--
 2 files changed, 10 insertions(+), 4 deletions(-)
    def test_a_failure_changes_nothing(
        proposal, pair, roster, answer, inbox, monkeypatch
    ):
        _, mine, bob, theirs = pair
        before = roster(mine), roster(theirs)
    
        def fail(connection):
            raise RuntimeError("boom")
    
        monkeypatch.setattr(signups, "promote", fail)
        with pytest.raises(RuntimeError):
            answer(proposal, bob)
        monkeypatch.undo()
        assert (roster(mine), roster(theirs)) == before
>       assert inbox(bob) == [proposal]
E       AssertionError: assert [] == [{'id': 'dc5f...45619f', ...}]
E         
E         Right contains one more item: {'id': 'dc5f86d5085644beb5ab0de39852fc20', 'proposer_id': 'e4c5430e06ac47f29567fc993b8b5073', 'shift_id': '9c165865be0d428fa75660158ab46ae7', 'person_id': '1866c58601f34b8dbbf5fadb1045619f', ...}
E         Use -v to get more diff

tests/test_swaps_accept.py:199: AssertionError
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/fastapi/testclient.py:1
  /work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_swaps_accept.py::test_a_failure_changes_nothing - Assertion...
1 failed, 279 passed, 1 warning in 11.40s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
RUF059 Unpacked variable `theirs` is never used
  --> tests/test_dom_swap.py:11:21
   |
 9 |     client, coordinator, proposal, pair, make_person, plan, join, propose, answer, inbox, cause
10 | ):
11 |     ada, mine, bob, theirs = pair
   |                     ^^^^^^
12 |     if cause == "drop":
13 |         client.delete(f"/shifts/{mine}/signup", headers=ada[1])
   |
help: Prefix it with an underscore or any other dummy variable pattern

RUF059 Unpacked variable `ada` is never used
  --> tests/test_dom_swap.py:46:5
   |
44 |     pair, make_person, plan, join, propose, answer, inbox
45 | ):
46 | 
... [6903 more characters]
````
</details>

**8. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path("tests/test_swaps_accept.py"); s=p.read_text()
a='''    monkeypatch.setattr(signups, "promote", fail)
    with pytest.raises(RuntimeError):
        answer(proposal, bob)
    monkeypatch.undo()
'''
s=s.replace(a,'''    with monkeypatch.context() as patch:  # not undo(): that drops the fake clock
        patch.setattr(signups, "promote", fail)
        with pytest.raises(RuntimeError):
            answer(proposal, bob)
''')
p.write_text(s)
p=Path("tests/test_swaps_propose.py"); s=p.read_text()
s=s.replace('''    text = "{%s}" % ",".join(
        f'"{key}": "{chr(92) + "ud800" if key == field else value}"'
        for key, value in body.items()
    )
''','''    text = json.dumps(body | {field: "\\ud800"})  # escaped, so it can be sent
''').replace("from datetime import timedelta\n","import json\nfrom datetime import timedelta\n")
p.write_text(s)
EOF
git stash -u -q; echo BASE; uvx ruff check . 2>&1 | tail -3; uvx ruff format --check . 2>&1 | tail -3; git stash pop -q
sed -i 's/    ada, mine, bob, theirs = pair$/__X__/' /dev/null
python3 - <<'EOF'
import re
from pathlib import Path
# blank out unused names in unpacking of `pair`
for p in Path("tests").glob("test_*swap*.py"):
    lines = p.read_text().split("\n")
    for i, line in enumerate(lines):
        m = re.match(r"(\s+)([\w, ]+) = pair$", line)
        if not m: continue
        end = i + 1
        while end < len(lines) and not re.match(r"(def |@)", lines[end]): end += 1
        rest = "\n".join(lines[i+1:end])
        names = [n if re.search(rf"\b{n}\b", rest) else "_" for n in m[2].split(", ")]
        lines[i] = f"{m[1]}{', '.join(names)} = pair"
    p.write_text("\n".join(lines))
EOF
uvx ruff format . ; uvx ruff check .; uvx mypy --python-executable .venv/bin/python shiftbook; uv run pytest -q 2>&1 | tail -3
````
<details><summary>result, 992 chars</summary>

````
BASE
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
34 files already formatted
sed: couldn't edit /dev/null: not a regular file
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
4 files reformatted, 36 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 11 source files

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
280 passed, 1 warning in 10.91s
````
</details>

All 280 tests, lint, format and type checks now pass. Next I'm breaking each rule in the code on purpose to confirm a test catches it.


**9. Bash** 
````
cat > /tmp/mutate.py <<'EOF'
import subprocess
from pathlib import Path
S, G, W, D = "shiftbook/swaps.py", "shiftbook/signups.py", "shiftbook/wire.py", "shiftbook/db.py"
m = [
 ("same shift", S, "new.shift_id == new.their_shift_id", "False"),
 ("oneself", S, "new.person_id == proposer_id:", "False:"),
 ("surrogate", W, '== "Cs" for', '== "zz" for'),
 ("unknown person", S, 'raise ApiError("not_found", "There is no such person.")', "pass"),
 ("mine waiting", S, 'or mine["status"] != "confirmed"', ""),
 ("theirs waiting", S, 'or theirs["status"] != "confirmed"', ""),
 ("started boundary", S, 'shift["starts_at"] <= now or their', 'shift["starts_at"] < now or their'),
 ("started theirs", S, ' or their_shift["starts_at"] <= now:', ':'),
 ("started mine", S, 'if shift["starts_at"] <= now or ', 'if '),
 ("already", S, 'held["status"] == "confirmed":', 'False:'),
 ("waiting counts", S, 'if held is not None and held["status"] == "confirmed":', 'if held is not None:'),
 ("already one side", S, 'for receiver, received, _ in moves:', 'for receiver, received, _ in moves[:1]:'),
 ("overlap one side", S, 'for receiver, received, given in moves:', 'for receiver, received, given in moves[:1]:'),
 ("giving up", S, 'giving_up=given["id"]', 'giving_up=None'),
 ("inbox addressee", S, "swaps.person_id = ? AND", "? IS NOT NULL AND"),
 ("inbox status", S, " AND swaps.status = 'open'", ""),
 ("inbox void", S, "ON mine.id = swaps.signup_id", "ON mine.shift_id = swaps.shift_id AND mine.person_id = swaps.proposer_id"),
 ("inbox started", S, '" AND shift.starts_at > ? AND their_shift.starts_at > ?"', '" AND ? IS NOT NULL AND ? IS NOT NULL"'),
 ("inbox order", S, "ORDER BY swaps.seq", "ORDER BY swaps.seq DESC"),
 ("addressee only", S, 'swap["person_id"] != person_id', "False"),
 ("answered", S, 'swap["status"] != "open"', "False"),
 ("void", S, "mine is None or theirs is None:\n        raise", "False:\n        raise"),
 ("accept check", S, "        _check(\n            connection,\n            swap", "        (\n            connection,\n            swap"),
 ("require active answer", S, "    signups.require_active(connection, person_id)\n", ""),
 ("require active propose", S, "        signups.require_active(connection, proposer_id)\n", ""),
 ("waiting removed", G, '''            "DELETE FROM signups WHERE shift_id = ? AND person_id = ?",''', '''            "SELECT ?, ?",'''),
 ("no promote", G, "    # Only now, so that nobody is promoted into the places being exchanged.\n    promote(connection)\n", ""),
 ("early promote", G, '''"DELETE FROM signups WHERE id IN (?, ?)", (first["id"], second["id"])
    )''', '''"DELETE FROM signups WHERE id IN (?, ?)", (first["id"], second["id"])
    )
    promote(connection)'''),
 ("old place order", G, "f\" VALUES (?, ?, 'confirmed', {_NEXT_PLACE})\"", "f\" VALUES (?, ?, 'confirmed', 0)\""),
 ("not atomic", G, "    # Only now, so that", "    connection.execute('COMMIT'); connection.execute('BEGIN')\n    # Only now, so that"),
]
for name, f, old
... [480 more characters]
````
<details><summary>result, 3703 chars</summary>

````
same shift CAUGHT ['FAILED tests/test_swaps_propose.py::test_same_shift_or_oneself_is_invalid - A...']
oneself CAUGHT ['FAILED tests/test_swaps_propose.py::test_same_shift_or_oneself_is_invalid - A...']
surrogate CAUGHT ['FAILED tests/test_swaps_propose.py::test_unknown_ids_and_ids_that_are_no_text[shift_id]']
unknown person CAUGHT ['FAILED tests/test_swaps_propose.py::test_unknown_ids_and_ids_that_are_no_text[person_id]']
mine waiting CAUGHT ['FAILED tests/test_swaps_propose.py::test_both_need_a_confirmed_place[waiting-mine]']
theirs waiting CAUGHT ['FAILED tests/test_swaps_propose.py::test_both_need_a_confirmed_place[waiting-theirs]']
started boundary CAUGHT ['FAILED tests/test_swaps_accept.py::test_started - AssertionError: {"id":"37e1...']
started theirs CAUGHT ['FAILED tests/test_swaps_propose.py::test_started[theirs] - AssertionError: {"...']
started mine CAUGHT ['FAILED tests/test_swaps_accept.py::test_started - AssertionError: {"id":"4518...']
already CAUGHT ['FAILED tests/test_swaps_accept.py::test_clash_that_arose_since_the_proposal[proposer-double-already_signed_up]']
waiting counts CAUGHT ['FAILED tests/test_swaps_accept.py::test_waiting_entries_on_the_received_shifts_are_removed']
already one side CAUGHT ['FAILED tests/test_swaps_accept.py::test_clash_that_arose_since_the_proposal[addressee-double-already_signed_up]']
overlap one side CAUGHT ['FAILED tests/test_swaps_accept.py::test_clash_that_arose_since_the_proposal[addressee-overlap-overlap]']
giving up CAUGHT ['FAILED tests/test_swaps_propose.py::test_shifts_overlapping_only_each_other_can_be_swapped']
inbox addressee CAUGHT ['FAILED tests/test_swaps_inbox.py::test_only_the_addressee_sees_it - Assertion...']
inbox status CAUGHT ['FAILED tests/test_swaps_decline.py::test_declines_and_changes_no_places - Ass...']
inbox void CAUGHT ['FAILED tests/test_dom_swap.py::test_a_proposal_stays_void_after_the_place_is_taken_again[drop]']
inbox started CAUGHT ['FAILED tests/test_swaps_inbox.py::test_started_proposals_are_not_listed[mine]']
inbox order CAUGHT ['FAILED tests/test_swaps_inbox.py::test_oldest_first - AssertionError: assert ...']
addressee only CAUGHT ['FAILED tests/test_swaps_accept.py::test_only_the_addressee[proposer] - Assert...']
answered CAUGHT ['FAILED tests/test_swaps_accept.py::test_declined_proposals_cannot_be_accepted']
void CAUGHT ['FAILED tests/test_swaps_accept.py::test_void_proposals_cannot_be_accepted[mine]']
accept check CAUGHT ['FAILED tests/test_swaps_accept.py::test_star
... [1203 more characters]
````
</details>

**10. Bash** 
````
python3 - <<'EOF'
import json
from pathlib import Path
def add(path, *asserts):
    p = Path(path); d = json.loads(p.read_text())
    d["verification"][0]["asserts"] += asserts
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
b = "specgraph/nodes/behaviors/"
add(b+"SWAPS-PROPOSE.json", "when several refusals apply, the first in the constrained order is answered")
add(b+"SWAPS-ACCEPT.json",
    "a received place is ordered after those obtained earlier on that shift",
    "a failure during the accept leaves both places and the proposal unchanged",
    "when several refusals apply, the first in the constrained order is answered",
    "a caller deactivated while the request waited for the lock is 401, for proposing, accepting and declining")
add(b+"SWAPS-INBOX.json", "proposals are listed oldest first")
add("specgraph/nodes/domains/DOM-SWAP.json", "a proposal is void after a deactivation removes its place")
EOF
ursus affected DOM-SWAP; ursus affected SWAPS-ACCEPT; ursus affected SWAPS-INBOX; ursus check --strict
uv run pytest -q 2>&1 | tail -1; uvx ruff check . 2>&1 | tail -1; uvx ruff format --check . 2>&1 | tail -1
mkdir -p /work/handoff; cat >> /work/handoff/worklog.md <<'EOF'
# Work log, U3 (swapping shifts)

- **SWAPS-PROPOSE / DEC-API, DEC-ERRORS** (first request bodies that carry ids). Wanted: what an id holding an unpaired surrogate answers. The nodes only say unknown ids are 404; passed to SQLite as is, it gave 500 `internal`. Source: own assumption, following the surrogate rule DEC-API has for names and titles. Did: 422 invalid, added to SWAPS-PROPOSE constraints. Minor.
- **SWAPS-PROPOSE / ACCEPT / DECLINE**. Wanted: what a caller gets who is deactivated while their request waits for the write lock. Not in the graph (SIGNUP-TAKE's node does not say either). Source: code (`signups.sign_up` answers 401). Did: same for the three swap writes. Minor.
EOF
git add -A && git commit -q -F - <<'EOF'
Add swap proposals: propose, list, accept and decline

Accepting replaces both signups with new ones in one transaction, which
voids every other proposal bound to them; promotion runs only afterwards.

Open decisions:
- An id in a swap body holding an unpaired surrogate is 422 invalid; alternative: 404 (SWAPS-PROPOSE).
- An open, non-void proposal for started shifts can still be declined; alternative: 409 started (SWAPS-DECLINE).
EOF
ursus sync --code shiftbook tests; git status --short; git log --stat --oneline -1 | tail -20
````
<details><summary>result, 2208 chars</summary>

````
implementers	SWAPS-ACCEPT	1	Accept a swap
implementers	SWAPS-DECLINE	1	Decline a swap
implementers	SWAPS-INBOX	1	See proposals made to me
implementers	SWAPS-PROPOSE	1	Propose a swap
ok: 0 error(s), 0 warning(s)
280 passed, 1 warning in 9.99s
All checks passed!
40 files already formatted
error: git rev-list --no-merges --reverse tests: usage: git rev-list [<options>] <commit>... [--] [<path>...]

  limiting output:
    --max-count=<n>
    --max-age=<epoch>
    --min-age=<epoch>
    --sparse
    --no-merges
    --min-parents=<n>
    --no-min-parents
    --max-parents=<n>
    --no-max-parents
    --remove-empty
    --all
    --branches
    --tags
    --remotes
    --stdin
    --exclude-hidden=[fetch|receive|uploadpack]
    --quiet
  ordering output:
    --topo-order
    --date-order
    --reverse
  formatting output:
    --parents
    --children
    --objects | --objects-edge
    --disk-usage[=human]
    --unpacked
    --header | --pretty
    --[no-]object-names
    --abbrev=<n> | --no-abbrev
    --abbrev-commit
    --left-right
    --count
  special purpose:
    --bisect
    --bisect-vars
    --bisect-all
ced5197 Add swap proposals: propose, list, accept and decline
 shiftbook/db.py                              |  15 ++
 shiftbook/main.py                            |   3 +-
 shiftbook/signups.py                         |  71 +++++++--
 shiftbook/swaps.py                           | 213 ++++++++++++++++++++++++++
 shiftbook/wire.py                            |  10 ++
 specgraph/nodes/behaviors/SWAPS-ACCEPT.json  |   6 +-
 specgraph/nodes/behaviors/SWAPS-DECLINE.json |   8 +-
 specgraph/nodes/behaviors/SWAPS-INBOX.json   |   3 +-
 specgraph/nodes/behaviors/SWAPS-PROPOSE.json |   7 +-
 specgraph/nodes/domains/DOM-SWAP.json        |   3 +-
 tests/conftest.py                            |  55 +++++++
 tests/test_dom_swap.py                       |  64 ++++++++
 tests/test_swaps_accept.py                   | 216 +++++++++++++++++++++++++++
 tests/test_swaps_decline.py                  |  51 +++++++
 tests/test_swaps_inbox.py                    |  51 +++++++
 tests/test_swaps_propose.py                  | 138 +++++++++++++++++
 16 files changed, 890 insertions(+), 24 deletions(-)
````
</details>

**11. Bash** 
````
ursus sync --help; grep -n -A25 '## sync\|### sync\|`sync`' /opt/ursus/docs/cli.md | head -60; ursus sync --code shiftbook; echo rc=$?
````
<details><summary>result, 2385 chars</summary>

````
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
112:### `sync`
113-
114-```text
115-ursus sync [RANGE] --code PATH... [--staged MSGFILE] [-g PATH]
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
131-```
132-
133-Creates `nodes/<plural of TYPE>/ID.json` and adds its index entry. With `--parent P` it also adds `P contains ID`.
134-
135-The node is validated against the node schema before anything is written. An invalid node writes nothing, exits `2`, and lists the violations.
136-
137-| type | required fields |
ok: 0 of 1 change(s) break the spec/code rule
rc=0
````
</details>

**12. Bash** 
````
ursus sync --code shiftbook --code tests; echo rc=$?
echo "- **ursus sync** (skill step 6, docs cli.md). The docs write \`--code PATH...\`; \`ursus sync --code shiftbook tests\` takes \`tests\` as the git range and fails with git's usage text. Source: \`ursus sync --help\` (the option is repeated per path). Did: \`--code shiftbook --code tests\`. Minor." >> /work/handoff/worklog.md
git status --short
````
<details><summary>result, 50 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
rc=0
````
</details>

Swapping shifts is built and committed as `ced5197`: `POST /swaps`, `GET /swaps`, and accept and decline, mostly in `shiftbook/swaps.py`. There is a new `swaps` table, and accepting replaces both signups in one transaction before any waiting-list promotion runs.

**Checks**

| Check | Result |
|---|---|
| `uv run pytest` | 280 passed, 1 deprecation warning from Starlette's test client |
| `uvx ruff check .` and `uvx ruff format --check .` | clean |
| `uvx mypy` on `shiftbook/` | no issues (run before the last graph-only edits) |
| `ursus check --strict` | 0 errors, 0 warnings |
| `ursus sync --code shiftbook --code tests` | ok |
| Deliberately breaking the code, 31 ways | the swap tests caught every one |

I did not run the skill's other check, putting the old source back under the new tests. The swap routes didn't exist before, so those failures would have shown nothing; breaking each rule covers it.

**Choices for you to overrule** (also listed in the commit message)
- A request body id containing an unpaired surrogate (invalid Unicode) is answered 422 `invalid`. Without this, at least `shift_id` caused a 500. The alternative is 404.
- An open, non-void proposal can still be declined after its shifts have started. I read this from the SWAPS-DECLINE expectation; the alternative is 409 `started`.

One behaviour follows the existing sign-up code rather than the spec: someone deactivated while their swap request waits for the database lock gets 401.

**Graph nodes changed**
- **SWAPS-PROPOSE:** added the surrogate constraint and matching checks.
- **SWAPS-DECLINE:** added the declining-after-start constraint and check.
- **SWAPS-ACCEPT, SWAPS-INBOX, DOM-SWAP:** added check descriptions for behaviour the new tests cover, such as oldest-first order and nothing changing if an accept fails.

I followed the rest of the spec as written. The work log is at `/work/handoff/worklog.md`, with three minor entries.
