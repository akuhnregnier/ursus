You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: `uv` with Python 3.13 and network access to PyPI.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Skeleton, sign-in, people and shift planning):

# FND-APP [foundation]: Project skeleton, startup and test fixtures

{
  "statement": "The uv project exists with shiftbook/main.py (app and lifespan), shiftbook/clock.py, shiftbook/errors.py, sign-in as a FastAPI dependency, database access, and tests/conftest.py. SHIFTBOOK_DB (path of the SQLite file) and SHIFTBOOK_TOKEN are read when the app starts up (lifespan), never at import; startup fails with a clear message if either is missing or empty. Startup creates any missing tables (CREATE TABLE IF NOT EXISTS) and keeps existing data.",
  "verification": [
    {
      "command": "uv run pytest tests/test_platform.py",
      "asserts": [
        "variables set after import but before startup are honoured",
        "startup without SHIFTBOOK_TOKEN fails",
        "data written before a restart on the same file is still there"
      ]
    }
  ],
  "constraints": [
    "pytest is configured in pyproject.toml so that \"uv run pytest\" works from the repository root (pythonpath [\".\"]).",
    "tests/conftest.py offers these fixtures, which all tests reuse: client (a TestClient entered as context manager so the lifespan runs, on a fresh database in tmp_path), admin (headers dict for the SHIFTBOOK_TOKEN), and set_now (a function taking a datetime that replaces shiftbook.clock.now for the rest of the test)."
  ]
}

Rules: POL-ERRORS [direct+layer via PLATFORM], POL-AUTH [direct+layer via PLATFORM], POL-TIME [direct+layer via PLATFORM], POL-ATOMIC [direct+layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Depends on: DEC-STACK
Within: PLATFORM

# PEOPLE-01 [behavior]: Add a person

{
  "expectation": "When a coordinator sends POST /people with name, email and role, the person is stored as active and the answer is 201 with {id, name, email, role, active, token}, where token signs in as that person.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people.py::test_add_person",
      "asserts": [
        "201 with all fields and a token that works as Bearer token with the given role",
        "an email already used, in other capitals too, answers 409 email_taken and adds nobody",
        "a role other than volunteer or coordinator, a bad email or an empty name answers 422",
        "a volunteer gets 403"
      ]
    }
  ]
}

Rules: POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-PERSON
Depends on: FND-APP, DEC-STACK (2 hops)
Within: PEOPLE

# PEOPLE-02 [behavior]: List people

{
  "expectation": "When a coordinator sends GET /people, the answer is an array of the public form of every person, deactivated ones and the first coordinator included, in the order they were added.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people.py::test_list_people",
      "asserts": [
        "everyone is listed with active flags",
        "no tokens in the answer",
        "a volunteer gets 403"
      ]
    }
  ]
}

Rules: POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-PERSON
Depends on: FND-APP, DEC-STACK (2 hops)
Within: PEOPLE

# SHIFTS-01 [behavior]: Plan a shift

{
  "expectation": "When a coordinator sends POST /shifts with title, starts_at, ends_at and places, the shift is stored and the answer is 201 with its public form, taken and waiting 0.",
  "verification": [
    {
      "command": "uv run pytest tests/test_shifts.py::test_plan_shift",
      "asserts": [
        "201 with all fields",
        "12 hours is accepted and 12 hours 1 second is 422",
        "ends_at equal to or before starts_at is 422",
        "places 0, 1.5 or \"2\" is 422",
        "a volunteer gets 403"
      ]
    }
  ]
}

Rules: POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SHIFT
Depends on: FND-APP, DEC-STACK (2 hops)
Within: SHIFTS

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
  "statement": "Every error response, whatever its cause, has a JSON body {\"error\": {\"code\": C, \"message\": M}} and nothing else. M is a non-empty plain-language English sentence that a new volunteer understands and that says what is wrong. Codes and statuses: unauthorized 401, forbidden 403, not_found 404, invalid 422, and with status 409: email_taken, already_signed_up, overlap, started, too_late, too_few_places, swap_void.",
  "severity": "hard",
  "verification": [
    {
      "command": "uv run pytest tests/test_platform.py::test_every_error_has_the_same_shape",
      "asserts": [
        "an unknown path answers 404 not_found in this shape",
        "a known path with an unsupported method answers 404 not_found (there is no 405)",
        "syntactically broken JSON, a wrong field type and a missing field answer 422 invalid (never 400, never the FastAPI \"detail\" body)",
        "an unexpected exception answers 500 with code internal in this shape, without leaking the exception text"
      ]
    }
  ],
  "constraints": [
    "When several errors apply the order is: unauthorized, forbidden, invalid, not_found, then the 409 codes. (Syntactically broken JSON may answer invalid even without a token.)",
    "Unknown extra fields in a request body answer 422 invalid.",
    "Framework errors (Starlette HTTPException, FastAPI RequestValidationError, unhandled exceptions) are all rewritten by handlers in one module, shiftbook/errors.py, which also offers the exception that route code raises with a code."
  ],
  "metadata": {
    "rationale": "The request demands one shape. 405 and 500 have no code in the request: 405 is folded into not_found, 500 gets the added code internal."
  }
}

## POL-AUTH [policy]: Bearer token sign-in and roles

{
  "statement": "Every endpoint needs the header Authorization: Bearer <token>, except the calendar feed GET /calendar/{secret}.ics (and the framework's /docs and /openapi.json, which stay public). A missing, malformed or unknown token, or the token of a deactivated person, answers 401 unauthorized. Coordinator-only endpoints answer 403 forbidden to volunteers: POST /people, GET /people, POST /people/{id}/deactivate, POST /shifts, PATCH /shifts/{id}, DELETE /shifts/{id}/signup/{person_id}, GET /digest. Everything else is open to any signed-in person, coordinators included.",
  "severity": "hard",
  "verification": [
    {
      "command": "uv run pytest tests/test_platform.py::test_sign_in_and_roles",
      "asserts": [
        "no token and a wrong token answer 401",
        "a volunteer on a coordinator-only endpoint answers 403",
        "the SHIFTBOOK_TOKEN value signs in as a coordinator"
      ]
    }
  ],
  "constraints": [
    "The SHIFTBOOK_TOKEN value signs in as the first coordinator: a stored person with id first-coordinator, name Coordinator, email null, role coordinator, created at startup if absent. They are an ordinary person (listed, can sign up, have a calendar) but can never be deactivated.",
    "The SHIFTBOOK_TOKEN value is compared with the value read at this startup and is not stored: after a restart with another value the old one no longer works.",
    "Personal tokens are secrets.token_urlsafe(32); only their SHA-256 hex digest is stored."
  ],
  "metadata": {
    "rationale": "\"The first coordinator's token\" and \"always works and acts as a coordinator\": modelling them as a real person means every caller has a person id."
  }
}

## POL-TIME [policy]: UTC times and one clock

{
  "statement": "All times are UTC. Inputs must be ISO 8601 with a trailing Z (YYYY-MM-DDTHH:MM, optional :SS and fraction); offsets such as +00:00 and times without zone answer 422 invalid. Fractions are dropped. Outputs are always YYYY-MM-DDTHH:MM:SSZ. The current time comes only from shiftbook.clock.now() (a timezone-aware UTC datetime), called as clock.now() through the module so tests can replace it; SQL never supplies \"now\". A shift has started when now >= starts_at and is over when now >= ends_at.",
  "severity": "hard",
  "verification": [
    {
      "command": "uv run pytest tests/test_platform.py::test_times_are_utc_with_z",
      "asserts": [
        "a time with +01:00 and a time without zone answer 422",
        "a time sent with seconds and a fraction comes back as YYYY-MM-DDTHH:MM:SSZ",
        "replacing shiftbook.clock.now changes what the app considers started (added to this test once signing up exists)"
      ]
    }
  ],
  "metadata": {
    "rationale": "Rules about start, the 24 hour window and hours cannot be tested without a replaceable clock."
  }
}

## POL-ATOMIC [policy]: Every change is one serialised transaction

{
  "statement": "Each request that writes does all its checks and all its writes, including waiting-list promotion, in one SQLite transaction opened with BEGIN IMMEDIATE, on a connection of its own (never one connection shared between threads), with a busy timeout of at least 5 seconds. A refused request changes nothing. Concurrent requests never overbook a shift, create a second signup for the same person and shift, or give a person overlapping confirmed places.",
  "severity": "hard",
  "verification": [
    {
      "command": "uv run pytest tests/test_platform.py::test_concurrent_signups_never_overbook",
      "asserts": [
        "20 simultaneous signups from different people for a shift with 1 place yield exactly one confirmed and 19 waiting with positions 1 to 19, and no 500"
      ]
    }
  ],
  "constraints": [
    "The named test needs signing up to exist: it is written together with the signup endpoints, not before."
  ],
  "metadata": {
    "rationale": "A check followed by a write without a lock overbooks the last place."
  }
}

## DEC-STACK [decision]: Stack and code layout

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

## DEC-SHAPES [decision]: Ids and response shapes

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
    "rationale": "The request leaves id type, list wrapping and DELETE/action status codes open; every developer must choose the same."
  }
}

## DOM-PERSON [domain]: Person

{
  "statement": "A person has id, name, email, role (volunteer or coordinator) and active (boolean). Their public form is exactly {id, name, email, role, active}; it never contains a token, token digest or calendar secret. name is trimmed, 1 to 100 characters without control characters. email is trimmed, has the form something@something without spaces, and is stored as given. No two people, deactivated ones included, have emails equal after Unicode casefold; the database enforces this. People are never deleted.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people.py",
      "asserts": [
        "emails differing only in capitals collide",
        "no response other than the creation answer contains a token"
      ]
    }
  ]
}

## DOM-SHIFT [domain]: Shift

{
  "statement": "A shift has id, title, starts_at, ends_at and places. Its public form is exactly {id, title, starts_at, ends_at, places, taken, waiting}, where taken is the number of confirmed signups and waiting the number on the waiting list. title is trimmed, 1 to 200 characters on one line without control characters. ends_at is after starts_at and at most 12 hours later (exactly 12 hours is allowed). places is a JSON integer from 1 to 1000. Shifts are never deleted and their times never change. Shifts in the past may be planned.",
  "verification": [
    {
      "command": "uv run pytest tests/test_shifts.py",
      "asserts": [
        "the bounds on duration, places and title are enforced"
      ]
    }
  ]
}

# Groups these nodes are in

## PLATFORM [layer]: Shared platform

{
  "description": "Rules and scaffolding every endpoint relies on: stack, errors, sign-in, time, storage."
}

## PEOPLE [feature]: People and sign-in

{
  "description": "Who may use Shiftbook: adding, listing and deactivating people, and a person seeing who they are."
}

Also contains, not part of this brief: PEOPLE-03 (Deactivate a person who leaves), PEOPLE-04 (See who you are and what you are signed up for)

## SHIFTS [feature]: Shift planning

{
  "description": "Coordinators plan and change shifts; everyone signed in sees them."
}

Also contains, not part of this brief: SHIFTS-03 (Change title or places of a shift)


