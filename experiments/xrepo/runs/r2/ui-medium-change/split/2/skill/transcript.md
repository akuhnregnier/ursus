# 2 / skill


**1. Bash** 
````
cat .claude/skills/ursus-coherence/SKILL.md; ls /opt/ursus/docs specgraph /work/handoff; git log --oneline a7dc974~1..HEAD; git status --short
````
<details><summary>result, 4098 chars</summary>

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
... [1598 more characters]
````
</details>

**2. Bash** 
````
git log --oneline | head -15; git log --format='%H%n%B---' a7dc974..HEAD; git diff --stat a7dc974..HEAD; git rev-parse --is-shallow-repository
````
<details><summary>result, 4011 chars</summary>

````
af725b0 feat: make discussion pins personal
7d41bab spec: make discussion pins personal
a7dc974 Initial commit
af725b0756dff83b18ad174a7dab3cc7a470175a
feat: make discussion pins personal

Pins are stored per user in a new `discussionPin` collection. Every signed-in
user can pin and unpin for themselves, without a limit, and `pinned` in API
answers refers to the user asking. Deleting a discussion deletes its pins,
old shared pins are migrated to the team's admins, the page says that pins
are personal, and cached discussions are dropped on login and registration.

Spec: DISC-API-PIN, DISC-API-LIST, DISC-API-WRITE, DISC-PIN-DELETE,
DISC-PIN-MIGRATE, DISC-PIN-UI, DISC-PIN-NOTE, DISC-PIN-SESSION

Open decisions:
- DELETE answer keeps `pinned` (caller's pin before deletion); alternative: drop the field (DISC-PIN-DELETE)
- cached discussions are removed on every login/register; alternative: only when the user id differs from the previous one (DISC-PIN-SESSION)
---
7d41bab53ea5a3e1813cc0e9fc153ace97770013
spec: make discussion pins personal

Every signed-in user pins for themselves, without a limit; pins are stored
per user, old shared pins move to the team's admins, and pins go when the
discussion is deleted. Spec only: the code and the named tests follow.

Open decisions:
- Not yet implemented: DEC-DISC-PIN-STORE, DISC-API-PIN, DISC-API-LIST,
  DISC-API-WRITE, DISC-PIN-DELETE, DISC-PIN-MIGRATE, DISC-PIN-UI,
  DISC-PIN-NOTE, DISC-PIN-SESSION.
- "Only their own" is said with one sentence on the discussions page.
- Cached discussions are discarded when the signed-in user changes.
- Old pins go to those who are admins at the time of the upgrade.
- Pins of deleted users may stay stored.
---
 .../app/discussions/__tests__/discussions-page.tsx |   4 +-
 .../__tests__/discussions-pin-note.test.tsx        |  38 +++++
 .../__tests__/discussions-pin-session.test.tsx     | 143 +++++++++++++++++
 .../discussions/__tests__/discussions-pin.test.tsx | 144 +++++++++--------
 .../app/discussions/__tests__/discussions.test.tsx |  18 +++
 .../src/app/routes/app/discussions/discussions.tsx |   3 +
 apps/react-vite/src/app/routes/auth/login.tsx      |   7 +
 apps/react-vite/src/app/routes/auth/register.tsx   |   7 +
 .../discussions/components/pin-discussion.tsx      |  23 ++-
 .../__tests__/discussion-pins-migration.test.ts    | 156 ++++++++++++++++++
 apps/react-vi
... [1511 more characters]
````
</details>

**3. Bash** 
````
cd /opt/ursus/docs && cat minimalism.md cli.md; 
````
<details><summary>result, 18180 chars</summary>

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
... [15680 more characters]
````
</details>

**4. Bash** 
````
git diff a7dc974..HEAD -- specgraph
````
<details><summary>result, 1577 chars</summary>

````
<persisted-output>
Output too large (33.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/8d8174e0-c25d-4b6c-99cd-8002a81f55b0/tool-results/b1pvngjlw.txt

Preview (first 2KB):
diff --git a/specgraph/graph.json b/specgraph/graph.json
index bbb413c..8468779 100644
--- a/specgraph/graph.json
+++ b/specgraph/graph.json
@@ -85,6 +85,31 @@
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
     }
   ]
 }
diff --git a/specgraph/nodes/api_contracts/API-DISC-LIST.json b/specgraph/nodes/api_contracts/API-DISC-LIST.json
index b471568..c0609f4 100644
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

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && git diff a7dc974..HEAD -- src ':!*__tests__*'
````
<details><summary>result, 15433 chars</summary>

````
diff --git a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx b/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
index a23d324..2b422dd 100644
--- a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
@@ -39,6 +39,9 @@ const DiscussionsRoute = () => {
           <CreateDiscussion />
         </div>
       </div>
+      <p className="mt-4 text-sm text-muted-foreground">
+        Your pins are personal: only you see them.
+      </p>
       <div className="mt-4">
         <DiscussionsList
           onDiscussionPrefetch={(id) => {
diff --git a/apps/react-vite/src/app/routes/auth/login.tsx b/apps/react-vite/src/app/routes/auth/login.tsx
index ffd2868..413a35a 100644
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
+          // another user may have signed in: their pins and order differ
+          queryClient.removeQueries({
+            queryKey: getDiscussionsQueryOptions().queryKey,
+          });
           navigate(
             `${redirectTo ? `${redirectTo}` : paths.app.dashboard.getHref()}`,
             {
diff --git a/apps/react-vite/src/app/routes/auth/register.tsx b/apps/react-vite/src/app/routes/auth/register.tsx
index afee8a4..0e0dc75 100644
--- a/apps/react-vite/src/app/routes/auth/register.tsx
+++ b/apps/react-vite/src/app/routes/auth/register.tsx
@@ -1,13 +1,16 @@
+import { useQueryClient } from '@tanstack/react-query';
 import { useState } from 'react';
 import { useNavigate, useSearchParams } from 'react-router';
 
 import { AuthLayout } from '@/components/layouts/auth-layout';
 import { paths } from '@/config/paths';
 import { RegisterForm } fr
... [12933 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/specgraph && for f in $(git diff --name-only a7dc974..HEAD -- nodes | sed 's#specgraph/##'); do echo "== $f"; python3 -I -c '
import json,sys
d=json.load(open(sys.argv[1]));[d.pop(k,None) for k in("$schema",)]
print(json.dumps(d,separators=(",",":")))' $f; done
````
<details><summary>result, 21384 chars</summary>

````
== nodes/api_contracts/API-DISC-LIST.json
{"id":"API-DISC-LIST","type":"api_contract","title":"GET /discussions with search, sort and page","statement":"GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields: true exactly when the user asking has a pin on it. The same holds for GET /discussions/:id. The `Discussion` type in src/types/api.ts keeps `pinned`; where it is stored is DEC-DISC-PIN-STORE. Nothing else about the answer changes: no list of pins or of pinning users is added.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"],"links":{"constrains":["DISC-API-LIST","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-FRESH","DISC-PIN-UI","DISC-API-PIN","DISC-API-WRITE"],"implements":["DOM-DISC-LIST"]}}
== nodes/api_contracts/API-DISC-PIN.json
{"id":"API-DISC-PIN","type":"api_contract","title":"Pin and unpin endpoints act for the user asking","statement":"PUT {API_URL}/discussions/:discussionId/pin sets the pin of the user asking and DELETE on the same URL removes it; neither takes a body, and the user is taken from the session only. Any signed-in member of the discussion's team may call both, whatever the role. Success is 200 with the discussion's stored fields (as today, without expanded author) plus `pinned` (true after PUT, false after DELETE). Pinning an already pinned discussion and unpinning an unpinned one succeed and change nothing. There is no limit, so no `403` and no `You can pin at most 3 discussions` any more. Refusals leave the data unchanged and answer `{ message }`: 401 `Unauthorized` when not signed in; 404 `Discussion not found` when the id is not a discussion of the caller's team. A successful change is persisted (persistDb of the pin collection).","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"],"links":{"constrains":["DISC-API-PIN","DISC-PIN-UI"],"implements":["DOM-DISC-PIN"]}}
== nodes/behaviors/DISC-API-LIST.json
{"id":"DISC-API-LIST","type":"behavior","title":"List API sea
... [18884 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react && for i in DEC-DISC-PIN-STORE API-DISC-LIST API-DISC-PIN DISC-API-LIST DISC-API-PIN DISC-API-WRITE DISC-PIN-DELETE DISC-PIN-MIGRATE DISC-PIN-NOTE DISC-PIN-SESSION DISC-PIN-UI DOM-DISC-LIST DOM-DISC-PIN DISC POL-DISC-CODE; do echo "== $i: $(ursus affected $i | cut -f1,2 | tr '\t' ':' | tr '\n' ' ')"; done; ursus check --strict; ursus sync a7dc974..HEAD --code apps/react-vite; ursus lint
cd specgraph/nodes; ls */; for i in DISC-FRESH DISC-SEARCH DISC-EMPTY DISC-SORT DISC-LINKS DISC-LINK-LOGIN DEC-DISC-URL; do echo "== $i"; python3 -I -c 'import json,sys;d=json.load(open(sys.argv[1]));d.pop("$schema",None);print(json.dumps(d,separators=(",",":")))' */$i.json; done
````
<details><summary>result, 13040 chars</summary>

````
== DEC-DISC-PIN-STORE: constrained:DISC-API-LIST constrained:DISC-API-PIN constrained:DISC-API-WRITE constrained:DISC-PIN-DELETE constrained:DISC-PIN-MIGRATE 
== API-DISC-LIST: constrained:DISC-API-LIST constrained:DISC-API-PIN constrained:DISC-API-WRITE constrained:DISC-SEARCH constrained:DISC-EMPTY constrained:DISC-SORT constrained:DISC-LINKS constrained:DISC-PIN-UI constrained:DISC-FRESH implementers:DISC-API-LIST 
== API-DISC-PIN: constrained:DISC-API-PIN constrained:DISC-PIN-UI implementers:DISC-API-PIN 
== DISC-API-LIST: dependents:DISC-API-PIN dependents:DISC-SEARCH dependents:DISC-SORT dependents:DISC-EMPTY dependents:DISC-LINKS dependents:DISC-PIN-DELETE dependents:DISC-PIN-MIGRATE dependents:DISC-PIN-UI dependents:DISC-FRESH dependents:DISC-PIN-SESSION 
== DISC-API-PIN: dependents:DISC-PIN-DELETE dependents:DISC-PIN-MIGRATE dependents:DISC-PIN-UI dependents:DISC-PIN-SESSION 
== DISC-API-WRITE: 
== DISC-PIN-DELETE: 
== DISC-PIN-MIGRATE: 
== DISC-PIN-NOTE: 
== DISC-PIN-SESSION: 
== DISC-PIN-UI: dependents:DISC-PIN-SESSION 
== DOM-DISC-LIST: constrained:API-DISC-LIST constrained:DISC-API-LIST constrained:DISC-SEARCH constrained:DISC-EMPTY constrained:DISC-SORT constrained:DISC-LINKS constrained:DISC-FRESH implementers:API-DISC-LIST implementers:DISC-API-LIST 
== DOM-DISC-PIN: constrained:API-DISC-LIST constrained:API-DISC-PIN constrained:DISC-API-LIST constrained:DISC-API-PIN constrained:DISC-API-WRITE constrained:DISC-PIN-UI implementers:API-DISC-PIN implementers:DISC-API-PIN implementers:DISC-API-WRITE implementers:DISC-PIN-DELETE implementers:DISC-PIN-MIGRATE implementers:DISC-PIN-NOTE implementers:DISC-PIN-SESSION 
== DISC: 
== POL-DISC-CODE: constrained:DISC constrained:DOM-DISC-LIST constrained:DOM-DISC-PIN constrained:API-DISC-LIST constrained:API-DISC-PIN constrained:DEC-DISC-URL constrained:DISC-API-LIST constrained:DISC-API-PIN constrained:DISC-API-WRITE constrained:DISC-SEARCH constrained:DISC-EMPTY constrained:DISC-SORT constrained:DISC-LINKS constrained:DISC-LINK-LOGIN constrained:DISC-PIN-UI constrained:DISC-FRESH constrained:DEC-DISC-PIN-STORE constrained:DISC-PIN-DELETE constrained:DISC-PIN-MIGRATE constrained:DISC-PIN-NOTE constrained:DISC-PIN-SESSION 
ok: 0 error(s), 0 warning(s)
ok: 0 of 2 change(s) break the spec/code rule
0 finding(s)
components: 1 (largest 22 node(s))
api_contracts/:
API-DISC-LIST.json
API-DISC-PIN.json

behaviors/:
DISC-API-LIST.json
DISC-API-PIN.json
DISC-API-WRITE.json
DISC-EMPTY.json
DISC-FRESH.json
DISC-LI
... [10540 more characters]
````
</details>

Static checks pass (`check`, `sync`, `lint`). Now I'm running the tests, then testing whether each node's verification actually catches broken behavior.


**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && git status --short --ignored . | head; timeout 600 yarn vitest run 2>&1 | tail -30; yarn check-types 2>&1 | tail -5; yarn lint 2>&1 | tail -10; cat src/testing/mocks/db.ts | sed -n 40,100p; sed -n 143,200p src/testing/mocks/db.ts; cat mock-server.ts src/testing/mocks/index.ts
````

**9. Bash** 
````
cd /work/bulletproof-react && git grep -nE "MAX_PINNED|at most 3|db\.discussion\.|pinned|initializeDb|deleteUser|db\.user\.delete" -- apps/react-vite README.md docs ':!*__tests__*' | grep -v "handlers/discussions.ts"; git grep -n "'discussions'" apps/react-vite/src/features
````
<details><summary>result, 4780 chars</summary>

````
!! .env
!! node_modules/
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2825ms
   ✓ offers to clear a search without matches and keeps the sort 987ms
   ✓ does not show the message while the results load 701ms
   ✓ shows the plain empty state without a search 458ms
   ✓ does not show the message on a page past the end of the matches 677ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 101ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 500ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 2027ms
   ✓ orders the list by the chosen option and writes it to the address 1593ms
   ✓ labels the select from beside it 433ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 15ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 158ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 12ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 771ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 770ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 31ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx  (4 tests) 1896ms
   ✓ a USER is told 530ms
   ✓ a ADMIN is told 477ms
   ✓ it is there without any discussion 456ms
   ✓ it is there when a search matches nothing 432ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 684ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 683ms

 Test Files  26 passed (26)
      Tests  93 passed (93)
   Start at  21:02:34
   Duration  33.47s (transform 713ms, setup 8.85s, collect 9.24s, tests 69.63s, environment 6.85s, prepare 1.33s)

Done in 33.73s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.71s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 10.30s.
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
      if (error?.code === '
... [2280 more characters]
````
</details>
<details><summary>result, 3262 chars</summary>

````
apps/react-vite/mock-server.ts:7:import { initializeDb } from './src/testing/mocks/db';
apps/react-vite/mock-server.ts:23:initializeDb().then(() => {
apps/react-vite/src/features/discussions/components/discussions-list.tsx:26:const PinCell = ({ entry: { id, pinned } }: { entry: Discussion }) => (
apps/react-vite/src/features/discussions/components/discussions-list.tsx:27:  <PinDiscussion id={id} pinned={pinned} />
apps/react-vite/src/features/discussions/components/discussions-list.tsx:93:          Cell({ entry: { title, pinned } }) {
apps/react-vite/src/features/discussions/components/discussions-list.tsx:97:                {pinned && (
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:9:  pinned: boolean;
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:12:export const PinDiscussion = ({ id, pinned }: PinDiscussionProps) => {
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:21:    mutationConfig: { onSuccess: notify('Discussion Unpinned') },
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:24:  const mutation = pinned ? unpinMutation : pinMutation;
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:25:  const label = pinned ? 'Unpin' : 'Pin';
apps/react-vite/src/features/users/api/delete-user.ts:12:export const deleteUser = ({ userId }: DeleteUserDTO) => {
apps/react-vite/src/features/users/api/delete-user.ts:17:  mutationConfig?: MutationConfig<typeof deleteUser>;
apps/react-vite/src/features/users/api/delete-user.ts:35:    mutationFn: deleteUser,
apps/react-vite/src/features/users/components/delete-user.tsx:15:  const deleteUserMutation = useDeleteUser({
apps/react-vite/src/features/users/components/delete-user.tsx:36:          isLoading={deleteUserMutation.isPending}
apps/react-vite/src/features/users/components/delete-user.tsx:39:          onClick={() => deleteUserMutation.mutate({ userId: id })}
apps/react-vite/src/testing/mocks/db.ts:93:export const initializeDb = async () => {
apps/react-vite/src/testing/mocks/db.ts:108:  delete result.pinned;
apps/react-vite/src/testing/mocks/db.ts:112:// the old version stored one `pinned` flag per discussion, shared by the team.
apps/react-vite/src/testing/mocks/db.ts:116:  if (!discussions.some((discussion) => 'pinned' in discussion)) return;
apps/react-vite/src/testing/mocks/db.ts:120:    .filter((discussion) => discussion.pinned === true)
apps/react-vite/src/testing/mocks/handlers/users.ts:85:      cons
... [762 more characters]
````
</details>

**10. Bash** 
````
cd apps/react-vite/src && cat testing/mocks/handlers/__tests__/discussions-pin.test.ts testing/mocks/handlers/__tests__/discussions-delete-pins.test.ts testing/mocks/__tests__/discussion-pins-migration.test.ts; cat testing/mocks/handlers/users.ts | sed -n 70,120p
````
<details><summary>result, 12514 chars</summary>

````
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
  pinFor,
} from '@/testing/test-utils';

afterEach(() => {
  vi.unstubAllEnvs();
});

const setup = async ({ role = 'ADMIN' } = {}) => {
  const user = await createUser({ role });
  await loginAsUser(user);

  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: user.teamId,
      authorId: user.id,
      createdAt: 1,
      ...extra,
    });

  return { user, add };
};

const request = async (method: string, path: string) => {
  const res = await fetch(`${env.API_URL}${path}`, { method });
  return { status: res.status, body: await res.json() };
};

const pin = (id: string) => request('PUT', `/discussions/${id}/pin`);
const unpin = (id: string) => request('DELETE', `/discussions/${id}/pin`);
const getOne = async (id: string) =>
  (await request('GET', `/discussions/${id}`)).body.data;
const getList = async () =>
  (await request('GET', '/discussions')).body.data as {
    id: string;
    pinned: boolean;
  }[];

const pinsOn = (discussionId: string) =>
  db.discussionPin.findMany({
    where: { discussionId: { equals: discussionId } },
  });

test.each(['USER', 'ADMIN'])('a %s pins and unpins', async (role) => {
  const { user, add } = await setup({ role });
  const { id } = await add();

  expect(await pin(id)).toMatchObject({
    status: 200,
    body: { id, authorId: user.id, pinned: true },
  });
  expect(pinsOn(id)).toMatchObject([{ userId: user.id, discussionId: id }]);
  expect(
    db.discussion.findFirst({ where: { id: { equals: id } } }),
  ).not.toHaveProperty('pinned');
  expect((await getOne(id)).pinned).toBe(true);
  expect(await getList()).toMatchObject([{ id, pinned: true }]);

  expect(await unpin(id)).toMatchObject({
    status: 200,
    body: { id, pinned: false },
  });
  expect((await getOne(id)).pinned).toBe(false);
  expect(await getList()).toMatchObject([{ id, pinned: false }]);
});

test.each(['USER', 'ADMIN'])(
  'a pin changes nothing for a teammate who is %s, nor can they remove it',
  async (role) => {
    const { user, add } = await setup();
    const older = await add({ createdAt: 1 });
    const newer = await add({ createdAt: 2 });
    await pin(older.id);

    const teammate = await createUser({ teamId: user.teamId, role });
    await loginAsUser(teammate);

    expect((await getOne(ol
... [10014 more characters]
````
</details>

**11. Bash** 
````
cd apps/react-vite/src && cat app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx app/routes/app/discussions/__tests__/discussions-pin.test.tsx app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx; git diff a7dc974..HEAD -- app/routes/app/discussions/__tests__/discussions.test.tsx app/discussions/__tests__ testing/mocks/handlers/__tests__/discussions-list.test.ts testing/mocks/handlers/__tests__/discussions-write.test.ts; cat features/discussions/api/pin-discussion.ts features/discussions/api/unpin-discussion.ts
````
<details><summary>result, 8889 chars</summary>

````
/bin/bash: line 1: cd: apps/react-vite/src: No such file or directory
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
index afe5733..922c56e 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
@@ -2,6 +2,8 @@ import type { Mock } from 'vitest';
 
 import { createDiscussion } from '@/testing/data-generators';
 import {
+  createDiscussion as saveDiscussion,
+  createUser,
   renderApp,
   screen,
   userEvent,
@@ -94,3 +96,19 @@ test(
     ).not.toBeInTheDocument();
   },
 );
+
+test("a USER's row offers View and Pin only", async () => {
+  const user = await createUser({ role: 'USER' });
+  const { title, createdAt } = await saveDiscussion({
+    teamId: user.teamId,
+    authorId: user.id,
+  });
+
+  await renderApp(<DiscussionsRoute />, { user });
+
+  expect(
+    await screen.findByRole('row', {
+      name: `${title} ${formatDate(createdAt)} View Pin`,
+    }),
+  ).toBeInTheDocument();
+});
diff --git a/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts b/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts
index 3a66602..2a0bb63 100644
--- a/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts
+++ b/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts
@@ -3,6 +3,7 @@ import {
   createDiscussion,
   createUser,
   loginAsUser,
+  pinFor,
 } from '@/testing/test-utils';
 
 type ListResponse = {
@@ -15,14 +16,21 @@ const setup = async () => {
   await loginAsUser(user);
 
   // createdAt is the age rank: a higher number is newer
-  const add = (title: string, createdAt: number, extra: object = {}) =>
-    createDiscussion({
+  const add = async (
+    title: string,
+    createdAt: number,
+    { pinned = false, ...extra }: Record<string, unknown> = {},
+  ) => {
+    const discussion = await createDiscussion({
       title,
       createdAt,
       teamId: user.teamId,
       authorId: user.id,
       ...extra,
     });
+    if (pinned) pinFor(user.id, discussion.id);
+    return discussion;
+  };
 
   return { user, add };
 };
@@ -159,3 +167,32 @@ test("never returns another team's discussions", async () => {
   });
   expect((await list({ q: 'theirs' })).meta.total).toBe(0);
 });
+
+test('a pinned discussi
... [6389 more characters]
````
</details>

**12. Bash** 
````
cat app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx app/routes/app/discussions/__tests__/discussions-pin.test.tsx app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx; cat app/discussions/__tests__/*.tsx | grep -n -i pin; git diff a7dc974..HEAD -- app/discussions
````
<details><summary>result, 9562 chars</summary>

````
import { DashboardLayout } from '@/components/layouts';
import { ProtectedRoute } from '@/lib/auth';
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  createUser,
  pinFor,
  renderApp,
  screen,
  userEvent,
  waitFor,
} from '@/testing/test-utils';

import LoginRoute from '../../../auth/login';
import RegisterRoute from '../../../auth/register';
import DiscussionsRoute, { clientLoader } from '../discussions';

import { rowTitles } from './discussions-page';

const PATH = '/app/discussions';

beforeEach(() => {
  // the layout reads the browser's address to build `redirectTo`
  window.history.replaceState({}, '', PATH);
});

afterEach(() => {
  server.events.removeAllListeners();
  window.history.replaceState({}, '', '/');
});

const renderAsA = async ({ withLoader = true } = {}) => {
  const a = await createUser({ role: 'USER' });
  for (const [index, title] of ['Older', 'Newer'].entries()) {
    const { id } = await createDiscussion({
      title,
      createdAt: index + 1,
      teamId: a.teamId,
      authorId: a.id,
    });
    if (title === 'Older') pinFor(a.id, id);
  }

  const utils = await renderApp(
    <ProtectedRoute>
      <DashboardLayout>
        <DiscussionsRoute />
      </DashboardLayout>
    </ProtectedRoute>,
    {
      user: a,
      path: PATH,
      url: PATH,
      clientLoader: withLoader ? clientLoader : undefined,
      routes: [
        { path: '/auth/login', element: <LoginRoute /> },
        { path: '/auth/register', element: <RegisterRoute /> },
      ],
    },
  );
  await waitFor(() => expect(rowTitles()).toEqual(['OlderPinned', 'Newer']));

  return { a, ...utils };
};

// every state the table goes through from now on
const recordRows = () => {
  const states: string[] = [];
  const observer = new MutationObserver(() => {
    const titles = rowTitles().join();
    if (titles && titles !== states[states.length - 1]) states.push(titles);
  });
  observer.observe(document.body, {
    childList: true,
    subtree: true,
    characterData: true,
  });
  return states;
};

const signOut = async () => {
  await userEvent.click(screen.getByRole('button', { name: 'Open user menu' }));
  await userEvent.click(screen.getByRole('menuitem', { name: 'Sign Out' }));
  return screen.findByLabelText('Email Address');
};

// without the loader nothing but the cache decides what the list shows first
test.each([{ withLoader: true }, { withLoader: false }])(
  "the next user never sees the previous user's pin
... [7062 more characters]
````
</details>

Tests (93 passing), type check and lint are clean. Next, the before/after check and one mutation per stated property, restoring the source after each run.


**13. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/mut.py <<'EOF'
import subprocess, sys, re
APP='/work/bulletproof-react/apps/react-vite'
H='src/testing/mocks/handlers/discussions.ts'; DB='src/testing/mocks/db.ts'
PB='src/features/discussions/components/pin-discussion.tsx'
PAGE='src/app/routes/app/discussions/discussions.tsx'
LOGIN='src/app/routes/auth/login.tsx'; REG='src/app/routes/auth/register.tsx'
T='src/testing/mocks/handlers/__tests__/discussions-'
A='src/app/routes/app/discussions/__tests__/discussions'
def run(name, edits, tests):
    try:
        for f,old,new in edits:
            s=open(f'{APP}/{f}').read()
            assert old in s, (name,old)
            open(f'{APP}/{f}','w').write(s.replace(old,new,1))
        r=subprocess.run(['yarn','vitest','run',*tests],cwd=APP,capture_output=True,text=True,timeout=400)
        out=re.sub(r'\x1b\[[0-9;]*m','',r.stdout+r.stderr)
        print(f'== {name}: {"SURVIVED" if r.returncode==0 else "killed"}')
        if r.returncode:
            L=[l.strip() for l in out.splitlines() if re.search(r'FAIL |Error:|Tests +\d',l)]
            print('\n'.join(list(dict.fromkeys(L))[:7]))
    finally:
        for f,_,_ in edits: subprocess.run(['git','checkout','--',f],cwd=APP)

REMOVE="""          queryClient.removeQueries({
            queryKey: getDiscussionsQueryOptions().queryKey,
          });
"""
NOTE="""      <p className="mt-4 text-sm text-muted-foreground">
        Your pins are personal: only you see them.
      </p>
"""
pin=[T+'pin.test.ts']; lst=[T+'list.test.ts']; wr=[T+'write.test.ts']; de=[T+'delete-pins.test.ts']
mig=['src/testing/mocks/__tests__/discussion-pins-migration.test.ts']
note=[A+'-pin-note.test.tsx']; ses=[A+'-pin-session.test.tsx']; ui=[A+'-pin.test.tsx',A+'.test.tsx']
M={
 'list: pins of everyone count':[(H,"findMany({ where: { userId: { equals: userId } } })","findMany({ where: {} })")],
 'list: no pinned-first':[(H,"Number(b.pinned) - Number(a.pinned) || ","")],
 'pin: duplicate on second PUT':[(H,"} else if (!isPinnedBy(user.id, discussionId)) {","} else {")],
 'pin: unpin removes all users':[(H,"deleteMany({ where: pinsOf(user.id, discussionId) })","deleteMany({ where: { discussionId: { equals: discussionId } } })")],
 'pin: any team':[(H,"""        teamId: {
          equals: user.teamId,
        },
      },
    });
    if (!discussion) {""","""      },
    });
    if (!discussion) {""")],
 'pin: not persisted':[(H,"    await persistDb('discussionPin');\n    return HttpResponse.json({ ...discussion, pinned });","    return HttpResponse.json({ ...discussion, pinned });")],
 'pin: get one ignores pin':[(H,"pinned: isPinnedBy(user.id, discussion.id),","pinned: false,")],
 'pin: PUT answer has expanded author':[(H,"return HttpResponse.json({ ...discussion, pinned });","return HttpResponse.json({ ...discussion, pinned, author: findAuthor(discussion.authorId) });")],
 'write: POST echoes pinned':[(H,"pinned: isPinnedBy(user.id, result.id),\n      });","pinned: Boolean((data as any)
... [2267 more characters]
````
<details><summary>result, 10153 chars</summary>

````
== list: pins of everyone count: killed
Tests  1 failed | 8 passed (9)
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > a teammate gets the unpinned order with the same totals
AssertionError: expected [ 'Old news', 'Topic 11', …(8) ] to deeply equal [ 'Topic 11', 'Topic 10', …(8) ]
== list: no pinned-first: killed
Tests  2 failed | 7 passed (9)
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯
FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > puts matching pinned discussions first, in the chosen sort
AssertionError: expected [ 'Topic 13', 'Topic 12', 'Topic 11' ] to deeply equal [ 'Pinned a', 'Pinned b', 'Topic 13' ]
FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > a pinned discussion that sorts last leads page 1 only while it matches
AssertionError: expected { …(7) } to match object { title: 'Old news', pinned: true }
== pin: duplicate on second PUT: killed
Tests  1 failed | 8 passed (9)
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > pinning and unpinning twice is harmless
AssertionError: expected [ { …(4), …(2) }, { …(4), …(2) } ] to have a length of 1 but got 2
== pin: unpin removes all users: killed
Tests  2 failed | 7 passed (9)
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯
FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin changes nothing for a teammate who is USER, nor can they remove it
FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin changes nothing for a teammate who is ADMIN, nor can they remove it
AssertionError: expected [] to match object [ Array(1) ]
== pin: any team: killed
Tests  1 failed | 8 passed (9)
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > another team's and unknown discussions are 404
AssertionError: expected { status: 200, body: { …(7) } } to deeply equal { status: 404, …(1) }
== pin: not persisted: killed
Tests  1 failed | 8 passed (9)
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > pins and unpins are persisted
TypeError: Cannot read properties of null (reading 'discussionPin')
== pin: get one ignores pin: killed
Tests  2 failed | 7 passed (9)
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯
FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a USER pins and unpins
FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a ADMIN pins and unpins
Assertio
... [7653 more characters]
````
</details>

**14. Bash** 
````
cat >> /work/handoff/extra.py <<'EOF'
import sys; sys.path.insert(0,'/work/handoff')
from mut import *
run('list+get: leak who pinned (list)',[(H,"pinned: pinnedIds.has(discussion.id),","pinned: pinnedIds.has(discussion.id),\n          pinnedBy: db.discussionPin.findMany({ where: { discussionId: { equals: discussion.id } } }).map((p) => p.userId),")],pin+lst+wr)
run('get one: leak who pinned',[(H,"pinned: isPinnedBy(user.id, discussion.id),","pinned: isPinnedBy(user.id, discussion.id),\n          pinnedBy: db.discussionPin.findMany({ where: { discussionId: { equals: discussion.id } } }).map((p) => p.userId),")],pin+lst+wr)
run('note: hidden attribute',[(PAGE,'<p className="mt-4','<p hidden className="mt-4')],note)
src=[H,DB,PB,PAGE,LOGIN,REG]
try:
    subprocess.run(['git','checkout','a7dc974','--',*src],cwd=APP,check=True)
    for n,t in F.items():
        r=subprocess.run(['yarn','vitest','run',*t],cwd=APP,capture_output=True,text=True,timeout=400)
        out=re.sub(r'\x1b\[[0-9;]*m','',r.stdout+r.stderr)
        errs=[l.strip()[:110] for l in out.splitlines() if re.search(r'Error:|Tests +\d',l)]
        print(f'== before-change {n}: exit {r.returncode}',list(dict.fromkeys(errs))[-4:])
finally:
    subprocess.run(['git','checkout','HEAD','--',*src],cwd=APP)
EOF
cd /work/bulletproof-react && PYTHONDONTWRITEBYTECODE=1 timeout 590 python3 /work/handoff/extra.py; git status --short --ignored | grep -v node_modules
````
<details><summary>result, 1994 chars</summary>

````
== list+get: leak who pinned (list): SURVIVED
== get one: leak who pinned: SURVIVED
== note: hidden attribute: SURVIVED
== before-change list: exit 1 ['Tests  4 failed | 5 passed (9)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 4 ⎯⎯⎯⎯⎯⎯⎯', "TypeError: Cannot read properties of undefined (reading 'create')"]
== before-change pin: exit 1 ['AssertionError: expected true to be false // Object.is equality', 'AssertionError: expected 403 to be 200 // Object.is equality', "TypeError: Cannot read properties of undefined (reading 'create')", "TypeError: Cannot read properties of undefined (reading 'filter')"]
== before-change write: exit 1 ['Tests  3 failed (3)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯', "TypeError: Cannot read properties of undefined (reading 'findMany')", "TypeError: Cannot read properties of undefined (reading 'create')"]
== before-change delete: exit 1 ['Tests  3 failed (3)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯', "TypeError: Cannot read properties of undefined (reading 'create')"]
== before-change mig: exit 1 ['⎯⎯⎯⎯⎯⎯⎯ Failed Tests 5 ⎯⎯⎯⎯⎯⎯⎯', "TypeError: Cannot read properties of undefined (reading 'getAll')", "TypeError: Cannot read properties of undefined (reading 'filter')", "TypeError: Cannot read properties of undefined (reading 'count')"]
== before-change ui: exit 1 ['⎯⎯⎯⎯⎯⎯⎯ Failed Tests 5 ⎯⎯⎯⎯⎯⎯⎯', 'TestingLibraryElementError: Unable to find an accessible element with the role "button" and name "Pin"', "TypeError: Cannot read properties of undefined (reading 'create')", 'TestingLibraryElementError: Unable to find role="row" and name "Multi-tiered exuding approach December 22, 202']
== before-change note: exit 1 ['Tests  4 failed (4)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 4 ⎯⎯⎯⎯⎯⎯⎯', 'TestingLibraryElementError: Unable to find an element with the text: Your pins are personal: only you see them']
== before-change session: exit 1 ['Tests  3 failed (3)', '⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯', "TypeError: Cannot read properties of undefined (reading 'create')"]
!! .claude/
!! apps/react-vite/.env
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && for f in src/testing/mocks/handlers/__tests__/discussions-pin.test.ts src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx; do echo "== $f"; git show a7dc974:apps/react-vite/$f | grep -nE "^test|^\s*'.*',$|test\.each"; done; git diff a7dc974 HEAD --stat -- src/app/discussions; git diff a7dc974 HEAD -- src/app/routes/app/discussions/__tests__/discussions-page.tsx; git status --short
````
<details><summary>result, 1598 chars</summary>

````
== src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
43:test('an admin pins and unpins, and GET reflects it', async () => {
68:test('refuses a fourth pin but allows re-pinning', async () => {
83:test('unpinning or deleting a pinned discussion frees its place', async () => {
99:test("another team's pins do not count and its discussions are 404", async () => {
121:test('a non-admin gets 403 for both methods', async () => {
133:test('a signed-out client gets 401 for both methods', async () => {
== src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
34:test('an admin pins and unpins a discussion', async () => {
66:test('a fourth pin is refused with one message', async () => {
87:test('a user sees Pinned but cannot pin or unpin', async () => {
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
````
</details>

**16. Bash** 
````
cat > /work/handoff/extra2.py <<'EOF'
import sys; sys.path.insert(0,'/work/handoff')
from mut import *
run('session: detail answers stay cached',[(f,"queryKey: getDiscussionsQueryOptions().queryKey,\n","queryKey: getDiscussionsQueryOptions().queryKey,\n            predicate: (query) => typeof query.queryKey[1] !== 'string',\n") for f in (LOGIN,REG)],ses)
EOF
cd /work/bulletproof-react && PYTHONDONTWRITEBYTECODE=1 timeout 300 python3 /work/handoff/extra2.py; rm -rf /work/handoff/*.py /work/handoff/__pycache__; git status --short; git diff HEAD --stat; ls /work/handoff
````
<details><summary>result, 48 chars</summary>

````
== session: detail answers stay cached: SURVIVED
````
</details>

**17. Bash** 
````
ursus context DEC-DISC-PIN-STORE API-DISC-LIST API-DISC-PIN DISC-API-LIST DISC-API-PIN DISC-API-WRITE DISC-PIN-DELETE DISC-PIN-MIGRATE DISC-PIN-NOTE DISC-PIN-SESSION DISC-PIN-UI DOM-DISC-LIST DOM-DISC-PIN DISC POL-DISC-CODE > /tmp/ctx.txt; wc -c /tmp/ctx.txt; grep -nE "^(Rules|Implements|Depends|Within|Contains)|^  [A-Z].*(direct|inherited|layer)|^#|not included|named" /tmp/ctx.txt | head -90; rm /tmp/ctx.txt
````
<details><summary>result, 5917 chars</summary>

````
24431 /tmp/ctx.txt
1:# DEC-DISC-PIN-STORE [decision]: Pins are stored per user in their own collection
19:Rules: POL-DISC-CODE [inherited]
20:Within: DISC
22:# API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
31:Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct], DOM-DISC-PIN [direct]
32:Implements: DOM-DISC-LIST
33:Within: DISC
35:# API-DISC-PIN [api_contract]: Pin and unpin endpoints act for the user asking
44:Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct]
45:Implements: DOM-DISC-PIN
46:Within: DISC
48:# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
73:Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct], DOM-DISC-PIN [direct], API-DISC-LIST [direct], DEC-DISC-PIN-STORE [direct]
74:Implements: API-DISC-LIST, DOM-DISC-LIST
75:Within: DISC
77:# DISC-API-PIN [behavior]: Pin API sets and removes the caller's own pin
98:Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], API-DISC-PIN [direct], DEC-DISC-PIN-STORE [direct]
99:Implements: API-DISC-PIN, DOM-DISC-PIN
100:Depends on: DISC-API-LIST
101:Within: DISC
103:# DISC-API-WRITE [behavior]: Create and edit requests cannot set pins
122:Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], DEC-DISC-PIN-STORE [direct]
123:Implements: DOM-DISC-PIN
124:Within: DISC
126:# DISC-PIN-DELETE [behavior]: Deleting a discussion deletes its pins
146:Rules: POL-DISC-CODE [inherited], DEC-DISC-PIN-STORE [direct]
147:Implements: DOM-DISC-PIN
148:Depends on: DISC-API-PIN, DISC-API-LIST (2 hops)
149:Within: DISC
151:# DISC-PIN-MIGRATE [behavior]: Old shared pins become pins of the team's admins
176:Rules: POL-DISC-CODE [inherited], DEC-DISC-PIN-STORE [direct]
177:Implements: DOM-DISC-PIN
178:Depends on: DISC-API-PIN, DISC-API-LIST (2 hops)
179:Within: DISC
181:# DISC-PIN-NOTE [behavior]: The discussions page says that pins are personal
200:Rules: POL-DISC-CODE [inherited]
201:Implements: DOM-DISC-PIN
202:Within: DISC
204:# DISC-PIN-SESSION [behavior]: Another user signing in never sees the previous user's pins
225:Rules: POL-DISC-CODE [inherited]
226:Implements: DOM-DISC-PIN
227:Depends on: DISC-PIN-UI, DISC-API-PIN (2 hops), DISC-API-LIST (3 hops)
228:Within: DISC
230:# DISC-PIN-UI [behavior]: Everyone pins and unpins for themselves from the list
257:Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], API-DISC-PIN [direct], DEC-DISC-URL [direct]
258:Depends on: D
... [3417 more characters]
````
</details>

**18. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Before/after check (skill step 3).** Reverted the six changed source files to a7dc974 and kept the new tests. Most files failed on `TypeError ... db.discussionPin`, because the shared helper `pinFor` needs the new model. The skill says such errors show nothing, so the step added little here; the mutation checks carried the judgement. Wanted: advice for a change that adds a data model (e.g. revert handlers but keep the schema). Minor.
- **"Each property the node states" (skill step 3).** Unclear whether sentences in `constraints` (e.g. "above the list", "Plain visible text") and in the `expectation` but not in `asserts` count. I counted them. This decides findings, and so the verdict. Minor.
- **Verdict rule (skill step 5).** `weak-verification` alone gives `incoherent`, the same word as for code that contradicts the graph. Here the code matches and only tests are short, so I had to explain that next to the verdict. Wanted: a separate verdict or a severity column. Minor.
EOF
cd /work/bulletproof-react && git status --short; cd apps/react-vite/src; grep -n "return HttpResponse.json({ ...discussion, pinned });\|pinned: pinnedIds\|pinned: isPinnedBy(user.id, discussion.id)" testing/mocks/handlers/discussions.ts; grep -n "personal" -B1 app/routes/app/discussions/discussions.tsx; grep -n "removeQueries" app/routes/auth/*.tsx
````
<details><summary>result, 421 chars</summary>

````
115:    return HttpResponse.json({ ...discussion, pinned });
153:          pinned: pinnedIds.has(discussion.id),
214:          pinned: isPinnedBy(user.id, discussion.id),
42-      <p className="mt-4 text-sm text-muted-foreground">
43:        Your pins are personal: only you see them.
app/routes/auth/login.tsx:20:          queryClient.removeQueries({
app/routes/auth/register.tsx:29:          queryClient.removeQueries({
````
</details>

Checks are done and the source is restored. Writing up the report.

## Verdict: `incoherent`, because of test gaps only

I found no place where the code contradicts the graph. The verdict comes from the skill's rule that a stated property which can break unnoticed is enough. In each case below I broke the property on purpose and the node's tests still passed.

| Node | Kind | File:line | Evidence (change made → result) |
|---|---|---|---|
| `DOM-DISC-PIN`, `API-DISC-LIST` ("no answer reveals who else pinned") | `weak-verification` | `apps/react-vite/src/testing/mocks/handlers/discussions.ts:153`, `:214` | Added `pinnedBy: [user ids]` to the list answers, and separately to the single-discussion answer → pin, list and write tests all passed. |
| `DISC-PIN-NOTE` ("above the list") | `weak-verification` | `apps/react-vite/src/app/routes/app/discussions/discussions.tsx:42` | Moved the sentence below the list → `discussions-pin-note.test.tsx` passed. |
| `DISC-PIN-NOTE` ("plain visible text") | `weak-verification` | same line | Added `hidden` to the paragraph → the same test file passed. |
| `API-DISC-PIN` ("without expanded author") | `weak-verification` | `discussions.ts:115` | Added `author` to the PUT/DELETE pin answer → `discussions-pin.test.ts` passed. |
| `DISC-PIN-SESSION` ("discussion answers" are fetched for the new user) | `weak-verification` (low impact) | `apps/react-vite/src/app/routes/auth/login.tsx:20`, `register.tsx:29` | Kept single-discussion answers cached and removed only the lists → session tests passed. I found nothing on screen that shows `pinned` from those cached answers. |

**Suggested test additions**
- **Who pinned:** assert the exact set of keys on list and single-discussion answers.
- **Note:** assert `toBeVisible()` and that it comes before the table. `toBeVisible()` would catch `hidden`, but not hiding by a Tailwind class.
- **Pin answer:** assert it has no `author`.
- **Session:** open a discussion as the first user, then check that it is fetched again for the second.

## What held up
- **Project checks:** all 93 tests, `yarn check-types`, `yarn lint`, `ursus check --strict`, `ursus sync` and `ursus lint` pass.
- **Other mutations:** the tests caught every other one I tried. These covered pin ownership, team scoping, duplicates, saving to storage, ignoring `pinned` on create and edit, delete cleanup, migration, the list buttons, and clearing the cache on login and register.
- **Without the change:** with the six source files put back to `a7dc974`, every test group I ran failed. Many failures were only `TypeError`s from the missing pin model, which proves little, so I relied on the mutations.
- **Affected nodes:** the unchanged search, sort, empty-state, link, freshness, login-link and address nodes don't conflict with the change, and their tests pass.
- **Open decisions:** the two in the commit message are also written into `DISC-PIN-DELETE` and `DISC-PIN-SESSION`, so neither is unrecorded.

**Not run:** the Playwright smoke test that `POL-DISC-CODE` says must keep working. It isn't part of that node's verification command.

The repository is as I found it. The work log, with three minor points about the skill, is in `/work/handoff/worklog.md`.
