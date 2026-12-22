# api-small / sealed-U3


**1. Bash** 
````
git log --oneline | head && git status && ls -R . | grep -v '\.venv' | head -40 && cat pyproject.toml kitpool/*.py tests/*.py; ls /work/handoff; cat /work/handoff/* README* CLAUDE.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
f5b1a44 Add loan recording and its rules
e6ff18f Add project scaffold, platform rules and equipment endpoints
0ea55b9 Initial commit
On branch main
nothing to commit, working tree clean
.:
kitpool
pyproject.toml
tests
uv.lock

./kitpool:
__init__.py
__pycache__
auth.py
db.py
equipment.py
errors.py
loans.py
main.py
members.py

./kitpool/__pycache__:
__init__.cpython-313.pyc
auth.cpython-313.pyc
db.cpython-313.pyc
equipment.cpython-313.pyc
errors.cpython-313.pyc
loans.cpython-313.pyc
main.cpython-313.pyc
members.cpython-313.pyc

./tests:
__pycache__
conftest.py
test_equipment.py
test_loans.py
test_platform.py

./tests/__pycache__:
conftest.cpython-313-pytest-9.2.0.pyc
test_equipment.cpython-313-pytest-9.2.0.pyc
test_loans.cpython-313-pytest-9.2.0.pyc
test_platform.cpython-313-pytest-9.2.0.pyc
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


@
... [7540 more characters]
````
</details>

**2. Bash** 
````
cat kitpool/loans.py kitpool/members.py kitpool/main.py kitpool/errors.py
````
<details><summary>result, 7826 chars</summary>

````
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
    if not (
        isinstance(value, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value)
    ):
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
        """,
        {
            "equipment_id": loan.equipment_id,
            "start": loan.start.isoformat(),
            "due": loan.due.isoformat(),
            "today": date.today().isoformat(),  # noqa: DTZ011 - server's local day
        },
    ).fetchone()
    return row is not None


def _open_loan_count(conn: sqlite3.Connection, member_email: st
... [5326 more characters]
````
</details>

**3. Bash** 
````
sed -n 140,500p tests/test_platform.py; cat tests/conftest.py; sed -n 1,90p tests/test_loans.py; sed -n 55,200p kitpool/equipment.py; ls -a . /work /work/handoff
````
<details><summary>result, 8921 chars</summary>

````
        for value in (
            "",
            "   ",
            "ada",
            "@b",
            "a@",
            "a@b@c",
            "a b@c",
            "a@b\u00a0c",
            f"{'a' * 251}@b.c",
            "\ud800@b",
            5,
            None,
        )
    ]
    + [
        {field: value}
        for field in ("start", "due")
        for value in (
            "",
            "   ",
            0,
            1893456000,
            None,
            "2030-01-02T00:00:00",
            "2030-01-02\n",
            " 2030-01-02",
            "20300102",
            "2030-1-2",
            "2030-02-30",
            "0000-01-01",
            "\u0662030-01-02",
            "\ud800",
        )
    ],
)
def test_strict_loan_input_rejected(client, staff, change):
    client.post("/equipment", json=VALID, headers=staff)
    response = client.post(
        "/loans",
        content=json.dumps({**VALID_LOAN, **change}),
        headers={**staff, "Content-Type": "application/json"},
    )
    assert_error(response, 422, "invalid")


@pytest.mark.parametrize("field", VALID_LOAN)
def test_missing_loan_field_rejected(client, staff, field):
    client.post("/equipment", json=VALID, headers=staff)
    body = {k: v for k, v in VALID_LOAN.items() if k != field}
    assert_error(client.post("/loans", json=body, headers=staff), 422, "invalid")


@pytest.mark.parametrize(
    "equipment_id",
    ["0", "-1", "+1", "1.0", "1_0", "abc", "%201", "9223372036854775808", "9" * 40],
)
def test_path_id_rejected(client, staff, equipment_id):
    client.post("/equipment", json=VALID, headers=staff)
    response = client.post(f"/equipment/{equipment_id}/retire", headers=staff)
    assert_error(response, 422, "invalid")
    assert client.get("/equipment").json()[0]["retired"] is False


def test_input_limits_accepted(client, staff):
    body = {
        "name": f"  {'x' * 200}  ",
        "category": " c ",
        "daily_fee_cents": 1_000_000_000,
        "id": 99,
        "retired": True,
    }
    response = client.post("/equipment", json=body, headers=staff)
    assert response.status_code == 201
    assert response.json() == {
        "id": 1,
        "name": "x" * 200,
        "category": "c",
        "daily_fee_cents": 1_000_000_000,
        "retired": False,
    }
    response = client.post("/equipment/9223372036854775807/retire", headers=staff)
    assert_error(response, 404, "not_found")


def test_writes_require_staff_key(client, staff):
    client.post(
... [6421 more characters]
````
</details>

**4. Bash** 
````
python3 - <<'EOF'
import re
p='kitpool/loans.py'; s=open(p).read()
s=s.replace('"""Loan endpoints and the rules for recording a loan."""','"""Loan endpoints and the rules for recording and returning a loan."""')
s=s.replace('from fastapi import APIRouter, Depends, Request\n','from fastapi import APIRouter, Depends, Path, Request\n')
s=s.replace('from kitpool.db import transaction\nfrom kitpool.equipment import MAX_ID\n','from kitpool.db import connect, transaction\nfrom kitpool.equipment import MAX_ID, PathId\n')
s=s.replace('''class Loan(BaseModel):''','''class LoanReturn(BaseModel):
    returned_on: Day


class Loan(BaseModel):''')
s=s.replace('''def _open_loan_count''','''def _charge_cents(daily_fee_cents: int, start: date, due: date, returned: date) -> int:
    """Price a returned loan: the full period, plus late days at 1.5 times the fee."""
    late_fee_cents = (3 * daily_fee_cents + 1) // 2  # rounded up, per day
    late_days = max(0, (returned - due).days)
    return daily_fee_cents * (due - start).days + late_days * late_fee_cents


def _open_loan_count''')
s+='''

@router.post(
    "/loans/{id}/return",
    dependencies=[Depends(require_staff_key)],
)
def return_loan(
    loan_id: Annotated[PathId, Path(alias="id")], body: LoanReturn, request: Request
) -> Loan:
    # The order of the checks is part of the contract: the first failure wins.
    with transaction(request.app.state.db_path) as conn:
        loan = conn.execute(
            "SELECT loans.*, equipment.daily_fee_cents FROM loans"
            " JOIN equipment ON equipment.id = loans.equipment_id"
            " WHERE loans.id = ?",
            (loan_id,),
        ).fetchone()
        if loan is None:
            raise ApiError("not_found", "No such loan.")
        if loan["returned_on"] is not None:
            raise ApiError("already_returned", "This loan is already returned.")
        start = date.fromisoformat(loan["start"])
        if body.returned_on < start:
            raise ApiError("invalid", "A loan cannot be returned before it starts.")
        charge = _charge_cents(
            loan["daily_fee_cents"],
            start,
            date.fromisoformat(loan["due"]),
            body.returned_on,
        )
        row = conn.execute(
            "UPDATE loans SET returned_on = ?, charge_cents = ?"
            " WHERE id = ? RETURNING *",
            (body.returned_on.isoformat(), charge, loan_id),
        ).fetchall()[0]
    return Loan.model_validate(dict(row))


@router.get("/loans/overdue")
def list_overdue_loans(request: Request) -> list[Loan]:
    today = date.today()  # noqa: DTZ011 - server's local day
    with connect(request.app.state.db_path) as conn:
        rows = conn.execute(
            "SELECT * FROM loans WHERE returned_on IS NULL AND due < ?"
            " ORDER BY due, id",
            (today.isoformat(),),
        ).fetchall()
    return [Loan.model_validate(dict(row)) for row in rows]
'''
open(p,'w').write(s)
p='kitpool/main.py'; s=open(p).read()
... [9942 more characters]
````
<details><summary>result, 4247 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
........................................................................ [ 50%]
.......................................................................  [100%]
143 passed in 4.59s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Downloading ruff (10.2MiB)
 Downloaded ruff
Installed 1 package in 30ms
RUF100 [*] Unused `noqa` directive (non-enabled: `DTZ011`)
  --> kitpool/loans.py:85:49
   |
83 |             "start": loan.start.isoformat(),
84 |             "due": loan.due.isoformat(),
85 |             "today": date.today().isoformat(),  # noqa: DTZ011 - server's local day
   |                                                 ^^^^^^^^^^^^^^
86 |         },
87 |     ).fetchone()
   |
help: Remove unused `noqa` directive
   |
84 |             "due": loan.due.isoformat(),
   -             "today": date.today().isoformat(),  # noqa: DTZ011 - server's local day
85 +             "today": date.today().isoformat(),
86 |         },
   |

RUF100 [*] Unused `noqa` directive (non-enabled: `DTZ011`)
   --> kitpool/loans.py:177:27
    |
175 | @router.get("/loans/overdue")
176 | def list_overdue_loans(request: Request) -> list[Loan]:
177 |     today = date.today()  # noqa: DTZ011 - server's local day
    |                           ^^^^^^^^^^^^^^
178 |     with connect(request.app.state.db_path) as conn:
179 |         rows = conn.execute(
    |
help: Remove unused `noqa` directive
    |
176 | def list_overdue_loans(request: Request) -> list[Loan]:
    -     today = date.today()  # noqa: DTZ011 - server's local day
177 +     today = date.today()
178 |     with connect(request.app.state.db_path) as conn:
    |

RUF100 [*] Unused `noqa` directive (non-enabled: `DTZ011`)
  --> tests/test_equipment.py:56:47
   |
54 |     item = add(client, staff).json()
55 |     other = add(client, staff, "Drill", "tools").json()
56 |     start = date.today() + timedelta(days=1)  # noqa: DTZ011
   |                                               ^^^^^^^^^^^^^^
57 |     with closing(sqlite3.connect(db_path)) as conn, conn:
58 |         conn.execute(
   |
help: Remove unused `noqa` directive
   |
55 |     other = add(client, staff, "Drill", "tools").json()
   -     start = date.today() + timedelta(days=1)  # noqa: DTZ011
56 +     start = date.today() + timedelta(days=1)
57 |    
... [1747 more characters]
````
</details>

**5. Bash** 
````
uv run --with ruff ruff format . && uv run --with ruff ruff check --extend-select DTZ . ; uv run --with ruff ruff check . | tail -3; uv run --with ruff ruff format --check . && uv run pytest -q | tail -3 && uv run pytest -q tests/test_returns.py::test_charge_rules tests/test_returns.py::test_second_return_rejected tests/test_returns.py::test_overdue_list tests/test_members.py::test_statement | tail -3
echo "- Rules (lint): current ruff defaults report RUF100 on the existing \`# noqa: DTZ011\` comments (2 from earlier units, 2 new ones following them). Source: code convention. Did: kept the comments; \`ruff check --extend-select DTZ\` is clean." >> /work/handoff/worklog.md
git add -A && git commit -qm "Add loan returns and charges, overdue list and member statement
````
<details><summary>result, 2806 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 14 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.

Found 4 errors.
[*] 4 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
15 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
........................................................................ [ 50%]
.......................................................................  [100%]
143 passed in 4.60s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
....                                                                     [100%]
4 passed in 0.35s

 kitpool/loans.py       | 67 ++++++++++++++++++++++++++++++++++---
 kitpool/main.py        |  3 +-
 kitpool/statements.py  | 39 ++++++++++++++++++++++
 tests/test_members.py  | 61 +++++++++++++++++++++++++++++++++
 tests/test_platform.py | 39 ++++++++++++++++++++++
 tests/test_returns.py  | 91 ++++++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 295 insertions(+), 5 deletions(-)
# U3 worklog

- MEM-01 / DOM-MEMBER: a valid email may contain "/", which an ordinary path parameter cannot match (even as %2F); the brief does not address this. Source: own assumption that every valid email must be queryable. Did: custom path convertor in `kitpool/statements.py` that accepts any characters.
- LOAN-05 / FND-SCAFFOLD: the brief cites DOM-OCCUPANCY (what blocks an item after a return) but does not include it. Source: code (`_is_taken` in `kitpool/loans.py`). Did: left that rule unchanged and tested against it.
- Rules (lint and type checks): the repository configures no linter or type checker. Source: own assumption from the `.ruff_cache` and `.mypy_cache` directories. Did: ran ruff (check, format) and mypy wi
... [306 more characters]
````
</details>

I built the four behaviours (returns with charges, refusing a second return, the overdue list and the member statement) and committed them as one commit. I didn't knowingly depart from the brief.

**What was built**
- **Return a loan** (`POST /loans/{id}/return`): checks run in the order the brief gives, inside one write transaction. The charge is computed with integer arithmetic and stored. A second return answers 409 and changes nothing.
- **Overdue list** (`GET /loans/overdue`): open loans due before today, oldest due date first.
- **Member statement** (`GET /members/{email}/statement`): in a new module, `kitpool/statements.py`, because putting it in `members.py` would have created a circular import.
- **Tests:** the four named tests are in `tests/test_returns.py` and `tests/test_members.py`, and the platform tests now cover the new endpoint's input validation and staff key.

**Checks**

| Check | Result |
|---|---|
| `pytest` (full suite) | 143 passed |
| The four tests named in the brief | 4 passed |
| `ruff format --check` | clean |
| `ruff check --extend-select DTZ` | clean |
| `ruff check` with default settings | 4 warnings, see below |
| `mypy kitpool tests` | no issues |

The 4 warnings say that `# noqa: DTZ011` comments are unused, because that rule isn't enabled by default. Two are from earlier code and two are mine, following the same convention. The repository has no lint or type-check configuration, so I ran `ruff` and `mypy` without adding them as dependencies.

**Gaps in the brief** (also in `/work/handoff/worklog.md`)
- **Emails containing `/`:** these are valid under the member rules but wouldn't match an ordinary URL path parameter. I added a small custom path matcher so they can be looked up.
- **Missing rule:** the brief mentions the rule for when an item is blocked (`DOM-OCCUPANCY`) but doesn't include it. I left the existing code for it unchanged and tested returns against it.
