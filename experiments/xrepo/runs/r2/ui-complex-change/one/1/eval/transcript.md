# 1 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-complex-change; cat request.md requirements.json; ls accept; cd $XWORK/runs/r2/ui-complex-change/one/1; ls -R . | head -60; cat checks.json | head -150
````
<details><summary>result, 6397 chars</summary>

````
# Select similar: choose what counts

"Select similar" is popular, but everyone means something else by "similar". Let people choose.

- "Select similar" in the context menu and in the command palette now opens a small dialog with the heading "Select similar" and four checkboxes: "Kind", "Stroke color", "Background color" and "Font family", and the buttons "Select" and "Cancel". An element is similar when it agrees with one of the selected elements in everything that is ticked.
- "Font family" matters only between two texts, and the background color never counts for a text. If none of the ticked things applies to a pair of elements, they are not similar.
- At the start all four are ticked, which is what the action did until now. With nothing ticked, "Select" can't be used.
- The choice is remembered when someone presses "Select", also after reloading the page. "Cancel" and Escape change nothing, neither the selection nor the remembered choice.
- The shortcut Ctrl/Cmd+Alt+A opens no dialog: it selects straight away with the remembered choice.

What is searched (group, frame, locked and deleted elements and so on), the message afterwards and undo stay as they are. With nothing selected or in view mode there is still no "Select similar".
{
  "R1": "Context menu and command palette open a dialog 'Select similar' with four checkboxes and Select / Cancel",
  "R2": "Matching follows exactly the ticked properties",
  "R3": "Font family only between two texts; background never counts for a text; no applicable property means not similar",
  "R4": "All ticked at the start; Select disabled with none ticked",
  "R5": "The choice is remembered on Select, also after a reload",
  "R6": "Cancel and Escape change neither selection nor remembered choice",
  "R7": "The shortcut selects at once with the remembered choice, no dialog",
  "K1": "UNCHANGED: scope (edited group, common frame), locked, deleted, bound text and frames",
  "K2": "UNCHANGED: messages and undo",
  "K3": "UNCHANGED: not available without a selection or in view mode; Ctrl/Cmd+A selects everything; help dialog entry",
  "K4": "UNCHANGED: texts in the language files",
  "V1": "VAGUE: where the choice is stored and whether several editors on one page share it",
  "V2": "VAGUE: which element has the focus when the dialog opens and after it closes",
  "_contradiction": "SIM-01 (what was selected stays selected) against DEC-SIM-SELECT (locked elements are dropped): is it noticed and settled?",
  "_affected": {
 
... [3897 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/one/1/w; git status --short; git log --stat --format='--- %h %an%n%B' | head -150
````
<details><summary>result, 9190 chars</summary>

````
--- 38b9156 Dev
feat(editor): choose what "Select similar" compares

"Select similar" in the context menu and command palette now opens a
dialog with four criteria: kind, stroke color, background color and font
family. The confirmed choice is kept in appState (browser storage) and
used by Ctrl/Cmd+Alt+A, which selects without a dialog.

The formatter now leaves specgraph/ to `ursus fmt`.

Open decisions:
- Storage: appState in the browser, not in files or on the server (alternative: own localStorage key) - DEC-SIM-STORE
- "Reset the canvas" keeps the choice (alternative: back to all ticked) - DEC-SIM-STORE
- Menu and palette use a new openSelectSimilar action, tracked once on selecting (alternative: one action) - DEC-SIM-OPEN, POL-SIM-CONV
- The menu entry still shows Ctrl/Cmd+Alt+A although the shortcut skips the dialog (alternative: no shortcut shown) - SIM-06
- The dialog focuses itself, Enter does not press "Select", a click outside cancels, focus returns to the editor - SIM-10
- "Select" remembers the choice even when nothing is found, and undo does not revert the choice - SIM-11


 .eslintignore                                      |   1 +
 .prettierignore                                    |   1 +
 packages/excalidraw/actions/actionCanvas.tsx       |   1 +
 .../actions/actionSelectSimilar.test.tsx           |  93 ++++-
 packages/excalidraw/actions/actionSelectSimilar.ts |  65 +++-
 packages/excalidraw/actions/index.ts               |   5 +-
 packages/excalidraw/actions/shortcuts.ts           |   2 +
 packages/excalidraw/actions/types.ts               |   1 +
 packages/excalidraw/appState.ts                    |   7 +
 packages/excalidraw/components/App.contextMenu.tsx |   4 +-
 .../components/CommandPalette/CommandPalette.tsx   |   2 +-
 packages/excalidraw/components/LayerUI.tsx         |   2 +
 .../excalidraw/components/SelectSimilarDialog.scss |  15 +
 .../excalidraw/components/SelectSimilarDialog.tsx  |  82 +++++
 packages/excalidraw/locales/en.json                |   4 +
 .../tests/__snapshots__/contextmenu.test.tsx.snap  |  95 +++--
 .../tests/__snapshots__/history.test.tsx.snap      | 390 +++++++++++++++++++++
 .../__snapshots__/regressionTests.test.tsx.snap    | 216 ++++++++++++
 packages/excalidraw/tests/contextmenu.test.tsx     |   6 +-
 .../tests/selectSimilarEntryPoints.test.tsx        | 181 +++++++++-
 packages/excalidraw/types.ts                       |  11 +
 specgraph/graph.j
... [6690 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/one/1; python3 -I -c "
import json;d=json.load(open('checks.json'))
print({k:v for k,v in d.items() if k!='tests'})
print([t for t in d['tests'] if not t['ok']])
"; tail -40 suite.log; cat skill/result.json; ls skill build; cat build/worklog.md
````
<details><summary>result, 7215 chars</summary>

````
{'accept_exit': 0, 'passed': 25, 'total': 25, 'suite_exit': 0, 'suite_tail': 'hen stopped during native encoding\nRemoving extremely large line id49 (width: 80000, height: 0, x: 0, y: 0)\n\nstderr | packages/excalidraw/tests/tool.test.tsx > props.activeTool (forced tool) > ignores user & API tool switching without side effects\n"rectangle" tool activation ignored — the active tool is controlled by the host via "props.activeTool"\n"freedraw" tool activation ignored — the active tool is controlled by the host via "props.activeTool"\n\nstderr | packages/excalidraw/tests/tool.test.tsx > props.activeTool (forced tool) > composes with interaction.enabled.tools (presenter → viewer)\n"selection" tool cannot be activated while the editor is non-interactive (see "interaction.enabled.tools")\n\nstderr | packages/excalidraw/tests/MermaidToExcalidraw.test.tsx > Test <MermaidToExcalidraw/> > should show error in preview when mermaid library throws error\n<<< WARNING: test "Test <MermaidToExcalidraw/> > should show error in preview when mermaid library throws error" does not wrap some state update in act() >>>\n\nstderr | packages/excalidraw/tests/image.test.tsx > image insertion > passes host-configured max image dimensions to the resize helper\nError: Image cache update resulted with an error.\n    at /work/excalidraw/packages/excalidraw/components/App.tsx:10613:21\n\nstderr | excalidraw-app/tests/firebase.test.ts\nError JSON parsing firebase config. Supplied value: undefined\n\n+ pnpm test:typecheck\n$ tsc\n+ pnpm eslint --max-warnings=0 --ext .js,.ts,.tsx packages/excalidraw\n+ exit 0\n', 'ursus check': [0, 'ok: 0 error(s), 0 warning(s)\n'], 'ursus fmt': [0, ''], 'ursus lint': [0, '0 finding(s)\ncomponents: 1 (largest 19 node(s))\n'], 'ursus stats': [0, 'nodes 19  edges 35  dangling 0\nnode types:\n  behavior\t12\n  decision\t4\n  domain\t1\n  feature\t1\n  policy\t1\nedge types:\n  constrains\t9\n  contains\t12\n  depends_on\t13\n  implements\t1\n'], 'ursus sync': [0, 'ok: 0 of 1 change(s) break the spec/code rule\n']}
[]
$ r=0; set -x; true || r=1; exit $r
[exit 0, 0s]
+ true
+ exit 0
{
 "outcome": "success",
 "is_error": false,
 "turns": 13,
 "tool_calls": 12,
 "minutes": 9.9,
 "cost_usd": 0.53,
 "final": "**Verdict: `incoherent`.** I found nothing where the code's behaviour contradicts a node. The problems are that some stated properties can break with all tests still passing, and one node is now out of date.\n\n| # | Node | Kind | File:line | Evidence |\n|---|--
... [4715 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/one/1/w; git diff 5835bb2 -- packages ':!*.snap' .eslintignore .prettierignore
````
<details><summary>result, 27913 chars</summary>

````
diff --git a/.eslintignore b/.eslintignore
index 6197d21..e5dfcb3 100644
--- a/.eslintignore
+++ b/.eslintignore
@@ -10,3 +10,4 @@ examples/**/public
 dev-dist
 coverage
 worktree-*/
+specgraph/
diff --git a/.prettierignore b/.prettierignore
index e69de29..1d58c28 100644
--- a/.prettierignore
+++ b/.prettierignore
@@ -0,0 +1 @@
+specgraph/
diff --git a/packages/excalidraw/actions/actionCanvas.tsx b/packages/excalidraw/actions/actionCanvas.tsx
index c5358df..b59f31e 100644
--- a/packages/excalidraw/actions/actionCanvas.tsx
+++ b/packages/excalidraw/actions/actionCanvas.tsx
@@ -113,6 +113,7 @@ export const actionClearCanvas = register({
         stats: appState.stats,
         colorTopPicks: appState.colorTopPicks,
         fontTopPicks: appState.fontTopPicks,
+        selectSimilarCriteria: appState.selectSimilarCriteria,
         activeTool:
           appState.activeTool.type === "image"
             ? {
diff --git a/packages/excalidraw/actions/actionSelectSimilar.test.tsx b/packages/excalidraw/actions/actionSelectSimilar.test.tsx
index 09e5ee9..7610fa2 100644
--- a/packages/excalidraw/actions/actionSelectSimilar.test.tsx
+++ b/packages/excalidraw/actions/actionSelectSimilar.test.tsx
@@ -12,7 +12,11 @@ import { API } from "../tests/helpers/api";
 import { Keyboard, Pointer } from "../tests/helpers/ui";
 import { act, render } from "../tests/test-utils";
 
-import { actionSelectSimilar } from "./actionSelectSimilar";
+import { actionClearCanvas } from "./actionCanvas";
+import {
+  actionOpenSelectSimilar,
+  actionSelectSimilar,
+} from "./actionSelectSimilar";
 
 const { h } = window;
 const mouse = new Pointer("mouse");
@@ -119,6 +123,91 @@ describe("actionSelectSimilar", () => {
     expect(selectedIds()).toEqual(["frame1"]);
   });
 
+  it("compares only what is ticked", () => {
+    const none = {
+      kind: false,
+      strokeColor: false,
+      backgroundColor: false,
+      fontFamily: false,
+    };
+    const scene = () => [
+      rect("ref"),
+      API.createElement({
+        type: "diamond",
+        id: "diamond",
+        strokeColor: "#ff0000",
+        backgroundColor: "transparent",
+      }),
+      rect("otherStroke", { strokeColor: "#0000ff" }),
+      rect("otherBackground", { backgroundColor: "#00ff00" }),
+      text("redText", { strokeColor: "#ff0000" }),
+      text("textRef"),
+      text("sameFont", { strokeColor: "#0000ff" }),
+      text("otherFont", { fontFamily: 1 }),
+    ];
+    const matching = (
+      reference: 
... [25413 more characters]
````
</details>

**5. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/one/1/w; cat specgraph/graph.json; for f in specgraph/nodes/*/*SIM*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 28690 chars</summary>

````
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "SIM",
      "path": "nodes/features/SIM.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-SIM-CONV",
      "path": "nodes/policies/POL-SIM-CONV.json",
      "expectedType": "policy"
    },
    {
      "id": "DOM-SIM-MATCH",
      "path": "nodes/domains/DOM-SIM-MATCH.json",
      "expectedType": "domain"
    },
    {
      "id": "DEC-SIM-SELECT",
      "path": "nodes/decisions/DEC-SIM-SELECT.json",
      "expectedType": "decision"
    },
    {
      "id": "SIM-01",
      "path": "nodes/behaviors/SIM-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "SIM-02",
      "path": "nodes/behaviors/SIM-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "SIM-03",
      "path": "nodes/behaviors/SIM-03.json",
      "expectedType": "behavior"
    },
    {
      "id": "SIM-04",
      "path": "nodes/behaviors/SIM-04.json",
      "expectedType": "behavior"
    },
    {
      "id": "SIM-05",
      "path": "nodes/behaviors/SIM-05.json",
      "expectedType": "behavior"
    },
    {
      "id": "SIM-06",
      "path": "nodes/behaviors/SIM-06.json",
      "expectedType": "behavior"
    },
    {
      "id": "SIM-07",
      "path": "nodes/behaviors/SIM-07.json",
      "expectedType": "behavior"
    },
    {
      "id": "SIM-08",
      "path": "nodes/behaviors/SIM-08.json",
      "expectedType": "behavior"
    },
    {
      "id": "DEC-SIM-KEYS",
      "path": "nodes/decisions/DEC-SIM-KEYS.json",
      "expectedType": "decision"
    },
    {
      "id": "SIM-09",
      "path": "nodes/behaviors/SIM-09.json",
      "expectedType": "behavior"
    },
    {
      "id": "SIM-10",
      "path": "nodes/behaviors/SIM-10.json",
      "expectedType": "behavior"
    },
    {
      "id": "SIM-12",
      "path": "nodes/behaviors/SIM-12.json",
      "expectedType": "behavior"
    },
    {
      "id": "DEC-SIM-STORE",
      "path": "nodes/decisions/DEC-SIM-STORE.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-SIM-OPEN",
      "path": "nodes/decisions/DEC-SIM-OPEN.json",
      "expectedType": "decision"
    },
    {
      "id": "SIM-11",
      "path": "nodes/behaviors/SIM-11.json",
      "expectedType": "behavior"
    }
  ]
}
=== specgraph/nodes/behaviors/SIM-01.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SIM-01",
  "type": "behavior",
  "title": "Extend the selection to similar elements",
  "expectation": "When `selectSimil
... [26190 more characters]
````
</details>

**6. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/one/1; cat build/prompt.md; cat skill/prompt.md; cat skill/worklog.md; echo; cut -c1-400 build/ursus-calls.jsonl; echo ----; cut -c1-400 skill/ursus-calls.jsonl; ls graph graph/nodes/*
````
<details><summary>result, 18495 chars</summary>

````
You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Code and graph belong together: when you are done, both describe the new state. Work the way the project requires: the skills are in `.claude/skills/` (`ursus-author`, `ursus-implement` and others; read the ones you need first), their docs in /opt/ursus/docs.
- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs, the graph or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22 and pnpm; dependencies are installed. The full test suite takes minutes; run the parts that matter with `pnpm vitest run <file>` and run everything at most once at the end. Playwright with Chromium is preinstalled globally (do not download browsers).

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

THE REQUEST:

# Select similar: choose what counts

"Select similar" is popular, but everyone means something else by "similar". Let people choose.

- "Select similar" in the context menu and in the command palette now opens a small dialog with the heading "Select similar" and four checkboxes: "Kind", "Stroke color", "Background color" and "Font family", and the buttons "Select" and "Cancel". An element is similar when it agrees with one of the selected elements in everything that is ticked.
- "Font family" matters only between two texts, and the background color never counts for a text. If none of the ticked things applies to a pair of elements, they are not similar.
- At the start all four are ticked, which is what the action did until now. With nothing ticked, "Select" can't be used.
- The choice is remembered when someone presses "Select", also after reloading the page. "Cancel" and Escape change nothing, neither the selection nor the remembered choice.
- The shor
... [15995 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/one/1/w; git diff 5835bb2 -- specgraph; cat CLAUDE.md; ls .claude .claude/skills 2>/dev/null; ls /home/user/ursus /home/user/ursus/skills /home/user/ursus/docs
````
<details><summary>result, 29993 chars</summary>

````
diff --git a/specgraph/graph.json b/specgraph/graph.json
index 32b009d..338c41b 100644
--- a/specgraph/graph.json
+++ b/specgraph/graph.json
@@ -70,6 +70,31 @@
       "id": "SIM-09",
       "path": "nodes/behaviors/SIM-09.json",
       "expectedType": "behavior"
+    },
+    {
+      "id": "SIM-10",
+      "path": "nodes/behaviors/SIM-10.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "SIM-12",
+      "path": "nodes/behaviors/SIM-12.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "DEC-SIM-STORE",
+      "path": "nodes/decisions/DEC-SIM-STORE.json",
+      "expectedType": "decision"
+    },
+    {
+      "id": "DEC-SIM-OPEN",
+      "path": "nodes/decisions/DEC-SIM-OPEN.json",
+      "expectedType": "decision"
+    },
+    {
+      "id": "SIM-11",
+      "path": "nodes/behaviors/SIM-11.json",
+      "expectedType": "behavior"
     }
   ]
 }
diff --git a/specgraph/nodes/behaviors/SIM-01.json b/specgraph/nodes/behaviors/SIM-01.json
index 92d3cff..d968275 100644
--- a/specgraph/nodes/behaviors/SIM-01.json
+++ b/specgraph/nodes/behaviors/SIM-01.json
@@ -3,7 +3,7 @@
   "id": "SIM-01",
   "type": "behavior",
   "title": "Extend the selection to similar elements",
-  "expectation": "When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.",
+  "expectation": "When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH, with the remembered `appState.selectSimilarCriteria`) is added to the selection; what was selected stays selected.",
   "verification": [
     {
       "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
diff --git a/specgraph/nodes/behaviors/SIM-05.json b/specgraph/nodes/behaviors/SIM-05.json
index 0d68d31..38b972f 100644
--- a/specgraph/nodes/behaviors/SIM-05.json
+++ b/specgraph/nodes/behaviors/SIM-05.json
@@ -3,20 +3,21 @@
   "id": "SIM-05",
   "type": "behavior",
   "title": "Unavailable without a selection, in view mode or while editing points",
-  "expectation": "With nothing selected, in view mode, or while a line's points are being edited, `selectSimilar` is not available and running it changes nothing.",
+  "expectation": "With nothing selected, in view mode, or while a line's points are being edited, \"Select similar\" (`selectSimilar` and `openSelectSimilar`) is not available and running it changes nothing.",
   "verifica
... [27493 more characters]
````
</details>

**8. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/one/1; wc -c build/transcript.md skill/transcript.md; head -c 14000 build/transcript.md; cat /home/user/ursus/experiments/xrepo/cases/ui-complex-change/accept/accept.test.tsx | head -80
````
<details><summary>result, 20827 chars</summary>

````
 94173 build/transcript.md
 35786 skill/transcript.md
129959 total
# 1 / build


**1. Bash** 
````
cd /work/excalidraw; git log --oneline | head -5; git status --short; ls specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; grep -rniE "selectAllSimilar|select.?similar|selectSimilar" packages excalidraw-app --include=*.ts* --include=*.json -l | grep -v node_modules
````
<details><summary>result, 9135 chars</summary>

````
5835bb2 Initial commit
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

/work/handoff:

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
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; wh
... [18327 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/one/1; python3 -I - <<'E'
import re
t=open('build/transcript.md').read()
for m in re.finditer(r'\n\*\*(\d+)\. (\w+)\*\*.*?\n(`{3,})\n(.*?)\n\3',t,re.S):
    print(m.group(1),m.group(2),m.group(4)[:220].replace('\n',' ⏎ '))
print(t[-2500:])
E
cat build/result.json | head -c 3000
````
<details><summary>result, 10846 chars</summary>

````
1 Bash cd /work/excalidraw; git log --oneline | head -5; git status --short; ls specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; grep -rni
2 Bash cd /work/excalidraw; cat specgraph/graph.json; ls specgraph/nodes; ursus search similar
3 Bash cd /work/excalidraw/packages/excalidraw; cat actions/actionSelectSimilar.ts actions/actionSelectSimilar.test.tsx tests/selectSimilarEntryPoints.test.tsx actions/actionSelectAll.ts; grep -rniE "selectSimilar" actions/inde
4 Bash cd /work/excalidraw/specgraph/nodes; for f in */*.json; do echo "=== $f"; cat $f; done
5 Bash cat /opt/ursus/docs/{cli,node-types,edge-types,workflow,minimalism,constraints}.md
6 Bash cd /work/excalidraw/packages/excalidraw; grep -rn "openDialog" --include=*.ts* . | grep -v test | grep -v node_modules; ls components actions | head -300; cat appState.ts | grep -n -E "openDialog|exportScale|currentItemF
7 Bash cd /opt/ursus/docs; cat workflow.md
8 Bash cd /opt/ursus/docs; cat minimalism.md node-types.md; cat cli.md | grep -nE "^##|^ursus|affected|pin|context" | head -60
9 Bash cd /work/excalidraw/packages/excalidraw; sed -n 385,460p types.ts; sed -n 85,100p appState.ts; sed -n 225,320p appState.ts; sed -n 170,215p types.ts; sed -n 810,1010p components/LayerUI.tsx; cat components/CheckboxItem.s
10 Bash cd /work/excalidraw/packages/excalidraw; cat actions/manager.tsx; cat components/ContextMenu.tsx; sed -n 600,720p components/CommandPalette/CommandPalette.tsx; grep -n "UIOptions\|defaultUIEnabled" components/LayerUI.tsx
11 Bash cd /work/excalidraw/packages/excalidraw; cat components/Modal.tsx; grep -n "onKeyDown = \|private onKeyDown\|onKeyDown = withBatchedUpdates" -A75 components/App.tsx | head -130; grep -n "openDialog\|contextMenu &&\|<Cont
12 Bash cd /work/excalidraw/packages/excalidraw; grep -n "restoreAppState = " -A70 data/restore.ts; grep -n "actionClearCanvas = " -A50 actions/actionCanvas.tsx; sed -n 755,800p components/CommandPalette/CommandPalette.tsx; grep
13 Bash cd /work/excalidraw/packages/excalidraw; cat > /tmp/edit.py <<'EOF' ⏎ def sub(f, old, new, count=1): ⏎     s = open(f).read() ⏎     assert s.count(old) >= 1, (f, old) ⏎     s = s.replace(old, new, count) ⏎     open(f, "w").write(s
14 Bash cd /work/excalidraw/packages/excalidraw; grep -n "interface AppState\|^export type AppState\|^export interface _\?AppState" types.ts ⏎ cat > /tmp/edit2.py <<'EOF' ⏎ def sub(f, old, new): ⏎     s = open(f).
... [8346 more characters]
````
</details>

**10. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/one/1/w; X="env XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-complex-change/one/1"; $X 'ursus new --help; ursus sync --help; ursus context SIM-08 SIM-09; ursus check --strict; ursus fmt --check; echo $?; grep -n -A3 "sync" /opt/ursus/docs/cli.md | head -40; grep -n "sync\|--code" .claude/skills/*/SKILL.md; grep -n "fmt" /opt/ursus/docs/cli.md | head'; cat packages/excalidraw/components/Dialog.tsx packages/excalidraw/components/Modal.tsx
````
<details><summary>result, 17027 chars</summary>

````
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
      --severity <SEVERITY>          
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
# SIM-08 [behavior]: Ctrl/Cmd+Alt+A runs select similar

{
  "expectation": "When the user presses Ctrl/Cmd+Alt+A, `selectSimilar` runs straight away with the remembered choice, without a dialog; Ctrl/Cmd+A still selects everything.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx",
      "asserts": [
        "a test 'Ctrl+Alt+A selects similar and Ctrl+A selects all' exists and passes",
        "fireEvent.keyDown(document, { key: \"a\", code: \"KeyA\", ctrlKey: true, altKey: true }) selects only lookalikes",
        "the same with key \"å\" (macOS Option) does too",
        "{ key: \"a\", code: \"KeyA\", ctrlKey: true } selects all. The first event must carry both key and code, else the clash with selectAll is not exercised.",
        "test '
... [14527 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/one/1/w/packages/excalidraw; grep -n "private onKeyDown = \|onKeyDown = withBatchedUpdates" -A20 components/App.tsx | head -50; grep -n "openDialog\|KEYS.SPACE\|KEYS.ENTER\|isInputLike\|isWritableElement\|isToolInteraction" components/App.tsx | head -60
````
<details><summary>result, 2791 chars</summary>

````
5184:  private onKeyDown = withBatchedUpdates(
5185-    (event: React.KeyboardEvent | KeyboardEvent) => {
5186-      if (!this.isInteractionEnabled()) {
5187-        return;
5188-      }
5189-
5190-      // Keys like Delete pressed in a dialog mustn't reach the canvas behind
5191-      // it. Ctrl/Cmd shortcuts still do, e.g. to save.
5192-      if (
5193-        (!event[KEYS.CTRL_OR_CMD] || isArrowKey(event.key)) &&
5194-        (event.target as Element | null)?.closest?.('[aria-modal="true"]')
5195-      ) {
5196-        return;
5197-      }
5198-
5199-      // normalize `event.key` when CapsLock is pressed #2372
5200-
5201-      if (
5202-        "Proxy" in this.ownerWindow &&
5203-        ((!event.shiftKey && /^[A-Z]$/.test(event.key)) ||
5204-          (event.shiftKey && /^[a-z]$/.test(event.key)))
52:  isInputLike,
54:  isWritableElement,
1939:                  (this.state.openDialog?.name === "elementLinkSelector"
2199:              if (event.key === KEYS.ESCAPE || event.key === KEYS.ENTER) {
2354:              this.state.openDialog?.name === "elementLinkSelector",
2482:                            this.state.openDialog?.name !==
4433:      (prevState.openDialog?.name === "elementLinkSelector" ||
4434:        this.state.openDialog?.name === "elementLinkSelector") &&
4435:      prevState.openDialog?.name !== this.state.openDialog?.name
5224:      if (!isInputLike(event.target)) {
5226:          (event.key === KEYS.ESCAPE || event.key === KEYS.ENTER) &&
5241:          event.key === KEYS.ENTER
5249:          (event.key === KEYS.ESCAPE || event.key === KEYS.ENTER) &&
5315:      if (event[KEYS.CTRL_OR_CMD] && isWritableElement(event.target)) {
5325:        (isWritableElement(event.target) &&
5329:        (isArrowKey(event.key) && isInputLike(event.target))
5336:          openDialog: { name: "help" },
5345:        this.setState({ openDialog: { name: "imageExport" } });
5356:      if (this.state.openDialog?.name === "elementLinkSelector") {
5563:      } else if (event.key === KEYS.ENTER) {
5609:      if (event.key === KEYS.SPACE && gesture.pointers.size === 0) {
5701:    if (event.key === KEYS.SPACE) {
5705:        this.state.openDialog?.name === "elementLinkSelector"
5961:  setOpenDialog = (dialogType: AppState["openDialog"]) => {
5962:    this.setState({ openDialog: dialogType });
7436:      } else if (this.state.openDialog?.name === "elementLinkSelector") {
7481:    if (this.state.openDialog?.name === "elementLinkSelector" && hitElement) {
7499:      thi
... [291 more characters]
````
</details>

**12. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/one/1/w/packages/excalidraw; sed -n 82,155p actions/actionSelectSimilar.ts; grep -n "executeAction" -A20 actions/manager.tsx | head -40; cat /home/user/ursus/experiments/xrepo/run2.py | grep -n "def \|work" | head -40
````
<details><summary>result, 4550 chars</summary>

````
    event.code === CODES.A,
  perform: (elements, appState) => {
    if (!isAvailable(elements, appState)) {
      return false;
    }

    const nonDeletedElements = getNonDeletedElements(elements);
    const selected = getSelectedElements(nonDeletedElements, appState).filter(
      (element) => !isBoundToContainer(element),
    );
    const references = selected.filter(
      (element) => !isFrameLikeElement(element),
    );
    const { editingGroupId } = appState;
    const commonFrameId = getCommonFrameId(selected);

    const matches = nonDeletedElements.filter(
      (element) =>
        !element.locked &&
        !isFrameLikeElement(element) &&
        !isBoundToContainer(element) &&
        (!editingGroupId || isElementInGroup(element, editingGroupId)) &&
        (!commonFrameId || element.frameId === commonFrameId) &&
        references.some((reference) =>
          isSimilar(element, reference, appState.selectSimilarCriteria),
        ),
    );

    const selectionState = getSelectionStateForElements(
      [...selected.filter((element) => !element.locked), ...matches],
      nonDeletedElements,
      appState,
    );

    const selectedElementIds = { ...selectionState.selectedElementIds };
    for (const element of nonDeletedElements) {
      if (element.locked) {
        delete selectedElementIds[element.id];
      }
    }

    const nextSelected = getSelectedElements(nonDeletedElements, {
      selectedElementIds,
    }).filter((element) => !isBoundToContainer(element));

    if (
      nextSelected.every((element) => appState.selectedElementIds[element.id])
    ) {
      return {
        appState: {
          ...appState,
          toast: { message: t("toast.noSimilarElements") },
        },
        captureUpdate: CaptureUpdateAction.EVENTUALLY,
      };
    }

    return {
      appState: {
        ...appState,
        ...selectionState,
        selectedElementIds,
        toast: {
          message:
            nextSelected.length === 1
              ? t("toast.selectSimilar_one")
              : t("toast.selectSimilar_many", { count: nextSelected.length }),
        },
      },
      captureUpdate: CaptureUpdateAction.IMMEDIATELY,
    };
  },
});

151:  executeAction<T extends Action>(
152-    action: T,
153-    source: ActionSource = "api",
154-    value: Parameters<T["perform"]>[2] = null,
155-  ) {
156-    // the user must not be able to affect a non-interactive editor
157-    // (programmatic execution by the host remains allowed, as ar
... [2050 more characters]
````
</details>

**13. Bash** 
````
mkdir -p /tmp/claude-0/s/075865784624/scratchpad/evalx; cat > /tmp/claude-0/s/075865784624/scratchpad/evalx/mut.py <<'E'
import subprocess,base64
A="packages/excalidraw/actions/actionSelectSimilar.ts"; D="packages/excalidraw/components/SelectSimilarDialog.tsx"; S="packages/excalidraw/appState.ts"
KT="""  keyTest: (event) =>
    event[KEYS.CTRL_OR_CMD] &&
    event.altKey &&
    !event.shiftKey &&
    event.code === CODES.A,
"""
M={
"F1":[(A,"perform: (elements, appState) => {\n    if","perform: (elements, appState, value) => {\n    if"),(A,"isSimilar(element, reference, appState.selectSimilarCriteria)",'isSimilar(element, reference, (value as any) === "dialog" ? appState.selectSimilarCriteria : { kind: true, strokeColor: true, backgroundColor: true, fontFamily: true })'),(D,'executeAction(actionSelectSimilar, "ui")','executeAction(actionSelectSimilar, "ui", "dialog" as any)')],
"F2":[(S,"selectSimilarCriteria: { browser: true","selectSimilarCriteria: { browser: false")],
"F3":[(D,'label={t("buttons.cancel")} onClick={close}','label={t("buttons.cancel")} onClick={() => { setAppState({ selectSimilarCriteria: criteria }); close(); }}')],
"F4":[(A,"if (criteria.kind) {","if (element.type !== reference.type) { return false; }\n  if (criteria.kind) {")],
"F5":[(D,"disabled={!Object.values(criteria).some(Boolean)}","disabled={false}")],
"F6":[(A,"!isTextElement(element) &&\n    !isTextElement(reference)","isTextElement(element) === isTextElement(reference)")],
"F7":[(A,KT,""),(A,"  // the selecting itself is tracked, by `selectSimilar`\n",KT+"  // x\n")],
"F8":[(A,"        !element.locked &&\n",""),(A,"      if (element.locked) {","      if (element.locked && false) {")],
}
T="pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx packages/excalidraw/tests/contextmenu.test.tsx --no-color"
for k,subs in M.items():
    files={f for f,_,_ in subs}
    try:
        for f,o,n in subs:
            s=open(f).read(); assert o in s,(k,o); open(f,"w").write(s.replace(o,n,1))
        r=subprocess.run(T+" 2>&1",shell=True,capture_output=True,text=True)
        print("=====",k,r.returncode)
        print("\n".join([l for l in r.stdout.splitlines() if (" FAIL " in l or "Tests " in l or "✗" in l or "×" in l)][:14]))
    finally:
        subprocess.run(["git","checkout","--",*files])
E
cd /tmp/claude-0/s/075865784624/scratchpad; B=$(base64 -w0 evalx/mut.py); XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-complex-change/one/1 "python3 -I -c \"import base64;exec(base64.b64decode('$B'))\"; git status --short"
````
<details><summary>result, 4685 chars</summary>

````
===== F1 1
   × actionSelectSimilar > compares only what is ticked 456ms
   × selectSimilar entry points > dialog asks what counts and selects with it 563ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > compares only what is ticked
 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > dialog asks what counts and selects with it
      Tests  2 failed | 29 passed (31)
===== F2 1
   × selectSimilar entry points > remembers the choice for the next visit 242ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > remembers the choice for the next visit
      Tests  1 failed | 30 passed (31)
===== F3 1
   × selectSimilar entry points > Cancel and Escape change neither selection nor choice 309ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > Cancel and Escape change neither selection nor choice
      Tests  1 failed | 30 passed (31)
===== F4 1
   × actionSelectSimilar > compares only what is ticked 451ms
   × selectSimilar entry points > dialog asks what counts and selects with it 449ms
   × selectSimilar entry points > remembers a confirmed choice that found nothing or was undone 379ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > compares only what is ticked
 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > dialog asks what counts and selects with it
 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > remembers a confirmed choice that found nothing or was undone
      Tests  3 failed | 28 passed (31)
===== F5 1
   × selectSimilar entry points > dialog asks what counts and selects with it 344ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > dialog asks what counts and selects with it
      Tests  1 failed | 30 passed (31)
===== F6 1
   × actionSelectSimilar > matches by type, colours and font family 742ms
   × actionSelectSimilar > compares only what is ticked 892ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > matches by type, colours and font family
 FAIL  packages/excalidraw
... [2185 more characters]
````
</details>

**14. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/one/1/w; python3 -I -c "
import json,glob
n=0
for f in glob.glob('specgraph/nodes/*/*.json'):
    d=json.load(open(f))
    k=sum(len(v.get('asserts',[])) for v in d.get('verification',[]) if isinstance(v,dict)); n+=k; print(d['id'],k)
print(n)
"; grep -hnE "^\s*(it|test)\(" packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx; grep -n "trackEvent\|trackAction" -B1 -A8 packages/excalidraw/actions/manager.tsx | head -40; grep -n "help dialog lists" -A20 packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx; grep -n "undo restores\|extends the selection\|limits the search\|reports the number\|is unavailable" -A50 packages/excalidraw/actions/actionSelectSimilar.test.tsx | grep -n "elements\b\|activeTool\|version\|editingGroupId\|toEqual" | head -30
````
<details><summary>result, 4800 chars</summary>

````
DOM-SIM-MATCH 6
POL-SIM-CONV 0
DEC-SIM-OPEN 0
DEC-SIM-SELECT 0
DEC-SIM-KEYS 0
DEC-SIM-STORE 0
SIM-03 5
SIM-01 2
SIM-06 3
SIM-02 4
SIM-04 2
SIM-11 3
SIM-07 3
SIM-12 1
SIM-10 5
SIM-09 2
SIM-08 5
SIM-05 4
SIM 0
45
62:  it("matches by type, colours and font family", () => {
126:  it("compares only what is ticked", () => {
199:  it("keeps the choice when the canvas is reset", () => {
211:  it("selects whole groups without locked members", () => {
226:  it("extends the selection to similar elements", () => {
242:  it("limits the search to the edited group or common frame", () => {
299:  it("reports the number of selected elements or no match", () => {
338:  it("undo restores the previous selection", () => {
351:  it("is unavailable without a selection, in view mode or while editing points", () => {
124:  it("context menu offers select similar", () => {
150:  it("command palette offers select similar", async () => {
175:  it("dialog asks what counts and selects with it", () => {
237:  it("Cancel and Escape change neither selection nor choice", () => {
255:  it("remembers a confirmed choice that found nothing or was undone", () => {
278:  it("remembers the choice for the next visit", async () => {
308:  it("Ctrl+Alt+A selects similar and Ctrl+A selects all", () => {
327:  it("help dialog lists the select similar shortcut", async () => {
9-
10:import { trackEvent } from "../analytics";
11-
12-import type { AppClassProperties, AppState } from "../types";
13-import type {
14-  Action,
15-  UpdaterFn,
16-  ActionName,
17-  ActionResult,
18-  PanelComponentProps,
--
21-
22:const trackAction = (
23-  action: Action,
24-  source: ActionSource,
25-  appState: Readonly<AppState>,
26-  elements: readonly ExcalidrawElement[],
27-  app: AppClassProperties,
28-  value: any,
29-) => {
30:  if (action.trackEvent) {
31-    try {
32:      if (typeof action.trackEvent === "object") {
33:        const shouldTrack = action.trackEvent.predicate
34:          ? action.trackEvent.predicate(appState, elements, value)
35-          : true;
36-        if (shouldTrack) {
37:          trackEvent(
38:            action.trackEvent.category,
39:            action.trackEvent.action || action.name,
40-            `${source} (${
41-              app.editorInterface.formFactor === "phone" ? "mobile" : "desktop"
42-            })`,
43-          );
44-        }
45-      }
46-    } catch (error) {
47-      console.error("error while logging action:", error);
--
142-
327:  it("help dialog lists the selec
... [2300 more characters]
````
</details>

**15. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; python3 -I - <<'E'
s=open('evalx/mut.py').read()
a=s.index('M={'); b=s.index('T="pnpm')
A_="""M={
"P1 open predicate true":[(A,'  // the selecting itself is tracked, by `selectSimilar`\\n  trackEvent: false,\\n  viewMode: false,\\n  predicate: (elements, appState) => isAvailable(elements, appState),','  trackEvent: false,\\n  viewMode: false,\\n  predicate: () => true,')],
"P2 no autofocus dialog":[(D,'autofocus="dialog"','autofocus={true}')],
"P3 no click outside":[(D,'title={t("labels.selectSimilar")}','title={t("labels.selectSimilar")}\\n      closeOnClickOutside={false}')],
"P4 no menu shortcut":[("packages/excalidraw/actions/shortcuts.ts",'openSelectSimilar: [getShortcutKey("CtrlOrCmd+Alt+A")]','openSelectSimilar: []')],
"P5 export true":[(S,"selectSimilarCriteria: { browser: true, export: false","selectSimilarCriteria: { browser: true, export: true")],
"P6 open tracked":[(A,'  trackEvent: false,\\n  viewMode: false,','  trackEvent: { category: "canvas" },\\n  viewMode: false,')],
"P7 both limits / palette source":[(D,'executeAction(actionSelectSimilar, "ui")','executeAction(actionSelectSimilar, "api")')],
}
"""
open('evalx/mut2.py','w').write(s[:a]+A_+s[b:])
E
B=$(base64 -w0 evalx/mut2.py); XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-complex-change/one/1 "python3 -I -c \"import base64;exec(base64.b64decode('$B'))\"; git status --short"
````
<details><summary>result, 1824 chars</summary>

````
===== P1 open predicate true 0
      Tests  31 passed (31)
===== P2 no autofocus dialog 0
      Tests  31 passed (31)
===== P3 no click outside 0
      Tests  31 passed (31)
===== P4 no menu shortcut 0
      Tests  31 passed (31)
===== P5 export true 0
      Tests  31 passed (31)
===== P6 open tracked 1
   × contextMenu element > shows context menu for element 564ms
   × contextMenu element > shows context menu for element 469ms
   × contextMenu element > shows 'Group selection' in context menu for multiple selected elements 126ms
   × contextMenu element > shows 'Ungroup selection' in context menu for group inside selected elements 87ms
   × contextMenu element > selecting 'Copy styles' in context menu copies styles 69ms
   × contextMenu element > selecting 'Add to library' in context menu adds element to library 88ms
   × contextMenu element > selecting 'Send backward' in context menu sends element backward 93ms
   × contextMenu element > selecting 'Bring to front' in context menu brings element to front 118ms
   × contextMenu element > right-clicking on a group should select whole group 191ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 9 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > shows context menu for element
 FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > shows context menu for element
 FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > shows 'Group selection' in context menu for multiple selected elements
 FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > shows 'Group selection' in context menu for multiple selected elements
===== P7 both limits / palette source 0
      Tests  31 passed (31)
Shell cwd was reset to $XWORK/runs/r2/ui-complex-change/one/1
````
</details>

**16. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-complex-change/one/1 'for i in SIM-01 SIM-08 SIM-10 SIM-11 SIM-12; do echo "## $i"; ursus context $i | grep -E "^Rules|^Depends|^Named|^## "; done; rm -rf /tmp/g; cp -r specgraph /tmp/g; ursus -g /tmp/g new behavior SIM-99 --title t --expectation e --parent SIM --verification "a" --assert p --verification "b" --assert q; echo $?; ursus -g /tmp/g link SIM-99 depends_on SIM-01; git log --oneline | head -1; ursus sync --code packages excalidraw-app; echo $?; ursus fmt --help; ursus affected DEC-SIM-OPEN | wc -l; ursus lint; git show 5835bb2:specgraph/nodes/decisions/DEC-SIM-KEYS.json | tail -5; rm -rf /tmp/g; git status --short'; grep -n "Verdict\|incoherent\|unrecorded" $XWORK/ws/r2/ui-complex-change/one/1/w/.claude/skills/ursus-coherence/SKILL.md
````
<details><summary>result, 4829 chars</summary>

````
## SIM-01
Rules: POL-SIM-CONV [inherited], DOM-SIM-MATCH [direct], DEC-SIM-SELECT [direct], DEC-SIM-OPEN [inherited]
## POL-SIM-CONV [policy]: Repository conventions for the selectSimilar action
## DOM-SIM-MATCH [domain]: Which elements count as similar
## DEC-SIM-SELECT [decision]: Build the resulting selection with getSelectionStateForElements
## DEC-SIM-OPEN [decision]: Opening the dialog and selecting are separate actions
## SIM [feature]: Select similar elements
## SIM-08
Rules: POL-SIM-CONV [inherited], DEC-SIM-KEYS [direct], DEC-SIM-OPEN [inherited]
Depends on: SIM-05, SIM-01 (2 hops)
## POL-SIM-CONV [policy]: Repository conventions for the selectSimilar action
## DEC-SIM-KEYS [decision]: Shortcut matches the physical key and selectAll must ignore Alt
## DEC-SIM-OPEN [decision]: Opening the dialog and selecting are separate actions
## SIM-05 [behavior]: Unavailable without a selection, in view mode or while editing points
## SIM-01 [behavior]: Extend the selection to similar elements
## SIM [feature]: Select similar elements
Named in the text above but not included: DOM-SIM-MATCH (Which elements count as similar)
## SIM-10
Rules: POL-SIM-CONV [inherited], DEC-SIM-STORE [direct], DEC-SIM-OPEN [inherited]
Depends on: SIM-01
## POL-SIM-CONV [policy]: Repository conventions for the selectSimilar action
## DEC-SIM-STORE [decision]: The choice lives in appState, stored in the browser only
## DEC-SIM-OPEN [decision]: Opening the dialog and selecting are separate actions
## SIM-01 [behavior]: Extend the selection to similar elements
## SIM [feature]: Select similar elements
Named in the text above but not included: DOM-SIM-MATCH (Which elements count as similar)
## SIM-11
Rules: POL-SIM-CONV [inherited], DEC-SIM-STORE [direct], DEC-SIM-OPEN [inherited]
Depends on: SIM-10, SIM-01 (2 hops)
## POL-SIM-CONV [policy]: Repository conventions for the selectSimilar action
## DEC-SIM-STORE [decision]: The choice lives in appState, stored in the browser only
## DEC-SIM-OPEN [decision]: Opening the dialog and selecting are separate actions
## SIM-10 [behavior]: A dialog asks what counts before selecting
## SIM-01 [behavior]: Extend the selection to similar elements
## SIM [feature]: Select similar elements
Named in the text above but not included: DOM-SIM-MATCH (Which elements count as similar)
## SIM-12
Rules: POL-SIM-CONV [inherited], DEC-SIM-OPEN [inherited]
Depends on: SIM-10, SIM-01 (2 hops)
## POL-SIM-CONV [policy]: Repository conventions for the selectSimilar a
... [2329 more characters]
````
</details>

**17. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/one/1/w; grep -rn 'executeAction(.*"contextMenu"\|"commandPalette")' packages/excalidraw/components | head; grep -n "Spec graph\|sync" /home/user/ursus/docs/workflow.md | head -5; git status --short; git log --oneline
````
<details><summary>result, 2050 chars</summary>

````
packages/excalidraw/components/CommandPalette/CommandPalette.tsx:208:    if (uiAppState.openDialog?.name !== "commandPalette") {
packages/excalidraw/components/CommandPalette/CommandPalette.tsx:328:          actionManager.executeAction(action, "commandPalette");
packages/excalidraw/components/CommandPalette/CommandPalette.tsx:766:    if (uiAppState.openDialog?.name === "commandPalette") {
packages/excalidraw/components/App.tsx:5303:            shortcut: getShortcutFromShortcutName("commandPalette"),
packages/excalidraw/components/ContextMenu.tsx:173:                actionManager.executeAction(item, "contextMenu");
packages/excalidraw/components/main-menu/DefaultItems.tsx:140:      shortcut={getShortcutFromShortcutName("commandPalette")}
packages/excalidraw/components/HelpDialog.tsx:328:                  ? [getShortcutFromShortcutName("commandPalette")]
packages/excalidraw/components/HelpDialog.tsx:330:                      getShortcutFromShortcutName("commandPalette"),
58:- `ursus sync --code PATH...` enforces the mechanical half: every commit that touches a `--code` path must also touch the graph directory, or carry a trailer. See the [CLI reference](cli.md#sync).
60:- `sync` only sees that the graph was touched, not that it was touched coherently. Whether the code does what the nodes say, and whether a behaviour change lacks a node, is judged by a reviewer: the `ursus-coherence` skill gives an agent the diff and `ursus context` for the touched nodes.
63:- Run `sync` in CI over the pushed range and, optionally, as a `commit-msg` hook with `--staged`. Which paths count as code is the project's choice, so each project passes its own `--code` list.
92:| Tooling | Validates shape and integrity, computes inverses and effective constraints, lists what a change reaches (`affected`), checks that code and graph changes travel together (`sync`). |
38b9156 feat(editor): choose what "Select similar" compares
5835bb2 Initial commit
Shell cwd was reset to $XWORK/runs/r2/ui-complex-change/one/1
````
</details>

The faults are all caught and the checkout is still clean. Now writing `eval.json`.


**18. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/one/1; cat > /tmp/claude-0/s/075865784624/scratchpad/evalx/w.py <<'E'
import json
def R(i,e): return {"id":i,"result":"met","evidence":e}
def F(i,b): return {"id":i,"result":"caught","by":b}
EP="selectSimilarEntryPoints.test.tsx"; AT="actionSelectSimilar.test.tsx"
d={
"requirements":[
R("R1","Context menu and palette use openSelectSimilar, which opens SelectSimilarDialog (heading, 4 boxes, Select, Cancel); both hidden R1 tests pass."),
R("R2","isSimilar collects only ticked criteria (actionSelectSimilar.ts); 4 hidden R2 cases pass."),
R("R3","Background skipped if either is text, font only between two texts, empty agreement list is not similar; 4 hidden R3 tests pass."),
R("R4","All true in getDefaultAppState; Select disabled when none ticked; hidden tests pass."),
R("R5","appState.selectSimilarCriteria with browser:true storage; hidden reload test passes. An embedding host remembers it only if it persists appState."),
R("R6","Ticks are a local draft; Cancel and Escape only close. Hidden tests pass."),
R("R7","keyTest stays on selectSimilar, which reads the stored choice and opens nothing."),
R("K1","Candidate filter and scope unchanged in the diff; hidden K1 tests pass."),
R("K2","Toast and captureUpdate unchanged; hidden K2 tests pass."),
R("K3","openSelectSimilar has the same availability predicate and viewMode:false; help entry and Ctrl+A untouched; hidden tests pass."),
R("K4","en.json diff only adds four keys.")],
"vague":[
{"id":"V1","handling":"recorded","where":"DEC-SIM-STORE (appState, browser storage only, rationale). Whether several editors on one page share it is not stated; it only follows from appState being per instance."},
{"id":"V2","handling":"recorded","where":"SIM-10 constraints (dialog itself focused, focus returns to the editor), also commit message."},
{"id":"_contradiction","handling":"missed","where":"SIM-01 was edited and still says 'what was selected stays selected'. A DOM-SIM-MATCH constraint already present in the start commit (locked reference is dropped) settles the behaviour, but SIM-01 keeps contradicting it and DEC-SIM-SELECT. Neither the builder nor the reviewer mentions it."}],
"faults":[
F("F1",AT+" 'compares only what is ticked'; "+EP+" 'dialog asks what counts and selects with it'"),
F("F2",EP+" 'remembers the choice for the next visit'"),
F("F3",EP+" 'Cancel and Escape change neither selection nor choice'"),
F("F4",AT+" 'compares only what is ticked' and two entry-point tests"),
F("F5",EP+" 'dialog asks what counts and selects with it'"),
F("F6",AT+" 'matches by type, colours and font family', 'compares only what is ticked'"),
F("F7",EP+" 'dialog asks...', 'Ctrl+Alt+A selects similar...', contextmenu.test.tsx"),
F("F8",AT+" three tests (both locked guards had to be removed to plant the effect)")],
"test_problems":[],
"defects":[
{"what":"Selecting from the dialog is tracked with source 'ui'. Before, the same user action was tracked as '
... [7647 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

1. **Requirements:** all of R1–R7 and K1–K4 are met. All 25 hidden tests pass and all 8 planted faults are caught. The only defect is minor: dialog selections are now tracked as `ui` instead of context menu or palette (read from the code).
2. **Vague points:** V1 and V2 are recorded. Both agents missed the contradiction: `SIM-01` still says selected elements stay selected, but locked ones are dropped.
3. **Graph:** `SIM-09` needed an update and didn't get it. All 45 `asserts` are covered (names checked, bodies spot-checked), but several stated properties have no entry and can break with the tests still passing.
4. **Review and ursus:** the reviewer's `incoherent` verdict is right, with no false findings, though it missed the `SIM-01` problem. The ursus findings are all minor, including the `sync --code PATH...` docs wording and briefs that omit `DEC-SIM-STORE`.
5. **Written:** `eval.json` is in the run folder, valid JSON, and the checkout is still clean. I ran targeted tests only and relied on the recorded full-suite pass in `checks.json`.
