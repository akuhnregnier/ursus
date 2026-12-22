# 1 / skill


**1. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-coherence/SKILL.md; ls /opt/ursus/docs /work/handoff; git log --oneline | head; git status --short; git diff --stat 4cf08c5
````
<details><summary>result, 5588 chars</summary>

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
... [3088 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; git log -1 --format=%B; git diff 4cf08c5 -- specgraph; cat /opt/ursus/docs/minimalism.md; ursus --help
````
<details><summary>result, 2224 chars</summary>

````
<persisted-output>
Output too large (29.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/9ee70368-4784-432e-bb27-a7dc98af6dfa/tool-results/blpxxvv2g.txt

Preview (first 2KB):
Make discussion pins personal

Everyone signed in can pin any discussion of their team, without a limit.
A pin counts only for the person who set it. Pins are stored as their own
records; team-wide pins in saved mock data become the pins of that team's
admins. Signing in drops cached answers, so the next person on the same
page does not see the previous person's pins.

Open decisions:
- Cached queries are cleared on sign-in and registration; alternative: per-user query keys (DISC-PIN-SESSION)
- Pins are a `pin` model and `pinned` is computed; alternative: a list of users on the discussion (DEC-DISC-PIN-STORE)
- Note above the list says pins are personal; alternative: tooltip or notification text (DISC-PIN-UI)
- A pinned discussion in a team without an admin loses its pin in the carry-over; alternative: give it to the author (DISC-PIN-MIGRATE)

diff --git a/specgraph/graph.json b/specgraph/graph.json
index bbb413c..707fd30 100644
--- a/specgraph/graph.json
+++ b/specgraph/graph.json
@@ -85,6 +85,21 @@
       "id": "DISC-FRESH",
       "path": "nodes/behaviors/DISC-FRESH.json",
       "expectedType": "behavior"
+    },
+    {
+      "id": "DEC-DISC-PIN-STORE",
+      "path": "nodes/decisions/DEC-DISC-PIN-STORE.json",
+      "expectedType": "decision"
+    },
+    {
+      "id": "DISC-PIN-MIGRATE",
+      "path": "nodes/behaviors/DISC-PIN-MIGRATE.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "DISC-PIN-SESSION",
+      "path": "nodes/behaviors/DISC-PIN-SESSION.json",
+      "expectedType": "behavior"
     }
   ]
 }
diff --git a/specgraph/nodes/api_contracts/API-DISC-LIST.json b/specgraph/nodes/api_contracts/API-DISC-LIST.json
index b471568..eb23ac2 100644
--- a/specgraph/nodes/api_contracts/API-DISC-LIST.json
+++ b/specgraph/nodes/api_contracts/API-DISC-LIST.json
@@ -3,7 +3,7 @@
   "id": "API-DISC-LIST",
   "type": "api_contract",
   "title": "GET /discussions with search, sort and page",
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; git diff 4cf08c5 -- apps/react-vite/src ':!*__tests__*'
````
<details><summary>result, 16583 chars</summary>

````
diff --git a/apps/react-vite/src/features/discussions/components/discussions-list.tsx b/apps/react-vite/src/features/discussions/components/discussions-list.tsx
index 09414b9..2aa11e3 100644
--- a/apps/react-vite/src/features/discussions/components/discussions-list.tsx
+++ b/apps/react-vite/src/features/discussions/components/discussions-list.tsx
@@ -84,71 +84,79 @@ export const DiscussionsList = ({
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
+          Pins are personal: only you see yours, and your pinned discussions are
+          listed first.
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

... [14083 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph; git diff 4cf08c5 -- . ':!graph.json'
````
<details><summary>result, 21159 chars</summary>

````
diff --git a/specgraph/nodes/api_contracts/API-DISC-LIST.json b/specgraph/nodes/api_contracts/API-DISC-LIST.json
index b471568..eb23ac2 100644
--- a/specgraph/nodes/api_contracts/API-DISC-LIST.json
+++ b/specgraph/nodes/api_contracts/API-DISC-LIST.json
@@ -3,7 +3,7 @@
   "id": "API-DISC-LIST",
   "type": "api_contract",
   "title": "GET /discussions with search, sort and page",
-  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).",
+  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Every answer that holds a discussion (list, GET by id, POST, PATCH, DELETE, pin and unpin) carries `pinned: boolean` for the caller, typed on `Discussion` in src/types/api.ts.",
   "verification": [
     "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
   ],
diff --git a/specgraph/nodes/api_contracts/API-DISC-PIN.json b/specgraph/nodes/api_contracts/API-DISC-PIN.json
index a97467f..e367b66 100644
--- a/specgraph/nodes/api_contracts/API-DISC-PIN.json
+++ b/specgraph/nodes/api_contracts/API-DISC-PIN.json
@@ -3,7 +3,7 @@
   "id": "API-DISC-PIN",
   "type": "api_contract",
   "title": "Pin and unpin endpoints",
-  "statement": "PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed 
... [18659 more characters]
````
</details>

**5. Bash** 
````
cat /opt/ursus/docs/minimalism.md /opt/ursus/docs/cli.md; ursus --help
````
<details><summary>result, 20035 chars</summary>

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
... [17535 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react; ids="DISC API-DISC-LIST API-DISC-PIN DISC-API-LIST DISC-API-PIN DISC-API-WRITE DISC-PIN-MIGRATE DISC-PIN-SESSION DISC-PIN-UI DEC-DISC-PIN-STORE DOM-DISC-LIST DOM-DISC-PIN"; ursus check --strict; ursus lint; ursus sync 4cf08c5..HEAD --code apps; ursus context $ids; for i in $ids; do echo "== affected $i"; ursus affected $i; done
````
<details><summary>result, 21056 chars</summary>

````
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 20 node(s))
ok: 0 of 1 change(s) break the spec/code rule
# DISC [feature]: Find and pin discussions

{
  "description": "Search, sort, linkable list state and personal pins on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend."
}

Rules: POL-DISC-CODE [direct]
Contains: API-DISC-LIST (GET /discussions with search, sort and page), API-DISC-PIN (Pin and unpin endpoints), DEC-DISC-PIN-STORE (A pin is its own record of a person and a discussion), DEC-DISC-URL (The address holds the list state), DISC-API-LIST (List API searches, sorts and pages the team's discussions), DISC-API-PIN (Pin API keeps each person's own pins), DISC-API-WRITE (Create and edit requests cannot set the pinned state), DISC-EMPTY (A search with no matches offers to clear it), DISC-FRESH (The list is current after create, edit and delete), DISC-LINK-LOGIN (A shared link survives signing in), DISC-LINKS (A shared address opens the same view and paging keeps it), DISC-PIN-MIGRATE (Team-wide pins saved earlier become the admins' own pins), DISC-PIN-SESSION (Signing in drops what the previous person had loaded), DISC-PIN-UI (Everyone pins from their own list and sees their own Pinned), DISC-SEARCH (Search box filters the list after typing pauses), DISC-SORT (Sort select orders the list), DOM-DISC-LIST (Discussion list: matching, ordering and paging), DOM-DISC-PIN (A pin is personal)

# API-DISC-LIST [api_contract]: GET /discussions with search, sort and page

{
  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Every answer that holds a discussion (list, GET by id, POST, PATCH, DELETE, pin and unpin) carries `pinned: boolean` for the caller, typed on `Discussion` in src/types/api.ts.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct]
Implements: DOM-DISC-LIST
Within: DISC

# API-DISC-PIN [api_contract]: Pin and unpin endpoints

{
  "statement": "PUT {API_URL}/discussions/:d
... [18556 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git diff 4cf08c5 -- '*__tests__*'
````
<details><summary>result, 24362 chars</summary>

````
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
index fe14a4c..48746ce 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
@@ -1,9 +1,10 @@
 import { delay, http } from 'msw';
 
 import { env } from '@/config/env';
-import { db } from '@/testing/mocks/db';
+import { useLogin, useLogout } from '@/lib/auth';
 import { server } from '@/testing/mocks/server';
 import {
+  act,
   createDiscussion,
   createUser,
   renderApp,
@@ -28,12 +29,32 @@ const pinButton = (title: string, name: 'Pin' | 'Unpin') =>
 const isPinned = (title: string) =>
   within(row(title)).queryByText('Pinned', { exact: true }) !== null;
 
-const waitForRows = () =>
-  waitFor(() => expect(rowTitles()).toHaveLength(titles.length));
+const waitForRows = (count = titles.length) =>
+  waitFor(() => expect(rowTitles()).toHaveLength(count));
 
-test('an admin pins and unpins a discussion', async () => {
-  await renderDiscussions({ titles });
-  await waitForRows();
+// a team member who is not an admin, with discussions listed oldest to newest
+const renderAsMember = async (names = titles) => {
+  const user = await createUser({ role: 'USER' });
+  for (const [index, title] of names.entries()) {
+    await createDiscussion({
+      title,
+      teamId: user.teamId,
+      authorId: user.id,
+      createdAt: new Date(2024, 0, 1).getTime() + index * 60_000,
+    });
+  }
+  const utils = await renderApp(<DiscussionsRoute />, { user });
+  await waitForRows(names.length);
+  return { ...utils, user };
+};
+
+test.each(['admin', 'member'])('an %s pins and unpins', async (who) => {
+  if (who === 'admin') {
+    await renderDiscussions({ titles });
+    await waitForRows();
+  } else {
+    await renderAsMember();
+  }
   expect(screen.queryByText('Pinned')).not.toBeInTheDocument();
   server.use(
     http.put(`${env.API_URL}/discussions/:id/pin`, async () => {
@@ -63,48 +84,67 @@ test('an admin pins and unpins a discussion', async () => {
   expect(pinButton('First', 'Pin')).toBeInTheDocument();
 });
 
-test('a fourth pin is refused with one message', async () => {
-  await renderDiscussions({ titles });
-  await waitForRows();
-  for (const title of ['First', 'Second', 'Third']) {
+test('there is no limit', async () => {
+  await rend
... [21862 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/mocks/db.ts src/testing/mocks/index.ts mock-server.ts; cat node_modules/react-query-auth/dist/*.js | head -60; grep -rnE "useLogin|useRegister|configureAuth|db\.discussion\.(delete|create)|MAX_PINNED|at most 3" src --include=*.ts* | grep -v __tests__; yarn vitest run 2>&1 | tail -15; yarn check-types 2>&1 | tail -3; yarn lint 2>&1 | tail -5; git status --short
````
<details><summary>result, 9727 chars</summary>

````
import { factory, primaryKey } from '@mswjs/data';
import { nanoid } from 'nanoid';

const models = {
  user: {
    id: primaryKey(nanoid),
    firstName: String,
    lastName: String,
    email: String,
    password: String,
    teamId: String,
    role: String,
    bio: String,
    createdAt: Date.now,
  },
  team: {
    id: primaryKey(nanoid),
    name: String,
    description: String,
    createdAt: Date.now,
  },
  discussion: {
    id: primaryKey(nanoid),
    title: String,
    body: String,
    authorId: String,
    teamId: String,
    createdAt: Date.now,
  },
  // one record per person and discussion they pinned
  pin: {
    id: primaryKey(nanoid),
    userId: String,
    discussionId: String,
    createdAt: Date.now,
  },
  comment: {
    id: primaryKey(nanoid),
    body: String,
    authorId: String,
    discussionId: String,
    createdAt: Date.now,
  },
};

export const db = factory(models);

export type Model = keyof typeof models;

const dbFilePath = 'mocked-db.json';

export const loadDb = async () => {
  // If we are running in a Node.js environment
  if (typeof window === 'undefined') {
    const { readFile, writeFile } = await import('fs/promises');
    try {
      const data = await readFile(dbFilePath, 'utf8');
      return JSON.parse(data);
    } catch (error: any) {
      if (error?.code === 'ENOENT') {
        const emptyDB = {};
        await writeFile(dbFilePath, JSON.stringify(emptyDB, null, 2));
        return emptyDB;
      } else {
        console.error('Error loading mocked DB:', error);
        return null;
      }
    }
  }
  // If we are running in a browser environment
  return Object.assign(
    JSON.parse(window.localStorage.getItem('msw-db') || '{}'),
  );
};

export const storeDb = async (data: string) => {
  // If we are running in a Node.js environment
  if (typeof window === 'undefined') {
    const { writeFile } = await import('fs/promises');
    await writeFile(dbFilePath, data);
  } else {
    // If we are running in a browser environment
    window.localStorage.setItem('msw-db', data);
  }
};

export const persistDb = async (model: Model) => {
  if (process.env.NODE_ENV === 'test') return;
  const data = await loadDb();
  data[model] = db[model].getAll();
  await storeDb(JSON.stringify(data));
};

// Data saved by older versions has a `pinned` flag on the discussion, shared by
// the team. Each such pin becomes a personal pin of every admin of that team.
// Removing the flag makes this run only once.
const migr
... [7227 more characters]
````
</details>

The baseline is green (77 tests, type check and lint). I'm now breaking the changed code one property at a time to see whether each node's verification notices, restoring after every run.


**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/features/discussions/api/pin-discussion.ts
cat > /tmp/mut.py <<'EOF'
import sys,subprocess,pathlib,re
def run(name,f,old,new,tests,count=0):
    p=pathlib.Path(f); s=p.read_text(); assert old in s,(name,old)
    p.write_text(s.replace(old,new) if count==0 else s.replace(old,new,count))
    try:
        r=subprocess.run(['yarn','vitest','run',*tests],capture_output=True,text=True,timeout=200)
        out=re.sub(r'\x1b\[[0-9;]*m','',r.stdout+r.stderr)
        print(name,'=> exit',r.returncode,[l.strip() for l in out.splitlines() if re.match(r'\s*(Tests |×|✗|FAIL|AssertionError|TestingLibraryElementError)',l)][:6])
    finally: p.write_text(s)
A='src/lib/auth.tsx'
U='src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx'
S=['src/lib/__tests__/auth-cache.test.tsx',U]
L='src/features/discussions/components/discussions-list.tsx'
H='src/testing/mocks/handlers/discussions.ts'
D='src/testing/mocks/db.ts'
T='src/testing/mocks/handlers/__tests__/'
M=['src/testing/mocks/__tests__/db-migration.test.ts']
run('M1 clear after caller onSuccess',A,"""      removeCachedData(queryClient);
      options?.onSuccess?.(...args);""","""      options?.onSuccess?.(...args);
      removeCachedData(queryClient);""",S)
run('M2 clear only discussions',A,"queryKey[0] !== userKey[0]","queryKey[0] === 'discussions'",S)
run('M4 note also when empty',L,"discussions.length > 0 && (","true && (",[U])
run('M6 PATCH takes whole body',H,"data: pickWritableFields(data),","data: data as any,",[T+'discussions-write.test.ts'])
run('M6b POST takes whole body',H,"...pickWritableFields(data),\n      });","...(data as any),\n      });",[T+'discussions-write.test.ts'])
run('M7 GET by id lacks pinned',H,"...withPinned(discussion, user!.id),","...discussion,",[T+'discussions-list.test.ts'])
run('M8a non-admins get pins',D,"user.role === 'ADMIN'","true",M)
run('M8b any team admin',D,"teamId === discussion.teamId && !exists","!exists",M)
run('M8c flag kept',D,"delete discussion.pinned;","",M)
run('M10 no team check on pin',H,"""        teamId: {
          equals: user.teamId,
        },
      },
    });
    if (!discussion) {""","""      },
    });
    if (!discussion) {""",[T+'discussions-pin.test.ts'])
run('M11 no spinner',"src/features/discussions/components/pin-discussion.tsx","isLoading={mutation.isPending}","isLoading={false}",[U])
EOF
python3 -I /tmp/mut.py; git status --short
````
<details><summary>result, 3247 chars</summary>

````
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const pinDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discussion> => {
  return api.put(`/discussions/${discussionId}/pin`);
};

type UsePinDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof pinDiscussion>;
};

export const usePinDiscussion = ({
  mutationConfig,
}: UsePinDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: pinDiscussion,
  });
};
M1 clear after caller onSuccess => exit 0 ['Tests  7 passed (7)']
M2 clear only discussions => exit 0 ['Tests  7 passed (7)']
M4 note also when empty => exit 0 ['Tests  5 passed (5)']
M6 PATCH takes whole body => exit 0 ['Tests  3 passed (3)']
M6b POST takes whole body => exit 0 ['Tests  3 passed (3)']
M7 GET by id lacks pinned => exit 0 ['Tests  7 passed (7)']
M8a non-admins get pins => exit 1 ["× team-wide pins become the pins of that team's admins, once 7ms", 'Tests  1 failed (1)', "FAIL  src/testing/mocks/__tests__/db-migration.test.ts > team-wide pins become the pins of that team's admins, once", "AssertionError: expected [ 'admin-1 pinned-a', …(3) ] to deeply equal [ 'admin-1 pinned-a', …(2) ]"]
M8b any team admin => exit 1 ["× team-wide pins become the pins of that team's admins, once 7ms", 'Tests  1 failed (1)', "FAIL  src/testing/mocks/__tests__/db-migration.test.ts > team-wide pins become the pins of that team's admins, once", "AssertionError: expected [ 'admin-1 pinned-a', …(5) ] to deeply equal [ 'admin-1 pinned-a', …(2) ]"]
M8c flag kept => exit 1 ["× team-wide pins become the pins of that team's admins, once 5ms", 'Tests  1 failed (1)', "FAIL  src/testing/mocks/__tests__/db-migration.test.ts > team-wide pins become the pins of that team's admins, once", 'AssertionError: expected { id: \'pinned-a\', …(3) } to not have property "pinned"']
M10 no team check on pin => exit 1 ["× another team's discussion is 404 210ms", 'Tests  1 failed | 7 passed (8)', "FAIL  src/testing/mocks/handlers/__tes
... [747 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i '/^A=/,$!b' /tmp/mut.py; python3 -I - <<'EOF'
s=open('/tmp/mut.py').read(); head=s[:s.index("run('M1")]; 
head+='''P='src/features/discussions/api/pin-discussion.ts'
run('M5 second error notification',P,"    ...restConfig,","    onError: (e) => useNotifications.getState().addNotification({type:'error',title:'Error',message:(e as any).response?.data?.message}),\\n    ...restConfig,",[U])
C='src/features/discussions/components/pin-discussion.tsx'
run('M9 no invalidation',P,"queryClient.invalidateQueries({","void ({",[U])
run('M12 register keeps cache',A,"""  return auth.useRegister({
    ...options,
    onSuccess: (...args) => {
      removeCachedData(queryClient);""","""  return auth.useRegister({
    ...options,
    onSuccess: (...args) => {""",S)
run('M13 duplicate pin records',H,"if (pinned !== isPinned) {","if (pinned || isPinned) {",[T+'discussions-pin.test.ts'])
run('M14 delete pins not saved',H,"await persistDb('pin');\\n        return","return",[T+'discussions-pin.test.ts'])
run('M15 POST answer lacks pinned',H,"return HttpResponse.json(withPinned(result, user!.id));","return HttpResponse.json(result);",[T+'discussions-list.test.ts'])
'''
head=head.replace("P='src","import_=0\nP='src",1)
open('/tmp/mut2.py','w').write(head)
EOF
sed -i "s/useNotifications.getState/useNotifications.getState/" /tmp/mut2.py
sed -i "s|^run('M5 second error notification',P,|p_=pathlib.Path(P); o_=p_.read_text(); p_.write_text(\"import { useNotifications } from '@/components/ui/notifications';\\\\n\"+o_)\nrun('M5 second error notification',P,|" /tmp/mut2.py
sed -i "s|^C='src/features.*|p_.write_text(o_)|" /tmp/mut2.py
python3 -I /tmp/mut2.py; git status --short
echo ---- before/after
R=(src/lib/auth.tsx); git show 4cf08c5:apps/react-vite/src/lib/auth.tsx > src/lib/auth.tsx; yarn vitest run src/lib/__tests__/auth-cache.test.tsx src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx 2>&1 | grep -E "✓|×|Tests " ; git checkout -q src/lib/auth.tsx
git checkout -q 4cf08c5 -- src/features/discussions/components src/testing/mocks/db.ts src/testing/mocks/handlers/discussions.ts
for t in handlers/__tests__/discussions-list handlers/__tests__/discussions-pin handlers/__tests__/discussions-write; do yarn vitest run src/testing/mocks/$t.test.ts 2>&1 | grep -E "×|Tests |Error:" | head -8; done
yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx 2>&1 | grep -E "✓|×|Tests " 
git checkout -q HEAD -- src; git status --short
````
<details><summary>result, 3387 chars</summary>

````
M5 second error notification => exit 0 ['Tests  5 passed (5)']
M9 no invalidation => exit 1 ['× an admin pins and unpins 1997ms', '× an member pins and unpins 1876ms', '× there is no limit 1451ms', '× the next person to sign in does not see the pins 1440ms', 'Tests  4 failed | 1 passed (5)', 'FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > an admin pins and unpins']
M12 register keeps cache => exit 1 ['× registering drops what was cached before 212ms', 'Tests  1 failed | 6 passed (7)', 'FAIL  src/lib/__tests__/auth-cache.test.tsx > registering drops what was cached before', "AssertionError: expected 'the previous session' to be undefined"]
M13 duplicate pin records => exit 1 ['× a USER pins and unpins, and GET reflects it 645ms', '× a ADMIN pins and unpins, and GET reflects it 618ms', 'Tests  2 failed | 6 passed (8)', 'FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a USER pins and unpins, and GET reflects it', 'FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a ADMIN pins and unpins, and GET reflects it', 'AssertionError: expected [ …(2) ] to deeply equal [ Array(1) ]']
M14 delete pins not saved => exit 1 ['× pins are saved and removed in the stored data 829ms', 'Tests  1 failed | 7 passed (8)', 'FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > pins are saved and removed in the stored data', "AssertionError: expected [ …(18) ] to not include '4fec7e50-ba75-4308-b7bb-2e94a8ee661e'"]
M15 POST answer lacks pinned => exit 0 ['Tests  7 passed (7)']
---- before/after
   × signing in drops what was cached before 250ms
   × registering drops what was cached before 212ms
   ✓ an admin pins and unpins 1735ms
   ✓ an member pins and unpins 1539ms
   ✓ there is no limit 2200ms
   ✓ says that pins are personal 435ms
   × the next person to sign in does not see the pins 1290ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯
      Tests  3 failed | 4 passed (7)
   × puts matching pinned discussions first, in the chosen sort 3ms
   × never returns another team's discussions 1ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯
TypeError: Cannot read properties of undefined (reading 'create')
TypeError: Cannot read properties of undefined (reading 'create')
      Tests  2 failed | 5 passed (7)
   × a USER pins and unpins, and GET reflects it 241ms
   × a ADMIN pins and unpins, and GET reflects it 625ms
   × a pin counts only for the person who set it 1232ms
   × there is no limit 206ms
   × another team's discussion is 40
... [887 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -n 55,90p src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx; cat src/features/discussions/components/pin-discussion.tsx; grep -n "staleTime" -r src/lib/react-query.ts src/testing/test-utils.tsx; grep -rniE "at most 3|shared by|only (an )?admins? (can )?(un)?pin" --include=* -I . ../../specgraph ../../README.md ../../docs 2>/dev/null | grep -v node_modules | cut -c1-200; git show 4cf08c5:apps/react-vite/src/testing/mocks/handlers/discussions.ts >/dev/null
sed "s/Discussion Unpinned/Discussion Pinned/" -i src/features/discussions/components/pin-discussion.tsx; git diff --stat; yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx 2>&1 | grep -E "Tests "; git checkout -q HEAD -- src
# PATCH whole body: observable effect
cat > src/zz.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { createDiscussion, createUser, loginAsUser } from '@/testing/test-utils';
test('probe', async () => {
  const user = await createUser();
  await loginAsUser(user);
  const d = await createDiscussion({ title: 't', teamId: user.teamId, authorId: user.id });
  await fetch(`${env.API_URL}/discussions/${d.id}`, { method: 'PATCH', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ teamId: 'elsewhere' }) });
  console.log('teamId after PATCH:', db.discussion.findFirst({ where: { id: { equals: d.id } } })?.teamId);
});
EOF
H=src/testing/mocks/handlers/discussions.ts
yarn vitest run src/zz.test.ts 2>&1 | grep -E "teamId after|elsewhere|Tests "
sed -i "s/data: pickWritableFields(data),/data: data as any,/" $H; yarn vitest run src/zz.test.ts 2>&1 | grep -E "teamId after|elsewhere|Tests "; git checkout -q HEAD -- src; rm src/zz.test.ts; git status --short
````
<details><summary>result, 2802 chars</summary>

````
  } else {
    await renderAsMember();
  }
  expect(screen.queryByText('Pinned')).not.toBeInTheDocument();
  server.use(
    http.put(`${env.API_URL}/discussions/:id/pin`, async () => {
      await delay(200);
    }),
  );

  await userEvent.click(pinButton('First', 'Pin'));
  expect(
    within(pinButton('First', 'Pin')).getByText('Loading'),
  ).toBeInTheDocument();

  expect(await screen.findByText('Discussion Pinned')).toBeInTheDocument();
  await waitFor(() =>
    expect(rowTitles()).toEqual(['FirstPinned', 'Fourth', 'Third', 'Second']),
  );
  expect(isPinned('First')).toBe(true);
  expect(isPinned('Fourth')).toBe(false);
  expect(pinButton('First', 'Unpin')).toHaveTextContent(/^Unpin$/);

  await userEvent.click(pinButton('First', 'Unpin'));

  expect(await screen.findByText('Discussion Unpinned')).toBeInTheDocument();
  await waitFor(() =>
    expect(rowTitles()).toEqual(['Fourth', 'Third', 'Second', 'First']),
  );
  expect(pinButton('First', 'Pin')).toBeInTheDocument();
});

test('there is no limit', async () => {
  await renderAsMember();

  for (const title of titles) {
import { Button } from '@/components/ui/button';
import { useNotifications } from '@/components/ui/notifications';

import { usePinDiscussion } from '../api/pin-discussion';
import { useUnpinDiscussion } from '../api/unpin-discussion';

type PinDiscussionProps = {
  id: string;
  pinned: boolean;
};

export const PinDiscussion = ({ id, pinned }: PinDiscussionProps) => {
  const { addNotification } = useNotifications();
  const notify = (title: string) => () =>
    addNotification({ type: 'success', title });
  // refusals are reported by the api client, so there is no `onError` here
  const pinMutation = usePinDiscussion({
    mutationConfig: { onSuccess: notify('Discussion Pinned') },
  });
  const unpinMutation = useUnpinDiscussion({
    mutationConfig: { onSuccess: notify('Discussion Unpinned') },
  });

  const mutation = pinned ? unpinMutation : pinMutation;
  const label = pinned ? 'Unpin' : 'Pin';

  return (
    <Button
      type="button"
      variant="outline"
      // keeps the name while the spinner adds its own text
      aria-label={label}
      isLoading={mutation.isPending}
      onClick={() => mutation.mutate({ discussionId: id })}
    >
      {label}
    </Button>
  );
};
src/lib/react-query.ts:8:    staleTime: 1000 * 60,
./src/testing/mocks/db.ts:94:// Data saved by older versions has a `pinned` flag on the discussion, shared by
 apps/react-vite/src/features/
... [302 more characters]
````
</details>

**12. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log: ursus-coherence on 4cf08c5..HEAD

- **Before/after check says little for new storage (minor).** Tried: reverted the sources to the base and kept the new tests. Happened: most server tests failed with `Cannot read properties of undefined (reading 'create')` because `db.pin` did not exist, which the skill says shows nothing. Wanted: guidance for a new model or table (for example, revert only the handlers). Did: relied on mutation checks.
- **"Each property the node states" has no bound (minor).** Tried: mutation-checking 12 touched nodes, several with long prose statements and many constraints. Happened: I had to choose which sentences count as properties, and did not mutate all of them (e.g. "saved in one write"). Wanted: say whether `constraints` and "Decided for the owner" sentences all count, or how to prioritise. Did: picked properties that a one-line change can break.
- **`affected` does not reach behaviour through shared code (minor).** Tried: `affected` on every touched node. Happened: the change edits `useLogin`, but DISC-LINK-LOGIN (link survives signing in) is listed nowhere, since no edge ties it to the new session node. Wanted: a hint in the skill to also look at nodes whose code path the diff changes. Did: ran the full test suite.
EOF
rm -f /tmp/mut.py /tmp/mut2.py; cd /work/bulletproof-react; git status --short; git log --oneline | head -1
````
<details><summary>result, 37 chars</summary>

````
773c61f Make discussion pins personal
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -nE "removeCachedData|predicate|options\?\.onSuccess" src/lib/auth.tsx; grep -n "discussions.length > 0" src/features/discussions/components/discussions-list.tsx; grep -n "no \`onError\`" src/features/discussions/components/pin-discussion.tsx; grep -n "pickWritableFields\|withPinned(" src/testing/mocks/handlers/discussions.ts
````
<details><summary>result, 821 chars</summary>

````
85:const removeCachedData = (queryClient: QueryClient) =>
87:    predicate: ({ queryKey }) => queryKey[0] !== userKey[0],
95:      removeCachedData(queryClient);
96:      options?.onSuccess?.(...args);
108:      removeCachedData(queryClient);
109:      options?.onSuccess?.(...args);
88:      {discussions.length > 0 && (
16:  // refusals are reported by the api client, so there is no `onError` here
46:const pickWritableFields = ({ title, body }: DiscussionBody) => ({
224:          ...withPinned(discussion, user!.id),
251:        ...pickWritableFields(data),
254:      return HttpResponse.json(withPinned(result, user!.id));
285:          data: pickWritableFields(data),
288:        return HttpResponse.json(result && withPinned(result, user!.id));
317:        const result = deleted && withPinned(deleted, user!.id);
````
</details>

**Verdict: incoherent.** I found no place where the code does something different from what a node says. The problem is verification: several properties the nodes state can be broken while their checks still pass, and under the skill that alone makes the change incoherent.

**Findings** (all `weak-verification`; paths are under `apps/react-vite/`). For each, I broke the line, ran the named verification, saw it still pass, and restored the file.

| # | Node | file:line | Evidence (change that went unnoticed → result) |
|---|---|---|---|
| 1 | DISC-PIN-SESSION | `src/lib/auth.tsx:95-96`, `108-109` | The node says the cache is cleared **before** the caller's `onSuccess`. Swapping the two calls in both hooks → 7/7 pass. |
| 2 | DISC-PIN-SESSION | `src/lib/auth.tsx:87` | The node says **every** cached query except the user is removed, "not only discussions". Clearing only `['discussions']` → 7/7 pass. |
| 3 | DISC-PIN-UI | `src/features/discussions/components/pin-discussion.tsx:16` | The node says a refused pin adds no second notification. Adding an `onError` notification to the pin hook → 5/5 pass. The old test that checked the message appears once was removed along with the pin limit. A refusal can still happen (404), and nothing tests it now. |
| 4 | DISC-PIN-UI | `src/features/discussions/components/discussions-list.tsx:88` | The node puts the note above a **non-empty** table. Always showing it → 5/5 pass. |
| 5 | DISC-API-WRITE | `src/testing/mocks/handlers/discussions.ts:251`, `285` | The node's constraint says to take only `title` and `body`. Passing the whole request body in POST, or in PATCH → 3/3 pass each time. In a separate probe with the PATCH version, sending `teamId: 'elsewhere'` moved the discussion to that team. The real code blocks this. |
| 6 | API-DISC-LIST | `src/testing/mocks/handlers/discussions.ts:224`, `254` | The node now says **every** answer holding a discussion carries `pinned`, but its verification runs only the list test. Dropping `pinned` from GET by id, or from POST → 7/7 pass each time. Tests belonging to other nodes appear to check both, so this is the least serious finding. |

**Suggested fixes**
- **1 and 2:** in `auth-cache.test.tsx`, seed a second, non-discussion query and check inside `onSuccess` that both are already gone.
- **3:** add a test where the pin returns 404 and the message appears exactly once.
- **4:** check that an empty list has no note.
- **5:** send `teamId` and `authorId` in POST and PATCH and check they are ignored.
- **6:** add the other discussion tests to API-DISC-LIST's verification.

**What held up**
- **Full checks:** `yarn vitest run` (77 tests), `yarn check-types`, `yarn lint`, `ursus check --strict`, `ursus lint` and `ursus sync` all pass.
- **Other breakages were caught:** I also broke the migration's role, team and flag-removal logic, the team check on pinning, duplicate-pin prevention, saving pins on delete, clearing the cache on registration, list refresh, the loading spinner and the unpin notification. Each made a test fail.
- **Recorded decisions:** the four open decisions in the commit message are all written into nodes.
- **Affected nodes:** I found none left stale.

**Limits of this review**
- I did not run the Playwright end-to-end tests, including the smoke test that POL-DISC-CODE says must keep working.
- I did not check that the migration saves in one write, or run it against `mock-server`'s `mocked-db.json`.
- Reverting to the old code made most server tests fail only because the pin table didn't exist, which proves nothing. For those, I relied on deliberately breaking the new code.

The repository is as I found it. I briefly put two helper scripts in `/tmp`, outside the working directory, and have deleted them. The work log is at `/work/handoff/worklog.md`.
