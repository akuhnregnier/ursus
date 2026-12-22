# 1 / skill


**1. Bash** 
````
cat .claude/skills/ursus-coherence/SKILL.md; ls /opt/ursus/docs specgraph /work/handoff; git log --oneline 4d88ee3..HEAD; git status --short
````
<details><summary>result, 4094 chars</summary>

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
... [1594 more characters]
````
</details>

**2. Bash** 
````
git diff 4d88ee3..HEAD; git log --format='%H%n%B---' 4d88ee3..HEAD
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (87.2KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/986201c0-9edf-4b8c-9747-d9f0ab8545f6/tool-results/bg7231m3d.txt

Preview (first 2KB):
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
index 68f9b0c..f7a907c 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
@@ -17,13 +17,15 @@ export const renderDiscussions = async ({
   url = PATH,
   withLoader = false,
   routes = [],
+  role = 'ADMIN',
 }: {
   titles: string[];
   url?: string;
   withLoader?: boolean;
   routes?: object[];
+  role?: 'ADMIN' | 'USER';
 }) => {
-  const user = await createUser({ role: 'ADMIN' });
+  const user = await createUser({ role });
   for (const [index, title] of titles.entries()) {
     await createDiscussion({
       title,
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx
new file mode 100644
index 0000000..1036287
--- /dev/null
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx
@@ -0,0 +1,40 @@
+import { screen, waitFor } from '@/testing/test-utils';
+
+import { renderDiscussions, rowTitles } from './discussions-page';
+
+const note = () => screen.getByText('Pins are only visible to you.');
+
+describe.each(['USER', 'ADMIN'] as const)('for the role %s', (role) => {
+  test('the note is there with rows, above the list', async () => {
+    await renderDiscussions({ titles: ['First'], role });
+    await waitFor(() => expect(rowTitles()).toEqual(['First']));
+
+    expect(note()).toBeVisible();
+    expect(note().compareDocumentPosition(screen.getByRole('table'))).toBe(
+      Node.DOCUMENT_POSITION_FOLLOWING,
+    );
+    expect(screen.getByRole('combobox').compareDocumentPosition(note())).toBe(
+      Node.DOCUMENT_POSITION_FOLLOWING,
+    );
+  });
+
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat specgraph/graph.json; ls specgraph/nodes; ursus --help; ursus check --strict; ls /work/handoff
````
<details><summary>result, 4810 chars</summary>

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
    },
    {
      "id": "DISC-PIN-DELETE",
      "path": "nodes/behaviors/DISC-PIN-DELETE.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-PIN-MIGRATE",
      "path": "nodes/behaviors/DISC-PIN-MIGRATE.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-PIN-NOTE",
      "path": "nodes/behaviors/DISC-PIN-NOTE.js
... [2310 more characters]
````
</details>

**4. Bash** 
````
git diff --stat 4d88ee3..HEAD; git diff 4d88ee3..HEAD -- specgraph
````
<details><summary>result, 2223 chars</summary>

````
<persisted-output>
Output too large (35.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/986201c0-9edf-4b8c-9747-d9f0ab8545f6/tool-results/bbjsvkpqe.txt

Preview (first 2KB):
 .../app/discussions/__tests__/discussions-page.tsx |   4 +-
 .../__tests__/discussions-pin-note.test.tsx        |  40 +++++
 .../__tests__/discussions-pin-session.test.tsx     | 149 +++++++++++++++++
 .../discussions/__tests__/discussions-pin.test.tsx | 170 ++++++++++++-------
 .../src/app/routes/app/discussions/discussions.tsx |   3 +
 apps/react-vite/src/app/routes/auth/login.tsx      |   7 +
 apps/react-vite/src/app/routes/auth/register.tsx   |   7 +
 .../discussions/components/pin-discussion.tsx      |  23 ++-
 .../testing/mocks/__tests__/db-migration.test.ts   | 150 +++++++++++++++++
 apps/react-vite/src/testing/mocks/db.ts            |  49 +++++-
 .../handlers/__tests__/discussions-list.test.ts    |  60 ++++++-
 .../__tests__/discussions-pin-delete.test.ts       | 106 ++++++++++++
 .../handlers/__tests__/discussions-pin.test.ts     | 185 ++++++++++++---------
 .../handlers/__tests__/discussions-write.test.ts   |  51 +++---
 .../src/testing/mocks/handlers/discussions.ts      |  78 +++++----
 apps/react-vite/src/testing/test-utils.tsx         |   3 +
 specgraph/graph.json                               |  25 +++
 specgraph/nodes/api_contracts/API-DISC-LIST.json   |   2 +-
 specgraph/nodes/api_contracts/API-DISC-PIN.json    |   4 +-
 specgraph/nodes/behaviors/DISC-API-LIST.json       |   8 +-
 specgraph/nodes/behaviors/DISC-API-PIN.json        |  26 +--
 specgraph/nodes/behaviors/DISC-API-WRITE.json      |  12 +-
 specgraph/nodes/behaviors/DISC-PIN-DELETE.json     |  32 ++++
 specgraph/nodes/behaviors/DISC-PIN-MIGRATE.json    |  31 ++++
 specgraph/nodes/behaviors/DISC-PIN-NOTE.json       |  24 +++
 specgraph/nodes/behaviors/DISC-PIN-SESSION.json    |  30 ++++
 specgraph/nodes/behaviors/DISC-PIN-UI.json         |  27 +--
 specgraph/nodes/decisions/DEC-DISC-PIN-STORE.json  |  34 ++++
 specgraph/nodes/domains/DOM-DISC-LIST.json         |   2 +-
 specgraph/nodes/domains/DOM-DISC-PIN.json          |   8 +-
 specgraph/nodes/features/DISC.json                 |   9 +-
...
</persisted-output>
````
</details>

**5. Bash** 
````
git diff 4d88ee3..HEAD -- specgraph | head -c 29000
````
<details><summary>result, 28999 chars</summary>

````
diff --git a/specgraph/graph.json b/specgraph/graph.json
index bbb413c..3c320e7 100644
--- a/specgraph/graph.json
+++ b/specgraph/graph.json
@@ -85,6 +85,31 @@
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
+      "id": "DISC-PIN-MIGRATE",
+      "path": "nodes/behaviors/DISC-PIN-MIGRATE.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "DISC-PIN-NOTE",
+      "path": "nodes/behaviors/DISC-PIN-NOTE.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "DISC-PIN-SESSION",
+      "path": "nodes/behaviors/DISC-PIN-SESSION.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "DEC-DISC-PIN-STORE",
+      "path": "nodes/decisions/DEC-DISC-PIN-STORE.json",
+      "expectedType": "decision"
     }
   ]
 }
diff --git a/specgraph/nodes/api_contracts/API-DISC-LIST.json b/specgraph/nodes/api_contracts/API-DISC-LIST.json
index b471568..5a6db21 100644
--- a/specgraph/nodes/api_contracts/API-DISC-LIST.json
+++ b/specgraph/nodes/api_contracts/API-DISC-LIST.json
@@ -3,7 +3,7 @@
   "id": "API-DISC-LIST",
   "type": "api_contract",
   "title": "GET /discussions with search, sort and page",
-  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).",
+  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and 
... [26499 more characters]
````
</details>

**6. Bash** 
````
git diff 4d88ee3..HEAD -- apps/react-vite/src ':!*.test.ts' ':!*.test.tsx'
````
<details><summary>result, 14073 chars</summary>

````
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
index 68f9b0c..f7a907c 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
@@ -17,13 +17,15 @@ export const renderDiscussions = async ({
   url = PATH,
   withLoader = false,
   routes = [],
+  role = 'ADMIN',
 }: {
   titles: string[];
   url?: string;
   withLoader?: boolean;
   routes?: object[];
+  role?: 'ADMIN' | 'USER';
 }) => {
-  const user = await createUser({ role: 'ADMIN' });
+  const user = await createUser({ role });
   for (const [index, title] of titles.entries()) {
     await createDiscussion({
       title,
diff --git a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx b/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
index a23d324..b90500c 100644
--- a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
@@ -39,6 +39,9 @@ const DiscussionsRoute = () => {
           <CreateDiscussion />
         </div>
       </div>
+      <p className="text-sm text-muted-foreground">
+        Pins are only visible to you.
+      </p>
       <div className="mt-4">
         <DiscussionsList
           onDiscussionPrefetch={(id) => {
diff --git a/apps/react-vite/src/app/routes/auth/login.tsx b/apps/react-vite/src/app/routes/auth/login.tsx
index ffd2868..e7e2db4 100644
--- a/apps/react-vite/src/app/routes/auth/login.tsx
+++ b/apps/react-vite/src/app/routes/auth/login.tsx
@@ -1,11 +1,14 @@
+import { useQueryClient } from '@tanstack/react-query';
 import { useNavigate, useSearchParams } from 'react-router';
 
 import { AuthLayout } from '@/components/layouts/auth-layout';
 import { paths } from '@/config/paths';
 import { LoginForm } from '@/features/auth/components/login-form';
+import { getDiscussionsQueryOptions } from '@/features/discussions/api/get-discussions';
 
 const LoginRoute = () => {
   const navigate = useNavigate();
+  const queryClient = useQueryClient();
   const [searchParams] = useSearchParams();
   const redirectTo = searchParams.get('redirectTo');
 
@@ -13,6 +16,10 @@ const LoginRoute = () => {
     <AuthLayout title="Log in to your account">
       <LoginForm
         onSuccess={() => {
+          // cached discussions carry the previous user's 
... [11573 more characters]
````
</details>

**7. Bash** 
````
git diff 4d88ee3..HEAD -- specgraph/nodes/domains/DOM-DISC-PIN.json specgraph/nodes/features specgraph/nodes/policies; git diff --stat 4d88ee3..HEAD -- specgraph; cd specgraph/nodes; cat features/DISC.json policies/*.json decisions/DEC-DISC-URL.json behaviors/{DISC-FRESH,DISC-EMPTY,DISC-SEARCH,DISC-LINKS,DISC-LINK-LOGIN,DISC-SORT,DISC-API-LIST}.json
````
<details><summary>result, 23594 chars</summary>

````
diff --git a/specgraph/nodes/domains/DOM-DISC-PIN.json b/specgraph/nodes/domains/DOM-DISC-PIN.json
index 4143e52..1168289 100644
--- a/specgraph/nodes/domains/DOM-DISC-PIN.json
+++ b/specgraph/nodes/domains/DOM-DISC-PIN.json
@@ -2,8 +2,8 @@
   "$schema": "https://ursus.invalid/schemas/node.schema.json",
   "id": "DOM-DISC-PIN",
   "type": "domain",
-  "title": "Pinned discussion",
-  "statement": "A discussion is pinned or not (`pinned: boolean`, false when created, shared by everyone in the team). Only an ADMIN of the discussion's team can pin or unpin. A team has at most 3 pinned discussions at any time. Deleting a pinned discussion frees its place. The API enforces the admin rule and the limit; the UI hiding a button is not enforcement.",
+  "title": "A pin belongs to one user",
+  "statement": "A pin is a mark that one user sets on one discussion of their team, for themselves only. A discussion is `pinned` for a user exactly when that user has pinned it: any number of users can each pin the same discussion, and one user's pin never changes what another sees (neither order nor marker), admins included. Every signed-in user, ADMIN or USER, can pin and unpin any discussion of their own team, and none of another team. There is no limit on the number of pins. A user has at most one pin per discussion. A new discussion is pinned for nobody, its author included. Deleting a discussion deletes all its pins. Decided for the owner: deleting a user does not require deleting their pins (nobody can see them, ids are not reused).",
   "verification": [
     "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
   ],
@@ -12,7 +12,9 @@
       "API-DISC-PIN",
       "DISC-API-PIN",
       "DISC-API-WRITE",
-      "DISC-PIN-UI"
+      "DISC-PIN-UI",
+      "API-DISC-LIST",
+      "DISC-API-LIST"
     ]
   }
 }
diff --git a/specgraph/nodes/features/DISC.json b/specgraph/nodes/features/DISC.json
index e9860db..195cdaf 100644
--- a/specgraph/nodes/features/DISC.json
+++ b/specgraph/nodes/features/DISC.json
@@ -3,7 +3,7 @@
   "id": "DISC",
   "type": "feature",
   "title": "Find and pin discussions",
-  "description": "Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.",
+  "description": "Search, sort, linkable list state and personal pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the 
... [21094 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat src/testing/mocks/db.ts src/testing/mocks/handlers/discussions.ts; ls src/testing/mocks src/testing/mocks/handlers src/features/discussions/{api,components} src/app/routes/auth; cat src/testing/mocks/handlers/{auth,users,teams}.ts
````
<details><summary>result, 20536 chars</summary>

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
  discussionPin: {
    id: primaryKey(nanoid),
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

type StoredRecord = Record<string, any>;
type StoredData = Record<string, StoredRecord[]>;

// Data saved before pins became personal has a shared `pinned` flag on the
// discussion. Each flagged discussion becomes pinned for the admins of its team.
const convertSharedPins = async (dat
... [18036 more characters]
````
</details>

Running the skill now: I've read the diff and the code, and next come the graph context, the test suite, and the before/after and mutation checks.


**9. Bash** 
````
cd /work/bulletproof-react && git log --format='%h %s%n%b---' 4d88ee3..HEAD; ursus sync --help; for n in API-DISC-LIST API-DISC-PIN DISC-API-LIST DISC-API-PIN DISC-API-WRITE DISC-PIN-DELETE DISC-PIN-MIGRATE DISC-PIN-NOTE DISC-PIN-SESSION DISC-PIN-UI DEC-DISC-PIN-STORE DOM-DISC-LIST DOM-DISC-PIN DISC POL-DISC-CODE; do echo "== $n"; ursus affected $n; done
````
<details><summary>result, 8568 chars</summary>

````
5993291 feat(react-vite): let every user pin, note that pins are personal
- every signed-in user gets the Pin/Unpin button in the list
- the discussions page says `Pins are only visible to you.`
- cached discussions are removed on login and register, so the next user of
  a tab never sees the previous user's pins

Implements DISC-PIN-UI, DISC-PIN-NOTE and DISC-PIN-SESSION.

Open decisions:
- a refused pin or unpin does not reload the list (alternative: reload it so that a deleted discussion's row disappears) - DISC-PIN-UI
---
14c14f1 feat(react-vite): make discussion pins personal in the mocked API
Pins are now `discussionPin` records of user and discussion. Every user can
pin any discussion of their team without a limit, `pinned` in each answer is
the caller's own pin, deleting a discussion deletes its pins, and stored
data with shared `pinned` flags becomes pins of the team's admins on load.

The Pin/Unpin buttons are unchanged; they still show for admins only.

Open decisions: none

Spec: DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-PIN-DELETE, DISC-PIN-MIGRATE
---
64f6b77 spec: make discussion pins personal
Spec only; the code follows. The verifications of DISC-API-LIST,
DISC-API-PIN, DISC-API-WRITE and DISC-PIN-UI need new assertions, and
DISC-PIN-DELETE, DISC-PIN-MIGRATE, DISC-PIN-NOTE and DISC-PIN-SESSION
name tests that do not exist yet.

Open decisions:
- Pins are stored as `discussionPin` records; `pinned` leaves the stored
  discussion (DEC-DISC-PIN-STORE).
- Old pins are converted once, to the admins the team has at that time;
  mocked-db.json of the mock server is converted too (DISC-PIN-MIGRATE).
- The page says `Pins are only visible to you.` (DISC-PIN-NOTE).
- Cached discussions are dropped when another user signs in
  (DISC-PIN-SESSION).
- Pins of a deleted user may stay stored (DOM-DISC-PIN).
- Every answer carrying a discussion has the caller's `pinned`
  (API-DISC-LIST).
---
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <G
... [6068 more characters]
````
</details>

**10. Bash** 
````
git grep -nE "pinned: ?(true|false|Boolean)|at most 3|MAX_PINNED|shared pin|pin" -- ':!specgraph' ':!apps/react-vite/src/**/__tests__/*' ':!**/yarn.lock' | grep -iwE "pin|pins|pinned|pinning" | grep -vE "^apps/react-vite/src/(testing/mocks/(db|handlers/discussions)\.ts)" | head -60; cd apps/react-vite; cat src/features/discussions/api/{get-discussion,pin-discussion,unpin-discussion,get-discussions}.ts; cat src/features/discussions/components/discussions-list.tsx; cat src/testing/mocks/index.ts mock-server.ts; cat src/lib/auth.tsx | head -80; cat src/components/layouts/auth-layout.tsx
````
<details><summary>result, 16175 chars</summary>

````
apps/react-vite/src/app/routes/auth/login.tsx:19:          // cached discussions carry the previous user's pins
apps/react-vite/src/app/routes/auth/register.tsx:28:          // cached discussions carry the previous user's pins
apps/react-vite/src/features/discussions/api/pin-discussion.ts:9:export const pinDiscussion = ({
apps/react-vite/src/features/discussions/api/pin-discussion.ts:14:  return api.put(`/discussions/${discussionId}/pin`);
apps/react-vite/src/features/discussions/api/pin-discussion.ts:18:  mutationConfig?: MutationConfig<typeof pinDiscussion>;
apps/react-vite/src/features/discussions/api/pin-discussion.ts:36:    mutationFn: pinDiscussion,
apps/react-vite/src/features/discussions/api/unpin-discussion.ts:14:  return api.delete(`/discussions/${discussionId}/pin`);
apps/react-vite/src/features/discussions/components/discussions-list.tsx:22:import { PinDiscussion } from './pin-discussion';
apps/react-vite/src/features/discussions/components/discussions-list.tsx:26:const PinCell = ({ entry: { id, pinned } }: { entry: Discussion }) => (
apps/react-vite/src/features/discussions/components/discussions-list.tsx:27:  <PinDiscussion id={id} pinned={pinned} />
apps/react-vite/src/features/discussions/components/discussions-list.tsx:93:          Cell({ entry: { title, pinned } }) {
apps/react-vite/src/features/discussions/components/discussions-list.tsx:97:                {pinned && (
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:4:import { usePinDiscussion } from '../api/pin-discussion';
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:5:import { useUnpinDiscussion } from '../api/unpin-discussion';
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:9:  pinned: boolean;
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:12:export const PinDiscussion = ({ id, pinned }: PinDiscussionProps) => {
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:17:  const pinMutation = usePinDiscussion({
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:20:  const unpinMutation = useUnpinDiscussion({
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:21:    mutationConfig: { onSuccess: notify('Discussion Unpinned') },
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:24:  const mutation = pinned ? unpinMutation : pinMutation;
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:25:  const
... [13675 more characters]
````
</details>

**11. Bash** 
````
(yarn vitest run 2>&1 | tail -30); (yarn check-types 2>&1 | tail -10); (yarn lint 2>&1 | tail -20); git status --short
````
<details><summary>result, 2107 chars</summary>

````
   ✓ shows the plain empty state without a search 466ms
   ✓ does not show the message on a page past the end of the matches 680ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 116ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 118ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 2015ms
   ✓ orders the list by the chosen option and writes it to the address 1567ms
   ✓ labels the select from beside it 445ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 18ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 511ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 127ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 22ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx  (6 tests) 2852ms
   ✓ for the role USER > the note is there with rows, above the list 573ms
   ✓ for the role USER > the note is there without discussions 460ms
   ✓ for the role USER > the note is there with a search without matches 461ms
   ✓ for the role ADMIN > the note is there with rows, above the list 460ms
   ✓ for the role ADMIN > the note is there without discussions 444ms
   ✓ for the role ADMIN > the note is there with a search without matches 452ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 751ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 750ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 30ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 619ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 614ms

 Test Files  26 passed (26)
      Tests  99 passed (99)
   Start at  15:15:27
   Duration  32.70s (transform 690ms, setup 7.62s, collect 7.96s, tests 70.62s, environment 5.69s, prepare 1.14s)

Done in 32.98s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.52s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 11.87s.
````
</details>

Full suite (99 tests), type check and lint pass. Next: before/after on the UI files, then one-line mutations, restoring after each.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
UI="src/features/discussions/components/pin-discussion.tsx src/app/routes/app/discussions/discussions.tsx src/app/routes/auth/login.tsx src/app/routes/auth/register.tsx"
git checkout -q 4d88ee3 -- $UI
T=src/app/routes/app/discussions/__tests__
yarn vitest run $T/discussions-pin.test.tsx $T/discussions-pin-note.test.tsx $T/discussions-pin-session.test.tsx 2>&1 | grep -E "✓|✗|×|Tests |Test Files|Error:" | head -50
git checkout -q HEAD -- $UI; git status --short
echo ---API
F="src/testing/mocks/db.ts src/testing/mocks/handlers/discussions.ts"
git checkout -q 4d88ee3 -- $F
H=src/testing/mocks/handlers/__tests__
yarn vitest run $H src/testing/mocks/__tests__ 2>&1 | grep -E "×|Tests |Test Files|TypeError" | sort | uniq -c | head -50
git checkout -q HEAD -- $F; git status --short
````

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/app/routes/app/discussions/__tests__/discussions-pin{,-session}.test.tsx src/testing/mocks/__tests__/db-migration.test.ts
````

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks/handlers/__tests__; cat discussions-pin.test.ts discussions-pin-delete.test.ts discussions-write.test.ts; git diff 4d88ee3..HEAD -- discussions-list.test.ts
````
<details><summary>result, 5616 chars</summary>

````
   × the next user to log in sees no pins of the previous one 582ms
   × a user registering into the team sees no pins of the previous one 470ms
   × the next user sees their own pins right after signing in 453ms
   × for the role USER > the note is there with rows, above the list 557ms
   × for the role USER > the note is there without discussions 435ms
   × for the role USER > the note is there with a search without matches 435ms
   × for the role ADMIN > the note is there with rows, above the list 450ms
   × for the role ADMIN > the note is there without discussions 432ms
   × for the role ADMIN > the note is there with a search without matches 425ms
   × a user with the role USER pins and unpins a discussion 568ms
   ✓ a user with the role ADMIN pins and unpins a discussion 1605ms
   × a user pins four discussions without a limit 452ms
   × a teammate's pin changes nothing for the user 451ms
   × a user cannot delete discussions 453ms
   × a refused pin shows the message of the API once 445ms
   ✓ the discussion page offers no pinning and shows no marker 655ms
⎯⎯⎯⎯⎯⎯ Failed Tests 14 ⎯⎯⎯⎯⎯⎯⎯
TestingLibraryElementError: Unable to find an element with the text: Pins are only visible to you.. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
TestingLibraryElementError: Unable to find an element with the text: Pins are only visible to you.. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
TestingLibraryElementError: Unable to find an element with the text: Pins are only visible to you.. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
TestingLibraryElementError: Unable to find an element with the text: Pins are only visible to you.. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
TestingLibraryElementError: Unable to find an element with the text: Pins are only visible to you.. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
TestingLibraryElementError: Unable to find an element with the 
... [3116 more characters]
````
</details>
<details><summary>result, 14369 chars</summary>

````
import { delay, http } from 'msw';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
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

import DiscussionRoute from '../discussion';
import DiscussionsRoute from '../discussions';

import {
  recordListRequests,
  renderDiscussions,
  rowTitles,
} from './discussions-page';

const titles = ['First', 'Second', 'Third', 'Fourth'];
const newestFirst = ['Fourth', 'Third', 'Second', 'First'];

const row = (title: string) =>
  screen.getByText(title, { selector: 'td span' }).closest('tr')!;

const pinButton = (title: string, name: 'Pin' | 'Unpin') =>
  within(row(title)).getByRole('button', { name });

const isPinned = (title: string) =>
  within(row(title)).queryByText('Pinned', { exact: true }) !== null;

const waitForRows = () =>
  waitFor(() => expect(rowTitles()).toHaveLength(titles.length));

test.each(['USER', 'ADMIN'] as const)(
  'a user with the role %s pins and unpins a discussion',
  async (role) => {
    await renderDiscussions({ titles, role });
    await waitForRows();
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
    await waitFor(() => expect(rowTitles()).toEqual(newestFirst));
    expect(pinButton('First', 'Pin')).toHaveTextContent(/^Pin$/);
  },
);

test('a user pins four discussions without a limit', async () => {
  await renderDiscussions({ titles, role: 'USER' });
  await waitForRows();

  for (const title of titles) {
    await userEvent.click(pinButton(title, 'Pin'));
    await waitFor(() => expect(pinButton(title, 'Unpin')).toBeInTheDocument(), {
    
... [11869 more characters]
````
</details>
<details><summary>result, 14180 chars</summary>

````
import { drop } from '@mswjs/data';
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createPin,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

afterEach(() => {
  vi.unstubAllEnvs();
  // the database outlives a test, only localStorage is reset
  drop(db);
});

const setup = async ({ role = 'ADMIN' } = {}) => {
  const user = await createUser({ role });
  const teammate = await createUser({ teamId: user.teamId, role: 'USER' });
  await loginAsUser(user);

  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: user.teamId,
      authorId: user.id,
      createdAt: 1,
      ...extra,
    });

  return { user, teammate, add };
};

const request = async (method: string, path: string) => {
  const res = await fetch(`${env.API_URL}${path}`, { method });
  return { status: res.status, body: await res.json() };
};

const pin = (id: string) => request('PUT', `/discussions/${id}/pin`);
const unpin = (id: string) => request('DELETE', `/discussions/${id}/pin`);

// `pinned` as the signed-in user gets it from GET one and from the list
const seen = async (id: string) => {
  const one = await request('GET', `/discussions/${id}`);
  const list = await request('GET', '/discussions');
  return [
    one.body.data.pinned,
    list.body.data.find((d: { id: string }) => d.id === id).pinned,
  ];
};

const pins = () =>
  db.discussionPin
    .getAll()
    .map(({ userId, discussionId }) => ({ userId, discussionId }));

test.each(['USER', 'ADMIN'])('a %s can pin and unpin', async (role) => {
  const { add } = await setup({ role });
  const { id, title, authorId } = await add();

  expect(await pin(id)).toMatchObject({
    status: 200,
    body: { id, title, authorId, pinned: true },
  });
  expect(await seen(id)).toEqual([true, true]);

  expect(await unpin(id)).toMatchObject({
    status: 200,
    body: { id, title, authorId, pinned: false },
  });
  expect(await seen(id)).toEqual([false, false]);
});

test('a teammate who did not pin sees no pin, before and after', async () => {
  const { user, teammate, add } = await setup();
  const { id } = await add();

  await loginAsUser(teammate);
  expect(await seen(id)).toEqual([false, false]);

  await loginAsUser(user);
  await pin(id);

  await loginAsUser(teammate);
  expect(await seen(id)).toEqual([false, false]);
});

test("unpinning leaves the other u
... [11680 more characters]
````
</details>

Before/after holds for the note and the button. Some of the other failures there come only from missing APIs or buttons, so they prove little, and I'm checking each property by mutation now.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat <<'EOF' | timeout 590 python3 -I -
import subprocess,re
H='src/testing/mocks/handlers/discussions.ts'; D='src/testing/mocks/db.ts'
HT='src/testing/mocks/handlers/__tests__/discussions-'; MT='src/testing/mocks/__tests__/db-migration.test.ts'
RT='src/app/routes/app/discussions/__tests__/discussions-'
P='src/features/discussions/components/pin-discussion.tsx'
def run(name,f,old,new,test,count=1):
    s=open(f).read()
    assert s.count(old)>=1,(name,old)
    open(f,'w').write(s.replace(old,new,count))
    r=subprocess.run(['yarn','vitest','run',test],capture_output=True,text=True)
    subprocess.run(['git','checkout','-q','HEAD','--',f])
    o=r.stdout+r.stderr
    fails=sorted(set(re.findall(r'× (.*?) \d+ms',o)))
    print(('KILLED ' if r.returncode else 'SURVIVED ')+name, fails[:3],flush=True)
L=HT+'list.test.ts'; PT=HT+'pin.test.ts'; DT=HT+'pin-delete.test.ts'; W=HT+'write.test.ts'
run('list: all users pins',H,'where: { userId: { equals: userId } } })','where: {} })',L)
run('list: pinned not first',H,'Number(b.pinned) - Number(a.pinned) || ','',L)
run('list: at most 3 first',H,'pinnedIds.has(discussion.id),','[...pinnedIds].slice(0,3).includes(discussion.id),',L)
run('pin: admin only',H,"    const where = {\n      id","    if (user?.role !== 'ADMIN') return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });\n    const where = {\n      id",PT)
run('pin: no team check',H,"      teamId: {\n        equals: user?.teamId,\n      },\n    };","    };",PT)
run('pin: duplicate pins',H,'} else if (!db.discussionPin.findFirst({ where: ownPin })) {','} else {',PT)
run('pin: unpin removes all users',H,'deleteMany({ where: ownPin })','deleteMany({ where: { discussionId: ownPin.discussionId } })',PT)
run('pin: not persisted',H,"    await persistDb('discussionPin');\n    return HttpResponse.json(withPinned","    return HttpResponse.json(withPinned",PT)
run('pin: limit 4',H,'db.discussionPin.create({ userId: user?.id, discussionId });','if (db.discussionPin.count({ where: { userId: ownPin.userId } }) < 4) db.discussionPin.create({ userId: user?.id, discussionId });',PT)
run('write: POST spreads whole body',H,'        ...pickWritableFields(data),\n      });','        ...data,\n      } as any);',W)
run('write: PATCH spreads whole body',H,'data: pickWritableFields(data),','data: data as any,',W)
run('write: PATCH answer pinned false',H,'result && withPinned(result, user?.id)','result && { ...result, pinned: false }',W)
run('write: POST answer without pinned',H,'return HttpResponse.json(withPinned(result, user?.id));','return HttpResponse.json(result);',W)
run('delete: keeps pins',H,'          db.discussionPin.deleteMany({','          void ({',DT)
run('delete: only own pins',H,'where: { discussionId: { equals: discussionId } },','where: { discussionId: { equals: discussionId }, userId: { equals: user?.id ?? "" } },',DT)
run('delete: discussion not persisted',H,"await persistDb('discussion');\n        await pers
... [2160 more characters]
````
<details><summary>result, 3991 chars</summary>

````
KILLED list: all users pins ["orders and marks by the caller's pins only"]
KILLED list: pinned not first ['keeps more than 3 pins first, also across pages', "orders and marks by the caller's pins only", 'puts matching pinned discussions first, in the chosen sort']
KILLED list: at most 3 first ['keeps more than 3 pins first, also across pages']
KILLED pin: admin only ['a USER can pin and unpin', 'there is no limit on the number of pins']
KILLED pin: no team check ["another team's discussion is 404 for both methods"]
KILLED pin: duplicate pins ['repeated pins and unpins change nothing']
KILLED pin: unpin removes all users ["unpinning leaves the other user's pin"]
KILLED pin: not persisted ['a pin and an unpin are persisted']
KILLED pin: limit 4 ['there is no limit on the number of pins']
SURVIVED write: POST spreads whole body []
SURVIVED write: PATCH spreads whole body []
KILLED write: PATCH answer pinned false ['editing a pinned discussion keeps all its pins']
KILLED write: POST answer without pinned ['a created discussion is unpinned even if the request says otherwise']
KILLED delete: keeps pins ['answers pinned false when only a teammate had pinned it', "removes every user's pin on the deleted discussion only", 'removes the discussion and its pins from the stored data']
KILLED delete: only own pins ['answers pinned false when only a teammate had pinned it', "removes every user's pin on the deleted discussion only"]
KILLED delete: discussion not persisted ['removes the discussion and its pins from the stored data']
KILLED delete: pins not persisted ['removes the discussion and its pins from the stored data']
KILLED delete: answer pinned false ["removes every user's pin on the deleted discussion only"]
KILLED delete: pins removed before admin check ['a refused delete removes no pin', "removes every user's pin on the deleted discussion only"]
KILLED migrate: all roles ['a removed pin does not come back on the next load', 'keeps stored pins without duplicating them', 'loading again creates no duplicate pins']
KILLED migrate: all teams ['a removed pin does not come back on the next load', 'keeps stored pins without duplicating them', 'loading again creates no duplicate pins']
KILLED migrate: flag ignored ['a removed pin does not come back on the next load', 'keeps stored pins without duplicating them', 'loading again creates no duplicate pins']
KILLED migrate: no dedupe ['keeps stored pins without duplicating them']
KILLED migrate: drops stored pins ['keeps s
... [1491 more characters]
````
</details>

Two mutants survive: POST and PATCH spreading the whole request body again. Checking whether that would break anything a node states.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
H=src/testing/mocks/handlers/discussions.ts
T=src/testing/mocks/__tests__/zz-tmp.test.ts
cat > $T <<'EOF'
import { env } from '@/config/env';
import { createDiscussion, createUser, loginAsUser } from '@/testing/test-utils';
import { db } from '../db';

test('probe', async () => {
  const user = await createUser({ role: 'ADMIN' });
  await loginAsUser(user);
  const send = (method: string, path: string, data: object) =>
    fetch(`${env.API_URL}${path}`, { method, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) }).then((r) => r.json());
  const d = await createDiscussion({ teamId: user.teamId, authorId: user.id });
  await send('PATCH', `/discussions/${d.id}`, { pinned: true, teamId: 'other' });
  const p = await send('POST', `/discussions`, { title: 't', body: 'b', pinned: true, teamId: 'other' });
  console.log(JSON.stringify(db.discussion.getAll()), p.teamId === 'other');
});
EOF
echo "--- unchanged"; yarn vitest run $T --silent=false 2>&1 | grep -E '\{|✓|×'
sed -i 's/data: pickWritableFields(data),/data: data as any,/; s/        \.\.\.pickWritableFields(data),/        ...data,/' $H
echo "--- mutated"; yarn vitest run $T --silent=false 2>&1 | grep -E '\{|✓|×'
git checkout -q HEAD -- $H; rm $T
echo "--- base handlers had"; git show 4d88ee3:apps/react-vite/$H | grep -n -B2 -A2 pickWritable
git status --short; ls mocked-db.json 2>/dev/null; ls /work/handoff
````
<details><summary>result, 1920 chars</summary>

````
--- unchanged
[{"id":"41f4d0ba-b2c3-4d06-a4d1-a1ea2c57214c","title":"Reactive neutral moderator","body":"Vel provident ab nemo rerum consequatur fugiat. Voluptas facilis officia sint ullam omnis qui quis a. Nostrum atque laudantium delectus dolorum quod error.","authorId":"813c2715-2c58-40da-9c0c-039b6796a9a20.8201118923425332","teamId":"93450836-e5fa-402f-9d56-c4c50e059d52","createdAt":1797952804095},{"id":"pxrfyqxhsNPIk-nnmVgiT","title":"t","body":"b","authorId":"813c2715-2c58-40da-9c0c-039b6796a9a20.8201118923425332","teamId":"93450836-e5fa-402f-9d56-c4c50e059d52","createdAt":1797952804516}] false
 ✓ src/testing/mocks/__tests__/zz-tmp.test.ts  (1 test) 431ms
   ✓ probe 430ms
--- mutated
[{"id":"b30632f9-d289-4b06-97df-e848f5c428f8","title":"Future-proofed leading edge secured line","body":"Libero quod eius. Ad libero qui omnis. Laudantium ut aperiam est exercitationem qui soluta aut ullam. Est dicta veniam voluptas est perspiciatis rerum. Alias ut autem est illo.","authorId":"4bee59c7-d31e-498e-9da0-a11543b490aa0.9487929340338108","teamId":"other","createdAt":1797952806000},{"id":"pM9PKeMhOPNtmp7RNDyyc","title":"t","body":"b","authorId":"4bee59c7-d31e-498e-9da0-a11543b490aa0.9487929340338108","teamId":"other","createdAt":1797952806421}] true
 ✓ src/testing/mocks/__tests__/zz-tmp.test.ts  (1 test) 431ms
   ✓ probe 430ms
--- base handlers had
45-
46-// only these fields may be set by clients, anything else (e.g. pinned) is ignored
47:const pickWritableFields = ({ title, body }: DiscussionBody) => ({
48-  ...(title !== undefined && { title }),
49-  ...(body !== undefined && { body }),
--
233-        teamId: user?.teamId,
234-        authorId: user?.id,
235:        ...pickWritableFields(data),
236-      });
237-      await persistDb('discussion');
--
267-            },
268-          },
269:          data: pickWritableFields(data),
270-        });
271-        await persistDb('discussion');
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat <<'EOF' | timeout 590 python3 -I -
import subprocess
H='src/testing/mocks/handlers/discussions.ts'; D='src/testing/mocks/db.ts'
L='src/testing/mocks/handlers/__tests__/discussions-list.test.ts'
P='src/testing/mocks/handlers/__tests__/discussions-pin.test.ts'
def run(name,f,old,new,test):
    s=open(f).read(); assert old in s,name
    open(f,'w').write(s.replace(old,new,1))
    r=subprocess.run(['yarn','vitest','run',test],capture_output=True,text=True)
    subprocess.run(['git','checkout','-q','HEAD','--',f])
    print(('KILLED ' if r.returncode else 'SURVIVED ')+name+' :: '+test.split('/')[-1],flush=True)
get=('...withPinned(discussion, user?.id),\n          author','...discussion,\n          author')
post=('return HttpResponse.json(withPinned(result, user?.id));','return HttpResponse.json(result);')
patch=('result && withPinned(result, user?.id)','result')
dele=('result && { ...result, pinned: pinnedByCaller },','result,')
for n,(o,w) in dict(GETone=get,POST=post,PATCH=patch,DELETE=dele).items():
    run('API-DISC-LIST: no pinned on '+n,H,o,w,L)
run('DOM-DISC-PIN: delete keeps pins',H,'          db.discussionPin.deleteMany({','          void ({',P)
run('DOM-DISC-PIN: teammates pins change order',H,'.sort((a, b) => Number(b.pinned) - Number(a.pinned) || compare(a, b));','.sort((a, b) => Number(db.discussionPin.count({ where: { discussionId: { equals: b.id } } }) > 0) - Number(db.discussionPin.count({ where: { discussionId: { equals: a.id } } }) > 0) || compare(a, b));',P)
run('DEC-DISC-PIN-STORE: model keeps pinned',D,'    teamId: String,\n    createdAt: Date.now,\n  },\n  discussionPin','    teamId: String,\n    pinned: Boolean,\n    createdAt: Date.now,\n  },\n  discussionPin',P)
run('DEC-DISC-PIN-STORE: model keeps pinned',D,'    teamId: String,\n    createdAt: Date.now,\n  },\n  discussionPin','    teamId: String,\n    pinned: Boolean,\n    createdAt: Date.now,\n  },\n  discussionPin','src/testing')
EOF
git status --short; ursus check --strict; ursus lint | head -20; ursus sync --code apps/react-vite/src 4d88ee3..HEAD; echo $?
````
<details><summary>result, 689 chars</summary>

````
SURVIVED API-DISC-LIST: no pinned on GETone :: discussions-list.test.ts
SURVIVED API-DISC-LIST: no pinned on POST :: discussions-list.test.ts
SURVIVED API-DISC-LIST: no pinned on PATCH :: discussions-list.test.ts
SURVIVED API-DISC-LIST: no pinned on DELETE :: discussions-list.test.ts
SURVIVED DOM-DISC-PIN: delete keeps pins :: discussions-pin.test.ts
SURVIVED DOM-DISC-PIN: teammates pins change order :: discussions-pin.test.ts
SURVIVED DEC-DISC-PIN-STORE: model keeps pinned :: discussions-pin.test.ts
SURVIVED DEC-DISC-PIN-STORE: model keeps pinned :: testing
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 22 node(s))
ok: 0 of 3 change(s) break the spec/code rule
0
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
H=src/testing/mocks/handlers/discussions.ts; D=src/testing/mocks/db.ts
sum(){ yarn vitest run 2>&1 | grep -E "Test Files|Tests  |×"; }
echo "--- whole suite, body spread"
sed -i 's/data: pickWritableFields(data),/data: data as any,/; s/        \.\.\.pickWritableFields(data),/        ...data,/' $H; sum; git checkout -q HEAD -- $H
echo "--- whole suite, model keeps pinned"
sed -i '/^  discussion: {/,/^  },/ s/    teamId: String,/    teamId: String,\n    pinned: Boolean,/' $D; git diff --stat; sum; git checkout -q HEAD -- $D
echo "--- node path (mocked-db.json)"
if [ ! -e mocked-db.json ] && [ -x node_modules/.bin/vite-node -o -x ../../node_modules/.bin/vite-node ]; then
cat > zz-probe.ts <<'EOF'
import { writeFileSync, readFileSync } from 'fs';
import { db, initializeDb } from './src/testing/mocks/db';
writeFileSync('mocked-db.json', JSON.stringify({ user: [{ id: 'a', teamId: 't', role: 'ADMIN' }], discussion: [{ id: 'd', teamId: 't', pinned: true }] }));
initializeDb().then(() => console.log(db.discussionPin.getAll().length, readFileSync('mocked-db.json', 'utf8')));
EOF
yarn vite-node zz-probe.ts; rm -f zz-probe.ts mocked-db.json
else echo "no vite-node or db file exists"; fi
git status --short
````
<details><summary>result, 573 chars</summary>

````
--- whole suite, body spread
 Test Files  26 passed (26)
      Tests  99 passed (99)
--- whole suite, model keeps pinned
 apps/react-vite/src/testing/mocks/db.ts | 1 +
 1 file changed, 1 insertion(+)
 Test Files  26 passed (26)
      Tests  99 passed (99)
--- node path (mocked-db.json)
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vite-node zz-probe.ts
1 {"user":[{"id":"a","teamId":"t","role":"ADMIN"}],"discussion":[{"id":"d","teamId":"t"}],"discussionPin":[{"id":"mkib_HCI5mh2m1knx3u3C","userId":"a","discussionId":"d"}]}
Done in 0.54s.
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react
cat > /work/handoff/worklog.md <<'EOF'
# Work log: ursus-coherence on 4d88ee3..HEAD

1. **minor**, skill step 3 (weak-verification). Tried to judge each node's `verification` by mutation. Several nodes' own commands miss a property that another node's test (or the suite) catches. The skill does not say whether "can break unnoticed" means unnoticed by this node's command or by the suite. Wanted: one sentence on this. Did: reported both cases, marked apart.
2. **minor**, skill step 3 (before/after). Reverting the sources to the base while keeping the new tests mostly fails for missing things the tests rely on (`db.discussionPin` TypeError; no Pin button for a USER, so a session test fails before reaching the cache). The skill rules out only import errors. Wanted: say what to do when a change replaces a data model or builds several nodes at once. Did: treated those failures as no evidence and relied on mutations.
3. **minor**, graph format. Contract, domain and decision nodes have a bare command as `verification`, with no `asserts`, so there is no stated claim to judge it against; I had to use the whole statement, which such a command rarely covers. Wanted: guidance on how strict to be for non-behavior nodes. Did: mutated against the statement and ranked those findings lower.
EOF
git status --short; git log --oneline -1
grep -n "pickWritableFields = " apps/react-vite/src/testing/mocks/handlers/discussions.ts; grep -n "discussion: {" -A8 apps/react-vite/src/testing/mocks/db.ts; grep -n -A3 '"verification"\|"constraints"' specgraph/nodes/{api_contracts/API-DISC-LIST,domains/DOM-DISC-PIN,behaviors/DISC-API-WRITE,decisions/DEC-DISC-PIN-STORE}.json
````
<details><summary>result, 2055 chars</summary>

````
5993291 feat(react-vite): let every user pin, note that pins are personal
46:const pickWritableFields = ({ title, body }: DiscussionBody) => ({
22:  discussion: {
23-    id: primaryKey(nanoid),
24-    title: String,
25-    body: String,
26-    authorId: String,
27-    teamId: String,
28-    createdAt: Date.now,
29-  },
30-  discussionPin: {
specgraph/nodes/api_contracts/API-DISC-LIST.json:7:  "verification": [
specgraph/nodes/api_contracts/API-DISC-LIST.json-8-    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
specgraph/nodes/api_contracts/API-DISC-LIST.json-9-  ],
specgraph/nodes/api_contracts/API-DISC-LIST.json-10-  "links": {
--
specgraph/nodes/domains/DOM-DISC-PIN.json:7:  "verification": [
specgraph/nodes/domains/DOM-DISC-PIN.json-8-    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
specgraph/nodes/domains/DOM-DISC-PIN.json-9-  ],
specgraph/nodes/domains/DOM-DISC-PIN.json-10-  "links": {
--
specgraph/nodes/behaviors/DISC-API-WRITE.json:7:  "verification": [
specgraph/nodes/behaviors/DISC-API-WRITE.json-8-    {
specgraph/nodes/behaviors/DISC-API-WRITE.json-9-      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts",
specgraph/nodes/behaviors/DISC-API-WRITE.json-10-      "asserts": [
--
specgraph/nodes/behaviors/DISC-API-WRITE.json:17:  "constraints": [
specgraph/nodes/behaviors/DISC-API-WRITE.json-18-    "Both handlers take only `title` and `body` from the request body; keep it so."
specgraph/nodes/behaviors/DISC-API-WRITE.json-19-  ],
specgraph/nodes/behaviors/DISC-API-WRITE.json-20-  "links": {
--
specgraph/nodes/decisions/DEC-DISC-PIN-STORE.json:8:  "verification": [
specgraph/nodes/decisions/DEC-DISC-PIN-STORE.json-9-    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
specgraph/nodes/decisions/DEC-DISC-PIN-STORE.json-10-  ],
specgraph/nodes/decisions/DEC-DISC-PIN-STORE.json-11-  "metadata": {
````
</details>

**Verdict: `incoherent`, from `weak-verification` only.** I found no case where the code does something other than what the graph says. But two things the graph states can be broken with all 99 tests still passing.

On the unchanged code, the full suite (26 files, 99 tests), `check-types`, `lint`, `ursus check --strict` and `ursus sync` all pass.

## Findings

**Unguarded by any test (these drive the verdict)**

| Node | Kind | File:line | Evidence |
|---|---|---|---|
| `DISC-API-WRITE` | weak-verification | `apps/react-vite/src/testing/mocks/handlers/discussions.ts:46`; `specgraph/nodes/behaviors/DISC-API-WRITE.json:18` | The constraint says both handlers take only `title` and `body`. I made POST and PATCH spread the whole request body, and all 99 tests passed. A probe on that mutant moved a discussion to another team by sending `teamId`. `pinned` itself stays safe, because the database model drops it. |
| `DEC-DISC-PIN-STORE` | weak-verification | `apps/react-vite/src/testing/mocks/db.ts:22-29`; `specgraph/nodes/decisions/DEC-DISC-PIN-STORE.json:9` | The decision says the `discussion` model loses `pinned`. I added `pinned: Boolean` back, and all 99 tests passed. |

**Missed by the node's own command, but covered by other tests (lower priority)**

| Node | Kind | File:line | Evidence |
|---|---|---|---|
| `API-DISC-LIST` | weak-verification | `specgraph/nodes/api_contracts/API-DISC-LIST.json:8` | The statement now says every answer carries `pinned`. `discussions-list.test.ts` still passes with it removed from GET one, POST, PATCH or DELETE. Tests for other nodes assert it. |
| `DOM-DISC-PIN` | weak-verification | `specgraph/nodes/domains/DOM-DISC-PIN.json:8` | `discussions-pin.test.ts` still passes if deleting a discussion keeps its pins, or if other users' pins change the list order. The delete and list tests cover these. |

## Suggested fixes (not applied)
- **`DISC-API-WRITE`:** send `teamId` and `authorId` in the POST and PATCH tests, assert they are ignored, and add that to `asserts`.
- **`DEC-DISC-PIN-STORE`:** assert that a created discussion record has no `pinned` key.
- **`API-DISC-LIST` and `DOM-DISC-PIN`:** add the other relevant test files to their `verification` commands.

## What else was checked
- **Behaviour mutations:** the one-line breaks I tried for the list, pin, delete, migration, note, sign-in and button behaviour each made a test fail.
- **Before/after:** the note and button tests fail on the old UI code. The API tests also fail on the old code, but mostly because `discussionPin` didn't exist yet, so I relied on the mutations for those.
- **Mock server:** the tests only exercise the browser storage path for the migration. I ran a one-off probe of the `mocked-db.json` path, and it converted correctly.
- **Affected nodes:** I found none left stale, and no leftover text or code from the old shared, admin-only, three-pin rule.
- **Decisions:** the one listed as open in the commits (no list reload after a refused pin) is recorded in `DISC-PIN-UI`.
- **Not run:** the Playwright end-to-end tests.

All temporary edits and probe files are removed, and `git status` is clean. The work log is in `/work/handoff/worklog.md`.
