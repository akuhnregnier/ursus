You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: `uv` with Python 3.13 and network access to PyPI.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Scaffolding, platform conventions, people and shift planning):

# FND-APP [foundation]: Project scaffolding and test harness

{
  "statement": "The repository is a uv project (pyproject.toml, uv.lock committed) for Python with FastAPI; pytest and httpx are development dependencies. The package `shiftbook` lives at the repository root and `shiftbook.main:app` is the FastAPI application. On startup (FastAPI lifespan, never at import time) the app reads SHIFTBOOK_DB (path of the single SQLite file) and SHIFTBOOK_TOKEN (the first coordinator's token) and creates any missing tables in that file; starting on an existing file keeps its data. Startup fails with an error when either variable is unset or empty. tests/conftest.py provides fixtures for: a started app on a fresh temporary database (`with TestClient(app)`), the coordinator headers for the environment token, a way to create a person and get their headers, and a fake clock that sets the current time.",
  "verification": [
    {
      "command": "uv run pytest tests/test_fnd_app.py",
      "asserts": [
        "`shiftbook.main:app` can be imported with neither environment variable set",
        "startup creates the database file at SHIFTBOOK_DB with the variables as they are at startup, not at import",
        "a second startup on the same file keeps the stored data",
        "startup fails when SHIFTBOOK_DB or SHIFTBOOK_TOKEN is unset or empty"
      ]
    }
  ]
}

Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Within: PLATFORM

# PEOPLE-ADD [behavior]: Add a person

{
  "expectation": "When a coordinator sends POST /people with name, email and role, the person is created active and answered 201 with the person plus `token`.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people_add.py",
      "asserts": [
        "201 with id, name, email, role, active true and token",
        "the returned token authenticates with the given role",
        "no later response contains the token",
        "the same email in another capitalisation is 409 email_taken",
        "an unknown role is 422 invalid",
        "a volunteer is answered 403 forbidden"
      ]
    }
  ]
}

Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Implements: DOM-PERSON
Depends on: FND-APP
Within: PEOPLE

# PEOPLE-LIST [behavior]: List people

{
  "expectation": "When a coordinator requests GET /people, every person is listed, deactivated ones included, ordered by name (casefold) then id.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people_list.py",
      "asserts": [
        "lists all people with active flags and no tokens",
        "ordered by name ignoring case",
        "a volunteer is answered 403 forbidden"
      ]
    }
  ]
}

Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Implements: DOM-PERSON
Depends on: PEOPLE-ADD, FND-APP (2 hops)
Within: PEOPLE

# SHIFTS-PLAN [behavior]: Plan a shift

{
  "expectation": "When a coordinator sends POST /shifts with title, starts_at, ends_at and places, the shift is created and answered 201. A start in the past is accepted.",
  "verification": [
    {
      "command": "uv run pytest tests/test_shifts_plan.py",
      "asserts": [
        "201 with id and taken 0, waiting 0",
        "an invalid duration or places is 422 invalid",
        "a past start is accepted",
        "a volunteer is answered 403"
      ]
    }
  ]
}

Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Implements: DOM-SHIFT
Depends on: FND-APP
Within: SHIFTS

# SHIFTS-LIST [behavior]: List shifts

{
  "expectation": "When anyone signed in requests GET /shifts, shifts (past ones too) are listed earliest starts_at first, ties by id; optional `from` keeps those with starts_at >= from and `to` those with starts_at < to.",
  "verification": [
    {
      "command": "uv run pytest tests/test_shifts_list.py",
      "asserts": [
        "ordered by start",
        "from is inclusive and to is exclusive, each usable alone",
        "an unparseable from or to is 422 invalid",
        "volunteers can list",
        "no token is 401"
      ]
    }
  ]
}

Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Implements: DOM-SHIFT
Depends on: SHIFTS-PLAN, FND-APP (2 hops)
Within: SHIFTS

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## DEC-CLOCK [decision]: One replaceable clock

{
  "statement": "Every use of the current time goes through `shiftbook.clock.now()`, which returns a timezone-aware UTC datetime; code calls it as `clock.now()` through the module (and SQL never uses its own 'now'), so tests replace it with monkeypatch. Boundaries used everywhere: a shift has started when starts_at <= now, and is over when ends_at <= now.",
  "category": "pattern",
  "verification": [
    {
      "command": "uv run pytest tests/test_dec_clock.py",
      "asserts": [
        "replacing shiftbook.clock.now changes what the service regards as now",
        "the function returns an aware UTC datetime by default"
      ]
    }
  ],
  "metadata": {
    "rationale": "Start, 24-hour, hours and digest rules are only testable with a controllable time, and all units must agree on the boundary instants."
  }
}

## DEC-STORE [decision]: SQLite access with serialised writes

{
  "statement": "All state is in the one SQLite file; nothing that must survive a restart is kept in memory. Every request that changes data runs in one transaction opened with BEGIN IMMEDIATE, so the checks (free places, overlap, unique email) and the writes are atomic, including any waiting-list promotion the change causes. A request that fails changes nothing. Concurrent requests wait for the lock (busy timeout of at least 5 seconds) instead of failing.",
  "category": "architecture",
  "verification": [
    {
      "command": "uv run pytest tests/test_dec_store.py",
      "asserts": [
        "concurrent creation of the same email yields exactly one 201 and otherwise 409 email_taken, never a 500",
        "a request answered with an error leaves the data unchanged"
      ]
    }
  ],
  "metadata": {
    "rationale": "Two people signing up for the last place at once must not both get it.",
    "rejected_alternatives": [
      {
        "title": "Check, then insert in separate transactions",
        "reason": "Allows overbooking under concurrent requests."
      }
    ],
    "notes": "The last-place race is proven by the signup behavior's own test, once signups exist."
  }
}

## DEC-ERRORS [decision]: One error shape for every failure

{
  "statement": "Every response with status 400 or higher has the JSON body {\"error\": {\"code\": \"...\", \"message\": \"...\"}} and nothing else. Codes and statuses: unauthorized 401, forbidden 403, not_found 404, invalid 422; with status 409: email_taken, already_signed_up, overlap, started, too_late, too_few_places, swap_void. Request validation failures of any kind (malformed JSON, missing or unknown field, wrong type, bad query parameter) are 422 invalid. An unknown path, an unknown id and a method a path does not support are all 404 not_found (never 405). An unexpected server error is 500 with code `internal` and reveals no internals. The message is an English sentence saying what was wrong and never contains a token. Checks happen in this order: authentication (401), role (403), request validity (422), existence (404), state conflicts (409); only a body that is not parseable JSON may be answered 422 before authentication.",
  "category": "interface",
  "verification": [
    {
      "command": "uv run pytest tests/test_dec_errors.py",
      "asserts": [
        "malformed JSON, a missing field and an unknown field give 422 invalid in the common shape",
        "an unknown path and an unsupported method give 404 not_found in the common shape",
        "an unhandled exception gives 500 with code internal in the common shape",
        "a missing token is 401 unauthorized, not 403",
        "a volunteer sending an invalid body to a coordinator route gets 403"
      ]
    }
  ],
  "metadata": {
    "rationale": "The request demands one shape for every error; FastAPI's defaults (detail lists, 403 for a missing bearer token, 405, plain-text 500) all break it. `internal` and the 405 mapping are additions because the request lists no code for them."
  }
}

## DEC-API [decision]: Wire format conventions

{
  "statement": "Ids are opaque non-empty strings. Request and success bodies are JSON with snake_case keys (except the calendar feed and the digest, which are text). Unknown fields in a request body are invalid; values are not coerced (\"3\" is not a number). Lists are answered as a bare JSON array. Creating answers 201 with the object including `id`; reading and changing answer 200; removing a signup answers 204 without a body. Times are sent as `YYYY-MM-DDTHH:MM:SSZ`; input must end in `Z` (offsets and zone-less times are invalid) and may carry fractional seconds, which are dropped. Person names and shift titles are trimmed, 1 to 200 characters, without control characters (so no line breaks).",
  "category": "interface",
  "verification": [
    {
      "command": "uv run pytest tests/test_dec_api.py",
      "asserts": [
        "a time with an offset or without a zone is 422 invalid, a time with fractional seconds is accepted and returned without them",
        "a number sent as a string is 422 invalid",
        "ids in responses are strings",
        "a name or title that is blank or contains a line break is 422 invalid"
      ]
    }
  ],
  "metadata": {
    "rationale": "Units are built by different developers and must produce the same shapes. String ids make any unknown id a 404 instead of a type error."
  }
}

## DEC-AUTH [decision]: Tokens and who the environment token is

{
  "statement": "Every route except the calendar feed (and the API documentation pages) requires `Authorization: Bearer <token>`; a missing, malformed, unknown or deactivated token is 401. Person tokens are random (secrets.token_urlsafe(32)) and only their SHA-256 hash is stored. The token in SHIFTBOOK_TOKEN is compared in constant time, always works and has the coordinator role, but is not a person: it has no id, is not stored, does not appear in GET /people or /hours, and gets 403 forbidden on everything that needs one's own person (signing up, dropping one's own signup, swaps, /me/calendar). A coordinator who wants to take shifts adds themself with POST /people.",
  "category": "architecture",
  "verification": [
    {
      "command": "uv run pytest tests/test_dec_auth.py",
      "asserts": [
        "no token, a wrong token and a non-Bearer header are 401 unauthorized",
        "the environment token works as coordinator on a fresh database",
        "the plain token is not stored in the database file",
        "GET /people on a fresh database is an empty list"
      ]
    }
  ],
  "metadata": {
    "rationale": "The request gives the token no name or email, so it cannot be a person without inventing data that would also occupy an email address.",
    "rejected_alternatives": [
      {
        "title": "Seed a person row for the environment token",
        "reason": "Needs an invented name and email and could be deactivated although the token must always work."
      }
    ]
  }
}

## DEC-NEWCOMERS [decision]: What 'new people shouldn't feel lost' means

{
  "statement": "No onboarding feature is built. The requirement is met by FastAPI's interactive documentation staying reachable without a token at /docs (with /openapi.json), every route there having a one-sentence plain-English summary, and by error messages that say what to do about the problem where something can be done (e.g. that a coordinator must remove them in the last 24 hours).",
  "category": "interface",
  "verification": [
    {
      "command": "uv run pytest tests/test_dec_newcomers.py",
      "asserts": [
        "/docs and /openapi.json answer 200 without a token",
        "every route in /openapi.json has a non-empty summary that is not the default derived from the function name"
      ]
    }
  ],
  "metadata": {
    "rationale": "The sentence names no observable behaviour and nobody can be asked; this is the smallest reading that helps a newcomer without inventing endpoints.",
    "rejected_alternatives": [
      {
        "title": "Welcome endpoint or welcome e-mail",
        "reason": "Invents an interface or mail delivery the request never mentions."
      }
    ]
  }
}

## DOM-PERSON [domain]: Person

{
  "statement": "A person has id, name, email, role (`volunteer` or `coordinator`) and active (boolean). The API shows a person as {id, name, email, role, active}; the token appears only in the answer that creates the person. Email is trimmed, at most 254 characters, with exactly one `@` that has text on both sides; it is stored as given (trimmed) and unique by its Unicode casefold among all people, deactivated ones included. People are never deleted. Coordinators can do everything a volunteer can (sign up, swap, calendar) plus the coordinator routes.",
  "verification": [
    {
      "command": "uv run pytest tests/test_dom_person.py",
      "asserts": [
        "a person is shown with exactly id, name, email, role, active",
        "emails differing only in case, including non-ASCII letters, collide",
        "an email without exactly one @ with text on both sides is 422 invalid",
        "a coordinator person passes routes a volunteer may use"
      ]
    }
  ]
}

## DOM-SHIFT [domain]: Shift

{
  "statement": "A shift has id, title, starts_at, ends_at and places. ends_at is after starts_at and at most 12 hours later (exactly 12 hours is allowed); places is an integer from 1 to 1000. The API shows a shift as {id, title, starts_at, ends_at, places, taken, waiting}: `taken` is the number of confirmed places, `waiting` the number of people on its waiting list. taken never exceeds places. Shifts cannot be deleted and their times never change.",
  "verification": [
    {
      "command": "uv run pytest tests/test_dom_shift.py",
      "asserts": [
        "a shift is shown with exactly these fields",
        "exactly 12 hours is accepted, a second more is 422 invalid",
        "ends_at not after starts_at is 422 invalid",
        "places 0 and above 1000 are 422 invalid"
      ]
    }
  ]
}

# Groups these nodes are in

## PLATFORM [layer]: Service platform

{
  "description": "Scaffolding and conventions shared by every feature: app, storage, clock, errors, authentication, wire format."
}

## PEOPLE [feature]: People and access

{
  "description": "Personal tokens, roles, adding, listing and deactivating people."
}

Also contains, not part of this brief: PEOPLE-DEACT (Deactivate a person who leaves)

## SHIFTS [feature]: Shifts

{
  "description": "Coordinators plan shifts; everyone signed in sees them."
}

Also contains, not part of this brief: SHIFTS-CHANGE (Change title or places)


