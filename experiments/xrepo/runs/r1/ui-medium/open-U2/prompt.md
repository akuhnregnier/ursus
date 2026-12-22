You are a developer on the repository in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the `ursus context` output for this unit's nodes; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units of the same project may already be committed.

Rules:
- Implement what the spec says, with tests. Follow the repository's own conventions.
- Whenever the spec leaves you without something you need, contradicts itself or the code, write it down when it happens in `/work/handoff/worklog.md`: which node, what was missing or wrong, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), and what you did. Then make the most sensible choice and go on. Log it there too when a tool, its docs or the format gets in your way: what you tried, what happened, what you wanted instead, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.

Workstation: Node 22 and yarn; dependencies of `apps/react-vite` are installed. `yarn vitest run`, `yarn check-types` and `yarn lint` work there. Playwright with Chromium is preinstalled globally (/opt/pw-browsers/chromium; do not download browsers).

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U2: Discussions page: search, sorting and shareable links):

# DISC-SEARCH [behavior]: Search box filters the list after typing pauses

{
  "expectation": "When the user types in the search box above the list and pauses for 300 ms, the address gets q and page 1, and the list shows the discussions the API returns for it.",
  "verification": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-search.test.tsx  (assert with a request listener on the msw server: typing a whole word yields exactly one GET /discussions carrying q, with the full word; only matching rows show, including one that was on page 2; starting on ?page=2 the search drops page; the input keeps focus and its value; a whitespace-only term gives no q; typing replaces the history entry; typing then changing the sort within 300 ms ends with both in the address, also on a test router that has the route clientLoader attached; on that router a trailing space typed while loading stays; leaving the page within 300 ms is not undone; an address changed from outside updates the box)",
  "constraints": [
    "A text or search input with a visible label exactly `Search discussions`.",
    "No request is made per keystroke: typing a word without pausing produces one list request, for the whole word. Decided for the owner: the pause is 300 ms.",
    "The term is trimmed for q; a whitespace-only box means no q.",
    "Decided for the owner: a change of search replaces the history entry, so Back does not step through partial terms.",
    "The box keeps focus and the typed text while results load (the list's loading spinner must not unmount it). The app's own address updates never overwrite what is being typed, including a trailing space. When the address changes otherwise (Back, a link, opening a shared link, the Discussions nav link) the box shows that q.",
    "A pause still pending when the user leaves the page is dropped: it must not navigate back.",
    "A search still pending when the sort changes must not undo the sort, and vice versa: the address ends up with both.",
    "In the app the route clientLoader fetches before the address changes (up to 1 s with the mock), and until then `useSearchParams` still returns the old values. Typing and sorting must survive that window: build each new address from the latest requested one, not only from the committed one."
  ]
}

## Effective constraints (12)
- own: A text or search input with a visible label exactly `Search discussions`.
- own: No request is made per keystroke: typing a word without pausing produces one list request, for the whole word. Decided for the owner: the pause is 300 ms.
- own: The term is trimmed for q; a whitespace-only box means no q.
- own: Decided for the owner: a change of search replaces the history entry, so Back does not step through partial terms.
- own: The box keeps focus and the typed text while results load (the list's loading spinner must not unmount it). The app's own address updates never overwrite what is being typed, including a trailing space. When the address changes otherwise (Back, a link, opening a shared link, the Discussions nav link) the box shows that q.
- own: A pause still pending when the user leaves the page is dropped: it must not navigate back.
- own: A search still pending when the sort changes must not undo the sort, and vice versa: the address ends up with both.
- own: In the app the route clientLoader fetches before the address changes (up to 1 s with the mock), and until then `useSearchParams` still returns the old values. Typing and sorting must survive that window: build each new address from the latest requested one, not only from the committed one.
- POL-DISC-CODE (Codebase conventions for the discussions work) [inherited]: All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.
- DOM-DISC-LIST (Discussion list: matching, ordering and paging) [direct]: A team's discussion list is defined by a search term q, a sort and a page. Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring case. Only the title is searched. Sort is one of `newest` (createdAt descending, the default), `oldest` (createdAt ascending) or `title` (title ascending, ignoring case). Any other value means `newest`. Order: matching pinned discussions first, then matching unpinned ones, each group in the chosen sort. Matching and ordering apply to all of the team's discussions before the list is cut into pages of 10. Page is a positive integer; anything else means 1. Decided for the owner: inside the pinned group the chosen sort applies too (not pin time). Decided for the owner: discussions with equal titles (ignoring case) are ordered newest first. Decided for the owner: `newest` as default replaces today's order, which is the mock database insertion order (oldest first).
- API-DISC-LIST (GET /discussions with search, sort and page) [direct]: GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).
- DEC-DISC-URL (The address holds the list state) [direct]: On /app/discussions the search term, sort and page are the query parameters `q`, `sort` (`newest`|`oldest`|`title`) and `page`, read with the meaning in DOM-DISC-LIST. Defaults are never written: no `q` when there is no search, no `sort=newest`, no `page=1`. The only other list state is the text being typed in the search box. The route clientLoader, the list and the query key all derive q, sort and page from the address through one shared parser in the discussions feature, so the loader prefetches exactly what the list reads. React Query keys for lists stay under the `['discussions', ...]` prefix and include q, sort and page. Create and delete invalidate `getDiscussionsQueryOptions().queryKey`; called without arguments it must still be exactly `['discussions']`, so that every cached page, search and sort is invalidated. Rejected: filtering or sorting in the browser (the API must do it across all pages).

## Contained in (1)
- DISC (Find and pin discussions) [1 hop(s)]

## Depends on, transitive (1)
- DISC-API-LIST (List API searches, sorts and pages the team's discussions) [1 hop(s)]: When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.


---

# DISC-EMPTY [behavior]: A search with no matches offers to clear it

{
  "expectation": "When the list response for a non-empty q has total 0, the page shows `No discussions match \"<term>\"` and a `Clear search` button, and clicking it shows the unfiltered list.",
  "verification": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (open ?q=zzz&sort=title with existing discussions: exact message text; click Clear search: rows return, the box is empty, the address is ?sort=title; with no discussions and no q: No Entries Found and no Clear search button)",
  "constraints": [
    "<term> is the trimmed q, between straight double quotes, rendered as plain text. This replaces the table and its `No Entries Found`, which stays for a team with no discussions and no search.",
    "Clear search empties the box and removes q and page from the address; sort is kept. It takes effect at once, without the typing pause.",
    "The message depends on meta.total being 0, not on the current page being empty, and is not shown while results are still loading."
  ]
}

## Effective constraints (7)
- own: <term> is the trimmed q, between straight double quotes, rendered as plain text. This replaces the table and its `No Entries Found`, which stays for a team with no discussions and no search.
- own: Clear search empties the box and removes q and page from the address; sort is kept. It takes effect at once, without the typing pause.
- own: The message depends on meta.total being 0, not on the current page being empty, and is not shown while results are still loading.
- POL-DISC-CODE (Codebase conventions for the discussions work) [inherited]: All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.
- DOM-DISC-LIST (Discussion list: matching, ordering and paging) [direct]: A team's discussion list is defined by a search term q, a sort and a page. Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring case. Only the title is searched. Sort is one of `newest` (createdAt descending, the default), `oldest` (createdAt ascending) or `title` (title ascending, ignoring case). Any other value means `newest`. Order: matching pinned discussions first, then matching unpinned ones, each group in the chosen sort. Matching and ordering apply to all of the team's discussions before the list is cut into pages of 10. Page is a positive integer; anything else means 1. Decided for the owner: inside the pinned group the chosen sort applies too (not pin time). Decided for the owner: discussions with equal titles (ignoring case) are ordered newest first. Decided for the owner: `newest` as default replaces today's order, which is the mock database insertion order (oldest first).
- API-DISC-LIST (GET /discussions with search, sort and page) [direct]: GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).
- DEC-DISC-URL (The address holds the list state) [direct]: On /app/discussions the search term, sort and page are the query parameters `q`, `sort` (`newest`|`oldest`|`title`) and `page`, read with the meaning in DOM-DISC-LIST. Defaults are never written: no `q` when there is no search, no `sort=newest`, no `page=1`. The only other list state is the text being typed in the search box. The route clientLoader, the list and the query key all derive q, sort and page from the address through one shared parser in the discussions feature, so the loader prefetches exactly what the list reads. React Query keys for lists stay under the `['discussions', ...]` prefix and include q, sort and page. Create and delete invalidate `getDiscussionsQueryOptions().queryKey`; called without arguments it must still be exactly `['discussions']`, so that every cached page, search and sort is invalidated. Rejected: filtering or sorting in the browser (the API must do it across all pages).

## Contained in (1)
- DISC (Find and pin discussions) [1 hop(s)]

## Depends on, transitive (2)
- DISC-SEARCH (Search box filters the list after typing pauses) [1 hop(s)]: When the user types in the search box above the list and pauses for 300 ms, the address gets q and page 1, and the list shows the discussions the API returns for it.
- DISC-API-LIST (List API searches, sorts and pages the team's discussions) [2 hop(s)]: When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.


---

# DISC-SORT [behavior]: Sort select orders the list

{
  "expectation": "When the user picks an option in the `Sort by` select, the address gets that sort and page 1, and the list shows the API's order for it.",
  "verification": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (from ?page=2&q=<term>: choose Oldest first and assert row order, the address has q and sort=oldest without page; choose Title A–Z; choose Newest first and assert sort is gone; assert label[for] points at the select and the label does not contain it)",
  "constraints": [
    "A native <select> whose accessible name is exactly `Sort by`, with options in this order: `Newest first` (value newest, default), `Oldest first` (oldest), `Title A–Z` (title; the dash is U+2013 en dash). It shows the sort of the address.",
    "Associate the label with `<label htmlFor>` beside the select; do not wrap the select in the label and do not use the form `Select` component in src/components/ui/form (it wraps, and needs react-hook-form). A wrapping label would include the option text `Title A–Z`, so the e2e getByLabel('Title') would match twice.",
    "Changing sort keeps q; choosing `Newest first` removes `sort`."
  ]
}

## Effective constraints (7)
- own: A native <select> whose accessible name is exactly `Sort by`, with options in this order: `Newest first` (value newest, default), `Oldest first` (oldest), `Title A–Z` (title; the dash is U+2013 en dash). It shows the sort of the address.
- own: Associate the label with `<label htmlFor>` beside the select; do not wrap the select in the label and do not use the form `Select` component in src/components/ui/form (it wraps, and needs react-hook-form). A wrapping label would include the option text `Title A–Z`, so the e2e getByLabel('Title') would match twice.
- own: Changing sort keeps q; choosing `Newest first` removes `sort`.
- POL-DISC-CODE (Codebase conventions for the discussions work) [inherited]: All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.
- DOM-DISC-LIST (Discussion list: matching, ordering and paging) [direct]: A team's discussion list is defined by a search term q, a sort and a page. Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring case. Only the title is searched. Sort is one of `newest` (createdAt descending, the default), `oldest` (createdAt ascending) or `title` (title ascending, ignoring case). Any other value means `newest`. Order: matching pinned discussions first, then matching unpinned ones, each group in the chosen sort. Matching and ordering apply to all of the team's discussions before the list is cut into pages of 10. Page is a positive integer; anything else means 1. Decided for the owner: inside the pinned group the chosen sort applies too (not pin time). Decided for the owner: discussions with equal titles (ignoring case) are ordered newest first. Decided for the owner: `newest` as default replaces today's order, which is the mock database insertion order (oldest first).
- API-DISC-LIST (GET /discussions with search, sort and page) [direct]: GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).
- DEC-DISC-URL (The address holds the list state) [direct]: On /app/discussions the search term, sort and page are the query parameters `q`, `sort` (`newest`|`oldest`|`title`) and `page`, read with the meaning in DOM-DISC-LIST. Defaults are never written: no `q` when there is no search, no `sort=newest`, no `page=1`. The only other list state is the text being typed in the search box. The route clientLoader, the list and the query key all derive q, sort and page from the address through one shared parser in the discussions feature, so the loader prefetches exactly what the list reads. React Query keys for lists stay under the `['discussions', ...]` prefix and include q, sort and page. Create and delete invalidate `getDiscussionsQueryOptions().queryKey`; called without arguments it must still be exactly `['discussions']`, so that every cached page, search and sort is invalidated. Rejected: filtering or sorting in the browser (the API must do it across all pages).

## Contained in (1)
- DISC (Find and pin discussions) [1 hop(s)]

## Depends on, transitive (1)
- DISC-API-LIST (List API searches, sorts and pages the team's discussions) [1 hop(s)]: When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.


---

# DISC-LINKS [behavior]: A shared address opens the same view and paging keeps it

{
  "expectation": "When the discussions page is opened or paged with q, sort and page in the address, it shows exactly that view, and every pagination link keeps q and sort.",
  "verification": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-links.test.tsx  (more than 20 matching discussions: open ?q=..&sort=title&page=2 and assert box, select and rows; the link to page 3 has q, sort and page=3; the link to page 1 has q and sort and no page; following it shows page 1; with defaults the page 1 link has no query; calling the route clientLoader with that URL requests the same q, sort and page)",
  "constraints": [
    "Today TablePagination (src/components/ui/table/pagination.tsx, shared) builds `?page=N` and drops other parameters. Its links must keep the current q and sort and omit `page` for page 1 (an empty relative link `to=\"\"` drops the whole query, which is correct only when nothing else is set). Its targets are otherwise unchanged (`Next` still goes to the last page).",
    "The route clientLoader in src/app/routes/app/discussions/discussions.tsx prefetches with the same q, sort and page (DEC-DISC-URL)."
  ]
}

## Effective constraints (6)
- own: Today TablePagination (src/components/ui/table/pagination.tsx, shared) builds `?page=N` and drops other parameters. Its links must keep the current q and sort and omit `page` for page 1 (an empty relative link `to=""` drops the whole query, which is correct only when nothing else is set). Its targets are otherwise unchanged (`Next` still goes to the last page).
- own: The route clientLoader in src/app/routes/app/discussions/discussions.tsx prefetches with the same q, sort and page (DEC-DISC-URL).
- POL-DISC-CODE (Codebase conventions for the discussions work) [inherited]: All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.
- DOM-DISC-LIST (Discussion list: matching, ordering and paging) [direct]: A team's discussion list is defined by a search term q, a sort and a page. Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring case. Only the title is searched. Sort is one of `newest` (createdAt descending, the default), `oldest` (createdAt ascending) or `title` (title ascending, ignoring case). Any other value means `newest`. Order: matching pinned discussions first, then matching unpinned ones, each group in the chosen sort. Matching and ordering apply to all of the team's discussions before the list is cut into pages of 10. Page is a positive integer; anything else means 1. Decided for the owner: inside the pinned group the chosen sort applies too (not pin time). Decided for the owner: discussions with equal titles (ignoring case) are ordered newest first. Decided for the owner: `newest` as default replaces today's order, which is the mock database insertion order (oldest first).
- API-DISC-LIST (GET /discussions with search, sort and page) [direct]: GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).
- DEC-DISC-URL (The address holds the list state) [direct]: On /app/discussions the search term, sort and page are the query parameters `q`, `sort` (`newest`|`oldest`|`title`) and `page`, read with the meaning in DOM-DISC-LIST. Defaults are never written: no `q` when there is no search, no `sort=newest`, no `page=1`. The only other list state is the text being typed in the search box. The route clientLoader, the list and the query key all derive q, sort and page from the address through one shared parser in the discussions feature, so the loader prefetches exactly what the list reads. React Query keys for lists stay under the `['discussions', ...]` prefix and include q, sort and page. Create and delete invalidate `getDiscussionsQueryOptions().queryKey`; called without arguments it must still be exactly `['discussions']`, so that every cached page, search and sort is invalidated. Rejected: filtering or sorting in the browser (the API must do it across all pages).

## Contained in (1)
- DISC (Find and pin discussions) [1 hop(s)]

## Depends on, transitive (3)
- DISC-SEARCH (Search box filters the list after typing pauses) [1 hop(s)]: When the user types in the search box above the list and pauses for 300 ms, the address gets q and page 1, and the list shows the discussions the API returns for it.
- DISC-SORT (Sort select orders the list) [1 hop(s)]: When the user picks an option in the `Sort by` select, the address gets that sort and page 1, and the list shows the API's order for it.
- DISC-API-LIST (List API searches, sorts and pages the team's discussions) [2 hop(s)]: When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.


---

# DISC-LINK-LOGIN [behavior]: A shared link survives signing in

{
  "expectation": "When a signed-out user opens a discussions link with query parameters, the redirectTo of the login page holds path and query, so signing in lands on the same view.",
  "verification": "cd apps/react-vite && yarn vitest run src/lib/__tests__/redirect-to.test.tsx  (render ProtectedRoute signed out at /app/discussions?q=a&page=2 and assert redirectTo decodes to that; make the api client receive a 401 with window.location stubbed to that path and query and assert the same for the assigned href)",
  "constraints": [
    "Both redirects drop the query today and both must keep it: `ProtectedRoute` in src/lib/auth.tsx (location.pathname) and the 401 branch of the response interceptor in src/lib/api-client.ts (window.location.pathname; the route loader hits it first). login.tsx already navigates to redirectTo unchanged.",
    "Decided for the owner: this is part of \"a copied link opens the same view\"."
  ]
}

## Effective constraints (3)
- own: Both redirects drop the query today and both must keep it: `ProtectedRoute` in src/lib/auth.tsx (location.pathname) and the 401 branch of the response interceptor in src/lib/api-client.ts (window.location.pathname; the route loader hits it first). login.tsx already navigates to redirectTo unchanged.
- own: Decided for the owner: this is part of "a copied link opens the same view".
- POL-DISC-CODE (Codebase conventions for the discussions work) [inherited]: All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.

## Contained in (1)
- DISC (Find and pin discussions) [1 hop(s)]

## Depends on, transitive (0)

