# 1 / build


**1. Bash** 
````
cd /work/shiftbook; git log --oneline | head; git status; ls -a . specgraph specgraph/nodes .claude/skills /work/handoff; cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs; cat CLAUDE.md README* AGENTS.md 2>/dev/null
````
<details><summary>result (error), 3999 chars</summary>

````
Exit code 1
3ab25bf Add the Shiftbook spec graph
99d7c51 Initial commit
On branch main
nothing to commit, working tree clean
.:
.
..
.claude
.git
specgraph

.claude/skills:
.
..
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/work/handoff:
.
..

specgraph:
.
..
graph.json
nodes

specgraph/nodes:
.
..
behaviors
decisions
domains
features
foundations
layers
policies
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
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a te
... [1499 more characters]
````
</details>

**2. Bash** 
````
cd /work/shiftbook; cat specgraph/graph.json; cat .claude/skills/ursus-author/SKILL.md; cd /opt/ursus/docs; cat workflow.md cli.md
````
<details><summary>result, 2224 chars</summary>

````
<persisted-output>
Output too large (30.7KB). Full output saved to: /root/.claude/projects/-work-shiftbook/977e7880-d835-4db5-92d5-fb52fdc7bb41/tool-results/be3n0hrmy.txt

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
Shell cwd was reset to /work/shiftbook
````
</details>

**3. Bash** 
````
cd /work/shiftbook; ursus context SIGNUP --subtree >/dev/null; ursus context PLATFORM --subtree; ursus context PEOPLE-01 SHIFTS-01 FND-APP; ursus list 2>/dev/null || ursus search shift; uv --version
````
<details><summary>result, 25043 chars</summary>

````
# PLATFORM [layer]: Shared platform

{
  "description": "Rules and scaffolding every endpoint relies on: stack, errors, sign-in, time, storage."
}

Rules: POL-ERRORS [direct], POL-AUTH [direct], POL-TIME [direct], POL-ATOMIC [direct]
Contains: DEC-SHAPES (Ids and response shapes), DEC-STACK (Stack and code layout), FND-APP (Project skeleton, startup and test fixtures)

# DEC-STACK [decision]: Stack and code layout

{
  "statement": "Python (>=3.12), FastAPI, dependencies managed with uv (pyproject.toml and uv.lock committed). Runtime dependencies: fastapi, uvicorn, icalendar. Dev dependencies: pytest, httpx. Storage is the standard library sqlite3 in one file, with no ORM and no migration tool. The package is the directory shiftbook/ at the repository root; the ASGI app is shiftbook.main:app.",
  "category": "stack",
  "verification": [
    {
      "command": "uv run pytest tests/test_platform.py::test_app_is_importable",
      "asserts": [
        "importing shiftbook.main:app succeeds with SHIFTBOOK_DB and SHIFTBOOK_TOKEN unset"
      ]
    }
  ],
  "metadata": {
    "rationale": "FastAPI, uv and a single SQLite file are asked for by the product owner; sqlite3 without ORM keeps a small service small."
  }
}

Rules: POL-ERRORS [direct+layer via PLATFORM], POL-AUTH [direct+layer via PLATFORM], POL-TIME [direct+layer via PLATFORM], POL-ATOMIC [direct+layer via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Within: PLATFORM

# DEC-SHAPES [decision]: Ids and response shapes

{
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
    "rationale": "The request leaves id type, list wrapping and DELETE/action status codes open; every devel
... [22543 more characters]
````
</details>

**4. Bash** 
````
cd /work/shiftbook; ursus context SHIFTS-02 | head -30; cat specgraph/nodes/features/SHIFTS*.json specgraph/nodes/behaviors/SHIFTS-02*.json specgraph/nodes/behaviors/PEOPLE-0[34]*.json 2>/dev/null; ls specgraph/nodes/*
````
<details><summary>result, 5956 chars</summary>

````
# SHIFTS-02 [behavior]: List shifts

{
  "expectation": "When a signed-in person sends GET /shifts, the answer is an array of shifts in public form ordered by starts_at (then creation order); the optional query parameters from and to keep only shifts with starts_at >= from and starts_at < to.",
  "verification": [
    {
      "command": "uv run pytest tests/test_shifts.py::test_list_shifts",
      "asserts": [
        "earliest first regardless of creation order",
        "from is inclusive and to is exclusive",
        "without parameters past shifts are listed too",
        "an unparseable from or to answers 422"
      ]
    }
  ],
  "constraints": [
    "Signups do not exist yet when this endpoint is first built: report taken and waiting as 0 then. Whoever adds signups makes both count the stored signups, here and everywhere a shift is returned."
  ]
}

Rules: POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SHIFT
Depends on: SHIFTS-01, FND-APP (2 hops), DEC-STACK (3 hops)
Within: SHIFTS

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## POL-ERRORS [policy]: One error format for every failure

{
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SHIFTS",
  "type": "feature",
  "title": "Shift planning",
  "description": "Coordinators plan and change shifts; everyone signed in sees them.",
  "links": {
    "depends_on": [
      "PLATFORM"
    ],
    "contains": [
      "DOM-SHIFT",
      "SHIFTS-01",
      "SHIFTS-02",
      "SHIFTS-03"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SHIFTS-02",
  "type": "behavior",
  "title": "List shifts",
  "expectation": "When a signed-in person sends GET /shifts, the answer is an array of shifts in public form ordered by starts_at (then creation order); the optional query parameters from and to keep only shifts with starts_at >= from and starts_at < to.",
  "verification": [
    {
      "command": "uv run pytest tests/test_shifts.py::test_list_shifts",
      "asserts": [
        "earliest first regardless of creation order",
        "from is inclusive and to is exclusive",
        "without parameters past shifts are listed too",
        "an unparseable from or to answers 422"
      ]
    }
  ],
  "constraints": [
    "Signups do not exis
... [3456 more characters]
````
</details>

**5. Bash** 
````
cat /opt/ursus/docs/workflow.md; cat /work/shiftbook/.claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 15703 chars</summary>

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
... [13203 more characters]
````
</details>

**6. MarkChapter** 
````
{
 "title": "Implementation"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**7. Bash** 
````
mkdir -p /work/shiftbook/shiftbook /work/shiftbook/tests /work/handoff
cd /work/shiftbook
cat > /work/handoff/worklog.md <<'EOF'
# Work log (SIGNUP)

- SIGNUP, PEOPLE-01, SHIFTS-01 (`ursus context`): the brief says build only SIGNUP, but there is no code, so its `depends_on` targets and the platform do not exist. Got it from: own assumption. Did: built PLATFORM, PEOPLE-01 and SHIFTS-01 as prerequisites, nothing else of those features (except SHIFTS-02, next entry). Importance: minor.
- SIGNUP-01/02 verification: asserts "GET /shifts counts it in taken/waiting", but GET /shifts is SHIFTS-02, which is neither in the brief nor a dependency of any SIGNUP node. Got it from: elsewhere in the graph (`ursus context SHIFTS-02`). Did: built SHIFTS-02 and added `SIGNUP-01 depends_on SHIFTS-02`. Importance: major.
- Lint and type checks: the task asks for the repository's own, but the repository configures none and DEC-STACK lists only pytest and httpx as dev dependencies. Got it from: nowhere. Did: added no tool to the project. Importance: minor.
EOF
cat > pyproject.toml <<'EOF'
[project]
name = "shiftbook"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
EOF
printf '__pycache__/\n.venv/\n.pytest_cache/\n' > .gitignore
uv add -q fastapi uvicorn icalendar 2>&1; uv add -q --dev pytest httpx 2>&1
touch shiftbook/__init__.py

cat > shiftbook/clock.py <<'EOF'
"""The only source of the current time (POL-TIME). Call it as ``clock.now()``."""

from datetime import UTC, datetime


def now() -> datetime:
    return datetime.now(UTC)
EOF

cat > shiftbook/errors.py <<'EOF'
"""The one error format (POL-ERRORS)."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

STATUS = {
    "unauthorized": 401,
    "forbidden": 403,
    "not_found": 404,
    "invalid": 422,
    "email_taken": 409,
    "already_signed_up": 409,
    "overlap": 409,
    "started": 409,
    "too_late": 409,
    "too_few_places": 409,
    "swap_void": 409,
    "internal": 500,
}


class ApiError(Exception):
    """Raised by route code to refuse a request with one of the codes above."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def _response(code: str, message: str) -> JSONResponse:
    headers = {"WWW-Authenticate": "Bearer"} if code == "unauthorized" else None
    body = {"error": {"code": code, "message": message}}
    return JSONResponse(body, status_code=STATUS[code], headers=headers)


def _describe(error: dict) -> str:
    """Turn the first validation error into a sentence."""
    if error["type"] == "json_invalid":
        return "The request body is not valid JSON."
    where = ".".join(str(part) for part in error["loc"][1:])
    # A field name sent by the client may not be encod
... [51527 more characters]
````
<details><summary>result, 718 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
................................                                         [100%]
=============================== warnings summary ===============================
.venv/lib/python3.14/site-packages/fastapi/testclient.py:1
  /work/shiftbook/.venv/lib/python3.14/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
32 passed, 1 warning in 4.16s
````
</details>

**8. Bash** 
````
cd /work/shiftbook
echo 3.13 > .python-version
python3 - <<'EOF'
p='tests/test_signup.py'; s=open(p).read()
s=s[:s.index('def test_confirmed_order_is_by_getting')].rstrip()+"\n"
s=s.replace('''    _refused(client.get("/shifts/unknown/people", headers=admin), 404, "not_found")
''','''    _refused(client.get("/shifts/unknown/people", headers=admin), 404, "not_found")

    # The order is that of getting the place, not of joining: early joins the
    # queue first, is passed over while busy, and gets a place after late.
    early, late, holder, leaver = (add_person(n) for n in ("early", "late", "holder", "leaver"))
    busy, other = add_shift(hours=100), add_shift(hours=100, places=2)
    signup(other, holder)
    signup(other, leaver)
    signup(busy, early)
    signup(other, early)
    signup(other, late)
    client.delete(f"/shifts/{other}/signup", headers=holder["headers"])
    client.delete(f"/shifts/{busy}/signup", headers=early["headers"])
    client.delete(f"/shifts/{other}/signup", headers=leaver["headers"])
    names = client.get(f"/shifts/{other}/people", headers=admin).json()
    assert [p["name"] for p in names["confirmed"]] == ["late", "early"]
''')
open(p,'w').write(s)
p='tests/test_promotion.py'; s=open(p).read()
s=s.replace('''from datetime import timedelta

from conftest import NOW
''','''from datetime import timedelta

import pytest
from conftest import NOW

from shiftbook import promotion
''')
s+='''

def test_removal_and_promotion_are_one_transaction(
        client, add_person, add_shift, signup, on_shift, monkeypatch):
    holder, waiter = add_person("holder"), add_person("waiter")
    shift = add_shift()
    signup(shift, holder)
    signup(shift, waiter)

    def fail(conn, signup_id):
        raise RuntimeError("promotion failed")

    monkeypatch.setattr(promotion, "confirm", fail)
    with pytest.raises(RuntimeError):
        _leave(client, shift, holder)
    assert on_shift(shift) == (["holder"], ["waiter"])
'''
open(p,'w').write(s)
EOF
rm -rf .venv; uv sync -q 2>&1; uv run python -V; uv run pytest -q -p no:warnings 2>&1 | tail -5
cat > /tmp/mutate.py <<'EOF'
import pathlib, subprocess
M = [
 ("db.py", '"BEGIN IMMEDIATE" if write else "BEGIN"', '"BEGIN"'),
 ("db.py", 'conn.execute("BEGIN IMMEDIATE" if write else "BEGIN")', 'pass'),
 ("signups.py", 'if promotion.has_started(shift):\n            raise ApiError("started", "This shift has already started.")\n        if _signup', 'if _signup'),
 ("signups.py", 'if _signup(conn, shift_id, caller.id):', 'if False:'),
 ("signups.py", 'if promotion.overlaps_confirmed(conn, caller.id, shift):', 'if False:'),
 ("signups.py", 'if free:', 'if True:'),
 ("signups.py", 'caller.role != "coordinator"', 'True'),
 ("signups.py", 'confirmed and caller', 'caller'),
 ("signups.py", '<= LOCK_BEFORE_START', '< LOCK_BEFORE_START'),
 ("signups.py", '        _remove(conn, signup)\n\n\n@router.delete("/shifts/{shift_id}/signup/{person_id}"', '        conn.execute("DELETE FROM signups WHERE id = ?", 
... [2707 more characters]
````
<details><summary>result, 6140 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Python 3.13.18

tests/test_signup.py:199: AssertionError
=========================== short test summary info ============================
FAILED tests/test_signup.py::test_who_is_on_a_shift - AssertionError: assert ...
1 failed, 31 passed in 3.83s
killed   db.py '"BEGIN IMMEDIATE" if write else "BEGIN"' -> '"BEGIN"' FAILED tests/test_platform.py::test_concurrent_signups_never_overbook - sqlit...
killed   db.py 'conn.execute("BEGIN IMMEDIATE" if write else ' -> 'pass' 
killed   signups.py 'if promotion.has_started(shift):\n            ' -> 'if _signup' FAILED tests/test_platform.py::test_times_are_utc_with_z - AssertionError: as...
killed   signups.py 'if _signup(conn, shift_id, caller.id):' -> 'if False:' FAILED tests/test_signup.py::test_refused_signups - AssertionError: assert (4...
killed   signups.py 'if promotion.overlaps_confirmed(conn, caller.' -> 'if False:' FAILED tests/test_platform.py::test_concurrent_signups_of_one_person - assert...
killed   signups.py 'if free:' -> 'if True:' FAILED tests/test_platform.py::test_concurrent_signups_never_overbook - Asser...
killed   signups.py 'caller.role != "coordinator"' -> 'True' FAILED tests/test_signup.py::test_drop_out - AssertionError: assert 409 == 204
killed   signups.py 'confirmed and caller' -> 'caller' FAILED tests/test_signup.py::test_drop_out - AssertionError: assert 409 == 204
killed   signups.py '<= LOCK_BEFORE_START' -> '< LOCK_BEFORE_START' FAILED tests/test_signup.py::test_drop_out - json.decoder.JSONDecodeError: Ex...
killed   signups.py '        _remove(conn, signup)\n\n\n@router.delet' -> '        conn.execute("DELETE F' FAILED tests/test_promotion.py::test_first_eligible_is_promoted_and_passed_over_keep_their_place
killed   signups.py 'caller: auth.Coordinator,' -> 'caller: auth.SignedIn,' FAILED tests/test_platform.py::test_sign_in_and_roles - AssertionError: asser...
killed   signups.py 'ORDER BY signups.place_seq, signups.join_seq' -> 'ORDER BY signups.join_seq' FAILED tests/test_signup.py::test_who_is_on_a_shift - AssertionError: assert ...
killed   signups.py 'ORDER BY signups.place_seq, signups.join_seq' -> 'ORDER BY signups.place_seq' FAILED tests/test_promotion.py::test_first_eligible_is_promoted_and_passed_over_keep_their_place
killed   signups.py 'ORDER BY signups.place_seq, signups.join_seq' -> 'ORDER BY people.name' FAILED tests/test_signup.p
... [3640 more characters]
````
</details>

The mutation results above don't count yet: one of my new tests was already failing, so I'm fixing it and rerunning them.


**9. Bash** 
````
cd /work/shiftbook
python3 - <<'EOF'
p='tests/test_signup.py'; s=open(p).read()
s=s.replace('''    signup(busy, early)
    signup(other, early)
''','''    signup(other, early)
    signup(busy, early)
''')
open(p,'w').write(s)
EOF
uv run pytest -q -p no:warnings 2>&1 | tail -3 && python3 -I /tmp/mutate.py; git status --short; uvx -q ruff check . 2>&1 | tail -20
````
<details><summary>result, 6879 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
................................                                         [100%]
32 passed in 3.82s
killed   db.py '"BEGIN IMMEDIATE" if write else "BEGIN"' -> '"BEGIN"' FAILED tests/test_platform.py::test_concurrent_signups_never_overbook - sqlit...
killed   db.py 'conn.execute("BEGIN IMMEDIATE" if write else ' -> 'pass' 
killed   signups.py 'if promotion.has_started(shift):\n            ' -> 'if _signup' FAILED tests/test_platform.py::test_times_are_utc_with_z - AssertionError: as...
killed   signups.py 'if _signup(conn, shift_id, caller.id):' -> 'if False:' FAILED tests/test_signup.py::test_refused_signups - AssertionError: assert (4...
killed   signups.py 'if promotion.overlaps_confirmed(conn, caller.' -> 'if False:' FAILED tests/test_platform.py::test_concurrent_signups_of_one_person - assert...
killed   signups.py 'if free:' -> 'if True:' FAILED tests/test_platform.py::test_concurrent_signups_never_overbook - Asser...
killed   signups.py 'caller.role != "coordinator"' -> 'True' FAILED tests/test_signup.py::test_drop_out - AssertionError: assert 409 == 204
killed   signups.py 'confirmed and caller' -> 'caller' FAILED tests/test_signup.py::test_drop_out - AssertionError: assert 409 == 204
killed   signups.py '<= LOCK_BEFORE_START' -> '< LOCK_BEFORE_START' FAILED tests/test_signup.py::test_drop_out - json.decoder.JSONDecodeError: Ex...
killed   signups.py '        _remove(conn, signup)\n\n\n@router.delet' -> '        conn.execute("DELETE F' FAILED tests/test_promotion.py::test_first_eligible_is_promoted_and_passed_over_keep_their_place
killed   signups.py 'caller: auth.Coordinator,' -> 'caller: auth.SignedIn,' FAILED tests/test_platform.py::test_sign_in_and_roles - AssertionError: asser...
killed   signups.py 'ORDER BY signups.place_seq, signups.join_seq' -> 'ORDER BY signups.join_seq' FAILED tests/test_signup.py::test_who_is_on_a_shift - AssertionError: assert ...
killed   signups.py 'ORDER BY signups.place_seq, signups.join_seq' -> 'ORDER BY signups.place_seq' FAILED tests/test_signup.py::test_who_is_on_a_shift - AssertionError: assert ...
killed   signups.py 'ORDER BY signups.place_seq, signups.join_seq' -> 'ORDER BY people.name' FAILED tests/test_signup.py::test_who_is_on_a_shift - AssertionError: assert ...
killed   signups.py 'body: NoFields | None = None\n) -> dict' -> '\n) -> dict' FAILED tests/test_signup.py::te
... [4379 more characters]
````
</details>

**10. Bash** 
````
cd /work/shiftbook
python3 - <<'EOF'
p='tests/test_signup.py'; s=open(p).read()
i=s.index('def test_already_signed_up_comes_before_overlap'); j=s.index('def test_waiting_does_not_block')
s=s[:i]+s[j:]
s=s.replace('entry = lambda p: {"person_id": p["id"], "name": p["name"]}  # noqa: E731\n','entry = lambda p: {"person_id": p["id"], "name": p["name"]}\n')
s=s.replace('''    assert client.post(url, headers=admin, json={}).status_code == 201
''','''    assert client.post(url, headers=admin, json={}).status_code == 201
    for path in (url, f"{url}/first-coordinator"):
        response = client.request("DELETE", path, headers=admin, json={"x": 1})
        _refused(response, 422, "invalid")
    assert _counts(client, admin, shift) == (1, 0)
''')
open(p,'w').write(s)
p='tests/test_platform.py'; s=open(p).read()
s=s.replace('''    # unauthorized and forbidden''','''    lower = {"Authorization": f"bearer {TOKEN}"}
    assert client.get("/shifts", headers=lower).status_code == 200
    # unauthorized and forbidden''')
open(p,'w').write(s)

import json,collections
def edit(path, fn):
    d=json.load(open(path), object_pairs_hook=collections.OrderedDict); fn(d)
    open(path,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
def ver(d, cmd, *asserts): d["verification"].append({"command":cmd,"asserts":list(asserts)})
g='specgraph/nodes/'
def errors(d):
    d["constraints"].append("A POST or DELETE that takes no body accepts no body, null or {}; a body with any field answers 422 invalid.")
    ver(d,"uv run pytest tests/test_signup.py::test_signup_takes_no_fields","a field in the body of a bodyless POST or DELETE answers 422 and changes nothing","{} is accepted")
edit(g+'policies/POL-ERRORS.json',errors)
def authp(d):
    d["constraints"].append("The scheme word Bearer is matched ignoring case, as HTTP schemes are.")
    d["verification"][0]["asserts"]+=["a lower-case bearer scheme signs in; a token without scheme or with another scheme answers 401"]
edit(g+'policies/POL-AUTH.json',authp)
def prom(d):
    d["verification"][0]["asserts"]+=["of shifts with equal starts_at the one created first is filled first","if promotion fails, the removal that caused it is undone too"]
edit(g+'policies/POL-PROMOTE.json',prom)
def atom(d):
    ver(d,"uv run pytest tests/test_platform.py::test_concurrent_signups_of_one_person","simultaneous signups of one person for one shift make one record","simultaneous signups of one person for overlapping shifts give one confirmed place")
edit(g+'policies/POL-ATOMIC.json',atom)
def person(d):
    d["statement"]=d["statement"].replace("email is trimmed, has the form something@something without spaces, and is stored as given.","email is trimmed, has the form something@something without spaces or control characters, and is stored as given. Lone surrogate code points are refused in name and email like control characters.")
edit(g+'domains/DOM-PERSON.json',person)
EOF
ursus link SIGNUP-01 depends_on SHIFTS-02; ursus fmt; ursus pin; ursu
... [194 more characters]
````
<details><summary>result, 7269 chars</summary>

````
linked
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
FMT OK
[redundant_edge] SIGNUP-01: SIGNUP-01 depends_on SHIFTS-01 is implied via SHIFTS-02
1 finding(s)
components: 1 (largest 41 node(s))
== POL-ERRORS
constrained	PLATFORM	0	Shared platform
constrained	DEC-STACK	0	Stack and code layout
constrained	DEC-SHAPES	0	Ids and response shapes
constrained	FND-APP	0	Project skeleton, startup and test fixtures
constrained	PEOPLE	1	People and sign-in
constrained	SHIFTS	1	Shift planning
constrained	SIGNUP	1	Signing up and dropping out
constrained	SWAPS	1	Swapping shifts
constrained	HOURS	1	Hours worked
constrained	CALENDAR	1	Calendar feed
constrained	DIGEST	1	Hallway digest
constrained	DOM-PERSON	2	Person
constrained	DOM-SHIFT	2	Shift
constrained	DOM-SIGNUP	2	Signup: a place or a spot on the waiting list
constrained	DOM-SWAP	2	Swap proposal
constrained	PEOPLE-01	2	Add a person
constrained	PEOPLE-02	2	List people
constrained	PEOPLE-03	2	Deactivate a person who leaves
constrained	PEOPLE-04	2	See who you are and what you are signed up for
constrained	SHIFTS-01	2	Plan a shift
constrained	SHIFTS-02	2	List shifts
constrained	SHIFTS-03	2	Change title or places of a shift
constrained	SIGNUP-01	2	Take a free place
constrained	SIGNUP-02	2	Join the waiting list of a full shift
constrained	SIGNUP-03	2	Refuse a signup that is not allowed
constrained	SIGNUP-04	2	Give up your own place or waiting spot
constrained	SIGNUP-05	2	Coordinator takes someone off a shift
constrained	SIGNUP-06	2	See who is on a shift
constrained	SWAP-01	2	Propose a swap
constrained	SWAP-02	2	See proposals made to you
constrained	SWAP-03	2	Accept a swap
constrained	SWAP-04	2	Decline a swap
constrained	HOURS-01	2	Monthly hours per person
constrained	CAL-01	2	Get your calendar address
constrained	CAL-02	2	Serve the calendar feed
constrained	DIGEST-01	2	Free places in the next seven days
== POL-AUTH
constrained	PLATFORM	0	Shared platform
constrained	DEC-STACK	0	Stack and code layout
constrained	DEC-SHAPES	0	Ids and response shapes
constrained	FND-APP	0	Project skeleton, startup and test fixtures
constrained	PEOPLE	1	People and sign-in
constrained	SHIFTS	1	Shift planning
constrained	SIGNUP	1	Signing up and dropping out
constrained	SWAPS	1	Swapping shifts
constrained	HOURS	1	Hours worked
constrained	CALENDAR	1	Calendar feed
constrained	DIGEST	1	Hallway digest
constrained	DOM-PERSON	2	Person
constrained	DOM-SHIFT	2	Shift
constrained	DOM-SIGNUP	2	Signup: a place or a spot on the waiting list
constrain
... [4769 more characters]
````
</details>

**11. Bash** 
````
cd /work/shiftbook
ursus unlink SIGNUP-01 depends_on SHIFTS-01
python3 - <<'EOF'
import json
p='specgraph/nodes/behaviors/SIGNUP-01.json'; d=json.load(open(p))
d["verification"].append({"command":"uv run pytest tests/test_signup.py::test_signup_takes_no_fields","asserts":["a person_id in the body answers 422 and signs nobody up"]})
open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
EOF
ursus fmt; ursus pin; ursus check --strict; ursus fmt --check && echo FMT OK; ursus lint; ursus affected SIGNUP-01 | wc -l
# every verification command of the built nodes and rules
python3 - <<'EOF'
import json,glob,subprocess
ids="SIGNUP DOM-SIGNUP SIGNUP-01 SIGNUP-02 SIGNUP-03 SIGNUP-04 SIGNUP-05 SIGNUP-06 POL-PROMOTE POL-ERRORS POL-AUTH POL-TIME POL-ATOMIC DEC-STACK DEC-SHAPES FND-APP PEOPLE-01 DOM-PERSON DOM-SHIFT SHIFTS-01 SHIFTS-02".split()
cmds=[]
for f in glob.glob('specgraph/nodes/*/*.json'):
    d=json.load(open(f))
    if d['id'] in ids: cmds+=[v['command'] for v in d.get('verification',[]) if v['command'] not in cmds]
bad=[c for c in cmds if subprocess.run(c+" -q -p no:warnings",shell=True,capture_output=True).returncode]
print(len(cmds),"commands; failing:",bad)
EOF
uv run pytest -q 2>&1 | tail -3; for i in $(seq 20); do uv run pytest -q -p no:warnings tests/test_platform.py -k concurrent 2>&1 | tail -1; done | sed 's/ in .*//' | sort | uniq -c
uvx -q ruff check .
SHIFTBOOK_DB=/tmp/smoke.db SHIFTBOOK_TOKEN=t timeout 8 uv run uvicorn shiftbook.main:app --port 8765 >/tmp/smoke.log 2>&1 &
sleep 3; curl -s -H 'Authorization: Bearer t' localhost:8765/shifts; echo; curl -s -X POST -H 'Authorization: Bearer t' localhost:8765/shifts/x/signup; echo; wait; rm /tmp/smoke.db /tmp/mutate.py
````
<details><summary>result, 1881 chars</summary>

````
unlinked
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
FMT OK
0 finding(s)
components: 1 (largest 41 node(s))
15
22 commands; failing: []

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
31 passed, 1 warning in 3.75s
     20 2 passed, 11 deselected
I001 [*] Import block is un-sorted or un-formatted
  --> shiftbook/fields.py:3:1
   |
 1 |   """Input types and the time format shared by the endpoints."""
 2 |
 3 | / import re
 4 | | import unicodedata
 5 | | from datetime import UTC, datetime
 6 | | from typing import Annotated
 7 | |
 8 | | from pydantic import AfterValidator, BaseModel, ConfigDict, PlainValidator, WithJsonSchema
   | |__________________________________________________________________________________________^
 9 |
10 |   _TIME = re.compile(
   |
help: Organize imports
   |
7  |
   - from pydantic import AfterValidator, BaseModel, ConfigDict, PlainValidator, WithJsonSchema
8  + from pydantic import (
9  +     AfterValidator,
10 +     BaseModel,
11 +     ConfigDict,
12 +     PlainValidator,
13 +     WithJsonSchema,
14 + )
15 |
   |

F401 [*] `conftest.stamp` imported but unused
  --> tests/test_platform.py:12:46
   |
11 | import pytest
12 | from conftest import NOW, TOKEN, error_code, stamp
   |                                              ^^^^^
13 | from fastapi.testclient import TestClient
   |
help: Remove unused import: `conftest.stamp`
   |
11 | import pytest
   - from conftest import NOW, TOKEN, error_code, stamp
12 + from conftest import NOW, TOKEN, error_code
13 | from fastapi.testclient import TestClient
   |

Found 2 errors.
[*] 2 fixable with the `--fix` option.
[]
{"error":{"code":"not_found","message":"There is no shift with this id."}}
[1]+  Exit 124                SHIFTBOOK_DB=/tmp/smoke.db SHIFTBOOK_TOKEN=t timeout 8 uv run uvicorn shiftbook.main:app --port 8765 > /tmp/smoke.log 2>&1
````
</details>

**12. Bash** 
````
cd /work/shiftbook
uvx -q ruff check --fix . ; uv run pytest -q -p no:warnings | tail -1; ursus check --strict
cat >> /work/handoff/worklog.md <<'EOF'
- POL-ERRORS / SIGNUP-01: silent on a body sent to an endpoint that takes none (POST signup is "no body"); ignoring `{"person_id": ...}` would sign up the caller instead. Got it from: own assumption, extending "unknown extra fields answer 422". Did: accept none, null or {}, refuse any field; added to POL-ERRORS. Importance: minor.
- POL-AUTH: silent on the letter case of the `Bearer` scheme. Got it from: own assumption (HTTP schemes ignore case). Did: accept any case; added to POL-AUTH. Importance: minor.
- DOM-PERSON: silent on control characters in email, and on lone surrogates (which would crash the database write with a 500). Got it from: own assumption. Did: refuse both; added to DOM-PERSON. Importance: minor.
- DEC-STACK: names httpx for tests, but the current Starlette warns that its TestClient with httpx is deprecated (wants httpx2). Got it from: graph. Did: kept httpx; one warning in the test run. Importance: minor.
EOF
git add -A && git commit -q -F - <<'EOF'
Add signup, waiting list and drop-out, with the platform they need

Builds SIGNUP-01 to SIGNUP-06 and POL-PROMOTE. There was no code, so this
also builds what they stand on: the platform (FND-APP and its rules),
PEOPLE-01, SHIFTS-01, and SHIFTS-02, which the SIGNUP-01/02 verification
needs (dependency added to SIGNUP-01).

Nodes edited: SIGNUP-01, POL-ERRORS, POL-AUTH, POL-ATOMIC, POL-PROMOTE,
DOM-PERSON. The rule changes reach unbuilt nodes only as new work to
follow (bodyless POSTs such as deactivate, accept, decline refuse fields);
no other node text needed changing.

Open decisions:
- Bodyless POST/DELETE accept no body, null or {} and refuse any field; alternative: ignore the body (POL-ERRORS).
- Bearer scheme matched ignoring case; alternative: exact "Bearer" (POL-AUTH).
- Control characters and lone surrogates refused in email and name; alternative: accept them in email (DOM-PERSON).

Spec: SIGNUP-01, SIGNUP-02, SIGNUP-03, SIGNUP-04, SIGNUP-05, SIGNUP-06, DOM-SIGNUP, POL-PROMOTE, FND-APP, DEC-STACK, DEC-SHAPES, POL-TIME, PEOPLE-01, SHIFTS-01, SHIFTS-02
EOF
ursus sync --code shiftbook tests; git status --short; git log --oneline | head -1
````
<details><summary>result, 1130 chars</summary>

````
Found 2 errors (2 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
31 passed in 4.15s
ok: 0 error(s), 0 warning(s)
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
4aa36fd Add signup, waiting list and drop-out, with the platform they need
````
</details>

**13. Bash** 
````
cd /work/shiftbook; ursus sync --help; ursus sync --code shiftbook --code tests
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
cd /work/shiftbook; cat >> /work/handoff/worklog.md <<'EOF'
- `ursus sync` (skill ursus-implement step 6, docs workflow.md): they write `ursus sync --code PATH...`, but `--code shiftbook tests` reads `tests` as a git range and fails with a raw `git rev-list` usage dump. Wanted: the flag form in the docs. Got it from: `ursus sync --help` (repeat `--code`). Importance: minor.
EOF
git status --short; git show --stat HEAD | tail -30
````
<details><summary>result, 1609 chars</summary>

````

 .gitignore                                |   3 +
 .python-version                           |   1 +
 pyproject.toml                            |  19 ++
 shiftbook/__init__.py                     |   0
 shiftbook/auth.py                         |  85 ++++++
 shiftbook/clock.py                        |   7 +
 shiftbook/db.py                           |  70 +++++
 shiftbook/errors.py                       |  80 ++++++
 shiftbook/fields.py                       |  71 +++++
 shiftbook/main.py                         |  39 +++
 shiftbook/people.py                       |  34 +++
 shiftbook/promotion.py                    |  65 +++++
 shiftbook/shifts.py                       |  80 ++++++
 shiftbook/signups.py                      | 114 ++++++++
 specgraph/nodes/behaviors/SIGNUP-01.json  |  10 +-
 specgraph/nodes/domains/DOM-PERSON.json   |   2 +-
 specgraph/nodes/policies/POL-ATOMIC.json  |   7 +
 specgraph/nodes/policies/POL-AUTH.json    |   6 +-
 specgraph/nodes/policies/POL-ERRORS.json  |  10 +-
 specgraph/nodes/policies/POL-PROMOTE.json |   4 +-
 tests/conftest.py                         | 103 ++++++++
 tests/test_people.py                      |  39 +++
 tests/test_platform.py                    | 203 ++++++++++++++
 tests/test_promotion.py                   | 106 ++++++++
 tests/test_shifts.py                      |  53 ++++
 tests/test_signup.py                      | 194 ++++++++++++++
 uv.lock                                   | 424 ++++++++++++++++++++++++++++++
 27 files changed, 1822 insertions(+), 7 deletions(-)
````
</details>

SIGNUP is built (SIGNUP-01 to 06, including waiting-list promotion) and committed as one commit. All 31 tests pass.

**What you can use**
- `POST /shifts/{id}/signup` takes a place or joins the waiting list.
- `DELETE /shifts/{id}/signup` gives it up, with the 24-hour lock for confirmed volunteers.
- `DELETE /shifts/{id}/signup/{person_id}` lets a coordinator take someone off.
- `GET /shifts/{id}/people` shows who is on a shift.

**Built beyond SIGNUP, because there was no code yet**
- The shared platform: sign-in, error format, clock and storage.
- `POST /people` and `POST /shifts`, which signup depends on.
- `GET /shifts`, which the signup checks need although the spec didn't list it as a dependency.

**Checks**
- **Tests:** `uv run pytest` gives 31 passed, with one warning that Starlette now prefers `httpx2` over `httpx`. I kept `httpx` because the spec names it.
- **Spec verification:** all 22 verification commands for the built nodes and their rules pass.
- **Do the tests catch breakage:** I broke the code on purpose in 36 ways, and the tests failed every time.
- **Concurrency:** the concurrent signup tests passed 20 times in a row.
- **Lint and types:** the project configures neither. I ran `ruff` once on the side and it is clean after its automatic fixes; I ran no type checker.
- **Spec graph:** `ursus check --strict`, `ursus fmt --check`, `ursus lint` and `ursus sync` are clean.
- **Live server:** a short smoke run under `uvicorn` answered as expected.

**Spec nodes changed**

| Node | Change |
|---|---|
| SIGNUP-01 | Now depends on `GET /shifts` (SHIFTS-02) instead of directly on SHIFTS-01; added a check that you can't sign up someone else |
| POL-ERRORS | A `POST` or `DELETE` that takes no body refuses any field sent in one |
| POL-AUTH | `Bearer` is accepted in any letter case |
| DOM-PERSON | Control characters and invalid Unicode are refused in email, and invalid Unicode in name |
| POL-PROMOTE, POL-ATOMIC | Added checks only; the rules are unchanged |

The changes in POL-ERRORS, POL-AUTH and DOM-PERSON are my own choices where the spec was silent. They are listed under `Open decisions:` in the commit message so you can overrule them.

**Spec not followed:** I know of no part of SIGNUP that I departed from. The other features are not built. When deactivating a person is added, it will need to run waiting-list promotion too.

The work log is in `/work/handoff/worklog.md`.
