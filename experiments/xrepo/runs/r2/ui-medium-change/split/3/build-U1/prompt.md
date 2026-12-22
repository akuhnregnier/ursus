You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22 and yarn; dependencies of `apps/react-vite` are installed. `yarn vitest run`, `yarn check-types` and `yarn lint` work there. Playwright with Chromium is preinstalled globally (/opt/pw-browsers/chromium; do not download browsers).

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Personal pins in the mocked API: per-user records, endpoints, delete, carry-over of stored data):

# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

{
  "expectation": "When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts",
      "asserts": [
        "call the mocked API with more than 10 discussions and assert: a term in mixed case matches the middle of a title and a match that would sit on page 2 unfiltered is returned on page 1",
        "a term like `.*` matches only literally",
        "a term found only in a body does not match",
        "surrounding spaces in q are ignored",
        "newest (no sort, and an unknown sort), oldest and title (with mixed-case titles) orders",
        "a discussion pinned by the requester that is last in the sort comes first on page 1, has pinned true and is absent when it does not match",
        "total and totalPages count matches",
        "another team's discussions never appear",
        "equal titles are ordered newest first",
        "two of the requester's pinned discussions follow the chosen sort among themselves",
        "a page past the end returns empty data with the true meta",
        "another user's pin on a discussion changes neither the requester's order nor its pinned (false)",
        "with 12 pinned discussions, page 1 holds 10 of them and page 2 starts with the other 2, followed by unpinned ones"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct], DOM-DISC-PIN [direct], API-DISC-LIST [direct], DEC-DISC-PINS [direct]
Implements: API-DISC-LIST, DOM-DISC-LIST
Within: DISC

# DISC-API-PIN [behavior]: Pin API pins and unpins for the requester only

{
  "expectation": "When a signed-in team member calls PUT or DELETE /discussions/:id/pin, the mocked API adds or removes that member's own pin, or refuses exactly as API-DISC-PIN says.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts",
      "asserts": [
        "a USER and an ADMIN each pin and unpin, and their GET /discussions and GET /discussions/:id reflect it",
        "a USER pins a discussion written by someone else",
        "after user A pins, user B of the same team gets pinned false by id and in the list, in B's unchanged order",
        "B pinning and unpinning the same discussion leaves the pin of A",
        "a request body naming another user's id still acts only on the requester's pin",
        "four or more pins of one user all succeed",
        "repeating PUT, and DELETE on an unpinned one, answer 200 and leave one and no pin record",
        "another team's discussion is 404 for both methods and no pin record changes",
        "signed out is 401 for both methods and no pin record changes",
        "with NODE_ENV stubbed to development, PUT writes the pin to the stored data and DELETE removes it"
      ]
    }
  ],
  "constraints": [
    "The limit of 3, its message and the admin-only 403 are removed from the handler (`MAX_PINNED`, `setPinned`), with their tests.",
    "In the existing src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx, replace the test of a refused fourth pin by one where a fourth pin succeeds, and seed pins as records. The Pin button's visibility in the web client is specified separately and is not part of the API change."
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], API-DISC-PIN [direct], DEC-DISC-PINS [direct]
Implements: API-DISC-PIN, DOM-DISC-PIN
Depends on: DISC-API-LIST
Within: DISC

# DISC-API-WRITE [behavior]: Create and edit requests change nobody's pin

{
  "expectation": "When a client sends POST /discussions or PATCH /discussions/:id, with or without `pinned` in the body, no pin is added or removed and the answer's `pinned` is the requester's own.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts",
      "asserts": [
        "POST with pinned true answers pinned false and creates no pin record",
        "PATCH with pinned true on a discussion the admin has not pinned creates no pin record",
        "PATCH of the title with pinned false, on a discussion pinned by the admin and by another user, keeps both pins and answers pinned true",
        "PATCH by an admin without a pin, on a discussion another user pinned, answers pinned false"
      ]
    }
  ],
  "constraints": [
    "Both handlers already take only `title` and `body` from the request (`pickWritableFields`); keep that."
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], DEC-DISC-PINS [direct]
Implements: DOM-DISC-PIN
Within: DISC

# DISC-PIN-DELETE [behavior]: Deleting a discussion removes all its pins

{
  "expectation": "When an admin deletes a discussion, every user's pin on it is removed, from the database and from the stored data.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin-delete.test.ts",
      "asserts": [
        "after DELETE of a discussion pinned by two users no pin record with its id is left",
        "pins on other discussions stay",
        "with NODE_ENV stubbed to development, the stored pins no longer hold the deleted discussion's",
        "the DELETE answer has pinned false",
        "a refused delete by a USER keeps the pins"
      ]
    }
  ],
  "constraints": [
    "The delete handler persists both `discussion` and `pin`. Who may delete, and its answers to refusals, stay as they are."
  ]
}

Rules: POL-DISC-CODE [inherited], API-DISC-LIST [direct], DEC-DISC-PINS [direct]
Implements: DOM-DISC-PIN
Depends on: DISC-API-PIN, DISC-API-LIST (2 hops)
Within: DISC

# DISC-PIN-MIGRATE [behavior]: Stored shared pins become pins of the team's admins

{
  "expectation": "When the mocked API loads data saved by the old version, each discussion stored with `pinned: true` becomes a pin of every ADMIN of its team and of nobody else.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/__tests__/pin-migration.test.ts",
      "asserts": [
        "after initializeDb on old stored data with two teams, each ADMIN of a team (two in one of them) has a pin on each of that team's pinned discussions",
        "a USER, an admin of another team, and unpinned discussions get no pin",
        "the stored data afterwards holds the pins under `pin` and no discussion has a `pinned` key, also with NODE_ENV `test`; users and other models are unchanged",
        "after removing a carried-over pin from the stored data and loading it again, the pin does not come back",
        "stored data that already has one of the pins and still has `pinned: true` loads without error and without a duplicate",
        "a team without an admin gets no pin and loading succeeds"
      ]
    }
  ],
  "constraints": [
    "Old shape, under localStorage `msw-db` in the browser and in mocked-db.json for mock-server.ts: `{ discussion: [{ id, teamId, pinned, ... }], user: [{ id, teamId, role, ... }], ... }`. Both are read by `loadDb` and loaded by `initializeDb`.",
    "The carry-over is part of `initializeDb` and is done when it resolves (the browser and mock-server.ts await it before serving). Read `pinned` from the raw loaded data: `model.create` drops the field once the model no longer has it.",
    "Rewrite the stored data once, in one write with `storeDb`: add the pins, delete `pinned` from every stored discussion. Not with `persistDb`, which writes one model and nothing under test. Keep pins already stored.",
    "A test stores old data, awaits `initializeDb()` and reads db and localStorage; to load again it first empties the in-memory models it loaded.",
    "Decided for the owner: the admins are those in the data at the time of loading; someone who registers later gets none of these pins, and in a team without an admin the old pin is dropped."
  ]
}

Rules: POL-DISC-CODE [inherited], DEC-DISC-PINS [direct]
Implements: DOM-DISC-PIN
Depends on: DISC-API-PIN, DISC-API-LIST (2 hops)
Within: DISC

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## POL-DISC-CODE [policy]: Codebase conventions for the discussions work

{
  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. A test of a rule that no longer exists (the limit of 3, pinning by admins only, pins shared by the team) is rewritten to assert the rule that replaced it. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.",
  "severity": "hard",
  "verification": [
    "cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint"
  ]
}

## DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging

{
  "statement": "A team's discussion list is defined by a search term q, a sort and a page. Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring case. Only the title is searched. Sort is one of `newest` (createdAt descending, the default), `oldest` (createdAt ascending) or `title` (title ascending, ignoring case). Any other value means `newest`. Order: matching discussions the requesting user has pinned first, then the other matching ones, each group in the chosen sort. Which discussions match is the same for every member of the team; only the order and `pinned` depend on who asks. Pinned discussions may fill more than one page. Matching and ordering apply to all of the team's discussions before the list is cut into pages of 10. Page is a positive integer; anything else means 1. Decided for the owner: inside the pinned group the chosen sort applies too (not pin time). Decided for the owner: discussions with equal titles (ignoring case) are ordered newest first. Decided for the owner: `newest` as default replaces today's order, which is the mock database insertion order (oldest first).",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
  ]
}

## DOM-DISC-PIN [domain]: Personal pin

{
  "statement": "A pin is one user's private mark on one discussion of their team. Pinned is not a property of the discussion: wherever a discussion is returned or shown, `pinned` is true exactly when the user asking has a pin on it. Every signed-in member of the team, ADMIN or USER, can pin and unpin any of its discussions, whoever wrote it, and only for themselves: nobody sees, sets or removes another user's pin, and nobody else's list changes. A user has at most one pin per discussion and there is no limit on how many discussions they pin. Deleting a discussion removes every user's pin on it. Creating or editing a discussion changes no pin. The API takes the user from the session, never from the request. Decided for the owner: deleting a user account leaves that user's pins in the data, where nobody can see them.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
  ]
}

## API-DISC-LIST [api_contract]: GET /discussions with search, sort and page

{
  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to its other fields: true when the requester has a pin on it. The same holds for every other response that holds a discussion: GET /discussions/:id, the pin endpoints, POST and PATCH (false for a new discussion) and DELETE /discussions/:id (always false, the pins are gone).",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
  ]
}

## DEC-DISC-PINS [decision]: Pins are their own records, one per user and discussion

{
  "statement": "The mocked API stores pins in their own `pin` model in src/testing/mocks/db.ts: `{ id, userId, discussionId }`, with `id: primaryKey(String)` set to `${userId}:${discussionId}`, so a user cannot hold two pins on one discussion. The `discussion` model loses its `pinned` field. Handlers compute `pinned` in each response from the requester's pins and persist pin changes with `persistDb('pin')`. The `Discussion` type in src/types/api.ts keeps `pinned: boolean`, now meaning the requester's pin.",
  "category": "architecture",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts",
      "asserts": [
        "pins of two users on one discussion are separate records and each sees only their own",
        "pinning twice leaves one record"
      ]
    }
  ],
  "metadata": {
    "rationale": "A pin belongs to a user and a discussion. As separate records, other users' pins cannot leak into responses that spread the discussion record, and deleting and carrying over work on pins alone.",
    "rejected_alternatives": [
      {
        "title": "A pinnedBy list on the discussion",
        "reason": "Every response spreading the record would expose who pinned it unless each one stripped the list."
      },
      {
        "title": "Keep pins only in the web client",
        "reason": "The API orders and pages the list, so it has to know the pins of the requester."
      }
    ]
  },
  "constraints": [
    "Test setup: seed a pin with `db.pin.create({ id: `${userId}:${discussionId}`, userId, discussionId })`. The mock database silently drops unknown fields, so an old `createDiscussion({ pinned: true })` or `db.discussion.update({ data: { pinned } })` pins nothing: such setups must be rewritten.",
    "`persistDb` does nothing when NODE_ENV is `test`: a test of what gets stored calls `vi.stubEnv('NODE_ENV', 'development')`, reads localStorage `msw-db` (one key per model), then `vi.unstubAllEnvs()`. Between tests of one file only localStorage is cleared, not the in-memory db."
  ]
}

## API-DISC-PIN [api_contract]: Pin and unpin endpoints act on the requester's own pin

{
  "statement": "PUT {API_URL}/discussions/:discussionId/pin adds the requester's pin, DELETE on the same URL removes it. Neither takes a body, and anything sent (such as a userId) is ignored. Every signed-in member of the discussion's team may call them, ADMIN or USER. Success is 200 with the discussion record as today (with `authorId`, without `author`), `pinned` true after PUT and false after DELETE. Pinning what the requester already pinned and unpinning what they have not pinned succeed and change nothing. Refusals change nothing and answer `{ message }`: 401 `Unauthorized` when not signed in; 404 `Discussion not found` when the id is not a discussion of the requester's team. There is no 403 and no limit.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
  ]
}

# Groups these nodes are in

## DISC [feature]: Find and pin discussions

{
  "description": "Search, sort, linkable list state and personal pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend."
}

Also contains, not part of this brief: DEC-DISC-URL (The address holds the list state), DISC-EMPTY (A search with no matches offers to clear it), DISC-FRESH (The list is current after create, edit and delete), DISC-LINK-LOGIN (A shared link survives signing in), DISC-LINKS (A shared address opens the same view and paging keeps it), DISC-PIN-HINT (The Discussions page says that pins are personal), DISC-PIN-SWITCH (The next user signing in on the same tab sees only their own pins), DISC-PIN-UI (Every user pins and unpins from the list and sees only their own), DISC-SEARCH (Search box filters the list after typing pauses), DISC-SORT (Sort select orders the list)


