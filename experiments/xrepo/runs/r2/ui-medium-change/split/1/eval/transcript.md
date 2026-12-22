# 1 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-medium-change; cat request.md requirements.json; ls -R accept; D=$XWORK/runs/r2/ui-medium-change/split/1; cd $D; ls -R . | head -60; cat checks.json | head -c 5000
````
<details><summary>result, 7133 chars</summary>

````
# Pins are personal

Pinning was meant to help people find their discussions again, but only admins can use it and three is never enough. Pins become personal.

- Everyone who is signed in can pin and unpin any discussion of their team, admin or not, with the same "Pin" and "Unpin" buttons in the list.
- A pin counts only for the person who set it: in their list pinned discussions come first, and only they see the word "Pinned". Nobody else's list changes.
- There is no limit any more.
- The API keeps its addresses, `PUT` and `DELETE /discussions/:id/pin`; they and `pinned` in the answers are now about the person asking.
- Discussions that are pinned today stay pinned for the admins of that team, and only for them. Our mocked API keeps its data in the browser, so data saved with the old version has to be carried over there too.
- When a discussion is deleted, its pins are gone too.

It should be clear to people that a pin is only their own. Search, sorting, paging and the address work as they do now.
{
  "R1": "Non-admins have Pin/Unpin buttons and the API lets them pin",
  "R2": "A pin changes order and the word Pinned only for the person who set it",
  "R3": "No limit: a fourth and fifth pin work, the message is gone",
  "R4": "pinned in list and pin answers is about the caller",
  "R5": "Saved data of the old version: discussions pinned there are pinned for the admins of that team and for nobody else",
  "R6": "Pins of a deleted discussion are gone from the stored data",
  "K1": "UNCHANGED: pinned ones first whatever the sorting, across pages, only when they match the search",
  "K2": "UNCHANGED: search, sort, paging and address; deleting, creating and editing only by admins",
  "K3": "UNCHANGED: other teams' discussions cannot be pinned (404), signed out 401, pinned cannot be set through create or edit",
  "V1": "VAGUE: how people see that a pin is only their own",
  "_affected": {
    "false_afterwards": ["DOM-DISC-PIN", "API-DISC-PIN", "DISC-API-PIN", "DISC-PIN-UI"],
    "must_be_reread": ["DISC", "DISC-API-WRITE", "DOM-DISC-LIST", "API-DISC-LIST", "DISC-API-LIST", "DISC-FRESH", "POL-DISC-CODE"]
  },
  "_faults": {
    "F1": "A pin counts for the whole team in the order of the list",
    "F2": "pinned in the answers is true when anybody has pinned the discussion",
    "F3": "People who are not admins see no Pin button",
    "F4": "A fourth pin is refused",
    "F5": "Old pins are carried over to everybody in the team",
    "F6": "Unpinning removes th
... [4633 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/1/w; git status --short; git log --stat --format='--- %h %an %s%n%b' | head -150
````
<details><summary>result, 8542 chars</summary>

````
--- 5993291 Dev feat(react-vite): let every user pin, note that pins are personal
- every signed-in user gets the Pin/Unpin button in the list
- the discussions page says `Pins are only visible to you.`
- cached discussions are removed on login and register, so the next user of
  a tab never sees the previous user's pins

Implements DISC-PIN-UI, DISC-PIN-NOTE and DISC-PIN-SESSION.

Open decisions:
- a refused pin or unpin does not reload the list (alternative: reload it so that a deleted discussion's row disappears) - DISC-PIN-UI


 .../app/discussions/__tests__/discussions-page.tsx |   4 +-
 .../__tests__/discussions-pin-note.test.tsx        |  40 ++++++
 .../__tests__/discussions-pin-session.test.tsx     | 149 ++++++++++++++++++++
 .../discussions/__tests__/discussions-pin.test.tsx | 150 ++++++++++++++++-----
 .../src/app/routes/app/discussions/discussions.tsx |   3 +
 apps/react-vite/src/app/routes/auth/login.tsx      |   7 +
 apps/react-vite/src/app/routes/auth/register.tsx   |   7 +
 .../discussions/components/pin-discussion.tsx      |  23 ++--
 specgraph/nodes/behaviors/DISC-PIN-SESSION.json    |   5 +-
 specgraph/nodes/behaviors/DISC-PIN-UI.json         |   7 +-
 10 files changed, 343 insertions(+), 52 deletions(-)
--- 14c14f1 Dev feat(react-vite): make discussion pins personal in the mocked API
Pins are now `discussionPin` records of user and discussion. Every user can
pin any discussion of their team without a limit, `pinned` in each answer is
the caller's own pin, deleting a discussion deletes its pins, and stored
data with shared `pinned` flags becomes pins of the team's admins on load.

The Pin/Unpin buttons are unchanged; they still show for admins only.

Open decisions: none

Spec: DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-PIN-DELETE, DISC-PIN-MIGRATE


 .../discussions/__tests__/discussions-pin.test.tsx |  30 +---
 .../testing/mocks/__tests__/db-migration.test.ts   | 150 +++++++++++++++++
 apps/react-vite/src/testing/mocks/db.ts            |  49 +++++-
 .../handlers/__tests__/discussions-list.test.ts    |  60 ++++++-
 .../__tests__/discussions-pin-delete.test.ts       | 106 ++++++++++++
 .../handlers/__tests__/discussions-pin.test.ts     | 185 ++++++++++++---------
 .../handlers/__tests__/discussions-write.test.ts   |  51 +++---
 .../src/testing/mocks/handlers/discussions.ts      |  78 +++++----
 apps/react-vite/src/te
... [6042 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/1/w; git diff 4d88ee3 HEAD -- 'apps/react-vite/src' ':!**/__tests__/**'
````
<details><summary>result, 13346 chars</summary>

````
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
+          // cached discussions carry the previous user's pins
+          queryClient.removeQueries({
+            queryKey: getDiscussionsQueryOptions().queryKey,
+          });
           navigate(
             `${redirectTo ? `${redirectTo}` : paths.app.dashboard.getHref()}`,
             {
diff --git a/apps/react-vite/src/app/routes/auth/register.tsx b/apps/react-vite/src/app/routes/auth/register.tsx
index afee8a4..c2a6fa7 100644
--- a/apps/react-vite/src/app/routes/auth/register.tsx
+++ b/apps/react-vite/src/app/routes/auth/register.tsx
@@ -1,13 +1,16 @@
+import { useQueryClient } from '@tanstack/react-query';
 import { useState } from 'react';
 import { useNavigate, useSearchParams } from 'react-router';
 
 import { AuthLayout } from '@/components/layouts/auth-layout';
 import { paths } from '@/config/paths';
 import { RegisterForm } from '@/features/auth/component
... [10846 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/1/w; cat specgraph/nodes/*/*DISC*.json; cat specgraph/graph.json
````
<details><summary>result, 2387 chars</summary>

````
<persisted-output>
Output too large (37.1KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-medium-change-split-1/3388e042-d64f-49c9-80a3-0c9c75dd7c44/tool-results/bfbkxsam1.txt

Preview (start and end):
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-LIST",
  "type": "api_contract",
  "title": "GET /discussions with search, sort and page",
  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `
[… 35.2KB omitted …]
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
      "path": "nodes/behaviors/DISC-PIN-NOTE.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-PIN-SESSION",
      "path": "nodes/behaviors/DISC-PIN-SESSION.json",
      "expectedType": "behavior"
    },
    {
      "id": "DEC-DISC-PIN-STORE",
      "path": "nodes/decisions/DEC-DISC-PIN-STORE.json",
      "expectedType": "decision"
    }
  ]
}
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/split/1
````
</details>

**5. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/split/1; cat skill/result.json | python3 -c 'import json,sys;print(json.load(sys.stdin).get("result"))'; cat author/worklog.md build-*/worklog.md skill/worklog.md
````
<details><summary>result, 3154 chars</summary>

````
None
# Work log: U1 (personal pins in the mocked API)

- **minor** | POL-DISC-CODE, DISC-API-PIN and DISC-PIN-DELETE tests (`yarn vitest run`).
  Wanted: a note that the mock database outlives a test (setup-tests.ts clears only localStorage),
  which matters now that assertions count all `discussionPin` records.
  Got it from: code, after a failing run.
  Did: `drop(db)` in `afterEach` of the pin, pin-delete, write and migration tests.
# Work log (U2)

- DISC-PIN-SESSION constraint vs code (`ursus context`): it says invalidating "would still show the old data first", but the discussions clientLoader already refetches invalidated queries, so an invalidate-only implementation passed all the listed asserts (found by mutating the code). Only the discussion page loader returns invalidated data. Got it from the code; corrected the wording, added an assert and a test that the cached discussion is removed. Minor.
- DISC-PIN-UI: silent on whether a refused pin reloads the list. Own assumption (keep existing behaviour: no reload), written into the node. Minor.
- DISC-PIN-SESSION verification "in one running app": `<App />` cannot be rendered under vitest (`react-router/dom` RouterProvider gets a second router context, "useLocation() may be used only in the context of a <Router>"). Used `createAppRouter` with `RouterProvider` from `react-router`. Got it from the code. Minor.
- POL-DISC-CODE / test utils: silent on the mock database keeping records between tests of one file (`resetDb` only clears localStorage), so lookups by title hit earlier tests' discussions. Got it from the code (src/testing/mocks/db.ts); filtered by teamId. Minor.
- Playwright: the repo's @playwright/test wants browser build 1217, the preinstalled one is 1243, so `yarn playwright test` fails to launch. Ran with a temporary config pointing `executablePath` to /opt/pw-browsers/chromium (not committed). Minor.
# Work log: ursus-coherence on 4d88ee3..HEAD

1. **minor**, skill step 3 (weak-verification). Tried to judge each node's `verification` by mutation. Several nodes' own commands miss a property that another node's test (or the suite) catches. The skill does not say whether "can break unnoticed" means unnoticed by this node's command or by the suite. Wanted: one sentence on this. Did: reported both cases, marked apart.
2. **minor**, skill step 3 (before/after). Reverting the sources to the base while keeping the new tests mostly fails for missing things the tests rely on (`db.discussionPin` Type
... [654 more characters]
````
</details>

**6. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/split/1; cat briefs/U1.md units.json; wc -c briefs/*; ls author skill; cat author/units.json
````
<details><summary>result, 17678 chars</summary>

````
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
        "a discussion the caller pinned that is last in the sort comes first on page 1 and is absent when it does not match",
        "total and totalPages count matches",
        "another team's discussions never appear",
        "equal titles are ordered newest first",
        "two discussions the caller pinned follow the chosen sort among themselves",
        "a page past the end returns empty data with the true meta",
        "with a teammate's pin on a discussion, the caller's list keeps it in its sort position with pinned false, while the teammate's list has it first with pinned true",
        "more than 3 pins of the caller are all first, also across pages"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct], DOM-DISC-PIN [direct], API-DISC-LIST [direct], DEC-DISC-PIN-STORE [direct]
Implements: API-DISC-LIST, DOM-DISC-LIST
Within: DISC

# DISC-API-PIN [behavior]: Pin API sets and removes the caller's own pin

{
  "expectation": "When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the caller's own pin or refuses exactly as API-DISC-PIN says.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts",
      "asserts": [
        "a USER and an ADMIN can each pin and unpin, and GET /discussions/:id and the list reflect it for them",
        "a teammate who did not pin gets pinned false from GET one and the list, before and after",
        "two users pin the same discussion and one unpins: the other's pin stays",
  
... [15178 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/split/1; head -c 1500 skill/result.json; echo; grep -n '' skill/transcript.md | tail -60; cat skill/prompt.md; cat skill/ursus-calls.jsonl | head
````
<details><summary>result, 11089 chars</summary>

````
{
 "outcome": "success",
 "is_error": false,
 "turns": 20,
 "tool_calls": 19,
 "minutes": 8.2,
 "cost_usd": 0.66,
 "final": "**Verdict: `incoherent`, from `weak-verification` only.** I found no case where the code does something other than what the graph says. But two things the graph states can be broken with all 99 tests still passing.\n\nOn the unchanged code, the full suite (26 files, 99 tests), `check-types`, `lint`, `ursus check --strict` and `ursus sync` all pass.\n\n## Findings\n\n**Unguarded by any test (these drive the verdict)**\n\n| Node | Kind | File:line | Evidence |\n|---|---|---|---|\n| `DISC-API-WRITE` | weak-verification | `apps/react-vite/src/testing/mocks/handlers/discussions.ts:46`; `specgraph/nodes/behaviors/DISC-API-WRITE.json:18` | The constraint says both handlers take only `title` and `body`. I made POST and PATCH spread the whole request body, and all 99 tests passed. A probe on that mutant moved a discussion to another team by sending `teamId`. `pinned` itself stays safe, because the database model drops it. |\n| `DEC-DISC-PIN-STORE` | weak-verification | `apps/react-vite/src/testing/mocks/db.ts:22-29`; `specgraph/nodes/decisions/DEC-DISC-PIN-STORE.json:9` | The decision says the `discussion` model loses `pinned`. I added `pinned: Boolean` back, and all 99 tests passed. |\n\n**Missed by the node's own command, but covered by other tests (lower priority)**\n\n| Node | Kind | File:line | Evidence |\n|---|---|---|---|\n| `API-DISC-LIST` | weak-verific
1174:specgraph/nodes/api_contracts/API-DISC-LIST.json-8-    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
1175:specgraph/nodes/api_contracts/API-DISC-LIST.json-9-  ],
1176:specgraph/nodes/api_contracts/API-DISC-LIST.json-10-  "links": {
1177:--
1178:specgraph/nodes/domains/DOM-DISC-PIN.json:7:  "verification": [
1179:specgraph/nodes/domains/DOM-DISC-PIN.json-8-    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
1180:specgraph/nodes/domains/DOM-DISC-PIN.json-9-  ],
1181:specgraph/nodes/domains/DOM-DISC-PIN.json-10-  "links": {
1182:--
1183:specgraph/nodes/behaviors/DISC-API-WRITE.json:7:  "verification": [
1184:specgraph/nodes/behaviors/DISC-API-WRITE.json-8-    {
1185:specgraph/nodes/behaviors/DISC-API-WRITE.json-9-      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts",
1186:specgraph/nodes/behaviors/DISC-API-WRIT
... [8589 more characters]
````
</details>

**8. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/1/w/specgraph/nodes; cat behaviors/DISC-PIN-{UI,NOTE,SESSION}.json behaviors/DISC-FRESH.json features/DISC.json
````
<details><summary>result, 8059 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DISC-PIN-UI",
  "type": "behavior",
  "title": "Every user pins and unpins from the list",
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
        "Pin on a discussion deleted meanwhile shows `Discussion not found` exactly once, and the list is not requested again",
        "the button shows a loading state while its request runs and success raises `Discussion Pinned` / `Discussion Unpinned`",
        "the discussion page of a pinned discussion offers no Pin or Unpin button and shows no Pinned"
      ]
    }
  ],
  "constraints": [
    "Columns: Title, Created At, View, Pin/Unpin, Delete. A pinned row's title cell holds the title and a separate element whose text is exactly `Pinned`; unpinned rows have no such element.",
    "The button's text and accessible name are exactly `Pin` or `Unpin`. Every signed-in user gets it: remove the `Authorization` wrapper in src/features/discussions/components/pin-discussion.tsx. Delete stays admin-only. It shows a loading state while its request runs.",
    "The mutation hooks stay in src/features/discussions/api and, on success, invalidate all discussion lists (DEC-DISC-URL).",
    "A refused pin or unpin shows the API's message. The api client interceptor already raises that error notification: add no second one.",
    "Success raises a notification `Discussion Pinned` / `Discussion Unpinned`. Pinning is offered only in the list, not on the discussion page, and the discussion page shows no marker.",
    "An admin's row name stays `<title> <date> View Pin Delete Discussion`; a USER's row now has the Pin button too.",
    "After a refusal nothing else happens: the list is not reloaded, so a row whose discussion is gone stays until the list is next load
... [5559 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/1/w/apps/react-vite; ls ../../specgraph; cat src/lib/auth.tsx; cat src/features/discussions/api/{get-discussion,get-discussions,pin-discussion,unpin-discussion,delete-discussion,update-discussion}.ts; cat src/app/router.tsx; cat src/app/routes/app/discussions/discussion.tsx src/features/discussions/components/discussion-view.tsx; grep -rn "logout\|useLogout\|queryClient" src --include=*.tsx --include=*.ts | grep -v __tests__ | head -50
````
<details><summary>result, 19224 chars</summary>

````
graph.json
nodes
import { configureAuth } from 'react-query-auth';
import { Navigate, useLocation } from 'react-router';
import { z } from 'zod';

import { paths } from '@/config/paths';
import { AuthResponse, User } from '@/types/api';

import { api } from './api-client';

// api call definitions for auth (types, schemas, requests):
// these are not part of features as this is a module shared across features

const getUser = async (): Promise<User> => {
  const response = await api.get('/auth/me');

  return response.data;
};

const logout = (): Promise<void> => {
  return api.post('/auth/logout');
};

export const loginInputSchema = z.object({
  email: z.string().min(1, 'Required').email('Invalid email'),
  password: z.string().min(5, 'Required'),
});

export type LoginInput = z.infer<typeof loginInputSchema>;
const loginWithEmailAndPassword = (data: LoginInput): Promise<AuthResponse> => {
  return api.post('/auth/login', data);
};

export const registerInputSchema = z
  .object({
    email: z.string().min(1, 'Required'),
    firstName: z.string().min(1, 'Required'),
    lastName: z.string().min(1, 'Required'),
    password: z.string().min(5, 'Required'),
  })
  .and(
    z
      .object({
        teamId: z.string().min(1, 'Required'),
        teamName: z.null().default(null),
      })
      .or(
        z.object({
          teamName: z.string().min(1, 'Required'),
          teamId: z.null().default(null),
        }),
      ),
  );

export type RegisterInput = z.infer<typeof registerInputSchema>;

const registerWithEmailAndPassword = (
  data: RegisterInput,
): Promise<AuthResponse> => {
  return api.post('/auth/register', data);
};

const authConfig = {
  userFn: getUser,
  loginFn: async (data: LoginInput) => {
    const response = await loginWithEmailAndPassword(data);
    return response.user;
  },
  registerFn: async (data: RegisterInput) => {
    const response = await registerWithEmailAndPassword(data);
    return response.user;
  },
  logoutFn: logout,
};

export const { useUser, useLogin, useLogout, useRegister, AuthLoader } =
  configureAuth(authConfig);

export const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
  const user = useUser();
  const location = useLocation();

  if (!user.data) {
    return (
      <Navigate
        to={paths.auth.login.getHref(location.pathname + location.search)}
        replace
      />
    );
  }

  return children;
};
import { useQuery, queryOptions } from '@tanstack/react-query';

import
... [16724 more characters]
````
</details>

**10. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/1/w/specgraph/nodes; cat decisions/DEC-DISC-URL.json behaviors/DISC-{SEARCH,SORT,EMPTY,LINKS,LINK-LOGIN}.json; git diff 4d88ee3 HEAD --stat -- .; git diff 4d88ee3 HEAD -- domains policies api_contracts features
````
<details><summary>result, 24233 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DEC-DISC-URL",
  "type": "decision",
  "title": "The address holds the list state",
  "statement": "On /app/discussions the search term, sort and page are the query parameters `q`, `sort` (`newest`|`oldest`|`title`) and `page`, read with the meaning in DOM-DISC-LIST. Defaults are never written: no `q` when there is no search, no `sort=newest`, no `page=1`. The only other list state is the text being typed in the search box. The route clientLoader, the list and the query key all derive q, sort and page from the address through one shared parser in the discussions feature, so the loader prefetches exactly what the list reads. React Query keys for lists stay under the `['discussions', ...]` prefix and include q, sort and page. Create and delete invalidate `getDiscussionsQueryOptions().queryKey`; called without arguments it must still be exactly `['discussions']`, so that every cached page, search and sort is invalidated. Rejected: filtering or sorting in the browser (the API must do it across all pages).",
  "category": "pattern",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-links.test.tsx"
  ],
  "metadata": {
    "rationale": "A copied link must open the same view, so the address is the only source of truth; a second copy in a store or component state would drift from it."
  },
  "links": {
    "constrains": [
      "DISC-SEARCH",
      "DISC-EMPTY",
      "DISC-SORT",
      "DISC-LINKS",
      "DISC-FRESH",
      "DISC-PIN-UI"
    ]
  }
}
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

... [21733 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/1/w/apps/react-vite/src; cat app/routes/app/discussions/__tests__/discussions-pin{,-session,-note}.test.tsx; cat testing/mocks/handlers/__tests__/discussions-{pin,write}.test.ts
````
<details><summary>result, 19494 chars</summary>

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
    
... [16994 more characters]
````
</details>

**12. Bash** 
````
cd /home/user/ursus/experiments/xrepo; cat cases/ui-medium-change/accept/accept.test.tsx; cat run2.py | head -80; cat $XWORK/ws/r2/ui-medium-change/split/1/w/apps/react-vite/src/testing/mocks/__tests__/db-migration.test.ts
````
<details><summary>result, 20046 chars</summary>

````
import { useLocation } from 'react-router';

import { drop } from '@mswjs/data';

import { db, initializeDb } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';
import { createDiscussion, createUser, fireEvent, loginAsUser, renderApp, screen, userEvent, waitFor, within } from '@/testing/test-utils';

import { default as DiscussionsRoute } from '../discussions';

vi.setConfig({ testTimeout: 30000 });
afterEach(() => drop(db));
const T = { timeout: 6000 };
let loc = '';
const Probe = () => { const l = useLocation(); loc = l.pathname + l.search; return <DiscussionsRoute />; };
const titles = () => screen.queryAllByRole('row').slice(1).map((r) => within(r).getAllByRole('cell')[0].textContent!.replace(/pinned/i, '').trim());
const row = (t: string) => screen.getAllByRole('row').find((r) => r.textContent!.includes(t))!;
const seed = async (n: string[], role = 'ADMIN') => {
  const user = await createUser({ role });
  let i = 0;
  for (const title of n) await createDiscussion({ title, teamId: user.teamId, authorId: user.id, createdAt: 1700000000000 + 1000 * i++ });
  return user;
};
const open = (user: any, url = '/') => renderApp(<Probe />, { user, url });
const box = () => screen.findByLabelText('Search discussions', {}, T);
const requests = () => { const u: string[] = []; const h = ({ request }: any) => { const x = new URL(request.url); if (request.method === 'GET' && /\/discussions$/.test(x.pathname)) u.push(x.search); }; server.events.on('request:start', h); return u; };
const names = (n: number, p = 'Item') => Array.from({ length: n }, (_, i) => `${p} ${String(i).padStart(2, '0')}`);

const pinBtn = (t: string) => within(row(t)).getByRole('button', { name: /^pin\b/i });
const unpinBtn = (t: string) => within(row(t)).getByRole('button', { name: /^unpin\b/i });
const mate = (user: any, role = 'USER') => createUser({ role, teamId: user.teamId });
const api = 'https://api.bulletproofapp.com';
const base = async () => (await import('@/config/env')).env.API_URL || api;
const call = async (method: string, path: string, body?: any) => fetch(`${await base()}${path}`, { method, credentials: 'include', headers: { 'content-type': 'application/json' }, body: body && JSON.stringify(body) });
const list = async (user: any, q = '') => { await loginAsUser(user); return (await (await call('GET', `/discussions${q}`)).json()).data as any[]; };
const id = (t: string) => db.discussion.getAll().find((d: any) => d.title === t)!.id;

test('R1 people who are
... [17546 more characters]
````
</details>

**13. Bash** 
````
X=/home/user/ursus/experiments/xrepo; sed -n '/def inside/,+40p' $X/run.py; XWORK=$XWORK python3 $X/run2.py r2 in ui-medium-change/split/1 'pwd; ls /work /work/accept; git status --short; ursus --version; ls /opt/ursus/docs; ls /tmp'
````
<details><summary>result, 3284 chars</summary>

````
    def inside(s, tree, cmd, timeout=900, log=None, binds=(), ursus=True):
        return sh(ns(cmd, s.ws / tree, s.project, binds, ursus), "/", s.env(tree), timeout, log)

    def opaque(s, name):
        """Real location behind a bind mount. The mount table shows it to the agent, so the name must say nothing."""
        d = WORK / "c" / hashlib.sha256(f"{s.rnd}/{s.n}/{name}".encode()).hexdigest()[:10]; d.parent.mkdir(exist_ok=True)
        return d

    def db(s, tree): return "app_" + hashlib.sha256(f"{s.rnd}{s.n}{tree}".encode()).hexdigest()[:6]

    # -- workspaces ---------------------------------------------------------------------------------------------
    def tree(s, name, source=None):
        w, link = s.opaque(name), s.ws / name
        if w.exists(): shutil.rmtree(w)
        link.parent.mkdir(parents=True, exist_ok=True); link.unlink(missing_ok=True); link.symlink_to(w)
        g = "git -c user.name=Dev -c user.email=dev@localhost"
        if source: sh(f"git clone -q {source} {w}", "/", os.environ)
        elif s.c.get("repo"):
            w.mkdir(); sh(f"git -C {SRC/s.c['repo']} archive {s.c['rev']} | tar x -C {w}", "/", os.environ)
        else: w.mkdir()
        if s.c.get("db"):
            sh(f"su postgres -c 'psql -c \"drop database if exists {s.db(name)}\" -c \"create database {s.db(name)}\"'", "/", os.environ)
        if not source: sh(f"git init -q -b main && {g} add -A && {g} commit -q --allow-empty -m 'Initial commit'", w, os.environ)
        sh("git remote remove origin; git config user.name Dev; git config commit.gpgsign false; git config user.email dev@localhost; printf '.claude/skills/ursus-*\\n.pnpm-store/\\n' >> .git/info/exclude", w, os.environ)
        if s.c.get("setup"):
            code, out = s.inside(name, s.c["setup"], 900, s.run / f"setup-{name}.log")
            if code: raise SystemExit(f"{s.n}/{name}: setup failed\n{out[-1500:]}")
            if not source: sh(f"{g} add -A && {g} commit -q --amend --no-edit --allow-empty", w, os.environ)
        if name != "sealed":
            (w / ".claude/skills").mkdir(parents=True, exist_ok=True)
            for k in (TOOLS / "ursus/skills").iterdir(): shutil.copytree(k, w / ".claude/skills" / k.name, dirs_exist_ok=True)

    # -- agent sessions -----------------------------------------------------------------------------------------
    def agent(s, stage, tree, prompt, ursus, budget, binds=(), outside=None):
        d = s.run / stage; d.mkdir(parents=True, exist_ok=True)

... [784 more characters]
````
</details>

Requirements, graph and diff are read; next I'm planting the eight faults one at a time and running the project's tests against each.


**14. Bash** 
````
cat > /tmp/claude-0/s/075865784624/scratchpad/faults.py <<'EOF'
import subprocess, pathlib
H='src/testing/mocks/handlers/discussions.ts'; D='src/testing/mocks/db.ts'; B='src/features/discussions/components/pin-discussion.tsx'
F={
'F1':[(H,"const pinnedIds = findPinnedIds(user?.id);","const pinnedIds = new Set(db.discussionPin.getAll().filter((p) => db.user.findFirst({ where: { id: { equals: p.userId } } })?.teamId === user?.teamId).map((p) => p.discussionId));")],
'F2':[(H,".findMany({ where: { userId: { equals: userId } } })",".getAll()")],
'F3':[(B,"import { useNotifications } from '@/components/ui/notifications';","import { useNotifications } from '@/components/ui/notifications';\nimport { useUser } from '@/lib/auth';"),(B,"  const label = pinned","  const me = useUser();\n  if (me.data?.role !== 'ADMIN') return null;\n  const label = pinned")],
'F4':[(H,"    } else if (!db.discussionPin.findFirst({ where: ownPin })) {","    } else if (!db.discussionPin.findFirst({ where: ownPin })) {\n      if (findPinnedIds(user?.id).size >= 3) return HttpResponse.json({ message: 'You can pin at most 3 discussions' }, { status: 400 });")],
'F5':[(D,"const admins = (database.user ?? []).filter((user) => user.role === 'ADMIN');","const admins = database.user ?? [];")],
'F6':[(H,"db.discussionPin.deleteMany({ where: ownPin });","db.discussionPin.deleteMany({ where: { discussionId: ownPin.discussionId } });")],
'F7':[(H,"""          db.discussionPin.deleteMany({
            where: { discussionId: { equals: discussionId } },
          });
""","")],
'F8':[(H,"""      teamId: {
        equals: user?.teamId,
      },
    };
    const discussion""","""    };
    const discussion""")],
}
for k,v in F.items():
    orig={}
    for f,a,b in v:
        p=pathlib.Path(f); orig.setdefault(f,p.read_text()); t=p.read_text(); assert a in t,(k,a); p.write_text(t.replace(a,b,1))
    try:
        r=subprocess.run("yarn -s vitest run discussion db-migration 2>&1",shell=True,capture_output=True,text=True).stdout
    finally:
        for f,t in orig.items(): pathlib.Path(f).write_text(t)
    import re
    r=re.sub(r'\x1b\[[0-9;]*m','',r)
    print('=====',k); print('\n'.join(sorted(set(l for l in r.splitlines() if re.search(r'^ FAIL|Test Files |^      Tests ',l))))[:1800])
EOF
cd /tmp/claude-0/s/075865784624/scratchpad; B64=$(base64 -w0 faults.py); XWORK=$PWD/x python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-medium-change/split/1 "cd /work/bulletproof-react/apps/react-vite && echo $B64 | base64 -d > /tmp/faults.py && python3 -I /tmp/faults.py; git status --short"
````
<details><summary>result, 5137 chars</summary>

````
===== F1
      Tests  7 failed | 73 passed (80)
 FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > a user registering into the team sees no pins of the previous one
 FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > the next user sees their own pins right after signing in
 FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > the next user to log in sees no pins of the previous one
 FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a teammate's pin changes nothing for the user
 FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > orders and marks by the caller's pins only
 FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a teammate who did not pin sees no pin, before and after
 FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > unpinning leaves the other user's pin
 Test Files  4 failed | 11 passed (15)
===== F2
      Tests  8 failed | 72 passed (80)
 FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > a user registering into the team sees no pins of the previous one
 FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > the next user sees their own pins right after signing in
 FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > the next user to log in sees no pins of the previous one
 FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a teammate's pin changes nothing for the user
 FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > orders and marks by the caller's pins only
 FAIL  src/testing/mocks/handlers/__tests__/discussions-pin-delete.test.ts > answers pinned false when only a teammate had pinned it
 FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a teammate who did not pin sees no pin, before and after
 FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > unpinning leaves the other user's pin
 Test Files  5 failed | 10 passed (15)
===== F3
      Tests  8 failed | 72 passed (80)
 FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > a user registering into the team sees no pins of the previous one
 FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > the next user sees their own pins right after signing in
 FAIL  src/app/routes/app/discussions/__tests__/discussion
... [2637 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/1/w; python3 -I -c '
import json,glob
t=0
for f in sorted(glob.glob("specgraph/nodes/behaviors/*.json")):
    d=json.load(open(f)); n=sum(len(v.get("asserts",[])) for v in d["verification"] if isinstance(v,dict)); print(d["id"],n); t+=n
print(t)'; cd apps/react-vite/src; cat testing/mocks/handlers/__tests__/discussions-{list,pin-delete}.test.ts; ls app/routes/app/discussions/__tests__/; grep -n "test(\|it(" app/routes/app/discussions/__tests__/discussions-{search,sort,empty,links,fresh}.test.tsx lib/__tests__/redirect-to.test.tsx; git log --oneline | head
````
<details><summary>result, 13197 chars</summary>

````
DISC-API-LIST 13
DISC-API-PIN 8
DISC-API-WRITE 3
DISC-EMPTY 3
DISC-FRESH 3
DISC-LINK-LOGIN 2
DISC-LINKS 6
DISC-PIN-DELETE 5
DISC-PIN-MIGRATE 5
DISC-PIN-NOTE 2
DISC-PIN-SESSION 4
DISC-PIN-UI 8
DISC-SEARCH 10
DISC-SORT 4
76
import { env } from '@/config/env';
import {
  createDiscussion,
  createPin,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

type ListResponse = {
  data: { title: string; pinned: boolean }[];
  meta: { page: number; total: number; totalPages: number };
};

const setup = async () => {
  const user = await createUser();
  await loginAsUser(user);

  // createdAt is the age rank: a higher number is newer
  const add = (title: string, createdAt: number, extra: object = {}) =>
    createDiscussion({
      title,
      createdAt,
      teamId: user.teamId,
      authorId: user.id,
      ...extra,
    });

  const addPinned = async (title: string, createdAt: number) => {
    const discussion = await add(title, createdAt);
    await createPin(user, discussion);
    return discussion;
  };

  return { user, add, addPinned };
};

const list = async (params: Record<string, string> = {}) => {
  const res = await fetch(
    `${env.API_URL}/discussions?${new URLSearchParams(params)}`,
  );
  expect(res.status).toBe(200);
  return (await res.json()) as ListResponse;
};

const titles = async (params?: Record<string, string>) =>
  (await list(params)).data.map((d) => d.title);

const numbered = (from: number, to: number) =>
  Array.from({ length: from - to + 1 }, (_, i) => `Topic ${from - i}`);

test('cuts the newest-first list into pages of 10 with meta', async () => {
  const { add } = await setup();
  for (let i = 1; i <= 12; i++) await add(`Topic ${i}`, i);

  const first = await list();
  expect(first.data.map((d) => d.title)).toEqual(numbered(12, 3));
  expect(first.data[0]).toMatchObject({ pinned: false });
  expect(first.meta).toEqual({ page: 1, total: 12, totalPages: 2 });

  expect(await titles({ page: '2' })).toEqual(numbered(2, 1));
  expect(await list({ page: '5' })).toEqual({
    data: [],
    meta: { page: 5, total: 12, totalPages: 2 },
  });
  for (const page of ['0', '-1', '1.5', 'abc', '']) {
    expect((await list({ page })).meta.page).toBe(1);
  }
});

test('searches all titles, ignoring case and surrounding spaces', async () => {
  const { add } = await setup();
  // the oldest of 12, so on page 2 of the unfiltered list
  await add('The Quarterly Roadmap review', 1);
  for (let i = 2; i <= 12; i++) await add(`Topic ${i}
... [10697 more characters]
````
</details>

**16. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/split/1; cat briefs/U2.md; cat build-U*/prompt.md | head -30; grep -c . build-U*/transcript.md; cat */ursus-calls.jsonl | python3 -I -c 'import sys,json
for l in sys.stdin:
  d=json.loads(l); print(d["argv"],d["exit"],d.get("stderr","")[:100])' 
````
<details><summary>result, 24341 chars</summary>

````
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
      "command": "cd apps/r
... [21841 more characters]
````
</details>

**17. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/split/1; cat author/transcript.md | head -c 14000; echo; grep -o 'ursus [a-z-]*[^"\n]\{0,60\}' author/transcript.md | head -40; cat author/worklog.md
````
<details><summary>result, 14963 chars</summary>

````
# 1 / author


**1. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs specgraph specgraph/nodes; git log --oneline | head -5; git status --short
````
<details><summary>result, 7799 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, b
... [12463 more characters]
````
</details>

**18. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; cat > probe.sh <<'EOF'
cd /work/bulletproof-react
ursus --help | sed -n 1,30p
echo ---ctx; ursus context DISC-PIN-UI DISC-PIN-NOTE DISC-PIN-SESSION | grep -E '^## |DOM-DISC-LIST \(' | cut -c1-120
echo ---show; ursus show DOM-DISC-LIST | tail -15
echo ---aff; ursus affected DOM-DISC-LIST; echo "---aff leaf"; ursus affected DISC-PIN-DELETE; echo "exit $?"
rm -rf /tmp/g && mkdir /tmp/g && cp -r specgraph /tmp/g/ && cd /tmp/g && git init -q && git -c user.name=a -c user.email=a@b add -A && git -c user.name=a -c user.email=a@b commit -qm init
mkdir -p apps/react-vite/src && echo 1 > apps/react-vite/src/x.ts && git add -A && git -c user.name=a -c user.email=a@b commit -qm "code

Spec: NO-SUCH-NODE"
echo ---sync-bogus; ursus sync --code apps/react-vite/src; echo "exit $?"
echo ---check-bad-ref
sed -i 's/DOM-DISC-LIST/DOM-GONE/g' specgraph/nodes/api_contracts/API-DISC-LIST.json
sed -i 's#discussions-pin-note.test.tsx#no-such.test.tsx#' specgraph/nodes/behaviors/DISC-PIN-NOTE.json
ursus check --strict; ursus lint
cd /work/bulletproof-react/apps/react-vite; rm -rf /tmp/g
cat > /tmp/m.py <<'PY'
import subprocess,pathlib,re
H='src/testing/mocks/handlers/discussions.ts'
M={'api-write-spread':[(H,"...pickWritableFields(data),\n      });","...(data as any),\n      });"),(H,"data: pickWritableFields(data),","data: data as any,")],
'model-keeps-pinned':[('src/testing/mocks/db.ts',"    createdAt: Date.now,\n  },\n  discussionPin","    pinned: Boolean,\n    createdAt: Date.now,\n  },\n  discussionPin")],
'session-invalidate-login':[('src/app/routes/auth/login.tsx','removeQueries','invalidateQueries')],
'session-nothing-register':[('src/app/routes/auth/register.tsx','queryClient.removeQueries','void ({} as any)?.removeQueries?.')],
'ui-pin-hook-no-invalidate':[('src/features/discussions/api/pin-discussion.ts','queryClient.invalidateQueries','void (0 as any); ((_: any) => _)')],
}
for k,v in M.items():
    o={}
    try:
        for f,a,b in v:
            p=pathlib.Path(f); o.setdefault(f,p.read_text()); t=p.read_text()
            if a not in t: print(k,'PATTERN MISSING',a); continue
            p.write_text(t.replace(a,b,1))
        r=subprocess.run("yarn -s vitest run discussion db-migration 2>&1",shell=True,capture_output=True,text=True).stdout
        r=re.sub(r'\x1b\[[0-9;]*m','',r)
        print('==',k); print('\n'.join(l for l in r.splitlines() if re.search(r'Test Files |^      Tests ',l)))
    finally:
        for f,t in o.items(): pathlib.Path(f).write_text(t)
PY
python3 -I /tmp/m.py; cd /work/bulletproof-react; git status --short
EOF
B=$(base64 -w0 probe.sh); XWORK=$PWD/x python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-medium-change/split/1 "echo $B | base64 -d > /tmp/probe.sh && bash /tmp/probe.sh"
````
<details><summary>result, 5329 chars</summary>

````
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  remove    Delete a node and its place in groups. Refuses while other nodes link to it
  rename    Give a node another id, in its file, the index and every link and pin
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: redundant depends_on, near-duplicates, stale pins; and unconnected islands
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
  -V, --version        Print version
---ctx
## POL-DISC-CODE [policy]: Codebase conventions for the discussions work
## DOM-DISC-PIN [domain]: A pin belongs to one user
## API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
## API-DISC-PIN [api_contract]: Pin and unpin endpoints act for the caller
## DEC-DISC-URL [decision]: The address holds the list state
## DEC-DISC-PIN-STORE [decision]: Pins are records of user and discussion, not a discussion field
## DISC-API-PIN [behavior]: Pin API sets and removes the caller's own pin
## DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discus
... [2829 more characters]
````
</details>

**19. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; cat > probe2.sh <<'EOF'
rm -rf /tmp/g && mkdir /tmp/g && cp -r /work/bulletproof-react/specgraph /tmp/g/ && cd /tmp/g && git init -q
c() { git add -A && git -c commit.gpgsign=false -c user.name=a -c user.email=a@b commit -qm "$1"; }
c init; mkdir -p apps/react-vite/src && echo 1 > apps/react-vite/src/x.ts; c "code

Spec: NO-SUCH-NODE"
echo ---sync; ursus sync --code apps/react-vite/src; echo "exit $?"
sed -i 's/(DEC-DISC-PIN-STORE)/(DEC-GONE)/' specgraph/nodes/policies/POL-DISC-CODE.json; ursus fmt >/dev/null; echo ---text-ref; ursus check --strict; ursus lint
cd /; rm -rf /tmp/g /tmp/m.py /tmp/probe.sh /tmp/faults.py; cd /work/bulletproof-react; git status --short
EOF
B=$(base64 -w0 probe2.sh); XWORK=$PWD/x python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-medium-change/split/1 "echo $B | base64 -d > /tmp/probe2.sh && bash /tmp/probe2.sh"; grep -n -i 'sync\|Spec:' x/ws/r2/ui-medium-change/split/1/w/.claude/skills/ursus-implement/SKILL.md; cd x/ws/r2/ui-medium-change/split/1/w; cat .claude/skills/ursus-review/SKILL.md | head -40; git status --short; grep -n 'test(' apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
````
<details><summary>result, 3620 chars</summary>

````
---sync
FAIL: 1 of 1 change(s) break the spec/code rule
113e7191 code: `Spec:` names NO-SUCH-NODE, which is not a node
exit 1
---text-ref
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 22 node(s))
25:    - If the commit edits no node, it needs a trailer: `Spec: ID[, ID...]` names the nodes it implements as written; `Spec: none (<reason>)` says that no behaviour changes.
27:6. **Sync check.** `ursus check --strict` must print `ok: 0 error(s), 0 warning(s)`. After committing, `ursus sync --code PATH...` (the source directories) must be ok as well.
---
name: ursus-review
description: Review the quality of a spec graph itself. Use when asked to vet, lint or clean up a graph, check minimalism, find islands, duplicates, ambiguity or stale pins, or review a graph change.
---

# Vet a graph

Checklist: docs `minimalism.md#checklist-for-a-reviewer`; codes: `validation.md`.

1. `ursus check --strict`: every finding is an error to fix first.
2. `ursus lint`: redundant `depends_on`, near-duplicates, stale pins, connected components (orphans are `check` errors). Each is a heuristic: confirm with `ursus show ID` before acting.
3. `ursus stats`: skewed counts (many nodes, few edges; behaviors without a feature) point at structure problems.
4. Walk the checklist: atomic nodes, runnable `verification` that is not weak (it must fail if the behavior breaks; docs `minimalism.md#2-executable-verification`), each rule stated once (via `constrains`; a behavior restating the invariant of the domain it `implements`, to make it testable, is fine), `command` runnable as it stands and an entry in `asserts` for every property the node states, decisions with rationale, no two active decisions that compete for the same nodes without `supersedes` (`check` does not report them; unrelated decisions of one category are fine). Then read `ursus context ID...` for nodes that will be built together: do rules reach every node that needs them, does anything contradict, does `depends_on` follow the order in which things can be built, are the nodes it names but does not include needed? A node marked obsolete in its text should be removed (docs `workflow.md#remove-or-rename-a-node`); a superseded decision stays.
5. **Evidence only.** Keep a finding only if you confirmed it with a command and its output or a file:line; a test gap is a finding only when a node's `verification` claims to cover it. Drop speculation. **Spec ahead of the code:** the tests do not exist yet, so judge the `
... [1120 more characters]
````
</details>

**20. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/1/w; sed -n 1,100p apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx; cat $XWORK/runs/r2/ui-medium-change/split/1/build-U2/worklog.md | head -3; grep -n 'ursus-review\|ursus review' $XWORK/runs/r2/ui-medium-change/split/1/author/transcript.md | head
````
<details><summary>result, 3998 chars</summary>

````
import { useUpdateDiscussion } from '@/features/discussions/api/update-discussion';
import { db } from '@/testing/mocks/db';
import { act, screen, userEvent, waitFor, within } from '@/testing/test-utils';

import {
  numberedTitles,
  renderDiscussions,
  rowTitles,
} from './discussions-page';

const idOf = (title: string) =>
  db.discussion.findFirst({ where: { title: { equals: title } } })!.id;

// stands in for the update flow of the discussion page
const Rename = () => {
  const update = useUpdateDiscussion();
  return (
    <button
      onClick={() =>
        update.mutate({
          discussionId: idOf('Apple'),
          data: { title: 'Cherry', body: 'body' },
        })
      }
    >
      {update.isSuccess ? 'Renamed' : 'Rename'}
    </button>
  );
};

test.each([false, true])(
  'shows an edited title in the list shown next (route loader: %s)',
  async (withLoader) => {
    const { router } = await renderDiscussions({
      titles: ['Banana', 'Apple'],
      url: '/app/discussions?sort=title',
      withLoader,
      routes: [{ path: '/rename', element: <Rename /> }],
    });
    await waitFor(() => expect(rowTitles()).toEqual(['Apple', 'Banana']));

    await act(() => router.navigate('/rename'));
    await userEvent.click(screen.getByRole('button', { name: 'Rename' }));
    await screen.findByRole('button', { name: 'Renamed' });
    await act(() => router.navigate('/app/discussions?sort=title'));

    await screen.findByRole('table');
    // with the loader, the old list must not show up at all
    if (withLoader) expect(rowTitles()).toEqual(['Banana', 'Cherry']);
    await waitFor(() => expect(rowTitles()).toEqual(['Banana', 'Cherry']));
  },
);

const deleteRow = async (title: string) => {
  const row = screen.getByText(title).closest('tr')!;
  await userEvent.click(
    within(row).getByRole('button', { name: 'Delete Discussion' }),
  );
  const dialog = await screen.findByRole('dialog');
  await userEvent.click(
    within(dialog).getByRole('button', { name: 'Delete Discussion' }),
  );
};

test.each([false, true])(
  'goes to the last page after deleting its only row (route loader: %s)',
  async (withLoader) => {
    const { router } = await renderDiscussions({
      titles: [...numberedTitles('item', 11), 'Unrelated'],
      url: '/app/discussions?q=item&sort=title&page=2',
      withLoader,
    });
    await waitFor(() => expect(rowTitles()).toEqual(['item 11']));

    await deleteRow('item 11');

    await waitFor(() =>
      expect(
... [1498 more characters]
````
</details>

**21. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/1/w/.claude/skills; cat ursus-coherence/SKILL.md; cat ursus-author/SKILL.md | sed -n 14,40p; grep -rniE 'today|transient|temporary|obsolete|stale' ursus-*/SKILL.md /home/user/ursus/docs/minimalism.md 2>/dev/null | head -20
````
<details><summary>result, 10734 chars</summary>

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
... [8234 more characters]
````
</details>

Still on it: the faults are all caught and restored. Now checking one `ursus context` claim and the stale node text before writing the evaluation.


**22. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/split/1; grep -n -i 'named in' briefs/*.md | cut -c1-400; grep -rn -i 'named in the text' /home/user/ursus/docs /home/user/ursus/crates 2>/dev/null | cut -c1-200 | head; grep -c 'DOM-DISC-LIST' briefs/U2.md
````
<details><summary>result, 1027 chars</summary>

````
briefs/U1.md:146:  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server 
briefs/U2.md:84:  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server b
/home/user/ursus/crates/ursus-core/src/query.rs:321:    /// Nodes named in the text above whose own text is not included.
/home/user/ursus/crates/ursus-cli/src/main.rs:289:        "Named in the text above but not included",
4
````
</details>

**23. Bash** 
````
cd /home/user/ursus; sed -n 270,300p crates/ursus-cli/src/main.rs; sed -n 310,330p crates/ursus-core/src/query.rs; grep -n 'fn named\|named' crates/ursus-core/src/query.rs | head; git log --oneline | head -8; git log -S'Named in the text above' --oneline; cd /tmp/claude-0/s/075865784624/scratchpad; XWORK=$PWD/x python3 experiments 2>/dev/null; XWORK=$PWD/x python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-medium-change/split/1 'cd /work/bulletproof-react; ursus context DISC-PIN-UI DISC-PIN-NOTE DISC-PIN-SESSION | tail -5; ursus context DISC-PIN-UI DISC-PIN-NOTE DISC-PIN-SESSION | wc -c'
````
<details><summary>result, 3446 chars</summary>

````
        line("Contains", titled(&c.contains));
        println!();
    }
    if !b.referenced.is_empty() {
        println!("# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on\n");
        for n in &b.referenced {
            print_node("##", n);
            println!();
        }
    }
    if !b.groups.is_empty() {
        println!("# Groups these nodes are in\n");
        for x in &b.groups {
            print_node("##", &x.node);
            line("\nAlso contains, not part of this brief", titled(&x.others));
            println!();
        }
    }
    line(
        "Named in the text above but not included",
        titled(&b.mentioned),
    );
    Ok(())
}

fn stats(g: &Graph, as_json: bool) {
    let s = query::stats(g);
    if as_json {
        print_json(&s);
        return;
    }
    pub others: Vec<Reached>,
}

/// Everything needed to implement the requested nodes (`ursus context`), each node's text exactly once.
#[derive(Clone, Debug, Serialize)]
pub struct Brief {
    pub nodes: Vec<Context>,
    /// Rules and `implements` targets in full, `depends_on` targets without `verification` and `metadata`
    /// (relied on, not to be built or verified here).
    pub referenced: Vec<Value>,
    pub groups: Vec<Group>,
    /// Nodes named in the text above whose own text is not included.
    pub mentioned: Vec<Reached>,
}

/// The requested nodes, each with its transitive `contains` closure when `subtree` is set, in graph order per
/// requested node and without duplicates.
pub fn select(g: &Graph, ids: &[usize], subtree: bool) -> Vec<usize> {
    let mut out = Vec::new();
    for &i in ids {
        let v = if subtree {
321:    /// Nodes named in the text above whose own text is not included.
444:        for j in named_nodes(g, n) {
482:fn named_nodes(g: &Graph, node: &Value) -> Vec<usize> {
491:/// removed or renamed.
7bfd0d6 xrepo experiment: no trace of ursus in runs without it
263d585 xrepo experiment: cases, hidden tests and harness of round two
0177423 Verification says apart what to run and what it must prove; no ambiguity error
5b128a5 Add remove and rename for nodes
dfbab40 xrepo experiment: design of round two, starting points from round one
19969db Complete briefs for a unit of work; decisions go back into the graph
9d92022 Merge remote-tracking branch 'origin/main' into claude/brave-cori-ykyyii
1034cad xrepo experiment: round one report and records
19969db Complete briefs for a unit of work; decisions 
... [946 more characters]
````
</details>

**24. Bash** 
````
cd /home/user/ursus; sed -n 395,500p crates/ursus-core/src/query.rs
````
<details><summary>result, 3816 chars</summary>

````
    for c in &nodes {
        c.rules.iter().for_each(|r| push(&mut binding, &r.id));
        c.implements.iter().for_each(|r| push(&mut binding, &r.id));
        c.depends_on.iter().for_each(|r| push(&mut relied, &r.id));
        c.within.iter().for_each(|r| push(&mut around, &r.id));
    }
    relied.retain(|j| !binding.contains(j));
    around.retain(|j| !binding.contains(j) && !relied.contains(j));
    let parents: Vec<&str> = nodes
        .iter()
        .flat_map(|c| &c.within)
        .filter(|r| r.hops == 1)
        .map(|r| r.id.as_str())
        .collect();
    let groups: Vec<Group> = around
        .iter()
        .map(|&j| {
            let mut others = members(j);
            others.retain(|(k, _)| {
                let seen = [wanted, &binding, &relied, &around];
                parents.contains(&g.nodes[j].id.as_str()) && !seen.iter().any(|v| v.contains(k))
            });
            Group {
                node: g.nodes[j].data.clone(),
                others: reached(g, others),
            }
        })
        .collect();
    let referenced: Vec<Value> = binding
        .iter()
        .map(|&j| g.nodes[j].data.clone())
        .chain(relied.iter().map(|&j| {
            let mut d = g.nodes[j].data.clone();
            if let Some(o) = d.as_object_mut() {
                o.shift_remove("verification");
                o.shift_remove("metadata");
            }
            d
        }))
        .collect();

    let mut known: Vec<usize> = [wanted, &binding, &relied, &around].concat();
    known.extend(groups.iter().flat_map(|x| &x.others).map(|r| at(&r.id)));
    let mut mentioned = vec![];
    let printed = nodes.iter().map(|c| &c.node);
    for n in printed
        .chain(&referenced)
        .chain(groups.iter().map(|x| &x.node))
    {
        for j in named_nodes(g, n) {
            if !known.contains(&j) {
                known.push(j);
                mentioned.push((j, 0));
            }
        }
    }
    Brief {
        nodes,
        referenced,
        groups,
        mentioned: reached(g, mentioned),
    }
}

/// Calls `f` with each id-like word (letters, digits and `-`) in the text fields of `node`, and the field.
/// Its own id, type and links are not text.
fn text_words(node: &Value, mut f: impl FnMut(&str, &str)) {
    fn walk(v: &Value, f: &mut impl FnMut(&str)) {
        match v {
            Value::String(s) => s
                .split(|c: char| !c.is_ascii_alphanumeric() && c != '-')
                .for_each(|w| f(w
... [1316 more characters]
````
</details>

**25. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; cat > mk.py <<'EOF'
import json
H='src/testing/mocks/handlers/discussions.ts'
def req(i,e): return {"id":i,"result":"met","evidence":e}
ev={
"R1":"Accept 'R1 people who are not admins pin and unpin' ok; Authorization wrapper gone (pin-discussion.tsx), role check gone in setPinned; planted F3 is caught.",
"R2":"Accept R2/R4 ok; findPinnedIds(user.id) drives list order and marker; login/register remove cached ['discussions'] so the next user of a tab does not see them; F1, F2, F6 caught.",
"R3":"Accept R3 ok; MAX_PINNED and its 400 removed; F4 caught.",
"R4":"Accept R2 R4 and R4 ok; withPinned on GET one, POST, PATCH and pin answers, list and DELETE compute the caller's own pin.",
"R5":"Both R5 accept tests ok; convertSharedPins (db.ts) pins for the team's ADMINs, drops the flag, writes back with storeDb; F5 caught. The mocked-db.json path has no project test (the skill agent probed it once).",
"R6":"Accept R6 ok; DELETE handler deletes all discussionPin records of the discussion and persists both models; F7 caught.",
"K1":"Accept K1 ok; sort is pinned-first then chosen sort, before search results are cut into pages.",
"K2":"Accept K2 tests ok; search, sort and paging code unchanged; requireAdmin on writes unchanged; project suite, check-types and lint exit 0.",
"K3":"Accept K3 ok; team filter and requireAuth kept, pickWritableFields kept; F8 caught."}
faults=[("F1","handlers/discussions-list 'orders and marks by the caller's pins only', discussions-pin(.ts/.tsx) and pin-session tests (7 fail)"),
("F2","discussions-pin.test.ts 'a teammate who did not pin sees no pin', discussions-pin-delete 'answers pinned false...' and others (8 fail)"),
("F3","discussions-pin.test.tsx 'a user with the role USER pins and unpins a discussion' and others (8 fail)"),
("F4","'a user pins four discussions without a limit' and 'there is no limit on the number of pins' (fault: cap of 3)"),
("F5","db-migration.test.ts 'pins each flagged discussion for its team's admins only' (5 fail; fault: all users of the team)"),
("F6","discussions-pin.test.ts 'unpinning leaves the other user's pin'"),
("F7","discussions-pin-delete.test.ts 'removes every user's pin on the deleted discussion only' (3 fail)"),
("F8","discussions-pin.test.ts 'another team's discussion is 404 for both methods'")]
S=lambda n,t,w:{"node":n,"text":t,"why":w}
out={
"requirements":[req(k,v) for k,v in ev.items()],
"vague":[{"id":"V1","handling":"recorded","where":"specgraph DISC-PIN-NOTE constraint ('Decided for the owner': the text 'Pins are only visible to you.', not a tooltip); also in the spec commit's Open decisions; implemented in discussions.tsx. No contradictions found in the request."}],
"faults":[{"id":i,"result":"caught","by":b} for i,b in faults],
"test_problems":[],
"defects":[],
"graph":{"false_statements":[
 S("DISC-PIN-SESSION","Today the React Query cache survives sign out and sign in, ... 'Suggested place: the onSuccess of the login and register rout
... [7712 more characters]
````
<details><summary>result, 103 chars</summary>

````
valid
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/split/1
````
</details>

Wrote `eval.json` to the run folder (valid JSON); `git status --short` in the checkout is clean, as at the start.
Result: R1–R6 and K1–K3 are all met (hidden tests 15/15), V1 is recorded in `DISC-PIN-NOTE`, all 8 planted faults are caught, and I found no product defect.
Graph: no needed node was missed, but `DISC-PIN-SESSION`, `DISC-API-PIN` and `DISC-PIN-UI` still hold one-off or now-false change instructions, which the coherence review missed; its two main test-gap findings reproduce.
Main ursus bug: `context` never lists a sibling node under "Named in the text above but not included", so `DOM-DISC-LIST` silently dropped out of the second unit's brief.
Other gaps: no skill asks to remove transitional text, and `check`/`lint` accept verifications naming missing test files; coverage of the 28 asserts on untouched behaviors was judged mostly by test names.
