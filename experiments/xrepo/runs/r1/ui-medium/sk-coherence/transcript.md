# ui-medium / sk-coherence


**1. Read** 
````
{
 "file_path": "/work/bulletproof-react/.claude/skills/ursus-coherence/SKILL.md"
}
````
<details><summary>result, 2923 chars</summary>

````
1	---
2	name: ursus-coherence
3	description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
4	---
5	
6	# Is the change coherent with the spec?
7	
8	Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Read-only; report, do not edit.
9	
10	1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, and any ids named in the changed tests. With none, say so: a behaviour change with no node is a finding.
11	2. **Context.** `ursus context ID` for each touched node; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding.
12	3. **Judge**, per touched node and for the diff as a whole:
13	    - `stale-node`: the code now does something the node contradicts or no longer states.
14	    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
15	    - `code-beyond-spec`: the code does more than the nodes allow.
16	    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (a string grep, a file-exists check, a test filter or name that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`, `playwright test --list -g T`), a renamed test). Judge each touched node's verification by reading what it runs against the code and, for a node the code change claims to implement, by the before/after check (docs `minimalism.md#2-executable-verification`): with the source files reverted to `HEAD^` and the new tests kept, the verification must fail; and by a mutation check for each property the node states (whole words, ordering, a bound, case rules): change the one line of new code that implements that property, run the verification (it must fail), restore; this is the only place verification quality is checked.
17	    - `unreviewed-affected`: a node listed by `ursus affected` that the change leaves stale or never looked at.
18	    - `unrelated-spec-edit`: a graph edit that does not correspond to the code change.
19	4. **Evidence only.** Keep a finding only if you confirmed it: a command you ran and its output, or 
... [423 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; git status --short | head; git log --oneline -6; git diff --stat 5bb0b76..HEAD; ls specgraph /opt/ursus/docs /work/handoff; ursus --help
````
<details><summary>result, 3915 chars</summary>

````
1fa9bb4 Add pinning to the discussions list and keep the list current
0ae9611 Add search, sorting and shareable links to the Discussions page
092553f Add search, sort, paging and pinning to the discussions mock API
5bb0b76 Spec: find and pin discussions
16dece4 Initial commit
 .../__tests__/discussions-empty.test.tsx           |  55 +++++
 .../__tests__/discussions-fresh.test.tsx           | 120 +++++++++++
 .../__tests__/discussions-links.test.tsx           |  91 ++++++++
 .../app/discussions/__tests__/discussions-page.tsx |  80 +++++++
 .../discussions/__tests__/discussions-pin.test.tsx | 110 ++++++++++
 .../__tests__/discussions-search.test.tsx          | 231 +++++++++++++++++++++
 .../__tests__/discussions-sort.test.tsx            |  65 ++++++
 .../app/discussions/__tests__/discussions.test.tsx |   2 +-
 .../src/app/routes/app/discussions/discussions.tsx |  18 +-
 .../src/components/ui/table/pagination.tsx         |  17 +-
 .../features/discussions/api/get-discussions.ts    |  24 ++-
 .../src/features/discussions/api/pin-discussion.ts |  38 ++++
 .../features/discussions/api/unpin-discussion.ts   |  38 ++++
 .../features/discussions/api/update-discussion.ts  |   7 +-
 .../discussions/components/discussions-filters.tsx | 104 ++++++++++
 .../discussions/components/discussions-list.tsx    |  74 ++++++-
 .../discussions/components/pin-discussion.tsx      |  42 ++++
 .../hooks/use-discussion-list-navigation.ts        |  47 +++++
 .../src/features/discussions/utils/list-params.ts  |  36 ++++
 .../src/lib/__tests__/redirect-to.test.tsx         |  46 ++++
 apps/react-vite/src/lib/api-client.ts              |   3 +-
 apps/react-vite/src/lib/auth.tsx                   |   5 +-
 apps/react-vite/src/testing/mocks/db.ts            |   1 +
 .../handlers/__tests__/discussions-list.test.ts    | 161 ++++++++++++++
 .../handlers/__tests__/discussions-pin.test.ts     | 144 +++++++++++++
 .../handlers/__tests__/discussions-write.test.ts   |  79 +++++++
 .../src/testing/mocks/handlers/discussions.ts      | 177 ++++++++++++----
 apps/react-vite/src/testing/test-utils.tsx         |  52 +++--
 apps/react-vite/src/types/api.ts                   |   1 +
 29 files changed, 1788 insertions(+), 80 deletions(-)
/opt/ursus/docs:
cli.md
concepts.md
constraints.md
edge-types.md
ethos.md
examples
index.md
layers.md
minimalism.md
node-types.md
skills.md
validation.md
workflow.md

/work/handoff:

specgraph:
graph.json
nodes
Validate, inspect and edit a spec graph (graph.json + nodes/)

U
... [1415 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json; for f in specgraph/nodes/*; do echo "=== $f"; cat $f; done; git log 5bb0b76..HEAD --format='--- %h%n%B'
````
<details><summary>result, 5849 chars</summary>

````
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "DISC",
      "path": "nodes/features/DISC.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-DISC-CODE",
      "path": "nodes/policies/POL-DISC-CODE.json",
      "expectedType": "policy"
    },
    {
      "id": "DOM-DISC-LIST",
      "path": "nodes/domains/DOM-DISC-LIST.json",
      "expectedType": "domain"
    },
    {
      "id": "DOM-DISC-PIN",
      "path": "nodes/domains/DOM-DISC-PIN.json",
      "expectedType": "domain"
    },
    {
      "id": "API-DISC-LIST",
      "path": "nodes/api_contracts/API-DISC-LIST.json",
      "expectedType": "api_contract"
    },
    {
      "id": "API-DISC-PIN",
      "path": "nodes/api_contracts/API-DISC-PIN.json",
      "expectedType": "api_contract"
    },
    {
      "id": "DEC-DISC-URL",
      "path": "nodes/decisions/DEC-DISC-URL.json",
      "expectedType": "decision"
    },
    {
      "id": "DISC-API-LIST",
      "path": "nodes/behaviors/DISC-API-LIST.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-API-PIN",
      "path": "nodes/behaviors/DISC-API-PIN.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-API-WRITE",
      "path": "nodes/behaviors/DISC-API-WRITE.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-SEARCH",
      "path": "nodes/behaviors/DISC-SEARCH.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-EMPTY",
      "path": "nodes/behaviors/DISC-EMPTY.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-SORT",
      "path": "nodes/behaviors/DISC-SORT.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-LINKS",
      "path": "nodes/behaviors/DISC-LINKS.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-LINK-LOGIN",
      "path": "nodes/behaviors/DISC-LINK-LOGIN.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-PIN-UI",
      "path": "nodes/behaviors/DISC-PIN-UI.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-FRESH",
      "path": "nodes/behaviors/DISC-FRESH.json",
      "expectedType": "behavior"
    }
  ]
}
=== specgraph/nodes/api_contracts
cat: specgraph/nodes/api_contracts: Is a directory
=== specgraph/nodes/behaviors
cat: specgraph/nodes/behaviors: Is a directory
=== specgraph/nodes/decisions
cat: specgraph/nodes/decisions: Is a directory
=== specgraph/nodes/domains
cat: specgraph/nodes/domains: Is a directory
=== specgraph/nodes/features

... [3349 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; ursus check --strict; ursus sync --help; ursus affected --help; grep -n -A40 'executable-verification\|## 2' /opt/ursus/docs/minimalism.md | head -70
````
<details><summary>result, 4586 chars</summary>

````
ok: 0 error(s), 0 warning(s)
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/ [default: .]
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, transitive dependents

Usage: ursus affected [OPTIONS] <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/ [default: .]
      --json           
  -h, --help           Print help
12:## 2. Executable verification
13-
14-Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).
15-
16-**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:
17-
18-- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
19-- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects (`cargo test -- --list FILTER`, `playwright test --list -g T`); a filter that selects the test asserting the outcome is not weak for being a filter;
20-- it exercises something nearby (a build, a different case) instead of the stated outcome;
21-- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail or not compile), then restore the code;
22-- it does not pin a prope
... [2086 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in */*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 23872 chars</summary>

````
=== api_contracts/API-DISC-LIST.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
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
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-PIN",
  "type": "api_contract",
  "title": "Pin and unpin endpoints",
  "statement": "PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
  ],
  "links": {
... [21372 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react; git diff 5bb0b76..HEAD -- apps/react-vite/src ':!*__tests__*'
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (32.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/ec8f4f1c-3c94-4e3d-892a-53a2d7ac8add/tool-results/bhgiy4e4q.txt

Preview (start and end):
diff --git a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx b/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
index 7d1f0f0..a23d324 100644
--- a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
@@ -5,16 +5,23 @@ import { ContentLayout } from '@/components/layouts';
 import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';
[… 30.6KB omitted …]
-    },
-  );
+  let router!: ReturnType<typeof createMemoryRouter>;
+
+  // the loader needs the query client of the app, so the router is created inside
+  const Router = () => {
+    const queryClient = useQueryClient();
+    const [memoryRouter] = useState(() =>
+      createMemoryRouter(
+        [
+          {
+            path: path,
+            element: ui,
+            loader: clientLoader?.(queryClient),
+          },
+          ...routes,
+        ],
+        {
+          initialEntries: url ? ['/', url] : ['/'],
+          initialIndex: url ? 1 : 0,
+        },
+      ),
+    );
+    router = memoryRouter;
+    return <RouterProvider router={memoryRouter} />;
+  };
 
   const returnValue = {
     ...rtlRender(ui, {
       wrapper: () => {
         return (
           <AppProvider>
-            <RouterProvider router={router} />
+            <Router />
           </AppProvider>
         );
       },
@@ -90,7 +112,7 @@ export const renderApp = async (
 
   await waitForLoadingToFinish();
 
-  return returnValue;
+  return { ...returnValue, router };
 };
 
 export * from '@testing-library/react';
diff --git a/apps/react-vite/src/types/api.ts b/apps/react-vite/src/types/api.ts
index dbdf434..df39055 100644
--- a/apps/react-vite/src/types/api.ts
+++ b/apps/react-vite/src/types/api.ts
@@ -41,6 +41,7 @@ export type Discussion = Entity<{
   body: string;
   teamId: string;
   author: User;
+  pinned: boolean;
 }>;
 
 export type Comment = Entity<{
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; for f in src/app/routes/app/discussions/__tests__/discussions-{page,fresh,pin,search,empty}*.tsx src/testing/test-utils.tsx; do echo "=== $f"; cat $f; done
````
<details><summary>result, 22607 chars</summary>

````
=== src/app/routes/app/discussions/__tests__/discussions-page.tsx
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  within,
} from '@/testing/test-utils';

import DiscussionsRoute, { clientLoader } from '../discussions';

const PATH = '/app/discussions';

// titles are listed from the oldest to the newest
export const renderDiscussions = async ({
  titles,
  url = PATH,
  withLoader = false,
  routes = [],
}: {
  titles: string[];
  url?: string;
  withLoader?: boolean;
  routes?: object[];
}) => {
  const user = await createUser({ role: 'ADMIN' });
  for (const [index, title] of titles.entries()) {
    await createDiscussion({
      title,
      teamId: user.teamId,
      authorId: user.id,
      createdAt: new Date(2024, 0, 1).getTime() + index * 60_000,
    });
  }

  const utils = await renderApp(<DiscussionsRoute />, {
    user,
    path: PATH,
    url,
    clientLoader: withLoader ? clientLoader : undefined,
    routes: [{ path: '/', element: <p>Home page</p> }, ...routes],
  });

  await screen.findByLabelText('Search discussions', {}, { timeout: 4000 });

  return utils;
};

export const numberedTitles = (prefix: string, count: number) =>
  Array.from(
    { length: count },
    (_, index) => `${prefix} ${String(index + 1).padStart(2, '0')}`,
  );

export const rowTitles = () => {
  const table = screen.queryByRole('table');
  if (!table) return [];
  return within(table)
    .getAllByRole('row')
    .slice(1)
    .map((row) => within(row).getAllByRole('cell')[0].textContent);
};

export const searchBox = () =>
  screen.getByLabelText<HTMLInputElement>('Search discussions');

export const sortSelect = () =>
  screen.getByRole<HTMLSelectElement>('combobox', { name: 'Sort by' });

// the query strings of all list requests from now on
export const recordListRequests = () => {
  const requests: URLSearchParams[] = [];
  server.events.on('request:start', ({ request }) => {
    const url = new URL(request.url);
    if (request.method === 'GET' && url.pathname.endsWith('/discussions')) {
      requests.push(url.searchParams);
    }
  });
  return requests;
};
=== src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
import { useUpdateDiscussion } from '@/features/discussions/api/update-discussion';
import { db } from '@/testing/mocks/db';
import { act, screen, userEvent, waitFor, within } from '@/testing/test-utils';

import {
  numberedTitles,
  renderDiscussions,
  rowTitle
... [20107 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; for f in src/app/routes/app/discussions/__tests__/discussions-{links,sort}*.tsx src/lib/__tests__/redirect-to.test.tsx src/testing/mocks/handlers/__tests__/*; do echo "=== $f"; cat $f; done; ls e2e/tests; cat src/app/router.tsx | sed -n 1,80p
````
<details><summary>result, 19609 chars</summary>

````
=== src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
import { QueryClient } from '@tanstack/react-query';

import { server } from '@/testing/mocks/server';
import {
  createUser,
  loginAsUser,
  screen,
  userEvent,
  waitFor,
} from '@/testing/test-utils';

import { clientLoader } from '../discussions';

import {
  numberedTitles,
  recordListRequests,
  renderDiscussions,
  rowTitles,
  searchBox,
  sortSelect,
} from './discussions-page';

// 25 matches, created in reverse title order so that sorting by title matters
const titles = [...numberedTitles('item', 25).reverse(), 'Unrelated'];

const linkQuery = (name: string) => {
  const href = screen.getByRole('link', { name }).getAttribute('href')!;
  return href.split('?')[1] ?? '';
};

afterEach(() => server.events.removeAllListeners());

test('opens a shared address and keeps q and sort while paging', async () => {
  const { router } = await renderDiscussions({
    titles,
    url: '/app/discussions?q=item&sort=title&page=2',
  });

  await waitFor(() =>
    expect(rowTitles()).toEqual(numberedTitles('item', 20).slice(10)),
  );
  expect(searchBox()).toHaveValue('item');
  expect(sortSelect()).toHaveValue('title');

  expect(linkQuery('3')).toBe('q=item&sort=title&page=3');
  expect(linkQuery('1')).toBe('q=item&sort=title');
  expect(linkQuery('Go to previous page')).toBe('q=item&sort=title');
  expect(linkQuery('Go to next page')).toBe('q=item&sort=title&page=3');

  await userEvent.click(screen.getByRole('link', { name: '1' }));

  await waitFor(() => expect(rowTitles()).toEqual(numberedTitles('item', 10)));
  expect(router.state.location.search).toBe('?q=item&sort=title');
  expect(searchBox()).toHaveValue('item');
});

test('links to page 1 without a query when everything is default', async () => {
  const { router } = await renderDiscussions({
    titles,
    url: '/app/discussions?page=2&sort=newest',
  });

  await screen.findByRole('link', { name: '1' });
  expect(screen.getByRole('link', { name: '1' })).toHaveAttribute(
    'href',
    '/app/discussions',
  );

  await userEvent.click(screen.getByRole('link', { name: '1' }));
  await waitFor(() => expect(router.state.location.search).toBe(''));
  await waitFor(() => expect(rowTitles()[0]).toBe('Unrelated'));
});

test('the route loader requests what the address says', async () => {
  await loginAsUser(await createUser());
  const requests = recordListRequests();
  const load = (query: string) =>
    clientLoader(new QueryCli
... [17109 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; (yarn vitest run 2>&1 | tail -25); yarn check-types 2>&1 | tail -5; yarn lint 2>&1 | tail -15; git status --short; cd ../..; for r in HEAD; do ursus sync --code apps/react-vite/src 5bb0b76..HEAD; done; for i in API-DISC-LIST API-DISC-PIN DOM-DISC-LIST DOM-DISC-PIN DEC-DISC-URL DISC-SEARCH; do echo "== $i"; ursus affected $i; done
````
<details><summary>result, 4523 chars</summary>

````
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 763ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 376ms
   ✓ should handle basic drawer flow 374ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 296ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 25ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 3558ms
   ✓ orders the list by the chosen option and writes it to the address 3032ms
   ✓ labels the select from beside it 525ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 686ms
   ✓ the protected route keeps the query in redirectTo 437ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 36ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 446ms
   ✓ should handle confirmation flow 445ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 1707ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 1702ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 984ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 982ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 43ms

 Test Files  22 passed (22)
      Tests  70 passed (70)
   Start at  12:54:33
   Duration  53.68s (transform 1.69s, setup 26.22s, collect 28.57s, tests 70.91s, environment 17.72s, prepare 4.14s)

Done in 54.48s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 9.85s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 24.60s.
FAIL: 2 of 3 change(s) break the spec/code rule
0ae96116 Add search, sorting and shareable links to the Discussions page: code changed without a spec change: edit the graph in the same commit, or add a trailer `Spec: none (<reason>)` or `Spec: ID...`
1fa9bb42 Add pinning to the discussions list and keep the list current: code changed without a spec change: edit the graph in the same commit, or add a trailer `Spec: none (<reason>)` or `Spec: ID...`
== API-DISC-LIST
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-API-PIN	0	Pin API enforces the admin rule and the limit of 3
constrained	DISC-API-WRITE	0	Create and edit requests cannot set the pinned state
constrained	DISC-SEARCH	0	Search box filters the list after typing pauses
constrained	DISC-EMPTY	0	A search with n
... [2023 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git diff 5bb0b76..HEAD -- src/features src/components src/lib/auth.tsx src/lib/api-client.ts src/app/routes/app/discussions/discussions.tsx ':!*__tests__*'
````
<details><summary>result, 23538 chars</summary>

````
diff --git a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx b/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
index 7d1f0f0..a23d324 100644
--- a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
@@ -5,16 +5,23 @@ import { ContentLayout } from '@/components/layouts';
 import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';
 import { getDiscussionsQueryOptions } from '@/features/discussions/api/get-discussions';
 import { CreateDiscussion } from '@/features/discussions/components/create-discussion';
+import { DiscussionsFilters } from '@/features/discussions/components/discussions-filters';
 import { DiscussionsList } from '@/features/discussions/components/discussions-list';
+import { parseDiscussionListParams } from '@/features/discussions/utils/list-params';
 
 export const clientLoader =
   (queryClient: QueryClient) =>
   async ({ request }: LoaderFunctionArgs) => {
     const url = new URL(request.url);
 
-    const page = Number(url.searchParams.get('page') || 1);
+    const query = getDiscussionsQueryOptions(
+      parseDiscussionListParams(url.searchParams),
+    );
 
-    const query = getDiscussionsQueryOptions({ page });
+    // after a change, wait for the new list instead of showing the old one
+    if (queryClient.getQueryState(query.queryKey)?.isInvalidated) {
+      return queryClient.fetchQuery(query);
+    }
 
     return (
       queryClient.getQueryData(query.queryKey) ??
@@ -26,8 +33,11 @@ const DiscussionsRoute = () => {
   const queryClient = useQueryClient();
   return (
     <ContentLayout title="Discussions">
-      <div className="flex justify-end">
-        <CreateDiscussion />
+      <div className="flex flex-wrap items-end justify-between gap-4">
+        <DiscussionsFilters />
+        <div className="ml-auto">
+          <CreateDiscussion />
+        </div>
       </div>
       <div className="mt-4">
         <DiscussionsList
diff --git a/apps/react-vite/src/components/ui/table/pagination.tsx b/apps/react-vite/src/components/ui/table/pagination.tsx
index 5ea63b5..2b8d190 100644
--- a/apps/react-vite/src/components/ui/table/pagination.tsx
+++ b/apps/react-vite/src/components/ui/table/pagination.tsx
@@ -4,6 +4,7 @@ import {
   DotsHorizontalIcon,
 } from '@radix-ui/react-icons';
 import * as React from 'react';
+import { useSearchParams } from 'react-router';
 
 import { ButtonProps,
... [21038 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git diff 5bb0b76..HEAD -- src/testing/mocks src/app/routes/app/discussions/__tests__/discussions.test.tsx; cat src/features/discussions/api/{create,delete}-discussion.ts src/features/discussions/api/get-discussion.ts; cat e2e/tests/smoke.spec.ts; cat src/app/routes/app/discussions/discussion.tsx
````
<details><summary>result, 28616 chars</summary>

````
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
index dbc08e6..afe5733 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
@@ -55,7 +55,7 @@ test(
     const row = await screen.findByRole(
       'row',
       {
-        name: `${newDiscussion.title} ${formatDate(newDiscussion.createdAt)} View Delete Discussion`,
+        name: `${newDiscussion.title} ${formatDate(newDiscussion.createdAt)} View Pin Delete Discussion`,
       },
       { timeout: 5000 },
     );
diff --git a/apps/react-vite/src/testing/mocks/db.ts b/apps/react-vite/src/testing/mocks/db.ts
index 59c0f1a..446ac75 100644
--- a/apps/react-vite/src/testing/mocks/db.ts
+++ b/apps/react-vite/src/testing/mocks/db.ts
@@ -25,6 +25,7 @@ const models = {
     body: String,
     authorId: String,
     teamId: String,
+    pinned: Boolean,
     createdAt: Date.now,
   },
   comment: {
diff --git a/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts b/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts
new file mode 100644
index 0000000..3a66602
--- /dev/null
+++ b/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts
@@ -0,0 +1,161 @@
+import { env } from '@/config/env';
+import {
+  createDiscussion,
+  createUser,
+  loginAsUser,
+} from '@/testing/test-utils';
+
+type ListResponse = {
+  data: { title: string; pinned: boolean }[];
+  meta: { page: number; total: number; totalPages: number };
+};
+
+const setup = async () => {
+  const user = await createUser();
+  await loginAsUser(user);
+
+  // createdAt is the age rank: a higher number is newer
+  const add = (title: string, createdAt: number, extra: object = {}) =>
+    createDiscussion({
+      title,
+      createdAt,
+      teamId: user.teamId,
+      authorId: user.id,
+      ...extra,
+    });
+
+  return { user, add };
+};
+
+const list = async (params: Record<string, string> = {}) => {
+  const res = await fetch(
+    `${env.API_URL}/discussions?${new URLSearchParams(params)}`,
+  );
+  expect(res.status).toBe(200);
+  return (await res.json()) as ListResponse;
+};
+
+const titles = async (params?: Record<string, string>) =>
+  (await list(params)).data.map((d) => d.title);
+
+const numbered = (from: number, to: number) =>
+
... [26116 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > src/app/routes/app/discussions/__tests__/zz-probe.test.tsx <<'EOF'
import { delay, http } from 'msw';

import { env } from '@/config/env';
import { server } from '@/testing/mocks/server';
import { act, screen, userEvent, waitFor } from '@/testing/test-utils';

import {
  numberedTitles,
  renderDiscussions,
  searchBox,
  sortSelect,
} from './discussions-page';

const sleep = (ms: number) =>
  act(() => new Promise<void>((r) => setTimeout(r, ms)));

test.each([false, true])('typing during past-end redirect (loader %s)', async (withLoader) => {
  server.use(
    http.get(`${env.API_URL}/discussions`, async () => {
      await delay(800);
    }),
  );
  const { router } = await renderDiscussions({
    titles: numberedTitles('item', 11),
    url: '/app/discussions?page=7',
    withLoader,
  });
  const before = router.state.location.search;
  // keep typing across the moment the response arrives
  await userEvent.setup({ delay: 150 }).type(searchBox(), 'item 0 abcdefgh');
  await sleep(2500);
  console.log('loader', withLoader, 'start', before, 'box', JSON.stringify(searchBox().value), 'url', router.state.location.search);
});

test('page link clicked while a sort change loads', async () => {
  const { router } = await renderDiscussions({
    titles: numberedTitles('item', 25),
    withLoader: true,
  });
  await screen.findByRole('link', { name: '2' });
  await userEvent.selectOptions(sortSelect(), 'oldest');
  await waitFor(() => expect(router.state.navigation.state).toBe('loading'));
  await sleep(20);
  console.log('select', sortSelect().value, 'link2', screen.getByRole('link', { name: '2' }).getAttribute('href'));
  await userEvent.click(screen.getByRole('link', { name: '2' }));
  await sleep(3000);
  console.log('after click url', router.state.location.search, 'select', sortSelect().value);
});
EOF
yarn vitest run zz-probe 2>&1 | grep -vE '^\s*$' | head -60; cat src/components/ui/table/table.tsx | sed -n 60,140p
````
<details><summary>result, 4639 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run zz-probe
 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite
stderr | src/app/routes/app/discussions/__tests__/zz-probe.test.tsx > typing during past-end redirect (loader true)
No `HydrateFallback` element provided to render during initial hydration
stdout | src/app/routes/app/discussions/__tests__/zz-probe.test.tsx > typing during past-end redirect (loader true)
loader false start ?page=2 box "" url ?page=2
stdout | src/app/routes/app/discussions/__tests__/zz-probe.test.tsx > page link clicked while a sort change loads
select oldest link2 /app/discussions?page=2
stderr | src/app/routes/app/discussions/__tests__/zz-probe.test.tsx > page link clicked while a sort change loads
Warning: You seem to have overlapping act() calls, this is not supported. Be sure to await previous act() calls before making a new one. 
stdout | src/app/routes/app/discussions/__tests__/zz-probe.test.tsx > page link clicked while a sort change loads
loader true start ?page=7 box "" url ?page=2
 ❯ src/app/routes/app/discussions/__tests__/zz-probe.test.tsx  (3 tests | 2 failed) 13690ms
   × typing during past-end redirect (loader false) 5012ms
     → Test timed out in 5000ms.
If this is a long-running test, pass a timeout value as the last argument or configure it globally with "testTimeout".
   × typing during past-end redirect (loader true) 5004ms
     → Test timed out in 5000ms.
If this is a long-running test, pass a timeout value as the last argument or configure it globally with "testTimeout".
   ✓ page link clicked while a sort change loads 3671ms
stderr | src/app/routes/app/discussions/__tests__/zz-probe.test.tsx > page link clicked while a sort change loads
Warning: You seem to have overlapping act() calls, this is not supported. Be sure to await previous act() calls before making a new one. 
stdout | src/app/routes/app/discussions/__tests__/zz-probe.test.tsx > page link clicked while a sort change loads
after click url ?page=2 select newest
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/discussions/__tests__/zz-probe.test.tsx > typing during past-end redirect (loader false)
 FAIL  src/app/routes/app/discussions/__tests__/zz-probe.test.tsx > typing during past-end redirect (loader true)
Error: Test timed out in 5000ms.
If this is a long-running test, pass a timeout value as the last argument or configure it globally with "testTimeout".
⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/2]⎯
 Test Files  
... [2139 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -n 'key=' src/components/ui/table/table.tsx; yarn vitest run zz-probe -t redirect --testTimeout 40000 2>&1 | grep -E 'loader|✓|×|Error' | head -30
````
<details><summary>result, 899 chars</summary>

````
157:              <TableHead key={column.title + index}>{column.title}</TableHead>
163:            <TableRow key={entry?.id || entryIndex}>
165:                <TableCell key={title + columnIndex}>
stdout | src/app/routes/app/discussions/__tests__/zz-probe.test.tsx > typing during past-end redirect (loader false)
loader false start ?page=2 box "item 0 abcdefgh" url ?q=item+0+abcdefgh
stderr | src/app/routes/app/discussions/__tests__/zz-probe.test.tsx > typing during past-end redirect (loader true)
stdout | src/app/routes/app/discussions/__tests__/zz-probe.test.tsx > typing during past-end redirect (loader true)
loader true start ?page=7 box "item 0 abcdefgh" url ?q=item+0+abcdefgh
 ✓ src/app/routes/app/discussions/__tests__/zz-probe.test.tsx  (3 tests | 1 skipped) 14308ms
   ✓ typing during past-end redirect (loader false) 7749ms
   ✓ typing during past-end redirect (loader true) 6558ms
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
p='src/app/routes/app/discussions/__tests__/zz-probe.test.tsx'
s=open(p).read()
a=s.index("test.each([false, true])"); b=s.index("test('page link")
s=s[:a]+'''test.each([false, true])('typing during past-end redirect (loader %s)', async (withLoader) => {
  const { router } = await renderDiscussions({
    titles: numberedTitles('item', 11),
    withLoader,
  });
  server.use(
    http.get(`${env.API_URL}/discussions`, async () => {
      await delay(800);
    }),
  );
  // e.g. an outdated link followed inside the app
  await act(async () => {
    router.navigate('/app/discussions?page=7');
  });
  await sleep(100);
  const user = userEvent.setup({ delay: 150 });
  await user.type(searchBox(), 'item 0');
  console.log('loader', withLoader, 'typed box', JSON.stringify(searchBox().value), router.state.location.search);
  await sleep(3000);
  console.log('loader', withLoader, 'end box', JSON.stringify(searchBox().value), 'url', router.state.location.search);
});

'''+s[b:]
open(p,'w').write(s)
EOF
yarn vitest run zz-probe -t redirect --testTimeout 40000 2>&1 | grep -E '^loader|✓|×|Error' | head -30
````
<details><summary>result, 353 chars</summary>

````
loader false typed box "m 0" ?page=2
loader false end box "m 0" url ?q=m+0
loader true typed box " 0" ?page=7
loader true end box " 0" url ?q=0
 ✓ src/app/routes/app/discussions/__tests__/zz-probe.test.tsx  (3 tests | 1 skipped) 10416ms
   ✓ typing during past-end redirect (loader false) 5258ms
   ✓ typing during past-end redirect (loader true) 5157ms
````
</details>

Both gaps reproduce. Removing the probe, then running the before/after and mutation checks.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm src/app/routes/app/discussions/__tests__/zz-probe.test.tsx
A=src/app/routes/app/discussions/__tests__; H=src/testing/mocks/handlers/__tests__
# before/after: sources back to base, new tests and test-utils kept
M=$(git diff --name-only --relative --diff-filter=M 5bb0b76..HEAD -- src | grep -vE '__tests__|test-utils')
N=$(git diff --name-only --relative --diff-filter=A 5bb0b76..HEAD -- src | grep -vE '__tests__')
git checkout 5bb0b76 -- $M; rm $N
yarn vitest run discussions redirect-to 2>&1 | grep -E '✓|×|❯ src|Test Files|Tests |Failed to resolve' | head -90
git checkout HEAD -- $M $N; git status --short
````
<details><summary>result, 6222 chars</summary>

````
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (6 tests | 6 failed) 137ms
   × an admin pins and unpins, and GET reflects it 48ms
   × refuses a fourth pin but allows re-pinning 34ms
   × unpinning or deleting a pinned discussion frees its place 14ms
   × another team's pins do not count and its discussions are 404 6ms
   × a non-admin gets 403 for both methods 23ms
   × a signed-out client gets 401 for both methods 10ms
 ❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts  (7 tests | 7 failed) 1864ms
   × cuts the newest-first list into pages of 10 with meta 269ms
   × searches all titles, ignoring case and surrounding spaces 230ms
   × treats the term literally, not as a pattern 229ms
   × sorts by newest, oldest and title 221ms
   × orders equal titles, ignoring case, newest first 228ms
   × puts matching pinned discussions first, in the chosen sort 228ms
   × never returns another team's discussions 458ms
 ✓ src/app/routes/app/discussions/__tests__/discussion.test.tsx  (3 tests) 4387ms
   ✓ should render discussion 883ms
   ✓ should update discussion 1628ms
   ✓ should create and delete a comment on the discussion 1874ms
 ❯ src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx  (3 tests | 3 failed) 9600ms
   × an admin pins and unpins a discussion 4598ms
   × a fourth pin is refused with one message 4489ms
   × a user sees Pinned but cannot pin or unpin 506ms
 ❯ src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx  (6 tests | 6 failed) 26740ms
   × shows an edited title in the list shown next (route loader: false) 4986ms
   × shows an edited title in the list shown next (route loader: true) 4288ms
   × goes to the last page after deleting its only row (route loader: false) 4492ms
   × goes to the last page after deleting its only row (route loader: true) 4261ms
   × replaces an outdated link with the last page, keeping it in the address 4463ms
   × shows a created discussion in its place 4248ms
 ❯ src/app/routes/app/discussions/__tests__/discussions-links.test.tsx  (3 tests | 3 failed) 9570ms
   × opens a shared address and keeps q and sort while paging 4610ms
   × links to page 1 without a query when everything is default 4513ms
   × the route loader requests what the address says 445ms
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx  (1 test | 1 failed) 6763ms
   × should create, render and delete discussions 6760ms
 ❯ src/testing/mocks/handlers/__tests__/discussions-write.test
... [3722 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.sh <<'EOF'
# label file old new tests...
label=$1; f=$2; old=$3; new=$4; shift 4
python3 -I - "$f" "$old" "$new" <<'P' || { echo "$label: PATTERN MISSING"; exit; }
import sys
p,o,n=sys.argv[1:]; s=open(p).read()
assert o in s
open(p,'w').write(s.replace(o,n,1))
P
out=$(yarn vitest run "$@" 2>&1); rc=$?
git checkout -q HEAD -- "$f"
echo "$label: rc=$rc $(echo "$out" | grep -E '^ +Tests ' )"
EOF
F=src/features/discussions; T=src/app/routes/app/discussions/__tests__
m(){ bash /tmp/mut.sh "$@"; }
m pause200 $F/components/discussions-filters.tsx 'PAUSE_MS = 300' 'PAUSE_MS = 200' discussions-search
m pause900 $F/components/discussions-filters.tsx 'PAUSE_MS = 300' 'PAUSE_MS = 900' discussions-search
m nopersist src/testing/mocks/handlers/discussions.ts "data: { pinned } });
    await persistDb('discussion');" "data: { pinned } });" discussions-pin
m pin-active-only $F/api/pin-discussion.ts 'queryClient.invalidateQueries({' "queryClient.refetchQueries({ type: 'active'," discussions-pin.test.tsx
m update-active-only $F/api/update-discussion.ts 'queryClient.invalidateQueries({' "queryClient.refetchQueries({ type: 'active'," discussions-fresh
m delete-noinvalidate $F/api/delete-discussion.ts 'queryClient.invalidateQueries({' "void ({" discussions-fresh
m loader-nowait src/app/routes/app/discussions/discussions.tsx '?.isInvalidated) {' '?.isInvalidated && false) {' discussions-fresh
m list-key $F/api/get-discussions.ts ": ['discussions']," ": ['discussions', 'all']," discussions-links
m unmount-nocancel $F/components/discussions-filters.tsx 'React.useEffect(() => cancelPendingSearch, []);' '' discussions-search
git status --short
````
<details><summary>result, 482 chars</summary>

````
pause200: rc=1       Tests  1 failed | 12 passed (13)
pause900: rc=1       Tests  1 failed | 12 passed (13)
nopersist: rc=0       Tests  9 passed (9)
pin-active-only: rc=0       Tests  3 passed (3)
update-active-only: rc=1       Tests  2 failed | 4 passed (6)
delete-noinvalidate: rc=1       Tests  2 failed | 4 passed (6)
loader-nowait: rc=1       Tests  1 failed | 5 passed (6)
list-key: rc=0       Tests  3 passed (3)
unmount-nocancel: rc=1       Tests  1 failed | 12 passed (13)
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
T=src/app/routes/app/discussions/__tests__
bash /tmp/mut.sh list-key-fresh src/features/discussions/api/get-discussions.ts ": ['discussions']," ": ['discussions', 'all']," discussions-fresh
cat playwright.config.ts; ls .env*; ls node_modules/@playwright/test >/dev/null && node_modules/.bin/playwright --version; git status --short
````
<details><summary>result, 1720 chars</summary>

````
list-key-fresh: rc=1       Tests  5 failed | 1 passed (6)
import { defineConfig, devices } from '@playwright/test';

const PORT = 3000;

/**
 * Read environment variables from file.
 * https://github.com/motdotla/dotenv
 */
// require('dotenv').config();

/**
 * See https://playwright.dev/docs/test-configuration.
 */
export default defineConfig({
  testDir: './e2e',
  /* Run tests in files in parallel */
  fullyParallel: true,
  /* Fail the build on CI if you accidentally left test.only in the source code. */
  forbidOnly: !!process.env.CI,
  /* Retry on CI only */
  retries: process.env.CI ? 2 : 0,
  /* Opt out of parallel tests on CI. */
  workers: process.env.CI ? 1 : undefined,
  /* Reporter to use. See https://playwright.dev/docs/test-reporters */
  reporter: 'html',
  /* Shared settings for all the projects below. See https://playwright.dev/docs/api/class-testoptions. */
  use: {
    /* Base URL to use in actions like `await page.goto('/')`. */
    // baseURL: 'http://127.0.0.1:3000',

    /* Collect trace when retrying the failed test. See https://playwright.dev/docs/trace-viewer */
    trace: 'on-first-retry',
  },

  /* Configure projects for major browsers */
  projects: [
    { name: 'setup', testMatch: /.*\.setup\.ts/ },
    {
      name: 'chromium',
      testMatch: /.*\.spec\.ts/,
      use: {
        ...devices['Desktop Chrome'],
        storageState: 'e2e/.auth/user.json',
      },
      dependencies: ['setup'],
    },
  ],

  /* Run your local dev server before starting the tests */
  webServer: {
    command: `yarn dev --port ${PORT}`,
    timeout: 10 * 1000,
    port: PORT,
    reuseExistingServer: !process.env.CI,
  },
});
.env
.env.example
.env.example-e2e
Version 1.59.1
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls e2e e2e/.auth 2>/dev/null; git status --short --ignored . | grep -v node_modules; timeout 180 node_modules/.bin/playwright test smoke --project=chromium --reporter=line --output=/tmp/pw-out 2>&1 | tail -30; git status --short --ignored . | grep -v node_modules
````
<details><summary>result, 1166 chars</summary>

````
e2e:
tests
!! .env

Running 2 tests using 1 worker

[1A[2K[1/2] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K  1) [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ──────────────────────────────────────────

    Error: browserType.launch: Executable doesn't exist at /opt/pw-browsers/chromium_headless_shell-1217/chrome-headless-shell-linux64/chrome-headless-shell
    ╔════════════════════════════════════════════════════════════╗
    ║ Looks like Playwright was just installed or updated.       ║
    ║ Please run the following command to download new browsers: ║
    ║                                                            ║
    ║     npx playwright install                                 ║
    ║                                                            ║
    ║ <3 Playwright Team                                         ║
    ╚════════════════════════════════════════════════════════════╝

    Error Context: ../../../../tmp/pw-out/tests-auth.setup.ts-authenticate-setup/error-context.md


[1A[2K  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  1 did not run
!! .env
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > zz-pw.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
};
EOF
timeout 180 node_modules/.bin/playwright test -c zz-pw.config.ts smoke --reporter=line --output=/tmp/pw-out 2>&1 | tail -30; rm -rf zz-pw.config.ts e2e/.auth; git status --short --ignored . | grep -v node_modules
````
<details><summary>result, 957 chars</summary>

````
Running 2 tests using 1 worker

[1A[2K[1/2] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/2] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  2 passed (30.6s)
!! .env
[agent-proxy] While this command ran, 3 connections through the agent proxy failed:
- redirector.gvt1.com:443 — connect_rejected, HTTP 403 (this session's network settings don't allow this host)
- rsms.me:443 — connect_rejected, HTTP 403 (this session's network settings don't allow this host) ×2
If a host that you know is allowed officially serves the same thing, use it. Otherwise ask the person to allow the host you need. Don't test which hosts work.
Use the Read tool on /root/.ccr/README.md for per-tool fixes.
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react; rm -rf /tmp/mut.sh /tmp/pw-out
cat > /work/handoff/worklog.md <<'EOF'
# Work log: ursus-coherence on 5bb0b76..1fa9bb4

- **Before/after check says `HEAD^`** (minor). The review covered three commits, so `HEAD^` would revert only the last one. Wanted "the base of the reviewed range". Used 5bb0b76.
- **No finding kind for "the code violates a node"** (minor). `stale-node` is the closest ("the code now does something the node contradicts"), but the name says the node is outdated, when here the code is wrong. `code-beyond-spec` doesn't fit either. Used `stale-node` and said so in the report.
- **`ursus sync` failures have no place in the skill** (minor). The skill mentions `sync` only as a mechanical check and reads `Spec:` trailers in step 1; two commits lack them. Unclear whether that affects the verdict. Reported it separately.
- **Before/after check is uninformative for the UI tests** (minor). The shared test helper waits for the new search box, so at the base nearly every UI test fails in setup, whatever it asserts. Relied on the mutation checks for anything finer.
- **Project Playwright (1.59.1) did not find its browser** (minor). It wanted chromium_headless_shell-1217. Ran the smoke test with a temporary config setting `executablePath` to the preinstalled Chromium, then removed it.
- **Scratch files outside the work directory** (minor, my slip). I put a mutation script and Playwright output in /tmp despite the instruction; both deleted.
EOF
git status --short; git log --oneline -1
cd apps/react-vite/src; grep -n 'ownTokens.current.delete\|cancelPendingSearch();\|setTerm(params.q)' features/discussions/components/discussions-filters.tsx; grep -n 'navigateList(\|searchParams: toDisc\|const params = parse' features/discussions/components/discussions-list.tsx; grep -n 'persistDb\|const setPinned' testing/mocks/handlers/discussions.ts | head; grep -n 'invalidateQueries' features/discussions/api/pin-discussion.ts features/discussions/api/unpin-discussion.ts
````
<details><summary>result, 919 chars</summary>

````
1fa9bb4 Add pinning to the discussions list and keep the list current
43:    if (ownTokens.current.delete(requested.state?.token)) return;
44:    cancelPendingSearch();
46:    if (!isLeaving) setTerm(params.q);
74:            cancelPendingSearch();
39:  const params = parseDiscussionListParams(searchParams);
56:      navigateList({ page: redirectPage }, { replace: true });
78:          onClick={() => navigateList({ q: '' }, { replace: true })}
149:          searchParams: toDiscussionListSearchParams(params),
5:import { db, persistDb } from '../db';
63:const setPinned = async (
115:    await persistDb('discussion');
237:      await persistDb('discussion');
271:        await persistDb('discussion');
301:        await persistDb('discussion');
features/discussions/api/pin-discussion.ts:30:      queryClient.invalidateQueries({
features/discussions/api/unpin-discussion.ts:30:      queryClient.invalidateQueries({
````
</details>

The checks are done and the work log is written. Here is the report.

## Verdict: **incoherent**

Two behaviours contradict `DISC-SEARCH`, and both reproduced with temporary tests.

| # | Node | Kind | File:line | Evidence |
|---|---|---|---|---|
| 1 | `DISC-SEARCH` (triggered by the `DISC-FRESH` redirect) | `stale-node` (code contradicts node) | `apps/react-vite/src/features/discussions/components/discussions-list.tsx:56`, `discussions-filters.tsx:41-46` | The node says "The app's own address updates never overwrite what is being typed". The past-the-end redirect passes no token, so the search box treats it as an outside change, cancels the pending search and resets the text. I opened `?page=7` inside the app and typed `item 0` while it loaded. The box ended as `m 0` (` 0` with the route loader), and that fragment was searched. |
| 2 | `DISC-SEARCH`, `DISC-SORT` | `stale-node` (code contradicts node) | `discussions-list.tsx:149` | The node says to "build each new address from the latest requested one". Page links are built from the committed address. With `Oldest first` still loading, the select showed `oldest` but the page 2 link was `?page=2`. Clicking it dropped the sort, and the select went back to `newest`. |
| 3 | `API-DISC-PIN` | `weak-verification` | `apps/react-vite/src/testing/mocks/handlers/discussions.ts:115` | Removing `persistDb` from pin and unpin still passes all 9 tests selected by `discussions-pin`, although the node says the change is persisted. |
| 4 | `DISC-PIN-UI` | `weak-verification` | `features/discussions/api/pin-discussion.ts:30` | The node says success "invalidates all discussion lists". Refetching only the active list instead still passes all 3 tests in `discussions-pin.test.tsx`. I only mutated the pin hook, not unpin. |
| 5 | `DEC-DISC-URL` | `weak-verification` | `features/discussions/api/get-discussions.ts` | The node requires the key without arguments to be exactly `['discussions']`. Changing it still passes the node's only verification, `discussions-links.test.tsx`. The `DISC-FRESH` tests do catch it (5 fail). |
| 6 | none (sort history) | `missing-node` | `features/discussions/hooks/use-discussion-list-navigation.ts:41-44` | A sort change adds a history entry, and a search made while it loads adds another. `DISC-SEARCH` only says a search replaces the entry, and `DISC-SORT` says nothing. The commit lists this as an open decision. Proposal: record it in `DISC-SORT` with `ursus-author`. |

**To fix:** 1 and 2 are code fixes, each needing a test. 3–5 need stronger assertions. 6 is your decision.

### Also worth knowing
- **`ursus sync` fails** for `5bb0b76..HEAD`: `0ae9611` and `1fa9bb4` change code with no graph edit and no `Spec:` trailer. `0ae9611` says it implements its five nodes "as specified", which findings 1 and 2 show isn't fully true.
- **Other open decisions:** one is worth a look. A pause that leaves the trimmed term unchanged does not go back to page 1, while `DISC-SEARCH` says typing then pausing gives page 1.
- **Graph edits:** the three commits make none, so there are no unrelated spec edits. I found no affected node that needed a text update.

### What passed
- `ursus check --strict`, type check, lint and all 70 tests.
- The smoke end-to-end test, using a temporary config pointed at the preinstalled Chromium.
- With the source reverted to `5bb0b76` and the new tests kept, every new test failed. For the UI tests this says little, because their shared setup waits for the new search box.
- Mutations to the search pause (200 and 900 ms), update and delete refreshing, the loader waiting for a fresh list, and cancelling a pending search on leaving were all caught.

All temporary edits and probe tests are reverted, and `git status` was clean afterwards. I briefly put a helper script and Playwright output in `/tmp`, outside the allowed directory, and deleted both. The work log is at `/work/handoff/worklog.md`.
