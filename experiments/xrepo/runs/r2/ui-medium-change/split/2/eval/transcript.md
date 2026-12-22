# 2 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-medium-change; cat request.md requirements.json; ls accept; D=$XWORK/runs/r2/ui-medium-change/split/2; ls -R $D | head -60; cat $D/checks.json | head -150
````
<details><summary>result, 7797 chars</summary>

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
... [5297 more characters]
````
</details>

**2. Bash** 
````
W=$XWORK/ws/r2/ui-medium-change/split/2/w; cd $W; git status --short; git log --stat --format='--- %h %s%n%b' | head -150
````
<details><summary>result, 8983 chars</summary>

````
--- af725b0 feat: make discussion pins personal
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
 apps/react-vite/src/testing/mocks/db.ts            |  47 +++++-
 .../__tests__/discussions-delete-pins.test.ts      |  82 ++++++++++
 .../handlers/__tests__/discussions-list.test.ts    |  41 ++++-
 .../handlers/__tests__/discussions-pin.test.ts     | 178 ++++++++++++---------
 .../handlers/__tests__/discussions-write.test.ts   |  50 +++---
 .../src/testing/mocks/handlers/discussions.ts      | 116 ++++++++------
 apps/react-vite/src/testing/test-utils.tsx         |   3 +
 specgraph/nodes/behaviors/DISC-PIN-DELETE.json     |   8 +-
 specgraph/nodes/behaviors/DISC-PIN-MIGRATE.json    |   2 +-
 specgraph/nodes/behaviors/DISC-PIN-SESSION.json    |  10 +-
 specgraph/nodes/behaviors/DISC-PIN-UI.json         |   7 +-
 21 files changed, 843 insertions(+), 244 deletions(-)
--- 7d41bab spec: make discussion pins personal
Every signed-in user pins for themselves, without a limit; pins are stored
per user, old shared pins move to the team's admins, an
... [6483 more characters]
````
</details>

**3. Bash** 
````
W=$XWORK/ws/r2/ui-medium-change/split/2/w; cd $W/apps/react-vite; git diff a7dc974 HEAD -- src ':!*__tests__*'
````
<details><summary>result, 15531 chars</summary>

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
... [13031 more characters]
````
</details>

**4. Bash** 
````
W=$XWORK/ws/r2/ui-medium-change/split/2/w; cd $W/specgraph; cat graph.json; for f in nodes/*/*.json; do echo "=== $f"; cat $f; echo; done
````
<details><summary>result, 2366 chars</summary>

````
<persisted-output>
Output too large (38.1KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-medium-change-split-2/9854f940-0f03-4d93-a663-9152b80f4916/tool-results/bic2z4r8g.txt

Preview (first 2KB):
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
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/split/2
````
</details>

**5. Bash** 
````
D=$XWORK/runs/r2/ui-medium-change/split/2; cat $D/skill/result.json | head -c 9000; echo; ls $D/skill $D/done; cat $D/author/worklog.md $D/build-U1/worklog.md; cat $D/units.json
````
<details><summary>result, 5784 chars</summary>

````
{
 "outcome": "success",
 "is_error": false,
 "turns": 19,
 "tool_calls": 18,
 "minutes": 6.3,
 "cost_usd": 0.63,
 "final": "Checks are done and the source is restored. Writing up the report.\n\n## Verdict: `incoherent`, because of test gaps only\n\nI found no place where the code contradicts the graph. The verdict comes from the skill's rule that a stated property which can break unnoticed is enough. In each case below I broke the property on purpose and the node's tests still passed.\n\n| Node | Kind | File:line | Evidence (change made → result) |\n|---|---|---|---|\n| `DOM-DISC-PIN`, `API-DISC-LIST` (\"no answer reveals who else pinned\") | `weak-verification` | `apps/react-vite/src/testing/mocks/handlers/discussions.ts:153`, `:214` | Added `pinnedBy: [user ids]` to the list answers, and separately to the single-discussion answer → pin, list and write tests all passed. |\n| `DISC-PIN-NOTE` (\"above the list\") | `weak-verification` | `apps/react-vite/src/app/routes/app/discussions/discussions.tsx:42` | Moved the sentence below the list → `discussions-pin-note.test.tsx` passed. |\n| `DISC-PIN-NOTE` (\"plain visible text\") | `weak-verification` | same line | Added `hidden` to the paragraph → the same test file passed. |\n| `API-DISC-PIN` (\"without expanded author\") | `weak-verification` | `discussions.ts:115` | Added `author` to the PUT/DELETE pin answer → `discussions-pin.test.ts` passed. |\n| `DISC-PIN-SESSION` (\"discussion answers\" are fetched for the new user) | `weak-verification` (low impact) | `apps/react-vite/src/app/routes/auth/login.tsx:20`, `register.tsx:29` | Kept single-discussion answers cached and removed only the lists → session tests passed. I found nothing on screen that shows `pinned` from those cached answers. |\n\n**Suggested test additions**\n- **Who pinned:** assert the exact set of keys on list and single-discussion answers.\n- **Note:** assert `toBeVisible()` and that it comes before the table. `toBeVisible()` would catch `hidden`, but not hiding by a Tailwind class.\n- **Pin answer:** assert it has no `author`.\n- **Session:** open a discussion as the first user, then check that it is fetched again for the second.\n\n## What held up\n- **Project checks:** all 93 tests, `yarn check-types`, `yarn lint`, `ursus check --strict`, `ursus sync` and `ursus lint` pass.\n- **Other mutations:** the tests caught every other one I tried. These covered pin ownership, team scoping, duplicates, saving to storage, ignoring `pinned` on create
... [3284 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-medium-change-split-2/9854f940-0f03-4d93-a663-9152b80f4916/tool-results/bic2z4r8g.txt",
 "offset": 80
}
````
<details><summary>result, 39754 chars</summary>

````
80	      "id": "DISC-PIN-UI",
81	      "path": "nodes/behaviors/DISC-PIN-UI.json",
82	      "expectedType": "behavior"
83	    },
84	    {
85	      "id": "DISC-FRESH",
86	      "path": "nodes/behaviors/DISC-FRESH.json",
87	      "expectedType": "behavior"
88	    },
89	    {
90	      "id": "DEC-DISC-PIN-STORE",
91	      "path": "nodes/decisions/DEC-DISC-PIN-STORE.json",
92	      "expectedType": "decision"
93	    },
94	    {
95	      "id": "DISC-PIN-DELETE",
96	      "path": "nodes/behaviors/DISC-PIN-DELETE.json",
97	      "expectedType": "behavior"
98	    },
99	    {
100	      "id": "DISC-PIN-MIGRATE",
101	      "path": "nodes/behaviors/DISC-PIN-MIGRATE.json",
102	      "expectedType": "behavior"
103	    },
104	    {
105	      "id": "DISC-PIN-NOTE",
106	      "path": "nodes/behaviors/DISC-PIN-NOTE.json",
107	      "expectedType": "behavior"
108	    },
109	    {
110	      "id": "DISC-PIN-SESSION",
111	      "path": "nodes/behaviors/DISC-PIN-SESSION.json",
112	      "expectedType": "behavior"
113	    }
114	  ]
115	}
116	=== nodes/api_contracts/API-DISC-LIST.json
117	{
118	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
119	  "id": "API-DISC-LIST",
120	  "type": "api_contract",
121	  "title": "GET /discussions with search, sort and page",
122	  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields: true exactly when the user asking has a pin on it. The same holds for GET /discussions/:id. The `Discussion` type in src/types/api.ts keeps `pinned`; where it is stored is DEC-DISC-PIN-STORE. Nothing else about the answer changes: no list of pins or of pinning users is added.",
123	  "verification": [
124	    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
125	  ],
126	  "links": {
127	    "constrains": [
128	      "DISC-API-LIST",
129	      "DISC-SEARCH",
130	      "DISC-EMPTY",
131	      "DISC-SORT",
132	      "DISC-LINKS",
133	      "DISC-FRESH",
134	      "DISC-PIN-UI",
135	      "DISC-API-PIN",
136	      "DISC-API-WRITE"
137	    ],
138	    "implements": [
139	    
... [37254 more characters]
````
</details>

**7. Bash** 
````
D=$XWORK/runs/r2/ui-medium-change/split/2; cat $D/briefs/U1.md; cat $D/author/ursus-calls.jsonl | head -50 | cut -c1-300; echo; cat $D/build-U1/ursus-calls.jsonl $D/skill/ursus-calls.jsonl | cut -c1-200; cat $D/skill/worklog.md
````
<details><summary>result, 2228 chars</summary>

````
<persisted-output>
Output too large (33.7KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-medium-change-split-2/9854f940-0f03-4d93-a663-9152b80f4916/tool-results/bpf0sf937.txt

Preview (first 2KB):
# DISC-API-PIN [behavior]: Pin API sets and removes the caller's own pin

{
  "expectation": "When a signed-in user calls PUT or DELETE /discussions/:id/pin, the mocked API changes only that user's pin on that discussion, or refuses exactly as API-DISC-PIN says.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts",
      "asserts": [
        "for a USER and for an ADMIN: PUT answers 200 with pinned:true and GET /discussions/:id and the list then say pinned:true; DELETE answers pinned:false and they say false",
        "after A pins, a teammate B (and an admin who is not A) gets pinned:false from GET one and list, and B's list order is unchanged",
        "B pinning and unpinning the same discussion leaves A's pin in place",
        "one user can pin 5 or more discussions, all reported pinned",
        "PUT twice leaves one stored pin and one DELETE then removes it; DELETE without a pin is 200 and pinned:false",
        "another team's discussion and an unknown id are 404 for both methods and no pin is stored or removed",
        "signed out is 401 for both methods and nothing changes",
        "with process.env.NODE_ENV stubbed to development (persistDb does nothing under test), a PUT and a DELETE are reflected in the `discussionPin` array stored in localStorage `msw-db`"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], API-DISC-PIN [direct], DEC-DISC-PIN-STORE [direct]
Implements: API-DISC-PIN, DOM-DISC-PIN
Depends on: DISC-API-LIST
Within: DISC

# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

{
  "expectation": "When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.",
  "verification": [
    {
...
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-medium-change-split-2/9854f940-0f03-4d93-a663-9152b80f4916/tool-results/bpf0sf937.txt",
 "offset": 20
}
````
<details><summary>result, 34416 chars</summary>

````
20	}
21	
22	Rules: POL-DISC-CODE [inherited], DOM-DISC-PIN [direct], API-DISC-LIST [direct], API-DISC-PIN [direct], DEC-DISC-PIN-STORE [direct]
23	Implements: API-DISC-PIN, DOM-DISC-PIN
24	Depends on: DISC-API-LIST
25	Within: DISC
26	
27	# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
28	
29	{
30	  "expectation": "When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.",
31	  "verification": [
32	    {
33	      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts",
34	      "asserts": [
35	        "call the mocked API with more than 10 discussions and assert: a term in mixed case matches the middle of a title and a match that would sit on page 2 unfiltered is returned on page 1",
36	        "a term like `.*` matches only literally",
37	        "a term found only in a body does not match",
38	        "surrounding spaces in q are ignored",
39	        "newest (no sort, and an unknown sort), oldest and title (with mixed-case titles) orders",
40	        "a discussion the caller pinned that is last in the sort comes first on page 1 with pinned:true and is absent when it does not match",
41	        "total and totalPages count matches",
42	        "another team's discussions never appear",
43	        "equal titles are ordered newest first",
44	        "two discussions the caller pinned follow the chosen sort among themselves",
45	        "a page past the end returns empty data with the true meta",
46	        "a teammate asking for the same data gets the unpinned order (that discussion stays last, on page 2 with more than 10), every pinned:false, and the same total and totalPages"
47	      ]
48	    }
49	  ]
50	}
51	
52	Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct], DOM-DISC-PIN [direct], API-DISC-LIST [direct], DEC-DISC-PIN-STORE [direct]
53	Implements: API-DISC-LIST, DOM-DISC-LIST
54	Within: DISC
55	
56	# DISC-API-WRITE [behavior]: Create and edit requests cannot set pins
57	
58	{
59	  "expectation": "When a client sends `pinned` in POST /discussions or PATCH /discussions/:id, it is ignored: no pin of any user is added or removed, and the answer's `pinned` is the caller's own current pin.",
60	  "verification": [
61	    {
62	      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/
... [31916 more characters]
````
</details>

**9. Bash** 
````
D=$XWORK/runs/r2/ui-medium-change/split/2; for r in author build-U1 skill; do echo "== $r"; head -c 1500 $D/$r/prompt.md; echo; cat $D/$r/ursus-calls.jsonl | python3 -I -c 'import sys,json
for l in sys.stdin:
    d=json.loads(l); print(json.dumps({k:(str(v)[:150]) for k,v in d.items() if k not in("ts",)}))' ; done
````
<details><summary>result, 16352 chars</summary>

````
== author
You are the spec author for the project in the current directory. The product owner wrote the request below. Change the existing spec graph so that it describes the state after the request. You write no product code and no tests; other developers implement what you specify.

How this project works with ursus:
- The graph lives in `specgraph/` at the repository root. The `ursus` CLI is on your PATH. Skills: `.claude/skills/ursus-author/SKILL.md` and `.claude/skills/ursus-review/SKILL.md` (read them first). Their docs are in /opt/ursus/docs.
- The developers do not talk to you or to the product owner. Each gets a brief that ursus generates, the output of `ursus context ID...` for the nodes of one unit, nothing else from you. The graph has to carry everything they need.
- Nobody can answer questions. Where the request leaves something open or contradicts itself, decide, and record the decision in the graph so that it is visible as one.

When the graph is ready, write `/work/handoff/units.json`: `{"units": [{"id": "U1", "title": "...", "nodes": ["ID", ...]}, ...]}`. Use one or two units. The units are implemented one after the other by different developers in the same working tree. `nodes` holds behaviors, features and foundations only: the rules, decisions, domains and contracts that a unit needs reach it through the links of the graph.

Commit the graph (only the graph) as one commit. Work only inside this directory, apart from the docs and the handoff file.

Keep a short work 
{"argv": "['stats']", "exit": "0", "ms": "2", "stdout_bytes": "193", "stdout_head": "nodes 17  edges 59  dangling 0\nnode types:\n  api_contract 2\n  behavior 10\n  decision 1\n  domain 2\n  feature 1\n  policy 1\nedge types:\n  constrains 29\n ", "stderr": ""}
{"argv": "['new', 'decision', 'DEC-DISC-PIN-STORE', '--parent', 'DISC', '--title', 'Pins are stored per user in their own collection', '--category', 'architectu", "exit": "0", "ms": "3", "stdout_bytes": "48", "stdout_head": "created nodes/decisions/DEC-DISC-PIN-STORE.json\n", "stderr": ""}
{"argv": "['new', 'behavior', 'DISC-PIN-DELETE', '--parent', 'DISC', '--title', 'Deleting a discussion deletes its pins', '--expectation', \"When a discussion is", "exit": "0", "ms": "4", "stdout_bytes": "45", "stdout_head": "created nodes/behaviors/DISC-PIN-DELETE.json\n", "stderr": ""}
{"argv": "['new', 'behavior', 'DISC-PIN-MIGRATE', '--parent', 'DISC', '--title', \"Old shared pins become pins of the team's admins\", '--expectati
... [13852 more characters]
````
</details>

**10. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/2/w/apps/react-vite; cat src/testing/mocks/db.ts mock-server.ts; grep -rn "discussion\.\(delete\|create\)\|pinned" src --include=*.ts* | grep -v __tests__; cat src/features/discussions/api/get-discussion.ts | sed -n 1,30p; cat src/testing/mocks/index.ts
````
<details><summary>result, 8846 chars</summary>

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

export const initializeDb = async () => {
  const database = await loadDb();
  Object.entries(db).forEach(([key, model]) => {
    const dataEntres = database[key];
    if (dataEntres) {
      dataEntres?.forEach((entry: Record<string, any>) => {
        model.c
... [6346 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/2/w/apps/react-vite; cat src/testing/mocks/__tests__/discussion-pins-migration.test.ts; cat src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx; cat src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx; cat src/testing/mocks/handlers/__tests__/discussions-pin.test.ts; cat /home/user/ursus/experiments/xrepo/cases/ui-medium-change/accept/accept.test.tsx
````
<details><summary>result, 29046 chars</summary>

````
import { env } from '@/config/env';
import { db, initializeDb } from '@/testing/mocks/db';
import { hash } from '@/testing/mocks/utils';
import { loginAsUser } from '@/testing/test-utils';

afterEach(() => {
  vi.unstubAllEnvs();
});

// the in-memory db is shared by all tests of the file
let run = 0;

beforeEach(() => {
  run++;
});

// data as the version with one shared `pinned` flag saved it
const oldData = ({ pinnedInTeam1 = 1 } = {}) => {
  const id = (name: string) => `${name}-${run}`;
  const user = (name: string, role: string, team: string) => ({
    id: id(name),
    email: `${id(name)}@example.com`,
    password: hash('password'),
    teamId: id(team),
    role,
    createdAt: 1,
  });
  const discussion = (name: string, team: string, pinned: boolean) => ({
    id: id(name),
    title: name,
    body: 'Text',
    authorId: id('admin-a'),
    teamId: id(team),
    createdAt: 1,
    pinned,
  });

  return {
    user: [
      user('admin-a', 'ADMIN', 'team1'),
      user('admin-b', 'ADMIN', 'team1'),
      user('member', 'USER', 'team1'),
      user('other-admin', 'ADMIN', 'team2'),
    ],
    team: [{ id: id('team1'), name: 'One', description: '', createdAt: 1 }],
    discussion: [
      ...Array.from({ length: pinnedInTeam1 }, (_, i) =>
        discussion(`pinned-${i}`, 'team1', true),
      ),
      discussion('plain', 'team1', false),
      discussion('plain-2', 'team2', false),
    ],
  };
};

const withoutFlags = (data: ReturnType<typeof oldData>) => ({
  ...data,
  discussion: data.discussion.map((entry) => {
    const copy: Partial<typeof entry> = { ...entry };
    delete copy.pinned;
    return copy;
  }),
});

const save = (data: object) =>
  window.localStorage.setItem('msw-db', JSON.stringify(data));

const stored = () => JSON.parse(window.localStorage.getItem('msw-db')!);

type Pin = { userId: string; discussionId: string };

// the pins of this test as `user > discussion`
const pairs = (pins: Pin[]) =>
  pins
    .filter((pin) => pin.userId.endsWith(`-${run}`))
    .map((pin) => `${pin.userId} > ${pin.discussionId}`)
    .sort();

const expectedPairs = (count: number) =>
  ['admin-a', 'admin-b']
    .flatMap((admin) =>
      Array.from(
        { length: count },
        (_, i) => `${admin}-${run} > pinned-${i}-${run}`,
      ),
    )
    .sort();

// a reload of the page: a new in-memory db reading the same storage
const reload = async () => {
  vi.resetModules();
  const fresh = await import('@/testing/mocks/db');
  await fresh.ini
... [26546 more characters]
````
</details>

I'm partway through the evaluation: I've read the code, graph, briefs and logs. Next I'll plant the faults and run the tests.


**12. Bash** 
````
cd /home/user/ursus/experiments/xrepo; sed -n '/def.*in\b/,+40p' run2.py | head -60; grep -n "'in'\|\"in\"\|bwrap\|def inside\|def sandbox" run2.py | head; XWORK=$XWORK python3 run2.py r2 in ui-medium-change/split/2 'pwd; ls; ls /work; cd /work/*/ && git status --short; which ursus'
````
<details><summary>result, 3149 chars</summary>

````
    def types(s): return {p.stem: json.loads(p.read_text())["type"] for p in (s.ws / "w/specgraph/nodes").rglob("*.json")}

    def units(s, f):
        """Units with rule nodes taken out: those must arrive through links."""
        ty, us = s.types(), json.loads(f.read_text())["units"]; note = []
        for u in us:
            bad = [n for n in u["nodes"] if ty.get(n) in RULES or n not in ty]
            if bad: note.append({"unit": u["id"], "dropped": bad})
            u["nodes"] = [n for n in u["nodes"] if n not in bad]
        (s.run / "units.json").write_text(json.dumps({"units": us, "dropped": note}, indent=1))
        return [u for u in us if u["nodes"]]

    def work(s):
        if (s.run / "done").exists(): return
        author = lambda **k: s.agent("author", "w", s.text("author.md", **k), True, 10)
        if s.way in ("one", "none"):
            s.start(graph=s.ursus); s.agent("build", "w", s.text(f"{s.way}.md"), s.ursus, 20)
        elif s.way == "split":
            s.start(); author(TASK="Change the existing spec graph so that it describes the state after the request.", UNITS="Use one or two units.")
            s.impl(s.units(s.run / "author/units.json"))
        elif s.way == "graph":  # track B: the graph of the whole product, shared by `all` and `some`
            s.start(); author(TASK="Turn it into a spec graph with ursus for the whole product. There is no code yet.", UNITS="Use as many units as make sense, at most five.")
        else:
            g = Flow(s.rnd, f"{s.n.split('/')[0]}/graph/{s.rep}")
            s.start(source=g.ws / "w")
            if s.way == "all": s.impl(s.units(g.run / "author/units.json"))
            else:
                ids = SOME[f"{s.n.split('/')[0]}/{s.rep}"]
                s.agent("build", "w", s.text("impl.md", TASK=f"Build only these features for now: {', '.join(ids)}. The rest of the product comes later.", EARLIER=" There is no code yet.", UNIT=", ".join(ids), BRIEF=s.brief([*ids, "--subtree"], "some.md")), True, 20)
        sh(f"git log --stat --format='== %h %s%n%b' > {s.run}/log.txt; git diff $(git rev-list --max-parents=0 HEAD) HEAD -- . ':!*lock*' > {s.run}/change.patch; git status --short > {s.run}/dirty.txt", s.ws / "w", os.environ)
        if s.ursus:
            shutil.copytree(s.ws / "w/specgraph", s.run / "graph", dirs_exist_ok=True)
        s.slim("w"); (s.run / "done").write_text("")

    def impl(s, us):
        for k, u in enumerate(us):
            if (s.run / f"build-{u['id']}/resu
... [649 more characters]
````
</details>

**13. Bash** 
````
cd /home/user/ursus/experiments/xrepo; cat > /tmp/claude-0/s/075865784624/scratchpad/mut.sh <<'EOF'
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'PY'
import subprocess,pathlib,re
H='src/testing/mocks/handlers/discussions.ts';D='src/testing/mocks/db.ts';P='src/features/discussions/components/pin-discussion.tsx'
any_="db.discussionPin.count({where:{discussionId:{equals:%s}}})>0"
F={
'F1':[(H,"Number(b.pinned) - Number(a.pinned)","Number("+any_%"b.id"+") - Number("+any_%"a.id"+")")],
'F2':[(H,"pinned: pinnedIds.has(discussion.id),","pinned: pinnedIds.has(discussion.id), anyPinned: "+any_%"discussion.id"+","),
      (H,"const total = matches.length;","const total = matches.length;\n      const shown = () => 0;"),
      (H,"pinned: isPinnedBy(user.id, discussion.id),","pinned: "+any_%"discussion.id"+",")],
'F3':[(P,"import { useNotifications }","import { Authorization, ROLES } from '@/lib/authorization';\nimport { useNotifications }"),(P,"    <Button\n","    <Authorization allowedRoles={[ROLES.ADMIN]}><Button\n"),(P,"    </Button>\n","    </Button></Authorization>\n")],
'F4':[(H,"} else if (!isPinnedBy(user.id, discussionId)) {","} else if (!isPinnedBy(user.id, discussionId)) {\n      if (db.discussionPin.count({where:{userId:{equals:user.id}}})>=3) return HttpResponse.json({message:'You can pin at most 3 discussions'},{status:400});")],
'F5':[(D,"user.role === 'ADMIN' && ","")],
'F6':[(H,"deleteMany({ where: pinsOf(user.id, discussionId) })","deleteMany({ where: { discussionId: { equals: discussionId } } })")],
'F7':[(H,"        db.discussionPin.deleteMany({\n          where: { discussionId: { equals: result.id } },\n        });\n","")],
'F8':[(H,"        teamId: {\n          equals: user.teamId,\n        },\n      },\n    });\n    if (!discussion)","      },\n    });\n    if (!discussion)")],
}
import sys
for k in sys.argv[1:]:
    orig={}
    try:
        for f,a,b in F[k]:
            p=pathlib.Path(f);s=p.read_text();orig.setdefault(f,s)
            assert a in s,(k,a)
            p.write_text(s.replace(a,b,1))
        if k=='F2':
            p=pathlib.Path(H);s=p.read_text()
            s,n=re.subn(r"data: matches\.slice\(([^)]*\)?[^\n]*?)\),\n",lambda m:"data: matches.slice("+m[1]+").map((d:any)=>({...d,pinned:d.anyPinned,anyPinned:undefined})),\n",s)
            if n!=1:
                i=s.index('const total = matches.length;');print(k,'NOSUB',s[i:i+600]);continue
            p.write_text(s)
        r=subprocess.run("yarn vitest run 2>&1",shell=True,capture_output=True,text=True).stdout
        r=re.sub(r'\x1b\[[0-9;]*m','',r)
        fails=sorted(set(l.strip() for l in r.splitlines() if re.match(r'\s*(FAIL|×)',l)))
        summ=[l for l in r.splitlines() if re.match(r'\s*(Tests|Test Files)\s',l)]
        print(k,summ,fails[:6],flush=True)
    finally:
        for f,s in orig.items(): pathlib.Path(f).write_text(s)
PY
python3 -I /tmp/mut.py "$@"
git status --short
EOF
export XWORK=$XWORK
tim
... [152 more characters]
````
<details><summary>result, 4817 chars</summary>

````
F1 [' Test Files  3 failed | 23 passed (26)', '      Tests  5 failed | 88 passed (93)'] ["FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > the next user never sees the previous user's pins (loader: false)", "FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > the next user never sees the previous user's pins (loader: true)", 'FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > a teammate gets the unpinned order with the same totals', 'FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin changes nothing for a teammate who is ADMIN, nor can they remove it', 'FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin changes nothing for a teammate who is USER, nor can they remove it', '× a pin changes nothing for a teammate who is ADMIN, nor can they remove it 613ms']
F2 NOSUB const total = matches.length;
      const shown = () => 0;

      const totalPages = Math.ceil(total / PAGE_SIZE);

      const result = matches
        .slice(PAGE_SIZE * (page - 1), PAGE_SIZE * page)
        .map(({ authorId, ...discussion }) => ({
          ...discussion,
          author: findAuthor(authorId),
        }));
      return HttpResponse.json({
        data: result,
        meta: {
          page,
          total,
          totalPages,
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { 
F3 [' Test Files  2 failed | 24 passed (26)', '      Tests  4 failed | 89 passed (93)'] ['FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a USER pins and unpins a discussion', 'FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a refused pin shows the API message once', 'FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a user pins more than 3 discussions', "FAIL  src/app/routes/app/discussions/__tests__/discussions.test.tsx > a USER's row offers View and Pin only", '× a USER pins and unpins a discussion 719ms', "× a USER's row offers View and Pin only 1468ms"]
F4 [' Test Files  2 failed | 24 passed (26)', '      Tests  2 failed | 91 passed (93)'] ['FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a user pins more than 3 discussions', 'FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > there is no limit on pinned discussions', '× a user pins more than 3 discussions 2
... [2317 more characters]
````
</details>

**14. Bash** 
````
cd /home/user/ursus/experiments/xrepo; export XWORK=$XWORK; S=$(python3 - <<'EOF'
s=open('/tmp/claude-0/s/075865784624/scratchpad/mut.sh').read()
a=s.index("'F2':[");b=s.index("'F3':[")
s=s[:a]+"""'F2':[(H,"author: findAuthor(authorId),\\n        }));","author: findAuthor(authorId),\\n          pinned: "+any_%"discussion.id"+",\\n        }));"),
      (H,"pinned: isPinnedBy(user.id, discussion.id),","pinned: "+any_%"discussion.id"+",")],
"""+s[b:]
a=s.index("        if k=='F2':");b=s.index('        r=subprocess.run')
s=s[:a]+s[b:]
print(s.replace('"$@"','F2'))
EOF
); timeout 300 python3 run2.py r2 in ui-medium-change/split/2 "$S"
````
<details><summary>result, 1014 chars</summary>

````
F2 [' Test Files  4 failed | 22 passed (26)', '      Tests  6 failed | 87 passed (93)'] ["FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > the next user never sees the previous user's pins (loader: false)", "FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > the next user never sees the previous user's pins (loader: true)", "FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a teammate's pin is not shown", 'FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > a teammate gets the unpinned order with the same totals', 'FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin changes nothing for a teammate who is ADMIN, nor can they remove it', 'FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin changes nothing for a teammate who is USER, nor can they remove it']
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/split/2
````
</details>

**15. Bash** 
````
cd /home/user/ursus/experiments/xrepo; export XWORK=$XWORK; python3 run2.py r2 in ui-medium-change/split/2 'cd /work/bulletproof-react; for n in DOM-DISC-PIN DISC POL-DISC-CODE DISC-PIN-NOTE; do echo "== affected $n"; ursus affected $n; done; for n in DISC-PIN-DELETE DISC-PIN-NOTE DISC-PIN-SESSION DISC-PIN-MIGRATE; do echo "== context $n"; ursus context $n | grep -nE "^Rules|^Implements|^Depends|^## "; done; ursus --help; ursus affected --help; ursus context --help; ursus sync --help; grep -rn "implements" /opt/ursus/docs/*.md | head -30; ls /opt/ursus/docs'
````
<details><summary>result, 13924 chars</summary>

````
== affected DOM-DISC-PIN
constrained	API-DISC-LIST	0	GET /discussions with search, sort and page
constrained	API-DISC-PIN	0	Pin and unpin endpoints act for the user asking
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-API-PIN	0	Pin API sets and removes the caller's own pin
constrained	DISC-API-WRITE	0	Create and edit requests cannot set pins
constrained	DISC-PIN-UI	0	Everyone pins and unpins for themselves from the list
implementers	API-DISC-PIN	1	Pin and unpin endpoints act for the user asking
implementers	DISC-API-PIN	1	Pin API sets and removes the caller's own pin
implementers	DISC-API-WRITE	1	Create and edit requests cannot set pins
implementers	DISC-PIN-DELETE	1	Deleting a discussion deletes its pins
implementers	DISC-PIN-MIGRATE	1	Old shared pins become pins of the team's admins
implementers	DISC-PIN-NOTE	1	The discussions page says that pins are personal
implementers	DISC-PIN-SESSION	1	Another user signing in never sees the previous user's pins
== affected DISC
== affected POL-DISC-CODE
constrained	DISC	0	Find and pin discussions
constrained	DOM-DISC-LIST	0	Discussion list: matching, ordering and paging
constrained	DOM-DISC-PIN	0	Pins are personal
constrained	API-DISC-LIST	0	GET /discussions with search, sort and page
constrained	API-DISC-PIN	0	Pin and unpin endpoints act for the user asking
constrained	DEC-DISC-URL	0	The address holds the list state
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-API-PIN	0	Pin API sets and removes the caller's own pin
constrained	DISC-API-WRITE	0	Create and edit requests cannot set pins
constrained	DISC-SEARCH	0	Search box filters the list after typing pauses
constrained	DISC-EMPTY	0	A search with no matches offers to clear it
constrained	DISC-SORT	0	Sort select orders the list
constrained	DISC-LINKS	0	A shared address opens the same view and paging keeps it
constrained	DISC-LINK-LOGIN	0	A shared link survives signing in
constrained	DISC-PIN-UI	0	Everyone pins and unpins for themselves from the list
constrained	DISC-FRESH	0	The list is current after create, edit and delete
constrained	DEC-DISC-PIN-STORE	0	Pins are stored per user in their own collection
constrained	DISC-PIN-DELETE	0	Deleting a discussion deletes its pins
constrained	DISC-PIN-MIGRATE	0	Old shared pins become pins of the team's admins
constrained	DISC-PIN-NOTE	0	The discussions page says that pins are personal
constrained	DISC-PIN-SESSION	0
... [11424 more characters]
````
</details>

**16. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/2/w/apps/react-vite; cat src/testing/mocks/handlers/__tests__/discussions-delete-pins.test.ts src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx; git diff a7dc974 HEAD -- src/testing/mocks/handlers/__tests__/discussions-list.test.ts src/testing/mocks/handlers/__tests__/discussions-write.test.ts src/app/routes/app/discussions/__tests__/discussions.test.tsx
````
<details><summary>result, 10218 chars</summary>

````
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
  pinFor,
} from '@/testing/test-utils';

afterEach(() => {
  vi.unstubAllEnvs();
});

const setup = async () => {
  const admin = await createUser({ role: 'ADMIN' });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  await loginAsUser(admin);

  const add = () =>
    createDiscussion({
      teamId: admin.teamId,
      authorId: admin.id,
      createdAt: 1,
    });
  const x = await add();
  const y = await add();
  pinFor(admin.id, x.id);
  pinFor(member.id, x.id);
  pinFor(member.id, y.id);

  return { admin, member, x, y };
};

const remove = async (id: string) => {
  const res = await fetch(`${env.API_URL}/discussions/${id}`, {
    method: 'DELETE',
  });
  return { status: res.status, body: await res.json() };
};

const pinsOn = (discussionId: string) =>
  db.discussionPin.findMany({
    where: { discussionId: { equals: discussionId } },
  });

test("deleting a discussion deletes every user's pin on it only", async () => {
  const { member, x, y } = await setup();

  expect(await remove(x.id)).toMatchObject({
    status: 200,
    body: { id: x.id, pinned: true },
  });

  expect(pinsOn(x.id)).toHaveLength(0);
  expect(pinsOn(y.id)).toMatchObject([{ userId: member.id }]);
});

test('a refused delete keeps the pins', async () => {
  const { member, x } = await setup();
  await loginAsUser(member);

  expect((await remove(x.id)).status).not.toBe(200);

  expect(pinsOn(x.id)).toHaveLength(2);
});

test('the removal of the pins is persisted', async () => {
  vi.stubEnv('NODE_ENV', 'development');
  const { x, y } = await setup();
  window.localStorage.setItem(
    'msw-db',
    JSON.stringify({ discussionPin: db.discussionPin.getAll() }),
  );

  await remove(x.id);

  const stored: { discussionId: string }[] = JSON.parse(
    window.localStorage.getItem('msw-db')!,
  ).discussionPin;
  expect(stored.filter((pin) => pin.discussionId === x.id)).toEqual([]);
  expect(stored.filter((pin) => pin.discussionId === y.id)).toHaveLength(1);
});
import { screen, waitFor } from '@/testing/test-utils';

import { renderDiscussions, rowTitles } from './discussions-page';

const NOTE = 'Your pins are personal: only you see them.';

// every element showing the note, and where it sits
const notes = () =>
  screen.getAllByText(NOTE).map((note) => ({
    tag: note.tagName,
    inTableOrLabel: !!note.closest('tabl
... [7718 more characters]
````
</details>

**17. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/2/w/apps/react-vite/src; cat features/discussions/api/update-discussion.ts features/discussions/api/pin-discussion.ts; grep -n "page\|search" components/ui/table/pagination.tsx | head; grep -n "redirectTo" lib/auth.tsx lib/api-client.ts; cat components/layouts/auth-layout.tsx | sed -n 1,45p
````
<details><summary>result, 4495 chars</summary>

````
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const updateDiscussionInputSchema = z.object({
  title: z.string().min(1, 'Required'),
  body: z.string().min(1, 'Required'),
});

export type UpdateDiscussionInput = z.infer<typeof updateDiscussionInputSchema>;

export const updateDiscussion = ({
  data,
  discussionId,
}: {
  data: UpdateDiscussionInput;
  discussionId: string;
}): Promise<Discussion> => {
  return api.patch(`/discussions/${discussionId}`, data);
};

type UseUpdateDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof updateDiscussion>;
};

export const useUpdateDiscussion = ({
  mutationConfig,
}: UseUpdateDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (data, ...args) => {
      // every list, and with the same prefix the discussion itself
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(data, ...args);
    },
    ...restConfig,
    mutationFn: updateDiscussion,
  });
};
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
59:    aria-current={isActive ? 'page' : undefined}
79:    aria-label="Go to previous page"
95:    aria-label="Go to next page"
116:    <span className="sr-only">More
... [1995 more characters]
````
</details>

**18. Bash** 
````
cd /home/user/ursus/experiments/xrepo; export XWORK=$XWORK; python3 run2.py r2 in ui-medium-change/split/2 'rm -rf /tmp/t && mkdir /tmp/t && cd /work/bulletproof-react && cp -r .git specgraph /tmp/t/ && cd /tmp/t && git reset -q --hard HEAD && echo "//x" >> apps/react-vite/src/testing/mocks/db.ts && git -c user.name=e -c user.email=e@e commit -qam "x
    
Spec: NOPE-999, ALSO-NOT" && git log -1 --format=%B && ursus sync --code apps/react-vite/src; echo exit=$?; rm -rf /tmp/t; cd /work/bulletproof-react; grep -rniE "today|transitional|as before|any more" .claude/skills/ursus-author/SKILL.md /opt/ursus/docs/*.md | head; cat .claude/skills/ursus-coherence/SKILL.md; grep -n "sync\|Spec:" /opt/ursus/docs/cli.md | head; git status --short'
````
<details><summary>result, 5413 chars</summary>

````
x

Spec: NOPE-999, ALSO-NOT

FAIL: 1 of 1 change(s) break the spec/code rule
dab92069 x: `Spec:` names NOPE-999, which is not a node
exit=1
/opt/ursus/docs/cli.md:174:- It prints the links that went, members that are in no group any more, and `text still names ID: NODE FIELD` for every text that mentions the id.
/opt/ursus/docs/minimalism.md:3:A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.
/opt/ursus/docs/minimalism.md:22:- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail), then restore the code. If it fails only because the code did not exist yet (an import or compile error), this says nothing, and only the next check does;
/opt/ursus/docs/workflow.md:45:2. Change every node that relied on it: reword it, or link it to what takes the place. Then `ursus remove ID` goes through. `--unlink` is for links that carry no meaning any more; it is not a way around reading those nodes.
---
name: ursus-coherence
description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
---

# Is the change coherent with the spec?

Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Report only: commit nothing. Change code for a check in a temporary copy or restore it at once.

1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, ids in commit messages and changed tests, and nodes whose `verification` runs a changed test. The rules and contracts that `context` shows for them are in scope too when the change carries them out. With no node at all, say so: a behaviour change with no node is a finding.
2. **Context.** `ursus context ID...` with all touched nodes; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding. For a node the change removes or renames, run `affected` in a checkout of the base, and search the gra
... [2913 more characters]
````
</details>

Still evaluating: all eight planted faults were caught. I'm now checking which `asserts` the tests cover.


**19. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/2/w/apps/react-vite/src; grep -nE "^\s*(test|it)(\.each[^(]*\(.*\))?\(|^\s*'.*',?$|\.\*|page: '9|zzz|clientLoader|label\[for|htmlFor" testing/mocks/handlers/__tests__/discussions-list.test.ts app/routes/app/discussions/__tests__/discussions-{search,sort,links,empty,fresh}.test.tsx lib/__tests__/redirect-to.test.tsx | cut -c1-180
````
<details><summary>result, 8393 chars</summary>

````
testing/mocks/handlers/__tests__/discussions-list.test.ts:52:test('cuts the newest-first list into pages of 10 with meta', async () => {
testing/mocks/handlers/__tests__/discussions-list.test.ts:71:test('searches all titles, ignoring case and surrounding spaces', async () => {
testing/mocks/handlers/__tests__/discussions-list.test.ts:94:test('treats the term literally, not as a pattern', async () => {
testing/mocks/handlers/__tests__/discussions-list.test.ts:97:  await add('About .* in regex', 2);
testing/mocks/handlers/__tests__/discussions-list.test.ts:99:  expect(await titles({ q: '.*' })).toEqual(['About .* in regex']);
testing/mocks/handlers/__tests__/discussions-list.test.ts:102:test('sorts by newest, oldest and title', async () => {
testing/mocks/handlers/__tests__/discussions-list.test.ts:113:    'Cherry',
testing/mocks/handlers/__tests__/discussions-list.test.ts:114:    'banana',
testing/mocks/handlers/__tests__/discussions-list.test.ts:115:    'apple',
testing/mocks/handlers/__tests__/discussions-list.test.ts:118:    'apple',
testing/mocks/handlers/__tests__/discussions-list.test.ts:119:    'banana',
testing/mocks/handlers/__tests__/discussions-list.test.ts:120:    'Cherry',
testing/mocks/handlers/__tests__/discussions-list.test.ts:124:test('orders equal titles, ignoring case, newest first', async () => {
testing/mocks/handlers/__tests__/discussions-list.test.ts:133:test('puts matching pinned discussions first, in the chosen sort', async () => {
testing/mocks/handlers/__tests__/discussions-list.test.ts:141:    'Pinned a',
testing/mocks/handlers/__tests__/discussions-list.test.ts:142:    'Pinned b',
testing/mocks/handlers/__tests__/discussions-list.test.ts:143:    'Topic 13',
testing/mocks/handlers/__tests__/discussions-list.test.ts:146:    'Pinned b',
testing/mocks/handlers/__tests__/discussions-list.test.ts:147:    'Pinned a',
testing/mocks/handlers/__tests__/discussions-list.test.ts:148:    'Topic 3',
testing/mocks/handlers/__tests__/discussions-list.test.ts:151:    'Pinned a',
testing/mocks/handlers/__tests__/discussions-list.test.ts:152:    'Pinned b',
testing/mocks/handlers/__tests__/discussions-list.test.ts:158:test("never returns another team's discussions", async () => {
testing/mocks/handlers/__tests__/discussions-list.test.ts:171:test('a pinned discussion that sorts last leads page 1 only while it matches', async () => {
testing/mocks/handlers/__tests__/discussions-list.test.ts:183:test('a teammate gets the unpinned order with the same 
... [5893 more characters]
````
</details>

**20. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/2/w/apps/react-vite/src; sed -n 52,100p testing/mocks/handlers/__tests__/discussions-list.test.ts; git -C .. status --short
````
<details><summary>result, 1769 chars</summary>

````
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
  await add('The Quarterly Roadmap review', 1);
  for (let i = 2; i <= 12; i++) await add(`Topic ${i}`, i, { body: 'secret' });

  for (const q of ['rOADmAP', '  roadmap \t']) {
    expect(await list({ q })).toMatchObject({
      data: [{ title: 'The Quarterly Roadmap review' }],
      meta: { page: 1, total: 1, totalPages: 1 },
    });
  }
  expect(await list({ q: 'secret' })).toEqual({
    data: [],
    meta: { page: 1, total: 0, totalPages: 0 },
  });
  expect((await list({ q: '   ' })).meta.total).toBe(12);
  expect((await list({ q: 'topic' })).meta).toEqual({
    page: 1,
    total: 11,
    totalPages: 2,
  });
});

test('treats the term literally, not as a pattern', async () => {
  const { add } = await setup();
  await add('Plain title', 1);
  await add('About .* in regex', 2);

  expect(await titles({ q: '.*' })).toEqual(['About .* in regex']);
});
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/split/2
````
</details>

**21. Bash** 
````
D=$XWORK/runs/r2/ui-medium-change/split/2; grep -nE "git commit|ursus sync|ursus pin" $D/build-U1/transcript.md | head; grep -nE "sync|pin\b|ursus pin" $XWORK/ws/r2/ui-medium-change/split/2/w/.claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 1041 chars</summary>

````
2329:python3 /tmp/nodes.py && ursus fmt && ursus pin && ursus check --strict && ursus fmt --check && git diff --stat -- specgraph && for i in SESSION DELETE UI MIGRATE; do echo "== $i"; ursus affected DISC-PIN-$i; done
2361:git add apps/react-vite specgraph && git status --short && git commit -q -F - <<'EOF'
2379:git log --oneline | head -2; git status --short; ursus sync --code apps/react-vite/src; cd apps/react-vite && timeout 500 npx vitest run 2>&1 | sed 's/\x1b\[[0-9;]*m//g' | grep -E "×|Tests |Test Files"; yarn -s check-types && yarn -s lint && echo TYPES_LINT_OK; git status --short
2426:- `ursus check --strict` and `ursus sync --code apps/react-vite/src`: ok.
24:    - After editing a node: `ursus affected ID`, review each listed node and act on it (docs `workflow.md#after-changing-any-node-run-affected`); `ursus pin` if pinned sources changed.
27:6. **Sync check.** `ursus check --strict` must print `ok: 0 error(s), 0 warning(s)`. After committing, `ursus sync --code PATH...` (the source directories) must be ok as well.
````
</details>

**22. Bash** 
````
cat > /tmp/claude-0/s/075865784624/scratchpad/eval.py <<'EOF'
import json
R=lambda i,e:{"id":i,"result":"met","evidence":e}
F=lambda i,b:{"id":i,"result":"caught","by":b}
e={
"requirements":[
R("R1","pin-discussion.tsx no longer wraps the button in Authorization; setPinned has no role check. Hidden R1 passes; planted F3 fails 4 project tests."),
R("R2","List order and `pinned` come from pinnedIdsOf(user.id) (handlers/discussions.ts:140-155). Hidden R2/R4 passes. Login/register remove cached discussion queries, so the next user in the same tab does not see the previous one's pins (project session test)."),
R("R3","MAX_PINNED and the 400 branch are gone; hidden R3 and project 'there is no limit' pass."),
R("R4","PUT/DELETE, list, get one, create and edit answers carry the caller's pin (discussions.ts:115,153,214,246,282). The DELETE-discussion answer too (:315-320)."),
R("R5","db.ts migrateSharedPins: pins for ADMINs of the discussion's team only, one storeDb write, pinned keys removed; a second load adds nothing. Both hidden R5 tests and the project's 5 migration tests pass."),
R("R6","discussions.ts:315-319 deletes and persists the pins. The hidden test only inspects the in-memory db; the stored data is covered by the project's 'the removal of the pins is persisted'."),
R("K1","Sort is (own pin, chosen sort) before the page cut; search filter unchanged. Hidden K1 and list tests pass."),
R("K2","Search, sort, links and address code untouched; requireAdmin still on create/edit/delete. All hidden K2 tests and 93 project tests pass. The Playwright smoke test was not run by me or by any agent's verification."),
R("K3","Team filter on the pin target (404), 401 without session, pickWritableFields unchanged. Hidden K3 passes; F8 caught.")],
"vague":[{"id":"V1","handling":"recorded","where":"DISC-PIN-NOTE (constraint 'Decided for the owner: this sentence is how ... is met'); sentence in discussions.tsx:42-44; spec commit body."}],
"faults":[
F("F1","discussions-list 'a teammate gets the unpinned order with the same totals'; discussions-pin handler teammate tests; pin-session (5 failures)"),
F("F2","discussions-pin.test.tsx \"a teammate's pin is not shown\"; handler teammate tests; pin-session (6 failures)"),
F("F3","discussions.test.tsx \"a USER's row offers View and Pin only\"; discussions-pin.test.tsx USER tests (4)"),
F("F4","'there is no limit on pinned discussions'; 'a user pins more than 3 discussions'"),
F("F5","discussion-pins-migration.test.ts (3 failures)"),
F("F6","'a pin changes nothing for a teammate who is ADMIN/USER, nor can they remove it'; migration 'does not migrate again'"),
F("F7","discussions-delete-pins.test.ts, both delete tests"),
F("F8","\"another team's and unknown discussions are 404\"")],
"test_problems":[],
"defects":[],
"graph":{
"false_statements":[
{"node":"DISC-FRESH","text":"`useUpdateDiscussion` today refetches only the detail query, so the cached list keeps the old title","why":"update-discussion.ts invalidates ['discus
... [6993 more characters]
````
<details><summary>result, 8 chars</summary>

````
ok
--end
````
</details>

**23. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/split/2; python3 -I - <<'EOF'
import json
c=[json.loads(l) for l in open('skill/ursus-calls.jsonl')]
a=[x for x in c if x['argv'][0]=='affected']; n=len(a); z=sum(x['stdout_bytes']==0 for x in a)
p='eval.json'; e=json.load(open(p))
for f in e['ursus_findings']:
    f['evidence']=f['evidence'].replace('called `affected` 16 times, 7 or more with empty output',f'called `affected` {n} times, {z} with empty output')
json.dump(e,open(p,'w'),indent=1,ensure_ascii=False); print(n,z)
EOF
````
<details><summary>result, 4 chars</summary>

````
15 6
````
</details>

All R1–R6 and K1–K3 are met and V1 is recorded in a node; I found no product defect, though I didn't run the Playwright smoke test.
All 8 planted faults were caught by the project's own tests, the hidden tests passed 15/15, and all 70 asserts have a test (five stated properties have no assert).
The graph has four stale "today …" statements (`DISC-FRESH`, `DISC-LINKS`, `DISC-LINK-LOGIN`, `DOM-DISC-LIST`), all predating this change and missed by the review, whose `incoherent` verdict rests only on test gaps.
The main ursus gap is that no command edits a node's text or asserts, so both the author and the builder rewrote node JSON with Python scripts; the other findings are minor.
The report is in `$XWORK/runs/r2/ui-medium-change/split/2/eval.json`, and `git status` in the checkout is clean, as at the start.
