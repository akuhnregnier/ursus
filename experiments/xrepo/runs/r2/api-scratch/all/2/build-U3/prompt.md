You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: `uv` with Python 3.13 and network access to PyPI.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U3: Swapping shifts):

# SWAPS-PROPOSE [behavior]: Propose a swap

{
  "expectation": "When a person sends POST /swaps with shift_id (their own), person_id and their_shift_id, an open proposal is created and answered 201, changing no places.",
  "verification": [
    {
      "command": "uv run pytest tests/test_swaps_propose.py",
      "asserts": [
        "201 with id, proposer_id the caller and status open; places unchanged",
        "the same shift twice or oneself as person_id is 422 invalid",
        "an unknown shift or person is 404",
        "either of the two lacking a confirmed place (waiting does not count) is 409 swap_void",
        "a started shift is 409 started",
        "a swap that would put one of them into a shift twice is 409 already_signed_up",
        "a swap that would leave either with overlapping shifts is 409 overlap",
        "shifts that overlap only each other can be swapped",
        "the environment token is 403"
      ]
    }
  ],
  "constraints": [
    "When several refusals apply, the first of swap_void, started, already_signed_up, overlap is answered."
  ]
}

Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Implements: DOM-SWAP
Depends on: SIGNUP-TAKE, PEOPLE-ADD (2 hops), SHIFTS-PLAN (2 hops), FND-APP (3 hops)
Within: SWAPS

# SWAPS-INBOX [behavior]: See proposals made to me

{
  "expectation": "When a person requests GET /swaps, the open proposals addressed to them that are not void and whose two shifts have not started are listed, oldest first.",
  "verification": [
    {
      "command": "uv run pytest tests/test_swaps_inbox.py",
      "asserts": [
        "the addressee sees the proposal, the proposer and third parties do not",
        "accepted, declined, void and started proposals are not listed",
        "the environment token is 403"
      ]
    }
  ]
}

Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Implements: DOM-SWAP
Depends on: SWAPS-PROPOSE, SIGNUP-TAKE (2 hops), PEOPLE-ADD (3 hops), SHIFTS-PLAN (3 hops), FND-APP (4 hops)
Within: SWAPS

# SWAPS-ACCEPT [behavior]: Accept a swap

{
  "expectation": "When the addressee sends POST /swaps/{id}/accept, the two confirmed places change hands in one step and the proposal is answered 200 with status accepted.",
  "verification": [
    {
      "command": "uv run pytest tests/test_swaps_accept.py",
      "asserts": [
        "each of the two is confirmed in the other's shift and no longer in their own; taken counts are unchanged",
        "a waiting entry of either on the shift they receive is removed",
        "nobody else in either queue is promoted into the exchanged places",
        "a passed-over waiting person whose overlap the swap ended is promoted into a free place",
        "a void or already answered proposal is 409 swap_void",
        "a started shift is 409 started",
        "an overlap or double signup that arose since the proposal is 409 overlap or already_signed_up and changes nothing",
        "anyone but the addressee, coordinators and the proposer included, is 403; an unknown id is 404"
      ]
    }
  ],
  "constraints": [
    "When several refusals apply, the first of swap_void, started, already_signed_up, overlap is answered."
  ]
}

Rules: POL-PROMOTE [direct], DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Implements: DOM-SIGNUP, DOM-SWAP
Depends on: SWAPS-PROPOSE, SIGNUP-TAKE (2 hops), PEOPLE-ADD (3 hops), SHIFTS-PLAN (3 hops), FND-APP (4 hops)
Within: SWAPS

# SWAPS-DECLINE [behavior]: Decline a swap

{
  "expectation": "When the addressee sends POST /swaps/{id}/decline on an open, non-void proposal, it is answered 200 with status declined and no places change.",
  "verification": [
    {
      "command": "uv run pytest tests/test_swaps_decline.py",
      "asserts": [
        "places unchanged and the proposal leaves GET /swaps",
        "a void or already answered proposal is 409 swap_void",
        "anyone but the addressee is 403, an unknown id is 404"
      ]
    }
  ]
}

Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Implements: DOM-SWAP
Depends on: SWAPS-PROPOSE, SIGNUP-TAKE (2 hops), PEOPLE-ADD (3 hops), SHIFTS-PLAN (3 hops), FND-APP (4 hops)
Within: SWAPS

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

## DOM-SWAP [domain]: Swap proposal

{
  "statement": "A swap proposal exchanges the proposer's confirmed place in `shift_id` for the confirmed place of `person_id` in `their_shift_id`. It is shown as {id, proposer_id, shift_id, person_id, their_shift_id, status} with status `open`, `accepted` or `declined`. It is bound to the two signups it was made for: once either is removed for any reason (drop-out, removal, deactivation, another swap) the proposal is void for good, even if the person signs up again. A proposal can be carried out only while open, not void, with both shifts not started, and if afterwards neither of the two has overlapping confirmed shifts or already holds a confirmed place in the shift they receive (a waiting entry there does not count; it is removed by the swap). Proposals reserve nothing: any number may be open for the same place. Swaps are allowed in the last 24 hours before a start, since both places stay filled.",
  "verification": [
    {
      "command": "uv run pytest tests/test_dom_swap.py",
      "asserts": [
        "a proposal stays void after the lost place is taken again",
        "a swap is possible less than 24 hours before the start",
        "two open proposals for one place: accepting one voids the other"
      ]
    }
  ],
  "metadata": {
    "notes": "Decided by the spec author: the 24-hour rule does not apply to swaps; void is permanent."
  }
}

## POL-PROMOTE [policy]: Free places go to the waiting list at once

{
  "statement": "After every change (a drop-out, a removal, a deactivation, raising places, an accepted swap, or any change that ends a waiting person's overlap), no shift that has not started has a free place while its queue holds someone whose confirmed shifts do not overlap it. The first such person in queue order becomes confirmed, in the same request and transaction. Someone with an overlapping confirmed shift is passed over and keeps their place in the queue. Shifts are filled in order of starts_at then id, so a person waiting for two overlapping shifts gets the earlier one. Once a shift has started nobody is promoted, although its queue stays listed. Promotion also happens in the last 24 hours before the start.",
  "severity": "hard",
  "verification": [
    {
      "command": "uv run pytest tests/test_pol_promote.py",
      "asserts": [
        "a drop-out, a coordinator removal, a deactivation and raising places each promote the first waiting person without further action",
        "a waiting person with an overlapping confirmed shift is passed over and keeps their position",
        "when the overlapping confirmed place is given up, the passed-over person is promoted into a still free place",
        "with two free waited shifts that overlap, the earlier one is taken",
        "removing someone from a started shift promotes nobody",
        "promotion happens less than 24 hours before the start",
        "of two overlapping waited shifts with the same start, the one with the smaller id is taken",
        "removing or deactivating someone on a started shift still promotes those whose overlap that ends into other shifts",
        "if the promotion fails, the change that caused it is rolled back"
      ]
    }
  ],
  "metadata": {
    "notes": "Decided by the spec author: the request says a place freed 'for whatever reason' is filled, but nobody can sign up for a started shift, and promoting then would credit hours nobody worked. Also decided: a place left free because everyone waiting was blocked is filled as soon as one of them is no longer blocked."
  }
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

## SWAPS [feature]: Swapping shifts

{
  "description": "Two people exchange confirmed places by proposal and answer."
}


