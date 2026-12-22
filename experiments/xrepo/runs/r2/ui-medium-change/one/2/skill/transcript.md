# 2 / skill


**1. Bash** 
````
cat .claude/skills/ursus-coherence/SKILL.md; ls /opt/ursus/docs specgraph /work/handoff; git status; git log --oneline 5b3d7ac^..HEAD
````
<details><summary>result (error), 4164 chars</summary>

````
Exit code 128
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
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (docs `minimalism.md#2-executable-verification`). Judge each touched node's verification by reading what it runs against the code (every entry of `asserts` needs a test that covers it) and, for a node the code change claims to implement, by the before/after check: with the source files reverted to the base of the range and the new tests kept, the verification must fail (an import error for code that did not exist shows nothing); and by a mutation check for each property the node states (whole words
... [1664 more characters]
````
</details>

**2. Bash** 
````
git log --oneline | head; git rev-parse 5b3d7ac; git log --format='--- %h %an%n%B' 5b3d7ac..HEAD; git diff --stat 5b3d7ac HEAD
````
<details><summary>result, 2803 chars</summary>

````
d394b04 Make discussion pins personal
5b3d7ac Initial commit
5b3d7acc6e72d6e0a5bc93f4f2c0f22960f3c66f
--- d394b04 Dev
Make discussion pins personal

Every signed-in user can pin any discussion of their team, without a
limit, and a pin counts only for them. Pins are stored as their own
records; `pinned` in API answers is about the person asking. Old mock
data with `pinned` discussions becomes pins of the team's admins.
Cached queries are dropped on login, register and logout, so the next
person in the same tab does not see the previous one's pins.

Open decisions:
- "Admins of that team" are those at the first load of the new version, not later admins (DISC-PIN-CARRY)
- A sentence above the table says pins are personal, instead of new button or notification texts (DISC-PIN-UI)
- Drop all cached data on account change, instead of keying queries by user (DISC-PIN-ACCOUNT)
- Pins are separate records, not a list of users on the discussion (DISC-PIN-CARRY)

 .../app/discussions/__tests__/discussions-page.tsx |   4 +-
 .../discussions/__tests__/discussions-pin.test.tsx | 114 +++++++-----
 .../discussions/components/discussions-list.tsx    | 129 +++++++-------
 .../discussions/components/pin-discussion.tsx      |  23 ++-
 .../src/lib/__tests__/account-switch.test.tsx      |  81 +++++++++
 apps/react-vite/src/lib/auth.tsx                   |  31 +++-
 .../src/testing/mocks/__tests__/migrate-db.test.ts |  85 +++++++++
 apps/react-vite/src/testing/mocks/db.ts            |  11 +-
 .../handlers/__tests__/discussions-list.test.ts    |  41 ++++-
 .../handlers/__tests__/discussions-pin.test.ts     | 193 ++++++++++++---------
 .../handlers/__tests__/discussions-write.test.ts   |  26 +--
 .../src/testing/mocks/handlers/discussions.ts      |  98 ++++++-----
 apps/react-vite/src/testing/mocks/migrate-db.ts    |  33 ++++
 apps/react-vite/src/testing/mocks/pin-id.ts        |   2 +
 specgraph/graph.json                               |  15 ++
 specgraph/nodes/api_contracts/API-DISC-LIST.json   |   2 +-
 specgraph/nodes/api_contracts/API-DISC-PIN.json    |   2 +-
 specgraph/nodes/behaviors/DISC-API-LIST.json       |   3 +-
 specgraph/nodes/behaviors/DISC-API-PIN.json        |  18 +-
 specgraph/nodes/behaviors/DISC-API-WRITE.json      |   8 +-
 specgraph/nodes/behaviors/DISC-PIN-ACCOUNT.json    |  23 +++
 specgraph/nodes/behaviors/DISC-PIN-CARRY.json      |  27 +++
 specgraph/nodes/behaviors/DISC-PIN-DELETE.json     |  20 
... [303 more characters]
````
</details>

**3. Bash** 
````
git diff 5b3d7ac HEAD -- specgraph
````
<details><summary>result, 21669 chars</summary>

````
diff --git a/specgraph/graph.json b/specgraph/graph.json
index bbb413c..50a3453 100644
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
+      "id": "DISC-PIN-ACCOUNT",
+      "path": "nodes/behaviors/DISC-PIN-ACCOUNT.json",
+      "expectedType": "behavior"
     }
   ]
 }
diff --git a/specgraph/nodes/api_contracts/API-DISC-LIST.json b/specgraph/nodes/api_contracts/API-DISC-LIST.json
index b471568..85146ad 100644
--- a/specgraph/nodes/api_contracts/API-DISC-LIST.json
+++ b/specgraph/nodes/api_contracts/API-DISC-LIST.json
@@ -3,7 +3,7 @@
   "id": "API-DISC-LIST",
   "type": "api_contract",
   "title": "GET /discussions with search, sort and page",
-  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).",
+  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Every answer that carries a Discussion (this list, GET /discussions/:id, create, edit, delete, pin, unpin) has `pinned: boolean`, true exactly when the caller has pinned it (DOM-DISC-PIN). It is computed per request and is not a field of the `discussion` model in sr
... [19169 more characters]
````
</details>

**4. Bash** 
````
git diff 5b3d7ac HEAD -- apps ':!*__tests__*'
````
<details><summary>result, 16704 chars</summary>

````
diff --git a/apps/react-vite/src/features/discussions/components/discussions-list.tsx b/apps/react-vite/src/features/discussions/components/discussions-list.tsx
index 09414b9..afe4c19 100644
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
+          Pins are personal: only you see what you have pinned.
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
-                  onDiscussionPrefetch?.(
... [14204 more characters]
````
</details>

**5. Bash** 
````
cat /opt/ursus/docs/cli.md; cat /opt/ursus/docs/minimalism.md
````
<details><summary>result, 18133 chars</summary>

````
# CLI reference

`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.

```text
ursus [-g PATH] <command> [args]
```

- `-g`, `--graph PATH` (global): A directory holding `graph.json`, or a repo root holding `specgraph/`. Without it, `ursus` looks in the current directory and its parents, up to the root of the git repository.

## Install and run

```bash
cargo install --path crates/ursus-cli     # installs the `ursus` binary
cargo run -q -p ursus-cli -- check --strict -g specgraph
just ursus show NAV-03 -g specgraph         # the same, through the justfile
```

## Exit codes

| code | meaning |
|---|---|
| `0` | ok |
| `1` | findings (`check`, `lint --strict`, `fmt --check`) |
| `2` | unreadable graph, bad usage, unknown id, or a refused write |

Errors are printed on stderr as `error: ...`. When the reader of the output goes away (`ursus ... | head`), the exit code is `141`, as for any program ended by a closed pipe.

!!! tip "Use `check` in scripts"
    `ursus check --strict` is the gate: it exits `1` on any error and `2` when the graph cannot be read at all, so `&&` chains and CI steps can branch on the code.

## Commands

### `init`

```text
ursus init ID --title T --description D [-g DIR]
```

Starts a graph in `DIR/specgraph` (default: the current directory) with `ID` as its first feature, since a graph needs at least one node. Refuses when there is a graph already.

### `check`

```text
ursus check [--strict] [-g PATH]
```

Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.

- `--strict`: Turns `pin_missing` (a `derived_from` link without a pin) from a warning into an error.

Error codes: `duplicate_id`, `invalid_ref`, `missing_path`, `root_missing`, `missing_file`, `parse_error`, `not_object`, `id_mismatch`, `expected_type_mismatch`, `sha256_mismatch`, `links_not_object`, `links_not_array`, `invalid_target`, `self_link`, `missing_target`, `layer_depends_feature`, `foundation_depends_invalid`, `depends_on_cycle`, `contains_cycle`, `implements_invalid`, `verified_by_invalid`, `orphan`, `pin_missing`, `pin_mismatch`, `schema`. See [Validation and error codes](validation.md) for what each one means.

!!! example
    ```text
    $ ursus check --strict -g sp
... [15633 more characters]
````
</details>

**6. Bash** 
````
ursus check --strict; ursus sync 5b3d7ac..HEAD --code apps; for i in API-DISC-LIST API-DISC-PIN DISC-API-LIST DISC-API-PIN DISC-API-WRITE DISC-PIN-ACCOUNT DISC-PIN-CARRY DISC-PIN-DELETE DISC-PIN-UI DOM-DISC-LIST DOM-DISC-PIN DISC; do echo "== $i"; ursus affected $i; done
````
<details><summary>result, 3723 chars</summary>

````
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
== API-DISC-LIST
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-API-PIN	0	Pin API keeps each person's own pins
constrained	DISC-API-WRITE	0	Create and edit requests cannot set the pinned state
constrained	DISC-SEARCH	0	Search box filters the list after typing pauses
constrained	DISC-EMPTY	0	A search with no matches offers to clear it
constrained	DISC-SORT	0	Sort select orders the list
constrained	DISC-LINKS	0	A shared address opens the same view and paging keeps it
constrained	DISC-PIN-UI	0	Everyone pins from the list and sees only their own pins
constrained	DISC-FRESH	0	The list is current after create, edit and delete
implementers	DISC-API-LIST	1	List API searches, sorts and pages the team's discussions
== API-DISC-PIN
constrained	DISC-API-PIN	0	Pin API keeps each person's own pins
constrained	DISC-PIN-UI	0	Everyone pins from the list and sees only their own pins
implementers	DISC-API-PIN	1	Pin API keeps each person's own pins
== DISC-API-LIST
dependents	DISC-API-PIN	1	Pin API keeps each person's own pins
dependents	DISC-SEARCH	1	Search box filters the list after typing pauses
dependents	DISC-SORT	1	Sort select orders the list
dependents	DISC-EMPTY	2	A search with no matches offers to clear it
dependents	DISC-LINKS	2	A shared address opens the same view and paging keeps it
dependents	DISC-PIN-ACCOUNT	2	The next person in the same tab sees nothing cached for the previous one
dependents	DISC-PIN-CARRY	2	Pins saved by the old version become the admins' pins
dependents	DISC-PIN-DELETE	2	Deleting a discussion deletes its pins
dependents	DISC-PIN-UI	2	Everyone pins from the list and sees only their own pins
dependents	DISC-FRESH	3	The list is current after create, edit and delete
== DISC-API-PIN
dependents	DISC-PIN-ACCOUNT	1	The next person in the same tab sees nothing cached for the previous one
dependents	DISC-PIN-CARRY	1	Pins saved by the old version become the admins' pins
dependents	DISC-PIN-DELETE	1	Deleting a discussion deletes its pins
dependents	DISC-PIN-UI	1	Everyone pins from the list and sees only their own pins
== DISC-API-WRITE
== DISC-PIN-ACCOUNT
== DISC-PIN-CARRY
== DISC-PIN-DELETE
== DISC-PIN-UI
== DOM-DISC-LIST
constrained	API-DISC-LIST	0	GET /discussions with search, sort and page
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-SEARCH	0	Search box filters the
... [1223 more characters]
````
</details>

**7. Bash** 
````
ursus context API-DISC-LIST API-DISC-PIN DISC-API-LIST DISC-API-PIN DISC-API-WRITE DISC-PIN-ACCOUNT DISC-PIN-CARRY DISC-PIN-DELETE DISC-PIN-UI DOM-DISC-LIST DOM-DISC-PIN DISC; ls specgraph/nodes/*
````
<details><summary>result, 18067 chars</summary>

````
# API-DISC-LIST [api_contract]: GET /discussions with search, sort and page

{
  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Every answer that carries a Discussion (this list, GET /discussions/:id, create, edit, delete, pin, unpin) has `pinned: boolean`, true exactly when the caller has pinned it (DOM-DISC-PIN). It is computed per request and is not a field of the `discussion` model in src/testing/mocks/db.ts.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct]
Implements: DOM-DISC-LIST
Within: DISC

# API-DISC-PIN [api_contract]: Pin and unpin endpoints

{
  "statement": "PUT {API_URL}/discussions/:discussionId/pin pins the discussion for the caller and DELETE on the same URL removes the caller's pin; neither takes a body; success is 200 with the discussion, `pinned` being the caller's new state, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 404 `Discussion not found` when the id is not a discussion of the caller's team. Pinning a pinned discussion and unpinning an unpinned one succeed and change nothing. Decided for the owner: dedicated endpoints and these status codes.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct]
Implements: DOM-DISC-PIN
Within: DISC

# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

{
  "expectation": "When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts",
      "asserts": [
        "call the mocked API with more than 10 discussions and assert: a term in mixed case matches t
... [15567 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat src/testing/mocks/db.ts src/testing/mocks/handlers/discussions.ts; cat src/lib/auth.tsx src/lib/api-client.ts src/lib/react-query.ts
````
<details><summary>result, 17081 chars</summary>

````
import { factory, primaryKey } from '@mswjs/data';
import { nanoid } from 'nanoid';

import { migrateStoredDb } from './migrate-db';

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
  // one person's pin of one discussion, the id keeps the pair unique
  pin: {
    id: primaryKey(String),
    userId: String,
    discussionId: String,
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

export const initializeDb = async () => {
  const database = await loadDb();
  // stored at once: the next `persistDb` of discussions would drop the old pins
  if (migrateStored
... [14581 more characters]
````
</details>

**9. Bash** 
````
cat src/testing/mocks/__tests__/migrate-db.test.ts src/lib/__tests__/account-switch.test.tsx src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
````
<details><summary>result, 9617 chars</summary>

````
import { db, initializeDb, persistDb } from '../db';

const user = (id: string, teamId: string, role: string) => ({
  id,
  teamId,
  role,
});

const discussion = (id: string, teamId: string, pinned: boolean) => ({
  id,
  teamId,
  title: id,
  pinned,
});

// as the version before personal pins left it in the browser
const oldData = {
  user: [
    user('admin-1', 'a', 'ADMIN'),
    user('admin-2', 'a', 'ADMIN'),
    user('member', 'a', 'USER'),
    user('admin-b', 'b', 'ADMIN'),
  ],
  discussion: [
    discussion('pinned-a', 'a', true),
    discussion('plain-a', 'a', false),
    discussion('pinned-b', 'b', true),
  ],
};

const stored = () => JSON.parse(window.localStorage.getItem('msw-db')!);

const pinIds = () =>
  db.pin
    .getAll()
    .map((pin) => `${pin.userId} ${pin.discussionId}`)
    .sort();

const expected = ['admin-1 pinned-a', 'admin-2 pinned-a', 'admin-b pinned-b'];

// a page load: empty memory, filled from what is stored
const load = async () => {
  for (const model of [db.user, db.discussion, db.pin]) {
    model.deleteMany({ where: {} });
  }
  await initializeDb();
};

beforeEach(async () => {
  // let the initialization of the shared test setup finish first
  await initializeDb();
  window.localStorage.setItem('msw-db', JSON.stringify(oldData));
});

test("old pins become pins of the team's admins only", async () => {
  await load();

  expect(pinIds()).toEqual(expected);
  expect(db.discussion.count()).toBe(3);
});

test('carried pins survive later writes and reloads', async () => {
  await load();
  expect(stored().pin).toHaveLength(3);
  expect(stored().discussion.some((d: object) => 'pinned' in d)).toBe(false);

  // persistDb does nothing in the test environment otherwise
  vi.stubEnv('NODE_ENV', 'development');
  await persistDb('discussion');
  vi.unstubAllEnvs();

  await load();
  expect(pinIds()).toEqual(expected);
});

test('an unpinned carried pin does not come back', async () => {
  await load();
  db.pin.delete({ where: { id: { equals: 'admin-1:pinned-a' } } });
  vi.stubEnv('NODE_ENV', 'development');
  await persistDb('pin');
  vi.unstubAllEnvs();

  await load();
  expect(pinIds()).toEqual(['admin-2 pinned-a', 'admin-b pinned-b']);
});
import { useQuery, useQueryClient } from '@tanstack/react-query';

import {
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
} from '@/testing/test-utils';

import { useLogin, useLogout, useRegister, useUser } from '../auth';

const Probe = ({ email, password }: { emai
... [7117 more characters]
````
</details>

**10. Bash** 
````
cat src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx src/testing/mocks/handlers/__tests__/discussions-list.test.ts src/testing/mocks/handlers/__tests__/discussions-write.test.ts
````
<details><summary>result, 11939 chars</summary>

````
import { delay, http, HttpResponse } from 'msw';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';

import DiscussionsRoute from '../discussions';

import { renderDiscussions, rowTitles } from './discussions-page';

const titles = ['First', 'Second', 'Third', 'Fourth'];

const row = (title: string) =>
  screen.getByText(title, { selector: 'td span' }).closest('tr')!;

const pinButton = (title: string, name: 'Pin' | 'Unpin') =>
  within(row(title)).getByRole('button', { name });

const isPinned = (title: string) =>
  within(row(title)).queryByText('Pinned', { exact: true }) !== null;

const waitForRows = () =>
  waitFor(() => expect(rowTitles()).toHaveLength(titles.length));

const HINT = 'Pins are personal: only you see what you have pinned.';

test.each(['USER', 'ADMIN'])(
  '%s pins and unpins a discussion',
  async (role) => {
    await renderDiscussions({ titles, role });
    await waitForRows();
    expect(screen.queryByText('Pinned')).not.toBeInTheDocument();
    expect(screen.getByText(HINT)).toBeInTheDocument();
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
  },
);

test('more than three discussions can be pinned', async () => {
  await renderDiscussions({ titles, role: 'USER' });
  await waitForRows();
  for (const title of titles) {
    await userEvent.click(pinButton(title, 'Pin'));
    await waitFor(() => expect(isPinned(title)).toBe(true));
  }
  expect(screen.getAllByTe
... [9439 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react && git grep -niE "at most|max_?pinned|limit of|pinned: ?(true|false)|allowedRoles.*ADMIN" -- specgraph apps/react-vite ':!*__tests__*'; cd apps/react-vite; git grep -n "initializeDb" -- . ; cat mock-server.ts src/testing/mocks/index.ts; cat src/features/discussions/api/pin-discussion.ts; cat node_modules/react-query-auth/dist/index.js 2>/dev/null | head -80; ls node_modules/react-query-auth/dist; git grep -n "useLogin\|useLogout\|useRegister" -- src ':!src/lib/auth.tsx' ':!*__tests__*'; git grep -n "db.user.delete" -- src
````
<details><summary>result, 8321 chars</summary>

````
apps/react-vite/src/app/routes/app/users.tsx:22:        allowedRoles={[ROLES.ADMIN]}
apps/react-vite/src/components/layouts/dashboard-layout.tsx:88:    checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {
apps/react-vite/src/features/discussions/components/create-discussion.tsx:27:    <Authorization allowedRoles={[ROLES.ADMIN]}>
apps/react-vite/src/features/discussions/components/delete-discussion.tsx:28:    <Authorization allowedRoles={[ROLES.ADMIN]}>
apps/react-vite/src/features/discussions/components/update-discussion.tsx:35:    <Authorization allowedRoles={[ROLES.ADMIN]}>
apps/react-vite/src/testing/mocks/handlers/discussions.ts:240:      return HttpResponse.json({ ...result, pinned: false });
specgraph/nodes/behaviors/DISC-API-WRITE.json:11:        "POST with pinned:true creates a discussion the caller has not pinned",
specgraph/nodes/behaviors/DISC-API-WRITE.json:12:        "PATCH with pinned:true on an unpinned one leaves it unpinned",
specgraph/nodes/behaviors/DISC-API-WRITE.json:13:        "PATCH of title with pinned:false on a pinned one keeps it pinned"
specgraph/nodes/domains/DOM-DISC-PIN.json:6:  "statement": "A pin belongs to one user and one discussion of that user's team. Every signed-in user can pin and unpin any discussion of their team, whatever their role. A pin counts only for the person who set it: `pinned: boolean` in an answer says whether the person asking has pinned that discussion, and nobody else's pins change it or their list order. There is no limit on the number of pins. A discussion has at most one pin per user. Deleting a discussion deletes all pins of it. The API keeps pins per person; what the UI shows is not enforcement.",
mock-server.ts:7:import { initializeDb } from './src/testing/mocks/db';
mock-server.ts:23:initializeDb().then(() => {
src/testing/mocks/__tests__/migrate-db.test.ts:1:import { db, initializeDb, persistDb } from '../db';
src/testing/mocks/__tests__/migrate-db.test.ts:46:  await initializeDb();
src/testing/mocks/__tests__/migrate-db.test.ts:51:  await initializeDb();
src/testing/mocks/db.ts:95:export const initializeDb = async () => {
src/testing/mocks/index.ts:6:    const { initializeDb } = await import('./db');
src/testing/mocks/index.ts:7:    await initializeDb();
src/testing/setup-tests.ts:3:import { initializeDb, resetDb } from '@/testing/mocks/db';
src/testing/setup-tests.ts:22:  initializeDb();
import { createMiddleware } from '@mswjs/http-middleware';
import cors from 'cors';
import express from 'ex
... [5821 more characters]
````
</details>

**12. Bash** 
````
(yarn vitest run 2>&1 | tail -25); (yarn check-types 2>&1 | tail -5); (yarn lint 2>&1 | tail -10); git status --short
````
<details><summary>result, 1696 chars</summary>

````
   ✓ offers to clear a search without matches and keeps the sort 780ms
   ✓ does not show the message while the results load 697ms
   ✓ shows the plain empty state without a search 450ms
   ✓ does not show the message on a page past the end of the matches 670ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 115ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 140ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 2086ms
   ✓ orders the list by the chosen option and writes it to the address 1646ms
   ✓ labels the select from beside it 439ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 37ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 489ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 16ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 134ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 892ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 890ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 33ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 614ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 612ms

 Test Files  24 passed (24)
      Tests  81 passed (81)
   Start at  20:56:54
   Duration  31.75s (transform 766ms, setup 9.15s, collect 8.57s, tests 64.20s, environment 6.44s, prepare 1.38s)

Done in 32.08s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.75s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 8.56s.
````
</details>

The baseline is clean: 81 tests pass, and type check and lint pass. I'm now breaking one stated property at a time to see whether each node's test notices, restoring the code after each run.


**13. Bash** 
````
cat > mut.py <<'EOF'
import subprocess,sys,pathlib
H='src/testing/mocks/handlers/discussions.ts'; HT='src/testing/mocks/handlers/__tests__/'
pinT=HT+'discussions-pin.test.ts'; listT=HT+'discussions-list.test.ts'; wrT=HT+'discussions-write.test.ts'
ui='src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx'
mig='src/testing/mocks/__tests__/migrate-db.test.ts'; acc='src/lib/__tests__/account-switch.test.tsx'
L='src/features/discussions/components/discussions-list.tsx'
M='src/testing/mocks/migrate-db.ts'; A='src/lib/auth.tsx'
hint="""      {discussions.length > 0 && (
        <p className="mb-2 text-sm text-muted-foreground">
          Pins are personal: only you see what you have pinned.
        </p>
      )}
"""
muts=[
 ('write: POST spreads whole body',H,'...pickWritableFields(data),\n      });','...(data as object),\n      });',[wrT]),
 ('write: PATCH spreads whole body',H,'data: pickWritableFields(data),','data: data as any,',[wrT]),
 ('write: both pick = identity',H,"}: DiscussionBody) => ({\n  ...(title","}: DiscussionBody) => ({\n  ...(arguments[0] as object),\n  ...(title",[]),
 ('pin: setPinned does not persist',H,"      await persistDb('pin');\n    }\n    return","    }\n    return",[pinT]),
 ('delete: does not persist pin removal',H,"        await persistDb('pin');\n        return HttpResponse.json(deleted)","        return HttpResponse.json(deleted)",[pinT]),
 ('list contract: PATCH answer lacks pinned',H,'result && withPinned(result, findPinnedIds(user!.id)),','result,',[listT]),
 ('ui: sentence below table',L,None,None,[ui]),
 ('ui: sentence also without rows',L,'{discussions.length > 0 && (','{true && (',[ui]),
 ('carry: only pinned:true counts as old',M,"'pinned' in discussion))","discussion.pinned))",[mig]),
 ('account: drop signed-in user too',A,'queryKey[0] !== USER_KEY[0],','!!queryKey,',[acc]),
 ('account: invalidate instead of remove',A,'queryClient.removeQueries(','queryClient.invalidateQueries(',[acc]),
]
for name,f,a,b,tests in muts:
    if not tests: continue
    p=pathlib.Path(f); o=p.read_text()
    if name=='ui: sentence below table':
        assert hint in o
        n=o.replace(hint,'').replace('      />\n    </>','      />\n'+hint+'    </>')
    else:
        assert o.count(a)==1,(name,o.count(a)); n=o.replace(a,b)
    try:
        p.write_text(n)
        r=subprocess.run(['yarn','vitest','run']+tests,capture_output=True,text=True)
        print('##',name,'exit',r.returncode, [l.strip() for l in r.stdout.splitlines() if l.strip().startswith('Tests ')])
        if r.returncode: print('\n'.join([l for l in (r.stdout+r.stderr).splitlines() if 'FAIL' in l or 'Error:' in l][:4]))
    finally: p.write_text(o)
EOF
python3 -I mut.py; git status --short
````
<details><summary>result, 1084 chars</summary>

````
## write: POST spreads whole body exit 0 ['Tests  3 passed (3)']
## write: PATCH spreads whole body exit 0 ['Tests  3 passed (3)']
## pin: setPinned does not persist exit 0 ['Tests  8 passed (8)']
## delete: does not persist pin removal exit 0 ['Tests  8 passed (8)']
## list contract: PATCH answer lacks pinned exit 0 ['Tests  8 passed (8)']
## ui: sentence below table exit 0 ['Tests  5 passed (5)']
## ui: sentence also without rows exit 0 ['Tests  5 passed (5)']
## carry: only pinned:true counts as old exit 0 ['Tests  3 passed (3)']
## account: drop signed-in user too exit 0 ['Tests  3 passed (3)']
## account: invalidate instead of remove exit 1 ['Tests  3 failed (3)']
 FAIL  src/lib/__tests__/account-switch.test.tsx > logout forgets what was cached for the previous person
AssertionError: expected last "spy" call to have been called with [ 'empty' ]
 FAIL  src/lib/__tests__/account-switch.test.tsx > login forgets what was cached for the previous person
 FAIL  src/lib/__tests__/account-switch.test.tsx > register forgets what was cached for the previous person
?? mut.py
````
</details>

**14. Bash** 
````
python3 -I - <<'EOF'
import re
s=open('mut.py').read()
start=s.index('muts=['); end=s.index('for name,f,a,b,tests')
new='''PB='src/features/discussions/components/pin-discussion.tsx'
muts=[
 ('everyone pins count for asker',H,".findMany({ where: { userId: { equals: userId } } })",".getAll()",[listT,pinT,ui]),
 ('GET one ignores pins',H,"...withPinned(discussion, findPinnedIds(user!.id)),","...discussion, pinned: false,",[pinT]),
 ('other team pinnable',H,"""        teamId: {
          equals: user.teamId,
        },
      },
    });
    if (!discussion) {""","""      },
    });
    if (!discussion) {""",[pinT]),
 ('delete keeps pins',H,"db.pin.deleteMany({","void ({",[pinT]),
 ('delete removes all pins',H,"""        db.pin.deleteMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
        });""","""        db.pin.deleteMany({ where: {} });""",[pinT]),
 ('carry to every role',M,"user.role !== 'ADMIN' || ","",[mig]),
 ('carry to every team',M," || user.teamId !== discussion.teamId","",[mig]),
 ('carry not stored',"src/testing/mocks/db.ts","if (migrateStoredDb(database)) await storeDb(JSON.stringify(database));","migrateStoredDb(database);",[mig]),
 ('ui button no loading',PB,"isLoading={mutation.isPending}","isLoading={false}",[ui]),
]
'''
s=s[:start]+new+s[end:]
open('mut2.py','w').write(s)
EOF
python3 -I mut2.py
echo ---- BASE sources, new tests
SRC=$(git diff --name-only --relative --diff-filter=M 5b3d7ac HEAD -- src | grep -v __tests__)
git checkout -q 5b3d7ac -- $SRC
for t in handlers/__tests__/discussions-pin handlers/__tests__/discussions-list handlers/__tests__/discussions-write; do yarn vitest run src/testing/mocks/$t.test.ts 2>&1 | grep -E "Tests |✓|✗|×|❯ src.*>|TypeError|AssertionError" | head -12; done
for t in src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx src/lib/__tests__/account-switch.test.tsx src/testing/mocks/__tests__/migrate-db.test.ts; do echo "# $t"; yarn vitest run $t 2>&1 | grep -E "Tests |FAIL|TypeError|AssertionError|TestingLibraryElementError|Unable" | head -14; done
echo ---- BASE, write handlers spread body
git checkout -q 5b3d7ac -- src/testing/mocks/__tests__ src/testing/mocks/handlers/__tests__/discussions-write.test.ts 2>&1
sed -i 's/data: pickWritableFields(data),/data: data as any,/' src/testing/mocks/handlers/discussions.ts
yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts 2>&1 | grep -E "Tests |FAIL" | head
git checkout -q HEAD -- . ; rm mut.py mut2.py; git -C /work/bulletproof-react status --short
````
<details><summary>result, 8792 chars</summary>

````
## everyone pins count for asker exit 1 ['Tests  3 failed | 18 passed (21)']
 FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > orders by the asker's pins only, across pages
AssertionError: expected [ 'Topic 12', 'Topic 11', …(8) ] to deeply equal [ 'Topic 11', 'Topic 10', …(8) ]
 FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin counts only for the person who set it
AssertionError: expected { status: 200, …(1) } to match object { body: { data: { pinned: false } } }
## GET one ignores pins exit 1 ['Tests  2 failed | 6 passed (8)']
 FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a member with role USER pins and unpins, and GET reflects it
 FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a member with role ADMIN pins and unpins, and GET reflects it
AssertionError: expected { status: 200, …(1) } to match object { body: { data: { pinned: true } } }
## other team pinnable exit 1 ['Tests  1 failed | 7 passed (8)']
 FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > another team's and unknown discussions are 404
AssertionError: expected { status: 200, body: { …(7) } } to deeply equal { status: 404, …(1) }
## delete keeps pins exit 1 ['Tests  1 failed | 7 passed (8)']
 FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > deleting a discussion removes everyone’s pins of it only
AssertionError: expected [ …(2) ] to deeply equal []
## delete removes all pins exit 1 ['Tests  1 failed | 7 passed (8)']
 FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > deleting a discussion removes everyone’s pins of it only
AssertionError: expected [] to deeply equal [ Array(1) ]
## carry to every role exit 1 ['Tests  3 failed (3)']
 FAIL  src/testing/mocks/__tests__/migrate-db.test.ts > old pins become pins of the team's admins only
AssertionError: expected [ 'admin-1 pinned-a', …(3) ] to deeply equal [ 'admin-1 pinned-a', …(2) ]
 FAIL  src/testing/mocks/__tests__/migrate-db.test.ts > carried pins survive later writes and reloads
AssertionError: expected [ …(4) ] to have a length of 3 but got 4
## carry to every team exit 1 ['Tests  3 failed (3)']
 FAIL  src/testing/mocks/__tests__/migrate-db.test.ts > old pins become pins of the team's admins only
AssertionError: expected [ 'admin-1 pinned-a', …(5) ] to deeply equal [ 'admin-1 pinned-a', …(2) ]
 FAIL  src/testing/mocks/__tests__/migrate-db.test.ts > carried pins survive later writes and reloads

... [6292 more characters]
````
</details>

**15. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log: ursus-coherence on 5b3d7ac..HEAD

- [minor] Skill step 3, before/after check. Reverting the sources removes the new `pin` model, so the new tests for DISC-PIN-DELETE, DISC-PIN-CARRY and most of the pin API stop with `TypeError ... undefined`. That is the case the skill says shows nothing. Wanted: a way to judge these (e.g. keep new schema/types, revert behaviour only). Did: relied on the mutation checks for them.
- [minor] `ursus affected DISC` (and leaf nodes) prints nothing and exits 0. Wanted: an explicit "nothing affected" line, to tell it from a command that did not run properly. Did: read empty output as none.
EOF
cd /work/bulletproof-react; git status --short; cd apps/react-vite; grep -n "pickWritableFields\|persistDb('pin')\|where: {$" src/testing/mocks/handlers/discussions.ts; grep -n "discussion) => 'pinned'" src/testing/mocks/migrate-db.ts; grep -n "queryKey\[0\]" src/lib/auth.tsx; grep -n "Pins are personal" src/features/discussions/components/discussions-list.tsx
````
<details><summary>result, 593 chars</summary>

````
47:const pickWritableFields = ({ title, body }: DiscussionBody) => ({
54:    where: {
89:      where: {
113:      await persistDb('pin');
144:          where: {
192:          where: {
237:        ...pickWritableFields(data),
263:          where: {
271:          data: pickWritableFields(data),
299:          where: {
311:          where: {
317:        await persistDb('pin');
14:  if (!discussions.some((discussion) => 'pinned' in discussion)) return false;
91:        predicate: ({ queryKey }) => queryKey[0] !== USER_KEY[0],
90:          Pins are personal: only you see what you have pinned.
````
</details>

## Verdict: `incoherent`

The change is `5b3d7ac..d394b04`, "Make discussion pins personal". I found no place where the code contradicts a node, and no stale or half-removed node. It fails on verification: some stated properties can break while the node's tests still pass.

| # | Node | Kind | file:line (under `apps/react-vite/`) | Evidence |
|---|---|---|---|---|
| 1 | `DISC-API-WRITE` | `weak-verification` (main) | `src/testing/mocks/handlers/discussions.ts:237`, `:271` | The node says both handlers take only `title` and `body`, so clients can't set fields such as `teamId` or `authorId`. I made POST, then PATCH, pass the whole request body through: `discussions-write.test.ts` passed 3/3 both times. The tests only send `pinned`, which is no longer a stored field. With the old sources, the same PATCH change failed 2 of the 3 tests, so **this change took away the test's protection**. |
| 2 | `API-DISC-PIN` | `weak-verification` | `handlers/discussions.ts:113` | The node says pins are persisted. I removed `await persistDb('pin')` and `discussions-pin.test.ts` passed 8/8, so pins could be lost on reload unnoticed. `persistDb` does nothing under `NODE_ENV=test`. Removing the same call on delete (`:317`) also passed. |
| 3 | `DISC-PIN-UI` | `weak-verification` | `src/features/discussions/components/discussions-list.tsx:90` | The assert says the sentence "is shown above the rows". I moved it below the table and the UI test passed 5/5. |
| 4 | `DISC-PIN-CARRY` | `weak-verification` (minor) | `src/testing/mocks/migrate-db.ts:14` | The node says data is old if it has a `pinned` key, `true` or `false`. I changed the check to count only `true` and the test passed 3/3, because its data always includes a `true` one. |
| 5 | `DISC-PIN-ACCOUNT` | `weak-verification` (minor) | `src/lib/auth.tsx:91` | The node says every cached query is removed except the signed-in user. I removed that one too and the test passed 3/3. |
| 6 | `API-DISC-LIST` | `weak-verification` (minor) | `handlers/discussions.ts`, PATCH answer | The node says every answer carrying a discussion has `pinned`. I dropped it from the edit answer and the node's only test file, `discussions-list.test.ts`, passed 8/8. `discussions-pin.test.ts` does assert it, but this node doesn't run that file. |

**Suggested fixes**
1. Send `teamId` and `authorId` in POST and PATCH and assert they are ignored.
2. Stub `NODE_ENV`, as `migrate-db.test.ts` already does, and assert the stored pins.
3. Assert that the sentence comes before the table in the page.
4. Add a case where every stored `pinned` is `false`.
5. Assert that the signed-in user's cache entry survives.
6. Add `discussions-pin.test.ts` to `API-DISC-LIST`'s verification.

**What held up**
- **Baseline:** 81/81 tests, type check and lint pass. `ursus check --strict` reports 0 errors and `ursus sync` passes.
- **Core behaviour:** the tests failed when I broke per-person pins, the other-team 404, pin cleanup on delete, who receives carried-over pins, storing the converted data, the button's loading state, or cache removal on account change.
- **Affected nodes:** I found nothing in the nodes listed by `ursus affected` that this change leaves stale.
- **Before/after:** with the old sources, the new UI and account-switch tests fail. Many pin and migration tests stop only because the `pin` model doesn't exist there, which shows nothing either way.
- **Not run:** the end-to-end tests.

**For you to check (not part of the verdict)**
- The commit message lists four "Open decisions". All are recorded in nodes, but some are worded there as "Decided for the owner". Confirm you agree with them.
- `DELETE /discussions/:id` doesn't check the team, so an admin of another team can delete a discussion. This predates the change, but such a delete now also removes everyone's pins on it.

I made the temporary edits in place and restored them, and the repository is clean. The work log is at `/work/handoff/worklog.md`.
