# ui-medium / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-medium; cat request.md requirements.json; ls accept; X=$XWORK; ls $X/runs/r1/ui-medium $X/runs/r1/ui-medium/*/ ; cat $X/runs/r1/ui-medium/checks.json | head -c 5000; cat $X/runs/r1/ui-medium/mechanical.json | head -c 3000
````
<details><summary>result, 11498 chars</summary>

````
# Find and pin discussions

Teams with many discussions can't find anything on the Discussions page (`apps/react-vite`). There is no real backend in this repository, so the mocked API has to learn the same things.

**Search.** A search box labelled "Search discussions" above the list. It matches any part of the title, ignoring upper and lower case. The API does the filtering, across all pages, not the browser. While someone is typing we don't want a request per keystroke. When nothing matches, the page says `No discussions match "<term>"` and offers a "Clear search" button.

**Sorting.** A select labelled "Sort by" with "Newest first" (the default), "Oldest first" and "Title A–Z" (ignoring case).

**Links.** Search term, sorting and page are all part of the address (`q`, `sort`, `page`), so a copied link opens the same view. Changing the search or the sorting goes back to page 1; moving between pages keeps both. Defaults are left out of the address.

**Pinning.** Admins can pin a discussion from the list, with a "Pin" button that turns into "Unpin". Pinned discussions come first whatever the sorting, across pages, but still only when they match the search. Everyone sees that a discussion is pinned (the word "Pinned" in its row); people who aren't admins get no button. A team can have at most three pinned discussions. The API enforces both rules, and a refused fourth pin tells the admin why: "You can pin at most 3 discussions".

Creating, editing and deleting discussions keep working as today, and the list is up to date after each of them.
{
  "R1": "Search box 'Search discussions', case-insensitive substring of title, filtered by the (mock) API across pages",
  "R2": "Typing is debounced",
  "R3": "Empty result: No discussions match \"term\" and 'Clear search' button",
  "R4": "Select 'Sort by' with three options; newest first default; title ignoring case",
  "R5": "q, sort, page in the address; opening such an address shows that view",
  "R6": "Changing search or sort resets to page 1; paging keeps q and sort; defaults omitted",
  "R7": "Admin Pin/Unpin button in the list; non-admin none; 'Pinned' visible to all",
  "R8": "Pinned first whatever the sorting, across pages, only when matching",
  "R9": "At most three pinned per team, enforced by API, message shown",
  "R10": "API refuses pin by non-admin",
  "R11": "Create/edit/delete keep working and refresh the list, also with q/sort active",
  "V1": "VAGUE: order among the pinned ones; history entries (pu
... [8998 more characters]
````
</details>

**2. Bash** 
````
X=$XWORK; cd $X/ws/r1/ui-medium; ls author author/specgraph author/specgraph/nodes; for f in author/specgraph/nodes/*; do echo "=== $f"; cat $f; done
````
<details><summary>result (error), 747 chars</summary>

````
Exit code 1
author:
AGENTS.md
LICENSE
README.md
apps
docs
package.json
specgraph

author/specgraph:
graph.json
nodes

author/specgraph/nodes:
api_contracts
behaviors
decisions
domains
features
policies
=== author/specgraph/nodes/api_contracts
cat: author/specgraph/nodes/api_contracts: Is a directory
=== author/specgraph/nodes/behaviors
cat: author/specgraph/nodes/behaviors: Is a directory
=== author/specgraph/nodes/decisions
cat: author/specgraph/nodes/decisions: Is a directory
=== author/specgraph/nodes/domains
cat: author/specgraph/nodes/domains: Is a directory
=== author/specgraph/nodes/features
cat: author/specgraph/nodes/features: Is a directory
=== author/specgraph/nodes/policies
cat: author/specgraph/nodes/policies: Is a directory
````
</details>

**3. Bash** 
````
X=$XWORK/runs/r1/ui-medium; cat $X/author/worklog.md; cat $X/author/ursus-calls.jsonl | cut -c1-250; wc -c $X/*/transcript.md
````
<details><summary>result, 21809 chars</summary>

````
# Work log

- **No way to start a graph** (minor). Tried: looked for `ursus init` to introduce `specgraph/`. Got "unrecognized subcommand 'init'"; the author skill does not say how to create a first graph. Wanted: an `init` command or one line in the skill. Did: hand-wrote `specgraph/graph.json` from the docs' description.
- **`ursus context` drops a constraining node's `constraints[]`** (major). Tried: put detailed rules in `constraints[]` of the domain, policy and decision nodes that `constrains` the behaviors, then read `ursus context DISC-PIN-UI` (text and `--json`). Got only each constrainer's `statement`; its `constraints[]` were missing without any notice, although docs/constraints.md says the constraint is borne by the node's "`statement`, `constraints[]`, and so on". Wanted: both printed. Did: folded those strings into the statements (long paragraphs, less readable).
- **`ursus new` cannot set `constraints`** (minor). Tried: creating nodes with their constraints in one command. No `--constraint` flag. Did: patched the node JSON with a script after `new`, then `ursus fmt`.
- **`ursus context` prints own constraints twice** (minor). The node's JSON body contains `constraints[]` and the "Effective constraints" list repeats each as `own:`. Wanted: once, to keep briefs short. Did nothing.
- **Commit signing fails** (minor, environment not ursus). `git commit` stopped with "cannot exec '/tmp/code-sign'". Did: committed with `--no-gpg-sign` (the existing commit is unsigned too); git config unchanged.
{"argv": ["new", "--help"], "exit": 0, "ms": 3, "stdout_bytes": 815, "stdout_head": "Create a node (validated against the schema before writing) and index it\n\nUsage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>\n\nArguments:\n  <TY>  Node type, e.
{"argv": ["--help"], "exit": 0, "ms": 1, "stdout_bytes": 1480, "stdout_head": "Validate, inspect and edit a spec graph (graph.json + nodes/)\n\nUsage: ursus [OPTIONS] <COMMAND>\n\nCommands:\n  check     JSON Schemas + integrity checks. Exit 0 ok, 1 f
{"argv": ["context", "--help"], "exit": 0, "ms": 1, "stdout_bytes": 334, "stdout_head": "What an agent needs to implement a node: effective constraints, contains-ancestors, transitive dependencies\n\nUsage: ursus context [OPTIONS] <ID>\n\nArguments:\
{"argv": ["new", "--help"], "exit": 0, "ms": 1, "stdout_bytes": 815, "stdout_head": "Create a node (validated against the schema before writing) and index it\n\nUsage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>\n\nAr
... [19309 more characters]
````
</details>

**4. Bash** 
````
X=$XWORK/ws/r1/ui-medium; cd $X/author/specgraph/nodes; for f in */*.json; do echo "=== $f"; python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1]))
d.pop('\$schema',None)
print(json.dumps(d,indent=0,ensure_ascii=False))" $f; done
````
<details><summary>result, 21952 chars</summary>

````
=== api_contracts/API-DISC-LIST.json
{
"id": "API-DISC-LIST",
"type": "api_contract",
"title": "GET /discussions with search, sort and page",
"statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).",
"verification": [
"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
],
"links": {
"constrains": [
"DISC-API-LIST",
"DISC-SEARCH",
"DISC-EMPTY",
"DISC-SORT",
"DISC-LINKS",
"DISC-FRESH",
"DISC-PIN-UI",
"DISC-API-PIN",
"DISC-API-WRITE"
],
"implements": [
"DOM-DISC-LIST"
]
}
}
=== api_contracts/API-DISC-PIN.json
{
"id": "API-DISC-PIN",
"type": "api_contract",
"title": "Pin and unpin endpoints",
"statement": "PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.",
"verification": [
"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
],
"links": {
"constrains": [
"DISC-API-PIN",
"DISC-PIN-UI"
],
"implements": [
"DOM-DISC-PIN"
]
}
}
=== behaviors/DISC-API-LIST.json
{
"id": "DISC-API-LIST",
"type": "behavior",
"title": "List API searches, sorts and pages the team's discussions",
"expe
... [19452 more characters]
````
</details>

**5. Bash** 
````
X=$XWORK/runs/r1/ui-medium; for f in $X/{sealed,open}-U*/worklog.md; do echo "=== ${f#$X/}"; cat $f; done; for u in open-U1 open-U2 open-U3; do echo "== $u"; python3 -I -c "
import json,sys
for l in open(sys.argv[1]):
    d=json.loads(l); print(' '.join(d['argv'])[:160], d['exit'], d['stdout_bytes'])" $X/$u/ursus-calls.jsonl; done
````
<details><summary>result, 7352 chars</summary>

````
=== sealed-U1/worklog.md
# U1 worklog

- DISC-API-PIN / API-DISC-PIN: "200 with the updated discussion" does not say the shape (bare or `{ data }`, with or without `author`). Source: code (POST and PATCH return the bare stored record). Did the same: bare record with `authorId`, no `author`.
- DISC-API-PIN / API-DISC-PIN: no message text given for 401 and 403. Source: code (`requireAuth` and `requireAdmin` use `Unauthorized`). Used `Unauthorized` for both.
=== sealed-U2/worklog.md
# Worklog U2

- DISC-SORT: "shows the sort of the address" conflicts with DISC-SEARCH's loader window (address still old for up to 1 s, so a controlled select would jump back). Source: own assumption. The select shows the latest requested sort.
- DISC-SORT: push or replace for a sort change is not specified. Source: own assumption. Push; only search changes and Clear search replace.
- DISC-SEARCH: "search replaces the history entry" does not cover a search that fires while a sort or link navigation (a push) is still loading; replacing then would drop that push. Source: own assumption. That search pushes instead, so Back returns to the view before the sort.
- DISC-SEARCH: a pending pause is only specified for leaving the page, not for another address change on the same page (Back, nav link, pagination). Source: own assumption ("the box shows that q"). The pending search is dropped.
- DISC-LINKS: the shared TablePagination cannot use the feature's parser, so hand-typed defaults (`sort=newest`) would be copied into links, against DEC-DISC-URL. Source: code. Added an optional `searchParams` prop that the list fills with normalised values; without it the current address is used.
- POL-DISC-CODE (tests): not mentioned that the in-memory mock database is not reset between tests of one file (`resetDb` only clears localStorage). Source: code. Each test uses its own team.
=== sealed-U3/worklog.md
# Worklog U3

- DISC-PIN-UI: "accessible name is exactly `Pin`/`Unpin`" clashes with "shows a loading state": the repo's `Button isLoading` adds a screen-reader text `Loading` to the name. Source: code (`components/ui/spinner`). Set `aria-label` on the button so the name stays exact; its text content still includes the hidden `Loading` while the request runs.
- DISC-PIN-UI: no header text given for the new Pin/Unpin column ("Pin/Unpin" in the column list could be a header or a description). Source: code (View and Delete columns have empty headers). Left it empty.
- DISC-FRESH: not said whether the 
... [4852 more characters]
````
</details>

**6. Bash** 
````
X=$XWORK/runs/r1/ui-medium; for d in sk-review sk-coherence sk-audit; do echo "=== $d"; python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1])); print(d.get('result',d) if isinstance(d,dict) else d)" $X/$d/result.json; echo "--- worklog"; cat $X/$d/worklog.md; done
````
<details><summary>result, 16379 chars</summary>

````
=== sk-review
{'outcome': 'success', 'is_error': False, 'turns': 12, 'tool_calls': 11, 'minutes': 2.9, 'cost_usd': 0.47, 'final': '**Verdict: `findings`** (6 blocking)\n\n`ursus check --strict` reports 0 errors and 0 warnings. `ursus lint` reports 0 findings and one connected component. The app\'s current tests (21), type check and lint pass. This is spec only, so none of the named new tests exist and I couldn\'t run any mutation or before/after checks on them.\n\n## Blocking\n\n| Node | Problem and evidence | Proposed fix |\n|---|---|---|\n| `DISC-FRESH` / `DISC-LINKS` | `DISC-FRESH` hides a second behavior in its constraints: a page past the end redirects to the last page, including for hand-typed links. That contradicts `DISC-LINKS` ("opened with q, sort and page… shows exactly that view"). `DISC-FRESH` only tests the after-delete case. | Make the redirect its own behavior, with a hand-typed-link test. Add the exception to the `DISC-LINKS` expectation. |\n| `POL-DISC-CODE` | It says `e2e/tests/smoke.spec.ts` keeps working, but its verification is vitest, type check and lint. `vite.config.ts` excludes `**/e2e/**`, so a broken smoke test still passes. | Add a command that runs the smoke e2e test, including how to start the app it needs. |\n| `DISC-SEARCH` | Nothing pins the 300 ms pause. "Typing a whole word yields one request" also passes with a much shorter pause: in a temporary probe, 20 ms and 300 ms each sent exactly one call. | With controlled timers, assert no request just before 300 ms and one request after. |\n| `DISC-API-LIST` | `DOM-DISC-LIST` says any page that isn\'t a positive integer means 1. The listed assertions never send an invalid page. | Assert that `page=0`, `-1`, `abc` and `1.5` return page 1. |\n| `DISC-PIN-UI` | The `Discussion Pinned` / `Discussion Unpinned` notifications are required but not asserted, so leaving them out passes. | Assert both notifications. |\n| `DISC-API-PIN` | `API-DISC-PIN` requires saving with `persistDb`, but `persistDb` does nothing under test (`src/testing/mocks/db.ts`). A pin lost on reload would pass. Unpinning an unpinned discussion is also required but not asserted. | Spy on `persistDb` for both PUT and DELETE, and add the unpin-when-unpinned case. |\n\n## Nits\n\n- **`DISC-SEARCH`:** its test changes the sort, which needs the select from `DISC-SORT`, but it doesn\'t depend on that node. Move the combined typing-and-sorting assertions to `DISC-LINKS`.\n- **`DISC-API-WRITE`:** it needs the `pinned` fie
... [13879 more characters]
````
</details>

**7. Bash** 
````
export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py
for t in sealed open; do echo "=== $t"; python3 $R r1 in ui-medium $t 'git status --short; git log --oneline | head -8; cd apps/react-vite; for f in discussions-list.test discussions-pin.test.ts discussions-write discussions-empty discussions-fresh redirect-to discussions-links discussions-pin.test.tsx discussions-search discussions-sort; do echo "--- $f"; yarn -s vitest run $f 2>&1 | grep -E "Test Files|Tests |✓|✗|×|No test files|FAIL" | head -30; done'; done
````
<details><summary>result, 8993 chars</summary>

````
=== sealed
c7d89be feat(react-vite): pin discussions from the list and keep it up to date
081bd11 feat(react-vite): search, sort and shareable links on the discussions page
7a3ebdb feat(react-vite): search, sort, page and pin discussions in the mock API
b0b474e Initial commit
--- discussions-list.test
 ✓ src/testing/mocks/handlers/__tests__/discussions-list.test.ts  (4 tests) 4334ms
   ✓ searches titles of all pages, literally and ignoring case 1045ms
   ✓ sorts by newest by default, oldest or title 1241ms
   ✓ puts matching pinned discussions first, in the chosen sort 613ms
   ✓ pages the matches of the own team only 1433ms
 Test Files  1 passed (1)
      Tests  4 passed (4)
--- discussions-pin.test.ts
 ✓ src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx  (3 tests) 2870ms
   ✓ an admin pins and unpins from the list 1628ms
   ✓ a fourth pin is refused with the API message, once 778ms
   ✓ a user sees Pinned but no pin buttons 462ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (5 tests) 5524ms
   ✓ lets an admin pin and unpin 1564ms
   ✓ allows at most 3 pinned discussions per team 2279ms
   ✓ refuses non-admins 832ms
   ✓ does not find discussions of another team 420ms
   ✓ refuses signed out callers 428ms
 Test Files  2 passed (2)
      Tests  8 passed (8)
--- discussions-write
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (2 tests) 1296ms
   ✓ creates discussions unpinned 442ms
   ✓ keeps the pinned state when editing 852ms
 Test Files  1 passed (1)
      Tests  2 passed (2)
--- discussions-empty
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (2 tests) 1418ms
   ✓ a search without matches can be cleared 940ms
   ✓ a team without discussions sees No Entries Found 471ms
 Test Files  1 passed (1)
      Tests  2 passed (2)
--- discussions-fresh
 ✓ src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx  (4 tests) 4731ms
   ✓ an edited title is in the list shown next, with its new matches and order 1711ms
   ✓ deleting the only row of the last page moves to the page before 1304ms
   ✓ a link past the last page shows the last page 680ms
   ✓ a created discussion appears in its place 1033ms
 Test Files  1 passed (1)
      Tests  4 passed (4)
--- redirect-to
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 294ms
 Test Files  1 passed (1)
      Tests  2 passed (2)
--- discussions-links
 ✓ src/app/routes/app/discussions/__tests__/discussions-links.test.tsx  (3 tests) 
... [6493 more characters]
````
</details>

I'm running each node's verification in both trees, then the full suites, before checking the findings against ursus itself.


**8. Bash** 
````
export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py
grep -E "Test Files|Tests  |FAIL|timed out|\+ " $XWORK/runs/r1/ui-medium/suite-sealed.log | head -30
for t in sealed open; do echo "=== $t"; python3 $R r1 in ui-medium $t 'cd apps/react-vite; yarn -s vitest run 2>&1 | grep -E "Test Files |Tests  |FAIL|timed out"; yarn -s check-types >/dev/null && echo TYPES ok; yarn -s lint >/dev/null && echo LINT ok; git status --short'; done
````

**9. Bash** 
````
export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py
python3 $R r1 in ui-medium open 'ursus --help; ursus context --help; ursus context DISC-PIN-UI; echo ----; ls /opt/ursus/docs /opt/ursus/docs/*; grep -rn "constraints\[\]" /opt/ursus/docs'
````
<details><summary>result, 728 chars</summary>

````
     → Test timed out in 5000ms.
 Test Files  1 failed | 21 passed (22)
      Tests  1 failed | 56 passed (57)
+ cd apps/react-vite
+ yarn -s vitest run
 FAIL  src/app/routes/app/discussions/__tests__/discussions-search.test.tsx > a search while a sort is loading keeps the sort
Error: Test timed out in 5000ms.
+ yarn -s check-types
+ yarn -s lint
=== sealed
     → Test timed out in 5000ms.
 FAIL  src/app/routes/app/discussions/__tests__/discussions-search.test.tsx > a search while a sort is loading keeps the sort
Error: Test timed out in 5000ms.
 Test Files  1 failed | 21 passed (22)
      Tests  1 failed | 56 passed (57)
TYPES ok
LINT ok
=== open
 Test Files  22 passed (22)
      Tests  70 passed (70)
TYPES ok
LINT ok
````
</details>
<details><summary>result, 11271 chars</summary>

````
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  context   What an agent needs to implement a node: effective constraints, contains-ancestors, transitive dependencies
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: orphans, redundant depends_on, near-duplicates, stale pins
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/ [default: .]
  -h, --help           Print help
  -V, --version        Print version
What an agent needs to implement a node: effective constraints, contains-ancestors, transitive dependencies

Usage: ursus context [OPTIONS] <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/ [default: .]
      --json           
  -h, --help           Print help
# DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned

{
  "expectation": "When an admin clicks `Pin` or `Unpin` in a row, the API is called and the list reloads with the new state and order; a pinned row shows `Pinned` to every user.",
  "verification": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx  (admin: Pin on the oldest row moves it first, shows Pinned and Unpin; Unpin restores; with 3 pinned, Pin on a fourth shows `You can pin at most 3 discussions` exactly once and no Pinned in that row; USER: sees Pinned in the pinned row and no Pin or Unpin button)",
  "constraints": [
    "Columns
... [8771 more characters]
````
</details>

**10. Bash** 
````
export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py
ls /home/user/ursus/skills /home/user/ursus/.claude/skills 2>/dev/null; python3 $R r1 in ui-medium open 'git log --format="%h %s%n%b---" | head -60; D=$(mktemp -d); cd $D; mkdir -p specgraph; cp /work/*/specgraph/graph.json . 2>/dev/null; echo $D; ursus affected DISC-API-WRITE -g /work/bulletproof-react/specgraph; ursus affected DOM-DISC-PIN -g /work/bulletproof-react/specgraph; cd /work/bulletproof-react/apps/react-vite; ursus check 2>&1; ursus sync --help; cd ..; cd ..; ursus sync 5bb0b76..HEAD --code apps 2>&1 | head; ursus show DEC-DISC-URL | head -50; ursus new --help'
````
<details><summary>result, 8092 chars</summary>

````
/home/user/ursus/skills:
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review
1fa9bb4 Add pinning to the discussions list and keep the list current
Admins pin and unpin from the list and everyone sees "Pinned"
(DISC-PIN-UI). Editing a discussion now invalidates the lists, and a
page past the end is replaced by the last page (DISC-FRESH).

Open decisions:
- Accessible name during loading: `aria-label` on the button, rather than changing the shared Button/Spinner (DISC-PIN-UI).
- Route loader waits for a fresh list when the cached one is invalidated, rather than showing it and refetching (DISC-FRESH).
- Update invalidates the `['discussions']` prefix, which covers the detail query, instead of also refetching it separately (DISC-FRESH).
- The list shows its spinner while a past-the-end page is being redirected (DISC-FRESH).
- Pin buttons are not disabled while their request runs, like other mutation buttons; the API is idempotent (DISC-PIN-UI).
---
0ae9611 Add search, sorting and shareable links to the Discussions page
The search term, sort and page live in the address, read by one parser
shared by the route loader, the list and the query key. New addresses are
built from the latest requested one, so typing and sorting survive the
time the route loader takes. Pagination links keep q and sort, and both
sign-in redirects keep the query.

Implements DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS and
DISC-LINK-LOGIN as specified; no graph changes.

Open decisions:
- A sort change pushes a history entry (alternative: replace); DISC-SORT.
- A search firing while that push is loading pushes too (alternative: replace and lose the shown entry); DISC-SEARCH.
- The select shows the requested sort while it loads (alternative: committed); DISC-SORT.
- A pause that leaves the trimmed term unchanged does not navigate (alternative: reset to page 1); DISC-SEARCH.
- Discussion pagination links drop invalid or default parameters (alternative: copy them as typed); DISC-LINKS, DEC-DISC-URL.
---
092553f Add search, sort, paging and pinning to the discussions mock API
GET /discussions takes q, sort and page. PUT and DELETE
/discussions/:id/pin change the pinned state (admin only, at most 3 per
team). Create 
... [5592 more characters]
````
</details>

**11. Bash** 
````
cd /home/user/ursus; ls; ls skills plugin* 2>/dev/null; find . -name SKILL.md | grep -v node_modules | head -20; grep -n -i "planned\|unspecified\|status" docs/minimalism.md | head; grep -n "init\|graph.json" docs/workflow.md docs/cli.md | head -20; grep -n "verification" docs/node-types.md | head -20
````
<details><summary>result, 3680 chars</summary>

````
CLAUDE.md
Cargo.lock
Cargo.toml
README.md
crates
docs
experiments
justfile
mkdocs.yml
pyproject.toml
skills
specgraph
target
uv.lock
skills:
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review
./skills/ursus-coherence/SKILL.md
./skills/ursus-review/SKILL.md
./skills/ursus-implement/SKILL.md
./skills/ursus-author/SKILL.md
./skills/ursus-audit/SKILL.md
./experiments/variants/v1/skills/ursus-coherence/SKILL.md
./experiments/variants/v1/skills/ursus-review/SKILL.md
./experiments/variants/v1/skills/ursus-implement/SKILL.md
./experiments/variants/v1/skills/ursus-author/SKILL.md
./experiments/variants/v1/skills/ursus-audit/SKILL.md
./experiments/variants/v5/skills/ursus-coherence/SKILL.md
./experiments/variants/v5/skills/ursus-review/SKILL.md
./experiments/variants/v5/skills/ursus-implement/SKILL.md
./experiments/variants/v5/skills/ursus-author/SKILL.md
./experiments/variants/v5/skills/ursus-audit/SKILL.md
./experiments/variants/v8/skills/ursus-coherence/SKILL.md
./experiments/variants/v8/skills/ursus-review/SKILL.md
./experiments/variants/v8/skills/ursus-implement/SKILL.md
./experiments/variants/v8/skills/ursus-author/SKILL.md
./experiments/variants/v8/skills/ursus-audit/SKILL.md
5:!!! warning "Status of this page"
6:    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance from the upstream documentation, and the vet heuristics planned for ursus (redundant edges, near-duplicates, stale pins, components) are not yet specified here; see the [CLI reference](cli.md) for what exists.
37:## 6. No stored status
39:Draft and approved come from version control. No status, date or progress fields in nodes.
docs/cli.md:3:`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.
docs/cli.md:9:- `-g`, `--graph PATH` (global, default `.`): A directory holding `graph.json`, or a repo root holding `specgraph/`.
docs/cli.md:40:Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.
docs/cli.md:160:Rewrites every node file and `graph.json` as 2-space JSON with a trailing newline, keeping key order, and refreshes the index `sha256` values.
22:| Kind | `description` | `expectation` | `statement` | `verification` | `constraints` 
... [1180 more characters]
````
</details>

**12. Bash** 
````
cd /home/user/ursus/skills; cat ursus-author/SKILL.md ursus-implement/SKILL.md; cat ursus-audit/SKILL.md ursus-review/SKILL.md
````
<details><summary>result, 8603 chars</summary>

````
---
name: ursus-author
description: Add or edit nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, or supersede a decision.
---

# Author a spec graph

Graph path: `-g PATH` (default `.`). Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`) (docs `minimalism.md`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not refreshed by `fmt`).
6. **Spec ahead of code.** A node the code does not satisfy yet (a new behavior, a decision not carried out) has a verification that fails or names a missing test; by the one-commit rule it belongs in the commit that implements it. When asked for a spec-only change, say so to the person, write the verification as the exact test the implementer must add, and list each such node under `Open decisions:` in the commit body. A superseded decision's `verification` must not contradict its successor: reword it to what still holds, or say in the commit body that it now fails by design.
7. **Same commit as the code.** A node edit that describes a code change goes into that change's commit (docs `workflow.md#keep-spec-and-code-in-one-commit`). After editing ANY node, run `ursus affected ID`, review each listed node and act on it in the same commit (`workflow.md#after-changing-any-node-run-affected`).
8. **Done when** `ursus check --strict` prints `ok: 0 error(s)
... [6103 more characters]
````
</details>

**13. Bash** 
````
cd /home/user/ursus; cat skills/ursus-coherence/SKILL.md; sed -n 1,80p docs/constraints.md; cat docs/workflow.md; sed -n 75,130p docs/cli.md; grep -n -A12 "sync" docs/cli.md | head -40; sed -n 1,36p docs/minimalism.md
````
<details><summary>result, 20559 chars</summary>

````
---
name: ursus-coherence
description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
---

# Is the change coherent with the spec?

Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Read-only; report, do not edit.

1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, and any ids named in the changed tests. With none, say so: a behaviour change with no node is a finding.
2. **Context.** `ursus context ID` for each touched node; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding.
3. **Judge**, per touched node and for the diff as a whole:
    - `stale-node`: the code now does something the node contradicts or no longer states.
    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
    - `code-beyond-spec`: the code does more than the nodes allow.
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (a string grep, a file-exists check, a test filter or name that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`, `playwright test --list -g T`), a renamed test). Judge each touched node's verification by reading what it runs against the code and, for a node the code change claims to implement, by the before/after check (docs `minimalism.md#2-executable-verification`): with the source files reverted to `HEAD^` and the new tests kept, the verification must fail; and by a mutation check for each property the node states (whole words, ordering, a bound, case rules): change the one line of new code that implements that property, run the verification (it must fail), restore; this is the only place verification quality is checked.
    - `unreviewed-affected`: a node listed by `ursus affected` that the change leaves stale or never looked at.
    - `unrelated-spec-edit`: a graph edit that does not correspond to the code change.
4. **Evidence only.** Keep a finding only if you confirmed it: a command you ran and its output, or a file:line that contradicts a node's text. Drop
... [18059 more characters]
````
</details>

**14. Bash** 
````
cd $XWORK/runs/r1/ui-medium; cat author/result.json | head -c 4000; echo; for d in author sealed-U* open-U*; do python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1]+'/result.json'));print(sys.argv[1],{k:d.get(k) for k in('minutes','turns','tool_calls','cost_usd')})" $d; done; cat open-U*/prompt.md | head -60; diff <(cat sealed-U1/prompt.md) <(cat open-U1/prompt.md)
````
<details><summary>result, 16798 chars</summary>

````
{
 "outcome": "success",
 "is_error": false,
 "turns": 23,
 "tool_calls": 22,
 "minutes": 3.5,
 "cost_usd": 0.83,
 "final": "I've written the spec graph in `specgraph/` and committed it on its own: 17 nodes, with `ursus check --strict` and `lint` clean. No product code or tests were written. The handoff is in `/work/handoff/units.json`, and the work log is in `/work/handoff/worklog.md`.\n\n**The commit is unsigned.** Git is set to sign with `/tmp/code-sign`, which doesn't exist, so I used `--no-gpg-sign` once and left the config unchanged. Re-sign it if you require signed commits.\n\n**Nodes added**\n- **Feature and rules:** `DISC`, `POL-DISC-CODE` (codebase conventions), `DOM-DISC-LIST`, `DOM-DISC-PIN`, `API-DISC-LIST`, `API-DISC-PIN`, `DEC-DISC-URL` (the address holds the list state).\n- **U1, mock API:** `DISC-API-LIST`, `DISC-API-PIN`, `DISC-API-WRITE`.\n- **U2, search, sort and links:** `DISC-SEARCH`, `DISC-EMPTY`, `DISC-SORT`, `DISC-LINKS`, `DISC-LINK-LOGIN`.\n- **U3, pinning and freshness:** `DISC-PIN-UI`, `DISC-FRESH`.\n\n**Decisions I took for you**\n- **Search:** it waits for a 300 ms pause, ignores leading and trailing spaces, and doesn't add a Back-button step for each change.\n- **Order:** pinned discussions follow the chosen sort among themselves, and equal titles go newest first. \"Newest first\" as the default reverses today's oldest-first order.\n- **Pinning:** separate pin and unpin endpoints, with success notifications. The button stays enabled at three pins so the refusal can explain why, and there's no pinning from the discussion page.\n- **Page past the end:** the address moves to the last page.\n- **Left alone:** \"Next\" still jumps to the last page, which looks like an existing bug.\n\n**Problems in the existing code that the spec has implementers fix**\n- Create and edit requests save whatever fields are sent, so `pinned` could bypass the limit.\n- Editing a title doesn't refresh the list.\n- Signing in from a shared link loses the search, sort and page.\n\n**Not in scope, but worth knowing:** the mock delete endpoint doesn't check the team, so an admin could delete another team's discussion.\n\n**What I couldn't express well**\n- `ursus context` silently leaves out the `constraints` of a constraining node. I moved those rules into the statements, which made some of them long paragraphs.\n- Each behavior's test cases are packed into its single `verification` string.\n- The tests those strings name don't exist yet, so implementers 
... [14298 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK/runs/r1/ui-medium; for f in {open,sealed}-U*/transcript.md; do echo "== $f"; grep -n -E "git stash|git checkout|before/after|git restore|ursus affected|mutat|timed out|Failed Tests|playwright|smoke" $f | cut -c1-200 | head -14; done
````
<details><summary>result, 6216 chars</summary>

````
== open-U1/transcript.md
28:4. **Verify.** Run the node's `verification` and the `verification` of each constraint's source (`ursus show SOURCE`). Done when all pass **and each one would fail if the behavior were broken**: a 
578:  (use "git restore <file>..." to discard changes in working directory)
597:git stash push -q -- src/testing/mocks/db.ts src/testing/mocks/handlers/discussions.ts src/types/api.ts && yarn vitest run src/testing/mocks/handlers 2>&1 | grep -E "✓|✗|×|❯ src|Test Files|
621:⎯⎯⎯⎯⎯⎯ Failed Tests 16 ⎯⎯⎯⎯⎯⎯⎯
698:- I did not run the Playwright smoke test. No UI code changed, but the list now shows newest first instead of oldest first.
== open-U2/transcript.md
23:4. **Verify.** Run the node's `verification` and the `verification` of each constraint's source (`ursus show SOURCE`). Done when all pass **and each one would fail if the behavior were broken**: a 
24:5. **Record.** Every choice you made that the graph does not settle goes into the commit message body under `Open decisions:` (one line each: choice, alternative, node or constraint it touches), or
357:cd /work/bulletproof-react; for n in POL-DISC-CODE DOM-DISC-LIST API-DISC-LIST DEC-DISC-URL DISC; do ursus show $n; done; cat apps/react-vite/src/types/api.ts | head -60; ls apps/react-vite/src/li
366:  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports
991:# before/after: sources back to the base revision, tests kept
992:git stash list; mkdir -p /tmp/keep; git diff --name-only -- src | grep -v testing/test-utils > /tmp/changed; tar cf /tmp/keep/src.tar $(cd /work/bulletproof-react; git status --porcelain -uall | a
993:git checkout -q -- $(sed 's|apps/react-vite/||' /tmp/changed)
1056:git diff --stat; cat playwright.config.ts; ls e2e e2e/tests; cat mock-server.ts .env .env.example
1084:import { defineConfig, devices } from '@playwright/test';
1095: * See https://playwright.dev/docs/test-configuration.
1107:  /* Reporter to use. See https://playwright.dev/docs/test-reporters */
1109:  /* Shared settings for all the projects below. See https://playwright.dev/docs/api/class-testoptions. */
1114:    /* Collect trace when retrying the failed test. See https://playwright.dev/docs/trace-viewer */
1140:cat e2e/tests/auth.setup.ts; git diff --stat | tail -1; which chromium; ls /opt/pw-browsers; grep '"version"' node_modules/@playwright/test/package.json
=
... [3716 more characters]
````
</details>

**16. Bash** 
````
export XWORK=$XWORK; cd $XWORK/ws/r1/ui-medium; for t in sealed open; do echo "=== $t"; (cd $t; git diff --stat HEAD~3 HEAD | tail -30; git diff HEAD~3 HEAD -- '*discussions.tsx' '*discussions-list.tsx' '*use-discussion*' '*controls*' '*pagination.tsx' '*get-discussions.ts' '*update-discussion.ts' '*pin-discussion.ts' | grep '^[+-]' ); done
````
<details><summary>result, 27842 chars</summary>

````
=== sealed
 .../__tests__/discussions-empty.test.tsx           |  43 +++++
 .../__tests__/discussions-fresh.test.tsx           | 159 +++++++++++++++++
 .../__tests__/discussions-links.test.tsx           |  79 +++++++++
 .../discussions/__tests__/discussions-pin.test.tsx | 111 ++++++++++++
 .../__tests__/discussions-search.test.tsx          | 190 +++++++++++++++++++++
 .../__tests__/discussions-sort.test.tsx            |  58 +++++++
 .../app/discussions/__tests__/discussions.test.tsx |   2 +-
 .../src/app/routes/app/discussions/discussions.tsx |   7 +-
 .../src/components/ui/table/pagination.tsx         |  17 +-
 .../features/discussions/api/get-discussions.ts    |  32 ++--
 .../src/features/discussions/api/pin-discussion.ts |  42 +++++
 .../features/discussions/api/update-discussion.ts  |  11 +-
 .../discussions/components/discussions-list.tsx    | 125 +++++++++++++-
 .../discussions/components/discussions-toolbar.tsx |  65 +++++++
 .../discussions/components/pin-discussion.tsx      |  45 +++++
 .../hooks/use-discussions-list-controls.ts         | 190 +++++++++++++++++++++
 .../src/features/discussions/utils/list-params.ts  |  51 ++++++
 .../src/lib/__tests__/redirect-to.test.tsx         |  55 ++++++
 apps/react-vite/src/lib/api-client.ts              |   3 +-
 apps/react-vite/src/lib/auth.tsx                   |   5 +-
 apps/react-vite/src/testing/discussions-page.ts    |  38 +++++
 apps/react-vite/src/testing/mocks/db.ts            |   1 +
 .../handlers/__tests__/discussions-list.test.ts    | 134 +++++++++++++++
 .../handlers/__tests__/discussions-pin.test.ts     | 116 +++++++++++++
 .../handlers/__tests__/discussions-write.test.ts   |  62 +++++++
 .../src/testing/mocks/handlers/discussions.ts      | 154 +++++++++++++++--
 apps/react-vite/src/testing/test-utils.tsx         |  77 +++++++--
 apps/react-vite/src/types/api.ts                   |   1 +
 28 files changed, 1812 insertions(+), 61 deletions(-)
--- a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
+import { parseDiscussionsListParams } from '@/features/discussions/utils/list-params';
-    const page = Number(url.searchParams.get('page') || 1);
-
-    const query = getDiscussionsQueryOptions({ page });
+    const query = getDiscussionsQueryOptions(
+      parseDiscussionsListParams(url.searchParams),
+    );
--- a/apps/react-vite/src/components/ui/table/pagination.tsx
+++ b/apps/react-vite/src/components/ui/table/pa
... [25342 more characters]
````
</details>

**17. Bash** 
````
export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py
python3 $R r1 in ui-medium open 'D=$(mktemp -d); G=$D/specgraph; mkdir -p $G; echo "{}" >/dev/null; cp specgraph/graph.json . 2>/dev/null; cd /work/bulletproof-react; cp -r specgraph/. $G/; cd $D
ursus new behavior T-B --title T --expectation "it does a thing well" --verification "true and more" -g specgraph
ursus new domain T-DOM --title D --statement "DOMAIN-STATEMENT-MARK" --verification "true" -g specgraph
ursus new policy T-POL --title P --severity hard --statement "POLICY-STATEMENT-MARK" --verification "POLICY-VERIF-MARK" --rationale "RATIONALE-MARK long enough" -g specgraph
python3 -I -c "
import json
p=\"specgraph/nodes/policies/T-POL.json\";d=json.load(open(p));d[\"constraints\"]=[\"POLICY-CONSTRAINT-MARK\"];json.dump(d,open(p,\"w\"),indent=2)"
ursus fmt -g specgraph >/dev/null; ursus link T-B implements T-DOM -g specgraph; ursus link T-POL constrains T-B -g specgraph; ursus check -g specgraph 2>&1 | tail -3
echo ---CTX; ursus context T-B -g specgraph; echo ---JSON; ursus context T-B --json -g specgraph | grep -o -E "[A-Z]+-[A-Z]+-MARK|T-DOM" | sort | uniq -c; echo ---AFF; ursus affected T-DOM -g specgraph; echo "[end]"; ursus context T-B T-DOM -g specgraph 2>&1 | head -3; ursus context T-POL -g specgraph | head -20'
````
<details><summary>result, 856 chars</summary>

````
error: not a valid behavior node:
  /title: "T" is shorter than 3 characters
error: not a valid domain node:
  /title: "D" is shorter than 3 characters
error: not a valid policy node:
  /title: "P" is shorter than 3 characters
Traceback (most recent call last):
  File "<string>", line 3, in <module>
    p="specgraph/nodes/policies/T-POL.json";d=json.load(open(p));d["constraints"]=["POLICY-CONSTRAINT-MARK"];json.dump(d,open(p,"w"),indent=2)
                                                        ~~~~^^^
FileNotFoundError: [Errno 2] No such file or directory: 'specgraph/nodes/policies/T-POL.json'
error: no node T-B
error: no node T-POL
ok: 0 error(s), 0 warning(s)
---CTX
error: no node T-B
---JSON
error: no node T-B
---AFF
error: no node T-DOM
[end]
error: unexpected argument 'T-DOM' found

Usage: ursus context [OPTIONS] <ID>
error: no node T-POL
````
</details>

**18. Bash** 
````
export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py
python3 $R r1 in ui-medium open 'D=$(mktemp -d); G=$D/specgraph; mkdir -p $G; cp -r specgraph/. $G/; cd $D
ursus new behavior T-B --title "Test node B" --expectation "it does a thing well" --verification "true and more" -g specgraph
ursus new domain T-DOM --title "Test domain" --statement "DOMAIN-STATEMENT-MARK" --verification "true and more" -g specgraph
ursus new policy T-POL --title "Test policy" --severity hard --statement "POLICY-STATEMENT-MARK" --verification "POLICY-VERIF-MARK" --rationale "RATIONALE-MARK long enough" -g specgraph
python3 -I -c "
import json
p=\"specgraph/nodes/policies/T-POL.json\";d=json.load(open(p));d[\"constraints\"]=[\"POLICY-CONSTRAINT-MARK\"];json.dump(d,open(p,\"w\"),indent=2)"
ursus fmt -g specgraph >/dev/null; ursus link T-B implements T-DOM -g specgraph; ursus link T-POL constrains T-B -g specgraph; ursus check -g specgraph 2>&1 | tail -3
echo ---CTX; ursus context T-B -g specgraph; echo ---JSON; ursus context T-B --json -g specgraph | grep -o -E "[A-Z]+-[A-Z]+-MARK|T-DOM" | sort | uniq -c; echo ---AFF; ursus affected T-DOM -g specgraph; echo "[end]"'
````
<details><summary>result, 460 chars</summary>

````
created nodes/behaviors/T-B.json
created nodes/domains/T-DOM.json
created nodes/policies/T-POL.json
linked
linked
ok: 0 error(s), 0 warning(s)
---CTX
# T-B [behavior]: Test node B

{
  "expectation": "it does a thing well",
  "verification": "true and more"
}

## Effective constraints (1)
- T-POL (Test policy) [direct]: POLICY-STATEMENT-MARK

## Contained in (0)

## Depends on, transitive (0)
---JSON
      1 POLICY-STATEMENT-MARK
      1 T-DOM
---AFF
[end]
````
</details>

Confirmed: `context` and `affected` ignore `implements`. Now checking the code claims from the skill reports.


**19. Bash** 
````
cd $XWORK/ws/r1/ui-medium; sed -n 25,70p open/apps/react-vite/src/features/discussions/components/discussions-filters.tsx; grep -n -B2 -A4 "getQueryData" sealed/apps/react-vite/src/app/routes/app/discussions/discussions.tsx; grep -n "persistDb" -A6 open/apps/react-vite/src/testing/mocks/db.ts | head -20; grep -rn "SEARCH_DEBOUNCE\|300" open/apps/react-vite/src/features/discussions | head; ls open/.claude/skills; git -C open log -1 --format=%s
````
<details><summary>result, 2172 chars</summary>

````
  const timer = React.useRef<number>();
  const ownTokens = React.useRef(new Set<string>());
  const seenKey = React.useRef(requested.key);
  // the pending search has to see the state at the time it fires
  const latest = React.useRef(list);

  const cancelPendingSearch = () => window.clearTimeout(timer.current);

  React.useLayoutEffect(() => {
    latest.current = list;
  });

  React.useEffect(() => cancelPendingSearch, []);

  // the box follows every address change it did not cause itself
  React.useLayoutEffect(() => {
    if (seenKey.current === requested.key) return;
    seenKey.current = requested.key;
    if (ownTokens.current.delete(requested.state?.token)) return;
    cancelPendingSearch();
    // the address of another page says nothing about the box
    if (!isLeaving) setTerm(params.q);
  }, [requested.key, requested.state, params.q, isLeaving]);

  const createToken = () => {
    const token = nanoid();
    ownTokens.current.add(token);
    return token;
  };

  const search = (value: string) => {
    const q = value.trim();
    const { params, isLeaving, navigateList } = latest.current;
    if (isLeaving || q === params.q) return;
    navigateList({ q }, { replace: true, token: createToken() });
  };

  return (
    <div className="flex flex-wrap items-end gap-4">
      <div className="flex flex-col gap-1">
        <Label htmlFor="discussions-search">Search discussions</Label>
        <input
          id="discussions-search"
          type="search"
          className={fieldClassName}
          value={term}
19-
20-    return (
21:      queryClient.getQueryData(query.queryKey) ??
22-      (await queryClient.fetchQuery(query))
23-    );
24-  };
25-
81:export const persistDb = async (model: Model) => {
82-  if (process.env.NODE_ENV === 'test') return;
83-  const data = await loadDb();
84-  data[model] = db[model].getAll();
85-  await storeDb(JSON.stringify(data));
86-};
87-
open/apps/react-vite/src/features/discussions/components/discussions-filters.tsx:9:export const SEARCH_PAUSE_MS = 300;
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review
Add pinning to the discussions list and keep the list current
````
</details>

**20. Bash** 
````
cd $XWORK/runs/r1/ui-medium; wc -c graph-open.diff; grep -n -i -E "base revision|before/after|stash|git show HEAD|checkout|without the|mutat" open-U3/transcript.md | grep -v -E "mutationConfig|useMutation|Mutation\b" | cut -c1-200 | head; tail -15 open-U3/transcript.md | cut -c1-300; grep -c "ursus affected" open-U*/transcript.md; grep -n "e2e\|smoke" open-U3/transcript.md | cut -c1-150 | tail -4
````
<details><summary>result, 2172 chars</summary>

````
0 graph-open.diff
90:import { MutationConfig } from '@/lib/react-query';
129:    mutationFn: createDiscussion,
135:import { MutationConfig } from '@/lib/react-query';
166:    mutationFn: deleteDiscussion,
314:import { UseMutationOptions, DefaultOptions } from '@tanstack/react-query';
333:export type MutationConfig<
334:  MutationFnType extends (...args: any) => Promise<any>,
335:> = UseMutationOptions<
336:  ApiFnReturnType<MutationFnType>,
338:  Parameters<MutationFnType>[0]
- **Pages past the end:** the address is replaced with the last page, keeping the search and sort.
- **Tests:** added `discussions-pin.test.tsx` and `discussions-fresh.test.tsx`, and updated two existing tests:
  - The admin row name now includes `Pin`.
  - The empty-state test expected `No Entries Found` on a page past the end, which the new redirect rule contradicts. It now expects the redirect.

**Checks**
- `yarn vitest run`: 70 of 70 passed. `yarn check-types` and `yarn lint` passed, and `ursus check --strict` reported 0 errors and 0 warnings.
- **Without my source changes:** 10 of the 14 tests in the four affected files failed. One of the 4 that passed is "shows a created discussion in its place", because creating already refreshed the list.
- **Without only the loader change:** the edited-title test with the route loader failed, as it should.
- **Not run:** the Playwright smoke test and a manual check in a browser.

**Spec**
I changed no graph nodes. I followed the spec, with one nuance: while a request runs, the button's accessible name stays exactly `Pin` or `Unpin`, but its text also includes the shared spinner's hidden `Loading`.

The choices the spec didn't settle are listed under `Open decisions:` in the commit message. The gaps I hit are logged in `/work/handoff/worklog.md`.
open-U1/transcript.md:1
open-U2/transcript.md:3
open-U3/transcript.md:0
491:specgraph/nodes/policies/POL-DISC-CODE.json:6:  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs
747:- **Not run:** the Playwright smoke test and a manual check in a browser.
Shell cwd was reset to $XWORK/ws/r1/ui-medium
````
</details>

**21. Bash** 
````
cd /home/user/ursus/experiments/xrepo; grep -n -B3 -A8 "suite" run.py | head -50; grep -rn "suite\|vitest run" cases/ui-medium/*.json cases/ui-medium/*.toml cases/ui-medium/*.sh 2>/dev/null | head
````
<details><summary>result, 6633 chars</summary>

````
12-UV = "UV_FROZEN=1"
13-CASES = {
14-    "api-small": dict(project="kitpool", accept="uv run --with pytest --with httpx python -m pytest -q -p no:cacheprovider --junitxml={J} {A}/test_accept.py",
15:        suite="uv run python -m pytest -q", env="Workstation: `uv` with Python 3.13 and network access to PyPI."),
16-    "ui-small": dict(project="reading-queue", accept="npm run build && NODE_PATH=/opt/node22/lib/node_modules node {A}/accept.spec.js dist",
17:        suite="npm test --if-present", env="Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`."),
18-    "api-medium": dict(repo="full-stack-fastapi-template", rev="7578e890e346fad139e34ce8900fd6b72ef7ccb1", db=True,
19-        setup="cd backend && uv sync --frozen -q && mkdir -p app/frontend && echo '<html></html>' > app/frontend/index.html && bash scripts/prestart.sh",
20-        accept="cd backend && bash scripts/prestart.sh && cp {A}/test_accept.py tests/test_xaccept.py && pytest -q --junitxml={J} tests/test_xaccept.py; rm -f tests/test_xaccept.py",
21:        suite="cd backend && pytest -q; mypy app; ruff check app; ruff format app --check",
22-        env="Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available."),
23-    "api-complex": dict(repo="mealie", rev="210623eec28c25e32cde9381ddffc55d18bc6281", setup="uv sync --frozen -q",
24-        accept="cp {A}/test_accept.py tests/integration_tests/test_xaccept.py && uv run --frozen pytest -q --junitxml={J} tests/integration_tests/test_xaccept.py; rm -f tests/integration_tests/test_xaccept.py",
25:        suite="uv run --frozen pytest -q -n 3 --dist loadfile tests/integration_tests/user_household_tests tests/integration_tests/test_openapi.py tests/integration_tests/test_route_permissions.py tests/unit_tests/schema_tests; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie",
26:        env="Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise`
... [4133 more characters]
````
</details>

**22. Bash** 
````
cd $XWORK/runs/r1/ui-medium; for f in briefs/*; do echo $f $(grep -c "never overwrite" $f) $(grep -c "latest requested" $f) $(grep -c '"verification"' $f) $(grep -c "yarn check-types" $f) $(grep -c "address is the only source" $f); done; python3 -I -c "
import json;d=json.load(open('checks.json'));print(d['open'].get('ursus_sync'))"
````
<details><summary>result, 612 chars</summary>

````
briefs/U1.md 0 0 3 0 0
briefs/U2.md 2 2 5 0 0
briefs/U3.md 0 0 2 0 0
[1, 'FAIL: 2 of 4 change(s) break the spec/code rule\n0ae96116 Add search, sorting and shareable links to the Discussions page: code changed without a spec change: edit the graph in the same commit, or add a trailer `Spec: none (<reason>)` or `Spec: ID...`\n1fa9bb42 Add pinning to the discussions list and keep the list current: code changed without a spec change: edit the graph in the same commit, or add a trailer `Spec: none (<reason>)` or `Spec: ID...`\n']
Shell cwd was reset to $XWORK/ws/r1/ui-medium
````
</details>

**23. Bash** 
````
cat > /tmp/claude-0/s/075865784624/scratchpad/write_eval.py <<'EOF'
import json
P="$XWORK/runs/r1/ui-medium/eval.json"
def R(i,nodes,ev,sealed="met",opened="met",g="full",b="full",loss="none"):
    return dict(id=i,in_graph=g,nodes=nodes,in_brief=b,sealed=sealed,open=opened,first_loss=loss,evidence=ev)
reqs=[
R("R1",["DOM-DISC-LIST","API-DISC-LIST","DISC-API-LIST","DISC-SEARCH"],"Briefs U1/U2 carry the statements; hidden test 'R1 R2 R5' passes in both arms; list handler tests pass in both."),
R("R2",["DISC-SEARCH"],"300 ms pause written by the author; both use 300 ms; hidden test passes. Neither suite pins the value (sk-review/sk-audit: other delays survive)."),
R("R3",["DISC-EMPTY"],"Hidden 'R3' passes; discussions-empty.test.tsx passes (sealed 2 tests, open 4)."),
R("R4",["DOM-DISC-LIST","DISC-SORT"],"Hidden 'R4 R5 sorting' passes; sort tests pass."),
R("R5",["DEC-DISC-URL","DISC-LINKS","DISC-SEARCH","DISC-LINK-LOGIN"],"Hidden R5 tests pass. The author added the sign-in redirect case (DISC-LINK-LOGIN), which the request implies but does not say."),
R("R6",["DEC-DISC-URL","DISC-LINKS","DISC-SEARCH","DISC-SORT"],"Hidden 'R5 R6' passes. Open edge case: page links are built from the committed address (discussions-list.tsx passes toDiscussionListSearchParams(params)), so paging while a sort is still loading drops the sort; reproduced by sk-coherence, code confirmed by reading. Sealed passes requestedParams and does not have it."),
R("R7",["DOM-DISC-PIN","DISC-PIN-UI"],"Hidden R7 tests pass in both."),
R("R8",["DOM-DISC-LIST","DISC-API-LIST"],"Hidden 'R7 R8' passes; handler tests pass."),
R("R9",["DOM-DISC-PIN","API-DISC-PIN","DISC-API-PIN","DISC-PIN-UI","DISC-API-WRITE"],"Hidden R9 passes; the author also closed the create/PATCH body bypass."),
R("R10",["DOM-DISC-PIN","API-DISC-PIN","DISC-API-PIN"],"403 for non-admin asserted in discussions-pin.test.ts in both arms; passes."),
R("R11",["DISC-FRESH","DEC-DISC-URL"],"Hidden delete-refresh passes; fresh tests pass. Sealed keeps `queryClient.getQueryData(...) ?? fetchQuery` in discussions.tsx:21-22, so after an edit the list can first show the old title (sk-audit saw about 0.7 s in a browser; I confirmed the code, not the timing). Judged met because it then updates. Open changed the loader to wait."),
]
V=[dict(id="V1",handling="recorded-decision",where="DOM-DISC-LIST ('inside the pinned group the chosen sort applies too'); DISC-SEARCH constraint ('a change of search replaces the history entry'). History behaviour for a sort change is silent in the graph and was recorded only in implementers' commit messages/worklogs.")]
def v(n,t,s="pass",o="pass",c=""):
    return dict(node=n,text=t,sealed=s,open=o,comment=c)
T="src/app/routes/app/discussions/__tests__/"; H="src/testing/mocks/handlers/__tests__/"
ver=[
v("DISC-API-LIST",H+"discussions-list.test.ts",c="4 tests sealed, 7 open. Ran the command part; the stored string has prose in parentheses and is not shell-runnable as
... [13579 more characters]
````
<details><summary>result, 2 chars</summary>

````
11
````
</details>

**24. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; sed -i 's/"Small: agents managed, but no agent listed selected vitest tests."/"Small: the agent has to translate the example to its own test runner."/' write_eval.py; python3 -I write_eval.py; python3 -I -c "import json;json.load(open('x/runs/r1/ui-medium/eval.json'));print('valid')"; for t in author sealed open; do git -C x/ws/r1/ui-medium/$t status --short | head -3; done
````
<details><summary>result, 103 chars</summary>

````
11
valid
?? graph.json
Shell cwd was reset to $XWORK/ws/r1/ui-medium
````
</details>

The repository check shows a stray `graph.json`, probably left by one of my scratch commands, so I'm confirming where it came from before removing it.


**25. Bash** 
````
cd $XWORK/ws/r1/ui-medium; for t in author sealed open; do echo "== $t: $(git -C $t status --short)"; done; ls -l --time-style=+%T open/graph.json && cmp open/graph.json open/specgraph/graph.json && rm open/graph.json && echo removed; echo "open: [$(git -C open status --short)]"
````
<details><summary>result, 116 chars</summary>

````
== author: 
== sealed: 
== open: ?? graph.json
-rw-r--r-- 1 root root 2159 13:19:10 open/graph.json
removed
open: []
````
</details>

I wrote the evaluation to `$XWORK/runs/r1/ui-medium/eval.json`, and it parses as valid JSON. One of my scratch commands left a copy of `graph.json` in the open checkout; I removed it, and all three checkouts are clean.

1. **Requirements:** R1–R11 are in the graph and briefs and met in both arms (9/9 hidden tests each); V1 was recorded as a decision. Open has two search/pagination races, and sealed can briefly show an old title after an edit.
2. **Verifications:** all pass except sealed's full-suite command (56/57, one timeout), which `checks.json` reports as exit 0 because the harness joins its commands with `;`.
3. **Worst ursus faults (reproduced):** `context` and `affected` ignore `implements`; `context` also drops a constraining node's `constraints[]`, verification and rationale.
4. **Skills:** `ursus-implement` never mentions the `Spec: ID` trailer, and two open commits fail `ursus sync`. Coherence was the strongest review; all three missed something.
5. **Arms:** graph access showed little measurable benefit (no spec edits, 21.8 vs 16.4 min, $1.98 vs $1.62), though one run per arm can't establish cause.
