# 2 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-medium-change; cat request.md requirements.json; ls accept; R=$XWORK/runs/r2/ui-medium-change/one/2; find $R -maxdepth 3 | head -60; W=$XWORK/ws/r2/ui-medium-change/one/2/w; cd $W; git status --short; git log --stat | head -80
````
<details><summary>result, 10870 chars</summary>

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
... [8370 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/2; cat checks.json; cat build/worklog.md; cat skill/worklog.md; cat skill/result.json; cat build/result.json | head -c 3000; cat dirty.txt; ls -R build skill graph; wc -c */ursus-calls.jsonl */transcript.md */prompt.md
````
<details><summary>result, 12324 chars</summary>

````
{
 "accept_exit": 0,
 "tests": [
  {
   "name": "R1 people who are not admins pin and unpin",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "R2 R4 a pin is only about the person asking",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "R4 the answer to pin is about the caller",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "R3 no limit",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "R5 pins saved by the old version go to the admins of the team",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "R5 unpinned after the change stays unpinned after another reload",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "R6 pins go with the discussion",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "K1 pinned first whatever the sorting, only when matching",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "K2 only admins create, edit and delete",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "K3 other teams, signed out, create and edit",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "K2 search is done by the API, debounced, in the address",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "K2 empty result and clear",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "K2 sorting",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "K2 address restored, paging keeps q, change resets page",
   "ok": true,
   "skipped": false,
   "error": null
  },
  {
   "name": "K2 delete refreshes a filtered list",
   "ok": true,
   "skipped": false,
   "error": null
  }
 ],
 "passed": 15,
 "total": 15,
 "suite_exit": 0,
 "suite_tail": "/__tests__/discussions-sort.test.tsx  (2 tests) 1846ms\n   ✓ orders the list by the chosen option and writes it to the address 1403ms\n   ✓ labels the select from beside it 442ms\n ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 97ms\n ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 12ms\n ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 749ms\n   ✓ should register new user and call onSuccess cb which should navigate the user to the app 748ms\n ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 31ms\n ✓ src/features/auth/compon
... [9824 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/one/2/w/apps/react-vite/src; git diff HEAD~1 -- lib/auth.tsx testing/mocks/db.ts testing/mocks/handlers/discussions.ts testing/mocks/migrate-db.ts testing/mocks/pin-id.ts features
````
<details><summary>result, 16800 chars</summary>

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
... [14300 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/one/2/w; git diff HEAD~1 -- specgraph
````
<details><summary>result, 21765 chars</summary>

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
... [19265 more characters]
````
</details>

**5. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/2; cat build/transcript.md | head -c 30000; cat build/prompt.md skill/prompt.md
````
<details><summary>result, 2200 chars</summary>

````
<persisted-output>
Output too large (33KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-medium-change-one-2/a6de0f49-5724-44cf-acb0-4976db172020/tool-results/bgk6glrsu.txt

Preview (start and end):
# 2 / build


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline | head; git status; ls; ls .claude/skills specgraph specgraph/nodes /opt/ursus/docs; ursus --help; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md; cat /work/handoff/worklog.md
````
<details><summary>result (error), 10641 chars</summary>

````
Exit code 1
5b3d7ac Initial commit
On branch main
nothing to commit, working tree clean
AGENTS.md
LICENSE
README.md
apps
docs
package.json
[… 31.1KB omitted …]
- When a discussion is deleted, its pins are gone too.

It should be clear to people that a pin is only their own. Search, sorting, paging and the address work as they do now.

Use the skill `.claude/skills/ursus-coherence/SKILL.md` in the repository in the current directory. Read it first and follow it as written. The spec graph is in `specgraph/`, the `ursus` CLI is on your PATH, the skill's docs are in /opt/ursus/docs.

Task: Review everything after commit 5b3d7ac against the graph, taken together as one change.

You only report; leave the repository as you found it (revert temporary edits). Work only inside this directory, apart from reading the docs. Nobody can answer questions.

Keep a short work log in `/work/handoff/worklog.md`: whenever the skill, the docs, a tool or the graph format gets in your way (unclear, wrong, does not fit this kind of project, a step that brings nothing), add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22 and yarn; dependencies of `apps/react-vite` are installed. `yarn vitest run`, `yarn check-types` and `yarn lint` work there. Playwright with Chromium is preinstalled globally (/opt/pw-browsers/chromium; do not download browsers).

End with your report in the form the skill asks for.
</persisted-output>
````
</details>

**6. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/2; cat build/ursus-calls.jsonl; cat skill/ursus-calls.jsonl; ls /home/user/ursus /home/user/ursus/skills 2>/dev/null
````
<details><summary>result, 12989 chars</summary>

````
{"argv": ["--help"], "exit": 0, "ms": 1, "stdout_bytes": 1902, "stdout_head": "Validate, inspect and edit a spec graph (graph.json + nodes/)\n\nUsage: ursus [OPTIONS] <COMMAND>\n\nCommands:\n  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings\n  show      A node and its neighbours (links out and in)\n  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`\n  init      Start a graph in specgraph/ (under `-g`, default the c", "stderr": ""}
{"argv": ["new", "--help"], "exit": 0, "ms": 1, "stdout_bytes": 969, "stdout_head": "Create a node (validated against the schema before writing) and index it\n\nUsage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>\n\nArguments:\n  <TY>  Node type, e.g. feature, behavior, decision\n  <ID>  \n\nOptions:\n  -g, --graph <GRAPH>                Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root\n      --tit", "stderr": ""}
{"argv": ["link", "--help"], "exit": 0, "ms": 1, "stdout_bytes": 346, "stdout_head": "Add a link: `ursus link FROM depends_on TO`\n\nUsage: ursus link [OPTIONS] <FROM> <EDGE> <TO>\n\nArguments:\n  <FROM>  \n  <EDGE>  \n  <TO>    \n\nOptions:\n  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root\n  -h, --help           Print help\n", "stderr": ""}
{"argv": ["new", "behavior", "DISC-PIN-DELETE", "--parent", "DISC", "--title", "Deleting a discussion deletes its pins", "--expectation", "When a discussion is deleted through the API, the pins everyone had on it are removed, and pins of other discussions stay.", "--verification", "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts", "--assert", "pins of two people on the deleted discussion are gone and a pin on another discussion stays"], "exit": 0, "ms": 7, "stdout_bytes": 45, "stdout_head": "created nodes/behaviors/DISC-PIN-DELETE.json\n", "stderr": ""}
{"argv": ["new", "behavior", "DISC-PIN-CARRY", "--parent", "DISC", "--title", "Pins saved by the old version become the admins' pins", "--expectation", "When the mocked API loads data in which discussions still carry `pinned`, every admin of a pinned discussion's team gets their own pin of it, nobody else does, and the converted data is stored.", "--verification", "cd apps/react-vite && yarn vitest run src/te
... [10489 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-medium-change-one-2/a6de0f49-5724-44cf-acb0-4976db172020/tool-results/bgk6glrsu.txt",
 "limit": 200
}
````
<details><summary>result, 6447 chars</summary>

````
1	# 2 / build
2	
3	
4	**1. Bash** 
5	````
6	cd /work/bulletproof-react; git log --oneline | head; git status; ls; ls .claude/skills specgraph specgraph/nodes /opt/ursus/docs; ursus --help; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md; cat /work/handoff/worklog.md
7	````
8	<details><summary>result (error), 10641 chars</summary>
9	
10	````
11	Exit code 1
12	5b3d7ac Initial commit
13	On branch main
14	nothing to commit, working tree clean
15	AGENTS.md
16	LICENSE
17	README.md
18	apps
19	docs
20	package.json
21	specgraph
22	.claude/skills:
23	ursus-audit
24	ursus-author
25	ursus-coherence
26	ursus-implement
27	ursus-review
28	
29	/opt/ursus/docs:
30	cli.md
31	concepts.md
32	constraints.md
33	edge-types.md
34	ethos.md
35	examples
36	index.md
37	layers.md
38	minimalism.md
39	node-types.md
40	skills.md
41	validation.md
42	workflow.md
43	
44	specgraph:
45	graph.json
46	nodes
47	
48	specgraph/nodes:
49	api_contracts
50	behaviors
51	decisions
52	domains
53	features
54	policies
55	Validate, inspect and edit a spec graph (graph.json + nodes/)
56	
57	Usage: ursus [OPTIONS] <COMMAND>
58	
59	Commands:
60	  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
61	  show      A node and its neighbours (links out and in)
62	  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
63	  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature
64	  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
65	  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents
66	  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
67	  new       Create a node (validated against the schema before writing) and index it
68	  link      Add a link: `ursus link FROM depends_on TO`
69	  unlink    Remove a link
70	  remove    Delete a node and its place in groups. Refuses while other nodes link to it
71	  rename    Give a node another id, in its file, the index and every link and pin
72	  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
73	  pin       Set derived_from pins to the current source hashes (all nodes, or one)
74	 
... [3947 more characters]
````
</details>

**8. Bash** 
````
cd /home/user/ursus; cat skills/ursus-implement/SKILL.md skills/ursus-coherence/SKILL.md skills/ursus-author/SKILL.md; ls docs; 
````
<details><summary>result, 12110 chars</summary>

````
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
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore.

    A weak verification is replaced in the same change, never extended. A test you add for a stated property belongs in the node's `verification`: its `command` must run it and `asserts` must name the property.
5. **Record**, in the same commit as the code:
    - Every choice from step 3 that others could notice goes into the node it concerns (its `const
... [9610 more characters]
````
</details>

**9. Bash** 
````
cd /home/user/ursus/experiments/xrepo; sed -n '1,200p' run2.py | grep -n -A25 "def \(do_in\|cmd_in\|in_\)\|'in'" | head -60; XWORK=$XWORK timeout 100 python3 run2.py r2 in ui-medium-change/one/2 'pwd; git status --short; ls; ls /work/handoff; which python3'; cat cases/ui-medium-change/accept/accept.test.tsx
````
<details><summary>result, 11284 chars</summary>

````
/work/bulletproof-react
AGENTS.md
LICENSE
README.md
apps
docs
package.json
specgraph
ls: cannot access '/work/handoff': No such file or directory
/usr/local/bin/python3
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
const list = async (user: any, q = '') => { await loginAsUser(user); return (await (await 
... [8784 more characters]
````
</details>

I'm planting the eight faults one at a time, running the project's tests for each and restoring the code straight away.


**10. Bash** 
````
mkdir -p /tmp/claude-0/s/075865784624/scratchpad/evalscripts; cd /tmp/claude-0/s/075865784624/scratchpad/evalscripts; cat > f.py <<'EOF'
import subprocess,sys,pathlib
A=pathlib.Path('apps/react-vite')
H='src/testing/mocks/handlers/discussions.ts'
P='src/features/discussions/components/pin-discussion.tsx'
M='src/testing/mocks/migrate-db.ts'
T=['src/testing/mocks','src/app/routes/app/discussions','src/lib']
def run(name,edits):
    orig={}
    try:
        for f,a,b in edits:
            p=A/f; s=p.read_text(); orig.setdefault(p,s)
            assert s.count(a)>=1,(name,a)
            p.write_text(s.replace(a,b,1))
        r=subprocess.run(['yarn','-s','vitest','run',*T],cwd=A,capture_output=True,text=True,timeout=300)
        out=r.stdout+r.stderr
        import re
        fails=sorted(set(l.strip() for l in out.splitlines() if re.match(r'\s*(FAIL|×)',l)))
        print('==',name,'exit',r.returncode); print('\n'.join(fails[:12])); print([l for l in out.splitlines() if 'Tests ' in l][-1:],flush=True)
    finally:
        for p,s in orig.items(): p.write_text(s)
run('F1',[(H,'.map((discussion) => withPinned(discussion, pinnedIds))','.map((discussion) => ({ ...discussion, pinned: pinnedIds.has(discussion.id), anyPin: db.pin.findMany({ where: { discussionId: { equals: discussion.id } } }).length > 0 }))'),(H,'Number(b.pinned) - Number(a.pinned)','Number(b.anyPin) - Number(a.anyPin)')])
run('F2',[(H,'.findMany({ where: { userId: { equals: userId } } })','.getAll()')])
run('F3',[(P,"import { useNotifications }","import { useUser } from '@/lib/auth';\nimport { useNotifications }"),(P,"const label = pinned ? 'Unpin' : 'Pin';","const label = pinned ? 'Unpin' : 'Pin';\n  if (useUser().data?.role !== 'ADMIN') return null;")])
run('F4',[(H,'      if (pinned) {\n        db.pin.create',"      if (pinned && findPinnedIds(user.id).size >= 3) {\n        return HttpResponse.json({ message: 'limit' }, { status: 400 });\n      }\n      if (pinned) {\n        db.pin.create")])
run('F5',[(M,"user.role !== 'ADMIN' || ","")])
run('F6',[(H,'db.pin.delete({ where: where });','db.pin.deleteMany({ where: { discussionId: { equals: discussion.id } } });')])
run('F7',[(H,'        db.pin.deleteMany({\n          where: {\n            discussionId: {\n              equals: discussionId,\n            },\n          },\n        });\n','')])
run('F8',[(H,'        teamId: {\n          equals: user.teamId,\n        },\n      },\n    });\n    if (!discussion)','      },\n    });\n    if (!discussion)')])
# extra probes
run('X-post-spread',[(H,'        ...pickWritableFields(data),\n      });','        ...pickWritableFields(data),\n        ...(data as any),\n      });')])
run('X-patch-spread',[(H,'data: pickWritableFields(data),','data: data as any,')])
EOF
B=$(base64 -w0 f.py); cd /home/user/ursus/experiments/xrepo; XWORK=$XWORK timeout 590 python3 run2.py r2 in ui-medium-change/one/2 "echo $B | base64 -d > /tmp/evalf.py && python3 -I /tmp/evalf.py; rm /
... [33 more characters]
````
<details><summary>result, 3118 chars</summary>

````
== F1 exit 1
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a teammate's pin is not shown and does not reorder the list
FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > orders by the asker's pins only, across pages
× a teammate's pin is not shown and does not reorder the list 1428ms
× orders by the asker's pins only, across pages 208ms
['⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯']
== F2 exit 1
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a teammate's pin is not shown and does not reorder the list
FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > orders by the asker's pins only, across pages
FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin counts only for the person who set it
× a pin counts only for the person who set it 413ms
× a teammate's pin is not shown and does not reorder the list 1431ms
× orders by the asker's pins only, across pages 209ms
['⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯']
== F3 exit 1
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > USER pins and unpins a discussion
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a teammate's pin is not shown and does not reorder the list
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > more than three discussions can be pinned
× USER pins and unpins a discussion 542ms
× a teammate's pin is not shown and does not reorder the list 453ms
× more than three discussions can be pinned 469ms
['⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯']
== F4 exit 1
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > more than three discussions can be pinned
FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > there is no limit
× more than three discussions can be pinned 2793ms
× there is no limit 838ms
['⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯']
== F5 exit 1
FAIL  src/testing/mocks/__tests__/migrate-db.test.ts > an unpinned carried pin does not come back
FAIL  src/testing/mocks/__tests__/migrate-db.test.ts > carried pins survive later writes and reloads
FAIL  src/testing/mocks/__tests__/migrate-db.test.ts > old pins become pins of the team's admins only
× an unpinned carried pin does not come back 2ms
× carried pins survive later writes and reloads 3ms
× old pins become pins of the team's admins only 6ms
['⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯']
== F6 exit 0

['      Tests  68 passed (68)']
== F7 exit 1
FAIL  src/testing/mocks/handlers/__te
... [618 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/one/2/w; for f in specgraph/nodes/{features,policies,decisions}/*.json specgraph/nodes/behaviors/{DISC-API-LIST,DISC-API-PIN,DISC-FRESH,DISC-SEARCH,DISC-SORT,DISC-EMPTY,DISC-LINKS,DISC-LINK-LOGIN}.json; do echo "== $f"; jq -c 'del(."$schema")' $f; done; cd apps/react-vite/src; grep -rn "db.discussion.delete\|db.user.delete" testing; grep -n "location" lib/api-client.ts; sed -n 20,90p testing/mocks/db.ts | grep -n "loadDb\|storeDb" ; grep -n -A18 "const loadDb\|const storeDb" testing/mocks/db.ts; grep -rn "clientLoader" -A14 app/routes/app/discussions/discussions.tsx; cat testing/mocks/handlers/__tests__/discussions-pin.test.ts
````
<details><summary>result, 22538 chars</summary>

````
== specgraph/nodes/features/DISC.json
{"id":"DISC","type":"feature","title":"Find and pin discussions","description":"Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.","links":{"contains":["DISC-API-LIST","DISC-API-PIN","DISC-API-WRITE","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-LINK-LOGIN","DISC-PIN-UI","DISC-FRESH","DOM-DISC-LIST","DOM-DISC-PIN","API-DISC-LIST","API-DISC-PIN","DEC-DISC-URL","DISC-PIN-DELETE","DISC-PIN-CARRY","DISC-PIN-ACCOUNT"]}}
== specgraph/nodes/policies/POL-DISC-CODE.json
{"id":"POL-DISC-CODE","type":"policy","title":"Codebase conventions for the discussions work","statement":"All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.","severity":"hard","verification":["cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint"],"links":{"constrains":["DISC"]}}
== specgraph/nodes/decisions/DEC-DISC-URL.json
{"id":"DEC-DISC-URL","type":"decision","title":"The address holds the list state","statement":"On /app/discussions the search term, sort and page are the query parameters `q`, `sort` (`newest`|`oldest`|`title`) and `page`, read with the meaning in DOM-DISC-LIST. Defaults are never writ
... [20038 more characters]
````
</details>

**12. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/2; sed -n 200,700p /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-medium-change-one-2/a6de0f49-5724-44cf-acb0-4976db172020/tool-results/bgk6glrsu.txt | head -30; grep -n "affected\|mutat\|breakage\|for .* in\|python" build/transcript.md | head -70
````
<details><summary>result, 8488 chars</summary>

````
````
<details><summary>result, 2265 chars</summary>

````
<persisted-output>
Output too large (44.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/c832ffa2-ed2e-4aa3-9a00-07f627383ee0/tool-results/bqe7mf13u.txt

Preview (start and end):
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

[… 42.2KB omitted …]
Orphans are not a lint finding: [`check`](#check) reports them as errors.

After the findings, `lint` prints the weakly connected components (edge direction ignored; dangling links connect nothing):

```text
components: 3 (largest 180 node(s))
island (2 node(s)): ZED ZED-01
island (1 node(s)): LONE
```

`components: N (largest M node(s))` gives the count and the size of the largest component. Every other component is listed as an `island`, biggest first, with its node ids in graph order. Informational only: a graph with several components is not an error, but islands are worth a look.

65:  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents
91:cd /work/bulletproof-react/specgraph; cat graph.json; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
367:18	3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
369:20	5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
618:  mutationConfig?: MutationConfig<typeof pinDiscussion>;
622:  mutationConfig,
626:  const { onSuccess, ...restConfig } = mutationConfig || {};
636:    mutationFn: pinDiscussio
... [5988 more characters]
````
</details>

**13. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/2; sed -n '/muts=\[\|muts = \[/,+40p' build/transcript.md; sed -n 1455,1466p build/transcript.md | cut -c1-200; grep -n "ursus context\|ursus check\|derived_from\|ursus show\|ursus search" build/transcript.md | head; grep -n -i "git stash\|base revision\|git checkout 5b\|git show 5b" build/transcript.md | head
````
<details><summary>result, 5376 chars</summary>

````
muts=[
 ('role check back',H,"if (error || !user) {","if (error || !user || user.role !== 'ADMIN') {",T+'pin.test.ts'),
 ('pins not per user',H,".findMany({ where: { userId: { equals: userId } } })",".getAll()",T+'pin.test.ts'),
 ('list ignores asker',H,".findMany({ where: { userId: { equals: userId } } })",".getAll()",T+'list.test.ts'),
 ('limit back',H,"      if (pinned) {\n","      if (pinned && db.pin.count({ where: { userId: { equals: user.id } } }) >= 3) {\n        return HttpResponse.json({}, { status: 400 });\n      }\n      if (pinned) {\n",T+'pin.test.ts'),
 ('no team check',H,"        teamId: {\n          equals: user.teamId,\n        },\n      },\n    });\n    if (!discussion)","      },\n    });\n    if (!discussion)",T+'pin.test.ts'),
 ('pins kept on delete',H,"db.pin.deleteMany({","db.pin.findMany({",T+'pin.test.ts'),
 ('edit answer no pin',H,"result && withPinned(result, findPinnedIds(user!.id))","result",T+'pin.test.ts'),
 ('writes take pinned',H,"...(body !== undefined && { body }),","...(body !== undefined && { body }),",None),
 ('not pinned first',H,"Number(b.pinned) - Number(a.pinned) || ","",T+'list.test.ts'),
 ('carry to all members',M,"user.role !== 'ADMIN' || ","",mig),
 ('carry to all teams',M," || user.teamId !== discussion.teamId","",mig),
 ('carry unpinned',M,"if (pinned) {","if (true) {",mig),
 ('not stored',DB,"if (migrateStoredDb(database)) await storeDb(JSON.stringify(database));","migrateStoredDb(database);",mig),
 ('pinned not stripped',M,"return discussion;","return { ...discussion, pinned };",mig),
 ('cache kept',A,"      queryClient.removeQueries({","      void ({",acc),
 ('admin only button',P,"    <Button\n","    <Button\n      hidden\n",ui),
 ('no hint',L,"Pins are personal","Pins",ui),
 ('no loading',P,"isLoading={mutation.isPending}","isLoading={false}",ui),
]
for name,f,old,new,test in muts:
    if not test: continue
    s=open(f).read(); assert old in s,name
    open(f,'w').write(s.replace(old,new,1))
    try:
        r=subprocess.run(['yarn','-s','vitest','run',test],capture_output=True,text=True,timeout=200)
        fails=[l.strip() for l in r.stdout.splitlines() if 'Tests ' in l]
        print(name,'CAUGHT' if r.returncode else 'SURVIVED',fails[-1:] )
    finally: open(f,'w').write(s)
EOF
python3 -I /tmp/mut.py; git diff --stat
````
<details><summary>result, 2259 chars</summary>

````
role check back CAUGHT ['Tests  5 failed | 3 passed (8)']
pins not per user CAUGHT ['Tests  1 failed | 7 passed (8)']
list ign
... [2876 more characters]
````
</details>

**14. Bash** 
````
cd /home/user/ursus; sed -n '/^## `\?context/,/^## `\?affected/p;/^## `\?affected/,+30p;/^## `\?sync/,+30p;/^## `\?lint/,+15p' docs/cli.md | head -120; grep -n -i "mutation\|asserts\|before/after\|base revision" docs/minimalism.md | head -20
````
<details><summary>result, 786 chars</summary>

````
20:- it has `asserts` that no test it runs covers;
23:- it does not pin a property the node states (whole words, an ordering, a bound, case rules): changing the one line that implements that property leaves it passing. Check each stated property this way (a mutation check): the test must fail because of that change, not because of a busy port or a type error. Then restore the code.
25:**Before the code exists** there is nothing to run. Then `command` names the test to be written and `asserts` one entry for each property the node states; a stated property without one is a gap.
27:Prefer one targeted test that asserts the outcome, with a name that cannot silently drift from the node.
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/one/2
````
</details>

**15. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/one/2/w/apps/react-vite/src; cat app/routes/app/discussions/__tests__/discussions-pin.test.tsx lib/__tests__/account-switch.test.tsx; grep -n -B3 -A25 "deleteUser\|db.user.delete" testing/mocks/handlers/users.ts | head -50; cd ../../..; jq -r 'select(.type=="behavior")|.id+" "+([.verification[].asserts//[]|length]|add|tostring)' specgraph/nodes/behaviors/*.json; cd /home/user/ursus/experiments/xrepo; XWORK=$XWORK timeout 200 python3 run2.py r2 in ui-medium-change/one/2 'ursus affected DISC; echo "rc=$?"; ursus affected DISC-PIN-UI; echo "rc=$?"; ursus affected DISC-NOPE; echo "rc=$?"; ursus affected DOM-DISC-PIN DOM-DISC-LIST; echo "rc=$?"; echo ---; ursus affected DOM-DISC-PIN; echo --- ; ursus context DISC-API-LIST | grep -n -A8 "Named in\|^# "; ursus lint; ursus sync 5b3d7acc..HEAD --code apps/react-vite/src; git status --short'
````
<details><summary>result, 11736 chars</summary>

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
... [9236 more characters]
````
</details>

**16. Bash** 
````
cd /home/user/ursus; grep -n -i "named in\|also contains" docs/cli.md crates/*/src/*.rs | head -20; cd experiments/xrepo; XWORK=$XWORK timeout 100 python3 run2.py r2 in ui-medium-change/one/2 'ursus context DISC-API-LIST | grep -o ".\{60\}DOM-DISC-PIN.\{20\}"; git status --short'; grep -rn "named" ../../crates/*/src/context.rs 2>/dev/null | head
````
<details><summary>result, 676 chars</summary>

````
crates/ursus-cli/src/main.rs:284:            line("\nAlso contains, not part of this brief", titled(&x.others));
crates/ursus-cli/src/main.rs:289:        "Named in the text above but not included",
crates/ursus-core/src/query.rs:321:    /// Nodes named in the text above whose own text is not included.
er: matching discussions that the person asking has pinned (DOM-DISC-PIN) first, then the ot
nned: boolean`, true exactly when the caller has pinned it (DOM-DISC-PIN). It is computed pe
er typing pauses), DISC-SORT (Sort select orders the list), DOM-DISC-PIN (Pin: one person's
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/one/2
````
</details>

**17. Bash** 
````
cd /home/user/ursus; sed -n 310,330p crates/ursus-core/src/query.rs; grep -n -B5 -A30 "let named\|named:" crates/ursus-core/src/query.rs | sed -n 1,90p
````
<details><summary>result, 948 chars</summary>

````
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
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/one/2
````
</details>

Faults are done (seven caught, the "unpin removes everyone's pins" one survived). Now I'm checking one `ursus context` behaviour in its source before writing the report.


**18. Bash** 
````
cd /home/user/ursus; grep -n "mentioned" -B3 -A20 crates/ursus-core/src/query.rs | sed -n '/fn /,+30p' | head -60; grep -n -i "mentioned\|not included" docs/cli.md
````
<details><summary>result, 2653 chars</summary>

````
327-pub fn select(g: &Graph, ids: &[usize], subtree: bool) -> Vec<usize> {
328-    let mut out = Vec::new();
329-    for &i in ids {
330-        let v = if subtree {
331-            group_subgraph(g, i)
332-        } else {
333-            vec![i]
334-        };
335-        for j in v {
336-            if !out.contains(&j) {
337-                out.push(j);
338-            }
339-        }
340-    }
341-    out
342-}
--
435-
436-    let mut known: Vec<usize> = [wanted, &binding, &relied, &around].concat();
437-    known.extend(groups.iter().flat_map(|x| &x.others).map(|r| at(&r.id)));
438:    let mut mentioned = vec![];
439-    let printed = nodes.iter().map(|c| &c.node);
440-    for n in printed
441-        .chain(&referenced)
442-        .chain(groups.iter().map(|x| &x.node))
443-    {
444-        for j in named_nodes(g, n) {
445-            if !known.contains(&j) {
446-                known.push(j);
447:                mentioned.push((j, 0));
448-            }
461-fn text_words(node: &Value, mut f: impl FnMut(&str, &str)) {
462-    fn walk(v: &Value, f: &mut impl FnMut(&str)) {
463-        match v {
464-            Value::String(s) => s
465-                .split(|c: char| !c.is_ascii_alphanumeric() && c != '-')
466-                .for_each(|w| f(w.trim_matches('-'))),
467-            Value::Array(a) => a.iter().for_each(|x| walk(x, f)),
468-            Value::Object(o) => o.values().for_each(|x| walk(x, f)),
469-            _ => {}
470-        }
471-    }
472-    let skip = ["$schema", "id", "type", "links", "pins"];
473-    for (k, v) in node.as_object().into_iter().flatten() {
474-        if !skip.contains(&k.as_str()) {
475-            walk(v, &mut |w| f(k, w));
--
636-        assert!(c.referenced[3].get("verification").is_none());
637-        assert_eq!(c.groups[0].node["description"], "scope note");
638-        assert_eq!(names(&c.groups[0].others), ["B-2"]);
639:        assert_eq!(names(&c.mentioned), ["DOM-FAR"]);
640-    }
641-
642-    #[test]
643-    fn context_of_several_nodes_prints_each_node_once() {
644-        let g = unit();
645-        let c = context(&g, &at(&g, &["B-1", "B-2", "B-3"]));
646-        assert_eq!(c.nodes.len(), 3);
647-        assert_eq!(ids(&c.referenced), ["POL-1", "API-1", "DOM-1"]);
648-        assert!(c.groups[0].others.is_empty());
89:- nodes that the text names but that are not included.
93:With `--json` it returns `nodes` (each with `node`, `rules`, `implements`, `depends_on`, `within`, `contains`), `referenced`, 
... [153 more characters]
````
</details>

**19. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad/evalscripts; sed -n '1,/^run(.F1/p' f.py | head -n -1 > g.py; cat >> g.py <<'EOF'
run('S4',[(M,"!discussions.some((discussion) => 'pinned' in discussion)","!discussions.some((discussion) => discussion.pinned)")])
run('S5',[('src/lib/auth.tsx',"predicate: ({ queryKey }) => queryKey[0] !== USER_KEY[0],","predicate: () => true,")])
L='src/features/discussions/components/discussions-list.tsx'
s=(A/L).read_text()
i=s.index('      {discussions.length > 0 && ('); j=s.index('      <Table\n',i); k=s.index('      />\n    </>',j)+len('      />\n')
(A/L).write_text(s[:i]+s[j:k]+s[i:j]+s[k:])
r=subprocess.run(['yarn','-s','vitest','run','src/app/routes/app/discussions'],cwd=A,capture_output=True,text=True,timeout=300); (A/L).write_text(s); print('S3 exit',r.returncode)
T=['src/testing/mocks/handlers/__tests__/discussions-list.test.ts']
run('S6',[(H,'result && withPinned(result, findPinnedIds(user!.id))','result')])
EOF
B=$(base64 -w0 g.py); cd /home/user/ursus/experiments/xrepo; XWORK=$XWORK timeout 590 python3 run2.py r2 in ui-medium-change/one/2 "echo $B | base64 -d > /tmp/evalg.py && python3 -I /tmp/evalg.py; rm /tmp/evalg.py; git status --short"
````
<details><summary>result, 241 chars</summary>

````
== S4 exit 0

['      Tests  68 passed (68)']
== S5 exit 0

['      Tests  68 passed (68)']
S3 exit 0
== S6 exit 0

['      Tests  8 passed (8)']
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/one/2
````
</details>

**20. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/2; grep -n -E "git checkout|git stash|git show|git worktree" build/transcript.md | cut -c1-200 | head; grep -c "ursus context" build/transcript.md; grep -n "writes take pinned" build/transcript.md
````
<details><summary>result, 349 chars</summary>

````
475:22	- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed sou
1260:git checkout src/index.css
5
1542: ('writes take pinned',H,"...(body !== undefined && { body }),","...(body !== undefined && { body }),",None),
````
</details>

**21. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/one/2; jq -r '.argv[0]' build/ursus-calls.jsonl | sort | uniq -c; jq -r '.argv|join(" ")' build/ursus-calls.jsonl | grep -c affected; jq -r '.argv|join(" ")' build/ursus-calls.jsonl | grep affected
cat > /tmp/claude-0/s/075865784624/scratchpad/evalscripts/w.py <<'EOF'
import json
E={}
r=lambda i,e,res="met":{"id":i,"result":res,"evidence":e}
E["requirements"]=[
 r("R1","Accept 'R1 people who are not admins pin and unpin' passes; Authorization wrapper removed (pin-discussion.tsx), 403 branch removed from setPinned."),
 r("R2","Accept 'R2 R4' passes; findPinnedIds(user.id) drives order and label."),
 r("R3","Accept 'R3 no limit' passes; MAX_PINNED and its message are gone."),
 r("R4","Accept R2/R4 tests pass; withPinned on list, get, edit and delete, {...discussion, pinned} on pin/unpin, false on create."),
 r("R5","Both R5 accept tests pass; migrate-db.ts gives pins to the team's admins only and initializeDb stores the converted data at once."),
 r("R6","Accept 'R6' passes; db.pin.deleteMany in the DELETE handler. (Deleting a user leaves that user's pins; not asked for.)"),
 r("K1","Accept K1 passes; sort is pinned first, then chosen sort, after filtering and before paging."),
 r("K2","All K2 accept tests pass; write handlers still use requireAdmin."),
 r("K3","Accept K3 passes; team check kept, 401 kept, pickWritableFields kept. The project's own tests no longer protect the create/edit whitelist (see defects)."),
]
E["vague"]=[{"id":"V1","handling":"recorded","where":"DISC-PIN-UI constraints: sentence 'Pins are personal: only you see what you have pinned.' above the table when it has rows, marked 'Decided for the owner'; also in the commit body and tested for presence."}]
f=lambda i,res,by:{"id":i,"result":res,"by":by}
E["faults"]=[
 f("F1","caught","discussions-list.test.ts 'orders by the asker's pins only, across pages'; discussions-pin.test.tsx 'a teammate's pin is not shown and does not reorder the list'"),
 f("F2","caught","discussions-pin.test.ts 'a pin counts only for the person who set it' (plus list and UI teammate tests)"),
 f("F3","caught","discussions-pin.test.tsx 'USER pins and unpins a discussion' and two others"),
 f("F4","caught","discussions-pin.test.ts 'there is no limit'; discussions-pin.test.tsx 'more than three discussions can be pinned'"),
 f("F5","caught","migrate-db.test.ts, all three tests"),
 f("F6","survived","Unpin changed to delete every pin of the discussion: src/testing/mocks, the discussions route tests and src/lib pass 68/68. The teammate's unpin in the test happens when the teammate has no pin, so it is a no-op and never reaches the delete."),
 f("F7","caught","discussions-pin.test.ts 'deleting a discussion removes everyone's pins of it only'"),
 f("F8","caught","discussions-pin.test.ts 'another team's and unknown discussions are 404'"),
]
E["test_problems"]=[]
d=lambda w,wh,s,e:{"what":w,"where":wh,"severity":s,"evidence":e}
T="apps/react-vite
... [8549 more characters]
````
<details><summary>result, 300 chars</summary>

````
      1 --help
      6 affected
      2 check
      3 fmt
      7 link
      1 lint
      4 new
      1 pin
      1 sync
6
affected DOM-DISC-PIN API-DISC-PIN API-DISC-LIST DOM-DISC-LIST
affected DOM-DISC-PIN
affected API-DISC-PIN
affected API-DISC-LIST
affected DOM-DISC-LIST
affected DISC-API-PIN
ok
````
</details>

All R1–R6 and K1–K3 are met: 15/15 hidden tests pass, none of them needed overruling, and V1 is recorded in `DISC-PIN-UI`.
Seven planted faults were caught. F6 (unpin removes everyone's pins) survived 68/68 tests, although `DISC-API-PIN` asserts the opposite and both the builder and the reviewing skill missed it.
I found no false statement about product behaviour in the graph. The verification is weaker than claimed: the create/edit field whitelist also lost its test protection, and one of the builder's mutation entries never ran.
On ursus: `context` doesn't flag a same-feature node named in a rule's text, and the skills don't enforce assert-by-assert checking; the builder also skipped `context` and the before/after check.
The report is in `eval.json` in the run directory, and the checkout's `git status` is clean, as it was at the start.
