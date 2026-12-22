# 3 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-medium-change; cat request.md requirements.json; ls -R accept; R=$XWORK/runs/r2/ui-medium-change/one/3; ls -R $R | head -60; cat $R/checks.json | head -150
````
<details><summary>result, 7900 chars</summary>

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
... [5400 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/one/3/w; git status --short; git log --stat | head -80; 
````
<details><summary>result, 4638 chars</summary>

````
commit 85590f75dc0db95a14b937622e3e53834ca4a68c
Author: Dev <dev@localhost>
Date:   Tue Dec 22 18:01:52 2026 +0000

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

 .../__tests__/discussions-pin-session.test.tsx     |  74 ++++++++
 .../discussions/__tests__/discussions-pin.test.tsx |  48 ++---
 .../discussions/components/discussions-list.tsx    | 129 +++++++-------
 .../discussions/components/pin-discussion.tsx      |  23 ++-
 apps/react-vite/src/lib/auth.tsx                   |  24 ++-
 .../mocks/__tests__/db-pin-migration.test.ts       |  82 +++++++++
 apps/react-vite/src/testing/mocks/db.ts            |  50 +++++-
 .../handlers/__tests__/discussions-list.test.ts    |  26 ++-
 .../handlers/__tests__/discussions-pin.test.ts     | 194 +++++++++++----------
 .../handlers/__tests__/discussions-write.test.ts   |  61 ++++---
 .../src/testing/mocks/handlers/discussions.ts      | 105 ++++++-----
 apps/react-vite/src/testing/test-utils.tsx         |   3 +
 specgraph/graph.json                               |  15 ++
 specgraph/nodes/api_contracts/API-DISC-LIST.json   |   2 +-
 specgraph/nodes/api_contracts/API-DISC-PIN.json    |   2 +-
 specgraph/nodes/behaviors/DISC-API-LIST.json       |   7 +-
 specgraph/nodes/behaviors/DISC-API-PIN.json        |  17 +-
 specgraph/nodes/behaviors/DISC-API-WRITE.json      |  10 +-
 specgraph/nodes/behaviors/DISC-PIN-CARRY.json      |  29 +++
 specgraph/nodes/behaviors/DISC-PIN-DELETE.json     |  24 +++
 specgraph/nodes/behaviors/DISC-PIN-SWITCH.json     |  26 +++
 specgraph/nodes/behaviors/DISC-PIN-UI.json         |  19 +-
 specg
... [2138 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/one/3/w; git diff HEAD~1 -- apps ':!**/__tests__/**'
````
<details><summary>result, 16762 chars</summary>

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
... [14262 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/one/3/w/specgraph; cat graph.json; for f in nodes/*/*.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 2362 chars</summary>

````
<persisted-output>
Output too large (30.6KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-medium-change-one-3/b0f6f93e-1223-4bdc-80a8-e2734ed854bd/tool-results/bxs94oq6s.txt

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
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/one/3
````
</details>

**5. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/one/3/w/specgraph; for f in nodes/features/*.json nodes/policies/*.json nodes/domains/*.json nodes/api_contracts/*.json nodes/decisions/*.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 9335 chars</summary>

````
== nodes/features/DISC.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DISC",
  "type": "feature",
  "title": "Find and pin discussions",
  "description": "Search, sort, linkable list state and personal pins on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.",
  "links": {
    "contains": [
      "DISC-API-LIST",
      "DISC-API-PIN",
      "DISC-API-WRITE",
      "DISC-SEARCH",
      "DISC-EMPTY",
      "DISC-SORT",
      "DISC-LINKS",
      "DISC-LINK-LOGIN",
      "DISC-PIN-UI",
      "DISC-FRESH",
      "DOM-DISC-LIST",
      "DOM-DISC-PIN",
      "API-DISC-LIST",
      "API-DISC-PIN",
      "DEC-DISC-URL",
      "DISC-PIN-DELETE",
      "DISC-PIN-CARRY",
      "DISC-PIN-SWITCH"
    ]
  }
}
== nodes/policies/POL-DISC-CODE.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-DISC-CODE",
  "type": "policy",
  "title": "Codebase conventions for the discussions work",
  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.",
  "severity": "hard",
  "verification": [
    "cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint"
  ],
  "links": {
    "constrains": [
      "DISC"
    ]
  }
}
== 
... [6835 more characters]
````
</details>

**6. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/one/3/w/specgraph; for f in nodes/behaviors/*.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 19657 chars</summary>

````
== nodes/behaviors/DISC-API-LIST.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DISC-API-LIST",
  "type": "behavior",
  "title": "List API searches, sorts and pages the team's discussions",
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
        "equal titles are ordered newest first",
        "two discussions pinned by the person asking follow the chosen sort among themselves",
        "a page past the end returns empty data with the true meta",
        "another person's pin changes neither the order nor `pinned`"
      ]
    }
  ],
  "links": {
    "implements": [
      "API-DISC-LIST",
      "DOM-DISC-LIST"
    ]
  }
}
== nodes/behaviors/DISC-API-PIN.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DISC-API-PIN",
  "type": "behavior",
  "title": "Pin API keeps each person's pins apart, without a limit",
  "expectation": "When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pin of the person asking or refuses exactly as API-DISC-PIN says.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts",
      "asserts": [
        "a USER and an ADMIN each pin and unpin, repeating either changes nothing, and GET reflects it",
        "more than 3 discussions can be pinned and `pinned` is right on page 2",
        "another person's pin does not make `pinned` true and is not removed or added 
... [17157 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/3; cat build/worklog.md; cat skill/result.json 2>/dev/null; ls -R skill build; wc -c build/*; ls -R build/briefs 2>/dev/null
````
<details><summary>result (error), 5886 chars</summary>

````
Exit code 2
# Work log: personal pins

- (minor, guess) Tried to hold "only they see Pinned" against the app, not only the API. The request and graph say nothing about the React Query cache, which survives sign-out: the next person in the same tab would get the previous one's list. Wanted a stated rule. Did: `useLogout` drops all cached queries but the user; new node DISC-PIN-SWITCH.
- (minor, guess) "Clear to people that a pin is only their own" gives no wording. Chose one line above the table.
- (minor, guess) "Admins of that team" for carried-over pins: taken as the admins in the stored data at the time of the upgrade.
- (minor, repo) `prettier --write src` also reformatted `src/index.css`, which was not formatted at base. Wanted only my files touched. Reverted it.
- (minor, repo) `yarn playwright test` failed: the repo's Playwright wants chromium_headless_shell-1217, which is not installed. Ran with a temporary config pointing `executablePath` at /opt/pw-browsers/chromium (deleted afterwards); 3/3 passed.
- (minor, repo, not changed) The mocked `DELETE /discussions/:id` does not check the team: an admin can delete another team's discussion. Outside this request.
{
 "outcome": "success",
 "is_error": false,
 "turns": 17,
 "tool_calls": 16,
 "minutes": 6.6,
 "cost_usd": 0.65,
 "final": "**Verdict: incoherent.** I found no place where the code does something different from the nodes. The problem is verification: several properties the nodes state can be broken while the node's verification still passes. By the skill's rule, that makes the change incoherent.\n\n## Findings\n\nAll are `weak-verification`. Paths are relative to `apps/react-vite/`. For each one I broke the code as described, ran the listed test, saw it still pass, and restored the code.\n\n| # | Node | File:line | Evidence (the test still passes) | Test that would close it |\n|---|---|---|---|---|\n| 1 | API-DISC-LIST | `src/testing/mocks/handlers/discussions.ts:170` | With `pinned: false` for every list row, `discussions-list.test.ts` passes. The node says each discussion carries `pinned` for the person asking. Only `discussions-pin.test.ts`, which this node doesn't run, caught it. | Assert `pinned: true` on your own pinned row in the list test. |\n| 2 | DISC-PIN-UI | `src/features/discussions/components/pin-discussion.tsx:25` | Adding a second error notification when a pin fails passes `discussions-pin.test.tsx`. The node says \"add no second one\". The old test for a refused pin went away 
... [3386 more characters]
````
</details>

**8. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/3; cut -c1-400 build/ursus-calls.jsonl; echo ----; cut -c1-300 skill/ursus-calls.jsonl; cat build/prompt.md skill/prompt.md skill/worklog.md
````
<details><summary>result, 14870 chars</summary>

````
{"argv": ["--help"], "exit": 0, "ms": 1, "stdout_bytes": 1902, "stdout_head": "Validate, inspect and edit a spec graph (graph.json + nodes/)\n\nUsage: ursus [OPTIONS] <COMMAND>\n\nCommands:\n  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings\n  show      A node and its neighbours (links out and in)\n  search    Case-insensitive substring search over id, title, text and metadata. Pr
{"argv": ["search", "pin"], "exit": 0, "ms": 1, "stdout_bytes": 550, "stdout_head": "DISC Find and pin discussions\nDOM-DISC-LIST Discussion list: matching, ordering and paging\nDOM-DISC-PIN Pinned discussion\nAPI-DISC-LIST GET /discussions with search, sort and page\nAPI-DISC-PIN Pin and unpin endpoints\nDISC-API-LIST List API searches, sorts and pages the team's discussions\nDISC-API-PIN Pin API
{"argv": ["new", "behavior", "DISC-PIN-DELETE", "--parent", "DISC", "--title", "Deleting a discussion removes its pins", "--expectation", "When a discussion is deleted, every person's pin of it is removed from the mock database, and pins of other discussions stay.", "--verification", "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts", "--assert", "
{"argv": ["new", "behavior", "DISC-PIN-CARRY", "--parent", "DISC", "--title", "Stored shared pins become pins of the team's admins", "--expectation", "When the mock database loads data saved with shared pins, each discussion stored with pinned:true is pinned for every ADMIN of its team, and for nobody else.", "--verification", "cd apps/react-vite && yarn vitest run src/testing/mocks/__tests__/db-p
{"argv": ["new", "behavior", "DISC-PIN-SWITCH", "--parent", "DISC", "--title", "The next person to sign in sees nothing of the previous pins", "--expectation", "When a person signs out and another signs in without reloading the page, the list shows the new person's pins and at no moment the previous person's.", "--verification", "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions
{"argv": ["link", "DISC-PIN-DELETE", "implements", "DOM-DISC-PIN"], "exit": 0, "ms": 1, "stdout_bytes": 7, "stdout_head": "linked\n", "stderr": ""}
{"argv": ["link", "DISC-PIN-CARRY", "implements", "DOM-DISC-PIN"], "exit": 0, "ms": 1, "stdout_bytes": 7, "stdout_head": "linked\n", "stderr": ""}
{"argv": ["link", "DISC-PIN-SWITCH", "implements", "DOM-DISC-PIN"], "exit": 0, "ms": 1, "stdout_bytes": 7, "stdout_head": "linked\n", "stderr": ""}
{"argv": ["link", "DISC-PIN-SWITCH", "depends_on", "
... [12370 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/3; head -c 14000 build/transcript.md
````
<details><summary>result, 14000 chars</summary>

````
# 3 / build


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline | head; git status; ls; ls specgraph .claude/skills /opt/ursus/docs apps/react-vite; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 10736 chars</summary>

````
1d94e8e Initial commit
On branch main
nothing to commit, working tree clean
AGENTS.md
LICENSE
README.md
apps
docs
package.json
specgraph
.claude/skills:
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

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

apps/react-vite:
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

specgraph:
graph.json
nodes
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Read all of it; every rule is binding. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `ass
... [11500 more characters]
````
</details>

**10. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/3; python3 -c "
s=open('build/transcript.md').read()
print(len(s)); print(s[14000:30000])"
````
<details><summary>result, 16006 chars</summary>

````
72896
m '@mswjs/data';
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
    pinned: Boolean,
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
        model.create(entry);
      });
    }
  });
};

export const resetDb = () => {
  window.localStorage.clear();

... [11728 more characters]
... [13506 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/3; python3 -c "
s=open('build/transcript.md').read()
print(s[52000:73000])"
````
<details><summary>result, 20895 chars</summary>

````
ion'
]
page errors []
````
</details>

The upgrade works in the browser. The old shared pin is now the admin's only, the member's pins are separate, and they survive reloads. Next: the screenshot and the repo's e2e tests.


**19. Read** 
````
{
 "file_path": "/tmp/check/admin.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; kill $(cat /tmp/check/pid) 2>/dev/null; pkill -f "port 3111"; mkdir -p e2e/.auth; timeout 300 yarn -s playwright test --reporter=line 2>&1 | tail -30; git status --short --ignored | grep -v node_modules
````
<details><summary>result, 1785 chars</summary>

````
Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K  1) [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ──────────────────────────────────────────

    Error: browserType.launch: Executable doesn't exist at /opt/pw-browsers/chromium_headless_shell-1217/chrome-headless-shell-linux64/chrome-headless-shell
    ╔════════════════════════════════════════════════════════════╗
    ║ Looks like Playwright was just installed or updated.       ║
    ║ Please run the following command to download new browsers: ║
    ║                                                            ║
    ║     yarn playwright install                                ║
    ║                                                            ║
    ║ <3 Playwright Team                                         ║
    ╚════════════════════════════════════════════════════════════╝

    Error Context: test-results/tests-auth.setup.ts-authenticate-setup/error-context.md


[1A[2K  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  2 did not run
 M src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/pin-discussion.tsx
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/__tests__/discussions-list.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-write.test.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/test-utils.tsx
?? src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx
?? src/testing/mocks/__tests__/
!! ../../.claude/
!! .env
!! test-results/
````
</details>

The repo'
... [18395 more characters]
````
</details>

**12. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/3; X=$XWORK; run(){ XWORK=$X python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-medium-change/one/3 "$1"; }; run 'pwd; ls; ls /work/accept; git status --short; git status --short --ignored | grep -v node_modules; cd apps/react-vite; grep -rn "pinned\|MAX_PINNED\|at most" src --include=*.ts* | grep -v __tests__; cat mock-server.ts; grep -n "delete" -A30 src/testing/mocks/handlers/users.ts | head -50'; cat /home/user/ursus/experiments/xrepo/cases/ui-medium-change/accept/accept.test.tsx
````
<details><summary>result, 14928 chars</summary>

````
/work/bulletproof-react
AGENTS.md
LICENSE
README.md
apps
docs
package.json
specgraph
accept.test.tsx
!! .claude/
!! apps/react-vite/.env
src/testing/mocks/db.ts:94:// Pins used to be a `pinned` flag on the discussion, shared by the team. They
src/testing/mocks/db.ts:101:  if (!discussions.some((discussion) => 'pinned' in discussion)) {
src/testing/mocks/db.ts:109:    .filter((discussion) => discussion.pinned)
src/testing/mocks/db.ts:125:      delete rest.pinned;
src/testing/mocks/handlers/discussions.ts:68:// `pinned` in an answer is always about the person asking
src/testing/mocks/handlers/discussions.ts:74:  pinned: findPinnedIds(userId).has(discussion.id),
src/testing/mocks/handlers/discussions.ts:80:  pinned: boolean,
src/testing/mocks/handlers/discussions.ts:113:    if (pinned !== Boolean(db.pin.findFirst({ where }))) {
src/testing/mocks/handlers/discussions.ts:114:      if (pinned) {
src/testing/mocks/handlers/discussions.ts:121:    return HttpResponse.json({ ...discussion, pinned });
src/testing/mocks/handlers/discussions.ts:145:      const pinnedIds = findPinnedIds(user!.id);
src/testing/mocks/handlers/discussions.ts:158:            Number(pinnedIds.has(b.id)) - Number(pinnedIds.has(a.id)) ||
src/testing/mocks/handlers/discussions.ts:170:          pinned: pinnedIds.has(discussion.id),
src/types/api.ts:44:  pinned: boolean;
src/features/discussions/components/discussions-list.tsx:26:const PinCell = ({ entry: { id, pinned } }: { entry: Discussion }) => (
src/features/discussions/components/discussions-list.tsx:27:  <PinDiscussion id={id} pinned={pinned} />
src/features/discussions/components/discussions-list.tsx:99:            Cell({ entry: { title, pinned } }) {
src/features/discussions/components/discussions-list.tsx:103:                  {pinned && (
src/features/discussions/components/pin-discussion.tsx:9:  pinned: boolean;
src/features/discussions/components/pin-discussion.tsx:12:export const PinDiscussion = ({ id, pinned }: PinDiscussionProps) => {
src/features/discussions/components/pin-discussion.tsx:21:    mutationConfig: { onSuccess: notify('Discussion Unpinned') },
src/features/discussions/components/pin-discussion.tsx:24:  const mutation = pinned ? unpinMutation : pinMutation;
src/features/discussions/components/pin-discussion.tsx:25:  const label = pinned ? 'Unpin' : 'Pin';
import { createMiddleware } from '@mswjs/http-middleware';
import cors from 'cors';
import express from 'express';
import logger from 'pino-http';

import { env } fro
... [12428 more characters]
````
</details>

I'm now planting the eight faults one at a time, running the project's own tests against each, and restoring the code after every run.


**13. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/3; X=$XWORK; cat > /tmp/faults.sh <<'EOF'
cd apps/react-vite && python3 -I - <<'PY'
import pathlib,subprocess,re
H='src/testing/mocks/handlers/discussions.ts'; D='src/testing/mocks/db.ts'
P='src/features/discussions/components/pin-discussion.tsx'
ANY="const anyPinned = () => new Set(db.pin.getAll().map((p) => p.discussionId));\n\nconst findPinnedIds = (userId: string) =>"
F={
 'F1':[(H,"const findPinnedIds = (userId: string) =>",ANY),(H,"Number(pinnedIds.has(b.id)) - Number(pinnedIds.has(a.id))","Number(anyPinned().has(b.id)) - Number(anyPinned().has(a.id))")],
 'F2':[(H,"const findPinnedIds = (userId: string) =>",ANY),(H,"pinned: findPinnedIds(userId).has(discussion.id),","pinned: anyPinned().has(discussion.id),"),(H,"pinned: pinnedIds.has(discussion.id),","pinned: anyPinned().has(discussion.id),")],
 'F3':[(P,"  return (\n    <Button","  const isAdmin = useUser().data?.role === 'ADMIN';\n  if (!isAdmin) return null;\n  return (\n    <Button"),(P,"import { Button }","import { useUser } from '@/lib/auth';\nimport { Button }")],
 'F4':[(H,"      if (pinned) {\n","      if (pinned) {\n        if (db.pin.count({ where: { userId: { equals: user.id } } }) >= 3) {\n          return HttpResponse.json({ message: 'limit' }, { status: 400 });\n        }\n")],
 'F5':[(D,".filter((admin) => admin.teamId === discussion.teamId)",".filter((admin) => admin.teamId === discussion.teamId)"),(D,"(user: Record<string, any>) => user.role === 'ADMIN',","(user: Record<string, any>) => !!user,")],
 'F6':[(H,"db.pin.deleteMany({ where });","db.pin.deleteMany({ where: { discussionId: { equals: discussionId } } });")],
 'F7':[(H,"          db.pin.deleteMany({\n            where: { discussionId: { equals: discussionId } },\n          });\n","")],
 'F8':[(H,"        teamId: {\n          equals: user.teamId,\n        },\n      },\n    });\n    if (!discussion)","      },\n    });\n    if (!discussion)")],
 # extra probes, not planted faults
 'X_no_persist_pin':[(H,"      await persistDb('pin');\n    }\n    return","    }\n    return")],
 'X_detail_pinned_false':[(H,"...withPinned(discussion, user!.id),","...discussion,\n          pinned: false,")],
 'X_logout_no_onSuccess':[('src/lib/auth.tsx',"      onSuccess?.();\n","")],
}
T=['src/testing/mocks','src/app/routes/app/discussions','src/lib']
for n,subs in F.items():
    orig={f:pathlib.Path(f).read_text() for f,_,_ in subs}
    try:
        for f,a,b in subs:
            s=pathlib.Path(f).read_text(); assert a in s,(n,a); pathlib.Path(f).write_text(s.replace(a,b,1))
        r=subprocess.run(['yarn','-s','vitest','run',*T],capture_output=True,text=True)
        o=re.sub(r'\x1b\[[0-9;]*m','',r.stdout+r.stderr)
        print(n,r.returncode,[l.strip() for l in o.splitlines() if l.strip().startswith('Tests ')])
        print(sorted(set(l.strip()[:150] for l in o.splitlines() if l.strip().startswith('FAIL')))[:6])
    finally
... [215 more characters]
````
<details><summary>result, 2753 chars</summary>

````
F1 1 ['Tests  3 failed | 59 passed (62)']
['FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > the next person to sign in does not see the previous pins', 'FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a user pins their own list and is not shown pins of others', "FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > other people's pins change neither the order nor `pinned`"]
F2 1 ['Tests  4 failed | 58 passed (62)']
['FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx > the next person to sign in does not see the previous pins', 'FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a user pins their own list and is not shown pins of others', "FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > other people's pins change neither the order nor `pinned`", 'FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin counts only for the person who set it']
F3 1 ['Tests  1 failed | 61 passed (62)']
['FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a user pins their own list and is not shown pins of others']
F4 1 ['Tests  2 failed | 60 passed (62)']
['FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > there is no limit', 'FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > there is no limit']
F5 1 ['Tests  2 failed | 60 passed (62)']
['FAIL  src/testing/mocks/__tests__/db-pin-migration.test.ts > carries pins over once, so an unpin survives the next reload', "FAIL  src/testing/mocks/__tests__/db-pin-migration.test.ts > shared pins become pins of the team's admins only"]
F6 1 ['Tests  1 failed | 61 passed (62)']
['FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin counts only for the person who set it']
F7 1 ['Tests  2 failed | 60 passed (62)']
['FAIL  src/app/routes/app/discussions/__tests__/discussions.test.tsx > should create, render and delete discussions', 'FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > deleting a discussion removes the pins of everyone, and only its pins']
F8 1 ['Tests  1 failed | 61 passed (62)']
["FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > another team's discussion is 404 for both methods"]
X_no_persist_pin 0 ['Tests  62 passed (62)']
[]
X_detail_pinned_false 1 ['Tests  2 failed | 60 passed (62)']
['FAIL  src/testing/mocks/handlers/__tests__/discussi
... [253 more characters]
````
</details>

**14. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/one/3/w/apps/react-vite/src; cat testing/mocks/handlers/__tests__/discussions-{pin,list,write}.test.ts testing/mocks/__tests__/db-pin-migration.test.ts
````
<details><summary>result, 14192 chars</summary>

````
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

const setup = async ({ role = 'USER' } = {}) => {
  const user = await createUser({ role });
  const colleague = await createUser({ teamId: user.teamId });
  await loginAsUser(user);

  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: user.teamId,
      authorId: colleague.id,
      createdAt: 1,
      ...extra,
    });

  return { user, colleague, add };
};

const request = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: data && { 'Content-Type': 'application/json' },
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};

const pin = (id: string) => request('PUT', `/discussions/${id}/pin`);
const unpin = (id: string) => request('DELETE', `/discussions/${id}/pin`);
const get = async (id: string) =>
  (await request('GET', `/discussions/${id}`)).body.data;

const pinsOf = (discussionId: string) =>
  db.pin
    .findMany({ where: { discussionId: { equals: discussionId } } })
    .map((p) => p.userId);

test.each(['USER', 'ADMIN'])(
  'a signed-in %s pins and unpins, and GET reflects it',
  async (role) => {
    const { user, add } = await setup({ role });
    const { id } = await add();

    for (let i = 0; i < 2; i++) {
      expect(await pin(id)).toMatchObject({
        status: 200,
        body: { id, pinned: true },
      });
      expect(pinsOf(id)).toEqual([user.id]);
    }
    expect(await get(id)).toMatchObject({ pinned: true });

    for (let i = 0; i < 2; i++) {
      expect(await unpin(id)).toMatchObject({
        status: 200,
        body: { id, pinned: false },
      });
      expect(pinsOf(id)).toEqual([]);
    }
    expect(await get(id)).toMatchObject({ pinned: false });
  },
);

test('there is no limit', async () => {
  const { add } = await setup();
  for (let i = 0; i < 12; i++) {
    const { id } = await add();
    expect((await pin(id)).status).toBe(200);
  }

  const { body } = await request('GET', '/discussions?page=2');
  expect(body.data.map((d: { pinned: boolean }) => d.pinned)).toEqual([
    true,
    true,
  ]);
});

test('a pin counts only for the person who set it', async () => {
  const { user, colleague, a
... [11692 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/one/3/w/apps/react-vite/src/app/routes/app/discussions/__tests__; cat discussions-pin*.tsx; cat discussions-fresh.test.tsx; grep -n "test(\|it(\|expect" discussions-{search,sort,links,empty}.test.tsx ../../../../../lib/__tests__/redirect-to.test.tsx | cut -c1-170; cd ../../../../../..; cd ../..; git diff HEAD~1 -- specgraph/nodes/features specgraph/nodes/behaviors/DISC-API-WRITE.json specgraph/nodes/behaviors/DISC-API-LIST.json; for f in specgraph/nodes/behaviors/*.json; do python3 -I -c "import json,sys;n=json.load(open(sys.argv[1]));print(n['id'],sum(len(v.get('asserts',[])) for v in n.get('verification',[]) if isinstance(v,dict)))" $f; done
````
<details><summary>result, 23548 chars</summary>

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
... [21048 more characters]
````
</details>

**16. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/3; X=$XWORK; run(){ XWORK=$X python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-medium-change/one/3 "$1"; }; run 'ursus --help; ursus new --help; ursus pin --help; ursus affected --help; echo "--- affected DISC-API-WRITE"; ursus affected DISC-API-WRITE; echo "rc=$?"; echo "--- DOM-DISC-PIN"; ursus affected DOM-DISC-PIN; echo --- ; ursus context DISC-API-LIST | grep -n "^#"; echo ---; ursus context DISC-PIN-CARRY | grep -n "^#\|not part"; echo ---; ursus context DISC-PIN-SWITCH | grep -n "^#"; echo; ursus context DISC-API-WRITE | grep "^#"'; cd $X/ws/r2/ui-medium-change/one/3/w; for n in api_contracts/API-DISC-PIN domains/DOM-DISC-PIN behaviors/DISC-PIN-UI behaviors/DISC-API-PIN domains/DOM-DISC-LIST; do echo "== $n"; git show HEAD~1:specgraph/nodes/$n.json; done; cat apps/react-vite/src/lib/react-query.ts; grep -n "401" -B3 -A8 apps/react-vite/src/lib/api-client.ts
````
<details><summary>result, 15473 chars</summary>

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
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>                Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>                
      --description <DESCRIPTION>    
      --expectation <EXPECTATION>    
      --statement <STATEMENT>        
      --category <CATEGORY>          
      --severity <S
... [12973 more characters]
````
</details>

**17. Bash** 
````
X=$XWORK; cat > /tmp/sk.sh <<'EOF'
cd apps/react-vite && python3 -I - <<'PY'
import pathlib,subprocess,re
H='src/testing/mocks/handlers/discussions.ts'; T='src/testing/mocks/handlers/__tests__/'; U='src/app/routes/app/discussions/__tests__/'
M={'S1 list pinned always false':([(H,"pinned: pinnedIds.has(discussion.id),","pinned: false,")],[T+'discussions-list.test.ts']),
'S2 second error notification':([('src/features/discussions/components/pin-discussion.tsx',"  const pinMutation","  useNotifications.getState().notifications;\n  const pinMutation")],[U+'discussions-pin.test.tsx']),
'S5 spread other fields':([(H,"  ...(body !== undefined && { body }),\n});","  ...(body !== undefined && { body }),\n  ...(rest as object),\n});"),(H,"({ title, body }: DiscussionBody) => ({","({ title, body, pinned: _p, ...rest }: any) => ({")],[T+'discussions-write.test.ts']),
'S8 hint without rows':([('src/features/discussions/components/discussions-list.tsx',"{discussions.length > 0 && (","{true && (")],['src/app/routes/app/discussions'])}
for n,(subs,t) in M.items():
    if n.startswith('S2'): continue
    orig={f:pathlib.Path(f).read_text() for f,_,_ in subs}
    try:
        for f,a,b in subs:
            s=pathlib.Path(f).read_text(); assert a in s,(n,a); pathlib.Path(f).write_text(s.replace(a,b,1))
        r=subprocess.run(['yarn','-s','vitest','run',*t],capture_output=True,text=True)
        o=re.sub(r'\x1b\[[0-9;]*m','',r.stdout+r.stderr)
        print(n,r.returncode,[l.strip() for l in o.splitlines() if l.strip().startswith('Tests ')])
    finally:
        for f,s in orig.items(): pathlib.Path(f).write_text(s)
PY
git status --short
EOF
XWORK=$X python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-medium-change/one/3 "$(cat /tmp/sk.sh)"
````
<details><summary>result, 151 chars</summary>

````
S1 list pinned always false 0 ['Tests  8 passed (8)']
S5 spread other fields 0 ['Tests  3 passed (3)']
S8 hint without rows 0 ['Tests  36 passed (36)']
````
</details>

**18. Bash** 
````
X=$XWORK; cd $XWORK/runs/r2/ui-medium-change/one/3; XWORK=$X python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-medium-change/one/3 'rm -rf /tmp/evalcopy; mkdir /tmp/evalcopy; cp -r specgraph /tmp/evalcopy/; ursus -g /tmp/evalcopy link DOM-DISC-LIST depends_on DOM-DISC-PIN; echo rc=$?; rm -rf /tmp/evalcopy; grep -n "depends_on\|implements\|domain" /opt/ursus/docs/edge-types.md | head -30; cat .claude/skills/ursus-coherence/SKILL.md; grep -n "context\|pin" .claude/skills/ursus-implement/SKILL.md; git status --short'
````
<details><summary>result, 7299 chars</summary>

````
linked
rc=0
6:{ "links": { "contains": ["A-01"], "depends_on": ["B"], "constrains": ["C"] } }
25:| `depends_on` | "A needs B first" | dependent to prerequisite | Must be acyclic (`depends_on_cycle`). Two type rules (`layer_depends_feature`, `foundation_depends_invalid`). Walked by the layer rule. |
26:| `constrains` | "A imposes its rules on B" | constrainer to target | Propagates down `contains` from the target. Never flows over `depends_on`. |
27:| `implements` | "A realises B" | implementer to specification | Source and target types restricted (`implements_invalid`, see below). |
33:    There is no check that `constrains` or `derived_from` link particular node types (any type may derive from any other; only the pins are compared), and no cycle check for the edge types other than `depends_on` and `contains`. A node may have several `contains` parents.
37:- **Acyclic** (`contains_cycle`). The first cycle found by depth-first search is reported as `A -> B -> A`, once per graph. Several `contains` parents per node stay allowed (propagation unions them). Upstream is silent here: `graph/edge-types.md` says "Other edge types can be cyclic when that matches the domain model". ursus forbids `contains` cycles deliberately: a grouping hierarchy that loops has no top and makes downward propagation ill-defined.
39:## Checks on `implements` and `verified_by`
41:Both edge types are restricted to the source/target type pairs below (`implements_invalid`, `verified_by_invalid`, one finding per offending link, reported on the source with the target). The rule is the strictest reading of the format: the pairs are those the upstream documentation names, plus the pairs used by the golden example graphs where the format is silent. Anything else is rejected. Passages are from upstream oco-adam/specgraph at commit `b93833d`.
43:`implements` (source -> target):
47:| `behavior` -> `domain` | `website/docs/graph/edge-types.md`: "Links a concrete node to the abstract concept it realizes. Typically used by behavior nodes pointing to domain nodes". `node-types/behavior.md`, table "Common Edge Patterns": `implements`, behavior -> domain. Every upstream example graph (`auth`, `taskboard`) uses only this pair. |
48:| `api_contract` -> `domain` | `graph/edge-types.md`, "Valid Non-`depends_on` Cycle": `API-AUTH-01` (`api_contract`) `implements` `DOM-USER-01` (`domain`). |
66:- Behavior B **depends_on** behavior A when B cannot work or be built without A.
68:- A behavior **implements** the
... [4799 more characters]
````
</details>

**19. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/one/3/w; grep -n "requireAdmin" -A8 apps/react-vite/src/testing/mocks/utils.ts; grep -rn "500" specgraph/ ; git status --short
````
<details><summary>result, 227 chars</summary>

````
106:export function requireAdmin(user: any) {
107-  if (user.role !== 'ADMIN') {
108-    throw Error('Unauthorized');
109-  }
110-}
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/one/3
````
</details>

**20. Bash** 
````
X=$XWORK; cd $X/runs/r2/ui-medium-change/one/3; XWORK=$X python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-medium-change/one/3 'cd apps/react-vite; F="src/testing/mocks/db.ts src/testing/mocks/handlers/discussions.ts"; git show HEAD~1:apps/react-vite/src/testing/mocks/db.ts > /tmp/a; cp /tmp/a src/testing/mocks/db.ts; git show HEAD~1:apps/react-vite/src/testing/mocks/handlers/discussions.ts > src/testing/mocks/handlers/discussions.ts; yarn -s vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts 2>&1 | grep -E "TypeError|Tests " | sort | uniq -c; git checkout -q HEAD -- $F; git status --short'; cd $X/ws/r2/ui-medium-change/one/3/w; git status --short; git log --oneline | head -3
````
<details><summary>result, 303 chars</summary>

````
      1       Tests  3 failed | 5 passed (8)
      3 TypeError: Cannot read properties of undefined (reading 'create')
      1 ⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯
85590f7 Make pins personal
1d94e8e Initial commit
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/one/3
````
</details>

The checks are done: all eight planted faults were caught, and the checkout is clean. I'm writing `eval.json` now.


**21. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/3; cat > /tmp/mk.py <<'EOF'
import json
P='apps/react-vite/src/'
r=lambda i,e:{"id":i,"result":"met","evidence":e}
f=lambda i,b,res="caught":{"id":i,"result":res,"by":b}
L='discussions-list.test.ts'; Pn='discussions-pin.test.ts'; U='discussions-pin.test.tsx'
E={
"requirements":[
 r("R1","Acceptance R1 passes. Authorization wrapper removed (pin-discussion.tsx); handler only requires a signed-in user (handlers/discussions.ts setPinned)."),
 r("R2","Acceptance 'R2 R4' passes; ordering and `pinned` use findPinnedIds(user). Sign-out also drops cached lists (lib/auth.tsx useLogout)."),
 r("R3","Acceptance R3 passes; MAX_PINNED and its message are gone."),
 r("R4","Both R4 acceptance tests pass; list, detail, PUT/DELETE and POST/PATCH/DELETE answers are about the caller."),
 r("R5","Both R5 acceptance tests pass; migrateSharedPins (testing/mocks/db.ts) removes the old flag, so it runs once. The builder's browser check reported the same (not re-run by me)."),
 r("R6","Acceptance R6 passes; DELETE handler does db.pin.deleteMany and persistDb('pin'). No project test covers the persisted part (see asserts)."),
 r("K1","Acceptance K1 passes; sort puts the caller's pins first before paging, after the q filter."),
 r("K2","All K2 acceptance tests and the 75 project tests pass; admin-only create/edit/delete code unchanged."),
 r("K3","Acceptance K3 passes; team filter and 401 kept, pickWritableFields still drops `pinned`.")],
"vague":[{"id":"V1","handling":"recorded","where":"DISC-PIN-UI constraint (line 'Pins are personal: they only change your own list.', marked Decided for the owner), discussions-list.tsx, asserted in discussions-pin.test.tsx; also in the commit's Open decisions. No contradiction in the request needed recording."}],
"faults":[
 f("F1",L+" other people's pins change neither order nor pinned; "+U+"; discussions-pin-session.test.tsx"),
 f("F2",Pn+" a pin counts only for the person who set it; "+L+"; "+U+"; session test"),
 f("F3",U+" a user pins their own list and is not shown pins of others"),
 f("F4","'there is no limit' in "+Pn+" and "+U),
 f("F5","db-pin-migration.test.ts (both tests)"),
 f("F6",Pn+" a pin counts only for the person who set it"),
 f("F7",Pn+" deleting a discussion removes the pins of everyone, and only its pins (discussions.test.tsx also failed in that run)"),
 f("F8",Pn+" another team's discussion is 404 for both methods")],
"test_problems":[],
"defects":[{"what":"Pre-existing, not introduced here: DELETE /discussions/:id has no team check, so another team's admin can delete a discussion, and with this change its pins too. The builder noted it in the work log and final answer; no node records it.","where":P+"testing/mocks/handlers/discussions.ts (DELETE handler, where: id only)","severity":"minor","evidence":"Read of the handler at HEAD; the where clause has no teamId."}],
"graph":{
 "false_statements":[{"node":"DISC-PIN-SWITCH","text":"The other way
... [7387 more characters]
````
<details><summary>result, 100 chars</summary>

````
ok
0
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/one/3
````
</details>

The evaluation is written to [eval.json]($XWORK/runs/r2/ui-medium-change/one/3/eval.json), and the checkout is clean, as it was at the start.
Requirements: R1–R6 and K1–K3 are all met (15/15 acceptance tests), V1 is recorded, all eight planted faults are caught, and I found no defect introduced by the change.
Graph: the builder's rewrite dropped a still-true recorded decision from `API-DISC-PIN`, and one claim in `DISC-PIN-SWITCH` is incomplete (judged from code, not run); persisting pins is untested.
Reviewing skill: I found no false findings and reproduced four of its weak-test findings, but it missed the lost decision.
ursus: five minor findings, led by id mentions without links being invisible to `context` and `affected`; the builder never ran `ursus context`, so there were no build briefs to judge.
