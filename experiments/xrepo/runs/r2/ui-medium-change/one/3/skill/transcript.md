# 3 / skill


**1. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-coherence/SKILL.md; ls /opt/ursus/docs specgraph; git status --short; git log --oneline 1d94e8e..HEAD; git diff --stat 1d94e8e..HEAD; ls /work/handoff
````
<details><summary>result, 5563 chars</summary>

````
---
name: ursus-coherence
description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
---

# Is the change coherent with the spec?

Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Report only: commit nothing. Change code for a check in a temporary copy or restore it at once.

1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, ids in commit messages and changed tests, and nodes whose `verification` runs a changed test. The rules and contracts that `context` shows for them are in scope too when the change carries them out. With no node at all, say so: a behaviour change with no node is a finding.
2. **Context.** `ursus context ID...` with all touched nodes; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding. For a node the change removes or renames, run `affected` in a checkout of the base, and search the graph and the repository for the old id.
3. **Judge**, per touched node and for the diff as a whole:
    - `contradicts-node`: the code does not do what a node says. Fix the code.
    - `stale-node`: the code is right and the node no longer says so, or two nodes contradict each other. Fix the graph.
    - `unrecorded-decision`: a choice others can notice stands only in the commit message or the code.
    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
    - `code-beyond-spec`: the code does more than the nodes allow.
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (docs `minimalism.md#2-executable-verification`). Judge each touched node's verification by reading what it runs against the code (every entry of `asserts` needs a test that covers it) and, for a node the code change claims to implement, by the before/after check: with the source files reverted to the base of the range and the new tests kept, the verification must fail (an import error for code that did not exist shows nothing); and by a mutation check for each property the node states (whole words, ordering, a 
... [3063 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; git log --format='%H %an%n%B' 1d94e8e..HEAD; git diff 1d94e8e..HEAD -- specgraph
````
<details><summary>result, 23247 chars</summary>

````
85590f75dc0db95a14b937622e3e53834ca4a68c Dev
Make pins personal

Everyone signed in can pin any discussion of their team, without a limit.
A pin changes only its owner's list. Pins are stored in their own mock
model; shared pins in stored data become pins of the team's admins.
Deleting a discussion removes its pins, and signing out drops cached
answers so that the next person does not see them.

Open decisions:
- Sign-out drops every cached query but the user; alternative: only discussions, or the user id in the query keys (DISC-PIN-SWITCH)
- A line above the table says pins are personal; alternative: other wording or a tooltip (DISC-PIN-UI)
- Carried-over pins go to the admins stored at upgrade time; a team without an admin loses them (DISC-PIN-CARRY)
- POST, PATCH and DELETE of a discussion also answer `pinned` for the person asking; alternative: omit it there (API-DISC-LIST)

diff --git a/specgraph/graph.json b/specgraph/graph.json
index bbb413c..689eba0 100644
--- a/specgraph/graph.json
+++ b/specgraph/graph.json
@@ -85,6 +85,21 @@
       "id": "DISC-FRESH",
       "path": "nodes/behaviors/DISC-FRESH.json",
       "expectedType": "behavior"
+    },
+    {
+      "id": "DISC-PIN-DELETE",
+      "path": "nodes/behaviors/DISC-PIN-DELETE.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "DISC-PIN-CARRY",
+      "path": "nodes/behaviors/DISC-PIN-CARRY.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "DISC-PIN-SWITCH",
+      "path": "nodes/behaviors/DISC-PIN-SWITCH.json",
+      "expectedType": "behavior"
     }
   ]
 }
diff --git a/specgraph/nodes/api_contracts/API-DISC-LIST.json b/specgraph/nodes/api_contracts/API-DISC-LIST.json
index b471568..877cb60 100644
--- a/specgraph/nodes/api_contracts/API-DISC-LIST.json
+++ b/specgraph/nodes/api_contracts/API-DISC-LIST.json
@@ -3,7 +3,7 @@
   "id": "API-DISC-LIST",
   "type": "api_contract",
   "title": "GET /discussions with search, sort and page",
-  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` nex
... [20747 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; git diff 1d94e8e..HEAD -- apps ':!*__tests__*'
````
<details><summary>result, 16666 chars</summary>

````
diff --git a/apps/react-vite/src/features/discussions/components/discussions-list.tsx b/apps/react-vite/src/features/discussions/components/discussions-list.tsx
index 09414b9..0f32759 100644
--- a/apps/react-vite/src/features/discussions/components/discussions-list.tsx
+++ b/apps/react-vite/src/features/discussions/components/discussions-list.tsx
@@ -84,71 +84,78 @@ export const DiscussionsList = ({
   }
 
   return (
-    <Table
-      data={discussions}
-      columns={[
-        {
-          title: 'Title',
-          field: 'title',
-          Cell({ entry: { title, pinned } }) {
-            return (
-              <>
-                <span>{title}</span>
-                {pinned && (
-                  <span className="ml-2 rounded-md bg-secondary px-2 py-0.5 text-xs font-medium text-secondary-foreground">
-                    Pinned
-                  </span>
-                )}
-              </>
-            );
+    <>
+      {discussions.length > 0 && (
+        <p className="mb-2 text-sm text-muted-foreground">
+          Pins are personal: they only change your own list.
+        </p>
+      )}
+      <Table
+        data={discussions}
+        columns={[
+          {
+            title: 'Title',
+            field: 'title',
+            Cell({ entry: { title, pinned } }) {
+              return (
+                <>
+                  <span>{title}</span>
+                  {pinned && (
+                    <span className="ml-2 rounded-md bg-secondary px-2 py-0.5 text-xs font-medium text-secondary-foreground">
+                      Pinned
+                    </span>
+                  )}
+                </>
+              );
+            },
           },
-        },
-        {
-          title: 'Created At',
-          field: 'createdAt',
-          Cell({ entry: { createdAt } }) {
-            return <span>{formatDate(createdAt)}</span>;
+          {
+            title: 'Created At',
+            field: 'createdAt',
+            Cell({ entry: { createdAt } }) {
+              return <span>{formatDate(createdAt)}</span>;
+            },
           },
-        },
-        {
-          title: '',
-          field: 'id',
-          Cell({ entry: { id } }) {
-            return (
-              <Link
-                onMouseEnter={() => {
-                  // Prefetch the discussion data when the user hovers over the link
-                  queryClient.prefetchQuery(getDiscussionQueryOptions(id));
-                  onDiscussionPrefetch?.(id)
... [14166 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; cat /opt/ursus/docs/minimalism.md /opt/ursus/docs/cli.md; ursus context --help; ursus affected --help
````
<details><summary>result, 19095 chars</summary>

````
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance; [`ursus lint`](cli.md#lint) reports some of them (redundant edges, near-duplicates, stale pins, components).

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects, with whatever the project's test runner offers (for example `pytest --collect-only`, `vitest list -t T`, `cargo test -- --list FILTER`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it has `asserts` that no test it runs covers;
- it exercises something nearby (a build, a different case) instead of the stated outcome;
- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail), then restore the code. If it fails only because the code did not exist yet (an import or compile error), this says nothing, and only the next check does;
- it does not pin a property the node states (whole words, an ordering, a bound, c
... [16595 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react; G="DISC DISC-API-LIST DISC-API-PIN DISC-API-WRITE DISC-PIN-CARRY DISC-PIN-DELETE DISC-PIN-SWITCH DISC-PIN-UI DOM-DISC-LIST DOM-DISC-PIN API-DISC-LIST API-DISC-PIN"; ursus context $G; for n in $G; do echo "== $n"; ursus affected $n; done; ursus check --strict; ursus lint; ursus sync 1d94e8e..HEAD --code apps/
````
<details><summary>result, 21126 chars</summary>

````
# DISC [feature]: Find and pin discussions

{
  "description": "Search, sort, linkable list state and personal pins on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend."
}

Rules: POL-DISC-CODE [direct]
Contains: API-DISC-LIST (GET /discussions with search, sort and page), API-DISC-PIN (Pin and unpin endpoints), DEC-DISC-URL (The address holds the list state), DISC-API-LIST (List API searches, sorts and pages the team's discussions), DISC-API-PIN (Pin API keeps each person's pins apart, without a limit), DISC-API-WRITE (Create and edit requests cannot set the pinned state), DISC-EMPTY (A search with no matches offers to clear it), DISC-FRESH (The list is current after create, edit and delete), DISC-LINK-LOGIN (A shared link survives signing in), DISC-LINKS (A shared address opens the same view and paging keeps it), DISC-PIN-CARRY (Stored shared pins become pins of the team's admins), DISC-PIN-DELETE (Deleting a discussion removes its pins), DISC-PIN-SWITCH (The next person to sign in sees nothing of the previous pins), DISC-PIN-UI (Everyone pins and unpins from their own list), DISC-SEARCH (Search box filters the list after typing pauses), DISC-SORT (Sort select orders the list), DOM-DISC-LIST (Discussion list: matching, ordering and paging), DOM-DISC-PIN (Pinned discussion)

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
        "a discussion pinned by the person asking that is last in the sort comes first on page 1 and is absent when it does not match",
        "total and totalPages count matches",
        "another team's discussions never appear",
   
... [18626 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; cat behaviors/DISC-{SEARCH,SORT,EMPTY,LINKS,FRESH,LINK-LOGIN}.json; cd /work/bulletproof-react/apps/react-vite; git grep -nE -i 'pinned|at most 3|MAX_PINNED' -- . ':!src/testing' ':!src/features/discussions'; git grep -n -E 'useLogout|logout|authenticated-user' -- src e2e; cat src/lib/auth.tsx; cat src/testing/mocks/db.ts; cat src/testing/mocks/handlers/discussions.ts; ls mock-server.ts e2e/tests; grep -rn 'users' src/testing/mocks/handlers/users.ts | head -30
````
<details><summary>result, 28964 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DISC-SEARCH",
  "type": "behavior",
  "title": "Search box filters the list after typing pauses",
  "expectation": "When the user types in the search box above the list and pauses for 300 ms, the address gets q and page 1, and the list shows the discussions the API returns for it.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-search.test.tsx",
      "asserts": [
        "assert with a request listener on the msw server: typing a whole word yields exactly one GET /discussions carrying q, with the full word",
        "only matching rows show, including one that was on page 2",
        "starting on ?page=2 the search drops page",
        "the input keeps focus and its value",
        "a whitespace-only term gives no q",
        "typing replaces the history entry",
        "typing then changing the sort within 300 ms ends with both in the address, also on a test router that has the route clientLoader attached",
        "on that router a trailing space typed while loading stays",
        "leaving the page within 300 ms is not undone",
        "an address changed from outside updates the box"
      ]
    }
  ],
  "constraints": [
    "A text or search input with a visible label exactly `Search discussions`.",
    "No request is made per keystroke: typing a word without pausing produces one list request, for the whole word. Decided for the owner: the pause is 300 ms.",
    "The term is trimmed for q; a whitespace-only box means no q.",
    "Decided for the owner: a change of search replaces the history entry, so Back does not step through partial terms.",
    "The box keeps focus and the typed text while results load (the list's loading spinner must not unmount it). The app's own address updates never overwrite what is being typed, including a trailing space. When the address changes otherwise (Back, a link, opening a shared link, the Discussions nav link) the box shows that q.",
    "A pause still pending when the user leaves the page is dropped: it must not navigate back.",
    "A search still pending when the sort changes must not undo the sort, and vice versa: the address ends up with both.",
    "In the app the route clientLoader fetches before the address changes (up to 1 s with the mock), and until then `useSearchParams` still returns the old values. Typing and sorting must survive that window:
... [26464 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx app/routes/app/discussions/__tests__/discussions-pin.test.tsx testing/mocks/__tests__/db-pin-migration.test.ts testing/mocks/handlers/__tests__/discussions-pin.test.ts; git diff 1d94e8e..HEAD -- testing/mocks/handlers/__tests__/discussions-{list,write}.test.ts
````
<details><summary>result, 17370 chars</summary>

````
import { useState } from 'react';

import { useLogin, useLogout, useUser } from '@/lib/auth';
import {
  createDiscussion,
  createPin,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
} from '@/testing/test-utils';

import DiscussionsRoute, { clientLoader } from '../discussions';

import { rowTitles } from './discussions-page';

// signs one person out and another in without reloading the page
const Session = ({ next }: { next: { email: string; password: string } }) => {
  const user = useUser();
  const logout = useLogout();
  const login = useLogin();
  const [showList, setShowList] = useState(true);

  if (!user.data) {
    return <button onClick={() => login.mutate(next)}>Sign in as next</button>;
  }

  return (
    <>
      <button
        onClick={() => {
          setShowList(login.isSuccess);
          logout.mutate({});
        }}
      >
        Sign out
      </button>
      {login.isSuccess && (
        <button onClick={() => setShowList(true)}>Show list</button>
      )}
      {showList && <DiscussionsRoute />}
    </>
  );
};

test('the next person to sign in does not see the previous pins', async () => {
  const first = await createUser();
  const next = await createUser({ teamId: first.teamId });
  for (const [index, title] of ['Older', 'Newer'].entries()) {
    const { id } = await createDiscussion({
      title,
      teamId: first.teamId,
      authorId: first.id,
      createdAt: new Date(2024, 0, 1).getTime() + index * 60_000,
    });
    if (title === 'Older') await createPin(first.id, id);
  }

  await renderApp(<Session next={next} />, { user: first, clientLoader });
  await waitFor(() => expect(rowTitles()).toEqual(['OlderPinned', 'Newer']));

  await userEvent.click(screen.getByRole('button', { name: 'Sign out' }));
  await userEvent.click(
    await screen.findByRole('button', { name: 'Sign in as next' }),
  );
  await userEvent.click(
    await screen.findByRole('button', { name: 'Show list' }),
  );

  // nothing of the old list, not even for a moment
  expect(rowTitles()).not.toContain('OlderPinned');
  await waitFor(() => expect(rowTitles()).toEqual(['Newer', 'Older']));
});
import { delay, http } from 'msw';

import { env } from '@/config/env';
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  createPin,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';

import DiscussionsRoute from '../discussions';

import { renderDiscussions, r
... [14870 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/users.ts testing/mocks/handlers/auth.ts testing/mocks/handlers/teams.ts testing/test-utils.tsx features/discussions/api/{pin,unpin,delete}-discussion.ts app/routes/app/discussions/discussions.tsx lib/api-client.ts components/layouts/dashboard-layout.tsx features/discussions/components/discussion-view.tsx
````
<details><summary>result, 24500 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
} from '../utils';

type ProfileBody = {
  email: string;
  firstName: string;
  lastName: string;
  bio: string;
};

export const usersHandlers = [
  http.get(`${env.API_URL}/users`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const result = db.user
        .findMany({
          where: {
            teamId: {
              equals: user?.teamId,
            },
          },
        })
        .map(sanitizeUser);

      return HttpResponse.json({ data: result });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.patch(`${env.API_URL}/users/profile`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const data = (await request.json()) as ProfileBody;
      const result = db.user.update({
        where: {
          id: {
            equals: user?.id,
          },
        },
        data,
      });
      await persistDb('user');
      return HttpResponse.json(result);
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.delete(`${env.API_URL}/users/:userId`, async ({ cookies, params }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const userId = params.userId as string;
      requireAdmin(user);
      const result = db.user.delete({
        where: {
          id: {
            equals: userId,
          },
          teamId: {
            equals: user?.teamId,
          },
        },
      });
      await persistDb('user');
      return HttpResponse.json(result);
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),
];
import Cookies from 'js-cookie'
... [22000 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run 2>&1 | tail -25; yarn check-types 2>&1 | tail -5; yarn lint 2>&1 | tail -5; cat mock-server.ts; grep -rn initializeDb src --include=*.ts* | grep -v __tests__; cat e2e/tests/smoke.spec.ts; cat node_modules/react-query-auth/dist/index.js | head -60; cat package.json | head -30; git -C ../.. grep -niE 'pins?\b' -- '*.md' | head; git -C ../.. status --short
````
<details><summary>result, 9777 chars</summary>

````
   ✓ offers to clear a search without matches and keeps the sort 783ms
   ✓ does not show the message while the results load 678ms
   ✓ shows the plain empty state without a search 457ms
   ✓ does not show the message on a page past the end of the matches 667ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 115ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 104ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 1981ms
   ✓ orders the list by the chosen option and writes it to the address 1547ms
   ✓ labels the select from beside it 433ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 477ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 20ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 106ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 17ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 773ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 772ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 30ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 599ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 598ms

 Test Files  24 passed (24)
      Tests  75 passed (75)
   Start at  20:59:20
   Duration  26.64s (transform 544ms, setup 6.72s, collect 6.49s, tests 56.49s, environment 5.00s, prepare 979ms)

Done in 26.89s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 3.44s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 8.60s.
import { createMiddleware } from '@mswjs/http-middleware';
import cors from 'cors';
import express from 'express';
import logger from 'pino-http';

import { env } from './src/config/env';
import { initializeDb } from './src/testing/mocks/db';
import { handlers } from './src/testing/mocks/handlers';

const app = express();

app.use(
  cors({
    origin: env.APP_URL,
    credentials: true,
  }),
);

app.use(express.json());
app.use(logger());
app.use(createMiddleware(...handlers));

initializeDb().then(() => {
  console.log('Mock DB initialized');
  app.listen(env.APP_MOCK_API_PORT, () => {
    console.log(
      `Mock API server started at http://localhost:${env.APP_MOCK_API_PORT}`,
    );
  });
});
src/testing/mocks/index.ts:6:    const { initializeDb } = await import('./db');
src/testing/moc
... [7277 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess,sys,re
T={'list':'src/testing/mocks/handlers/__tests__/discussions-list.test.ts','pin':'src/testing/mocks/handlers/__tests__/discussions-pin.test.ts','write':'src/testing/mocks/handlers/__tests__/discussions-write.test.ts','mig':'src/testing/mocks/__tests__/db-pin-migration.test.ts','ui':'src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx','sess':'src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx'}
H='src/testing/mocks/handlers/discussions.ts';D='src/testing/mocks/db.ts';A='src/lib/auth.tsx';L='src/features/discussions/components/discussions-list.tsx';P='src/features/discussions/components/pin-discussion.tsx'
M=[
('list-global-sort',H,"const pinnedIds = findPinnedIds(user!.id);","const pinnedIds = new Set(db.pin.getAll().map((p) => p.discussionId));",['list']),
('list-no-pin-first',H,"Number(pinnedIds.has(b.id)) - Number(pinnedIds.has(a.id)) ||","",['list']),
('list-pinned-flag',H,"pinned: pinnedIds.has(discussion.id),","pinned: false,",['list','pin']),
('limit3',H,"if (pinned) {\n        db.pin.create","if (pinned && findPinnedIds(user.id).size < 3) {\n        db.pin.create",['pin','ui']),
('unpin-all-users',H,"db.pin.deleteMany({ where });","db.pin.deleteMany({ where: { discussionId: where.discussionId } });",['pin']),
('pin-not-idempotent',H,"pinned !== Boolean(db.pin.findFirst({ where }))","true",['pin']),
('pin-no-team',H,"teamId: {\n          equals: user.teamId,\n        },\n      },\n    });","},\n    });",['pin']),
('pin-no-persist',H,"await persistDb('pin');\n    }\n    return","}\n    return",['pin']),
('del-no-persist',H,"});\n          await persistDb('pin');","});",['pin']),
('del-all-pins',H,"where: { discussionId: { equals: discussionId } },","where: {},",['pin']),
('del-none',H,"db.pin.deleteMany({\n            where: { discussionId: { equals: discussionId } },\n          });","",['pin']),
('write-teamid',H,"const pickWritableFields = ({ title, body }: DiscussionBody) => ({","const pickWritableFields = ({ title, body, ...rest }: any) => ({\n  ...(({ pinned: _p, ...o }) => o)(rest),",['write']),
('getone-nopinned',H,"...withPinned(discussion, user!.id),","...discussion,",['pin','list','write']),
('mig-all-users',D,"user.role === 'ADMIN',","true,",['mig']),
('mig-any-team',D,".filter((admin) => admin.teamId === discussion.teamId)","",['mig']),
('mig-no-writeback',D,"await storeDb(JSON.stringify(migrated));","",['mig']),
('mig-browser-only',D,"if (!discussions.some(","if (typeof window === 'undefined' || !discussions.some(",['mig']),
('switch-only-discussions',A,"query.queryKey[0] !== USER_KEY","query.queryKey[0] === 'discussions'",['sess']),
('switch-none',A,"queryClient.removeQueries(","void (",['sess']),
('ui-note-always',L,"{discussions.length > 0 && (","{true && (",['ui']),
('ui-no-loading',P,"isLoading={mutation.isPending}","",['ui']),
('ui-second-notif',P,"const label = pinned ? 'Unpin' : 'Pin';","cons
... [1621 more characters]
````
<details><summary>result, 6977 chars</summary>

````
list-global-sort list FAILED ['❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts  (8 tests | 1 failed) 5739ms', "× other people's pins change neither the order nor `pinned` 209ms", 'Tests  1 failed | 7 passed (8)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯']
list-no-pin-first list FAILED ['❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts  (8 tests | 1 failed) 4952ms', '× puts matching pinned discussions first, in the chosen sort 212ms', 'Tests  1 failed | 7 passed (8)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯']
list-pinned-flag list PASSED 
list-pinned-flag pin FAILED ['❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (7 tests | 1 failed) 7246ms', '× there is no limit 2709ms', 'Tests  1 failed | 6 passed (7)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯']
limit3 pin FAILED ['❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (7 tests | 1 failed) 7227ms', '× there is no limit 2675ms', 'Tests  1 failed | 6 passed (7)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯']
limit3 ui FAILED ['❯ src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx  (3 tests | 1 failed) 5345ms', '× there is no limit 2793ms', 'Tests  1 failed | 2 passed (3)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯']
unpin-all-users pin FAILED ['❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (7 tests | 1 failed) 6805ms', '× a pin counts only for the person who set it 621ms', 'Tests  1 failed | 6 passed (7)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯']
pin-not-idempotent pin FAILED ['❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (7 tests | 2 failed) 5590ms', '× a signed-in USER pins and unpins, and GET reflects it 444ms', '× a signed-in ADMIN pins and unpins, and GET reflects it 417ms', 'Tests  2 failed | 5 passed (7)']
pin-no-team pin FAILED ['❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (7 tests | 1 failed) 6998ms', "× another team's discussion is 404 for both methods 209ms", 'Tests  1 failed | 6 passed (7)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯']
pin-no-persist pin PASSED 
del-no-persist pin PASSED 
del-all-pins pin FAILED ['❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (7 tests | 1 failed) 7184ms', '× deleting a discussion removes the pins of everyone, and only its pins 208ms', 'Tests  1 failed | 6 passed (7)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯']
del-none pin FAILED ['❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (7 tests | 1 failed) 7203ms', '× deleting a discussion removes the pins of everyone, and only its 
... [4477 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls -a; cat .env 2>/dev/null; git check-ignore -v .env mocked-db.json; npm root -g; grep -n -E "logout|redirectTo" src/app/routes/auth/login.tsx src/components/layouts/auth-layout.tsx | head; grep -n -E "Email|Password|Log in" src/features/auth/components/login-form.tsx
````
<details><summary>result, 1135 chars</summary>

````
.
..
.env
.env.example
.env.example-e2e
.eslintrc.cjs
.gitignore
.prettierignore
.prettierrc
.storybook
.vscode
README.md
__mocks__
e2e
generators
index.html
mock-server.ts
node_modules
package.json
playwright.config.ts
plopfile.cjs
postcss.config.cjs
public
src
tailwind.config.cjs
tsconfig.json
vite-env.d.ts
vite.config.ts
yarn.lock
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueapps/react-vite/.gitignore:27:.env	.env
apps/react-vite/.gitignore:39:mocked-db.json	mocked-db.json
/opt/node22/lib/node_modules
src/app/routes/auth/login.tsx:10:  const redirectTo = searchParams.get('redirectTo');
src/app/routes/auth/login.tsx:17:            `${redirectTo ? `${redirectTo}` : paths.app.dashboard.getHref()}`,
src/components/layouts/auth-layout.tsx:19:  const redirectTo = searchParams.get('redirectTo');
src/components/layouts/auth-layout.tsx:25:      navigate(redirectTo ? redirectTo : paths.app.dashboard.getHref(), {
src/components/layouts/auth-layout.tsx:29:  }, [user.data, navigate, redirectTo]);
31:              label="Email Address"
37:              label="Password"
47:                Log in
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -n 1,30p src/testing/mocks/utils.ts; grep -n port vite.config.ts; (yarn vite --port 3000 --strictPort > /tmp/vite.log 2>&1 &); sleep 6; tail -5 /tmp/vite.log; git status --short
````
<details><summary>result, 1016 chars</summary>

````
import Cookies from 'js-cookie';
import { delay } from 'msw';

import { db } from './db';

export const encode = (obj: any) => {
  const btoa =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'binary').toString('base64')
      : window.btoa;
  return btoa(JSON.stringify(obj));
};

export const decode = (str: string) => {
  const atob =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'base64').toString('binary')
      : window.atob;
  return JSON.parse(atob(str));
};

export const hash = (str: string) => {
  let hash = 5381,
    i = str.length;

  while (i) {
    hash = (hash * 33) ^ str.charCodeAt(--i);
  }
  return String(hash >>> 0);
};
4:import react from '@vitejs/plugin-react';
5:import { defineConfig } from 'vite';
6:import viteTsconfigPaths from 'vite-tsconfig-paths';
8:export default defineConfig({
12:    port: 3000,
15:    port: 3000,

  VITE v5.2.11  ready in 144 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
````
</details>

**13. Bash** 
````
cat > /tmp/e2e.cjs <<'EOF'
const { chromium } = require('playwright');
const hash=(s)=>{let h=5381,i=s.length;while(i)h=(h*33)^s.charCodeAt(--i);return String(h>>>0)};
const u=(id,role)=>({id,firstName:id,lastName:'x',email:id+'@x.io',password:hash('password'),teamId:'t',role,bio:'',createdAt:1});
const d=(id,at,pinned)=>({id,title:id,body:'b',authorId:'ann',teamId:'t',createdAt:at,pinned});
const seed={user:[u('ann','ADMIN'),u('bob','USER')],team:[{id:'t',name:'T',description:'',createdAt:1}],discussion:[d('Old',1000,true),d('Mid',2000,false),d('New',3000,false)]};
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CH});
 const p=await b.newPage();
 const log=[];
 p.on('console',m=>{const t=m.text(); if(/discussions|auth|error/i.test(t)) log.push('console '+t.slice(0,150))});
 p.on('framenavigated',f=>{if(f===p.mainFrame())log.push('nav '+f.url())});
 p.on('load',()=>log.push('FULL LOAD'));
 await p.addInitScript(s=>{if(!localStorage.getItem('msw-db'))localStorage.setItem('msw-db',s)},JSON.stringify(seed));
 const rows=()=>p.$$eval('tbody tr',r=>r.map(x=>x.querySelector('td').textContent));
 const login=async(n)=>{await p.getByLabel('Email Address').fill(n+'@x.io');await p.getByLabel('Password').fill('password');await p.getByRole('button',{name:'Log in'}).click();await p.waitForURL(/\/app/)};
 const list=async()=>{await p.getByRole('link',{name:'Discussions'}).first().click();await p.waitForSelector('tbody tr')};
 await p.goto('http://localhost:3000/auth/login');
 await login('ann'); await list();
 console.log('ann rows (migrated):',await rows());
 await p.locator('tbody tr',{hasText:'Mid'}).getByRole('button',{name:'Pin'}).click();
 await p.waitForSelector('text=Discussion Pinned');
 console.log('ann rows:',await rows());
 console.log('stored pins:',await p.evaluate(()=>JSON.parse(localStorage.getItem('msw-db')).pin.map(x=>x.userId+':'+x.discussionId)));
 log.length=0;
 await p.getByRole('button',{name:'Open user menu'}).click();
 await p.getByRole('menuitem',{name:'Sign Out'}).click();
 await p.waitForURL(/login/); await p.waitForTimeout(3000);
 console.log('after sign out:',p.url(),log, 'errors shown:',await p.getByText('Unauthorized').count());
 await p.evaluate(()=>{window.__seen=[];new MutationObserver(()=>{for(const r of document.querySelectorAll('tbody tr')){const t=r.querySelector('td').textContent;if(t.includes('Pinned'))window.__seen.push(t)}}).observe(document.body,{subtree:true,childList:true,characterData:true})});
 log.length=0;
 await login('bob'); await list(); await p.waitForTimeout(1500);
 console.log('bob rows:',await rows(),'ever saw Pinned:',await p.evaluate(()=>window.__seen), 'reloaded:',log.includes('FULL LOAD'));
 await p.reload(); await p.waitForSelector('tbody tr'); console.log('after reload bob',await rows());
 await b.close();
})();
EOF
CH=$(ls -d /opt/pw-browsers/chromium*/chrome-linux*/chrome 2>/dev/null | head -1); CH=${CH:-/opt/pw-browsers/chromium}; cd /tmp && CH=$CH NODE_PATH=/opt/node22/li
... [38 more characters]
````
<details><summary>result (error), 4833 chars</summary>

````
Exit code 1
ann rows (migrated): [ 'OldPinned', 'New', 'Mid' ]
ann rows: [ 'OldPinned', 'New', 'Mid' ]
stored pins: [ 'ann:Old', 'ann:Mid' ]
node:internal/process/promises:394
    triggerUncaughtException(err, true /* fromPromise */);
    ^

locator.click: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByRole('button', { name: 'Open user menu' })[22m
[2m    - locator resolved to <button type="button" id="radix-:r8:" data-state="closed" aria-haspopup="menu" aria-expanded="false" class="inline-flex items-center justify-center whitespace-nowrap text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground size-9 overflow-hidden rounded-full">…</button>[22m
[2m  - attempting click action[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - <div class="p-4" role="alert" aria-label="Discussion Pinned">…</div> from <div aria-live="assertive" class="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6">…</div> subtree intercepts pointer events[22m
[2m    - retrying click action[22m
[2m    - waiting 20ms[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - <div class="p-4" role="alert" aria-label="Discussion Pinned">…</div> from <div aria-live="assertive" class="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6">…</div> subtree intercepts pointer events[22m
[2m    - retrying click action[22m
[2m      - waiting 100ms[22m
[2m    58 × waiting for element to be visible, enabled and stable[22m
[2m       - element is visible, enabled and stable[22m
[2m       - scrolling into view if needed[22m
[2m       - done scrolling[22m
[2m       - <div class="p-4" role="alert" aria-label="Discussion Pinned">…</div> from <div aria-live="assertive" class="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6">…</div> subtree intercepts pointer events[22m
[2m     - retrying click
... [2333 more characters]
````
</details>

**14. Bash** 
````
cd /tmp && sed -i "s/ log.length=0;\n await p.getByRole('button',{name:'Open user menu'})/X/; s/await p.waitForSelector('text=Discussion Pinned');/await p.waitForSelector('text=Discussion Pinned'); await p.waitForTimeout(1500); await p.getByLabel('Discussion Pinned').getByRole('button',{name:'Close'}).click();/" e2e.cjs && CH=$(ls -d /opt/pw-browsers/chromium*/chrome-linux*/chrome 2>/dev/null | head -1) && CH=${CH:-/opt/pw-browsers/chromium} NODE_PATH=/opt/node22/lib/node_modules timeout 90 node e2e.cjs 2>&1 | head -40
````
<details><summary>result, 731 chars</summary>

````
ann rows (migrated): [ 'OldPinned', 'New', 'Mid' ]
ann rows: [ 'MidPinned', 'OldPinned', 'New' ]
stored pins: [ 'ann:Old', 'ann:Mid' ]
after sign out: http://localhost:3000/auth/login?redirectTo=%2Fapp%2Fdiscussions [
  'nav http://localhost:3000/auth/login?redirectTo=%2Fapp%2Fdiscussions',
  'nav http://localhost:3000/auth/login?redirectTo=%2Fapp%2Fdiscussions',
  'nav http://localhost:3000/auth/login?redirectTo=%2Fapp%2Fdiscussions',
  'console [MSW] 21:04:29 POST https://api.bulletproofapp.com/auth/logout (%c200 OK%c) color:#69AB32 color:inherit'
] errors shown: 0
bob rows: [ 'New', 'Mid', 'Old' ] ever saw Pinned: [] reloaded: false
after reload bob [ 'New', 'Mid', 'Old' ]
Shell cwd was reset to /work/bulletproof-react
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
sed -i "s/^M=\[/M=[\n('post-honours-pinned',H,\"await persistDb('discussion');\\\\n      return HttpResponse.json(withPinned(result, user!.id));\",\"await persistDb('discussion');\\\\n      if ((data as any).pinned) db.pin.create({ userId: user!.id, discussionId: result.id });\\\\n      return HttpResponse.json(withPinned(result, user!.id));\",['write']),\n('patch-answer-no-pinned',H,\"result \&\& withPinned(result, user!.id));\",\"result);\",['write']),\n('ui-admin-only2',L,\"Cell: PinCell,\",\"Cell: (props) => (props.entry.teamId \&\& document.body.textContent?.includes('__never') ? <PinCell {...props} \/> : null),\",['ui']),\n]\nOLD=[/" /tmp/mut.py
python3 -I /tmp/mut.py; pkill -f "vite --port 3000"; git status --short; rm -f /tmp/mut.py /tmp/e2e.cjs
grep -n -E "pinned: pinnedIds.has|await persistDb\('pin'\)|^const pickWritableFields" src/testing/mocks/handlers/discussions.ts; grep -n -E "await storeDb\(JSON.stringify\(migrated" src/testing/mocks/db.ts; grep -n "queryKey\[0\]" src/lib/auth.tsx; grep -n "discussions.length > 0" src/features/discussions/components/discussions-list.tsx; grep -n "const label" src/features/discussions/components/pin-discussion.tsx; git show 1d94e8e:apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx | grep -n -E "at most|test\("; grep -n "migrateSharedPins(await" src/testing/mocks/db.ts; git status --short --ignored . | grep -v node_modules
````
<details><summary>result, 1532 chars</summary>

````
post-honours-pinned write FAILED ['❯ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests | 1 failed) 644ms', '× a created discussion is unpinned even if the request says otherwise 226ms', 'Tests  1 failed | 2 passed (3)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯']
patch-answer-no-pinned write FAILED ['❯ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests | 2 failed) 650ms', '× an edit cannot pin a discussion 213ms', '× editing a pinned discussion keeps the pin and says so 211ms', 'Tests  2 failed | 1 passed (3)']
ui-admin-only2 ui FAILED ['❯ src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx  (3 tests | 3 failed) 1518ms', '× pins and unpins a discussion 602ms', '× there is no limit 471ms', '× a user pins their own list and is not shown pins of others 443ms']
45:const pickWritableFields = ({ title, body }: DiscussionBody) => ({
119:      await persistDb('pin');
170:          pinned: pinnedIds.has(discussion.id),
319:          await persistDb('pin');
130:  await storeDb(JSON.stringify(migrated));
91:        predicate: (query) => query.queryKey[0] !== USER_KEY,
88:      {discussions.length > 0 && (
25:  const label = pinned ? 'Unpin' : 'Pin';
34:test('an admin pins and unpins a discussion', async () => {
66:test('a fourth pin is refused with one message', async () => {
76:  const message = 'You can pin at most 3 discussions';
87:test('a user sees Pinned but cannot pin or unpin', async () => {
135:  const database = await migrateSharedPins(await loadDb());
!! .env
````
</details>

Mutation checks are finished, the working tree is clean, and sign-out behaved correctly in the running app. Now writing the work log and report.


**16. Bash** 
````
mkdir -p /work/handoff; cat >> /work/handoff/worklog.md <<'EOF'
# Work log: ursus-coherence review of 1d94e8e..HEAD

- **Before/after check (skill step 3), minor.** Tried: revert the changed sources, keep the new tests. Happened: most tests died with `TypeError ... db.pin` undefined because the change adds a mock model, which the skill rightly says shows nothing. Wanted: guidance for changes that add a schema/model (e.g. keep it, revert only behaviour). Did: relied on mutation checks, plus a revert of `lib/auth.tsx` alone for DISC-PIN-SWITCH.
- **Nodes without `asserts`, minor.** Tried: judge verification of the `api_contract` and `domain` nodes (verification is a bare command). Happened: the skill speaks of `asserts` and "a node the code change claims to implement"; unclear whether each sentence of a long contract statement is a property to mutate there, or only on the behaviors implementing it. Did: judged each node's own command against its own statement, for a chosen set of properties.
- **"Mutation check for each property", minor.** Tried: apply it to all touched nodes. Happened: 12 nodes with long statements and constraints hold far more properties than is practical; the skill gives no priority. Did: mutated the properties this change added or altered, not every one.
EOF
cd /work/bulletproof-react && git status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**Verdict: incoherent.** I found no place where the code does something different from the nodes. The problem is verification: several properties the nodes state can be broken while the node's verification still passes. By the skill's rule, that makes the change incoherent.

## Findings

All are `weak-verification`. Paths are relative to `apps/react-vite/`. For each one I broke the code as described, ran the listed test, saw it still pass, and restored the code.

| # | Node | File:line | Evidence (the test still passes) | Test that would close it |
|---|---|---|---|---|
| 1 | API-DISC-LIST | `src/testing/mocks/handlers/discussions.ts:170` | With `pinned: false` for every list row, `discussions-list.test.ts` passes. The node says each discussion carries `pinned` for the person asking. Only `discussions-pin.test.ts`, which this node doesn't run, caught it. | Assert `pinned: true` on your own pinned row in the list test. |
| 2 | DISC-PIN-UI | `src/features/discussions/components/pin-discussion.tsx:25` | Adding a second error notification when a pin fails passes `discussions-pin.test.tsx`. The node says "add no second one". The old test for a refused pin went away with the limit, and nothing replaced it. | Make a pin return 404 and assert the message appears exactly once. |
| 3 | API-DISC-PIN, DISC-API-PIN | `discussions.ts:119` | Removing `await persistDb('pin')` passes `discussions-pin.test.ts`. The contract says pins are persisted. `persistDb` does nothing under tests. | Spy on `persistDb`, or check the stored data. |
| 4 | DISC-PIN-DELETE | `discussions.ts:319` | Removing the `persistDb('pin')` after a delete passes the same test, so deleted pins could remain in stored data. | As for 3. |
| 5 | DISC-API-WRITE | `discussions.ts:45` | Letting `teamId`, `authorId` and other fields through (still dropping `pinned`) passes `discussions-write.test.ts`. This change added that constraint to the node. | Send `teamId` and `authorId` in POST and PATCH and assert they are ignored. |
| 6 | DISC-PIN-SWITCH | `src/lib/auth.tsx:91` | Dropping only `discussions` queries passes the session test. The node says every cached query except the user is dropped. | Seed another cached query and assert it is gone after sign-out. |
| 7 | DISC-PIN-CARRY | `src/testing/mocks/db.ts:130` | Skipping the migration outside the browser passes `db-pin-migration.test.ts`. The node says it also applies to `mocked-db.json` used by `mock-server.ts`. | Add a case run in the Node environment. |
| 8 | DISC-PIN-UI | `src/features/discussions/components/discussions-list.tsx:88` | Showing the "Pins are personal" line even with no rows passes. The node says "when it has rows". | Assert the line is absent on an empty list. |

Findings 1 and 2 matter most, because a user or API client would see those breakages.

## What held up

- **Baseline:** all 75 tests, `check-types` and `lint` pass. `ursus check --strict`, `ursus lint` and `ursus sync` are clean.
- **Tests that did catch breakage:**
  - pin ownership and the team check
  - no limit on pins
  - pinned-first ordering
  - removing pins on delete
  - admin-only migration that runs once
  - clearing the cache at sign-out
  - the button being available to all roles
- **In the running app (Chromium):**
  - Old shared pins became the admin's pins.
  - Sign-out from the Discussions page caused no reload or error.
  - The next user never saw a "Pinned" row.
- **Affected nodes:** I found none left stale. The four "open decisions" in the commit message are all recorded in nodes.

## Limits

- I did not run the Playwright smoke test or start `mock-server.ts`.
- Reverting all the source to the base proved little for most API tests: they failed only because the `pin` model didn't exist. The mutation checks are the real evidence there.
- I mutated the properties this change added or altered, not every sentence of every node.
- Outside this change: `DELETE /discussions/:id` doesn't check the team, so an admin of another team can delete a discussion, which now removes its pins too.

The repository is as I found it. The work log is in `/work/handoff/worklog.md`.
