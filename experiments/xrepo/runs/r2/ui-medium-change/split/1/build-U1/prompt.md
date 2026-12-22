You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22 and yarn; dependencies of `apps/react-vite` are installed. `yarn vitest run`, `yarn check-types` and `yarn lint` work there. Playwright with Chromium is preinstalled globally (/opt/pw-browsers/chromium; do not download browsers).

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Personal pins in the mocked API, including conversion of stored data):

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
        "a discussion the caller pinned that is last in the sort comes first on page 1 and is absent when it does not match",
        "total and totalPages count matches",
        "another team's discussions never appear",
        "equal titles are ordered newest first",
        "two discussions the caller pinned follow the chosen sort among themselves",
        "a page past the end returns empty data with the true meta",
        "with a teammate's pin on a discussion, the caller's list keeps it in its sort position with pinned false, while the teammate's list has it first with pinned true",
        "more than 3 pins of the caller are all first, also across pages"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct], DOM-DISC-PIN [direct], API-DISC-LIST [direct], DEC-DISC-PIN-STORE [direct]
Implements: API-DISC-LIST, DOM-DISC-LIST
Within: DISC

# DISC-API-PIN [behavior]: Pin API sets and removes the caller's own pin

{
  "expectation": "When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the caller's own pin or refuses exactly as API-DISC-PIN says.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts",
      "asserts": [
        "a USER and an ADMIN can each pin and unpin, and GET /discussions/:id and the list reflect it for them",
        "a teammate who did not pin gets pinned false from GET one and the list, before and after",
        "two users pin the same discussion and one unpins: the other's pin stays",
        "one user pins more than 3 discussions",
        "repeating PUT leaves one pin record, so one DELETE unpins; DELETE without a pin is 200",
        "another team's discussion is 404 for both methods and creates no pin",
        "signed out is 401 for both methods and changes nothing",
        "with NODE_ENV stubbed to development (vi.stubEnv, otherwise persistDb writes nothing) a pin and an unpin are written to localStorage `msw-db` under `discussionPin`"
      ]
    }
  ],
  "constraints": [
    "The test file replaces today's cases for the limit and the 403.",
    "src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx also relies on the old API: remove its fourth-pin refusal test and set up its USER test with a `discussionPin` record instead of `data: { pinned }`, so the whole suite passes after this API change. The buttons themselves are changed by DISC-PIN-UI."
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], API-DISC-PIN [direct], DEC-DISC-PIN-STORE [direct]
Implements: API-DISC-PIN, DOM-DISC-PIN
Depends on: DISC-API-LIST
Within: DISC

# DISC-API-WRITE [behavior]: Create and edit requests cannot set pins

{
  "expectation": "When a client sends `pinned` in POST /discussions or PATCH /discussions/:id, it is ignored: nobody's pins change, and the answer's `pinned` is the caller's real pin.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts",
      "asserts": [
        "POST with pinned:true answers pinned false and creates no pin record",
        "PATCH with pinned:true on a discussion the caller has not pinned answers pinned false and creates no pin",
        "PATCH of the title with pinned:false on a discussion the caller and a teammate pinned answers pinned true and keeps both pins"
      ]
    }
  ],
  "constraints": [
    "Both handlers take only `title` and `body` from the request body; keep it so."
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], DEC-DISC-PIN-STORE [direct]
Implements: DOM-DISC-PIN
Within: DISC

# DISC-PIN-DELETE [behavior]: Deleting a discussion deletes its pins

{
  "expectation": "When an admin deletes a discussion with DELETE /discussions/:id, every user's pin on it is removed, also from the stored data.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin-delete.test.ts",
      "asserts": [
        "a discussion pinned by two users is deleted: no pin record with its id remains",
        "pins on other discussions remain",
        "with NODE_ENV stubbed to development (vi.stubEnv) the stored `msw-db` has neither the discussion nor its pins",
        "a delete refused because the caller is a USER removes no pin",
        "the DELETE answer has pinned true when the caller had pinned the discussion, false when only a teammate had"
      ]
    }
  ],
  "constraints": [
    "Pins are removed only when the discussion really was deleted. Who may delete what is unchanged.",
    "Persist both models (`persistDb('discussion')` and `persistDb('discussionPin')`).",
    "The DELETE answer's `pinned` is the caller's pin as it was just before the delete."
  ]
}

Rules: POL-DISC-CODE [inherited], DEC-DISC-PIN-STORE [direct]
Implements: DOM-DISC-PIN
Depends on: DISC-API-PIN, DISC-API-LIST (2 hops)
Within: DISC

# DISC-PIN-MIGRATE [behavior]: Stored shared pins become the team admins' own pins

{
  "expectation": "When the mocked API loads data saved by the old version, each discussion stored with `pinned: true` becomes pinned for every ADMIN of its team, and for nobody else.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/__tests__/db-migration.test.ts",
      "asserts": [
        "seed localStorage `msw-db` as the old version wrote it (two teams, one with two admins and a USER, discussions with pinned true, false and absent), await initializeDb: each admin of the team has exactly one pin per pinned discussion; the USER, the other team's admin and unpinned discussions have none",
        "the stored `msw-db` afterwards holds those `discussionPin` records and no discussion with a `pinned` key; users and discussions are otherwise kept",
        "loading again (after `drop(db)` from @mswjs/data) creates no duplicate pins",
        "a pin removed from the stored data after the conversion does not come back on the next load",
        "pins already stored are kept, and data without any `pinned` key loads unchanged"
      ]
    }
  ],
  "constraints": [
    "The conversion runs inside initializeDb (src/testing/mocks/db.ts), which the browser worker and mock-server.ts both await at start, so it covers localStorage and mocked-db.json alike.",
    "It writes the converted data back at once with `storeDb` (all models in one write), not with `persistDb`, which does nothing in tests and rewrites one model only. Otherwise the old flags stay stored and an unpinned discussion is pinned again on the next reload.",
    "The presence of the `pinned` key on a stored discussion is what marks unconverted data. Read it from the raw stored object: the database model drops unknown properties on create.",
    "Decided for the owner: \"the admins of that team\" are those in the data at the time of conversion; a later admin gets no pins from it. A pinned discussion of a team without admins ends up unpinned.",
    "`loadDb` can return an empty object (no data yet); that loads nothing, as today."
  ]
}

Rules: POL-DISC-CODE [inherited], DEC-DISC-PIN-STORE [direct]
Implements: DOM-DISC-PIN
Within: DISC

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## POL-DISC-CODE [policy]: Codebase conventions for the discussions work

{
  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. Tests of the earlier shared pinning (only admins pin, at most 3, `pinned` stored on the discussion) assert behavior that no longer exists: replace them with tests of the personal pins. In tests a pin is a `discussionPin` record (DEC-DISC-PIN-STORE), no longer `pinned: true` on a discussion, which the database silently ignores. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.",
  "severity": "hard",
  "verification": [
    "cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint"
  ]
}

## DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging

{
  "statement": "A team's discussion list, as one user sees it, is defined by that user's pins, a search term q, a sort and a page. Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring case. Only the title is searched. Sort is one of `newest` (createdAt descending, the default), `oldest` (createdAt ascending) or `title` (title ascending, ignoring case). Any other value means `newest`. Order: matching discussions that the person asking has pinned (DOM-DISC-PIN) first, then all other matching ones, each group in the chosen sort. Matching and ordering apply to all of the team's discussions before the list is cut into pages of 10. Page is a positive integer; anything else means 1. Decided for the owner: inside the pinned group the chosen sort applies too (not pin time). Decided for the owner: discussions with equal titles (ignoring case) are ordered newest first. Decided for the owner: `newest` as default replaces today's order, which is the mock database insertion order (oldest first).",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
  ]
}

## DOM-DISC-PIN [domain]: A pin belongs to one user

{
  "statement": "A pin is a mark that one user sets on one discussion of their team, for themselves only. A discussion is `pinned` for a user exactly when that user has pinned it: any number of users can each pin the same discussion, and one user's pin never changes what another sees (neither order nor marker), admins included. Every signed-in user, ADMIN or USER, can pin and unpin any discussion of their own team, and none of another team. There is no limit on the number of pins. A user has at most one pin per discussion. A new discussion is pinned for nobody, its author included. Deleting a discussion deletes all its pins. Decided for the owner: deleting a user does not require deleting their pins (nobody can see them, ids are not reused).",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
  ]
}

## API-DISC-LIST [api_contract]: GET /discussions with search, sort and page

{
  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Every Discussion the API answers with (list items, GET /discussions/:id, and the answers of POST, PATCH, DELETE and the pin endpoints) carries `pinned: boolean`, which says whether the caller has pinned it. The `Discussion` type in src/types/api.ts keeps that field. No answer reveals who else has pinned a discussion.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
  ]
}

## DEC-DISC-PIN-STORE [decision]: Pins are records of user and discussion, not a discussion field

{
  "statement": "The mocked database (src/testing/mocks/db.ts) gets a model `discussionPin: { id: primaryKey(nanoid), userId: String, discussionId: String }`, stored like the other models under the key `discussionPin`, and the `discussion` model loses `pinned`. The handlers compute `pinned` for the signed-in user in every answer; for the list they do so before ordering and cutting into pages.",
  "category": "architecture",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
  ],
  "metadata": {
    "rationale": "A pin is a relation between one user and one discussion. A separate model makes per-user state and cleanup on delete plain queries, and a stored shared flag cannot be served by mistake.",
    "rejected_alternatives": [
      {
        "title": "A list of user ids on each discussion",
        "reason": "Every handler that returns a discussion would have to strip it, or it leaks who pinned what."
      },
      {
        "title": "Keeping pins in the browser app",
        "reason": "The API must order pinned discussions first across all pages, and the owner keeps the pin endpoints."
      }
    ]
  }
}

## API-DISC-PIN [api_contract]: Pin and unpin endpoints act for the caller

{
  "statement": "PUT {API_URL}/discussions/:discussionId/pin pins the discussion for the caller and DELETE on the same URL removes the caller's pin; neither takes a body; both are open to ADMIN and USER. Success is 200 with the discussion (the bare object, as today), `pinned` being true after PUT and false after DELETE. Refusals leave the data unchanged and answer `{ message }`: 401 `Unauthorized` when not signed in; 404 `Discussion not found` when the id is not a discussion of the caller's team. There is no 403 and no limit refusal any more. PUT on a discussion the caller already pinned and DELETE on one they have not pinned succeed and change nothing. Other users' pins are never added or removed. The change is persisted (`persistDb('discussionPin')`).",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
  ]
}

# Groups these nodes are in

## DISC [feature]: Find and pin discussions

{
  "description": "Search, sort, linkable list state and personal pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend."
}

Also contains, not part of this brief: DEC-DISC-URL (The address holds the list state), DISC-EMPTY (A search with no matches offers to clear it), DISC-FRESH (The list is current after create, edit and delete), DISC-LINK-LOGIN (A shared link survives signing in), DISC-LINKS (A shared address opens the same view and paging keeps it), DISC-PIN-NOTE (The discussions page says that pins are personal), DISC-PIN-SESSION (The next user of a tab never sees the previous user's pins), DISC-PIN-UI (Every user pins and unpins from the list), DISC-SEARCH (Search box filters the list after typing pauses), DISC-SORT (Sort select orders the list)


