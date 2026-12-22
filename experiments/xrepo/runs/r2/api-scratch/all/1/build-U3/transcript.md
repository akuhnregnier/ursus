# 1 / build-U3


**1. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs; git log --oneline | head; git status --short; ls -R shiftbook tests specgraph /work/handoff; cat CLAUDE.md README.md pyproject.toml
````
<details><summary>result (error), 10210 chars</summary>

````
Exit code 1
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
    - Every choice from step 3 that others could notice goes into the node it concerns
... [7710 more characters]
````
</details>

**2. Bash** 
````
cat shiftbook/{__init__,auth,clock,db,errors,fields,main,people,promotion,shifts,signups,times}.py
````
<details><summary>result, 25875 chars</summary>

````
"""Bearer token sign-in and roles, as FastAPI dependencies."""

import hashlib
import secrets
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Annotated

from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from shiftbook import db
from shiftbook.errors import ApiError

FIRST_COORDINATOR_ID = "first-coordinator"

_bearer = HTTPBearer(auto_error=False)


@dataclass(frozen=True)
class Caller:
    id: str
    role: str


def new_token() -> str:
    return secrets.token_urlsafe(32)


def token_digest(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def _unauthorized() -> ApiError:
    return ApiError("unauthorized", "Please sign in with a valid token.")


def signed_in(
    request: Request,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)],
) -> Caller:
    if credentials is None:
        raise _unauthorized()
    token = credentials.credentials
    settings = request.app.state.settings
    # Headers arrive decoded as Latin-1; this gives back the bytes that were sent.
    if secrets.compare_digest(token.encode("latin-1"), settings.token.encode()):
        column, value = "id", FIRST_COORDINATOR_ID
    else:
        column, value = "token_hash", token_digest(token)
    with db.connect(settings.db_path) as connection:
        row = connection.execute(
            f"SELECT id, role FROM people WHERE {column} = ? AND active", (value,)
        ).fetchone()
    if row is None:
        raise _unauthorized()
    return Caller(row["id"], row["role"])


SignedIn = Annotated[Caller, Depends(signed_in)]


def coordinator(caller: SignedIn) -> Caller:
    if caller.role != "coordinator":
        raise ApiError("forbidden", "Only coordinators are allowed to do this.")
    return caller


Coordinator = Annotated[Caller, Depends(coordinator)]


@contextmanager
def transaction_as(request: Request, caller: Caller) -> Iterator[sqlite3.Connection]:
    """The transaction for a request that writes.

    Sign-in happens before the body is validated, so it is checked again here, under
    the write lock: the caller may have been deactivated in between.
    """
    with db.transaction(request.app.state.settings.db_path) as connection:
        active = connection.execute(
            "SELECT 1 FROM people WHERE id = ? AND active", (caller.id,)
        ).fetchone()
        if activ
... [23375 more characters]
````
</details>

**3. Bash** 
````
cat tests/{conftest,helpers,test_people,test_promotion,test_signup}.py; head -80 tests/test_platform.py; cat specgraph/graph.json; cat specgraph/nodes/behaviors/{PEOPLE-03,SWAP-03}.json; cat .gitignore
````
<details><summary>result, 2145 chars</summary>

````
<persisted-output>
Output too large (31.5KB). Full output saved to: /root/.claude/projects/-work-shiftbook/a5d5c8e0-8837-47dd-88fb-10d37dfcf145/tool-results/b58lpfil1.txt

Preview (start and end):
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
[… 29.6KB omitted …]
  "verification": [
    {
      "command": "uv run pytest tests/test_swaps.py::test_accept",
      "asserts": [
        "each now holds the other's shift and taken is unchanged",
        "a void or already answered proposal answers 409 swap_void",
        "a started shift answers 409 started",
        "an overlap or a place already held answers 409, changes nothing and leaves the proposal proposed",
        "anyone but the addressee, coordinators included, gets 403",
        "an unknown id answers 404",
        "a receiver who was waiting for the shift they get loses that waiting spot",
        "other proposals involving a given-away place become void",
        "a free place elsewhere that becomes takeable through the swap is given out"
      ]
    }
  ],
  "constraints": [
    "Checked in this order: not_found, forbidden, swap_void (status not proposed or a referenced signup gone), started, already_signed_up, overlap. The overlap rule is that no confirmed places overlap after the exchange, not counting the one given away.",
    "The exchange deletes both old signup records, and any waiting record either person has in the shift they receive, and creates two new confirmed records; nobody on a waiting list gets in between."
  ],
  "links": {
    "implements": [
      "DOM-SWAP",
      "DOM-SIGNUP"
    ],
    "depends_on": [
      "SWAP-01"
    ]
  }
}
__pycache__/
*.pyc
.venv/
.pytest_cache/
*.db
</persisted-output>
````
</details>

**4. Bash** 
````
cat tests/helpers.py tests/test_people.py
````
<details><summary>result, 5921 chars</summary>

````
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


def plan_shift(client, admin, start="2026-05-01T10:00Z", end="2026-05-01T12:00Z", places=1):
    """The id of a freshly planned shift."""
    response = client.post(
        "/shifts",
        headers=admin,
        json={"title": "Kitchen", "starts_at": start, "ends_at": end, "places": places},
    )
    assert response.status_code == 201, response.text
    return response.json()["id"]


def sign_up(client, headers, shift_id):
    return client.post(f"/shifts/{shift_id}/signup", headers=headers)


def drop_out(client, headers, shift_id):
    return client.delete(f"/shifts/{shift_id}/signup", headers=headers)


def on_shift(client, headers, shift_id):
    """The ids of the confirmed and of the waiting people, in their order."""
    response = client.get(f"/shifts/{shift_id}/people", headers=headers)
    assert response.status_code == 200, response.text
    return tuple([p["person_id"] for p in response.json()[key]] for key in ("confirmed", "waiting"))


def counts(client, headers, shift_id):
    """taken and waiting as GET /shifts shows them."""
    (shift,) = [s for s in client.get("/shifts", headers=headers).json() if s["id"] == shift_id]
    return shift["taken"], shift["waiting"]


def assert_error(response, status, code):
    """The POL-ERRORS shape: exactly a code and a non-empty message."""
    assert response.status_code == status, response.text
    body = response.json()
    assert list(body) == ["error"]
    assert sorted(body["error"]) == ["code", "message"]
    assert body["error"]["code"] == code
    assert body["error"]["message"].strip()
import json
import sqlite3

import pytest
from helpers import assert_error

KIM = {"name": "Kim", "email": "Kim@Example.org", "role": "volunteer"}


def add(client, headers, **changes):
    return client.post("/people", headers=headers, json={**KIM, **changes})


def everyone(client, admin):
    return client.get("/people", headers=admin).json()


BAD_PEOPLE = [
    {"role": "admin"},
    {"role": "Volunteer"},
    {"email": ""},
    {"email": 
... [3421 more characters]
````
</details>

**5. Bash** 
````
cat tests/test_signup.py tests/test_promotion.py
````
<details><summary>result, 14084 chars</summary>

````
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
        }
    assert counts(client, admin, shift) == (1, 3)


def test_refused_signups(client, admin, people, set_now):
    (_, as_ann), (_, as_ben), (_, as_cat), _ = people
    shift = plan_shift(client, admin)
    overlapping = plan_shift(client, admin, "2026-05-01T11:59Z", "2026-05-01T13:00Z", places=5)
    full = plan_shift(client, admin, "2026-05-01T09:00Z", "2026-05-01T10:01Z")
    after = plan_shift(client, admin, "2026-05-01T12:00Z", "2026-05-01T13:00Z")
    before = plan_shift(client, admin,
... [11584 more characters]
````
</details>

**6. Bash** 
````
cat tests/test_platform.py; cat specgraph/graph.json; ursus --help
````
<details><summary>result, 18684 chars</summary>

````
import hashlib
import os
import sqlite3
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from helpers import add_person, assert_error, bearer, counts, on_shift, plan_shift, sign_up

from shiftbook import auth, clock, db, errors
from shiftbook.main import app

ROOT = Path(__file__).resolve().parent.parent
SHIFT = {
    "title": "Kitchen",
    "starts_at": "2026-05-01T10:00Z",
    "ends_at": "2026-05-01T12:00Z",
    "places": 2,
}


def test_app_is_importable():
    env = {k: v for k, v in os.environ.items() if not k.startswith("SHIFTBOOK_")}
    subprocess.run(
        [sys.executable, "-c", "from shiftbook.main import app"], cwd=ROOT, env=env, check=True
    )


def test_variables_are_read_at_startup(tmp_path, monkeypatch):
    # The app was imported at the top of this module, before these are set.
    path = tmp_path / "late.db"
    monkeypatch.setenv("SHIFTBOOK_DB", str(path))
    monkeypatch.setenv("SHIFTBOOK_TOKEN", "set-after-import")
    with TestClient(app) as client:
        assert client.get("/shifts", headers=bearer("set-after-import")).status_code == 200
    assert path.exists()


@pytest.mark.parametrize("name", ["SHIFTBOOK_DB", "SHIFTBOOK_TOKEN"])
@pytest.mark.parametrize("value", [None, ""])
def test_startup_fails_without_a_variable(tmp_path, monkeypatch, name, value):
    monkeypatch.setenv("SHIFTBOOK_DB", str(tmp_path / "x.db"))
    monkeypatch.setenv("SHIFTBOOK_TOKEN", "token")
    if value is None:
        monkeypatch.delenv(name)
    else:
        monkeypatch.setenv(name, value)
    with pytest.raises(RuntimeError, match=f"{name} is missing or empty"), TestClient(app):
        pass


def test_data_survives_a_restart(tmp_path, monkeypatch):
    monkeypatch.setenv("SHIFTBOOK_DB", str(tmp_path / "kept.db"))
    monkeypatch.setenv("SHIFTBOOK_TOKEN", "old-token")
    with TestClient(app) as client:
        person = client.post(
            "/people",
            headers=bearer("old-token"),
            json={"name": "Ada", "email": "ada@example.org", "role": "volunteer"},
        ).json()
        client.post("/shifts", headers=bearer("old-token"), json=SHIFT)

    monkeypatch.setenv("SHIFTBOOK_TOKEN", "new-token")
    with TestClient(app) as client:
        assert_error(client.get("/shifts", headers=bearer("old-token")), 401, "unauthorized")
        people = client.get("/people", headers=bearer("ne
... [16184 more characters]
````
</details>

**7. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

sub("shiftbook/db.py", '''        UNIQUE (shift_id, person_id)
    )
    """,
''', '''        UNIQUE (shift_id, person_id)
    )
    """,
    # The two signup ids are the records that existed when the proposal was made. They
    # are not foreign keys: a proposal whose record is deleted is void, which is
    # therefore never stored.
    """
    CREATE TABLE IF NOT EXISTS swaps (
        seq INTEGER PRIMARY KEY,
        id TEXT NOT NULL UNIQUE,
        from_person_id TEXT NOT NULL REFERENCES people (id),
        shift_id TEXT NOT NULL REFERENCES shifts (id),
        person_id TEXT NOT NULL REFERENCES people (id),
        their_shift_id TEXT NOT NULL REFERENCES shifts (id),
        signup_id TEXT NOT NULL,
        their_signup_id TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'proposed'
            CHECK (status IN ('proposed', 'accepted', 'declined'))
    )
    """,
''')

sub("shiftbook/fields.py", '''import unicodedata

from pydantic import BaseModel, ConfigDict
''', '''import unicodedata
from typing import Annotated

from pydantic import AfterValidator, BaseModel, ConfigDict
''')
sub("shiftbook/fields.py", '''def text(value''', '''class NoFields(Body):
    """The body of a request that takes none: absent or {}."""


def _storable(value: str) -> str:
    # A lone surrogate cannot be bound in SQL. Escaped, it matches nothing, which is
    # what an id that does not exist should do.
    return value.encode(errors="backslashreplace").decode()


# An id sent in a body: any text, looked up and not judged.
Id = Annotated[str, AfterValidator(_storable)]


def text(value''')

sub("shiftbook/shifts.py", '''def public(row''', '''def has_started(shift: sqlite3.Row, now: datetime) -> bool:
    return now >= times.parse(shift["starts_at"])


def public(row''')

sub("shiftbook/signups.py", "from shiftbook.fields import Body\n", "from shiftbook.fields import NoFields\n")
sub("shiftbook/signups.py", '''class NoFields(Body):
    """The body of a request that takes none: absent or {}."""


def _has_started(shift: sqlite3.Row, now: datetime) -> bool:
    return now >= times.parse(shift["starts_at"])


''', '')
sub("shiftbook/signups.py", "_has_started(", "shifts.has_started(", 2)

sub("shiftbook/promotion.py", '''def overlaps_confirmed(connection: sqlite3.Connection, person_id: str, shift: sqlite3.Row) -> bool:
    """Whether the person holds a place in a shift overlapping this one."""
''', '''def overlaps_confirmed(
    connection: sqlite3.Connection,
    person_id: str,
    shift: sqlite3.Row,
    giving_away: str | None = None,
) -> bool:
    """Whether the person holds a place in a shift overlapping this one.

    The place of the signup giving_away, if named, does not count.
    """
''')
sub("shiftbook/promotion.py", '''        " A
... [31512 more characters]
````
<details><summary>result (error), 3250 chars</summary>

````
Exit code 1
admin = {'Authorization': 'Bearer test-admin-token'}
people = [('42afef0d4bcd409494cb2d165a5a5f69', {'Authorization': 'Bearer TR187O36_oHBVbdqOqXw91DHqsBIA3SomJ0U6rB9hgc'}), ('d85f...WW4g'}), ('578ab7506e0d48288da7a6daac0b6210', {'Authorization': 'Bearer DjoXkFbAQEXfmxYD46KHysb8tMIHtDFEgtiJsp-sGKc'})]
pair = ('51f440f36f7245e29b7ab43f9c7cade5', '13e632034e4e4a3b9710859f38c02e4c')

    def test_accept_fills_a_place_that_becomes_takeable(client, admin, people, pair):
        (ann, as_ann), (_, as_ben), (_, as_cat), _ = people
        morning, afternoon = pair
        beside = shift_at(client, admin, "11:00", "13:00")
        sign_up(client, as_cat, beside)
        sign_up(client, as_ann, beside)  # waiting, blocked by the morning shift
        drop_out(client, as_cat, beside)
>       assert on_shift(client, admin, beside) == ([], [ann])
E       AssertionError: assert ([], []) == ([], ['42afef...d165a5a5f69'])
E         
E         At index 1 diff: [] != ['42afef0d4bcd409494cb2d165a5a5f69']
E         Use -v to get more diff

tests/test_swaps.py:302: AssertionError
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/fastapi/testclient.py:1
  /work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_people.py::test_deactivate - AssertionError: assert (['27b1...
FAILED tests/test_swaps.py::test_propose_refuses_a_place_already_held_and_overlaps
FAILED tests/test_swaps.py::test_accept_refusals_change_nothing - AssertionError
FAILED tests/test_swaps.py::test_accept_fills_a_place_that_becomes_takeable
4 failed, 66 passed, 1 warning in 4.41s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
E501 Line too long (101 > 100)
   --> shiftbook/swaps.py:132:101
    |
132 | def _open_proposal(connection: sqlite3.Connection, swap_id: str, caller: auth.Caller) -> sqlite3.Row:
    |                                                                                                     ^
133 |     """The proposal, if the caller may answer it and it is neither 
... [750 more characters]
````
</details>

**8. Bash** 
````
cat > /tmp/edit3.py <<'EOF'
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))
p="tests/test_swaps.py"
s=Path(p).read_text()
a=s.index("    # ann keeps a place overlapping what they would receive")
b=s.index("def test_propose_checks_in_order")
s=s[:a]+'''    drop_out(client, as_ben, close)

    def both_ways(code):
        assert_error(propose(client, as_ann, mine, ben, theirs), 409, code)
        assert_error(propose(client, as_ben, theirs, ann, mine), 409, code)

    # A kept place overlapping what would be received, on the one side or the other.
    anns = shift_at(client, admin, "15:00", "17:00")
    sign_up(client, as_ann, anns)
    both_ways("overlap")
    drop_out(client, as_ann, anns)
    bens = shift_at(client, admin, "09:00", "11:00")
    sign_up(client, as_ben, bens)
    both_ways("overlap")

    # Holding the shift to be received beats overlap, on the one side or the other.
    sign_up(client, as_ann, theirs)
    both_ways("already_signed_up")
    drop_out(client, as_ann, theirs)
    drop_out(client, as_ben, bens)
    sign_up(client, as_ben, mine)
    both_ways("already_signed_up")


'''+s[b:]
Path(p).write_text(s)
sub(p, '''    clash = shift_at(client, admin, "15:00", "17:00")
    sign_up(client, as_ann, mine)''', '''    clash = shift_at(client, admin, "11:00", "13:00")
    sign_up(client, as_ann, mine)''')
sub(p, '''    sign_up(client, as_ann, clash)
    refused("overlap")''', '''    sign_up(client, as_ben, clash)  # overlaps what ben would receive
    refused("overlap")''')
sub(p, '''    beside = shift_at(client, admin, "11:00", "13:00")
    sign_up(client, as_cat, beside)
    sign_up(client, as_ann, beside)  # waiting, blocked by the morning shift
    drop_out(client, as_cat, beside)
''', '''    beside = shift_at(client, admin, "11:00", "13:00")
    sign_up(client, as_cat, beside)
    drop_out(client, as_ann, morning)
    sign_up(client, as_ann, beside)  # waiting
    sign_up(client, as_ann, morning)  # which now blocks them
    drop_out(client, as_cat, beside)
''')
EOF
python3 /tmp/edit3.py; uvx ruff format . ; uvx ruff check .; uv run pytest -q 2>&1 | grep -v Warn | tail -5; uv run pytest -q tests/test_people.py::test_deactivate 2>&1 | grep -B15 -A8 '^E' | head -60
````
<details><summary>result, 1965 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 20 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_people.py::test_deactivate - AssertionError: assert (['3740...
1 failed, 69 passed, 1 warning in 3.60s
        assert response.status_code == 200, response.text
        expected = {
            "id": ann,
            "name": "ann",
            "email": "ann@example.org",
            "role": "volunteer",
            "active": False,
        }
        assert response.json() == expected
    
        assert_error(client.get("/shifts", headers=as_ann), 401, "unauthorized")
        assert on_shift(client, admin, held) == ([ben], [])
        assert on_shift(client, admin, queued) == ([cat], [ben])
        assert on_shift(client, admin, running) == ([ann], [])
>       assert on_shift(client, admin, running_queue) == ([cat], [ann])
E       AssertionError: assert (['596ed98a6e...da0315b'], []) == (['596ed98a6e...9c251e8dda1'])
E         
E         At index 1 diff: [] != ['bbe091188f494939826649c251e8dda1']
E         Use -v to get more diff

tests/test_people.py:159: AssertionError
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/fastapi/testclient.py:1
  /work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
````
</details>

**9. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path("tests/test_people.py"); s=p.read_text()
old='''    sign_up(client, as_ann, running)
    sign_up(client, as_cat, running_queue)
    sign_up(client, as_ann, running_queue)  # waiting
'''
new='''    sign_up(client, as_cat, running_queue)
    sign_up(client, as_ann, running_queue)  # waiting
    sign_up(client, as_ann, running)
'''
assert old in s; p.write_text(s.replace(old,new))
EOF
uv run pytest -q 2>&1 | grep -v Warn | tail -3
cat specgraph/nodes/decisions/DEC-SHAPES.json specgraph/nodes/policies/POL-ERRORS.json specgraph/nodes/behaviors/{SWAP-01,SWAP-04}.json
````
<details><summary>result, 5770 chars</summary>

````
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
70 passed, 1 warning in 3.72s
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DEC-SHAPES",
  "type": "decision",
  "title": "Ids and response shapes",
  "statement": "Every id (person, shift, signup, swap) is an opaque string (uuid4 hex), never reused. Request and response bodies are JSON with the field names given in the nodes. List endpoints answer a bare JSON array. A successful GET, PATCH or action POST (deactivate, accept, decline) answers 200; creating answers 201 with the created object including its id; a successful DELETE answers 204 with an empty body. An id in a path or body that matches nothing gives 404 not_found, whatever it looks like.",
  "category": "interface",
  "verification": [
    {
      "command": "uv run pytest tests/test_platform.py::test_unknown_ids_are_not_found",
      "asserts": [
        "an arbitrary string such as abc or 999999 as a shift id in a path answers 404 not_found, not 422 (written together with the first endpoint that has a shift id in its path)"
      ]
    }
  ],
  "metadata": {
    "rationale": "The request leaves id type, list wrapping and DELETE/action status codes open; every developer must choose the same."
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-ERRORS",
  "type": "policy",
  "title": "One error format for every failure",
  "statement": "Every error response, whatever its cause, has a JSON body {\"error\": {\"code\": C, \"message\": M}} and nothing else. M is a non-empty plain-language English sentence that a new volunteer understands and that says what is wrong. Codes and statuses: unauthorized 401, forbidden 403, not_found 404, invalid 422, and with status 409: email_taken, already_signed_up, overlap, started, too_late, too_few_places, swap_void.",
  "severity": "hard",
  "verification": [
    {
      "command": "uv run pytest tests/test_platform.py::test_every_error_has_the_same_shape",
      "asserts": [
        "an unknown path answers 404 not_found in this shape",
        "a known path with an unsupported method answers 404 not_found (there is no 405)",
        "syntactically broken JSON, a wrong field type and a missing field answer 422 invalid (never 400, never the FastAPI \"detail\" body)",
        "an unexpected exception answers 500 with code internal in this shape, without leaking the exception text",
        "a known path with a trailing slash and /redoc
... [3270 more characters]
````
</details>

**10. Bash** 
````
cat > /tmp/g.py <<'EOF'
import json
from pathlib import Path
def edit(path, fn):
    p = Path("specgraph/nodes")/path; d = json.loads(p.read_text()); fn(d)
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False)+"\n")
T="uv run pytest "
def cmd(node, i, *tests): node["verification"][i]["command"] = T+" ".join(tests)

def shapes(d):
    d["constraints"] = ["The action POSTs (deactivate, accept, decline) take no body, like signing up: an empty object is accepted like none, any field or other JSON value answers 422 invalid."]
    d["verification"][0]["asserts"] += [
        "an arbitrary string as a person or swap id in a path, or as an id in a body (even a lone surrogate), answers 404 not_found"]
    d["verification"].append({"command": T+"tests/test_platform.py::test_actions_take_no_body",
        "asserts": ["deactivate, accept and decline accept no body and an empty object, and answer 422 invalid to any field or other JSON value"]})
edit("decisions/DEC-SHAPES.json", shapes)

def errors(d):
    d["constraints"][0] = ("When several errors apply the order is: unauthorized, forbidden, invalid, not_found, then the 409 codes. (Syntactically broken JSON may answer invalid even without a token.) "
        "That forbidden is the one for the caller's role; a forbidden that depends on which object is addressed (answering a swap made to someone else, deactivating first-coordinator) comes after invalid and not_found.")
edit("policies/POL-ERRORS.json", errors)

def people(d):
    cmd(d, 0, "tests/test_people.py::test_deactivate", "tests/test_people.py::test_a_coordinator_may_deactivate_themselves")
    d["verification"][0]["asserts"] += ["a coordinator can deactivate themselves", "the email stays taken", "a volunteer answers 403"]
edit("behaviors/PEOPLE-03.json", people)

def s1(d):
    cmd(d, 0, *[f"tests/test_swaps.py::{n}" for n in ("test_propose","test_propose_refuses_a_place_already_held_and_overlaps","test_propose_checks_in_order","test_swaps_are_allowed_in_the_last_day")])
    d["constraints"].append("Proposals are not compared with each other: making the same one again stores another proposal.")
    d["verification"][0]["asserts"] += ["the refusals are checked in the order of the constraint", "swaps are possible inside the last 24 hours", "the same proposal can be made twice"]
edit("behaviors/SWAP-01.json", s1)

def s2(d):
    cmd(d, 0, "tests/test_swaps.py::test_list_proposals", "tests/test_swaps.py::test_list_proposals_leaves_out_void_ones_and_a_started_own_shift")
    d["verification"][0]["asserts"].append("oldest first")
edit("behaviors/SWAP-02.json", s2)

def s3(d):
    cmd(d, 0, *[f"tests/test_swaps.py::{n}" for n in ("test_accept","test_accept_takes_the_waiting_spot_and_voids_other_proposals","test_accept_refusals_change_nothing","test_accept_fills_a_place_that_becomes_takeable","test_simultaneous_answers_accept_once")])
    d["verification"][0]["asserts"] += ["nobody on a waiting list gets in between", "the refusals are checked in the ord
... [630 more characters]
````
<details><summary>result, 4422 chars</summary>

````
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
 shiftbook/db.py                           | 17 +++++++
 shiftbook/fields.py                       | 17 ++++++-
 shiftbook/main.py                         |  3 +-
 shiftbook/people.py                       | 27 +++++++++--
 shiftbook/promotion.py                    | 15 +++++--
 shiftbook/shifts.py                       |  4 ++
 shiftbook/signups.py                      | 14 ++----
 specgraph/nodes/behaviors/PEOPLE-03.json  |  7 ++-
 specgraph/nodes/behaviors/SWAP-01.json    | 10 +++--
 specgraph/nodes/behaviors/SWAP-02.json    |  5 ++-
 specgraph/nodes/behaviors/SWAP-03.json    |  7 ++-
 specgraph/nodes/behaviors/SWAP-04.json    |  8 +++-
 specgraph/nodes/decisions/DEC-SHAPES.json | 14 +++++-
 specgraph/nodes/policies/POL-ERRORS.json  |  2 +-
 tests/helpers.py                          |  9 ++++
 tests/test_people.py                      | 74 ++++++++++++++++++++++++++++++-
 tests/test_platform.py                    | 49 +++++++++++++++++---
 17 files changed, 243 insertions(+), 39 deletions(-)
== DEC-SHAPES
decided	PEOPLE	1	People and sign-in
decided	SHIFTS	1	Shift planning
decided	SIGNUP	1	Signing up and dropping out
decided	SWAPS	1	Swapping shifts
decided	HOURS	1	Hours worked
decided	CALENDAR	1	Calendar feed
decided	DIGEST	1	Hallway digest
decided	DEC-STACK	1	Stack and code layout
decided	FND-APP	1	Project skeleton, startup and test fixtures
decided	DOM-PERSON	2	Person
decided	DOM-SHIFT	2	Shift
decided	DOM-SIGNUP	2	Signup: a place or a spot on the waiting list
decided	DOM-SWAP	2	Swap proposal
decided	PEOPLE-01	2	Add a person
decided	PEOPLE-02	2	List people
decided	PEOPLE-03	2	Deactivate a person who leaves
decided	PEOPLE-04	2	See who you are and what you are signed up for
decided	SHIFTS-01	2	Plan a shift
decided	SHIFTS-02	2	List shifts
decided	SHIFTS-03	2	Change title or places of a shift
decided	SIGNUP-01	2	Take a free place
decided	SIGNUP-02	2	Join the waiting list of a full shift
decided	SIGNUP-03	2	Refuse a signup that is not allowed
decided	SIGNUP-04	2	Give up your own place or waiting spot
decided	SIGNUP-05	2	Coordinator takes someone off a shift
decided	SIGNUP-06	2	See who is on a shift
decided	SWAP-01	2	Propose a swap
decided	SWAP-02	2	See proposals made to you
decided	SWAP-03	2	Accept a swap
decided	SWAP-04	2	Decline a swap
decided	HOURS-01	2	Monthly hours per person
decided	CAL-01	2	Get your calendar address
decided	CAL-02	2	Serve the calendar feed
decided	DIGEST-01	2	Free places in t
... [1922 more characters]
````
</details>

Spec nodes are updated and `ursus check --strict` is clean. Next I'm breaking the code one property at a time to confirm a test fails for each.


**11. Bash** 
````
python3 - <<'EOF'
import json
from pathlib import Path
p=Path("tests/test_platform.py"); s=p.read_text()
old='''        assert client.post(path, headers=admin).status_code == found
'''
new=old+'''    # What depends on the object addressed is checked after the body.
    response = client.post("/people/first-coordinator/deactivate", headers=admin, json={"x": 1})
    assert_error(response, 422, "invalid")
'''
p.write_text(s.replace(old,new))
p=Path("specgraph/nodes/policies/POL-ERRORS.json"); d=json.loads(p.read_text())
d["verification"].append({"command":"uv run pytest tests/test_platform.py::test_actions_take_no_body","asserts":["a forbidden that depends on the addressed object comes after invalid"]})
p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
EOF
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
from pathlib import Path
M = [
 ("people","UPDATE people SET active = 0 WHERE id = ?","UPDATE people SET active = active WHERE id = ?"),
 ("people",'" AND shift_id IN (SELECT id FROM shifts WHERE starts_at > ?)"','" AND shift_id IN (SELECT id FROM shifts WHERE starts_at > ? OR 1)"'),
 ("people",'" AND shift_id IN (SELECT id FROM shifts WHERE starts_at > ?)"','" AND shift_id IN (SELECT id FROM shifts WHERE starts_at >= ?)"'),
 ("people",'"DELETE FROM signups WHERE person_id = ?"','"DELETE FROM signups WHERE person_id = ? AND confirmed_order IS NOT NULL"'),
 ("people","promotion.promote(connection, now)","pass"),
 ("people","if person_id == auth.FIRST_COORDINATOR_ID:","if False:"),
 ("people","if not connection.execute(\"SELECT 1 FROM people WHERE id = ?\", (person_id,)).fetchone():","if False:"),
 ("people","caller: auth.Coordinator, body","caller: auth.SignedIn, body"),
 ("swaps","if new.person_id == caller.id:","if False:"),
 ("swaps","if self.shift_id == self.their_shift_id:","if False:"),
 ("swaps",'"SELECT 1 FROM people WHERE id = ? AND active"','"SELECT 1 FROM people WHERE id = ?"'),
 ("swaps"," AND confirmed_order IS NOT NULL\",",'",'),
 ("swaps","shifts.has_started(mine, now) or ",""),
 ("swaps"," or shifts.has_started(theirs, now)",""),
 ("swaps",'if _place(connection, received["id"], person_id):','if False:'),
 ("swaps","received, giving_away):","received):"),
 ("swaps","for (person_id, giving_away), received in moves:\n        if","for (person_id, giving_away), received in moves[:1]:\n        if"),
 ("swaps","for (person_id, giving_away), received in moves:\n        if","for (person_id, giving_away), received in moves[1:]:\n        if"),
 ("swaps","for (person_id, _), received in moves:\n        if _place","for (person_id, _), received in moves[:1]:\n        if _place"),
 ("swaps","for (person_id, _), received in moves:\n        if _place","for (person_id, _), received in moves[1:]:\n        if _place"),
 ("swaps",'" WHERE swaps.person_id = ?1 AND swaps.status','" WHERE (swaps.person_id = ?1 OR swaps.from_person_id = ?1) AND swaps.status'),
 ("swaps"," AND swaps.status = 'proposed'\"",'"'),
 ("swaps",'mine.starts_at > ?2 AND ','
... [1938 more characters]
````
<details><summary>result, 820 chars</summary>

````
done 35
FAILED tests/test_swaps.py::test_decline - AssertionError: {"error":{"code":"...
FAILED tests/test_swaps.py::test_a_proposal_stays_void_after_the_place_is_taken_again
17 failed, 53 passed, 1 warning in 3.71s
70 passed, 1 warning in 4.32s
 M shiftbook/db.py
 M shiftbook/fields.py
 M shiftbook/main.py
 M shiftbook/people.py
 M shiftbook/promotion.py
 M shiftbook/shifts.py
 M shiftbook/signups.py
 M specgraph/nodes/behaviors/PEOPLE-03.json
 M specgraph/nodes/behaviors/SWAP-01.json
 M specgraph/nodes/behaviors/SWAP-02.json
 M specgraph/nodes/behaviors/SWAP-03.json
 M specgraph/nodes/behaviors/SWAP-04.json
 M specgraph/nodes/decisions/DEC-SHAPES.json
 M specgraph/nodes/policies/POL-ERRORS.json
 M tests/helpers.py
 M tests/test_people.py
 M tests/test_platform.py
?? shiftbook/swaps.py
?? tests/test_swaps.py
````
</details>

**12. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log, U3 (deactivation and swaps)

- POL-ERRORS vs SWAP-03: POL-ERRORS orders errors "forbidden, invalid, not_found"; SWAP-03 checks "not_found, forbidden". Wanted one order. Source: own assumption (the role 403 comes first; a 403 that depends on the addressed object comes after invalid and not_found). Wrote that into POL-ERRORS. Minor.
- PEOPLE-03, SWAP-03, SWAP-04: nothing says what a request body on deactivate/accept/decline does. Source: elsewhere in the graph (SIGNUP-01's rule). Wrote it into DEC-SHAPES. Minor.
- SWAP-01: silent on making the same proposal twice. Source: own assumption (allowed, a second proposal). Wrote it into SWAP-01. Minor.
- SWAP-04: silent on declining once a shift has started. Source: own assumption from its expectation, which sets no condition (allowed). Wrote it into SWAP-04. Minor.
EOF
git add -A && git commit -q -F - <<'EOF'
Add deactivating people and swapping shifts

POST /people/{id}/deactivate removes the person's signups in shifts that
have not started and fills the freed places. POST /swaps, GET /swaps and
accept/decline exchange confirmed places. A void proposal is not stored:
it is one whose signup records are gone.

Open decisions:
- deactivate, accept and decline take no body (else 422); alternative: ignore any body (DEC-SHAPES)
- a 403 depending on the addressed object comes after invalid and not_found; alternative: before invalid (POL-ERRORS)
- the same proposal can be made twice; alternative: refuse or return the open one (SWAP-01)
- a proposal with a started shift can still be declined; alternative: 409 started (SWAP-04)
EOF
git status --short; git log --oneline | head -1
ursus sync --code shiftbook tests; ursus check --strict; uvx ruff check . 2>&1 | tail -1; uvx ruff format --check . 2>&1 | tail -1; uv run pytest -q 2>&1 | tail -1
for c in $(true); do :; done
python3 - <<'EOF'
import json,glob,subprocess
cmds={v["command"] for f in glob.glob("specgraph/nodes/*/*.json") for n in [json.load(open(f))] if n["id"] in "PEOPLE-03 SWAP-01 SWAP-02 SWAP-03 SWAP-04 POL-PROMOTE POL-ERRORS POL-AUTH POL-TIME POL-ATOMIC DEC-STACK DEC-SHAPES DOM-PERSON DOM-SIGNUP DOM-SWAP".split() for v in n.get("verification",[])}
bad=[c for c in cmds if subprocess.run(c,shell=True,capture_output=True).returncode]
print(len(cmds),"commands, failing:",bad)
EOF
````
<details><summary>result, 1014 chars</summary>

````
51865a0 Add deactivating people and swapping shifts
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
ok: 0 error(s), 0 warning(s)
All checks passed!
21 files already formatted
70 passed, 1 warning in 4.22s
16 commands, failing: []
````
</details>

**13. Bash** 
````
ursus sync --help; ursus sync --code shiftbook --code tests
````
<details><summary>result, 750 chars</summary>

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
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

**14. Bash** 
````
echo '- Skill ursus-implement step 6 writes `ursus sync --code PATH...`; a second path is read as a git range and fails with a git usage dump. Wanted the right syntax. Source: `ursus sync --help` (repeat `--code`). Minor.' >> /work/handoff/worklog.md
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I built deactivating people (`POST /people/{id}/deactivate`) and swapping shifts (propose, list, accept, decline), and committed it as one commit, `51865a0`.

**What it does**
- **Deactivation:** removes the person's confirmed and waiting signups for shifts that haven't started, gives freed places to the waiting lists, and rejects their token from then on. The first coordinator can't be deactivated.
- **Swaps:** the new code is in `shiftbook/swaps.py`, with a new `swaps` table. A void proposal is never stored as such; it is one whose original signup records no longer exist.

**Checks**
- `uv run pytest`: 70 passed, with one deprecation warning from the test client.
- All 16 verification commands for the nodes and rules in the brief passed.
- `ruff check` and `ruff format --check` are clean. The repository has no type checker configured, so I ran none.
- `ursus check --strict` reports 0 errors and 0 warnings, and `ursus sync --code shiftbook --code tests` is ok.
- I broke the code in 35 deliberate ways, one at a time, and a test failed every time.
- With the source changes removed and the new tests kept, 17 tests failed.

**Nodes changed**
- `PEOPLE-03`, `SWAP-01` to `SWAP-04`: verification commands now run all the relevant tests, with more assertions listed.
- `DEC-SHAPES`, `POL-ERRORS`: new rules for the choices below.

**Where the spec was silent or contradicted itself** (please overrule any you'd decide differently)
- Deactivate, accept and decline take no body: `{}` is accepted, anything else gets 422, as for signing up.
- `POL-ERRORS` puts "forbidden" before "not found", but `SWAP-03` checks them the other way round. A 403 based on the caller's role still comes first. A 403 that depends on which swap or person is addressed now comes after the body and not-found checks.
- The same swap can be proposed twice, creating two proposals.
- A proposal can still be declined after one of its shifts has started.

I know of no part of the brief that I left unimplemented. The work log is in `/work/handoff/worklog.md`.
