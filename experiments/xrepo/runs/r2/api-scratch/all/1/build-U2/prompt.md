You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: `uv` with Python 3.13 and network access to PyPI.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U2: Signing up, waiting list, dropping out, changing shifts):

# SIGNUP-01 [behavior]: Take a free place

{
  "expectation": "When a signed-in person sends POST /shifts/{id}/signup (no body) and the shift has a free place, they get a confirmed signup and the answer is 201 with {id, shift_id, person_id, status: \"confirmed\"} (no position).",
  "verification": [
    {
      "command": "uv run pytest tests/test_signup.py::test_take_a_place",
      "asserts": [
        "201 confirmed",
        "GET /shifts counts it in taken",
        "an unknown shift answers 404"
      ]
    }
  ],
  "constraints": [
    "People sign up only themselves; coordinators cannot sign up someone else."
  ]
}

Rules: POL-PROMOTE [inherited], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SIGNUP
Depends on: PEOPLE-01, SHIFTS-01, FND-APP (2 hops), DEC-STACK (3 hops)
Within: SIGNUP

# SIGNUP-02 [behavior]: Join the waiting list of a full shift

{
  "expectation": "When a signed-in person signs up for a shift with no free place, they are put at the end of its waiting list and the answer is 201 with {id, shift_id, person_id, status: \"waiting\", position}.",
  "verification": [
    {
      "command": "uv run pytest tests/test_signup.py::test_join_waiting_list",
      "asserts": [
        "positions are 1, 2, 3 in joining order",
        "GET /shifts counts them in waiting"
      ]
    }
  ]
}

Rules: POL-PROMOTE [inherited], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SIGNUP
Depends on: SIGNUP-01, PEOPLE-01 (2 hops), SHIFTS-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
Within: SIGNUP

# SIGNUP-03 [behavior]: Refuse a signup that is not allowed

{
  "expectation": "When a person signs up for a shift that has started, that they already have a signup for, or that overlaps one of their confirmed shifts, the request is refused with 409 and nothing changes.",
  "verification": [
    {
      "command": "uv run pytest tests/test_signup.py::test_refused_signups",
      "asserts": [
        "a started shift (including exactly at starts_at) answers started",
        "a second signup, whether confirmed or waiting, answers already_signed_up",
        "an overlapping shift answers overlap, also when it is full (no waiting list entry)",
        "a back-to-back shift is accepted"
      ]
    }
  ],
  "constraints": [
    "If several apply, the first of started, already_signed_up, overlap is reported."
  ]
}

Rules: POL-PROMOTE [inherited], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SIGNUP
Depends on: SIGNUP-02, SIGNUP-01 (2 hops), PEOPLE-01 (3 hops), SHIFTS-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: SIGNUP

# SIGNUP-04 [behavior]: Give up your own place or waiting spot

{
  "expectation": "When a person sends DELETE /shifts/{id}/signup and is allowed to leave, their signup is deleted and the answer is 204.",
  "verification": [
    {
      "command": "uv run pytest tests/test_signup.py::test_drop_out",
      "asserts": [
        "more than 24 hours before the start a volunteer can leave and the first waiting person gets the place",
        "24 hours or less before the start a volunteer with a confirmed place gets 409 too_late and keeps it",
        "at or after the start a volunteer with a confirmed place gets 409 started",
        "a waiting person can leave at any time and those behind move up",
        "a coordinator can give up their own confirmed place at any time",
        "no signup, or an unknown shift, answers 404"
      ]
    }
  ],
  "constraints": [
    "A volunteer's confirmed place is locked from starts_at minus 24 hours, that instant included (error too_late), and from starts_at with error started. The lock applies however the place was obtained: signup, promotion or swap.",
    "Waiting spots are never locked; coordinators are never locked."
  ],
  "metadata": {
    "rationale": "Resolves the contradiction \"people can always drop out\" against \"in the last 24 hours only a coordinator can take someone off\": leaving is always possible until 24 hours before (and always from a waiting list); after that a confirmed volunteer must ask a coordinator."
  }
}

Rules: POL-PROMOTE [inherited], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SIGNUP
Depends on: SIGNUP-02, SIGNUP-01 (2 hops), PEOPLE-01 (3 hops), SHIFTS-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: SIGNUP

# SIGNUP-05 [behavior]: Coordinator takes someone off a shift

{
  "expectation": "When a coordinator sends DELETE /shifts/{id}/signup/{person_id}, that person's signup (confirmed or waiting) is deleted and the answer is 204.",
  "verification": [
    {
      "command": "uv run pytest tests/test_signup.py::test_coordinator_removes",
      "asserts": [
        "works inside the last 24 hours, and the first waiting person gets the place",
        "works after the start and then promotes nobody",
        "a volunteer gets 403, also for their own id",
        "a person without a signup there, or an unknown shift or person, answers 404"
      ]
    }
  ],
  "metadata": {
    "rationale": "Removal after the start stays possible so a coordinator can correct a no-show and keep hours truthful."
  }
}

Rules: POL-PROMOTE [inherited], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SIGNUP
Depends on: SIGNUP-02, SIGNUP-01 (2 hops), PEOPLE-01 (3 hops), SHIFTS-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: SIGNUP

# SIGNUP-06 [behavior]: See who is on a shift

{
  "expectation": "When a signed-in person sends GET /shifts/{id}/people, the answer is 200 with {\"confirmed\": [...], \"waiting\": [...]}, each entry exactly {person_id, name}, confirmed in the order they got their place and waiting in queue order.",
  "verification": [
    {
      "command": "uv run pytest tests/test_signup.py::test_who_is_on_a_shift",
      "asserts": [
        "both lists are in order, a promoted person after those confirmed before",
        "volunteers can read it",
        "no email or token is exposed",
        "an unknown shift answers 404"
      ]
    }
  ]
}

Rules: POL-PROMOTE [inherited], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SIGNUP
Depends on: SIGNUP-02, SIGNUP-01 (2 hops), PEOPLE-01 (3 hops), SHIFTS-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: SIGNUP

# SHIFTS-03 [behavior]: Change title or places of a shift

{
  "expectation": "When a coordinator sends PATCH /shifts/{id} with title and/or places, those values are changed and the answer is 200 with the public form after any promotion.",
  "verification": [
    {
      "command": "uv run pytest tests/test_shifts.py::test_change_shift",
      "asserts": [
        "title and places change, omitted fields stay, an empty object changes nothing",
        "places below the number taken answers 409 too_few_places and changes nothing (also the title)",
        "places equal to taken is accepted",
        "raising places confirms waiting people in order",
        "starts_at, ends_at or another field, or a null value, answers 422",
        "an unknown id answers 404",
        "a volunteer gets 403"
      ]
    }
  ]
}

Rules: POL-PROMOTE [direct], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SHIFT, DOM-SIGNUP
Depends on: SIGNUP-02, SIGNUP-01 (2 hops), PEOPLE-01 (3 hops), SHIFTS-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: SHIFTS

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## POL-PROMOTE [policy]: Free places go to the waiting list by themselves

{
  "statement": "At the end of every request that changes signups or places, and in the same transaction, this holds again: no shift that has not started has a free place while someone on its waiting list could take it. \"Could take it\" means holding no confirmed place that overlaps that shift. To restore it, go through shifts that have not started in order of starts_at (then creation order) and give each free place to the first person in the queue who could take it, repeating until nothing changes. A person passed over keeps their place in the queue.",
  "severity": "hard",
  "verification": [
    {
      "command": "uv run pytest tests/test_promotion.py",
      "asserts": [
        "the first eligible person is promoted",
        "a passed-over person keeps position and a later one is promoted",
        "a passed-over person is promoted, without doing anything, when they give up the overlapping shift and the place is still free",
        "nobody is promoted into a shift that has started",
        "a person waiting for two overlapping shifts that free up together gets only the earlier one"
      ]
    }
  ],
  "constraints": [
    "A shift that has started keeps its waiting list as it is; nothing is promoted into it, even if a place becomes free.",
    "Promotion also happens inside the last 24 hours before the start; the promoted place is then as binding as any other."
  ],
  "metadata": {
    "rationale": "\"Whenever a place becomes free, for whatever reason\". Decided: not after the start (it would credit hours nobody worked), and eligibility regained later also counts."
  }
}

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
        "an unexpected exception answers 500 with code internal in this shape, without leaking the exception text",
        "a known path with a trailing slash and /redoc answer 404 not_found"
      ]
    }
  ],
  "constraints": [
    "When several errors apply the order is: unauthorized, forbidden, invalid, not_found, then the 409 codes. (Syntactically broken JSON may answer invalid even without a token.)",
    "Unknown extra fields in a request body answer 422 invalid.",
    "Framework errors (Starlette HTTPException, FastAPI RequestValidationError, unhandled exceptions) are all rewritten by handlers in one module, shiftbook/errors.py, which also offers the exception that route code raises with a code.",
    "A path with an added trailing slash is an unknown path (no redirect), and /redoc is one too."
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
        "the SHIFTBOOK_TOKEN value signs in as a coordinator",
        "bearer in lower case signs in",
        "/docs and /openapi.json answer without a token"
      ]
    }
  ],
  "constraints": [
    "The SHIFTBOOK_TOKEN value signs in as the first coordinator: a stored person with id first-coordinator, name Coordinator, email null, role coordinator, created at startup if absent. They are an ordinary person (listed, can sign up, have a calendar) but can never be deactivated.",
    "The SHIFTBOOK_TOKEN value is compared with the value read at this startup and is not stored: after a restart with another value the old one no longer works.",
    "Personal tokens are secrets.token_urlsafe(32); only their SHA-256 hex digest is stored.",
    "The word Bearer is matched without regard to capitals, as HTTP defines schemes.",
    "The framework's /redoc page is switched off: /docs and /openapi.json are the only public framework pages."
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

## DOM-SIGNUP [domain]: Signup: a place or a spot on the waiting list

{
  "statement": "A signup joins one person and one shift and is either confirmed (holds a place) or waiting. It is one stored record with its own id; dropping out deletes the record, and signing up again makes a new one. At most one record per person and shift. Confirmed signups of a shift never exceed its places. A person never holds confirmed places in two shifts that overlap: A and B overlap when A.starts_at < B.ends_at and B.starts_at < A.ends_at, so back-to-back shifts do not. Waiting signups do not count for overlap: a person may wait for shifts that overlap each other, and may take a place that overlaps a shift they are waiting for. The waiting list is ordered by joining; position is the 1-based index in it. Confirmed people are ordered by when they got their place.",
  "verification": [
    {
      "command": "uv run pytest tests/test_signup.py",
      "asserts": [
        "back-to-back shifts are both allowed",
        "a waiting signup does not block taking an overlapping shift"
      ]
    }
  ],
  "metadata": {
    "rationale": "The request says a waiting person who meanwhile took an overlapping shift is passed over, so waiting cannot block other signups."
  }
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

## PEOPLE-01 [behavior]: Add a person

{
  "expectation": "When a coordinator sends POST /people with name, email and role, the person is stored as active and the answer is 201 with {id, name, email, role, active, token}, where token signs in as that person."
}

## SHIFTS-01 [behavior]: Plan a shift

{
  "expectation": "When a coordinator sends POST /shifts with title, starts_at, ends_at and places, the shift is stored and the answer is 201 with its public form, taken and waiting 0."
}

## FND-APP [foundation]: Project skeleton, startup and test fixtures

{
  "statement": "The uv project exists with shiftbook/main.py (app and lifespan), shiftbook/clock.py, shiftbook/errors.py, sign-in as a FastAPI dependency, database access, and tests/conftest.py. SHIFTBOOK_DB (path of the SQLite file) and SHIFTBOOK_TOKEN are read when the app starts up (lifespan), never at import; startup fails with a clear message if either is missing or empty. Startup creates any missing tables (CREATE TABLE IF NOT EXISTS) and keeps existing data.",
  "constraints": [
    "pytest is configured in pyproject.toml so that \"uv run pytest\" works from the repository root (pythonpath [\".\"]).",
    "tests/conftest.py offers these fixtures, which all tests reuse: client (a TestClient entered as context manager so the lifespan runs, on a fresh database in tmp_path), admin (headers dict for the SHIFTBOOK_TOKEN), and set_now (a function taking a datetime that replaces shiftbook.clock.now for the rest of the test)."
  ]
}

# Groups these nodes are in

## SIGNUP [feature]: Signing up and dropping out

{
  "description": "Taking a place, the waiting list, giving a place up, and who is on a shift."
}

## SHIFTS [feature]: Shift planning

{
  "description": "Coordinators plan and change shifts; everyone signed in sees them."
}

Also contains, not part of this brief: SHIFTS-02 (List shifts)


