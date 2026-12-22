# 1 / build-U2


**1. Bash** 
````
cd /work/shiftbook; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs; git log --stat | head -60; ls -R . | grep -v '\.venv' | head -60; cat /work/handoff/worklog.md
````
<details><summary>result (error), 10039 chars</summary>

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
... [7539 more characters]
````
</details>

**2. Bash** 
````
cd /work/shiftbook; cat shiftbook/{main,db,auth,errors,clock,times,fields,people,shifts}.py
````
<details><summary>result, 16676 chars</summary>

````
"""The ASGI app: shiftbook.main:app."""

import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import dataclass, field

from fastapi import FastAPI

from shiftbook import auth, db, errors, people, shifts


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
        places INTEGER NOT NULL
    )
    """,
)


@contextmanager
def connect(path: str) -> Iterator[sqlite3.Connection]:
    """A connection in autocommit mode, for reading."""
    connection = sqlite3.connect(path, timeout=BUSY_TIMEOUT_SECONDS, isolation_level=None)
  
... [14176 more characters]
````
</details>

**3. Bash** 
````
cd /work/shiftbook; cat tests/conftest.py tests/helpers.py tests/test_shifts.py tests/test_platform.py pyproject.toml .gitignore
````
<details><summary>result, 14429 chars</summary>

````
import pytest
from fastapi.testclient import TestClient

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
def set_now(monkeypatch):
    def _set_now(moment):
        monkeypatch.setattr(clock, "now", lambda: moment)

    return _set_now
def assert_error(response, status, code):
    """The POL-ERRORS shape: exactly a code and a non-empty message."""
    assert response.status_code == status, response.text
    body = response.json()
    assert list(body) == ["error"]
    assert sorted(body["error"]) == ["code", "message"]
    assert body["error"]["code"] == code
    assert body["error"]["message"].strip()
import pytest
from helpers import assert_error

SHIFT = {
    "title": "Kitchen",
    "starts_at": "2026-05-01T10:00Z",
    "ends_at": "2026-05-01T12:00Z",
    "places": 2,
}


def plan(client, headers, **changes):
    return client.post("/shifts", headers=headers, json={**SHIFT, **changes})


def titles(client, headers, **params):
    response = client.get("/shifts", headers=headers, params=params)
    assert response.status_code == 200, response.text
    return [shift["title"] for shift in response.json()]


BAD_SHIFTS = [
    {"ends_at": "2026-05-01T22:00:01Z"},
    {"ends_at": "2026-05-01T10:00Z"},
    {"ends_at": "2026-05-01T09:59Z"},
    {"places": 0},
    {"places": 1001},
    {"places": 1.5},
    {"places": 2.0},
    {"places": "2"},
    {"places": True},
    {"title": "   "},
    {"title": "T" * 201},
    {"title": "two\nlines"},
    {"title": "two\u2028lines"},
    {"title": "two\u2029lines"},
    {"title": "bell\u0007"},
]


def test_plan_shift(client, admin, volunteer):
    assert_error(plan(client, volunteer), 403, "forbidden")
    response = plan(client, admin, title="  Kitchen ")
    assert response
... [11929 more characters]
````
</details>

**4. Bash** 
````
cd /work/shiftbook; cat specgraph/graph.json; cd specgraph/nodes; cat behaviors/{SWAP,PEOPLE-03,HOURS,CAL}*.json behaviors/SIGNUP-0*.json policies/POL-PROMOTE.json; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/minimalism.md
````
<details><summary>result, 2185 chars</summary>

````
<persisted-output>
Output too large (36.4KB). Full output saved to: /root/.claude/projects/-work-shiftbook/f26b4083-2b0a-4566-87a8-7c1f9d65ffbf/tool-results/bgitdgo03.txt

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
      "id": "DOM-PERSON",
      "path": "nodes/domains/DOM-PERSON.json",
      "expectedType": "domain"
    },
    {
      "id": "DOM-SHIFT",
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/shiftbook/specgraph/nodes; cat behaviors/{SWAP,PEOPLE-03,HOURS,CAL}*.json
````
<details><summary>result, 9864 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SWAP-01",
  "type": "behavior",
  "title": "Propose a swap",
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
    "Possible means, checked in this order: both hold the confirmed place named (swap_void); neither shift has started (started); neither already holds a confirmed place in the shift they would receive (already_signed_up); after the exchange neither has overlapping confirmed places, not counting the one they give away (overlap).",
    "Swaps are allowed inside the last 24 hours before a start, since the shift stays staffed."
  ],
  "links": {
    "implements": [
      "DOM-SWAP",
      "DOM-SIGNUP"
    ],
    "depends_on": [
      "SIGNUP-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SWAP-02",
  "type": "behavior",
  "title": "See proposals made to you",
  "expectation": "When a person sends GET /swaps, the answer is an array, oldest first, of the public forms of the proposals whose person_id is the caller, whose status is proposed, and where neither shift has started.",
  "verification": [
    {
      "command": "uv run pytest tests/test_swaps.py::test_list_proposals",
      "asserts": [
        "only proposals to the caller appear, not those they made",
        "accepted, declined and void ones and ones with a started shift are absent"
      ]
    }
  ],
  "links": {
    "implements": [
      "DOM-SWAP"
    ],
    "depends_on": [
      "SWAP-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SWAP-03",
  "type": "behavior",
 
... [7364 more characters]
````
</details>

**6. Bash** 
````
cat /opt/ursus/docs/workflow.md /opt/ursus/docs/constraints.md; sed -n '/executable/,+40p' /opt/ursus/docs/minimalism.md; cd /work/shiftbook; ursus check --strict; git status
````
<details><summary>result, 13723 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only i
... [11223 more characters]
````
</details>

**7. Bash** 
````
python3 - <<'EOF'
from pathlib import Path

def sub(path, old, new):
    p = Path(path)
    t = p.read_text()
    assert t.count(old) == 1, (path, old)
    p.write_text(t.replace(old, new))

sub("shiftbook/db.py", '''        places INTEGER NOT NULL
    )
    """,
''', '''        places INTEGER NOT NULL
    )
    """,
    # seq is the order of joining, so the order of a waiting list. confirmed_order is
    # NULL while waiting, and otherwise the order in which the places were given.
    """
    CREATE TABLE IF NOT EXISTS signups (
        seq INTEGER PRIMARY KEY,
        id TEXT NOT NULL UNIQUE,
        shift_id TEXT NOT NULL REFERENCES shifts (id),
        person_id TEXT NOT NULL REFERENCES people (id),
        confirmed_order INTEGER UNIQUE,
        UNIQUE (shift_id, person_id)
    )
    """,
''')

sub("shiftbook/shifts.py", '"""Planning and listing shifts."""', '"""Planning, changing and listing shifts."""')
sub("shiftbook/shifts.py", "from shiftbook import auth, db, times\n", "from shiftbook import auth, clock, db, promotion, times\n")
sub("shiftbook/shifts.py", '''Time = Annotated[str, AfterValidator(times.parse)]

''', '''Time = Annotated[str, AfterValidator(times.parse)]

# Each shift with its numbers of confirmed (taken) and waiting signups.
_WITH_COUNTS = (
    "SELECT shifts.*,"
    " count(signups.confirmed_order) AS taken,"
    " count(signups.seq) - count(signups.confirmed_order) AS waiting"
    " FROM shifts LEFT JOIN signups ON signups.shift_id = shifts.id"
)


def _title(value: str) -> str:
    # Zl and Zp are the Unicode line and paragraph separators.
    return text(value, 200, forbidden=("Cc", "Zl", "Zp"))


Title = Annotated[str, AfterValidator(_title)]
Places = Annotated[int, Field(ge=1, le=1000)]

''')
sub("shiftbook/shifts.py", '''    title: str
    starts_at: Time
    ends_at: Time
    places: int = Field(ge=1, le=1000)

    @field_validator("title")
    @classmethod
    def _title(cls, value: str) -> str:
        # Zl and Zp are the Unicode line and paragraph separators.
        return text(value, 200, forbidden=("Cc", "Zl", "Zp"))

''', '''    title: Title
    starts_at: Time
    ends_at: Time
    places: Places

''')
sub("shiftbook/shifts.py", "from pydantic import AfterValidator, Field, field_validator, model_validator", "from pydantic import AfterValidator, Field, model_validator")
sub("shiftbook/shifts.py", '''def public(row''', '''class ShiftChange(Body):
    """Only the fields sent are changed. None is just the default: a sent null is invalid."""

    title: Title = None
    places: Places = None


def find(connection: sqlite3.Connection, shift_id: str) -> sqlite3.Row:
    """The shift with its counts, or 404."""
    row = connection.execute(
        f"{_WITH_COUNTS} WHERE shifts.id = ? GROUP BY shifts.seq", (shift_id,)
    ).fetchone()
    if row is None:
        raise ApiError("not_found", "There is no such shift.")
    return row


def public(row''')
sub("shiftbook/shifts.py", '''        # There are no signups ye
... [31072 more characters]
````
<details><summary>result, 2559 chars</summary>

````
    @pytest.mark.parametrize(
        ("first", "second"),
        [
            (("10:00", "12:00"), ("11:00", "13:00")),  # planned in order of start
            (("11:00", "13:00"), ("10:00", "12:00")),  # planned the other way round
            (("10:00", "12:00"), ("10:00", "12:00")),  # same start: order of planning
        ],
    )
    def test_of_two_overlapping_shifts_only_the_earlier_one(client, admin, people, first, second):
        (ann, as_ann), (ben, as_ben), _, _ = people
        shifts = [
            plan_shift(client, admin, f"2026-05-01T{start}Z", f"2026-05-01T{end}Z")
            for start, end in (first, second)
        ]
        blocker = plan_shift(client, admin, "2026-05-01T09:00Z", "2026-05-01T14:00Z")
        for shift in shifts:
            sign_up(client, as_ben, shift)
            sign_up(client, as_ann, shift)
        sign_up(client, as_ann, blocker)
        for shift in shifts:
            drop_out(client, as_ben, shift)
>       assert [on_shift(client, admin, s) for s in shifts] == [([], [ann])] * 2
E       AssertionError: assert [([], ['4b526...074d71'], [])] == [([], ['4b526...1d76074d71'])]
E         
E         At index 1 diff: (['4b5262275b8549738a5aa31d76074d71'], []) != ([], ['4b5262275b8549738a5aa31d76074d71'])
E         Use -v to get more diff

tests/test_promotion.py:83: AssertionError
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/fastapi/testclient.py:1
  /work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_promotion.py::test_of_two_overlapping_shifts_only_the_earlier_one[first0-second0]
FAILED tests/test_promotion.py::test_of_two_overlapping_shifts_only_the_earlier_one[first1-second1]
FAILED tests/test_promotion.py::test_of_two_overlapping_shifts_only_the_earlier_one[first2-second2]
3 failed, 51 passed, 1 warning in 2.68s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release
... [59 more characters]
````
</details>

**8. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
def sub(path, old, new):
    p = Path(path); t = p.read_text()
    assert t.count(old) == 1, (path, old); p.write_text(t.replace(old, new))
sub("tests/test_promotion.py", '''    (ann, as_ann), (ben, as_ben), _, _ = people
    shifts = [''', '''    (ann, as_ann), (_, as_ben), (_, as_cat), _ = people
    shifts = [''')
sub("tests/test_promotion.py", '''    for shift in shifts:
        sign_up(client, as_ben, shift)
        sign_up(client, as_ann, shift)
    sign_up(client, as_ann, blocker)
    for shift in shifts:
        drop_out(client, as_ben, shift)
''', '''    holders = [as_ben, as_cat]  # one each, as the two shifts overlap
    for shift, holder in zip(shifts, holders, strict=True):
        sign_up(client, holder, shift)
        sign_up(client, as_ann, shift)
    sign_up(client, as_ann, blocker)
    for shift, holder in zip(shifts, holders, strict=True):
        drop_out(client, holder, shift)
''')
sub("tests/test_promotion.py", '''    earlier, later = sorted(shifts, key=lambda s: second < first and s == shifts[0])
''', '''    # A stable sort: by start, and for the same start in the order of planning.
    by_start = sorted(zip((first, second), shifts, strict=True), key=lambda pair: pair[0][0])
    earlier, later = (shift for _, shift in by_start)
''')
sub("tests/test_signup.py", '''    shift = plan_shift(client, admin, "0001-01-01T00:00Z", "0001-01-01T01:00Z")
    set_now(datetime(1, 1, 1, tzinfo=UTC) - timedelta(0))
    assert_error(drop_out(client, as_ann, shift), 404, "not_found")
''', '''    shift = plan_shift(client, admin, "0001-01-01T01:00Z", "0001-01-01T02:00Z")
    set_now(datetime(1, 1, 1, tzinfo=UTC))
    assert sign_up(client, as_ann, shift).status_code == 201
    assert_error(drop_out(client, as_ann, shift), 409, "too_late")
''')
EOF
uv run pytest -q -p no:warnings 2>&1 | tail -20; uvx ruff check . ; uvx ruff format --check .
````
<details><summary>result, 552 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
......................................................                   [100%]
54 passed in 2.77s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
19 files already formatted
````
</details>

All 54 tests and ruff pass. Next I'm breaking each rule in the code on purpose to check that a test catches it.


**9. Bash** 
````
cat > /tmp/mutate.py <<'EOF'
import subprocess, sys
from pathlib import Path
S, P, H, D = "shiftbook/signups.py", "shiftbook/promotion.py", "shiftbook/shifts.py", "shiftbook/db.py"
M = [
 (S,'    return now >= times.parse(shift["starts_at"])','    return now > times.parse(shift["starts_at"])'),
 (S,'        if _has_started(shift, clock.now()):\n            raise','        if False:\n            raise'),
 (S,'        ).fetchone():\n            raise ApiError("already','        ).fetchone() and False:\n            raise ApiError("already'),
 (S,'        if promotion.overlaps_confirmed(connection, caller.id, shift):','        if False:'),
 (S,'free = shift["taken"] < shift["places"]','free = True'),
 (S,'"position": shift["waiting"] + 1','"position": shift["waiting"]'),
 (S,'    promotion.promote(connection, now)\n','    pass\n'),
 (S,'caller.role != "coordinator" and ','True and '),
 (S,'and signup["confirmed_order"] is not None','and True'),
 (S,'<= LOCKED','< LOCKED'),
 (S,'timedelta(hours=24)','timedelta(hours=23)'),
 (S,'caller: auth.Coordinator\n) -> None','caller: auth.SignedIn\n) -> None'),
 (S,'ORDER BY signups.confirmed_order, signups.seq','ORDER BY signups.seq'),
 (S,'    signup_id = uuid','    body = None\n    signup_id = uuid') if False else (S,'body: NoFields | None = None','body: dict | list | None = None'),
 (P,'shifts.starts_at < ? AND ? < shifts.ends_at','shifts.starts_at <= ? AND ? <= shifts.ends_at'),
 (P,' AND signups.confirmed_order IS NOT NULL',''),
 (P,'WHERE starts_at > ? ORDER','WHERE starts_at >= ? ORDER'),
 (P,'WHERE starts_at > ? ORDER BY starts_at, seq','WHERE ? IS NOT NULL ORDER BY starts_at, seq'),
 (P,'ORDER BY starts_at, seq",','ORDER BY seq",'),
 (P,'ORDER BY starts_at, seq",','ORDER BY starts_at, seq DESC",'),
 (P,'confirmed_order IS NULL ORDER BY seq','confirmed_order IS NULL ORDER BY seq DESC'),
 (P,'            if not overlaps_confirmed(connection, signup["person_id"], shift):','            if True:'),
 (P,'                free -= 1','                free -= 0'),
 (H,'        if change.places is not None and change.places < shift["taken"]:','        if False:'),
 (H,'change.places < shift["taken"]','change.places <= shift["taken"]'),
 (H,'        promotion.promote(connection, clock.now())\n',''),
 (H,'coalesce(?, title)','coalesce(?, title || "")') if False else (H,'(change.title, change.places, shift_id)','(None, change.places, shift_id)'),
 (H,'    title: Title = None\n','    title: Title | None = None\n'),
 (H,'count(signups.seq) - count(signups.confirmed_order) AS waiting','count(signups.seq) AS waiting'),
 (D,'connection.execute("BEGIN IMMEDIATE")','connection.execute("BEGIN")'),
 (S,'    with auth.transaction_as(request, caller) as connection:\n        shift = shifts.find(connection, shift_id)\n        if _has_started','    with db.connect(request.app.state.settings.db_path) as connection:\n        shift = shifts.find(connection, shift_id)\n        if _has_started'),
]
for path, old, new in M:
    p = Pat
... [495 more characters]
````
<details><summary>result, 4404 chars</summary>

````
killed | shiftbook/signups.py | return now > times.parse(shift["starts_at"]) | FAILED tests/test_platform.py::test_times_are_utc_with_z - AssertionError: {"...
killed | shiftbook/signups.py | if False:
            raise | FAILED tests/test_platform.py::test_times_are_utc_with_z - AssertionError: {"...
killed | shiftbook/signups.py | ).fetchone() and False:
            raise ApiError | FAILED tests/test_signup.py::test_refused_signups - AssertionError
killed | shiftbook/signups.py | if False: | FAILED tests/test_platform.py::test_concurrent_signups_of_one_person - assert...
killed | shiftbook/signups.py | free = True | FAILED tests/test_platform.py::test_concurrent_signups_never_overbook - asser...
killed | shiftbook/signups.py | "position": shift["waiting"] | FAILED tests/test_platform.py::test_concurrent_signups_never_overbook - asser...
killed | shiftbook/signups.py | pass | FAILED tests/test_promotion.py::test_the_first_eligible_person_is_promoted - ...
killed | shiftbook/signups.py | True and | FAILED tests/test_signup.py::test_coordinators_are_never_locked[moment0] - As...
killed | shiftbook/signups.py | and True | FAILED tests/test_signup.py::test_drop_out - AssertionError: assert 409 == 204
killed | shiftbook/signups.py | < LOCKED | FAILED tests/test_signup.py::test_drop_out - AssertionError
killed | shiftbook/signups.py | timedelta(hours=23) | FAILED tests/test_signup.py::test_drop_out - AssertionError
killed | shiftbook/signups.py | caller: auth.SignedIn
) -> None | FAILED tests/test_platform.py::test_sign_in_and_roles - AssertionError: {"err...
SURVIVED | shiftbook/signups.py | ORDER BY signups.seq | 
killed | shiftbook/signups.py | body: dict | list | None = None | 
killed | shiftbook/promotion.py | shifts.starts_at <= ? AND ? <= shifts.ends_at | FAILED tests/test_signup.py::test_refused_signups - KeyError: 'status'
killed | shiftbook/promotion.py |  | FAILED tests/test_promotion.py::test_the_first_eligible_person_is_promoted - ...
killed | shiftbook/promotion.py | WHERE starts_at >= ? ORDER | FAILED tests/test_promotion.py::test_nobody_is_promoted_into_a_started_shift[late0]
killed | shiftbook/promotion.py | WHERE ? IS NOT NULL ORDER BY starts_at, seq | FAILED tests/test_promotion.py::test_nobody_is_promoted_into_a_started_shift[late0]
killed | shiftbook/promotion.py | ORDER BY seq", | FAILED tests/test_promotion.py::test_of_two_overlapping_shifts_only_the_earlier_one[first1-second1]
killed | shiftbook/promotion.py | ORDER BY starts_at, seq DES
... [1904 more characters]
````
</details>

**10. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path("tests/test_signup.py"); t=p.read_text()
old='''    assert_error(client.get("/shifts/abc/people", headers=as_ann), 404, "not_found")
'''
assert old in t
p.write_text(t.replace(old, old+'''
    # ben joined before dan and got the place after dan.
    drop_out(client, as_ben, other)
    drop_out(client, as_cat, shift)
    assert on_shift(client, admin, shift) == ([dan, ben], [])
'''))
EOF
cat > /tmp/mutate2.py <<'EOF'
import subprocess
from pathlib import Path
for path, old, new in [
 ("shiftbook/signups.py","ORDER BY signups.confirmed_order, signups.seq","ORDER BY signups.seq"),
 ("shiftbook/signups.py",",\n    body: NoFields | None = None\n" if False else ", body: NoFields | None = None",""),
]:
    p=Path(path); src=p.read_text(); assert old in src, old
    p.write_text(src.replace(old,new,1))
    r=subprocess.run("uv run pytest -q -p no:warnings -p no:cacheprovider".split(),capture_output=True,text=True); p.write_text(src)
    print(r.returncode, r.stdout[-600:])
EOF
python3 /tmp/mutate2.py; grep -n "def sign_up" -A3 shiftbook/signups.py; uv run pytest -q -p no:warnings 2>&1 | tail -3; git diff --stat
````
<details><summary>result, 2031 chars</summary>

````
1 n_shift(client, admin, shift) == ([dan, ben], [])
E       AssertionError: assert (['0ac9819fca...10a2aaa'], []) == (['14559013c7...74e6e84'], [])
E         
E         At index 0 diff: ['0ac9819fcaac425588481dcfe74e6e84', '14559013c7c1413a95baaa86310a2aaa'] != ['14559013c7c1413a95baaa86310a2aaa', '0ac9819fcaac425588481dcfe74e6e84']
E         Use -v to get more diff

tests/test_signup.py:232: AssertionError
=========================== short test summary info ============================
FAILED tests/test_signup.py::test_who_is_on_a_shift - AssertionError: assert ...
1 failed, 53 passed in 2.73s

1 esponse, status, code):
        """The POL-ERRORS shape: exactly a code and a non-empty message."""
>       assert response.status_code == status, response.text
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: {"id":"8d7ca04565244e15b9bcf4ea5d24582d","shift_id":"2aecf97a9a6b45e88f812e50e9d8e521","person_id":"first-coordinator","status":"confirmed"}

tests/helpers.py:51: AssertionError
=========================== short test summary info ============================
FAILED tests/test_signup.py::test_nobody_signs_up_someone_else - AssertionErr...
1 failed, 53 passed in 2.79s

28:def sign_up(
29-    shift_id: str, request: Request, caller: auth.SignedIn, body: NoFields | None = None
30-) -> dict:
31-    signup_id = uuid.uuid4().hex
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
......................................................                   [100%]
54 passed in 2.53s
 shiftbook/db.py        | 12 ++++++++
 shiftbook/main.py      |  3 +-
 shiftbook/shifts.py    | 83 +++++++++++++++++++++++++++++++++++++++-----------
 tests/conftest.py      |  7 +++++
 tests/helpers.py       | 48 +++++++++++++++++++++++++++++
 tests/test_platform.py | 77 +++++++++++++++++++++++++++++++++++++++++-----
 tests/test_shifts.py   | 50 +++++++++++++++++++++++++++++-
 7 files changed, 253 insertions(+), 27 deletions(-)
````
</details>

**11. Bash** 
````
python3 - <<'EOF'
import json
from pathlib import Path
def edit(path, fn):
    p=Path("specgraph/nodes")/path; n=json.loads(p.read_text()); fn(n)
    p.write_text(json.dumps(n,indent=2,ensure_ascii=False)+"\n")
def more(n, tests, asserts, constraints=()):
    v=n["verification"][0]
    v["command"]+="".join(" "+t for t in tests); v["asserts"]+=asserts
    if constraints: n.setdefault("constraints",[]).extend(constraints)
edit("behaviors/SIGNUP-01.json", lambda n: more(n,["tests/test_signup.py::test_nobody_signs_up_someone_else"],
  ["a body naming a person, or a body that is not an object, answers 422 and signs nobody up","an empty object is accepted like no body"],
  ["The request takes no body: an empty object is accepted like none, any field or other JSON value answers 422 invalid."]))
edit("behaviors/SIGNUP-03.json", lambda n: more(n,["tests/test_signup.py::test_already_signed_up_is_reported_before_overlap"],
  ["a second signup is reported as already_signed_up, not overlap, when both apply"]))
edit("behaviors/SIGNUP-04.json", lambda n: more(n,["tests/test_signup.py::test_coordinators_are_never_locked","tests/test_signup.py::test_the_lock_works_for_the_earliest_possible_shift","tests/test_promotion.py::test_a_place_promoted_into_late_is_binding"],
  ["a coordinator is not locked just before, at or after the start","a shift less than 24 hours after the earliest representable time answers too_late, not 500","a place got by promotion inside the last 24 hours is locked too"]))
edit("behaviors/SHIFTS-03.json", lambda n: more(n,[],
  ["a started shift can still be changed, and raising its places promotes nobody"],
  ["A shift that has started or is over can be changed like any other."]))
edit("policies/POL-PROMOTE.json", lambda n: more(n,[],["of two shifts with the same start, the one planned first is filled first"]))
edit("policies/POL-ATOMIC.json", lambda n: more(n,["tests/test_platform.py::test_concurrent_signups_of_one_person"],
  ["20 simultaneous signups of one person for one shift yield one signup, and for 20 overlapping shifts one confirmed place"]))
p=Path("tests/test_shifts.py"); t=p.read_text()
t+='''
    # A started shift can still be changed; nobody is promoted into it.
    set_now(datetime(2026, 5, 1, 10, tzinfo=UTC))
    response = change({"title": "Past", "places": 4})
    assert response.status_code == 200, response.text
    assert (response.json()["title"], response.json()["places"]) == ("Past", 4)
    assert counts(client, admin, shift["id"]) == (3, 1)
'''
p.write_text(t)
EOF
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log: U2

- SIGNUP-01: "POST /shifts/{id}/signup (no body)" does not say what a sent body does. POL-ERRORS
  ("unknown extra fields answer 422") suggested refusing it. Wanted: a stated behaviour. Source:
  own assumption. Accepted none or `{}`, refused the rest, wrote it into SIGNUP-01. Minor.
- SHIFTS-03: silent on changing a shift that has started or is over. Source: own assumption
  (all
... [826 more characters]
````
<details><summary>result, 5911 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
......................................................                   [100%]
54 passed in 2.90s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
19 files already formatted
ok: 0 error(s), 0 warning(s)
fmt=0
 M shiftbook/db.py
 M shiftbook/main.py
 M shiftbook/shifts.py
 M specgraph/nodes/behaviors/SHIFTS-03.json
 M specgraph/nodes/behaviors/SIGNUP-01.json
 M specgraph/nodes/behaviors/SIGNUP-03.json
 M specgraph/nodes/behaviors/SIGNUP-04.json
 M specgraph/nodes/policies/POL-ATOMIC.json
 M specgraph/nodes/policies/POL-PROMOTE.json
 M tests/conftest.py
 M tests/helpers.py
 M tests/test_platform.py
 M tests/test_shifts.py
?? shiftbook/promotion.py
?? shiftbook/signups.py
?? tests/test_promotion.py
?? tests/test_signup.py
== uv run pytest tests/test_signup.py::test_take_a_place tests/test_signup.py::test_nobody_signs_up_someone_else
2 passed in 0.09s
== uv run pytest tests/test_signup.py::test_join_waiting_list
1 passed in 0.07s
== uv run pytest tests/test_signup.py::test_refused_signups tests/test_signup.py::test_already_signed_up_is_reported_before_overlap
2 passed in 0.14s
== uv run pytest tests/test_signup.py::test_drop_out tests/test_signup.py::test_coordinators_are_never_locked tests/test_signup.py::test_the_lock_works_for_the_earliest_possible_shift tests/test_promotion.py::test_a_place_promoted_into_late_is_binding
6 passed in 0.21s
== uv run pytest tests/test_signup.py::test_coordinator_removes
1 passed in 0.09s
== uv run pytest tests/test_signup.py::test_who_is_on_a_shift
1 passed in 0.10s
== uv run pytest tests/test_shifts.py::test_change_shift
1 passed in 0.12s
== uv run pytest tests/test_promotion.py
8 passed in 0.38s
== uv run pytest tests/test_platform.py::test_every_error_has_the_same_shape
1 passed in 0.06s
== uv run pytest tests/test_platform.py::test_sign_in_and_roles
1 passed in 0.18s
== uv run pytest tests/test_platform.py::test_times_are_utc_with_z
1 passed in 0.07s
== uv run pytest tests/test_platform.py::test_concurrent_signups_never_overbook tests/test_platform.py::test_concurrent_signups_of_one_person
2 passed in 0.57s
== uv run pytest tests/test_signup.py
13 pa
... [3411 more characters]
````
</details>

**12. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
Add signing up, waiting lists, dropping out and changing shifts

Implements SIGNUP-01 to SIGNUP-06 and SHIFTS-03, with POL-PROMOTE and the
concurrency, clock and unknown-id checks that needed signing up to exist.

Open decisions:
- Signup accepts no body or {}, anything else answers 422; alternative: ignore a body (SIGNUP-01)
- A started or finished shift can still be changed; alternative: refuse (SHIFTS-03)
EOF
git status --short; ursus sync --code shiftbook tests; ursus check --strict
````
<details><summary>result, 861 chars</summary>

````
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
````
</details>

**13. Bash** 
````
ursus sync --code shiftbook --code tests; echo $?
cat >> /work/handoff/worklog.md <<'EOF'
- `ursus sync --code PATH...` (skill ursus-implement, step 6): `--code shiftbook tests` failed with a
  raw `git rev-list` usage error, as the second path was read as a revision range. Wanted: both paths
  taken, or a clear message. Source: trying `--code shiftbook --code tests`, which works. Minor.
EOF
git log --oneline | head -2; git status --short
````
<details><summary>result, 188 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
0
ccf6ee2 Add signing up, waiting lists, dropping out and changing shifts
c4158db Add the project skeleton, sign-in, people and shift planning
````
</details>

U2 is built and committed as one commit (`ccf6ee2`): signing up, the waiting list, dropping out, coordinator removal, the who's-on-a-shift list and `PATCH /shifts/{id}`. `GET /shifts` now shows real `taken` and `waiting` counts.

**Code**
- `shiftbook/signups.py` holds the new signup endpoints.
- `shiftbook/promotion.py` moves waiting people into free places.
- `shiftbook/shifts.py` has the `PATCH` endpoint and the counts.
- `shiftbook/db.py` has a new `signups` table.
- Tests are in the new `tests/test_signup.py` and `tests/test_promotion.py`, plus additions to the shift and platform tests.

**Checks**
- `uv run pytest`: 54 passed.
- The verification commands of the brief's behaviors and rules all passed.
- `ruff check` and `ruff format --check`: clean.
- `ursus check --strict`: 0 errors, 0 warnings. `ursus fmt --check`: passed.
- `ursus sync --code shiftbook --code tests`: ok.
- **Breaking the code on purpose:** I changed the lines behind the main rules one at a time, about 30 changes. One went unnoticed (the confirmed list sorted by joining order instead of the order places were given), so I added a test that catches it.
- **Skipped:** I did not run the new tests against the old source, as the implement skill asks. The endpoints didn't exist there, so the failures would have shown little.

**Nodes changed**
- **`SIGNUP-01`:** records what a request body does, and adds its test.
- **`SHIFTS-03`:** records that started shifts can be changed.
- **`SIGNUP-03`, `SIGNUP-04`, `POL-PROMOTE`, `POL-ATOMIC`:** added tests and the properties they check.

**Choices for you to overrule** (also in the commit message)
- **Signup body:** no body or `{}` is accepted, anything else gets 422. Without this, a coordinator sending `{"person_id": ...}` would silently sign up themselves. The alternative is to ignore the body.
- **Changing old shifts:** a started or finished shift can still have its title or places changed, and nobody is moved into it. The alternative is to refuse.

I followed the rest of the brief as written. The work log in `/work/handoff/worklog.md` has three minor entries: the two gaps above, and `ursus sync` needing `--code` repeated for each path.
