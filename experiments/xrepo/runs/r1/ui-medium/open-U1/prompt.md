You are a developer on the repository in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the `ursus context` output for this unit's nodes; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units of the same project may already be committed.

Rules:
- Implement what the spec says, with tests. Follow the repository's own conventions.
- Whenever the spec leaves you without something you need, contradicts itself or the code, write it down when it happens in `/work/handoff/worklog.md`: which node, what was missing or wrong, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), and what you did. Then make the most sensible choice and go on. Log it there too when a tool, its docs or the format gets in your way: what you tried, what happened, what you wanted instead, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.

Workstation: Node 22 and yarn; dependencies of `apps/react-vite` are installed. `yarn vitest run`, `yarn check-types` and `yarn lint` work there. Playwright with Chromium is preinstalled globally (/opt/pw-browsers/chromium; do not download browsers).

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Mock API: search, sort, paging and pinning):

# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

{
  "expectation": "When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.",
  "verification": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts  (call the mocked API with more than 10 discussions and assert: a term in mixed case matches the middle of a title and a match that would sit on page 2 unfiltered is returned on page 1; a term like `.*` matches only literally; a term found only in a body does not match; surrounding spaces in q are ignored; newest (no sort, and an unknown sort), oldest and title (with mixed-case titles) orders; a pinned discussion that is last in the sort comes first on page 1 and is absent when it does not match; total and totalPages count matches; another team's discussions never appear; equal titles are ordered newest first; two pinned discussions follow the chosen sort among themselves; a page past the end returns empty data with the true meta)"
}

## Effective constraints (3)
- POL-DISC-CODE (Codebase conventions for the discussions work) [inherited]: All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.
- DOM-DISC-LIST (Discussion list: matching, ordering and paging) [direct]: A team's discussion list is defined by a search term q, a sort and a page. Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring case. Only the title is searched. Sort is one of `newest` (createdAt descending, the default), `oldest` (createdAt ascending) or `title` (title ascending, ignoring case). Any other value means `newest`. Order: matching pinned discussions first, then matching unpinned ones, each group in the chosen sort. Matching and ordering apply to all of the team's discussions before the list is cut into pages of 10. Page is a positive integer; anything else means 1. Decided for the owner: inside the pinned group the chosen sort applies too (not pin time). Decided for the owner: discussions with equal titles (ignoring case) are ordered newest first. Decided for the owner: `newest` as default replaces today's order, which is the mock database insertion order (oldest first).
- API-DISC-LIST (GET /discussions with search, sort and page) [direct]: GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).

## Contained in (1)
- DISC (Find and pin discussions) [1 hop(s)]

## Depends on, transitive (0)


---

# DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3

{
  "expectation": "When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pinned state or refuses exactly as API-DISC-PIN says.",
  "verification": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (assert: admin pins and unpins and GET reflects it; fourth pin is 400 with `You can pin at most 3 discussions` and stays unpinned; re-pinning with 3 pinned succeeds; after unpinning or deleting one a new pin succeeds; another team's pins do not count; USER gets 403 for both methods; another team's discussion is 404; signed out is 401)"
}

## Effective constraints (4)
- POL-DISC-CODE (Codebase conventions for the discussions work) [inherited]: All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.
- DOM-DISC-PIN (Pinned discussion) [direct]: A discussion is pinned or not (`pinned: boolean`, false when created, shared by everyone in the team). Only an ADMIN of the discussion's team can pin or unpin. A team has at most 3 pinned discussions at any time. Deleting a pinned discussion frees its place. The API enforces the admin rule and the limit; the UI hiding a button is not enforcement.
- API-DISC-LIST (GET /discussions with search, sort and page) [direct]: GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).
- API-DISC-PIN (Pin and unpin endpoints) [direct]: PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.

## Contained in (1)
- DISC (Find and pin discussions) [1 hop(s)]

## Depends on, transitive (1)
- DISC-API-LIST (List API searches, sorts and pages the team's discussions) [1 hop(s)]: When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.


---

# DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state

{
  "expectation": "When a client sends `pinned` in POST /discussions or PATCH /discussions/:id, it is ignored: a new discussion is unpinned and an edited one keeps its pinned state.",
  "verification": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (as admin with 3 pinned: POST with pinned:true creates an unpinned discussion; PATCH with pinned:true on an unpinned one leaves it unpinned; PATCH of title on a pinned one keeps it pinned)",
  "constraints": [
    "Both handlers today spread the whole request body into the database; take only `title` and `body` from it, otherwise the limit and the pin endpoints can be bypassed."
  ]
}

## Effective constraints (4)
- own: Both handlers today spread the whole request body into the database; take only `title` and `body` from it, otherwise the limit and the pin endpoints can be bypassed.
- POL-DISC-CODE (Codebase conventions for the discussions work) [inherited]: All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.
- DOM-DISC-PIN (Pinned discussion) [direct]: A discussion is pinned or not (`pinned: boolean`, false when created, shared by everyone in the team). Only an ADMIN of the discussion's team can pin or unpin. A team has at most 3 pinned discussions at any time. Deleting a pinned discussion frees its place. The API enforces the admin rule and the limit; the UI hiding a button is not enforcement.
- API-DISC-LIST (GET /discussions with search, sort and page) [direct]: GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).

## Contained in (1)
- DISC (Find and pin discussions) [1 hop(s)]

## Depends on, transitive (0)

