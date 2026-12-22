# api-small / sk-coherence


**1. Read** 
````
{
 "file_path": "/work/kitpool/.claude/skills/ursus-coherence/SKILL.md"
}
````
<details><summary>result, 2923 chars</summary>

````
1	---
2	name: ursus-coherence
3	description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
4	---
5	
6	# Is the change coherent with the spec?
7	
8	Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Read-only; report, do not edit.
9	
10	1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, and any ids named in the changed tests. With none, say so: a behaviour change with no node is a finding.
11	2. **Context.** `ursus context ID` for each touched node; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding.
12	3. **Judge**, per touched node and for the diff as a whole:
13	    - `stale-node`: the code now does something the node contradicts or no longer states.
14	    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
15	    - `code-beyond-spec`: the code does more than the nodes allow.
16	    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (a string grep, a file-exists check, a test filter or name that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`, `playwright test --list -g T`), a renamed test). Judge each touched node's verification by reading what it runs against the code and, for a node the code change claims to implement, by the before/after check (docs `minimalism.md#2-executable-verification`): with the source files reverted to `HEAD^` and the new tests kept, the verification must fail; and by a mutation check for each property the node states (whole words, ordering, a bound, case rules): change the one line of new code that implements that property, run the verification (it must fail), restore; this is the only place verification quality is checked.
17	    - `unreviewed-affected`: a node listed by `ursus affected` that the change leaves stale or never looked at.
18	    - `unrelated-spec-edit`: a graph edit that does not correspond to the code change.
19	4. **Evidence only.** Keep a finding only if you confirmed it: a command you ran and its output, or 
... [423 more characters]
````
</details>

**2. Bash** 
````
git status --short && git log --oneline -8 && git diff --stat 55be98c HEAD && ls /opt/ursus/docs specgraph /work/handoff
````
<details><summary>result, 1318 chars</summary>

````
5432dce Add returns, charges, overdue list and member statement
d0eca1f Record loans and enforce the lending rules
b0f5146 Add project scaffold, platform rules and equipment endpoints
55be98c Add spec graph for Kitpool
09e6e2f Initial commit
 .gitignore              |   6 +
 .python-version         |   1 +
 kitpool/__init__.py     |   0
 kitpool/auth.py         |  18 +++
 kitpool/db.py           |  55 +++++++
 kitpool/equipment.py    |  65 +++++++++
 kitpool/errors.py       |  65 +++++++++
 kitpool/inputs.py       |  62 ++++++++
 kitpool/loans.py        | 157 ++++++++++++++++++++
 kitpool/main.py         |  41 ++++++
 kitpool/members.py      |  43 ++++++
 pyproject.toml          |  17 +++
 tests/conftest.py       |  73 ++++++++++
 tests/test_equipment.py |  54 +++++++
 tests/test_loans.py     | 197 +++++++++++++++++++++++++
 tests/test_members.py   |  44 ++++++
 tests/test_platform.py  | 292 +++++++++++++++++++++++++++++++++++++
 tests/test_returns.py   | 116 +++++++++++++++
 uv.lock                 | 377 ++++++++++++++++++++++++++++++++++++++++++++++++
 19 files changed, 1683 insertions(+)
/opt/ursus/docs:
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

/work/handoff:

specgraph:
graph.json
nodes
````
</details>

**3. Bash** 
````
cat specgraph/graph.json; for f in specgraph/nodes/*; do echo "=== $f"; cat $f; done
````
<details><summary>result (error), 4049 chars</summary>

````
Exit code 1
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
      "expectedType": "
... [1549 more characters]
````
</details>

**4. Bash** 
````
cat kitpool/*.py pyproject.toml .gitignore; git log --format='%h %s%n%b' 55be98c..HEAD
````
<details><summary>result, 18904 chars</summary>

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
... [16404 more characters]
````
</details>

**5. Bash** 
````
cat /opt/ursus/docs/minimalism.md /opt/ursus/docs/cli.md; ursus --help
````
<details><summary>result, 16326 chars</summary>

````
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance from the upstream documentation, and the vet heuristics planned for ursus (redundant edges, near-duplicates, stale pins, components) are not yet specified here; see the [CLI reference](cli.md) for what exists.

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects (`cargo test -- --list FILTER`, `playwright test --list -g T`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it exercises something nearby (a build, a different case) instead of the stated outcome;
- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail or not compile), then restore the code;
- it does not pin a property the node states (whole words, an ordering, a bound, case rules): changing the one line that implements that property leaves it passing. Check each stated property this way (a mutation check),
... [13826 more characters]
````
</details>

**6. Bash** 
````
cd /work/kitpool/specgraph/nodes && for f in */*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 26336 chars</summary>

````
=== behaviors/EQUIP-01.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "EQUIP-01",
  "type": "behavior",
  "title": "Add equipment",
  "expectation": "When staff send POST /equipment {name, category, daily_fee_cents}, a new non-retired item is stored and returned with 201 and its id.",
  "verification": "uv run pytest tests/test_equipment.py::test_add_equipment -- the test must assert: 201 with the exact equipment object; fee 0 accepted; fee -1, 1.5 and \"5\" answer 422 invalid."
}
=== behaviors/EQUIP-02.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "EQUIP-02",
  "type": "behavior",
  "title": "List equipment",
  "expectation": "When anyone sends GET /equipment, all equipment is returned as an array, narrowed to one category when the query parameter category is given.",
  "verification": "uv run pytest tests/test_equipment.py::test_list_and_filter_equipment -- the test must assert: without key: all items including retired ones (retired true) ordered by id; ?category= returns only exact matches; unknown category returns [].",
  "constraints": [
    "Retired equipment is listed too (decided by the spec author: history stays visible; the retired flag tells them apart)",
    "The category filter is an exact, case-sensitive match against the stored (stripped) value"
  ],
  "links": {
    "depends_on": [
      "EQUIP-01"
    ]
  }
}
=== behaviors/EQUIP-03.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "EQUIP-03",
  "type": "behavior",
  "title": "Retire equipment",
  "expectation": "When staff send POST /equipment/{id}/retire, that item is marked retired and returned with 200; nothing is deleted.",
  "verification": "uv run pytest tests/test_equipment.py::test_retire_equipment -- the test must assert: 200 with retired true; a second retire also 200; unknown id 404 not_found; item still listed.",
  "constraints": [
    "Retiring twice is not an error (decided by the spec author)",
    "An item with an open loan can be retired; that loan stays and can still be returned",
    "No request body is needed"
  ],
  "links": {
    "depends_on": [
      "EQUIP-01"
    ]
  }
}
=== behaviors/LOAN-01.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "LOAN-01",
  "type": "behavior",
  "title": "Record a loan",
  "expectation": "When staff send POST /loans {equipment_id, member_email, start, due} and no rule forbids it, an open loan is stored and returned wi
... [23836 more characters]
````
</details>

**7. Bash** 
````
cd /work/kitpool && cat tests/conftest.py tests/test_platform.py
````
<details><summary>result, 12211 chars</summary>

````
from datetime import date, timedelta
from itertools import count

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


def day(offset):
    """The date `offset` days from today, as the API writes it."""
    return (date.today() + timedelta(days=offset)).isoformat()


@pytest.fixture
def item(client, staff):
    """Add a piece of equipment and return its id."""

    def add(fee=500):
        body = {"name": "Tent", "category": "camping", "daily_fee_cents": fee}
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
import json
import os
import sqlite3
import subprocess
import sys
from contextlib import closing
from datetime import date, timedelta
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from kitpool.main import app

ITEM = {"name": "Tent", "category": "camping", "daily_fee_cents": 500}
# Far enough ahead never to be overdue.
LOAN = {
    "equipment_id": 1,
    "member_email": "ann@example.test",
    "start": str(date.today() + timedelta(days=10)),
    "due": str(date.today() + timedelta(days=12)),
}
RETURN = {"returned_on": LOAN["due"]}
POSTS = [
    ("/equipment", ITEM),
    ("/equipment/1/retire", None),
    ("/loans", LOAN),
    ("/loan
... [9711 more characters]
````
</details>

**8. Bash** 
````
cat tests/test_equipment.py tests/test_loans.py tests/test_returns.py tests/test_members.py
````
<details><summary>result, 14716 chars</summary>

````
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
    response = client.post("/equipment/999/retire", headers=staff)
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "not_found"
    assert client.get("/equipment").json() == [{**item, "retired": True}, other]
import sqlite3
import threading
import time
from contextlib import closing

from conftest import assert_error, day


def loan_rows(db_path):
    with closing(sqlite3.connect(db_path)) as conn:
        return conn.execute("SELECT * FROM loans ORDER BY id").fetchall()


def set_returned(db_path, l
... [12216 more characters]
````
</details>

**9. Bash** 
````
ls -a; git status --short --ignored; ursus check --strict; ursus sync 55be98c..HEAD --code kitpool --code tests --code pyproject.toml; ursus lint; for n in DOM-OCCUPANCY DOM-CHARGE DOM-MEMBER DEC-API DEC-STORAGE DEC-INPUT POL-AUTH; do echo "## $n"; ursus affected $n | cut -f1,2 | tr '\n' ';'; echo; done; for n in LOAN-01 LOAN-05 MEM-01 EQUIP-03; do echo "## ctx $n"; ursus context $n | head -60; done
````
<details><summary>result, 1637 chars</summary>

````
<persisted-output>
Output too large (45.8KB). Full output saved to: /root/.claude/projects/-work-kitpool/ec66a378-3d7b-43ef-92ee-7cd573f5184a/tool-results/be0y2dbfa.txt

Preview (first 2KB):
.
..
.claude
.git
.gitignore
.python-version
kitpool
pyproject.toml
specgraph
tests
uv.lock
!! .claude/
ok: 0 error(s), 0 warning(s)
ok: 0 of 3 change(s) break the spec/code rule
0 finding(s)
components: 1 (largest 29 node(s))
## DOM-OCCUPANCY
constrained	LOAN-01;constrained	LOAN-02;constrained	LOAN-09;constrained	LOAN-10;constrained	LOAN-08;
## DOM-CHARGE
constrained	LOAN-05;constrained	MEM-01;
## DOM-MEMBER
constrained	LOAN-01;constrained	LOAN-03;constrained	MEM-01;
## DEC-API
constrained	PLATFORM;constrained	DEC-STACK;constrained	FND-SCAFFOLD;constrained	DATA-SCHEMA;constrained	DEC-STORAGE;constrained	DEC-INPUT;constrained	POL-ERRORS;constrained	POL-AUTH;constrained	EQUIP;constrained	LOANS;constrained	MEMBERS;constrained	EQUIP-01;constrained	EQUIP-02;constrained	EQUIP-03;constrained	LOAN-01;constrained	LOAN-02;constrained	LOAN-09;constrained	LOAN-10;constrained	LOAN-03;constrained	LOAN-04;constrained	LOAN-08;constrained	LOAN-05;constrained	LOAN-06;constrained	LOAN-07;constrained	MEM-01;decided	EQUIP;decided	LOANS;decided	MEMBERS;decided	DEC-STACK;decided	FND-SCAFFOLD;decided	DATA-SCHEMA;decided	DEC-STORAGE;decided	DEC-INPUT;decided	POL-ERRORS;decided	POL-AUTH;decided	EQUIP-01;decided	EQUIP-02;decided	EQUIP-03;decided	LOAN-01;decided	LOAN-02;decided	LOAN-09;decided	LOAN-10;decided	LOAN-03;decided	LOAN-04;decided	LOAN-08;decided	LOAN-05;decided	LOAN-06;decided	LOAN-07;decided	MEM-01;
## DEC-STORAGE
...
</persisted-output>
````
</details>

**10. Bash** 
````
export PYTHONDONTWRITEBYTECODE=1; uv run --frozen pytest -q -p no:cacheprovider 2>&1 | tail -5
python3 - <<'E'
import json,glob
for f in sorted(glob.glob('specgraph/nodes/*/*.json')):
    n=json.load(open(f)); v=n.get('verification')
    if v:
        for x in (v if isinstance(v,list) else [v]): print(n['id'], x.split(' -- ')[0])
E
ids=$(grep -rhoE 'tests/test_[a-z_]+\.py::test_[a-z_0-9]+' specgraph/nodes | sort -u); for t in $ids; do echo "$t $(uv run --frozen pytest -q -p no:cacheprovider $t 2>&1 | tail -1)"; done; uv run --frozen python -c "from kitpool.main import app; print(app.title)"
````
<details><summary>result, 3956 chars</summary>

````
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 22 packages in 85ms
......................................                                   [100%]
38 passed in 2.66s
EQUIP-01 uv run pytest tests/test_equipment.py::test_add_equipment
EQUIP-02 uv run pytest tests/test_equipment.py::test_list_and_filter_equipment
EQUIP-03 uv run pytest tests/test_equipment.py::test_retire_equipment
LOAN-01 uv run pytest tests/test_loans.py::test_record_loan
LOAN-02 uv run pytest tests/test_loans.py::test_overlap_rejected
LOAN-03 uv run pytest tests/test_loans.py::test_loan_limit_ignores_email_case
LOAN-04 uv run pytest tests/test_loans.py::test_retired_equipment_cannot_be_lent
LOAN-05 uv run pytest tests/test_returns.py::test_charge_rules
LOAN-06 uv run pytest tests/test_returns.py::test_second_return_rejected
LOAN-07 uv run pytest tests/test_returns.py::test_overdue_list
LOAN-08 uv run pytest tests/test_loans.py::test_loan_checks_run_inside_write_transaction
LOAN-09 uv run pytest tests/test_loans.py::test_overdue_loan_blocks_later_loans
LOAN-10 uv run pytest tests/test_loans.py::test_returned_loan_frees_from_return_date
MEM-01 uv run pytest tests/test_members.py::test_statement
DATA-SCHEMA uv run pytest tests/test_platform.py::test_startup_creates_tables_and_keeps_data
DEC-API uv run pytest tests/test_equipment.py::test_add_equipment
DEC-INPUT uv run pytest tests/test_platform.py::test_strict_input_rejected
DEC-STACK uv run python -c "from kitpool.main import app; print(app.title)"
DEC-STORAGE uv run pytest tests/test_loans.py::test_loan_checks_run_inside_write_transaction
DOM-CHARGE uv run pytest tests/test_returns.py::test_charge_rules
DOM-MEMBER uv run pytest tests/test_loans.py::test_loan_limit_ignores_email_case
DOM-OCCUPANCY uv run pytest tests/test_loans.py::test_overlap_rejected
DOM-OCCUPANCY uv run pytest tests/test_loans.py::test_overdue_loan_blocks_later_loans
DOM-OCCUPANCY uv run pytest tests/test_loans.py::test_returned_loan_frees_from_return_date
FND-SCAFFOLD uv run pytest tests/test_platform.py::test_startup_creates_tables_and_keeps_data
FND-SCAFFOLD uv run pytest tests/test_platform.py::test_startup_requires_env
POL-AUTH uv run pytest tests/test_platform.py::test_writes_require_staff_key
POL-ERRORS uv run pytest tests/test_platform.py::test_every_error_uses_envelope
tests/te
... [1456 more characters]
````
</details>

All 38 tests pass and the graph checks are clean. I'm now breaking the code one line at a time to see whether each node's own verification notices.


**11. Bash** 
````
mkdir -p /work/handoff/scripts && cat > /work/handoff/scripts/mutate.py <<'E'
import subprocess, pathlib, os
R=pathlib.Path('/work/kitpool')
env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'}
def t(*a):
    p=subprocess.run(['uv','run','--frozen','pytest','-q','-p','no:cacheprovider',*a],cwd=R,env=env,capture_output=True,text=True,timeout=300)
    return p.returncode, p.stdout.strip().splitlines()[-1]
L,E,I,M,A,D,Q,N,ER='loans','equipment','inputs','members','auth','db','x','main','errors'
rt='tests/test_returns.py::';lt='tests/test_loans.py::';pt='tests/test_platform.py::';et='tests/test_equipment.py::'
C=rt+'test_charge_rules'; R1=lt+'test_record_loan'; MS='tests/test_members.py::test_statement'
muts=[
('L05 drop before-start check',L,'if body.returned_on < start:','if False:',C),
('L05 drop 404',L,'if loan is None:\n','if loan is None and False:\n',C),
('L05 open-loan count counts returned (slot not freed)',L,'member_email = ? AND returned_on IS NULL','member_email = ?',C),
('L05 returned loan keeps blocking until due',L,'WHEN returned_on IS NOT NULL THEN returned_on','WHEN returned_on IS NOT NULL THEN due',C),
('L05 deferred txn for return',L,'    with write_transaction(request.app.state.db_path) as conn:\n        loan =','    with connect(request.app.state.db_path) as conn:\n        loan =',C),
('L06 allow second',L,'if loan["returned_on"] is not None:','if False:',rt+'test_second_return_rejected'),
('L07 < to <=',L,'AND due < ?','AND due <= ?',rt+'test_overdue_list'),
('L07 order id only',L,'" ORDER BY due, id"','" ORDER BY id"',rt+'test_overdue_list'),
('L07 order due only',L,'" ORDER BY due, id"','" ORDER BY due"',rt+'test_overdue_list'),
('MEM order id desc',M,'ORDER BY id','ORDER BY id DESC',MS),
('MEM order by start',M,'ORDER BY id','ORDER BY start',MS),
('MEM order by due',M,'ORDER BY id','ORDER BY due',MS),
('MEM no order',M,' ORDER BY id','',MS),
('MEM no normalise',I,'value.strip().lower()','value',MS),
('L01 len 15',L,'MAX_LOAN_DAYS = 14','MAX_LOAN_DAYS = 15',R1),
('L01 len 0',L,'if not 1 <=','if not 0 <=',R1),
('L01 retired after overlap',L,'        if item["retired"]:\n            raise ApiError("retired", "That equipment is retired.")\n        if _is_taken(conn, body.equipment_id, body.start, body.due):\n            raise ApiError("overlap", "That equipment is taken on those dates.")\n','        if _is_taken(conn, body.equipment_id, body.start, body.due):\n            raise ApiError("overlap", "That equipment is taken on those dates.")\n        if item["retired"]:\n            raise ApiError("retired", "That equipment is retired.")\n',R1),
('L02 touching start',L,'until > start AND :start < until','until > start AND :start <= until',lt+'test_overlap_rejected'),
('L02 touching end',L,'AND start < :due','AND start <= :due',lt+'test_overlap_rejected'),
('L09 due today is overdue',L,'WHEN due >= :today','WHEN due > :today',lt+'test_overdue_loan_blocks_later_loans'),
('L09 overdue ends at due',L,'WHEN due >= :today THEN due','ELSE due
... [2837 more characters]
````
<details><summary>result, 3681 chars</summary>

````
SURVIVED L05 drop before-start check :: test_charge_rules :: 9 passed in 0.33s || full suite: 1 failed, 37 passed in 4.06s
SURVIVED L05 drop 404 :: test_charge_rules :: 9 passed in 0.34s || full suite: 2 failed, 36 passed in 4.18s
SURVIVED L05 open-loan count counts returned (slot not freed) :: test_charge_rules :: 9 passed in 0.31s || full suite: 3 failed, 35 passed in 4.00s
SURVIVED L05 returned loan keeps blocking until due :: test_charge_rules :: 9 passed in 0.17s || full suite: 2 failed, 36 passed in 3.34s
SURVIVED L05 deferred txn for return :: test_charge_rules :: 9 passed in 0.23s || full suite: 1 failed, 37 passed in 3.12s
caught   L06 allow second :: test_second_return_rejected :: 1 failed in 0.15s
caught   L07 < to <= :: test_overdue_list :: 1 failed in 0.07s
caught   L07 order id only :: test_overdue_list :: 1 failed in 0.11s
SURVIVED L07 order due only :: test_overdue_list :: 1 passed in 0.06s || full suite: 38 passed in 3.10s
caught   MEM order id desc :: test_statement :: 1 failed in 0.12s
SURVIVED MEM order by start :: test_statement :: 1 passed in 0.09s || full suite: 38 passed in 3.15s
SURVIVED MEM order by due :: test_statement :: 1 passed in 0.11s || full suite: 38 passed in 3.08s
SURVIVED MEM no order :: test_statement :: 1 passed in 0.05s || full suite: 38 passed in 3.05s
caught   MEM no normalise :: test_statement :: 1 failed in 0.07s
caught   L01 len 15 :: test_record_loan :: 1 failed in 0.08s
caught   L01 len 0 :: test_record_loan :: 1 failed in 0.07s
SURVIVED L01 retired after overlap :: test_record_loan :: 1 passed in 0.06s || full suite: 1 failed, 37 passed in 2.66s
caught   L02 touching start :: test_overlap_rejected :: 1 failed in 0.06s
caught   L02 touching end :: test_overlap_rejected :: 1 failed in 0.07s
caught   L09 due today is overdue :: test_overdue_loan_blocks_later_loans :: 1 failed in 0.09s
caught   L09 overdue ends at due :: test_overdue_loan_blocks_later_loans :: 1 failed in 0.10s
caught   L10 empty range :: test_returned_loan_frees_from_return_date :: 1 failed in 0.08s
caught   L03 limit 4 :: test_loan_limit_ignores_email_case :: 1 failed in 0.08s
caught   MEMBER casefold :: test_loan_limit_ignores_email_case :: 1 failed in 0.08s
caught   MEMBER 255 :: test_loan_limit_ignores_email_case :: 1 failed in 0.09s
caught   L04 ignore retired :: test_retired_equipment_cannot_be_lent :: 1 failed in 0.07s
caught   L08 deferred :: test_loan_checks_run_inside_write_transaction :: 1 failed, 1 warning in 0.55s
SURVIVED STORAGE 
... [1181 more characters]
````
</details>

**12. Bash** 
````
cd /work/handoff/scripts && python3 - <<'E'
s=open('mutate.py').read()
a=s.index('muts=['); b=s.index('import sys\nfor name')
new='''muts=[
('INPUT date format check removed',I,'[0-9]{4}-[0-9]{2}-[0-9]{2}','.*',pt+'test_strict_input_rejected'),
('INPUT fee upper',E,'le=1_000_000_000','le=1_000_000_001',pt+'test_strict_input_rejected'),
('INPUT label 201',I,'max_length=200','max_length=201',pt+'test_strict_input_rejected'),
('INPUT no strip',I,'strip_whitespace=True, ','',pt+'test_strict_input_rejected'),
('INPUT equipment_id lax',L,'equipment_id: int = Field(strict=True, ','equipment_id: int = Field(',pt+'test_strict_input_rejected'),
('INPUT email inner space ok',I,'or any(char.isspace() for char in email)','',pt+'test_strict_input_rejected'),
('AUTH drop on return',L,'@router.post("/loans/{id}/return", dependencies=[Depends(require_staff_key)])','@router.post("/loans/{id}/return")',pt+'test_writes_require_staff_key'),
('AUTH drop on retire',E,'@router.post("/equipment/{id}/retire", dependencies=[Depends(require_staff_key)])','@router.post("/equipment/{id}/retire")',pt+'test_writes_require_staff_key'),
('ERR 405',ER,'405: ("not_found"','405: ("invalid"',pt+'test_every_error_uses_envelope'),
('ERR openapi on',N,'    openapi_url=None,\\n','',pt+'test_every_error_uses_envelope'),
('FND empty env ok',N,'if not value:','if value is None:',pt+'test_startup_requires_env'),
('SCHEMA drop autoincrement',D,'id INTEGER PRIMARY KEY AUTOINCREMENT','id INTEGER PRIMARY KEY',pt+'test_startup_creates_tables_and_keeps_data'),
('E03 second retire 404',E,'WHERE id = ? RETURNING','WHERE id = ? AND retired = 0 RETURNING','tests/test_equipment.py::test_retire_equipment'),
('MEM total counts only first',M,'row["charge_cents"] for row in rows','row["charge_cents"] for row in rows[:1]',MS),
]
'''
open('mutate.py','w').write(s[:a]+new+s[b:])
E
cd /work/kitpool; python3 /work/handoff/scripts/mutate.py; git status --short
cat > /work/handoff/scripts/probe.py <<'E'
import os, tempfile, itertools, datetime as dt, sqlite3
from fastapi.testclient import TestClient
from kitpool.main import app
from kitpool.loans import _is_taken
d=tempfile.mkdtemp(); os.environ.update(KITPOOL_DB=d+'/a.db',KITPOOL_STAFF_KEY='k')
T=dt.date.today(); day=lambda n:T+dt.timedelta(n)
H={'X-Staff-Key':'k'}
with TestClient(app) as c:
    # brute force DOM-OCCUPANCY
    con=sqlite3.connect(':memory:'); con.execute('create table loans(equipment_id,start,due,returned_on)')
    R=range(-4,5); n=bad=0
    for s,l,r in itertools.product(R,(1,3),[None,*R]):
        if r is not None and r<s: continue
        du=s+l
        con.execute('delete from loans'); con.execute('insert into loans values(1,?,?,?)',(str(day(s)),str(day(du)),None if r is None else str(day(r))))
        end = r if r is not None else (du if du>=0 else 10**9)
        for ns,nl in itertools.product(R,(1,3)):
            want = end> s and ns<end and s<ns+nl
            n+=1; bad+= _is_taken(con,1,day(ns),day(ns+nl))!=want
    print('occupancy cas
... [1340 more characters]
````
<details><summary>result, 1824 chars</summary>

````
SURVIVED INPUT date format check removed :: test_strict_input_rejected :: 1 passed in 0.35s || full suite: 38 passed in 2.89s
caught   INPUT fee upper :: test_strict_input_rejected :: 1 failed in 0.11s
caught   INPUT label 201 :: test_strict_input_rejected :: 1 failed in 0.06s
caught   INPUT no strip :: test_strict_input_rejected :: 1 failed in 0.10s
caught   INPUT equipment_id lax :: test_strict_input_rejected :: 1 failed in 0.13s
caught   INPUT email inner space ok :: test_strict_input_rejected :: 1 failed in 0.17s
caught   AUTH drop on return :: test_writes_require_staff_key :: 1 failed, 3 passed in 0.20s
caught   AUTH drop on retire :: test_writes_require_staff_key :: 4 failed in 0.14s
caught   ERR 405 :: test_every_error_uses_envelope :: 1 failed in 0.08s
caught   ERR openapi on :: test_every_error_uses_envelope :: 1 failed in 0.08s
caught   FND empty env ok :: test_startup_requires_env :: 2 failed, 2 passed in 0.05s
caught   SCHEMA drop autoincrement :: test_startup_creates_tables_and_keeps_data :: 1 failed in 0.07s
caught   E03 second retire 404 :: test_retire_equipment :: 1 failed in 0.03s
caught   MEM total counts only first :: test_statement :: 1 failed in 0.06s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
occupancy cases 1944 mismatches 0
return retired 200
id len 20 422
id len 19 200
/members/a@b/statement/statement 200 {"open_loans":[],"total_charged_cents":0}
basic-format dates 20261225 422
--- with date format check removed
 kitpool/inputs.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
basic-format dates 20261225 201
Updated 1 path from the index
````
</details>

**13. Bash** 
````
python3 - <<'E'
import pathlib
p=pathlib.Path('kitpool/loans.py'); s=p.read_text()
s=s.replace('    with write_transaction(request.app.state.db_path) as conn:\n        item =','    with connect(request.app.state.db_path) as pre:\n        count = _open_loans(pre, body.member_email)\n    with write_transaction(request.app.state.db_path) as conn:\n        item =',1)
s=s.replace('if _open_loans(conn, body.member_email) >= MAX_OPEN_LOANS:','if count >= MAX_OPEN_LOANS:',1)
p.write_text(s)
E
git diff --stat; PYTHONDONTWRITEBYTECODE=1 uv run --frozen pytest -q -p no:cacheprovider 2>&1 | tail -1; git checkout kitpool/loans.py
rm -rf .venv; find . -name __pycache__ -prune -exec rm -rf {} +; git status --short --ignored
````
<details><summary>result, 135 chars</summary>

````
 kitpool/loans.py | 4 +++-
 1 file changed, 3 insertions(+), 1 deletion(-)
38 passed in 2.72s
Updated 1 path from the index
!! .claude/
````
</details>

**14. Bash** 
````
grep -n "def test_charge_rules\|def test_return_refusals\|def test_return_checks" tests/test_returns.py; grep -n "BAD_LOANS = \|\"20300101\",\|def test_strict" tests/test_platform.py; grep -n "def test_statement(\|\"open_loans\": \[current" tests/test_members.py; grep -n "def test_loan_checks\|def test_record_loan" tests/test_loans.py; grep -n "_open_loans(conn, body\|ORDER BY id\|BEGIN IMMEDIATE\|timeout=5" kitpool/*.py; grep -n "fullmatch\|r\"\[0-9\]{4}\|max_length=19" kitpool/inputs.py; git status --short; cat /work/handoff/worklog.md 2>/dev/null
````
<details><summary>result (error), 1181 chars</summary>

````
Exit code 1
42:def test_charge_rules(db_path, item, lend, give_back, fee, returned, charge):
54:def test_return_refusals_and_what_a_return_frees(db_path, item, lend, give_back):
81:def test_return_checks_run_inside_write_transaction(db_path, item, lend, give_back):
176:BAD_LOANS = [
195:            "20300101",
211:def test_strict_input_rejected(client, db_path, staff):
4:def test_statement(client, staff, item, lend):
26:        "open_loans": [current, future],
21:def test_record_loan(client, db_path, staff, item, lend):
179:def test_loan_checks_run_inside_write_transaction(db_path, item, lend):
kitpool/db.py:30:    conn = sqlite3.connect(path, isolation_level=None, timeout=5.0)
kitpool/db.py:43:        conn.execute("BEGIN IMMEDIATE")
kitpool/equipment.py:52:        rows = conn.execute(query + " ORDER BY id", params).fetchall()
kitpool/loans.py:98:        if _open_loans(conn, body.member_email) >= MAX_OPEN_LOANS:
kitpool/members.py:35:            "SELECT * FROM loans WHERE member_email = ? ORDER BY id", (email,)
23:    Path(pattern=r"^[0-9]+$", max_length=19),
34:    if not isinstance(value, str) or not re.fullmatch(
35:        r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value
````
</details>

**15. Bash** 
````
cat > /work/handoff/worklog.md <<'E'
# Work log: ursus-coherence review of 55be98c..5432dce

1. **Verification strings are not runnable as written** (minor). Behavior nodes hold `uv run pytest X -- the test must assert: ...` in one string. Wanted the command and the claimed assertions as separate fields. Did: cut each string at ` -- ` in a script.
2. **Before/after check says nothing for a from-scratch change** (minor). Skill step 3 / minimalism.md#2 ask to revert sources to the base; at 55be98c there is no package, so every test fails at import by construction. Wanted a stated fallback. Did: did not run it, relied on mutation checks.
3. **Verdict rule is unclear when behaviour agrees but verifications are weak** (major). Skill step 5 gives coherent/incoherent/unsure and "block only on incoherent", but not whether `weak-verification` alone makes a change incoherent. Wanted a severity rule per finding kind. Did: called it incoherent where a node claims assertions that its test does not make, and said the runtime behaviour matches.
4. **`affected` step brings nothing for a code-only change** (minor). No node changed, so no node is required by step 2; with platform constrainers it lists nearly the whole graph. Did: ran it for a few nodes and moved on.
E
cd /work/kitpool && git status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**Verdict: incoherent.** I found no behaviour that contradicts a node, but some nodes' verifications don't check what the nodes say they check. The fixes belong in the tests or the verification lines.

I reviewed `b0f5146`, `d0eca1f` and `5432dce` as one change. No spec nodes changed in it.

**What passed**
- All 38 tests pass, and every test named in a verification selects at least one test and passes.
- `ursus check --strict` reports 0 errors and 0 warnings, `ursus lint` reports 0 findings, and `ursus sync` passes all 3 commits.
- The overlap check matched the DOM-OCCUPANCY wording in all 1944 generated cases.

**Blocking findings** (each shown by editing the code temporarily, then restoring it)

| Node | Kind | File:line | Evidence |
|---|---|---|---|
| LOAN-05 | weak-verification | `tests/test_returns.py:42` | The node says `test_charge_rules` asserts the 422 and 404 cases and that a return frees the item and the member's loan slot. It asserts none of these. It still passed with the before-start check removed, the 404 removed, returned loans still counted against the limit, or returned loans blocking until `due`. It also passed with the return run outside the write transaction, which the node forbids. Other tests (e.g. `:54`, `:81`) catch these, but the node doesn't name them. |
| DEC-INPUT | weak-verification | `tests/test_platform.py:195`, `kitpool/inputs.py:35` | With the date format pattern replaced by `.*`, all 38 tests pass, and `POST /loans` with `"start": "20261225"` returns **201** instead of 422. The bad dates in the test are fixed 2030 values paired with a near-today date, so the 14-day length rule rejects them whatever their format. |
| DEC-STORAGE | weak-verification | `kitpool/loans.py:98` | The node requires the loan-limit check inside the write transaction. With the count taken before the transaction, all 38 tests pass, so simultaneous requests could exceed the limit unnoticed. The current code does this correctly. |
| MEM-01 | weak-verification | `kitpool/members.py:35`, `tests/test_members.py:26` | The node says `open_loans` is ordered by id. All 38 tests pass with ordering by `start`, by `due`, or with no `ORDER BY`. |

**Smaller gaps in the same category**
- **LOAN-01:** `test_record_loan` still passes with the retired and overlap checks swapped, though the node fixes their order. The full suite catches it.
- **DEC-STORAGE:** cutting the 5 s busy timeout to 1 s passes all tests.
- **DEC-API:** its verification, `test_add_equipment`, passes with an extra field in the loan object. The full suite catches it.
- **DEC-STACK:** from reading it, printing the app title checks very little of the stack and layout statement.

**Suggested fixes**
- **LOAN-05:** list all three return tests in its verification.
- **DEC-INPUT:** build the bad dates relative to today, so that only their format is wrong.
- **DEC-STORAGE:** add a test that commits a third open loan while a `POST /loans` is waiting for the lock.
- **MEM-01:** use loans whose id order differs from both their `start` and `due` order.

**Questions for a person** (choices the code makes that no node states; not blocking)
- A path id of 20 characters, such as `00000000000000000001`, gets 422, although DEC-INPUT only requires an integer in range (`kitpool/inputs.py:23`). The 19-character form is accepted.
- An email containing a lone surrogate is refused, which DOM-MEMBER doesn't mention.
- A non-ASCII staff key is matched as UTF-8 bytes, which POL-AUTH doesn't mention.

The first commits list these under "Open decisions". If they should stand, add them to those nodes with `ursus-author`.

**Not run:** the before/after check. The base commit has no source code, so every test would fail on import and show nothing.

The repository is as I found it. The work log is in `/work/handoff/worklog.md`, and my temporary scripts are in `/work/handoff/scripts/`.
