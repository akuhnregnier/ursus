You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: `uv` with Python 3.13 and network access to PyPI.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U4: Hours, calendar feed and hallway digest):

# HOURS-MONTH [behavior]: Monthly worked hours

{
  "expectation": "When a signed-in person requests GET /hours?month=YYYY-MM, the answer is a list of {person_id, name, hours}: hours is the total duration of the shifts in which the person is confirmed, that started in that UTC month and are over, as a number of hours rounded to two decimals. Coordinators get every active person (also with 0) and every deactivated person with more than 0; a volunteer gets only their own entry, also with 0.",
  "verification": [
    {
      "command": "uv run pytest tests/test_hours_month.py",
      "asserts": [
        "a 90-minute shift counts 1.5",
        "a shift that started in the month and ends in the next counts in full in the start month",
        "an unfinished shift and waiting entries do not count",
        "a deactivated person with worked hours is listed, one without is not",
        "a volunteer sees only themself",
        "a missing or malformed month (e.g. 2026-13, 2026-1) is 422 invalid",
        "a removed no-show no longer counts"
      ]
    }
  ]
}

Rules: DOM-PERSON [direct], DOM-SHIFT [direct], DOM-SIGNUP [direct], DEC-RELIABLE [direct], DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Depends on: SIGNUP-TAKE, PEOPLE-ADD (2 hops), SHIFTS-PLAN (2 hops), FND-APP (3 hops)
Within: HOURS

# CALENDAR-URL [behavior]: Get my calendar address

{
  "expectation": "When a person requests GET /me/calendar, the answer is {url}: the path of their personal feed, the same on every call, containing a random secret of its own.",
  "verification": [
    {
      "command": "uv run pytest tests/test_calendar_url.py",
      "asserts": [
        "url is a path starting with /, not a full URL",
        "the same person gets the same url again, also after a restart",
        "two people get different urls",
        "the url contains at least 32 characters from a cryptographic random source and neither the person id nor the API token",
        "the environment token is 403"
      ]
    }
  ]
}

Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Depends on: SIGNUP-TAKE, PEOPLE-ADD (2 hops), SHIFTS-PLAN (2 hops), FND-APP (3 hops)
Within: CALENDAR

# CALENDAR-FEED [behavior]: Serve the personal iCalendar feed

{
  "expectation": "When the url from GET /me/calendar is requested without any Authorization header, the answer is 200 text/calendar (charset utf-8): an iCalendar (RFC 5545) VCALENDAR with one VEVENT for each shift, past or future, in which the person is currently confirmed, and no other.",
  "verification": [
    {
      "command": "uv run pytest tests/test_calendar_feed.py",
      "asserts": [
        "no token is needed",
        "each event has UID, DTSTAMP, DTSTART and DTEND in UTC (YYYYMMDDTHHMMSSZ) and SUMMARY equal to the title; VCALENDAR has VERSION:2.0 and PRODID",
        "the UID of a shift stays the same between requests",
        "lines end in CRLF and are folded at 75 octets without splitting a character; backslash, semicolon and comma in the title are escaped",
        "drop-out, promotion, swap and title change show in the next request",
        "waiting entries are not in the feed",
        "an altered or unknown address is 404 not_found",
        "the address of a deactivated person is 404"
      ]
    }
  ],
  "constraints": [
    "The feed is the one route that needs no token; its secret is not logged by the application."
  ]
}

Rules: DOM-SHIFT [direct], DOM-SIGNUP [direct], DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Depends on: CALENDAR-URL, SIGNUP-TAKE (2 hops), PEOPLE-ADD (3 hops), SHIFTS-PLAN (3 hops), FND-APP (4 hops)
Within: CALENDAR

# DIGEST-WEEK [behavior]: Hallway digest

{
  "expectation": "When a coordinator requests GET /digest, the answer is text/plain (charset utf-8) with one line, ended by a newline, per shift with free places whose start is after now and before now + 7 days (168 hours), earliest first, ties by title then id; the body is empty when there is none.",
  "verification": [
    {
      "command": "uv run pytest tests/test_digest_week.py",
      "asserts": [
        "a line reads exactly like `Mon 05 Jan 18:00 Soup kitchen: 2 places free` (UTC, two-digit day and time, English names whatever the locale)",
        "one free place reads `1 place free`",
        "full, started and later-than-7-days shifts are left out; a shift exactly 7 days ahead is left out",
        "ordered earliest first",
        "a volunteer is 403"
      ]
    }
  ]
}

Rules: DOM-SHIFT [direct], DOM-SIGNUP [direct], DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Depends on: SIGNUP-TAKE, PEOPLE-ADD (2 hops), SHIFTS-PLAN (2 hops), FND-APP (3 hops)
Within: DIGEST

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## DOM-PERSON [domain]: Person

{
  "statement": "A person has id, name, email, role (`volunteer` or `coordinator`) and active (boolean). The API shows a person as {id, name, email, role, active}; the token appears only in the answer that creates the person. Email is trimmed, at most 254 characters, with exactly one `@` that has text on both sides, without control characters, line or paragraph separators or unpaired surrogates; it is stored as given (trimmed) and unique by its Unicode casefold among all people, deactivated ones included. People are never deleted. Coordinators can do everything a volunteer can (sign up, swap, calendar) plus the coordinator routes.",
  "verification": [
    {
      "command": "uv run pytest tests/test_dom_person.py",
      "asserts": [
        "a person is shown with exactly id, name, email, role, active",
        "emails differing only in case, including non-ASCII letters, collide",
        "an email without exactly one @ with text on both sides is 422 invalid",
        "a coordinator person passes routes a volunteer may use",
        "an email is trimmed before the 254 character limit applies and is returned as written",
        "an email with a control character or longer than 254 characters is 422 invalid"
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
        "places 0 and above 1000 are 422 invalid",
        "taken counts the confirmed places and waiting the waiting list"
      ]
    }
  ]
}

## DOM-SIGNUP [domain]: Signup: place or waiting entry

{
  "statement": "A signup links one person and one shift and is either `confirmed` (holds a place) or `waiting` (in the shift's queue); a person has at most one signup per shift. The queue is ordered by the time of joining; a waiting person's `position` is 1 plus the number of waiting entries ahead of them, so positions close up when someone leaves. Confirmed people are ordered by the time they got the place. Two shifts overlap when each starts before the other ends; back to back (one ends exactly when the next starts) is not an overlap. Every signup has an identity of its own: when it is removed and the person signs up again, it is a new signup.",
  "verification": [
    {
      "command": "uv run pytest tests/test_dom_signup.py",
      "asserts": [
        "back-to-back shifts can both be confirmed",
        "shifts sharing even one second overlap",
        "positions close up after someone ahead leaves the queue",
        "signing up again after removal is a new signup with a new id"
      ]
    }
  ]
}

## DEC-RELIABLE [decision]: Seeing whom the kitchen can count on

{
  "statement": "The request's wish to see whom the kitchen can count on is met by the hours report: GET /hours is ordered by hours, most first, then name ignoring case, then id. No score, attendance marking or drop-out statistics are built.",
  "category": "interface",
  "verification": [
    {
      "command": "uv run pytest tests/test_dec_reliable.py",
      "asserts": [
        "the person with most hours is first, ties by name ignoring case"
      ]
    }
  ],
  "metadata": {
    "rationale": "The wish names no measure; worked hours are the one measure the request defines, and ordering by them makes the reliable people the top of the list without judging anyone by invented data.",
    "rejected_alternatives": [
      {
        "title": "Reliability score from late drop-outs",
        "reason": "Only coordinators can cause late removals, often for good reasons, so the score would mislead."
      },
      {
        "title": "Attendance confirmation",
        "reason": "Adds routes and duties the request never mentions."
      }
    ]
  }
}

## DEC-CLOCK [decision]: One replaceable clock

{
  "statement": "Every use of the current time goes through `shiftbook.clock.now()`, which returns a timezone-aware UTC datetime; code calls it as `clock.now()` through the module (and SQL never uses its own 'now'), so tests replace it with monkeypatch. Boundaries used everywhere: a shift has started when starts_at <= now, and is over when ends_at <= now.",
  "category": "pattern",
  "verification": [
    {
      "command": "uv run pytest tests/test_dec_clock.py",
      "asserts": [
        "replacing shiftbook.clock.now changes what the service regards as now",
        "the function returns an aware UTC datetime by default",
        "no module other than shiftbook.clock reads the current time, in Python or SQL"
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
        "a request answered with an error leaves the data unchanged",
        "a change waits for another writer's lock, with a busy timeout of at least 5 seconds"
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
        "a volunteer sending an invalid body to a coordinator route gets 403",
        "an error message does not repeat a token sent in the request"
      ]
    }
  ],
  "metadata": {
    "rationale": "The request demands one shape for every error; FastAPI's defaults (detail lists, 403 for a missing bearer token, 405, plain-text 500) all break it. `internal` and the 405 mapping are additions because the request lists no code for them."
  }
}

## DEC-API [decision]: Wire format conventions

{
  "statement": "Ids are opaque non-empty strings. Request and success bodies are JSON with snake_case keys (except the calendar feed and the digest, which are text). Unknown fields in a request body are invalid; values are not coerced (\"3\" is not a number). Lists are answered as a bare JSON array. Creating answers 201 with the object including `id`; reading and changing answer 200; removing a signup answers 204 without a body. Times are sent as `YYYY-MM-DDTHH:MM:SSZ`; input must end in `Z` (offsets and zone-less times are invalid) and may carry fractional seconds, which are dropped. Person names and shift titles are trimmed, 1 to 200 characters, without control characters, line or paragraph separators or unpaired surrogates (so no line breaks). Unknown query parameters are ignored; a known one with a bad value is invalid.",
  "category": "interface",
  "verification": [
    {
      "command": "uv run pytest tests/test_dec_api.py",
      "asserts": [
        "a time with an offset or without a zone is 422 invalid, a time with fractional seconds is accepted and returned without them",
        "a number sent as a string is 422 invalid",
        "ids in responses are strings",
        "a name or title that is blank or contains a line break is 422 invalid",
        "names and titles are trimmed before the 1 to 200 character limit applies",
        "line and paragraph separators (U+2028, U+2029) are 422 invalid in a name or title",
        "an unknown query parameter is ignored"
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
        "GET /people on a fresh database is an empty list",
        "the token of an inactive person is 401",
        "the environment token has no person id"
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

## SIGNUP-TAKE [behavior]: Sign up for a shift

{
  "expectation": "When a person sends POST /shifts/{id}/signup, they get a place if one is free (201, {id, shift_id, person_id, status: \"confirmed\"}) and otherwise join the end of the waiting list (201, the same with status \"waiting\" and position).",
  "constraints": [
    "When several refusals apply, the first of already_signed_up, started, overlap is answered."
  ]
}

## PEOPLE-ADD [behavior]: Add a person

{
  "expectation": "When a coordinator sends POST /people with name, email and role, the person is created active and answered 201 with the person plus `token`."
}

## SHIFTS-PLAN [behavior]: Plan a shift

{
  "expectation": "When a coordinator sends POST /shifts with title, starts_at, ends_at and places, the shift is created and answered 201. A start in the past is accepted."
}

## FND-APP [foundation]: Project scaffolding and test harness

{
  "statement": "The repository is a uv project (pyproject.toml, uv.lock committed) for Python with FastAPI; pytest and httpx are development dependencies. The package `shiftbook` lives at the repository root and `shiftbook.main:app` is the FastAPI application. On startup (FastAPI lifespan, never at import time) the app reads SHIFTBOOK_DB (path of the single SQLite file) and SHIFTBOOK_TOKEN (the first coordinator's token) and creates any missing tables in that file; starting on an existing file keeps its data. Startup fails with an error when either variable is unset or empty. tests/conftest.py provides fixtures for: a started app on a fresh temporary database (`with TestClient(app)`), the coordinator headers for the environment token, a way to create a person and get their headers, and a fake clock that sets the current time."
}

# Groups these nodes are in

## HOURS [feature]: Worked hours

{
  "description": "Monthly report of hours worked."
}

## CALENDAR [feature]: Calendar feed

{
  "description": "Personal iCalendar subscription of one's confirmed shifts."
}

## DIGEST [feature]: Hallway digest

{
  "description": "Plain-text list of shifts in the coming week that still need people."
}


