# Find and pin discussions

Search, sort, linkable list state and pinning on the Discussions page of `apps/react-vite`.

Choices marked **(owner)** were decided for the owner.

## Scope and conventions

These are hard rules.

- All work is in `apps/react-vite`, and paths here are relative to it. `apps/nextjs-app` and `apps/nextjs-pages` are not changed.
- Follow `AGENTS.md`: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (`components`, `hooks`, `lib`, `types`, `utils`) never import from `features` or `app`.
- There is no real backend. Server behavior lives in the MSW handlers in `src/testing/mocks/handlers`, which also serve the browser and `mock-server.ts`.
- The full test suite, type check and lint pass.
- Existing tests keep passing. One that asserts something this feature changes (for example a table row's accessible name) is updated, not deleted or weakened.
- `e2e/tests/smoke.spec.ts` keeps working. It finds the drawer fields with `getByLabel('Title')` and `getByLabel('Body')` on the discussions page, clicks the buttons `Create Discussion` and `Delete Discussion` and the link `View`, and expects `No Entries Found` when the team has no discussions and no search is active. No new control may make those selectors match more than one element.

## Domain rules

### The discussion list

A team's discussion list is defined by a search term `q`, a sort and a page.

- **Matching:** leading and trailing whitespace is removed from `q`, and an empty result means no search. Otherwise a discussion matches when its title contains `q` as a literal substring (not a pattern), ignoring case. Only the title is searched.
- **Sort:** `newest` (`createdAt` descending), `oldest` (`createdAt` ascending) or `title` (title ascending, ignoring case). `newest` is the default, and any other value means `newest`. **(owner)** The `newest` default replaces the earlier order, which was the mock database insertion order (oldest first).
- **Order:** matching pinned discussions come first, then matching unpinned ones, each group in the chosen sort. **(owner)** The chosen sort, not pin time, applies inside the pinned group.
- **Equal titles:** **(owner)** titles that are equal ignoring case are ordered newest first.
- **Paging:** matching and ordering apply to all of the team's discussions before the list is cut into pages of 10. The page is a positive integer; anything else means 1.

### Pinned discussions

- A discussion is pinned or not. The state is shared by everyone in the team, and a new discussion is unpinned.
- Only an ADMIN of the discussion's team can pin or unpin.
- A team has at most 3 pinned discussions at any time. Deleting a pinned discussion frees its place.
- The API enforces the admin rule and the limit. Hiding a button in the UI is not enforcement.

## API

### `GET {API_URL}/discussions`

Takes optional query parameters `q`, `sort` and `page`, interpreted as above, for the caller's team.

A 200 response has the body `{ data: Discussion[], meta: { page, total, totalPages } }`:

- `total` counts all matching discussions.
- `totalPages` is `ceil(total / 10)`, so 0 when nothing matches.
- `page` is the page asked for.
- A page past the end returns `data: []` with the true `total` and `totalPages`.

### The `pinned` field

Each `Discussion` carries `pinned: boolean` next to its other fields, also in `GET /discussions/:id`. It belongs to the `Discussion` type in `src/types/api.ts` and the `discussion` model in `src/testing/mocks/db.ts`. There `pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned.

### Pin and unpin

**(owner)** Pinning has dedicated endpoints with the status codes below.

`PUT {API_URL}/discussions/:discussionId/pin` pins and `DELETE` on the same URL unpins. Neither takes a body. Success is 200 with the updated discussion, persisted like the other writes (`persistDb`).

Refusals leave the data unchanged and answer `{ message }`:

| Status | When |
| --- | --- |
| 401 | Not signed in |
| 403 | Signed in but not an admin |
| 404 `Discussion not found` | The id is not a discussion of the caller's team |
| 400 `You can pin at most 3 discussions` | The discussion is unpinned and the team already has 3 pinned |

Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team.

The older discussion handlers answer a non-admin with 500; they are left as they are.

### Create and edit cannot set `pinned`

`pinned` sent in `POST /discussions` or `PATCH /discussions/:id` is ignored: a new discussion is unpinned and an edited one keeps its state. Both handlers take only `title` and `body` from the request body. Spreading the whole body into the database would let a client bypass the limit and the pin endpoints.

## List state and data fetching

### The address holds the list state

On `/app/discussions` the search term, sort and page are the query parameters `q`, `sort` (`newest`, `oldest` or `title`) and `page`, with the meanings above.

A copied link must open the same view, so the address is the only source of truth; a second copy in a store or component state would drift from it. The only other list state is the text being typed in the search box.

- Defaults are never written: no `q` when there is no search, no `sort=newest`, no `page=1`.
- The route `clientLoader` (`src/app/routes/app/discussions/discussions.tsx`), the list and the query key all derive `q`, `sort` and `page` from the address through one shared parser in the discussions feature, so the loader prefetches exactly what the list reads.
- Filtering or sorting in the browser was rejected: the API must do it across all pages.

### Caching and freshness

After a discussion is created, edited or deleted, the list next shown (any search, sort or page) reflects it.

- React Query keys for lists stay under the `['discussions', ...]` prefix and include `q`, `sort` and `page`.
- Create, edit, delete, pin and unpin invalidate `getDiscussionsQueryOptions().queryKey`. Called without arguments it must be exactly `['discussions']`, so that every cached page, search and sort is invalidated.
- For edits, refetching only the detail query is not enough: the cached list would keep the old title for up to 60 s, and with title search and sort also the wrong matches and order.
- A created or edited discussion that does not match the active search is not shown; the search is not cleared.

## Discussions page

### Search box

- A text or search input with a visible label exactly `Search discussions`, above the list.
- When the user pauses typing for 300 ms **(owner)**, the address gets `q` and page 1, and the list shows what the API returns. No request is made per keystroke: typing a word without pausing produces one list request, for the whole word.
- The term is trimmed for `q`; a whitespace-only box means no `q`.
- **(owner)** A change of search replaces the history entry, so Back does not step through partial terms.
- The box keeps focus and the typed text while results load, so the list's loading spinner must not unmount it.
- The app's own address updates never overwrite what is being typed, including a trailing space. When the address changes otherwise (Back, a link, opening a shared link, the Discussions nav link), the box shows that `q`.
- A pause still pending when the user leaves the page is dropped: it must not navigate back.
- A search still pending when the sort changes must not undo the sort, and vice versa: the address ends up with both.
- The route `clientLoader` fetches before the address changes (up to 1 s with the mock), and until then `useSearchParams` still returns the old values. Typing and sorting must survive that window, so build each new address from the latest requested one, not only from the committed one.

### Sort select

- A native `<select>` with the accessible name exactly `Sort by`. It shows the sort of the address.
- Options, in this order: `Newest first` (value `newest`, default), `Oldest first` (`oldest`), `Title A–Z` (`title`; the dash is the U+2013 en dash).
- Picking an option puts that sort and page 1 in the address and keeps `q`. Choosing `Newest first` removes `sort`.
- Associate the label with `<label htmlFor>` beside the select. Do not wrap the select in the label, and do not use the form `Select` component in `src/components/ui/form` (it wraps, and needs react-hook-form). A wrapping label would include the option text `Title A–Z`, so the e2e `getByLabel('Title')` would match twice.

### Pagination

Opening or paging with `q`, `sort` and `page` in the address shows exactly that view.

The shared `TablePagination` (`src/components/ui/table/pagination.tsx`) builds links that keep the current `q` and `sort` and omit `page` for page 1. An empty relative link (`to=""`) drops the whole query, which is correct only when nothing else is set. Link targets are otherwise the same as before (`Next` still goes to the last page).

### Page past the end

**(owner)** When a response has `total > 0` but the requested page is past `totalPages` (for example after deleting the only row of the last page), the page replaces its address with the last page instead of showing an empty table. It keeps `q` and `sort`, with no `page` if the last page is 1. This also applies to a hand-typed or outdated link.

### Empty search results

When the response for a non-empty `q` has `meta.total` 0, the page shows `No discussions match "<term>"` and a `Clear search` button in place of the table and its `No Entries Found`.

- `<term>` is the trimmed `q`, between straight double quotes, rendered as plain text.
- The message depends on `meta.total` being 0, not on the current page being empty, and is not shown while results are still loading.
- `Clear search` empties the box and removes `q` and `page` from the address, keeping `sort`. It takes effect at once, without the typing pause, and shows the unfiltered list.
- A team with no discussions and no search still gets `No Entries Found`.

### Pinning in the list

- Columns: Title, Created At, View, Pin/Unpin, Delete. For an admin, a row's accessible name is therefore `<title> <date> View Pin Delete Discussion`.
- Every user sees that a row is pinned: its title cell holds the title and a separate element whose text is exactly `Pinned`. Unpinned rows have no such element.
- The button's text and accessible name are exactly `Pin` or `Unpin`. Only admins get it (`Authorization allowedRoles={[ROLES.ADMIN]}`, as `DeleteDiscussion` does). It shows a loading state while its request runs.
- Clicking it calls the API, and the list reloads with the new state and order. The mutation hook lives in `src/features/discussions/api`.
- **(owner)** Success raises a notification `Discussion Pinned` or `Discussion Unpinned`, like the other discussion mutations.
- A refused pin shows the API's message to the admin and the row stays unpinned. The API client interceptor already raises an error notification with that message, so add no second one.
- **(owner)** The button stays enabled with 3 pinned, so that the refusal can explain why.
- **(owner)** Pinning is offered only in the list, not on the discussion page.

### Shared links and signing in

**(owner)** Part of "a copied link opens the same view": when a signed-out user opens a discussions link with query parameters, the login page's `redirectTo` holds path and query, so signing in lands on the same view.

Both redirects to login must keep the query: `ProtectedRoute` in `src/lib/auth.tsx`, and the 401 branch of the response interceptor in `src/lib/api-client.ts` (which the route loader hits first). `login.tsx` navigates to `redirectTo` unchanged.

## Test coverage

Tests for each behavior are written together with it. They may extend `src/testing/test-utils.tsx` (for example so that `renderApp` also returns the memory router, to assert the address). Set explicit `createdAt`, `teamId` and `authorId` on test discussions so that ordering is deterministic.

The cases below are those to cover, on top of using the rules above as expectations. Handler tests are in `src/testing/mocks/handlers/__tests__`, page tests in `src/app/routes/app/discussions/__tests__`.

### List API (`discussions-list.test.ts`)

- With more than 10 discussions, a mixed-case term matches the middle of a title, and a match that would be on page 2 unfiltered is returned on page 1.
- A term like `.*` matches only literally; a term found only in a body does not match; surrounding spaces in `q` are ignored.
- The newest (no sort, and an unknown sort), oldest and title (with mixed-case titles) orders; equal titles; two pinned discussions among themselves.
- A pinned discussion that is last in the sort comes first on page 1, and is absent when it does not match.
- `total` and `totalPages` count matches; a page past the end; another team's discussions never appear.

### Pin API (`discussions-pin.test.ts`)

- An admin pins and unpins, and `GET` reflects it.
- A fourth pin is refused and the discussion stays unpinned; re-pinning with 3 pinned succeeds; after unpinning or deleting one, a new pin succeeds; another team's pins do not count.
- A USER is refused for both methods; another team's discussion; signed out.

### Create and edit (`discussions-write.test.ts`)

As an admin with 3 pinned: `POST` with `pinned: true`, `PATCH` with `pinned: true` on an unpinned discussion, and `PATCH` of the title on a pinned one.

### Search (`discussions-search.test.tsx`)

- With a request listener on the MSW server, typing a whole word yields exactly one `GET /discussions` carrying `q`, with the full word.
- Only matching rows show, including one that was on page 2; starting on `?page=2`, the search drops `page`.
- The input keeps focus and its value; a whitespace-only term; typing replaces the history entry.
- Typing then changing the sort within 300 ms, also on a test router that has the route `clientLoader` attached. On that router, a trailing space typed while loading stays.
- Leaving the page within 300 ms; an address changed from outside updates the box.

### Sort (`discussions-sort.test.tsx`)

- From `?page=2&q=<term>`, choosing `Oldest first` gives that row order and an address with `q` and `sort=oldest` without `page`.
- Choosing `Title A–Z`, then `Newest first`.
- `label[for]` points at the select and the label does not contain it.

### Links and paging (`discussions-links.test.tsx`)

- With more than 20 matching discussions, open `?q=..&sort=title&page=2` and check box, select and rows.
- Check the links to pages 3 and 1, follow the page 1 link, and check that with defaults it has no query.
- Calling the route `clientLoader` with that URL requests the same `q`, `sort` and `page`.

### Empty results (`discussions-empty.test.tsx`)

- Open `?q=zzz&sort=title` with existing discussions and check the exact message.
- Click `Clear search`: rows return, the box is empty, the address is `?sort=title`.
- With no discussions and no `q`, there is no `Clear search` button.

### Freshness (`discussions-fresh.test.tsx`)

- With one shared `queryClient` or running app: load the list, edit a title through the update flow or `useUpdateDiscussion`, and show the list again within 60 s with the new title.
- Delete the only discussion on page 2 of a search: page 1 rows and no `page` parameter.
- Create while sorted by title: it appears in place.

### Pinning in the list (`discussions-pin.test.tsx`)

- As admin, `Pin` on the oldest row moves it first and shows `Pinned` and `Unpin`; `Unpin` restores.
- With 3 pinned, `Pin` on a fourth shows the limit message exactly once and no `Pinned` in that row.
- A USER sees `Pinned` but no `Pin` or `Unpin` button.

### Sign-in redirect (`src/lib/__tests__/redirect-to.test.tsx`)

- Render `ProtectedRoute` signed out at `/app/discussions?q=a&page=2`: `redirectTo` decodes to that.
- Make the API client receive a 401 with `window.location` stubbed to that path and query: the assigned `href` holds the same.
