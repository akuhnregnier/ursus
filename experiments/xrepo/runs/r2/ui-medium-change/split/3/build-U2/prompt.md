You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22 and yarn; dependencies of `apps/react-vite` are installed. `yarn vitest run`, `yarn check-types` and `yarn lint` work there. Playwright with Chromium is preinstalled globally (/opt/pw-browsers/chromium; do not download browsers).

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U2: Personal pins in the web client: buttons for everyone, personal-pin text, no carry-over between users on one tab):

# DISC-PIN-UI [behavior]: Every user pins and unpins from the list and sees only their own

{
  "expectation": "When a signed-in user clicks `Pin` or `Unpin` in a row, the API is called and their list reloads with the new state and order; `Pinned` shows only on rows that user has pinned.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx",
      "asserts": [
        "a USER (not admin): Pin on the oldest row moves it first and shows Pinned and Unpin; Unpin restores order and button",
        "an ADMIN can do the same",
        "each success shows the notification `Discussion Pinned` or `Discussion Unpinned`",
        "a fourth pin succeeds: four rows show Pinned",
        "a discussion pinned only by another user of the team shows no Pinned, has a Pin button and keeps its place",
        "the button shows a loading state while its request runs",
        "a refused request (PUT overridden to 404 `Discussion not found`) shows that message exactly once and no Pinned in the row"
      ]
    }
  ],
  "constraints": [
    "Columns: Title, Created At, View, Pin/Unpin, Delete. A pinned row's title cell holds the title and a separate element whose text is exactly `Pinned`; unpinned rows have no such element.",
    "The button's text and accessible name are exactly `Pin` or `Unpin`. Every signed-in user gets it: remove the ADMIN `Authorization` wrapper in pin-discussion.tsx. Delete stays admin-only, so a USER's row name is `<title> <date> View Pin` and an admin's stays `<title> <date> View Pin Delete Discussion`.",
    "The mutation hooks in src/features/discussions/api invalidate all discussion lists on success (DEC-DISC-URL), as today.",
    "A refused request shows the API's message once: the api client interceptor already raises the error notification, add no second one.",
    "Decided for the owner: the success notifications stay as they are, and pinning is offered only in the list, not on the discussion page."
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct], DOM-DISC-PIN [direct], API-DISC-LIST [direct], API-DISC-PIN [direct], DEC-DISC-URL [direct], DEC-DISC-PINS [direct]
Depends on: DISC-API-PIN, DISC-API-LIST (2 hops)
Within: DISC

# DISC-PIN-HINT [behavior]: The Discussions page says that pins are personal

{
  "expectation": "When a signed-in user opens the Discussions page, it shows the text `Pins are only visible to you.`",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin-hint.test.tsx",
      "asserts": [
        "an ADMIN and a USER each see exactly one element with that text",
        "it is also there for a team without discussions and for a search without matches"
      ]
    }
  ],
  "constraints": [
    "Always visible text (not a tooltip) near the list, whatever the list shows. Plain text, not a label, button or heading, so that existing selectors still match one element.",
    "Decided for the owner: this sentence is how the page makes clear that a pin is only one's own; `Pin`, `Unpin`, `Pinned` and the notification titles are not reworded."
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct]
Within: DISC

# DISC-PIN-SWITCH [behavior]: The next user signing in on the same tab sees only their own pins

{
  "expectation": "When one user signs out and another signs in or registers without a page reload, the discussions list shows the second user's pins and order, never the first user's.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin-switch.test.tsx",
      "asserts": [
        "in one running app with the route clientLoader: A sees a pinned row, signs out through the user menu, B of the same team logs in with the form and at once (no time advanced, no reload) sees no Pinned on A's row, B's own pin first and the matching buttons",
        "the same holds when the second user registers into A's team instead of logging in"
      ]
    }
  ],
  "constraints": [
    "Today cached discussion queries (keys start with `discussions`) survive sign-out and sign-in, and the route clientLoader returns cached data without asking: the next user would be shown the previous user's `Pinned` rows and order. Remove them (`queryClient.removeQueries`; invalidating still leaves the old data to be shown) when the user changes.",
    "Do it while no discussion list is mounted, for example in `onSuccess` of the login and register routes in src/app/routes/auth before navigating. Removing them during sign-out, with the list still mounted, can send a request without a session, and a 401 reloads to the login page. Shared components may not import from features.",
    "For the test: `renderApp` with `<ProtectedRoute><DashboardLayout><DiscussionsRoute/></DashboardLayout></ProtectedRoute>` at /app/discussions, the discussions `clientLoader`, and extra routes for /auth/login and /auth/register works; signing out leads to the login page with redirectTo set to the discussions page. Rendering `AppRouter` from src/app/router.tsx does not work under Vitest (router context error). A team to register into must exist in `db.team`."
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], DEC-DISC-URL [direct], DEC-DISC-PINS [direct]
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

## API-DISC-PIN [api_contract]: Pin and unpin endpoints act on the requester's own pin

{
  "statement": "PUT {API_URL}/discussions/:discussionId/pin adds the requester's pin, DELETE on the same URL removes it. Neither takes a body, and anything sent (such as a userId) is ignored. Every signed-in member of the discussion's team may call them, ADMIN or USER. Success is 200 with the discussion record as today (with `authorId`, without `author`), `pinned` true after PUT and false after DELETE. Pinning what the requester already pinned and unpinning what they have not pinned succeed and change nothing. Refusals change nothing and answer `{ message }`: 401 `Unauthorized` when not signed in; 404 `Discussion not found` when the id is not a discussion of the requester's team. There is no 403 and no limit.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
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

## DISC-API-PIN [behavior]: Pin API pins and unpins for the requester only

{
  "expectation": "When a signed-in team member calls PUT or DELETE /discussions/:id/pin, the mocked API adds or removes that member's own pin, or refuses exactly as API-DISC-PIN says.",
  "constraints": [
    "The limit of 3, its message and the admin-only 403 are removed from the handler (`MAX_PINNED`, `setPinned`), with their tests.",
    "In the existing src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx, replace the test of a refused fourth pin by one where a fourth pin succeeds, and seed pins as records. The Pin button's visibility in the web client is specified separately and is not part of the API change."
  ]
}

## DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

{
  "expectation": "When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches."
}

# Groups these nodes are in

## DISC [feature]: Find and pin discussions

{
  "description": "Search, sort, linkable list state and personal pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend."
}

Also contains, not part of this brief: DISC-API-WRITE (Create and edit requests change nobody's pin), DISC-EMPTY (A search with no matches offers to clear it), DISC-FRESH (The list is current after create, edit and delete), DISC-LINK-LOGIN (A shared link survives signing in), DISC-LINKS (A shared address opens the same view and paging keeps it), DISC-PIN-DELETE (Deleting a discussion removes all its pins), DISC-PIN-MIGRATE (Stored shared pins become pins of the team's admins), DISC-SEARCH (Search box filters the list after typing pauses), DISC-SORT (Sort select orders the list)


