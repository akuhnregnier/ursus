# api-small / open-U3


**1. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md && ls /opt/ursus/docs && git log --oneline && git status && ls -R . | grep -v pycache | head -60 && ls /work/handoff
````
<details><summary>result, 3759 chars</summary>

````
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
5. **Record.** Every choice you made that the graph does not settle goes into the commit message body under `Open decisions:` (one line each: choice, alternative, node or constraint it touches), or `Open decisions: none`; if a person was asked, record their answer in a node instead. The outcome lives in code and git; the graph holds no status. If the work changed what the spec says, edit the nodes (skill `ursus-author`) and commit them together with the code, never in a later commit; run `ursus pin` if pinned sources changed. A change that alters no behaviour gets the trailer `Spec: none (<reason>)` instead. If the project runs `ursus sync`, it checks this. Run `ursus affected ID` for every node you changed, review each listed node and act on it in the same commit (doc
... [1259 more characters]
````
</details>

**2. Bash** 
````
cat kitpool/*.py && cat tests/*.py && cat pyproject.toml; ls -a . /work/handoff
````
<details><summary>result, 2203 chars</summary>

````
<persisted-output>
Output too large (32.1KB). Full output saved to: /root/.claude/projects/-work-kitpool/3294dba6-5266-41c2-8f66-7a08433f7f56/tool-results/b0r42z3r9.txt

Preview (start and end):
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
[… 30.2KB omitted …]
        "abc",
        "%201",
        "%D9%A1",
        "1%0A",
        str(2**63),
        "9" * 30,
    ):
        response = client.post(f"/equipment/{bad_id}/retire", headers=staff)
        assert_error(response, 422, "invalid")
    response = client.post(f"/equipment/{2**63 - 1}/retire", headers=staff)
    assert_error(response, 404, "not_found")

    # loans, with equipment 1 still absent and then present
    for body in BAD_LOANS:
        response = client.post("/loans", content=json.dumps(body), headers=headers)
        assert_error(response, 422, "invalid")
    response = client.post(
        "/loans", json={**LOAN, "equipment_id": 2**63 - 1}, headers=staff
    )
    assert_error(response, 404, "not_found")
    assert rows(db_path, "loans") == []

    # the limits themselves are accepted
    limit = {
        "name": f"  {'x' * 200}  ",
        "category": "c",
        "daily_fee_cents": 1_000_000_000,
    }
    response = client.post("/equipment", json=limit, headers=staff)
    assert response.status_code == 201
    assert response.json()["name"] == "x" * 200
[project]
name = "kitpool"
version = "0.1.0"
requires-python = ">=3.13"
dependencies = [
    "fastapi>=0.168.4",
    "uvicorn>=0.58.0",
]

[tool.pytest.ini_options]
pythonpath = ["."]

[dependency-groups]
dev = [
    "httpx2>=2.18.1",
    "pytest>=9.2.0",
]
.:
.
..
.claude
.git
.gitignore
.pytest_cache
.python-version
.ruff_cache
.venv
kitpool
pyproject.toml
specgraph
tests
uv.lock

/work/handoff:
.
..
</persisted-output>
````
</details>

**3. Bash** 
````
cat /opt/ursus/docs/workflow.md /opt/ursus/docs/constraints.md; ursus show DOM-OCCUPANCY; ursus check --strict; cat specgraph/nodes/behaviors/LOAN-0{5,8,9}.json specgraph/nodes/behaviors/LOAN-10.json
````
<details><summary>result, 17162 chars</summary>

````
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
4. If a decision replaces another, add the new decision with `supersedes` instead of editing history, so layer propagation stays unambiguous. Reword the superseded decision's `verification` to what still holds, so it does not contradict its successor.
5. Run the check; fix every finding at its code ([error codes](validation.md#integrity-codes)).
6. If nodes pinned by others changed, 
... [14662 more characters]
````
</details>

**4. Bash** 
````
cat kitpool/*.py
````
<details><summary>result, 12624 chars</summary>

````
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
from kitpool.inputs impo
... [10124 more characters]
````
</details>

**5. Bash** 
````
cat tests/conftest.py tests/test_loans.py | head -150; ls tests; cat tests/test_platform.py; cat .gitignore; cat .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15901 chars</summary>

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
import sqlite3
import threading
import time
from contextlib import closing
from datetime import date, timedelta
from itertools import count

import pytest


def day(offset):
    """The date `offset` days from today, as the API writes it."""
    return (date.today() + timedelta(days=offset)).isoformat()


@pytest.fixture
def item(client, staff):
    """Add a piece of equipment and return its id."""

    def add():
        body = {"name": "Tent", "category": "camping", "daily_fee_cents": 500}
        response = client.post("/equipment", json=body, headers=staff)
        assert response.status_code == 201
        return response.json()["id"]

    return add


@pytest.fixture
def lend(client, staff):
    """POST a loan running from day(start) to day(due).

    Without an email each call is a new member, out of reach of the loan limit.
    """
    members = count()

    def post(equipment_id, start=10, due=15, email=None):
        if email is None:
            email = f"member{next(members)}@example.test"
        body = {
            "equipment_id": equipment_id,
            "member_email": email,
            "start": day(start),
            "due": day(due),
        }
        return client.post("/loans", json=body, headers=staff)

    return post


def assert_error(response, status, code):
    assert response.status_code == status, response.text
    assert response.json()["error"]["code"] == code


def loan_rows(db_path):
    with closing(sqlite3.connect(db_path)) as conn:
        return conn.execute("SELECT * FROM loans ORDER BY id").fetchall()


def set_returned(db_path, loan_id, offset):
    with closing(sqlite3.connect(db_path)) as conn, conn:
        conn.execute(
            "UPDATE loans SET returned_on = ? WHERE id = ?", (day(offset), loan_id)
        )


def test_record_loan(client, db_path, staff, item, lend):
    tent = item()
    response = lend(tent, 10, 15, email="  Ann.Lee@Example.TEST\n")
    assert response.status_code == 201
    loan = {
        "id": 1,
        "
... [13401 more characters]
````
</details>

**6. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

f = "kitpool/loans.py"
sub(f, '"""Loan endpoints (LOAN-01..04, LOAN-08..10)."""', '"""Loan endpoints (LOAN-01..10)."""')
sub(f, "from kitpool.db import write_transaction", "from kitpool.db import connect, write_transaction")
sub(f, "from kitpool.inputs import MAX_ID, IsoDate, MemberEmail", "from kitpool.inputs import MAX_ID, IsoDate, MemberEmail, PathId")
sub(f, '''def _is_taken(''', '''class Return(BaseModel):
    returned_on: IsoDate


def _charge_cents(daily_fee: int, start: date, due: date, returned_on: date) -> int:
    """What a returned loan costs (DOM-CHARGE)."""
    late_days = max(0, (returned_on - due).days)
    late_fee = (3 * daily_fee + 1) // 2  # 1.5 times, rounded up to a whole cent
    return daily_fee * (due - start).days + late_days * late_fee


def _is_taken(''')
p = Path(f)
p.write_text(p.read_text() + '''

@router.post("/loans/{id}/return", dependencies=[Depends(require_staff_key)])
def return_loan(id: PathId, body: Return, request: Request) -> dict:
    # The order of the checks is part of the behaviour (LOAN-05).
    with write_transaction(request.app.state.db_path) as conn:
        loan = conn.execute(
            "SELECT loans.*, equipment.daily_fee_cents FROM loans"
            " JOIN equipment ON equipment.id = loans.equipment_id"
            " WHERE loans.id = ?",
            (id,),
        ).fetchone()
        if loan is None:
            raise ApiError("not_found", "No loan with that id.")
        if loan["returned_on"] is not None:
            raise ApiError("already_returned", "That loan has already been returned.")
        start = date.fromisoformat(loan["start"])
        if body.returned_on < start:
            raise ApiError("invalid", "returned_on is before the loan's start.")
        charge = _charge_cents(
            loan["daily_fee_cents"],
            start,
            date.fromisoformat(loan["due"]),
            body.returned_on,
        )
        # fetchall: the statement must be finished before COMMIT.
        rows = conn.execute(
            "UPDATE loans SET returned_on = ?, charge_cents = ?"
            " WHERE id = ? RETURNING *",
            (body.returned_on.isoformat(), charge, id),
        ).fetchall()
    return dict(rows[0])


@router.get("/loans/overdue")
def list_overdue_loans(request: Request) -> list[dict]:
    with connect(request.app.state.db_path) as conn:
        rows = conn.execute(
            "SELECT * FROM loans WHERE returned_on IS NULL AND due < ?"
            " ORDER BY due, id",
            (date.today().isoformat(),),
        ).fetchall()
    return [dict(row) for row in rows]
''')

Path("kitpool/members.py").write_text('''"""Member endpoints (MEM-01)."""

from fastapi import APIRouter, Request
from starlette.convertors import Convertor, regi
... [10891 more characters]
````
<details><summary>result, 6521 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
......................................                                   [100%]
38 passed in 3.42s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
DTZ011 `datetime.date.today()` used
  --> kitpool/loans.py:70:22
   |
68 |         {
69 |             "equipment_id": equipment_id,
70 |             "today": date.today().isoformat(),
   |                      ^^^^^^^^^^^^
71 |             "start": start.isoformat(),
72 |             "due": due.isoformat(),
   |
help: Use `datetime.datetime.now(tz=...).date()` instead

DTZ011 `datetime.date.today()` used
   --> kitpool/loans.py:155:14
    |
153 |             "SELECT * FROM loans WHERE returned_on IS NULL AND due < ?"
154 |             " ORDER BY due, id",
155 |             (date.today().isoformat(),),
    |              ^^^^^^^^^^^^
156 |         ).fetchall()
157 |     return [dict(row) for row in rows]
    |
help: Use `datetime.datetime.now(tz=...).date()` instead

DTZ011 `datetime.date.today()` used
  --> tests/conftest.py:33:13
   |
31 | def day(offset):
32 |     """The date `offset` days from today, as the API writes it."""
33 |     return (date.today() + timedelta(days=offset)).isoformat()
   |             ^^^^^^^^^^^^
help: Use `datetime.datetime.now(tz=...).date()` instead

F401 [*] `pytest` imported but unused
 --> tests/test_loans.py:6:8
  |
4 | from contextlib import closing
5 |
6 | import pytest
  |        ^^^^^^
7 | from conftest import assert_error, day
  |
help: Remove unused import: `pytest`
  |
5 |
  - import pytest
6 | from conftest import assert_error, day
  |

DTZ011 `datetime.date.today()` used
  --> tests/test_platform.py:20:18
   |
18 |     "equipment_id": 1,
19 |     "member_email": "ann@example.test",
20 |     "start": str(date.today() + timedelta(days=10)),
   |                  ^^^^^^^^^^^^
21 |     "due": str(date.today() + timedelta(days=12)),
22 | }
   |
help: Use `datetime.datetime.now(tz=...).date()` instead

DTZ011 `datetime.date.today()` used
  --> tests/test_platform.py:21:16
   |
19 |     "member_email": "ann@example.test",
20 |     "start": str(date.today() + timedelta(days=10)),
21 |     "due": str(date.today() + timedelta(days=12)),
   |                ^^^^^^^^^^^^
22 | }
23 | RETURN = {"returned_on": LOAN["due"]}
   |
help: Use `datetime.datetime.now(tz=
... [4021 more characters]
````
</details>

**7. Bash** 
````
sed -i '/^import pytest$/{N;/from conftest/s/^import pytest\n//}' tests/test_loans.py && sed -i 's/    for path in ("\/equipment", "\/loans\/overdue", "\/members\/a@b\/statement"):/    for url in ("\/equipment", "\/loans\/overdue", "\/members\/a@b\/statement"):/; s/        assert client.get(path).status_code == 200$/        assert client.get(url).status_code == 200/' tests/test_platform.py
uvx ruff check . --ignore DTZ011; uvx ruff format --check .; uvx ruff --version; uv run pytest -q 2>&1 | tail -3
git stash push -q -- kitpool && mv kitpool/members.py /tmp/members.py && uv run pytest -q 2>&1 | tail -30; mv /tmp/members.py kitpool/members.py; git stash pop -q; git status --short; uv run pytest -q 2>&1 | tail -3
for t in test_returns.py::test_charge_rules test_returns.py::test_second_return_rejected test_returns.py::test_overdue_list test_members.py::test_statement; do uv run pytest -q tests/$t 2>&1 | tail -1; done; ursus check --strict; ursus fmt --check; echo $?
````
<details><summary>result, 3360 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
15 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
ruff 0.16.9
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
......................................                                   [100%]
38 passed in 3.31s
        overdue(10, 12)  # future
>       assert give_back(overdue(-9, -7)["id"], -2).status_code == 200  # returned late
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E        +    where <Response [404 Not Found]> = <function give_back.<locals>.post at 0x7fa09052c040>(6, -2)

tests/test_returns.py:112: AssertionError
=========================== short test summary info ============================
FAILED tests/test_members.py::test_statement - AssertionError: assert 404 == 200
FAILED tests/test_members.py::test_statement_for_address_with_slash - assert ...
FAILED tests/test_platform.py::test_writes_require_staff_key[/equipment-body0]
FAILED tests/test_platform.py::test_writes_require_staff_key[/equipment/1/retire-None]
FAILED tests/test_platform.py::test_writes_require_staff_key[/loans-body2] - ...
FAILED tests/test_platform.py::test_writes_require_staff_key[/loans/1/return-body3]
FAILED tests/test_platform.py::test_strict_input_rejected - AssertionError: {...
FAILED tests/test_returns.py::test_charge_rules[333-10-999] - assert 404 == 200
FAILED tests/test_returns.py::test_charge_rules[333-11-999] - assert 404 == 200
FAILED tests/test_returns.py::test_charge_rules[333-13-999] - assert 404 == 200
FAILED tests/test_returns.py::test_charge_rules[333-14-1499] - assert 404 == 200
FAILED tests/test_returns.py::test_charge_rules[333-15-1999] - assert 404 == 200
FAILED tests/test_returns.py::test_charge_rules[500-15-3000] - assert 404 == 200
FAILED tests/test_returns.py::test_charge_rules[1-16-9] - assert 404 == 200
FAILED tests/test_returns.py::test_charge_rules[0-400-0] - assert 404 == 200
FAILED tests/test_returns.py::test_charge_rules[1000000000-14-4500000000] 
... [860 more characters]
````
</details>

Code and tests are in place (38 pass, and the new tests fail without the source changes). I'm now writing the worklog and committing.


**8. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
# U3 worklog

- DOM-MEMBER / MEM-01: valid emails may contain "/" and are stripped of surrounding whitespace (incl. newlines), but neither node says how the path segment is matched. A plain `{email}` route 404s on "/", `{email:path}` 404s on a newline. Source: own reading of Starlette's behaviour. Did: registered a small match-anything path convertor in kitpool/members.py, with a test.
- Repository lint/type checks: the brief and skill refer to them, but none are configured (no ruff or type checker in pyproject.toml; only a .ruff_cache hints at ruff). Did: ran `uvx ruff check` / `ruff format --check`; no type check. ruff 0.16 without a config reports DTZ011 on `date.today()`, which DOM-OCCUPANCY requires, so ran with `--ignore DTZ011`. Minor.
EOF
git add -A && git commit -q -F - <<'EOF'
Add returns, charges, overdue list and member statement

POST /loans/{id}/return, GET /loans/overdue and
GET /members/{email}/statement. Shared loan test fixtures move to
tests/conftest.py.

Open decisions:
- The statement route matches any text, so addresses with "/" or surrounding newlines reach validation; alternative: plain path segment, 404 for those (MEM-01, DOM-MEMBER)
- total_charged_cents is summed in Python to avoid SQLite SUM overflow; alternative: SUM in SQL (MEM-01)
- No type check run, none is configured; alternative: add one (DEC-STACK)

Spec: LOAN-05, LOAN-06, LOAN-07, MEM-01
EOF
git log --stat -1 | tail -12; git status --short
````
<details><summary>result, 615 chars</summary>

````

 kitpool/loans.py       |  60 +++++++++++++++++++++++--
 kitpool/main.py        |   3 +-
 kitpool/members.py     |  43 ++++++++++++++++++
 tests/conftest.py      |  48 ++++++++++++++++++++
 tests/test_loans.py    |  49 +--------------------
 tests/test_members.py  |  44 +++++++++++++++++++
 tests/test_platform.py |  51 +++++++++++++++++++---
 tests/test_returns.py  | 116 +++++++++++++++++++++++++++++++++++++++++++++++++
 8 files changed, 357 insertions(+), 57 deletions(-)
````
</details>

I built returns with charges (LOAN-05), the second-return refusal (LOAN-06), the overdue list (LOAN-07) and the member statement (MEM-01), and committed them as one commit.

**What's in the code**
- `POST /loans/{id}/return` and `GET /loans/overdue` are in `kitpool/loans.py`.
- `GET /members/{email}/statement` is in the new `kitpool/members.py`.
- Tests are in `tests/test_returns.py` and `tests/test_members.py`. `tests/test_platform.py` now covers the new POST endpoint and inputs.
- The shared loan test helpers moved from `tests/test_loans.py` to `tests/conftest.py`.

**Checks**
- **Tests:** `uv run pytest` passes all 38, including the four tests the nodes name.
- **Before/after:** with the source reverted and the new tests kept, 20 tests failed.
- **Lint:** `ruff format --check` is clean. `ruff check` is clean only with `--ignore DTZ011`, which flags `date.today()`, and the spec requires that call.
- **Types:** I ran no type check, because the repository configures none.
- **Graph:** `ursus check --strict` reports 0 errors and 0 warnings, and `ursus fmt --check` passes.

**Spec:** I changed no nodes, and I know of no part of the spec I didn't follow.

**One gap I filled:** the spec doesn't say how the email in the statement URL is matched. Valid addresses can contain `/`, and surrounding newlines should be stripped, but a normal path segment would answer 404 for these. The statement route therefore accepts any text and leaves it to email validation.

I recorded that gap and the missing lint setup in `/work/handoff/worklog.md`, which is outside the repository. The commit message lists the open decisions.
