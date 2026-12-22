You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22 and yarn; dependencies of `apps/react-vite` are installed. `yarn vitest run`, `yarn check-types` and `yarn lint` work there. Playwright with Chromium is preinstalled globally (/opt/pw-browsers/chromium; do not download browsers).

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Personal pins: storage, API, migration and UI):

# DISC-API-PIN [behavior]: Pin API sets and removes the caller's own pin

{
  "expectation": "When a signed-in user calls PUT or DELETE /discussions/:id/pin, the mocked API changes only that user's pin on that discussion, or refuses exactly as API-DISC-PIN says.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts",
      "asserts": [
        "for a USER and for an ADMIN: PUT answers 200 with pinned:true and GET /discussions/:id and the list then say pinned:true; DELETE answers pinned:false and they say false",
        "after A pins, a teammate B (and an admin who is not A) gets pinned:false from GET one and list, and B's list order is unchanged",
        "B pinning and unpinning the same discussion leaves A's pin in place",
        "one user can pin 5 or more discussions, all reported pinned",
        "PUT twice leaves one stored pin and one DELETE then removes it; DELETE without a pin is 200 and pinned:false",
        "another team's discussion and an unknown id are 404 for both methods and no pin is stored or removed",
        "signed out is 401 for both methods and nothing changes",
        "with process.env.NODE_ENV stubbed to development (persistDb does nothing under test), a PUT and a DELETE are reflected in the `discussionPin` array stored in localStorage `msw-db`"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], API-DISC-PIN [direct], DEC-DISC-PIN-STORE [direct]
Implements: API-DISC-PIN, DOM-DISC-PIN
Depends on: DISC-API-LIST
Within: DISC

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
        "a discussion the caller pinned that is last in the sort comes first on page 1 with pinned:true and is absent when it does not match",
        "total and totalPages count matches",
        "another team's discussions never appear",
        "equal titles are ordered newest first",
        "two discussions the caller pinned follow the chosen sort among themselves",
        "a page past the end returns empty data with the true meta",
        "a teammate asking for the same data gets the unpinned order (that discussion stays last, on page 2 with more than 10), every pinned:false, and the same total and totalPages"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct], DOM-DISC-PIN [direct], API-DISC-LIST [direct], DEC-DISC-PIN-STORE [direct]
Implements: API-DISC-LIST, DOM-DISC-LIST
Within: DISC

# DISC-API-WRITE [behavior]: Create and edit requests cannot set pins

{
  "expectation": "When a client sends `pinned` in POST /discussions or PATCH /discussions/:id, it is ignored: no pin of any user is added or removed, and the answer's `pinned` is the caller's own current pin.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts",
      "asserts": [
        "POST with pinned:true answers pinned:false and no pin is stored for the new discussion",
        "PATCH with pinned:true on a discussion the caller has not pinned adds no pin and answers pinned:false",
        "PATCH with pinned:false on one that the caller and a teammate pinned keeps both pins and answers pinned:true"
      ]
    }
  ],
  "constraints": [
    "Both handlers already take only `title` and `body` from the request (`pickWritableFields`); keep that. POST and PATCH answers keep their fields and carry `pinned` for the caller. Who may create, edit and delete discussions (admins) does not change."
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], DEC-DISC-PIN-STORE [direct]
Implements: DOM-DISC-PIN
Within: DISC

# DISC-PIN-DELETE [behavior]: Deleting a discussion deletes its pins

{
  "expectation": "When a discussion is deleted through DELETE /discussions/:id, every user's pin on it is deleted too, in memory and in the stored data.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-delete-pins.test.ts",
      "asserts": [
        "two users pinned discussion X and one pinned Y; after an admin deletes X no discussionPin record names X and the pin on Y remains",
        "with process.env.NODE_ENV stubbed to development, the stored msw-db holds no pin on X after the delete"
      ]
    }
  ],
  "constraints": [
    "The delete handler in src/testing/mocks/handlers/discussions.ts persists only `discussion` today; the pin collection must be persisted as well. Remove pins only for a discussion that was actually deleted. Who may delete, and which discussions, is unchanged."
  ]
}

Rules: POL-DISC-CODE [inherited], DEC-DISC-PIN-STORE [direct]
Implements: DOM-DISC-PIN
Depends on: DISC-API-PIN, DISC-API-LIST (2 hops)
Within: DISC

# DISC-PIN-MIGRATE [behavior]: Old shared pins become pins of the team's admins

{
  "expectation": "When the mocked database is initialised from data saved by the old version, each discussion stored with `pinned: true` becomes pinned for every ADMIN of its team and for nobody else, and the saved data is rewritten in the new form.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/__tests__/discussion-pins-migration.test.ts",
      "asserts": [
        "seed localStorage msw-db with old-form users (two admins and a USER in team 1, an admin in team 2) and discussions, call initializeDb: both team 1 admins have a pin on team 1's pinned discussion; the USER, the other team's admin and unpinned discussions have none",
        "the stored msw-db then has the pins under discussionPin and no discussion with a pinned key, with no NODE_ENV stubbing and before any request is made; its other data is unchanged",
        "a second load of the rewritten data adds no pin, and a pin removed by an admin does not come back",
        "more than 3 old pinned discussions in a team are all carried over",
        "old data without any pinned key, and empty storage, create no pins"
      ]
    }
  ],
  "constraints": [
    "The old form is what the current version saves in localStorage `msw-db` (and mock-server.ts in mocked-db.json): `discussion` entries with a boolean `pinned`, no `discussionPin` key. A stored discussion with a `pinned` key is what marks data as old.",
    "Read the flags from the raw loaded data: once `pinned` is gone from the model, `db.discussion.create` silently drops it, and the next persistDb('discussion') would erase it from storage for good.",
    "Do it inside `initializeDb`, before it resolves. Write the pins and the discussions without `pinned` in one `storeDb` call; do not use `persistDb`, which does nothing under NODE_ENV=test and would leave pins only in memory.",
    "Admins are the stored users with role `ADMIN` and the discussion's teamId at the time of the upgrade. Decided for the owner: someone who becomes an admin of the team later gets none of these pins.",
    "Tests share one in-memory db within a file (resetDb clears only localStorage), so seed records need ids of their own per test."
  ]
}

Rules: POL-DISC-CODE [inherited], DEC-DISC-PIN-STORE [direct]
Implements: DOM-DISC-PIN
Depends on: DISC-API-PIN, DISC-API-LIST (2 hops)
Within: DISC

# DISC-PIN-UI [behavior]: Everyone pins and unpins for themselves from the list

{
  "expectation": "When a signed-in user, admin or not, clicks `Pin` or `Unpin` in a row, the API is called and their list reloads with their new state and order; a row they pinned shows `Pinned`.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx",
      "asserts": [
        "for a USER and for an ADMIN: Pin on the oldest row moves it first, shows Pinned and Unpin, and raises `Discussion Pinned`; Unpin restores and raises `Discussion Unpinned`",
        "the clicked button shows a loading state while the request runs",
        "a user can pin more than 3 rows",
        "a discussion pinned only by a teammate shows no Pinned and offers Pin",
        "a refused request (for example a 404 for a discussion deleted meanwhile) shows the API message exactly once and the row gets no Pinned"
      ]
    }
  ],
  "constraints": [
    "Columns: Title, Created At, View, Pin/Unpin, Delete. A pinned row's title cell holds the title and a separate element whose text is exactly `Pinned`; unpinned rows have no such element.",
    "The button's text and accessible name are exactly `Pin` or `Unpin`. Every signed-in user gets it: remove the ADMIN `Authorization` wrapper in src/features/discussions/components/pin-discussion.tsx (Delete stays admin-only). It shows a loading state while its request runs.",
    "The mutation hooks in src/features/discussions/api keep invalidating all discussion lists on success (DEC-DISC-URL).",
    "A refused request shows the API's message. The api client interceptor already raises an error notification with that message: add no second one.",
    "Success raises a notification `Discussion Pinned` / `Discussion Unpinned`. Pinning is offered only in the list, not on the discussion page.",
    "In src/app/routes/app/discussions/__tests__/discussions.test.tsx the admin's row name stays `<title> <date> View Pin Delete Discussion`; a USER's row is `<title> <date> View Pin`."
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], API-DISC-PIN [direct], DEC-DISC-URL [direct]
Depends on: DISC-API-PIN, DISC-API-LIST (2 hops)
Within: DISC

# DISC-PIN-NOTE [behavior]: The discussions page says that pins are personal

{
  "expectation": "When a signed-in user opens the discussions page, it shows the text `Your pins are personal: only you see them.`",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx",
      "asserts": [
        "the exact text appears exactly once for a USER and for an ADMIN",
        "it is also there when the team has no discussions and when a search matches nothing"
      ]
    }
  ],
  "constraints": [
    "Plain visible text on the page above the list, not a tooltip, not only on hover and not a form label. It is outside the table and independent of the list's loading, empty and no-match states.",
    "Decided for the owner: this sentence is how `it should be clear that a pin is only their own` is met. The buttons stay `Pin` / `Unpin` and the marker stays `Pinned`."
  ]
}

Rules: POL-DISC-CODE [inherited]
Implements: DOM-DISC-PIN
Within: DISC

# DISC-PIN-SESSION [behavior]: Another user signing in never sees the previous user's pins

{
  "expectation": "When one user signs out and another signs in without reloading the page, the discussions list and discussion answers shown to the second user are fetched for them: none of the first user's pins or order appears, not even briefly.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx",
      "asserts": [
        "in one running app (one query client, route clientLoader attached): A sees their Pinned row, signs out with Sign Out, teammate B signs in through the login form and returns to the list within 60 s: the first rows rendered have no Pinned and are in B's order",
        "signing out raises no error notification and no extra redirect"
      ]
    }
  ],
  "constraints": [
    "Today the query client keeps `['discussions', ...]` data across sign-out and sign-in (client-side navigation, staleTime 60 s, and the route clientLoader returns cached data), and the keys do not name the user. Since `pinned` and the order are now per user, discard (remove, not merely invalidate) the cached discussion data when the user changes.",
    "Removing it must not make a request while signed out: a 401 makes the api client hard-redirect and notify. src/lib must not import from features (POL-DISC-CODE)."
  ]
}

Rules: POL-DISC-CODE [inherited]
Implements: DOM-DISC-PIN
Depends on: DISC-PIN-UI, DISC-API-PIN (2 hops), DISC-API-LIST (3 hops)
Within: DISC

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## POL-DISC-CODE [policy]: Codebase conventions for the discussions work

{
  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. Tests of rules the graph has dropped (only admins pin, at most 3 pins per team, one shared `pinned` field) are rewritten to assert the rules that replace them; tests that set `pinned` on a stored discussion set a `discussionPin` record instead. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.",
  "severity": "hard",
  "verification": [
    "cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint"
  ]
}

## DOM-DISC-PIN [domain]: Pins are personal

{
  "statement": "A pin is a relation between one user and one discussion of that user's team: this user has pinned this discussion. Every signed-in user, ADMIN or USER, can pin and unpin any discussion of their team for themselves. There is at most one pin per user and discussion, and no limit on how many discussions a user has pinned. A pin is seen only by its owner: `pinned` in an API answer means `the user asking has pinned this discussion`, and setting or removing a pin changes nothing for anyone else (their order, their `Pinned` markers, their stored pins). No answer reveals who else pinned a discussion. A new discussion has no pins, its author included. Deleting a discussion deletes all pins on it. Nothing else removes another user's pins. Pins carried over from the old shared state are described in DISC-PIN-MIGRATE. Decided for the owner: pins of a deleted user may stay stored, since nobody can see them.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
  ]
}

## API-DISC-LIST [api_contract]: GET /discussions with search, sort and page

{
  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields: true exactly when the user asking has a pin on it. The same holds for GET /discussions/:id. The `Discussion` type in src/types/api.ts keeps `pinned`; where it is stored is DEC-DISC-PIN-STORE. Nothing else about the answer changes: no list of pins or of pinning users is added.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
  ]
}

## API-DISC-PIN [api_contract]: Pin and unpin endpoints act for the user asking

{
  "statement": "PUT {API_URL}/discussions/:discussionId/pin sets the pin of the user asking and DELETE on the same URL removes it; neither takes a body, and the user is taken from the session only. Any signed-in member of the discussion's team may call both, whatever the role. Success is 200 with the discussion's stored fields (as today, without expanded author) plus `pinned` (true after PUT, false after DELETE). Pinning an already pinned discussion and unpinning an unpinned one succeed and change nothing. There is no limit, so no `403` and no `You can pin at most 3 discussions` any more. Refusals leave the data unchanged and answer `{ message }`: 401 `Unauthorized` when not signed in; 404 `Discussion not found` when the id is not a discussion of the caller's team. A successful change is persisted (persistDb of the pin collection).",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
  ]
}

## DEC-DISC-PIN-STORE [decision]: Pins are stored per user in their own collection

{
  "statement": "The mocked database (src/testing/mocks/db.ts) gets a model `discussionPin` with `id` (primary key, nanoid), `userId`, `discussionId` and `createdAt`, stored under the key `discussionPin` like the other models. The `discussion` model loses its `pinned` property. The `pinned` of an API answer is computed for the user asking from these records; it is never stored on a discussion.",
  "category": "architecture",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts",
      "asserts": [
        "a PUT adds one discussionPin record with the caller's userId and the discussionId, and the stored discussion entity has no `pinned` property"
      ]
    }
  ],
  "metadata": {
    "rationale": "A pin belongs to a user and a discussion together. A separate collection keeps one user's writes away from others' and from discussion edits, and makes removal on delete one query."
  }
}

## DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging

{
  "statement": "A team's discussion list is defined by a search term q, a sort and a page. Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring case. Only the title is searched. Sort is one of `newest` (createdAt descending, the default), `oldest` (createdAt ascending) or `title` (title ascending, ignoring case). Any other value means `newest`. Order: first the matching discussions that the user asking has pinned (DOM-DISC-PIN), then all other matching ones, each group in the chosen sort. Matching and ordering apply to all of the team's discussions before the list is cut into pages of 10. Page is a positive integer; anything else means 1. The order therefore differs between users of one team; which discussions match, `total` and the page count do not. Decided for the owner: inside the pinned group the chosen sort applies too (not pin time). Decided for the owner: discussions with equal titles (ignoring case) are ordered newest first. Decided for the owner: `newest` as default replaces today's order, which is the mock database insertion order (oldest first).",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
  ]
}

## DEC-DISC-URL [decision]: The address holds the list state

{
  "statement": "On /app/discussions the search term, sort and page are the query parameters `q`, `sort` (`newest`|`oldest`|`title`) and `page`, read with the meaning in DOM-DISC-LIST. Defaults are never written: no `q` when there is no search, no `sort=newest`, no `page=1`. The only other list state is the text being typed in the search box. The route clientLoader, the list and the query key all derive q, sort and page from the address through one shared parser in the discussions feature, so the loader prefetches exactly what the list reads. React Query keys for lists stay under the `['discussions', ...]` prefix and include q, sort and page. Create and delete invalidate `getDiscussionsQueryOptions().queryKey`; called without arguments it must still be exactly `['discussions']`, so that every cached page, search and sort is invalidated. Rejected: filtering or sorting in the browser (the API must do it across all pages).",
  "category": "pattern",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-links.test.tsx"
  ],
  "metadata": {
    "rationale": "A copied link must open the same view, so the address is the only source of truth; a second copy in a store or component state would drift from it."
  }
}

# Groups these nodes are in

## DISC [feature]: Find and pin discussions

{
  "description": "Search, sort, linkable list state and personal pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend."
}

Also contains, not part of this brief: DISC-EMPTY (A search with no matches offers to clear it), DISC-FRESH (The list is current after create, edit and delete), DISC-LINK-LOGIN (A shared link survives signing in), DISC-LINKS (A shared address opens the same view and paging keeps it), DISC-SEARCH (Search box filters the list after typing pauses), DISC-SORT (Sort select orders the list)


