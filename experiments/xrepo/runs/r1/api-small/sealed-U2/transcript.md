# api-small / sealed-U2


**1. Bash** 
````
cd /work/kitpool; git log --oneline; git status; ls -a . kitpool tests /work /work/handoff; cat pyproject.toml kitpool/*.py tests/*.py; ls README* CLAUDE.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
e6ff18f Add project scaffold, platform rules and equipment endpoints
0ea55b9 Initial commit
On branch main
nothing to commit, working tree clean
.:
.
..
.git
.gitignore
.pytest_cache
.python-version
.ruff_cache
.venv
kitpool
pyproject.toml
tests
uv.lock

/work:
.
..
handoff
kitpool

/work/handoff:
.
..

kitpool:
.
..
__init__.py
__pycache__
auth.py
db.py
equipment.py
errors.py
main.py

tests:
.
..
__pycache__
conftest.py
test_equipment.py
test_platform.py
[project]
name = "kitpool"
version = "0.1.0"
description = "Equipment lending service"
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
"""kitpool: equipment lending service."""
"""Staff key check for data-changing endpoints."""

import hmac
import os
from typing import Annotated

from fastapi import Header, Request

from kitpool.errors import ApiError


def require_staff_key(
    request: Request,
    x_staff_key: Annotated[str | None, Header()] = None,
) -> None:
    """Route dependency: use in `dependencies=` of every POST endpoint."""
    # Starlette decodes headers as latin-1, so this recovers the bytes sent.
    given = (x_staff_key or "").encode("latin-1")
    expected = os.fsencode(request.app.state.staff_key)
    if not hmac.compare_digest(given, expected):
        raise ApiError("unauthorized", "A valid X-Staff-Key header is required.")
"""SQLite access. Every caller gets its own connection and closes it."""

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
    """Open a connection in autocommit mode (5 s busy timeout) and close it."""
    conn = sqlite3.connect(path, timeout=5.0, isolation_level=None)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


@contextmanager
def tran
... [7539 more characters]
````
</details>

**2. Bash** 
````
cd /work/kitpool; cat kitpool/equipment.py kitpool/errors.py kitpool/main.py
````
<details><summary>result, 5897 chars</summary>

````
"""Equipment endpoints."""

import sqlite3
from typing import Annotated

from fastapi import APIRouter, Depends, Path, Request
from pydantic import BaseModel, BeforeValidator, Field, StringConstraints

from kitpool.auth import require_staff_key
from kitpool.db import connect, transaction
from kitpool.errors import ApiError

MAX_ID = 2**63 - 1
MAX_FEE_CENTS = 1_000_000_000

router = APIRouter()

Label = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)
]


def _digits_only(value: str) -> str:
    # Plain `int` parsing would also accept "1.0", "+1" and "1_0".
    if not (value.isascii() and value.isdigit()):
        raise ValueError("id must be an integer")
    return value


PathId = Annotated[int, Path(ge=1, le=MAX_ID), BeforeValidator(_digits_only)]


class NewEquipment(BaseModel):
    name: Label
    category: Label
    daily_fee_cents: Annotated[int, Field(strict=True, ge=0, le=MAX_FEE_CENTS)]


class Equipment(BaseModel):
    id: int
    name: str
    category: str
    daily_fee_cents: int
    retired: bool


def _to_equipment(row: sqlite3.Row) -> Equipment:
    return Equipment.model_validate(dict(row))


def _fetch(conn: sqlite3.Connection, equipment_id: int) -> sqlite3.Row | None:
    return conn.execute(
        "SELECT * FROM equipment WHERE id = ?", (equipment_id,)
    ).fetchone()


@router.post(
    "/equipment",
    status_code=201,
    dependencies=[Depends(require_staff_key)],
)
def add_equipment(body: NewEquipment, request: Request) -> Equipment:
    with transaction(request.app.state.db_path) as conn:
        row = conn.execute(
            "INSERT INTO equipment(name, category, daily_fee_cents)"
            " VALUES (?, ?, ?) RETURNING *",
            (body.name, body.category, body.daily_fee_cents),
        ).fetchall()[0]
    return _to_equipment(row)


@router.get("/equipment")
def list_equipment(request: Request, category: str | None = None) -> list[Equipment]:
    query = "SELECT * FROM equipment"
    parameters: tuple[str, ...] = ()
    if category is not None:
        query += " WHERE category = ?"
        parameters = (category,)
    with connect(request.app.state.db_path) as conn:
        rows = conn.execute(query + " ORDER BY id", parameters).fetchall()
    return [_to_equipment(row) for row in rows]


@router.post(
    "/equipment/{id}/retire",
    dependencies=[Depends(require_staff_key)],
)
def retire_equipment(
    equipment_id: Annotated[PathId, Path(alias="id")], request: Request
) 
... [3397 more characters]
````
</details>

**3. Bash** 
````
cd /work/kitpool; cat tests/conftest.py tests/test_equipment.py; head -30 tests/test_platform.py; cat .gitignore; uv run pytest -q 2>&1 | tail -5; uvx ruff --version; ls -a .ruff_cache
````
<details><summary>result, 4863 chars</summary>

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
from contextlib import closing
from datetime import date, timedelta


def add(client, staff, name="Tent", category="camping", fee: object = 500):
    body = {"name": name, "category": category, "daily_fee_cents": fee}
    return client.post("/equipment", json=body, headers=staff)


def test_add_equipment(client, staff):
    response = add(client, staff)
    assert response.status_code == 201
    assert response.json() == {
        "id": 1,
        "name": "Tent",
        "category": "camping",
        "daily_fee_cents": 500,
        "retired": False,
    }
    assert response.json()["retired"] is False
    free = add(client, staff, fee=0)
    assert free.status_code == 201
    assert free.json()["daily_fee_cents"] == 0
    bad_fees: tuple[object, ...] = (-1, 1.5, "5")
    for fee in bad_fees:
        response = add(client, staff, fee=fee)
        assert response.status_code == 422
        assert response.json()["error"]["code"] == "invalid"


def test_list_and_filter_equipment(client, staff):
    assert client.get("/equipment").json() == []
    tent = add(client, staff, "Tent", "camping").json()
    drill = add(client, staff, "Drill", "tools").json()
    stove = add(client, staff, "Stove", " camping ").json()
    tent = client.post(f"/equipment/{tent['id']}/retire", headers=staff).json()
    assert tent["retired"] is True

    response = client.get("/equipment")
    assert response.status_code == 200
    assert response.json() == [tent, drill, stove]

    def listed(category):
        return client.get("/equipment", params={"category": category}).json()

    assert listed("camping") == [tent, stove]
    assert listed("tools") == [drill]
    for unknown in ("Camping", "camp", " camping", "", "boats", "' OR 1=1 --"):
        assert listed(unknown) == []


def test_retire_equipment(client, staff, db_path):
    item = add(client, staff).json()
    other = add(client, staff, "Drill", "tools").json()
    start = date.today() + timedelta(days=1)  # noqa: DTZ011
    wit
... [2363 more characters]
````
</details>

**4. Bash** 
````
cd /work/kitpool; uvx ruff check --show-settings . 2>/dev/null | grep -A40 -E "^linter.rules.enabled|^Settings path" | head -50; ls ~/.config/ruff /work/ruff.toml 2>&1; uv run python -c '
from pydantic import BaseModel
class M(BaseModel): x:str
try: print(repr(M.model_validate_json("{\"x\":\"\\ud800@b\"}")))
except Exception as e: print(e)
print(repr(M.model_validate({"x":"\ud800@b"})))'
````
<details><summary>result, 1921 chars</summary>

````
linter.rules.enabled = [
	sys-version-slice3 (YTT101),
	sys-version2 (YTT102),
	sys-version-cmp-str3 (YTT103),
	sys-version-info0-eq3 (YTT201),
	six-py3 (YTT202),
	sys-version-info1-cmp-int (YTT203),
	sys-version-info-minor-cmp-int (YTT204),
	sys-version0 (YTT301),
	sys-version-cmp-str10 (YTT302),
	sys-version-slice1 (YTT303),
	cancel-scope-no-checkpoint (ASYNC100),
	trio-sync-call (ASYNC105),
	async-zero-sleep (ASYNC115),
	long-sleep-not-forever (ASYNC116),
	blocking-http-call-in-async-function (ASYNC210),
	create-subprocess-in-async-function (ASYNC220),
	run-process-in-async-function (ASYNC221),
	wait-for-process-in-async-function (ASYNC222),
	blocking-open-call-in-async-function (ASYNC230),
	blocking-sleep-in-async-function (ASYNC251),
	exec-builtin (S102),
	try-except-pass (S110),
	try-except-continue (S112),
	blind-except (BLE001),
	unary-prefix-increment-decrement (B002),
	assignment-to-os-environ (B003),
	unreliable-callable-check (B004),
	strip-with-multi-characters (B005),
	mutable-argument-default (B006),
	function-call-in-default-argument (B008),
	get-attr-with-constant (B009),
	set-attr-with-constant (B010),
	jump-statement-in-finally (B012),
	redundant-tuple-in-exception-handler (B013),
	duplicate-handler-exception (B014),
	useless-comparison (B015),
	raise-literal (B016),
	assert-raises-exception (B017),
	useless-expression (B018),
	cached-instance-method (B019),
ls: cannot access '/root/.config/ruff': No such file or directory
ls: cannot access '/work/ruff.toml': No such file or directory
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 validation error for M
  Invalid JSON: unexpected end of hex escape at line 1 column 13 [type=json_invalid, input_value='{"x":"\\ud800@b"}', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/json_invalid
M(x='\ud800@b')
````
</details>

**5. Bash** 
````
cd /work/kitpool; cat > kitpool/members.py <<'EOF'
"""A member is an email address, ignoring capitalisation (there is no registry)."""

from typing import Annotated

from pydantic import AfterValidator

MAX_EMAIL_LENGTH = 254


def normalise_email(value: str) -> str:
    """Return the form to store and compare; raise ValueError if not an email."""
    email = value.strip().lower()
    local, _, domain = email.partition("@")
    if (
        len(email) > MAX_EMAIL_LENGTH
        or email.count("@") != 1
        or not local
        or not domain
        or any(char.isspace() for char in email)
    ):
        raise ValueError("not an email address")
    # A lone surrogate (from a JSON escape) cannot be stored: UnicodeEncodeError.
    email.encode()
    return email


Email = Annotated[str, AfterValidator(normalise_email)]
EOF
cat > kitpool/loans.py <<'EOF'
"""Loan endpoints and the rules for recording a loan."""

import re
import sqlite3
from datetime import date
from typing import Annotated, Self

from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel, BeforeValidator, Field, model_validator

from kitpool.auth import require_staff_key
from kitpool.db import transaction
from kitpool.equipment import MAX_ID
from kitpool.errors import ApiError
from kitpool.members import Email

MAX_LOAN_DAYS = 14
MAX_OPEN_LOANS = 3

router = APIRouter()


def _parse_day(value: object) -> date:
    # Pydantic's own date type would also accept numbers and datetime strings.
    if not (isinstance(value, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value)):
        raise ValueError("date must be a YYYY-MM-DD string")
    return date.fromisoformat(value)


Day = Annotated[date, BeforeValidator(_parse_day)]


class NewLoan(BaseModel):
    equipment_id: Annotated[int, Field(strict=True, ge=1, le=MAX_ID)]
    member_email: Email
    start: Day
    due: Day

    @model_validator(mode="after")
    def _check_length(self) -> Self:
        if not 1 <= (self.due - self.start).days <= MAX_LOAN_DAYS:
            raise ValueError(f"a loan lasts 1 to {MAX_LOAN_DAYS} days")
        return self


class Loan(BaseModel):
    id: int
    equipment_id: int
    member_email: str
    start: date
    due: date
    returned_on: date | None
    charge_cents: int | None


def _is_taken(conn: sqlite3.Connection, loan: NewLoan) -> bool:
    """Tell whether another loan holds the equipment at some time in [start, due).

    A loan takes [start, end), where end is returned_on, or due while it is open.
    An overdue open loan has no end. An empty range takes nothing.
    """
    row = conn.execute(
        """
        SELECT 1 FROM loans
        WHERE equipment_id = :equipment_id
          AND start < :due
          AND CASE
                WHEN returned_on IS NOT NULL
                    THEN returned_on > start AND returned_on > :start
                WHEN due < :today THEN 1
                ELSE due > start AND due > :start
              END
        LIMIT 1
       
... [12312 more characters]
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**6. Bash** 
````
cd /work/kitpool; python3 - <<'EOF'
p='tests/test_loans.py'
s=open(p).read()
s=s.replace('''    for start in (1, 11, 21):
        other = item if start == 1 else add_item(client, staff)
        assert''','''    for start, other in ((1, item), (11, add_item(client, staff)), (21, item)):
        assert''')
open(p,'w').write(s)
EOF
export UV_NATIVE_TLS= ; unset UV_NATIVE_TLS
uvx ruff format . ; uvx ruff check .; uv run pytest -q 2>&1 | tail -30; uv run --with mypy mypy kitpool tests 2>&1 | tail; uvx ty check 2>&1 | tail -20; git status
````
<details><summary>result, 3155 chars</summary>

````
1 file reformatted, 11 files left unchanged
All checks passed!
.....F.................................................................. [ 66%]
....................................                                     [100%]
=================================== FAILURES ===================================
_____________________ test_overdue_loan_blocks_later_loans _____________________

client = <starlette.testclient.TestClient object at 0x7fbf473ee450>
staff = {'X-Staff-Key': 'test-staff-key'}

    def test_overdue_loan_blocks_later_loans(client, staff):
        late = add_item(client, staff)
        assert lend(client, staff, late, -10, -5).status_code == 201
        for start, due in ((0, 1), (1000, 1001), (-5, -3)):
            assert_refused(lend(client, staff, late, start, due), 409, "overlap")
        # A loan that ends by the time the late one started does not conflict.
        assert lend(client, staff, late, -12, -10).status_code == 201
    
        due_today = add_item(client, staff)
        assert lend(client, staff, due_today, -3, 0).status_code == 201
>       assert lend(client, staff, due_today, 0, 1).status_code == 201
E       AssertionError: assert 409 == 201
E        +  where 409 = <Response [409 Conflict]>.status_code
E        +    where <Response [409 Conflict]> = lend(<starlette.testclient.TestClient object at 0x7fbf473ee450>, {'X-Staff-Key': 'test-staff-key'}, 2, 0, 1)

tests/test_loans.py:110: AssertionError
=========================== short test summary info ============================
FAILED tests/test_loans.py::test_overdue_loan_blocks_later_loans - AssertionE...
1 failed, 107 passed in 3.70s
tests/test_equipment.py:25: note: By default the bodies of untyped functions are not checked, consider using --check-untyped-defs  [annotation-unchecked]
Success: no issues found in 12 source files
Installed 1 package in 5ms
warning[deprecated]: The overload of `contextmanager` is deprecated
  --> kitpool/db.py:27:2
   |
27 | @contextmanager
   |  ^^^^^^^^^^^^^^ Annotating the return type as `-> Iterator[Foo]` with `@contextmanager` is deprecated. Use `-> Generator[Foo]` instead.

warning[deprecated]: The overload of `contextmanager` is deprecated
  --> kitpool/db.py:38:2
   |
38 | @contextmanager
   |  ^^^^^^^^^^^^^^ Annotating the return type as `-> Iterator[Foo]` with `@contextmanager` is deprecated. Use `-> Generator[Foo]` instead.

warning[deprecated]: The overload of `asynccontextmanager` is deprecated
  --> kitpool/main.py:21:2
   |
21 | 
... [655 more characters]
````
</details>

One test failed because my test reused a member who had hit the three-loan limit, so I'm fixing the test and re-running the checks.


**7. Bash** 
````
cd /work/kitpool; sed -i 's/assert lend(client, staff, due_today, 0, 1).status_code == 201/response = lend(client, staff, due_today, 0, 1, "b@example.com")\n    assert response.status_code == 201/' tests/test_loans.py
uvx ruff format --check .; uvx ruff check .; uv run pytest -q 2>&1 | tail -4; uv run --with mypy mypy kitpool tests 2>&1 | tail -1
# mutation check: LOAN-08 test must fail if the transaction does not lock up front
sed -i 's/BEGIN IMMEDIATE")/BEGIN")/' kitpool/db.py; uv run pytest -q tests/test_loans.py::test_loan_checks_run_inside_write_transaction 2>&1 | grep -E "assert|passed|failed" | tail -5; git checkout kitpool/db.py
cat > /work/handoff/worklog.md <<'EOF'
# Worklog, U2 (loans)

- DOM-MEMBER: the validity rules do not cover lone surrogates (JSON escape `\ud800`), which pass them
  but cannot be stored in SQLite (would be a 500). Source: own assumption, from DEC-INPUT/POL-ERRORS.
  Answered 422 invalid.
- DOM-MEMBER: does not say whether the 254-character limit applies before or after normalising.
  Source: own assumption. Applied to the normalised (stored) form.
- DEC-INPUT: the regex `^\d{4}-\d{2}-\d{2}$`, read as Python, also admits non-ASCII digits and a trailing
  newline. Source: own assumption. Matched `[0-9]` with `fullmatch`; both cases answer 422.
- Checks: the repository configures no lint rules and no type checker. Source: nowhere (the only hint is
  the ruff cache and `noqa` comments). Ran ruff with its defaults and mypy through `uvx` / `uv run --with`,
  without adding dependencies.
EOF
git status --short
````
<details><summary>result, 901 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
12 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
........................................................................ [ 66%]
....................................                                     [100%]
108 passed in 3.46s
Success: no issues found in 12 source files
>           assert not pending.done()
E           assert not True
1 failed in 0.59s
Updated 1 path from the index
 M kitpool/main.py
 M tests/test_platform.py
?? kitpool/loans.py
?? kitpool/members.py
?? tests/test_loans.py
````
</details>

**8. Bash** 
````
cd /work/kitpool; git add -A && git commit -q -m "Add loan recording and its rules

POST /loans checks existence, retirement, overlap and the three-open-loan
limit inside one BEGIN IMMEDIATE transaction before inserting.
````
<details><summary>result, 40 chars</summary>

````
f5b1a44 Add loan recording and its rules
````
</details>

I added `POST /loans` with all the rules in the brief (LOAN-01, 02, 03, 04, 08, 09 and 10) and committed it as one commit, `f5b1a44`.

**What's in it**
- `kitpool/loans.py`: the endpoint. The existence, retired, overlap and loan-limit checks run in that order, in the same write transaction as the insert.
- `kitpool/members.py`: email normalisation and validation, kept separate so later email-in-path endpoints can reuse it.
- `tests/test_loans.py`: all the tests named in the brief.
- `tests/test_platform.py`: extended to cover the new endpoint's input validation and staff key.

**Checks**
| Check | Result |
|---|---|
| `uv run pytest` | 108 passed |
| `ruff check` and `ruff format --check` | clean |
| `mypy kitpool tests` | no issues |

- **Locking test:** I temporarily replaced `BEGIN IMMEDIATE` with a plain `BEGIN`, and the simultaneous-request test failed as it should. It failed because the request no longer waited for the other writer.
- **Lint and type setup:** the repository configures neither a linter nor a type checker, so I ran ruff with its defaults and mypy without adding either as a dependency.
- **`ty`:** I also tried it, and it gave three deprecation warnings about return type annotations in `db.py` and `main.py`, which I left unchanged.

**Where I departed from the brief or filled a gap** (also in `/work/handoff/worklog.md`)
- **Unstorable characters in emails:** an email containing a lone surrogate (`\ud800`) passes the stated validity rules but can't be saved, so it answers 422 instead of crashing with a 500.
- **Email length:** the 254-character limit applies to the email after normalisation.
- **Date format:** I matched dates more strictly than the written regex, which in Python would also allow non-ASCII digits and a trailing newline.
