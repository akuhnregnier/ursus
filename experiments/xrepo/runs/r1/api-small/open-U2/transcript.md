# api-small / open-U2


**1. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md; ls -R . | grep -v -E '\.git|__pycache__|\.venv' | head -80; git log --oneline | head; ls /work/handoff; cat /work/handoff/worklog.md 2>/dev/null
````
<details><summary>result (error), 3810 chars</summary>

````
Exit code 1
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID` prints the body, effective constraints (own, direct, layer), ancestors and transitive dependencies. Read all of it; every constraint is binding.
3. **Implement** only what the node and its constraints say. A need the graph does not cover (an edge case, a dependency versus own code, an error behaviour) is a decision for a person: stop and ask, or propose a node via `ursus-author`. Re-read reuse and dependency policies before writing your own code.
4. **Verify.** Run the node's `verification` and the `verification` of each constraint's source (`ursus show SOURCE`). Done when all pass **and each one would fail if the behavior were broken**: a string grep, a test filter that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`), or a check that passes without your change is weak (docs `minimalism.md`); strengthen it and say so. Before committing, run the before/after check on every verification you wrote or extended: put the source files back to the base revision (keep the new tests), run it, see it fail, restore. A node you edit whose existing `verification` is weak (a grep on literals, a filter selecting someone else's test) gets a real one in the same change; never extend a weak verification.
5. **Record.** Every choice you made that the graph does not settle goes into the commit message body under `Open decisions:` (one line each: choice, alternative, node or constraint it touches), or `Open decisions: none`; if a person was asked, record their answer in a node instead. The outcome lives in code and git; the graph holds no status. If the work changed what the spec says, edit the nodes (skill `ursus-author`) and commit them together with the code, never in a later commit; run `ursus pin` if pinned sources changed. A change that alters no behaviour gets the trailer `Spec: none (<reason>)` instead. If the project runs `ursus sync`, it checks this. Run `ursus affected ID` for every node you changed, review each listed node and act on it in the same
... [1310 more characters]
````
</details>

**2. Bash** 
````
cat kitpool/*.py pyproject.toml; cat tests/*.py; cat specgraph/graph.json; cat specgraph/nodes/behaviors/{LOAN-0*,EQUIP-03}.json specgraph/nodes/domains/*.json; git status
````
<details><summary>result, 2213 chars</summary>

````
<persisted-output>
Output too large (32.7KB). Full output saved to: /root/.claude/projects/-work-kitpool/61fc15de-7da8-410c-a85c-08ac4a7a2fa6/tool-results/bh2dyjogd.txt

Preview (first 2KB):
"""Writes need the staff key; reads are open (POL-AUTH)."""

import hmac

from fastapi import Request

from kitpool.errors import ApiError


def require_staff_key(request: Request) -> None:
    given = request.headers.get("X-Staff-Key")
    # Starlette decodes headers as latin-1, so this gives back the bytes sent.
    # The configured key is compared as the UTF-8 bytes a client would send.
    if given is None or not hmac.compare_digest(
        given.encode("latin-1"),
        request.app.state.staff_key.encode("utf-8", "surrogateescape"),
    ):
        raise ApiError("unauthorized", "A valid X-Staff-Key header is required.")
"""SQLite access: one connection per request, writes serialised (DEC-STORAGE)."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager

SCHEMA = """
CREATE TABLE IF NOT EXISTS equipment(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    daily_fee_cents INTEGER NOT NULL,
    retired INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS loans(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    equipment_id INTEGER NOT NULL REFERENCES equipment(id),
    member_email TEXT NOT NULL,
    start TEXT NOT NULL,
    due TEXT NOT NULL,
    returned_on TEXT,
    charge_cents INTEGER
);
"""


@contextmanager
def connect(path: str) -> Iterator[sqlite3.Connection]:
    """A connection in autocommit mode, closed on exit."""
    conn = sqlite3.connect(path, isolation_level=None, timeout=5.0)
    try:
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        yield conn
    finally:
        conn.close()


@contextmanager
def write_transaction(path: str) -> Iterator[sqlite3.Connection]:
    """Run state checks and writes under the write lock; any exception rolls back."""
    with connect(path) as conn:
        conn.execute("BEGIN IMMEDIATE")
        try:
            yield conn
            conn.execute("COMMIT")
        except BaseException:
...
</persisted-output>
````
</details>

**3. Bash** 
````
ls /opt/ursus/docs; cat /opt/ursus/docs/workflow.md; ursus check --strict; uv run pytest -q 2>&1 | tail -5
````
<details><summary>result, 7425 chars</summary>

````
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
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).
3. **Implement** only what the node says. Anything not in the graph is a decision for a person, not for the agent.
4. **Verify** by running the node's `verification`, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only in the source node; never write inverses.
4. If a decision replaces another, add the new decision with `supersedes` instead of editing history, so layer propagation stays unambiguous. Reword the superseded decision's `verification` to what still holds, so it does not contradict 
... [4925 more characters]
````
</details>

**4. Bash** 
````
cat kitpool/db.py kitpool/equipment.py kitpool/errors.py kitpool/inputs.py kitpool/main.py pyproject.toml
````
<details><summary>result, 7707 chars</summary>

````
"""SQLite access: one connection per request, writes serialised (DEC-STORAGE)."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager

SCHEMA = """
CREATE TABLE IF NOT EXISTS equipment(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    daily_fee_cents INTEGER NOT NULL,
    retired INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS loans(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    equipment_id INTEGER NOT NULL REFERENCES equipment(id),
    member_email TEXT NOT NULL,
    start TEXT NOT NULL,
    due TEXT NOT NULL,
    returned_on TEXT,
    charge_cents INTEGER
);
"""


@contextmanager
def connect(path: str) -> Iterator[sqlite3.Connection]:
    """A connection in autocommit mode, closed on exit."""
    conn = sqlite3.connect(path, isolation_level=None, timeout=5.0)
    try:
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        yield conn
    finally:
        conn.close()


@contextmanager
def write_transaction(path: str) -> Iterator[sqlite3.Connection]:
    """Run state checks and writes under the write lock; any exception rolls back."""
    with connect(path) as conn:
        conn.execute("BEGIN IMMEDIATE")
        try:
            yield conn
            conn.execute("COMMIT")
        except BaseException:
            if conn.in_transaction:
                conn.execute("ROLLBACK")
            raise


def create_tables(path: str) -> None:
    with connect(path) as conn:
        conn.executescript(SCHEMA)
"""Equipment endpoints (EQUIP-01..03)."""

import sqlite3

from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel, Field

from kitpool.auth import require_staff_key
from kitpool.db import connect, write_transaction
from kitpool.errors import ApiError
from kitpool.inputs import Label, PathId

router = APIRouter()


class NewEquipment(BaseModel):
    name: Label
    category: Label
    daily_fee_cents: int = Field(strict=True, ge=0, le=1_000_000_000)


def _equipment(row: sqlite3.Row) -> dict:
    return {
        "id": row["id"],
        "name": row["name"],
        "category": row["category"],
        "daily_fee_cents": row["daily_fee_cents"],
        "retired": bool(row["retired"]),
    }


@router.post("/equipment", status_code=201, dependencies=[Depends(require_staff_key)])
def add_equipment(body: NewEquipment, request: Request) -> dict:
    with write_transaction(request.app.state.db_path) as c
... [5207 more characters]
````
</details>

**5. Bash** 
````
cat tests/*.py
````
<details><summary>result, 10130 chars</summary>

````
import pytest
from fastapi.testclient import TestClient

from kitpool.main import app

STAFF_KEY = "test-staff-key"


@pytest.fixture
def db_path(tmp_path, monkeypatch):
    path = tmp_path / "kitpool.db"
    monkeypatch.setenv("KITPOOL_DB", str(path))
    monkeypatch.setenv("KITPOOL_STAFF_KEY", STAFF_KEY)
    return path


@pytest.fixture
def client(db_path):
    with TestClient(app) as client:
        yield client


@pytest.fixture
def staff():
    return {"X-Staff-Key": STAFF_KEY}
def add(client, staff, **fields):
    body = {"name": "Tent", "category": "camping", "daily_fee_cents": 500, **fields}
    return client.post("/equipment", json=body, headers=staff)


def test_add_equipment(client, staff):
    response = add(client, staff, name="  Tent ", category=" camping\n", extra=1)
    assert response.status_code == 201
    assert response.json() == {
        "id": 1,
        "name": "Tent",
        "category": "camping",
        "daily_fee_cents": 500,
        "retired": False,
    }
    assert response.json()["retired"] is False
    free = add(client, staff, daily_fee_cents=0)
    assert free.status_code == 201
    assert free.json()["daily_fee_cents"] == 0
    for fee in (-1, 1.5, "5"):
        response = add(client, staff, daily_fee_cents=fee)
        assert response.status_code == 422
        assert response.json()["error"]["code"] == "invalid"


def test_list_and_filter_equipment(client, staff):
    assert client.get("/equipment").json() == []
    items = [
        add(client, staff, name=name, category=category).json()
        for name, category in [("a", "camping"), ("b", "Camping"), ("c", "camping")]
    ]
    client.post(f"/equipment/{items[0]['id']}/retire", headers=staff)
    items[0]["retired"] = True

    response = client.get("/equipment")
    assert response.status_code == 200
    assert response.json() == items
    response = client.get("/equipment", params={"category": "camping"})
    assert response.json() == [items[0], items[2]]
    for unknown in ("boats", "camp", " camping", ""):
        assert client.get("/equipment", params={"category": unknown}).json() == []


def test_retire_equipment(client, staff):
    item = add(client, staff).json()
    other = add(client, staff).json()
    for _ in range(2):
        response = client.post(f"/equipment/{item['id']}/retire", headers=staff)
        assert response.status_code == 200
        assert response.json() == {**item, "retired": True}
    response = client.post("/equipment/999/retire", h
... [7630 more characters]
````
</details>

**6. Bash** 
````
cd specgraph; cat graph.json nodes/behaviors/{LOAN-*,EQUIP-03}.json nodes/domains/*.json nodes/features/LOANS.json; cat ../.claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 18883 chars</summary>

````
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "PLATFORM",
      "path": "nodes/layers/PLATFORM.json",
      "expectedType": "layer"
    },
    {
      "id": "EQUIP",
      "path": "nodes/features/EQUIP.json",
      "expectedType": "feature"
    },
    {
      "id": "LOANS",
      "path": "nodes/features/LOANS.json",
      "expectedType": "feature"
    },
    {
      "id": "MEMBERS",
      "path": "nodes/features/MEMBERS.json",
      "expectedType": "feature"
    },
    {
      "id": "DEC-STACK",
      "path": "nodes/decisions/DEC-STACK.json",
      "expectedType": "decision"
    },
    {
      "id": "FND-SCAFFOLD",
      "path": "nodes/foundations/FND-SCAFFOLD.json",
      "expectedType": "foundation"
    },
    {
      "id": "DATA-SCHEMA",
      "path": "nodes/data_models/DATA-SCHEMA.json",
      "expectedType": "data_model"
    },
    {
      "id": "DEC-STORAGE",
      "path": "nodes/decisions/DEC-STORAGE.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-API",
      "path": "nodes/decisions/DEC-API.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-INPUT",
      "path": "nodes/decisions/DEC-INPUT.json",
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
      "id": "DOM-MEMBER",
      "path": "nodes/domains/DOM-MEMBER.json",
      "expectedType": "domain"
    },
    {
      "id": "DOM-OCCUPANCY",
      "path": "nodes/domains/DOM-OCCUPANCY.json",
      "expectedType": "domain"
    },
    {
      "id": "DOM-CHARGE",
      "path": "nodes/domains/DOM-CHARGE.json",
      "expectedType": "domain"
    },
    {
      "id": "EQUIP-01",
      "path": "nodes/behaviors/EQUIP-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "EQUIP-02",
      "path": "nodes/behaviors/EQUIP-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "EQUIP-03",
      "path": "nodes/behaviors/EQUIP-03.json",
      "expectedType": "behavior"
    },
    {
      "id": "LOAN-01",
      "path": "nodes/behaviors/LOAN-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "LOAN-02",
      "path": "nodes/behaviors/LOAN-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "LOAN-09",
      "path": "nodes/behaviors/LOAN-09.json",
      "expectedType": "behavior"
  
... [16383 more characters]
````
</details>

**7. Bash** 
````
cd /work/kitpool
python3 - <<'EOF'
import re
p='kitpool/inputs.py'; s=open(p).read()
s=s.replace('''from typing import Annotated

from fastapi import Path
from pydantic import AfterValidator, StringConstraints
''','''import re
from datetime import date
from typing import Annotated

from fastapi import Path
from pydantic import AfterValidator, PlainValidator, StringConstraints
''')
s+='''

def _calendar_day(value: object) -> date:
    if not isinstance(value, str) or not re.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value
    ):
        raise ValueError("date must be a YYYY-MM-DD string")
    return date.fromisoformat(value)  # ValueError for a day that does not exist


IsoDate = Annotated[date, PlainValidator(_calendar_day)]


def _member_email(value: str) -> str:
    """The normalised address that identifies a member (DOM-MEMBER)."""
    email = value.strip().lower()
    email.encode()  # a lone surrogate cannot be stored: UnicodeEncodeError
    local, _, domain = email.partition("@")
    if (
        len(email) > 254
        or any(char.isspace() for char in email)
        or email.count("@") != 1
        or not local
        or not domain
    ):
        raise ValueError("not an email address")
    return email


MemberEmail = Annotated[
    str, StringConstraints(strict=True), AfterValidator(_member_email)
]
'''
open(p,'w').write(s)
p='kitpool/main.py'; s=open(p).read()
s=s.replace("import equipment\n","import equipment, loans\n").replace("app.include_router(equipment.router)\n","app.include_router(equipment.router)\napp.include_router(loans.router)\n")
open(p,'w').write(s)
EOF
cat > kitpool/loans.py <<'EOF'
"""Loan endpoints (LOAN-01..04, LOAN-08..10)."""

import sqlite3
from datetime import date
from typing import Self

from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel, Field, model_validator

from kitpool.auth import require_staff_key
from kitpool.db import write_transaction
from kitpool.errors import ApiError
from kitpool.inputs import MAX_ID, IsoDate, MemberEmail

MAX_LOAN_DAYS = 14
MAX_OPEN_LOANS = 3

router = APIRouter()


class NewLoan(BaseModel):
    equipment_id: int = Field(strict=True, ge=1, le=MAX_ID)
    member_email: MemberEmail
    start: IsoDate
    due: IsoDate

    @model_validator(mode="after")
    def _check_length(self) -> Self:
        if not 1 <= (self.due - self.start).days <= MAX_LOAN_DAYS:
            raise ValueError(f"a loan lasts 1 to {MAX_LOAN_DAYS} days")
        return self


def _is_taken(
    conn: sqlite3.Connection, equipment_id: int, start: date, due: date
) -> bool:
    """Whether [start, due) conflicts with a loan of the item (DOM-OCCUPANCY).

    A NULL end means no end: an overdue item is still out.
    """
    row = conn.execute(
        """
        WITH taken AS (
            SELECT start,
                   CASE
                       WHEN returned_on IS NOT NULL THEN returned_on
                       WHEN due >= :today THEN due
                   END AS until
  
... [12416 more characters]
````
<details><summary>result, 3283 chars</summary>

````
db_path = PosixPath('/tmp/pytest-of-root/pytest-1/test_returned_loan_frees_from_0/kitpool.db')
item = <function item.<locals>.add at 0x7fe69c472160>
lend = <function lend.<locals>.post at 0x7fe69c473060>

    def test_returned_loan_frees_from_return_date(db_path, item, lend):
        early = item()
        loan = lend(early, 10, 20).json()
        set_returned(db_path, loan["id"], 14)
        assert_error(lend(early, 13, 16), 409, "overlap")
        assert lend(early, 14, 16).status_code == 201
    
        late = item()
        loan = lend(late, -20, -15).json()
        set_returned(db_path, loan["id"], -10)
        assert_error(lend(late, -11, -8), 409, "overlap")
        assert_error(lend(late, -15, -12), 409, "overlap")
        assert lend(late, -10, -8).status_code == 201
        # no longer overdue once returned: later dates are free
>       assert lend(late, 10, 15).status_code == 201
E       assert 409 == 201
E        +  where 409 = <Response [409 Conflict]>.status_code
E        +    where <Response [409 Conflict]> = <function lend.<locals>.post at 0x7fe69c473060>(2, 10, 15)

tests/test_loans.py:150: AssertionError
=========================== short test summary info ============================
FAILED tests/test_loans.py::test_overlap_rejected - assert 409 == 201
FAILED tests/test_loans.py::test_overdue_loan_blocks_later_loans - assert 409...
FAILED tests/test_loans.py::test_returned_loan_frees_from_return_date - asser...
3 failed, 19 passed in 1.69s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
DTZ011 `datetime.date.today()` used
  --> kitpool/loans.py:59:22
   |
57 |         {
58 |             "equipment_id": equipment_id,
59 |             "today": date.today().isoformat(),
   |                      ^^^^^^^^^^^^
60 |             "start": start.isoformat(),
61 |             "due": due.isoformat(),
   |
help: Use `datetime.datetime.now(tz=...).date()` instead

DTZ011 `datetime.date.today()` used
  --> tests/test_loans.py:12:13
   |
10 | def day(offset):
11 |     """The date `offset` days from today, as the API writes it."""
12 |     return (date.today() + timedelta(days=offset)).isoformat()
   |             ^^^^^^^^^^^^
help: Use `datetime.datetime.now(tz=...).date()` instead

DTZ011 `datetime.date.today()` used
  --> tests/test_platform.py:20:18
   |
18 |     "equipment_id": 1,
19 |     "member_email": "ann@example.test",
20 |     "start": str(date.today() + 
... [783 more characters]
````
</details>

**8. Bash** 
````
uv run pytest -q tests/test_loans.py 2>&1 | grep -E '^>|^E|test_loans.py:[0-9]+' | head -30; ls ~/.config/ruff ~/ruff.toml /work/ruff.toml /work/pyproject.toml 2>&1
````
<details><summary>result (error), 1213 chars</summary>

````
Exit code 2
>       assert lend(item(), 10, 15).status_code == 201
E       assert 409 == 201
E        +  where 409 = <Response [409 Conflict]>.status_code
E        +    where <Response [409 Conflict]> = <function lend.<locals>.post at 0x7fcaf11f5bc0>(2, 10, 15)
E        +      where 2 = <function item.<locals>.add at 0x7fcaf11b9620>()
tests/test_loans.py:116: AssertionError
>       assert lend(due_today, 0, 3).status_code == 201
E       assert 409 == 201
E        +  where 409 = <Response [409 Conflict]>.status_code
E        +    where <Response [409 Conflict]> = <function lend.<locals>.post at 0x7fcaf11bbce0>(2, 0, 3)
tests/test_loans.py:133: AssertionError
>       assert lend(late, 10, 15).status_code == 201
E       assert 409 == 201
E        +  where 409 = <Response [409 Conflict]>.status_code
E        +    where <Response [409 Conflict]> = <function lend.<locals>.post at 0x7fcaf118bba0>(2, 10, 15)
tests/test_loans.py:150: AssertionError
ls: cannot access '/root/.config/ruff': No such file or directory
ls: cannot access '/root/ruff.toml': No such file or directory
ls: cannot access '/work/ruff.toml': No such file or directory
ls: cannot access '/work/pyproject.toml': No such file or directory
````
</details>

A few tests are failing. I think it's the test data, not the overlap query: they reuse one email and hit the three-loan limit. I'm fixing the fixture to use a fresh member by default.


**9. Bash** 
````
python3 - <<'EOF'
p='tests/test_loans.py'; s=open(p).read()
s=s.replace('''    """POST a loan running from day(start) to day(due)."""

    def post(equipment_id, start=10, due=15, email="ann@example.test"):
        body''','''    """POST a loan running from day(start) to day(due).

    Without an email each call is a new member, out of reach of the loan limit.
    """
    members = count()

    def post(equipment_id, start=10, due=15, email=None):
        if email is None:
            email = f"member{next(members)}@example.test"
        body''')
s=s.replace('''from datetime import date, timedelta
''','''from datetime import date, timedelta
from itertools import count
''')
# these calls must be by the member who is at the limit
s=s.replace('assert_error(lend(1, -30, -25), 409, "overlap")','assert_error(lend(1, -30, -25, email="ann@example.test"), 409, "overlap")')
s=s.replace('''        assert lend(tent, start, start + 5).status_code == 201
    stored''','''        response = lend(tent, start, start + 5, email="ann@example.test")
        assert response.status_code == 201
    stored''')
s=s.replace('assert_error(lend(tent, 10, 15), 409, "retired")\n    assert_error(lend(tent, 100, 105), 409, "retired")','''for start in (10, 100):
        response = lend(tent, start, start + 5, email="ann@example.test")
        assert_error(response, 409, "retired")''')
s=s.replace('''def test_record_loan(client, db_path, staff, item, lend):''','''def test_record_loan(client, db_path, staff, item, lend):''')
open(p,'w').write(s)
EOF
uv run pytest -q 2>&1 | tail -30; uvx ruff format . ; uvx ruff check --isolated .; uv run pytest -q 2>&1 | tail -3; git status --short
````
<details><summary>result, 3592 chars</summary>

````
=================================== FAILURES ===================================
__________________ test_returned_loan_frees_from_return_date ___________________

db_path = PosixPath('/tmp/pytest-of-root/pytest-3/test_returned_loan_frees_from_0/kitpool.db')
item = <function item.<locals>.add at 0x7f93210f3ba0>
lend = <function lend.<locals>.post at 0x7f93210f2fc0>

    def test_returned_loan_frees_from_return_date(db_path, item, lend):
        early = item()
        loan = lend(early, 10, 20).json()
        set_returned(db_path, loan["id"], 14)
        assert_error(lend(early, 13, 16), 409, "overlap")
        assert lend(early, 14, 16).status_code == 201
    
        late = item()
        loan = lend(late, -20, -15).json()
        set_returned(db_path, loan["id"], -10)
        assert_error(lend(late, -11, -8), 409, "overlap")
        assert_error(lend(late, -15, -12), 409, "overlap")
        assert lend(late, -10, -8).status_code == 201
        # no longer overdue once returned: later dates are free
>       assert lend(late, 10, 15).status_code == 201
E       assert 409 == 201
E        +  where 409 = <Response [409 Conflict]>.status_code
E        +    where <Response [409 Conflict]> = <function lend.<locals>.post at 0x7f93210f2fc0>(2, 10, 15)

tests/test_loans.py:157: AssertionError
=========================== short test summary info ============================
FAILED tests/test_loans.py::test_returned_loan_frees_from_return_date - asser...
1 failed, 21 passed in 2.03s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
12 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
DTZ011 `datetime.date.today()` used
  --> kitpool/loans.py:59:22
   |
57 |         {
58 |             "equipment_id": equipment_id,
59 |             "today": date.today().isoformat(),
   |                      ^^^^^^^^^^^^
60 |             "start": start.isoformat(),
61 |             "due": due.isoformat(),
   |
help: Use `datetime.datetime.now(tz=...).date()` instead

DTZ011 `datetime.date.today()` used
  --> tests/test_loans.py:13:13
   |
11 | def day(offset):
12 |     """The date `offset` days from today, as the API writes it."""
13 |     return (date.today() + timedelta(days=offset)).isoformat()
   |             ^^^^^^^^^^^^
help: Use `datetime.datetime.now(tz=...).date()` instead

DTZ011 `dateti
... [1092 more characters]
````
</details>

**10. Bash** 
````
python3 - <<'EOF'
p='tests/test_loans.py'; s=open(p).read()
a='''    assert lend(late, -10, -8).status_code == 201
    # no longer overdue once returned: later dates are free
    assert lend(late, 10, 15).status_code == 201
'''
b='''    # no longer overdue once returned: later dates are free
    assert lend(late, 10, 15).status_code == 201
    assert lend(late, -10, -8).status_code == 201
'''
assert a in s
open(p,'w').write(s.replace(a,b))
EOF
uv run pytest -q 2>&1 | tail -3; uvx ruff format --check .
echo "--- base source, new tests"
mkdir -p /tmp/bak && cp -r kitpool /tmp/bak/ && git stash push -q -- kitpool && mv kitpool/loans.py /tmp/bak/loans.moved && uv run pytest -q 2>&1 | tail -15; git stash pop -q; mv /tmp/bak/loans.moved kitpool/loans.py
echo "--- mutations"
for m in 'overlap_outside' 'no_overdue' 'no_empty' 'lax_order'; do
cp kitpool/loans.py /tmp/bak/l.py
python3 - $m <<'EOF'
import sys
p='kitpool/loans.py'; s=open(p).read(); m=sys.argv[1]
def rep(a,b):
    global s; assert a in s,(m,a); s=s.replace(a,b)
if m=='overlap_outside':
    rep('''    with write_transaction(request.app.state.db_path) as conn:
''','''    with write_transaction(request.app.state.db_path) as c0:
        pass
    from kitpool.db import connect
    with connect(request.app.state.db_path) as c:
        if _is_taken(c, body.equipment_id, body.start, body.due):
            raise ApiError("overlap", "x")
    with write_transaction(request.app.state.db_path) as conn:
''')
    rep('''    with write_transaction(request.app.state.db_path) as c0:
        pass
''','')
    rep('''        if _is_taken(conn, body.equipment_id, body.start, body.due):
            raise ApiError("overlap", "That equipment is taken on those dates.")
''','')
if m=='no_overdue': rep('WHEN due >= :today THEN due','ELSE due')
if m=='no_empty': rep('until > start AND ','')
if m=='lax_order': rep('if item["retired"]:','if item["retired"] and False:')
open(p,'w').write(s)
EOF
echo "== $m"; uv run pytest -q tests/test_loans.py 2>&1 | grep -E 'FAILED|passed'
cp /tmp/bak/l.py kitpool/loans.py
done
uv run pytest -q 2>&1 | tail -2; git status --short
````
<details><summary>result, 2165 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
......................                                                   [100%]
22 passed in 1.75s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
12 files already formatted
--- base source, new tests
E       assert 404 == 422
E        +  where 404 = <Response [404 Not Found]>.status_code

tests/test_platform.py:27: AssertionError
=========================== short test summary info ============================
FAILED tests/test_loans.py::test_record_loan - assert 404 == 201
FAILED tests/test_loans.py::test_overlap_rejected - assert 404 == 201
FAILED tests/test_loans.py::test_overdue_loan_blocks_later_loans - assert 404...
FAILED tests/test_loans.py::test_returned_loan_frees_from_return_date - KeyEr...
FAILED tests/test_loans.py::test_loan_limit_ignores_email_case - assert 404 =...
FAILED tests/test_loans.py::test_retired_equipment_cannot_be_lent - assert 40...
FAILED tests/test_loans.py::test_loan_checks_run_inside_write_transaction - A...
FAILED tests/test_platform.py::test_writes_require_staff_key[/loans-body2] - ...
FAILED tests/test_platform.py::test_strict_input_rejected - AssertionError: {...
9 failed, 13 passed in 1.51s
--- mutations
== overlap_outside
FAILED tests/test_loans.py::test_retired_equipment_cannot_be_lent - Assertion...
FAILED tests/test_loans.py::test_loan_checks_run_inside_write_transaction - A...
2 failed, 5 passed in 0.91s
== no_overdue
FAILED tests/test_loans.py::test_overdue_loan_blocks_later_loans - AssertionE...
1 failed, 6 passed in 0.85s
== no_empty
FAILED tests/test_loans.py::test_returned_loan_frees_from_return_date - asser...
1 failed, 6 passed in 0.86s
== lax_order
FAILED tests/test_loans.py::test_retired_equipment_cannot_be_lent - Assertion...
1 failed, 6 passed in 1.01s
......................                                                   [100%]
22 passed in 1.54s
 M kitpool/inputs.py
 M kitpool/main.py
 M tests/test_platform.py
?? kitpool/loans.py
?? tests/test_loans.py
````
</details>

**11. Bash** 
````
rm -rf /tmp/bak && cat >> /work/handoff/worklog.md <<'EOF'
## U2 (loans)

- DEC-INPUT: the date pattern is written `^\d{4}-\d{2}-\d{2}$`, but in Python `\d` also matches non-ASCII digits (and `$` allows a trailing newline with `re.match`). Source: own assumption. Accepted ASCII digits only, with fullmatch. Minor.
- DOM-MEMBER: "Valid means" does not mention a lone surrogate (JSON `"a\ud800@b"`), which SQLite cannot store. Source: DEC-INPUT (anything outside the rules is 422). Rejected with 422 and tested. Minor.
- DOM-MEMBER: its verification (test_loan_limit_ignores_email_case) is described by LOAN-03 only as a loan-limit test, which would not notice broken address validation or casefold. Added those assertions to that test; node unchanged. Minor.
- Repository lint/type checks: none are configured (no ruff or type checker in pyproject.toml). Ran `uvx ruff format --check` (clean) and `uvx ruff check --isolated`, which reports only DTZ011 on `date.today()`. DOM-OCCUPANCY requires date.today(), so left as is. Minor.
- Tooling: the brief (`ursus context` per node) repeats the same layer constraints in full for all seven nodes, so the node-specific text is hard to find. Wanted: shared constraints printed once. Minor.
EOF
ursus check --strict && ursus fmt --check; echo $?
git add -A && git commit -q -F - <<'EOF'
Record loans and enforce the lending rules

POST /loans with the length, retired, overlap (including overdue and
returned loans) and three-open-loans rules, all checked inside one
BEGIN IMMEDIATE transaction.

Spec: LOAN-01, LOAN-02, LOAN-03, LOAN-04, LOAN-08, LOAN-09, LOAN-10

Open decisions:
- Dates accept ASCII digits only; alternative: any Unicode digit matched by \d (DEC-INPUT).
- An email holding a lone surrogate is 422; DOM-MEMBER does not mention it (DOM-MEMBER, DEC-INPUT).
- The 254-character limit applies to the normalised address; alternative: the raw input (DOM-MEMBER).
EOF
git status --short; git log --oneline | head -1
````
<details><summary>result, 81 chars</summary>

````
ok: 0 error(s), 0 warning(s)
0
d0eca1f Record loans and enforce the lending rules
````
</details>

I've added `POST /loans` with all the lending rules, in one commit (`d0eca1f`). All 22 tests pass.

**What was built**
- The new endpoint is in `kitpool/loans.py`. It enforces the 1–14 day length, retired items, overlaps (including overdue and returned loans) and the limit of three open loans.
- All the state checks and the insert run inside one `BEGIN IMMEDIATE` transaction, in the order the spec gives.
- Date and email validation are in `kitpool/inputs.py`.
- Tests are in the new `tests/test_loans.py`, and `tests/test_platform.py` now covers the new endpoint's staff key and input checks.

**Checks**
- **Tests:** `uv run pytest` gives 22 passed.
- **Without the new code:** 9 of the new or extended tests fail, as they should.
- **Deliberate breakage:** I broke the code four ways (overlap check outside the lock, overdue loans not blocking, same-day returns not excluded, retired check removed). Each made a test fail.
- **Graph:** `ursus check --strict` reports 0 errors and 0 warnings, and `ursus fmt --check` passes.
- **Lint and format:** the repository configures no linter or type checker, so no type check was run. `ruff format --check` is clean.
- **Remaining lint warnings:** `ruff check --isolated` reports four DTZ011 warnings for `date.today()`. I left them because the spec requires that call.

**Spec nodes changed:** none.

**Departures from the spec:** I know of none. I made these choices where it was silent or ambiguous, and listed the first three in the commit message:
- Dates accept only ASCII digits.
- An email containing an unpaired surrogate character (which the database can't store) is rejected with 422.
- The 254-character email limit applies after trimming and lowercasing.
- I added email validation and lowercasing checks to the loan-limit test, since that is the test the member-email rules point to.

I also logged these points in `/work/handoff/worklog.md`.
