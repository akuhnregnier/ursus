You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: `uv` with Python 3.13 and network access to PyPI.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U4: Hours, calendar feed, digest and own overview):

# HOURS-01 [behavior]: Monthly hours per person

{
  "expectation": "When a signed-in person sends GET /hours?month=YYYY-MM, the answer is an array of {person_id, name, hours}, where hours sums the lengths of the shifts that started in that UTC month, are over, and in which the person holds a confirmed place.",
  "verification": [
    {
      "command": "uv run pytest tests/test_hours.py::test_hours",
      "asserts": [
        "shifts not over yet, waiting signups and other months do not count; a shift starting in the month and ending in the next counts wholly in its start month",
        "a coordinator sees every active person, with 0 where nothing was worked, plus deactivated people with hours",
        "a volunteer sees exactly one entry, their own",
        "ordered by hours descending, then name, then person_id",
        "a missing or malformed month such as 2026-13 or 2026-1 answers 422"
      ]
    }
  ],
  "constraints": [
    "hours is a JSON number: total seconds / 3600, rounded to 2 decimals."
  ],
  "metadata": {
    "rationale": "Decision for the owner: \"easy to see whom the kitchen can count on\" is met by ordering this list by hours worked. No reliability score, no-show or cancellation statistics."
  }
}

Rules: POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-PERSON, DOM-SIGNUP
Depends on: SIGNUP-01, PEOPLE-01 (2 hops), SHIFTS-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
Within: HOURS

# CAL-01 [behavior]: Get your calendar address

{
  "expectation": "When a signed-in person sends GET /me/calendar, the answer is 200 with {url}, where url is the path /calendar/{secret}.ics of their own feed.",
  "verification": [
    {
      "command": "uv run pytest tests/test_calendar.py::test_calendar_url",
      "asserts": [
        "the same url on every call",
        "different people get different urls",
        "the secret has at least 128 bits of randomness and is neither the sign-in token nor derived from the person id"
      ]
    }
  ],
  "constraints": [
    "secret is secrets.token_urlsafe(32), stored as it is so the url can be shown again. There is no way to rotate it."
  ]
}

Rules: POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Depends on: PEOPLE-01, FND-APP (2 hops), DEC-STACK (3 hops)
Within: CALENDAR

# CAL-02 [behavior]: Serve the calendar feed

{
  "expectation": "When GET on a person's feed url is requested without any Authorization header, the answer is 200 text/calendar; charset=utf-8 with an iCalendar VCALENDAR holding one VEVENT for each shift, past and future, in which that person currently holds a confirmed place.",
  "verification": [
    {
      "command": "uv run pytest tests/test_calendar.py::test_feed",
      "asserts": [
        "works without Authorization",
        "waiting shifts and other people's shifts are absent",
        "dropping out, promotion, swap and a title change show up on the next fetch",
        "UID of a shift stays the same across fetches",
        "a title with comma, semicolon and backslash round-trips through an iCalendar parser",
        "an unknown secret, and the feed of a deactivated person, answer 404 not_found"
      ]
    }
  ],
  "constraints": [
    "Build the feed with the icalendar library (escaping, line folding, CRLF). VCALENDAR has VERSION 2.0 and PRODID; each VEVENT has UID <shift id>@shiftbook, DTSTAMP, DTSTART and DTEND in UTC, and SUMMARY equal to the title."
  ]
}

Rules: POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SHIFT, DOM-SIGNUP
Depends on: CAL-01, SIGNUP-01, PEOPLE-01 (2 hops), SHIFTS-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
Within: CALENDAR

# DIGEST-01 [behavior]: Free places in the next seven days

{
  "expectation": "When a coordinator sends GET /digest, the answer is 200 text/plain; charset=utf-8 with one line, ending in a newline, for each shift that starts after now and before now plus 7 days (168 hours) and has a free place, earliest first; with no such shift the body is empty.",
  "verification": [
    {
      "command": "uv run pytest tests/test_digest.py::test_digest",
      "asserts": [
        "exact line \"Mon 05 Jan 18:00 Soup kitchen: 2 places free\"",
        "\"1 place free\" for one",
        "full, started and later-than-7-days shifts are absent",
        "earliest first",
        "a volunteer gets 403"
      ]
    }
  ],
  "constraints": [
    "Line format: \"{Www} {DD} {Mmm} {HH:MM} {title}: {n} place(s) free\", written \"place\" for 1 and \"places\" otherwise; English three-letter day and month names independent of locale, two-digit day, 24-hour UTC time of starts_at.",
    "Free places are places minus taken, even if people are waiting who cannot take them."
  ]
}

Rules: POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SHIFT
Depends on: SIGNUP-01, PEOPLE-01 (2 hops), SHIFTS-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
Within: DIGEST

# PEOPLE-04 [behavior]: See who you are and what you are signed up for

{
  "expectation": "When a signed-in person sends GET /me, the answer is 200 with {id, name, email, role, shifts}, where shifts lists their signups for shifts that are not over, earliest first, each as {shift_id, title, starts_at, ends_at, status} plus position when status is waiting.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people.py::test_me",
      "asserts": [
        "a new person gets their name, role and an empty shifts array",
        "confirmed and waiting signups appear with status and position",
        "shifts that are over do not appear"
      ]
    }
  ],
  "metadata": {
    "rationale": "Decision for the owner: \"New people shouldn't feel lost\" is met by this one overview endpoint and by plain-language error messages; no onboarding flow, e-mails or help pages."
  }
}

Rules: POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-PERSON, DOM-SIGNUP
Depends on: SIGNUP-02, SIGNUP-01 (2 hops), PEOPLE-01 (3 hops), SHIFTS-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: PEOPLE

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
        "an unexpected exception answers 500 with code internal in this shape, without leaking the exception text",
        "a known path with a trailing slash and /redoc answer 404 not_found"
      ]
    },
    {
      "command": "uv run pytest tests/test_platform.py::test_actions_take_no_body",
      "asserts": [
        "a forbidden that depends on the addressed object comes after invalid"
      ]
    }
  ],
  "constraints": [
    "When several errors apply the order is: unauthorized, forbidden, invalid, not_found, then the 409 codes. (Syntactically broken JSON may answer invalid even without a token.) That forbidden is the one for the caller's role; a forbidden that depends on which object is addressed (answering a swap made to someone else, deactivating first-coordinator) comes after invalid and not_found.",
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
      "command": "uv run pytest tests/test_platform.py::test_concurrent_signups_never_overbook tests/test_platform.py::test_concurrent_signups_of_one_person",
      "asserts": [
        "20 simultaneous signups from different people for a shift with 1 place yield exactly one confirmed and 19 waiting with positions 1 to 19, and no 500",
        "20 simultaneous signups of one person for one shift yield one signup, and for 20 overlapping shifts one confirmed place"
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
        "an arbitrary string such as abc or 999999 as a shift id in a path answers 404 not_found, not 422 (written together with the first endpoint that has a shift id in its path)",
        "an arbitrary string as a person or swap id in a path, or as an id in a body (even a lone surrogate), answers 404 not_found"
      ]
    },
    {
      "command": "uv run pytest tests/test_platform.py::test_actions_take_no_body",
      "asserts": [
        "deactivate, accept and decline accept no body and an empty object, and answer 422 invalid to any field or other JSON value"
      ]
    }
  ],
  "metadata": {
    "rationale": "The request leaves id type, list wrapping and DELETE/action status codes open; every developer must choose the same."
  },
  "constraints": [
    "The action POSTs (deactivate, accept, decline) take no body, like signing up: an empty object is accepted like none, any field or other JSON value answers 422 invalid."
  ]
}

## DOM-PERSON [domain]: Person

{
  "statement": "A person has id, name, email, role (volunteer or coordinator) and active (boolean). Their public form is exactly {id, name, email, role, active}; it never contains a token, token digest or calendar secret. name is trimmed, 1 to 100 characters without control characters. email is trimmed, has the form something@something without spaces, and is stored as given. No two people, deactivated ones included, have emails equal after Unicode casefold; the database enforces this. People are never deleted.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people.py",
      "asserts": [
        "emails differing only in capitals collide",
        "no response other than the creation answer contains a token",
        "an email with a second @ or a control character answers 422"
      ]
    }
  ],
  "constraints": [
    "The email has exactly one @ with something on both sides, and contains no whitespace or control characters."
  ]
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

## SIGNUP-01 [behavior]: Take a free place

{
  "expectation": "When a signed-in person sends POST /shifts/{id}/signup (no body) and the shift has a free place, they get a confirmed signup and the answer is 201 with {id, shift_id, person_id, status: \"confirmed\"} (no position).",
  "constraints": [
    "People sign up only themselves; coordinators cannot sign up someone else.",
    "The request takes no body: an empty object is accepted like none, any field or other JSON value answers 422 invalid."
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

## SIGNUP-02 [behavior]: Join the waiting list of a full shift

{
  "expectation": "When a signed-in person signs up for a shift with no free place, they are put at the end of its waiting list and the answer is 201 with {id, shift_id, person_id, status: \"waiting\", position}."
}

# Groups these nodes are in

## HOURS [feature]: Hours worked

{
  "description": "Monthly hours per person; this is how the kitchen sees whom it can count on."
}

## CALENDAR [feature]: Calendar feed

{
  "description": "A personal iCalendar feed that a phone can subscribe to."
}

## DIGEST [feature]: Hallway digest

{
  "description": "Plain-text list of free places in the coming week, for the board."
}

## PEOPLE [feature]: People and sign-in

{
  "description": "Who may use Shiftbook: adding, listing and deactivating people, and a person seeing who they are."
}

Also contains, not part of this brief: PEOPLE-02 (List people), PEOPLE-03 (Deactivate a person who leaves)


