You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22 and yarn; dependencies of `apps/react-vite` are installed. `yarn vitest run`, `yarn check-types` and `yarn lint` work there. Playwright with Chromium is preinstalled globally (/opt/pw-browsers/chromium; do not download browsers).

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U2: Pin buttons for everyone, personal-pin note, no leaking between sessions):

# DISC-PIN-UI [behavior]: Every user pins and unpins from the list

{
  "expectation": "When a signed-in user, admin or not, clicks `Pin` or `Unpin` in a row, the API is called and their list reloads with the new state and order; only rows they pinned show `Pinned`.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx",
      "asserts": [
        "for a USER: Pin on the oldest row moves it first, shows Pinned and Unpin; Unpin restores",
        "for an ADMIN the same buttons work",
        "a user can have 4 rows pinned at once and no limit message appears",
        "a discussion pinned only by a teammate shows no Pinned, has a Pin button and keeps its sort position",
        "a USER row has no Delete Discussion button",
        "Pin on a discussion deleted meanwhile shows `Discussion not found` exactly once"
      ]
    }
  ],
  "constraints": [
    "Columns: Title, Created At, View, Pin/Unpin, Delete. A pinned row's title cell holds the title and a separate element whose text is exactly `Pinned`; unpinned rows have no such element.",
    "The button's text and accessible name are exactly `Pin` or `Unpin`. Every signed-in user gets it: remove the `Authorization` wrapper in src/features/discussions/components/pin-discussion.tsx. Delete stays admin-only. It shows a loading state while its request runs.",
    "The mutation hooks stay in src/features/discussions/api and, on success, invalidate all discussion lists (DEC-DISC-URL).",
    "A refused pin or unpin shows the API's message. The api client interceptor already raises that error notification: add no second one.",
    "Success raises a notification `Discussion Pinned` / `Discussion Unpinned`. Pinning is offered only in the list, not on the discussion page, and the discussion page shows no marker.",
    "An admin's row name stays `<title> <date> View Pin Delete Discussion`; a USER's row now has the Pin button too."
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], API-DISC-PIN [direct], DEC-DISC-URL [direct], DEC-DISC-PIN-STORE [direct]
Depends on: DISC-API-PIN, DISC-API-LIST (2 hops)
Within: DISC

# DISC-PIN-NOTE [behavior]: The discussions page says that pins are personal

{
  "expectation": "When a signed-in user opens the discussions page, a line above the list tells them that their pins are visible only to them.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx",
      "asserts": [
        "a USER and an ADMIN both see the exact sentence",
        "it is there with rows, with no discussions and with a search without matches"
      ]
    }
  ],
  "constraints": [
    "Decided for the owner: the visible text is exactly `Pins are only visible to you.`, plain small muted text between the search/sort/create controls and the list, not a tooltip or notification. The `Pin`, `Unpin` and `Pinned` texts stay as they are."
  ]
}

Rules: POL-DISC-CODE [inherited]
Implements: DOM-DISC-PIN
Within: DISC

# DISC-PIN-SESSION [behavior]: The next user of a tab never sees the previous user's pins

{
  "expectation": "When one user signs out and another signs in without reloading the page, the list and discussions shown carry the new user's pins, never the previous user's.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx",
      "asserts": [
        "in one running app (one query client): user A pins and loads the list, signs out via `Sign Out`, teammate B signs in through the login route and opens the list within 60 s: no `Pinned`, B's order",
        "the same when B registers into the team instead of logging in",
        "B's own pins are shown right after signing in"
      ]
    }
  ],
  "constraints": [
    "Today the React Query cache survives sign out and sign in, discussion queries stay fresh for 60 s, their keys do not name the user, and the route clientLoader returns cached data. Cached `['discussions']` queries must be removed (`removeQueries`; invalidating would still show the old data first) before the new user sees anything.",
    "Suggested place: the onSuccess of the login and register routes in src/app/routes/auth, before navigating (app layer, so it may import the feature's query options; no discussion query is mounted there). Removing them while a discussions page is still mounted during sign out can trigger a request that gets 401 and a full redirect."
  ]
}

Rules: POL-DISC-CODE [inherited]
Implements: DOM-DISC-PIN
Depends on: DISC-PIN-UI, DISC-API-PIN (2 hops), DISC-API-LIST (3 hops)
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

## API-DISC-PIN [api_contract]: Pin and unpin endpoints act for the caller

{
  "statement": "PUT {API_URL}/discussions/:discussionId/pin pins the discussion for the caller and DELETE on the same URL removes the caller's pin; neither takes a body; both are open to ADMIN and USER. Success is 200 with the discussion (the bare object, as today), `pinned` being true after PUT and false after DELETE. Refusals leave the data unchanged and answer `{ message }`: 401 `Unauthorized` when not signed in; 404 `Discussion not found` when the id is not a discussion of the caller's team. There is no 403 and no limit refusal any more. PUT on a discussion the caller already pinned and DELETE on one they have not pinned succeed and change nothing. Other users' pins are never added or removed. The change is persisted (`persistDb('discussionPin')`).",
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

## DISC-API-PIN [behavior]: Pin API sets and removes the caller's own pin

{
  "expectation": "When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the caller's own pin or refuses exactly as API-DISC-PIN says.",
  "constraints": [
    "The test file replaces today's cases for the limit and the 403.",
    "src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx also relies on the old API: remove its fourth-pin refusal test and set up its USER test with a `discussionPin` record instead of `data: { pinned }`, so the whole suite passes after this API change. The buttons themselves are changed by DISC-PIN-UI."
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

Also contains, not part of this brief: DISC-API-WRITE (Create and edit requests cannot set pins), DISC-EMPTY (A search with no matches offers to clear it), DISC-FRESH (The list is current after create, edit and delete), DISC-LINK-LOGIN (A shared link survives signing in), DISC-LINKS (A shared address opens the same view and paging keeps it), DISC-PIN-DELETE (Deleting a discussion deletes its pins), DISC-PIN-MIGRATE (Stored shared pins become the team admins' own pins), DISC-SEARCH (Search box filters the list after typing pauses), DISC-SORT (Sort select orders the list), DOM-DISC-LIST (Discussion list: matching, ordering and paging)


