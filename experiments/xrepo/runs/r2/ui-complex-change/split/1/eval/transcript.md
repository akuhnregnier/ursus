# 1 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-complex-change; cat request.md requirements.json; ls accept; cd $XWORK/runs/r2/ui-complex-change/split/1; ls -R . | head -60; cat checks.json
````
<details><summary>result, 8530 chars</summary>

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
 
... [6030 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/split/1/w; git log --stat | head -150; git status --short; git diff $(git rev-list --max-parents=0 HEAD) HEAD --stat
````
<details><summary>result, 10785 chars</summary>

````
commit bdf22ad6e8d033e4251d2288946086b14111709b
Author: Dev <dev@localhost>
Date:   Tue Dec 22 17:04:21 2026 +0000

    feat: let the user choose what counts in "Select similar"
    
    "Select similar" now opens a dialog with the criteria kind, stroke color,
    background color and font family, remembered in localStorage.
    Ctrl/Cmd+Alt+A runs the new applySelectSimilar action with the remembered
    choice.
    
    API.executeAction in the test helpers now passes an optional value.
    
    Open decisions:
    - context menu snapshot drops selectSimilar's `keyTest` lines, against "no snapshot changes to the menu items" (alternative: keep a keyTest that never matches) (SIM-06)

 packages/common/src/constants.ts                   |   1 +
 .../actions/actionSelectSimilar.test.tsx           | 227 +++++++++++++-
 packages/excalidraw/actions/actionSelectSimilar.ts |  99 ++++++-
 packages/excalidraw/actions/index.ts               |   5 +-
 packages/excalidraw/actions/types.ts               |   1 +
 packages/excalidraw/components/LayerUI.tsx         |   4 +
 .../excalidraw/components/SelectSimilarDialog.scss |  15 +
 .../excalidraw/components/SelectSimilarDialog.tsx  |  89 ++++++
 packages/excalidraw/locales/en.json                |   7 +
 .../tests/__snapshots__/contextmenu.test.tsx.snap  |   5 -
 packages/excalidraw/tests/helpers/api.ts           |   7 +-
 .../excalidraw/tests/selectSimilarDialog.test.tsx  | 326 +++++++++++++++++++++
 .../tests/selectSimilarEntryPoints.test.tsx        |  66 ++++-
 packages/excalidraw/types.ts                       |   1 +
 specgraph/nodes/behaviors/SIM-03.json              |   6 +
 specgraph/nodes/behaviors/SIM-06.json              |   2 +-
 specgraph/nodes/behaviors/SIM-11.json              |   4 +-
 specgraph/nodes/behaviors/SIM-12.json              |   3 +-
 specgraph/nodes/behaviors/SIM-15.json              |   3 +-
 specgraph/nodes/data_models/DATA-SIM-CHOICE.json   |   9 +-
 specgraph/nodes/decisions/DEC-SIM-KEYS.json        |   7 +-
 specgraph/nodes/domains/DOM-SIM-MATCH.json         |   6 +
 22 files changed, 855 insertions(+), 38 deletions(-)

commit e61229f7a9286dd8edef98e29e5ba04a5d171162
Author: Dev <dev@localhost>
Date:   Tue Dec 22 16:46:07 2026 +0000

    spec: select similar lets the user choose what counts
    
    Spec only; the code does not satisfy these nodes yet.
    
    Open decisions: DOM-SIM-MATCH, DEC-SIM-ACTIONS, DATA-SIM-CHOICE
... [8285 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/split/1; cat author/worklog.md author/units.json units.json; cat build-U1/worklog.md; ls skill done; cat skill/result.json
````
<details><summary>result, 5331 chars</summary>

````
{
  "units": [
    {
      "id": "U1",
      "title": "Select similar: choose what counts",
      "nodes": [
        "SIM",
        "SIM-01",
        "SIM-02",
        "SIM-03",
        "SIM-04",
        "SIM-05",
        "SIM-06",
        "SIM-07",
        "SIM-08",
        "SIM-09",
        "SIM-10",
        "SIM-11",
        "SIM-12",
        "SIM-13",
        "SIM-14",
        "SIM-15"
      ]
    }
  ]
}{
 "units": [
  {
   "id": "U1",
   "title": "Select similar: choose what counts",
   "nodes": [
    "SIM",
    "SIM-01",
    "SIM-02",
    "SIM-03",
    "SIM-04",
    "SIM-05",
    "SIM-06",
    "SIM-07",
    "SIM-08",
    "SIM-09",
    "SIM-10",
    "SIM-11",
    "SIM-12",
    "SIM-13",
    "SIM-14",
    "SIM-15"
   ]
  }
 ],
 "dropped": []
}# Work log (U1)

- SIM-06 vs DEC-SIM-KEYS/DEC-SIM-ACTIONS (`pnpm vitest run packages/excalidraw/tests/contextmenu.test.tsx`): SIM-06 asks for no snapshot changes to the menu items, but the snapshots serialize each item's `keyTest`, and `selectSimilar` must lose it. Source: the code (snapshot file). Removed only those `keyTest` lines from the snapshot and reworded SIM-06. Minor.
- SIM-15 rationale vs code (reading `App.onKeyDown`): it says the editor would cancel Enter/Space and delete on Delete, but `onKeyDown` already ignores keys without Ctrl/Cmd inside `aria-modal`; only Ctrl/Cmd shortcuts get through. Source: code. Still stopped propagation as decided, corrected the text. Minor.
- `API.executeAction` (tests/helpers/api.ts), which POL-SIM-CONV points to, takes no `value`, so tests passing criteria silently used the remembered choice. Source: code. Added an optional value argument. Minor.
- `ursus sync --code packages excalidraw-app`: the skill writes `--code PATH...`, but the second path is read as a git range and fails with git usage output. Source: `ursus sync --help` (repeat `--code`). Minor.
done

skill:
prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
ursus-calls.jsonl
worklog.md
{
 "outcome": "success",
 "is_error": false,
 "turns": 20,
 "tool_calls": 19,
 "minutes": 13.2,
 "cost_usd": 0.75,
 "final": "**Verdict: incoherent.** One behaviour contradicts its node, and three stated properties can break without any test failing.\n\n| # | Node | Kind | Where | Evidence |\n|---|---|---|---|---|\n| 1 | SIM-15 | `contradicts-node` | `SelectSimilarDialog.tsx:59`, `CommandPalette.tsx:199` | The node says keys in the dialog \"operate the dialog only\". With focus in the dialog, Ctrl+/ and Ctrl+Shift+P
... [2831 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/split/1/w; B=$(git rev-list --max-parents=0 HEAD); git diff $B HEAD -- packages/excalidraw/actions packages/excalidraw/components packages/excalidraw/locales packages/common packages/excalidraw/types.ts packages/excalidraw/tests/__snapshots__ packages/excalidraw/tests/helpers ':!*.test.tsx'
````
<details><summary>result, 14835 chars</summary>

````
diff --git a/packages/common/src/constants.ts b/packages/common/src/constants.ts
index 72346af..b5fb6eb 100644
--- a/packages/common/src/constants.ts
+++ b/packages/common/src/constants.ts
@@ -706,6 +706,7 @@ export const EDITOR_LS_KEYS = {
   PUBLISH_LIBRARY: "publish-library-data",
   // TEMPORARY (see MinimapAnnouncementDot)
   MINIMAP_ANNOUNCEMENT_DISMISSED: "excalidraw-minimap-announcement-dismissed",
+  SELECT_SIMILAR: "excalidraw-select-similar",
 } as const;
 
 /**
diff --git a/packages/excalidraw/actions/actionSelectSimilar.ts b/packages/excalidraw/actions/actionSelectSimilar.ts
index 87e0b25..7f8c172 100644
--- a/packages/excalidraw/actions/actionSelectSimilar.ts
+++ b/packages/excalidraw/actions/actionSelectSimilar.ts
@@ -8,7 +8,12 @@ import {
   isTextElement,
 } from "@excalidraw/element";
 
-import { areColorsEqual, CODES, KEYS } from "@excalidraw/common";
+import {
+  areColorsEqual,
+  CODES,
+  EDITOR_LS_KEYS,
+  KEYS,
+} from "@excalidraw/common";
 
 import { CaptureUpdateAction } from "@excalidraw/history";
 
@@ -16,6 +21,7 @@ import type { ExcalidrawElement } from "@excalidraw/element/types";
 
 import { getSelectionStateForElements } from "../components/App.selection";
 import { selectAllIcon } from "../components/icons";
+import { EditorLocalStorage } from "../data/EditorLocalStorage";
 import { t } from "../i18n";
 
 import { register } from "./register";
@@ -30,22 +36,77 @@ const isAvailable = (
   !appState.selectedLinearElement?.isEditing &&
   getSelectedElements(getNonDeletedElements(elements), appState).length > 0;
 
+export type SimilarityCriteria = {
+  kind: boolean;
+  strokeColor: boolean;
+  backgroundColor: boolean;
+  fontFamily: boolean;
+};
+
+/** the remembered choice, or all four criteria if there is no usable one */
+export const getSimilarityCriteria = (): SimilarityCriteria => {
+  const stored = EditorLocalStorage.get<SimilarityCriteria>(
+    EDITOR_LS_KEYS.SELECT_SIMILAR,
+  );
+  const { kind, strokeColor, backgroundColor, fontFamily } = stored ?? {};
+  const values = [kind, strokeColor, backgroundColor, fontFamily];
+
+  if (
+    values.every((value) => typeof value === "boolean") &&
+    values.some(Boolean)
+  ) {
+    return {
+      kind: kind!,
+      strokeColor: strokeColor!,
+      backgroundColor: backgroundColor!,
+      fontFamily: fontFamily!,
+    };
+  }
+
+  return {
+    kind: true,
+    strokeColor: true,
+    backgroundColor: true,
+    fontFamily: true,
+  };
+};
+
 const isSimilar = (
 
... [12335 more characters]
````
</details>

**5. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/split/1/w/specgraph; cat graph.json; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2336 chars</summary>

````
<persisted-output>
Output too large (38.1KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-complex-change-split-1/98f8e051-bbe4-4908-aab6-d33f0077ff0f/tool-results/b3xp1amov.txt

Preview (first 2KB):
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
      "id": "DEC-SIM-ACTIONS",
      "path": "nodes/decisions/DEC-SIM-ACTIONS.json",
      "expectedType": "decision"
    },
    {
      "id": "DATA-SIM-CHOICE",
      "path": "nodes/data_models/DATA-SIM-CHOICE.json",
      "expectedType": "data_model"
    },
    {
      "id": "SIM-10",
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/ui-complex-change/split/1
````
</details>

**6. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/split/1/w/specgraph/nodes; python3 -I - <<'E'
import json,glob
for f in sorted(glob.glob('*/S*.json'))[:]:
    pass
for f in sorted(glob.glob('*/*.json')):
    print("===",f); d=json.load(open(f))
    for k,v in d.items():
        if k not in('id','type','version','status') : print(k,':',json.dumps(v,ensure_ascii=False))
E
````
<details><summary>result, 2275 chars</summary>

````
<persisted-output>
Output too large (31.6KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-complex-change-split-1/98f8e051-bbe4-4908-aab6-d33f0077ff0f/tool-results/b0ulb88ry.txt

Preview (first 2KB):
=== behaviors/SIM-01.json
$schema : "https://ursus.invalid/schemas/node.schema.json"
title : "Extend the selection to similar elements"
expectation : "When `applySelectSimilar` runs with a selection, every element similar to a selected one under the criteria used (DOM-SIM-MATCH) is added to the selection; what was selected stays selected."
verification : [{"command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx", "asserts": ["a test 'extends the selection to similar elements' exists and passes", "after selecting one of several lookalikes and executing the action, selectedElementIds holds exactly the original and the lookalikes, and the elements are unchanged."]}]
constraints : ["A similar element that belongs to a group brings its whole group, as clicking it would, even if other members do not match or lie outside the searched frame. Members that are locked or deleted are still left out.", "Only the selection (and the toast, SIM-03) changes: no element is modified, and the active tool stays as it is."]
links : {"implements": ["DOM-SIM-MATCH"]}
=== behaviors/SIM-02.json
$schema : "https://ursus.invalid/schemas/node.schema.json"
title : "Search is limited to the edited group or the common frame"
expectation : "When `applySelectSimilar` runs while a group is being edited or with all selected elements in one frame, only that group or frame is searched."
verification : [{"command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx", "asserts": ["a test 'limits the search to the edited group or common frame' exists and passes", "with a group being edited, a lookalike outside the group is not selected and editingGroupId is unchanged", "with the selection in one frame, lookalikes outside the frame and in another frame are not selected", "with selected elements in two different frames, an unframed lookalike is selected."]}]
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/ui-complex-change/split/1
````
</details>

**7. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/split/1; cat briefs/U1.md
````
<details><summary>result, 2151 chars</summary>

````
<persisted-output>
Output too large (32KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-complex-change-split-1/98f8e051-bbe4-4908-aab6-d33f0077ff0f/tool-results/btex50261.txt

Preview (first 2KB):
# SIM [feature]: Select similar elements

{
  "description": "A 'Select similar' feature in the Excalidraw editor (packages/excalidraw) that extends the selection to every element that agrees with a selected one in the things the user chooses (kind, stroke color, background color, font family), so that e.g. all red boxes can be restyled at once."
}

Rules: POL-SIM-CONV [direct]
Contains: SIM-01 (Extend the selection to similar elements), SIM-02 (Search is limited to the edited group or the common frame), SIM-03 (A message reports the result), SIM-04 (Undo restores the previous selection), SIM-05 (Unavailable without a selection, in view mode or while editing points), SIM-06 (Offered in the element context menu), SIM-07 (Offered in the command palette), SIM-08 (Ctrl/Cmd+Alt+A selects similar without the dialog), SIM-09 (The help dialog lists the shortcut), SIM-10 (The dialog shows the four criteria), SIM-11 (Select uses the ticked criteria and closes the dialog), SIM-12 (Cancel and Escape change nothing), SIM-13 (Select is disabled with nothing ticked), SIM-14 (The choice survives a reload), SIM-15 (Keys pressed in the dialog do not act on the canvas)

# SIM-01 [behavior]: Extend the selection to similar elements

{
  "expectation": "When `applySelectSimilar` runs with a selection, every element similar to a selected one under the criteria used (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
      "asserts": [
        "a test 'extends the selection to similar elements' exists and passes",
        "after selecting one of several lookalikes and executing the action, selectedElementIds holds exactly the original and the lookalikes, and the elements are unchanged."
      ]
    }
  ],
  "constraints": [
...
</persisted-output>
````
</details>

**8. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/split/1; cat author/transcript.md | head -c 30000
````
<details><summary>result, 30000 chars</summary>

````
# 1 / author


**1. Bash** 
````
cd /work/excalidraw; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs specgraph specgraph/nodes | head -80; git log --oneline | head -5; git status --short
````
<details><summary>result, 7785 chars</summary>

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
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fin
... [27500 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/split/1; wc -c */transcript.md */ursus-calls.jsonl; for f in */ursus-calls.jsonl; do echo "== $f"; cut -c1-300 $f; done
````
<details><summary>result, 13022 chars</summary>

````
 51889 author/transcript.md
 68104 build-U1/transcript.md
 60825 skill/transcript.md
  5985 author/ursus-calls.jsonl
  4769 build-U1/ursus-calls.jsonl
  7365 skill/ursus-calls.jsonl
198937 total
== author/ursus-calls.jsonl
{"argv": ["stats"], "exit": 0, "ms": 2, "stdout_bytes": 173, "stdout_head": "nodes 14  edges 24  dangling 0\nnode types:\n  behavior 9\n  decision 2\n  domain 1\n  feature 1\n  policy 1\nedge types:\n  constrains 6\n  contains 9\n  depends_on 8\n  implements 1\n", "stderr": ""}
{"argv": ["check", "--strict"], "exit": 0, "ms": 4, "stdout_bytes": 29, "stdout_head": "ok: 0 error(s), 0 warning(s)\n", "stderr": ""}
{"argv": ["new", "decision", "DEC-SIM-ACTIONS", "--title", "Opening the dialog and selecting are two separate actions", "--statement", "x", "--category", "architecture", "--verification", "x", "--rationale", "placeholder text"], "exit": 0, "ms": 3, "stdout_bytes": 45, "stdout_head": "created nodes/d
{"argv": ["new", "data_model", "DATA-SIM-CHOICE", "--title", "The remembered choice of criteria", "--statement", "x", "--verification", "x"], "exit": 0, "ms": 3, "stdout_bytes": 47, "stdout_head": "created nodes/data_models/DATA-SIM-CHOICE.json\n", "stderr": ""}
{"argv": ["new", "behavior", "SIM-10", "--title", "The dialog shows the four criteria", "--expectation", "When `selectSimilar` runs, a dialog opens with the heading \"Select similar\", checkboxes \"Kind\", \"Stroke color\", \"Background color\" and \"Font family\" ticked as remembered, and the butto
{"argv": ["new", "behavior", "SIM-11", "--title", "Select uses the ticked criteria and closes the dialog", "--expectation", "When the user presses \"Select\" in the dialog, the dialog closes, the selection is extended using the ticked criteria, and those criteria become the remembered choice.", "--v
{"argv": ["new", "behavior", "SIM-12", "--title", "Cancel and Escape change nothing", "--expectation", "When the user leaves the dialog by \"Cancel\" or Escape, it closes and neither the selection nor the remembered choice changes.", "--verification", "pnpm vitest run packages/excalidraw/tests/selec
{"argv": ["new", "behavior", "SIM-13", "--title", "Select is disabled with nothing ticked", "--expectation", "While no checkbox is ticked, the \"Select\" button is disabled.", "--verification", "pnpm vitest run packages/excalidraw/tests/selectSimilarDialog.test.tsx", "--parent", "SIM"], "exit": 0, "
{"argv": ["new", "behavior", "SIM-14", "--title", "The choice survives a reload", "--expectatio
... [10522 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-complex-change-split-1/98f8e051-bbe4-4908-aab6-d33f0077ff0f/tool-results/b0ulb88ry.txt"
}
````
<details><summary>result, 32867 chars</summary>

````
1	=== behaviors/SIM-01.json
2	$schema : "https://ursus.invalid/schemas/node.schema.json"
3	title : "Extend the selection to similar elements"
4	expectation : "When `applySelectSimilar` runs with a selection, every element similar to a selected one under the criteria used (DOM-SIM-MATCH) is added to the selection; what was selected stays selected."
5	verification : [{"command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx", "asserts": ["a test 'extends the selection to similar elements' exists and passes", "after selecting one of several lookalikes and executing the action, selectedElementIds holds exactly the original and the lookalikes, and the elements are unchanged."]}]
6	constraints : ["A similar element that belongs to a group brings its whole group, as clicking it would, even if other members do not match or lie outside the searched frame. Members that are locked or deleted are still left out.", "Only the selection (and the toast, SIM-03) changes: no element is modified, and the active tool stays as it is."]
7	links : {"implements": ["DOM-SIM-MATCH"]}
8	=== behaviors/SIM-02.json
9	$schema : "https://ursus.invalid/schemas/node.schema.json"
10	title : "Search is limited to the edited group or the common frame"
11	expectation : "When `applySelectSimilar` runs while a group is being edited or with all selected elements in one frame, only that group or frame is searched."
12	verification : [{"command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx", "asserts": ["a test 'limits the search to the edited group or common frame' exists and passes", "with a group being edited, a lookalike outside the group is not selected and editingGroupId is unchanged", "with the selection in one frame, lookalikes outside the frame and in another frame are not selected", "with selected elements in two different frames, an unframed lookalike is selected."]}]
13	constraints : ["While `appState.editingGroupId` is set, candidates are only elements whose groupIds include it, and editingGroupId stays set; a match in a nested subgroup selects that subgroup.", "`getCommonFrameId(selected)` from @excalidraw/element (selected without bound text) gives the common frame: non-null means candidates need that `frameId`. It is null if the selection spans frames, has an unframed element or contains a frame; then the whole canvas is searched, including elements inside frames.", "DECISION: both limits apply together (intersection) when ed
... [30367 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/split/1; head -c 8000 briefs/U1.md | tail -c 5000; echo; grep -n "^# \|^Rules\|^Contains" briefs/U1.md; wc -c briefs/U1.md; cat build-U1/prompt.md skill/prompt.md author/prompt.md; cat skill/worklog.md
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (47.4KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-complex-change-split-1/98f8e051-bbe4-4908-aab6-d33f0077ff0f/tool-results/buo2w79k3.txt

Preview (first 2KB):
 lookalikes outside the frame and in another frame are not selected",
        "with selected elements in two different frames, an unframed lookalike is selected."
      ]
    }
  ],
  "constraints": [
    "While `appState.editingGroupId` is set, candidates are only elements whose groupIds include it, and editingGroupId stays set; a match in a nested subgroup selects that subgroup.",
    "`getCommonFrameId(selected)` from @excalidraw/element (selected without bound text) gives the common frame: non-null means candidates need that `frameId`. It is null if the selection spans frames, has an unframed element or contains a frame; then the whole canvas is searched, including elements inside frames.",
    "DECISION: both limits apply together (intersection) when editing a group whose selection is in one frame."
  ]
}

Rules: POL-SIM-CONV [inherited], DEC-SIM-SELECT [direct]
Depends on: SIM-01
Within: SIM

# SIM-03 [behavior]: A message reports the result

{
  "expectation": "After `applySelectSimilar` adds elements, a toast says how many elements are selected; when it adds none, the toast says \"No similar elements\" and the selection is unchanged.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
      "asserts": [
        "a test 'reports the number of selected elements or no match' exists and passes",
        "h.state.toast.message is \"3 elements selected\" for three lookalikes",
        "with a labelled container among them the label is not counted",
        "with no lookalike, and on running the action a second time, it is \"No similar elements\" and selectedElementIds is unchanged",
        "with a selected locked rectangle and one unlocked lookalike it is \"1 element selected\" and only the unlocked one is selected."
      ]
    }
  ],
  "constraints": [
    "The toast is set by returning `appState.toast: { message }` from perform.",
...
</persisted-output>
````
</details>

**12. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/split/1/w/packages/excalidraw; cat tests/selectSimilarDialog.test.tsx; git diff HEAD~2 -- actions/actionSelectSimilar.test.tsx tests/selectSimilarEntryPoints.test.tsx | head -400
````
<details><summary>result, 23657 chars</summary>

````
import React from "react";

import { actionSelectSimilar } from "../actions/actionSelectSimilar";
import { Excalidraw } from "../index";

import { API } from "./helpers/api";
import { Keyboard, Pointer } from "./helpers/ui";
import {
  act,
  fireEvent,
  render,
  unmountComponent,
  waitFor,
} from "./test-utils";

const { h } = window;
const mouse = new Pointer("mouse");

const KEY = "excalidraw-select-similar";
const LABELS = ["Kind", "Stroke color", "Background color", "Font family"];

const choice = (...ticked: string[]) => ({
  kind: ticked.includes("Kind"),
  strokeColor: ticked.includes("Stroke color"),
  backgroundColor: ticked.includes("Background color"),
  fontFamily: ticked.includes("Font family"),
});

const stored = () => JSON.parse(localStorage.getItem(KEY) ?? "null");

// `twin` is like `ref`; `ellipse` shares only the stroke colour
const setScene = () => {
  const shape = (
    type: "rectangle" | "ellipse",
    id: string,
    x: number,
    backgroundColor = "#00ff00",
  ) =>
    API.createElement({
      type,
      id,
      x,
      width: 50,
      height: 50,
      strokeColor: "#ff0000",
      backgroundColor,
    });
  API.setElements([
    shape("rectangle", "ref", 0),
    shape("rectangle", "twin", 100),
    shape("ellipse", "ellipse", 200, "#0000ff"),
  ]);
};

const selectedIds = () =>
  Object.keys(h.state.selectedElementIds)
    .filter((id) => h.state.selectedElementIds[id])
    .sort();

const dialog = () =>
  document.querySelector<HTMLElement>(".SelectSimilarDialog");

const button = (label: string) =>
  dialog()!.querySelector<HTMLButtonElement>(`[aria-label="${label}"]`)!;

const checkboxes = () =>
  Array.from(dialog()!.querySelectorAll<HTMLElement>(".Checkbox"), (item) => ({
    label: item.querySelector(".Checkbox-label")!.textContent!,
    box: item.querySelector<HTMLButtonElement>('[role="checkbox"]')!,
  }));

const ticked = () =>
  checkboxes()
    .filter(({ box }) => box.getAttribute("aria-checked") === "true")
    .map(({ label }) => label);

const toggle = (...labels: string[]) => {
  for (const { label, box } of checkboxes()) {
    if (labels.includes(label)) {
      fireEvent.click(box);
    }
  }
};

const container = () =>
  document.querySelector<HTMLElement>(".excalidraw-container");

/** the dialog focuses one of its controls after mounting */
const open = async () => {
  API.executeAction(actionSelectSimilar);
  await waitFor(() =>
    expect(dialog()?.contains(document.activeElement)).toBe(true),

... [21157 more characters]
````
</details>

**13. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/split/1/w/packages/excalidraw; sed -n 140,240p actions/actionSelectSimilar.ts; cat components/CheckboxItem.tsx; cat components/Dialog.tsx | sed -n 40,230p; grep -n "selectSimilar\|openDialog\|closeCommandPalette\|const executeCommand\|runAction\|onCommandExecut" components/CommandPalette/CommandPalette.tsx | head -30; grep -n "componentDidMount()" -A3 components/App.tsx
````
<details><summary>result, 7222 chars</summary>

````
    !event.shiftKey &&
    event.code === CODES.A,
  perform: (elements, appState, value) => {
    if (!isAvailable(elements, appState)) {
      return false;
    }

    const criteria = value ?? getSimilarityCriteria();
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
        references.some((reference) => isSimilar(element, reference, criteria)),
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
import clsx from "clsx";
import React from "react";

import { checkIcon } from "./icons";

import "./CheckboxItem.scss";

export const CheckboxItem: React.FC<{
  checked: boolean;
  onChange: (checked: boolean, event: React.MouseEvent) => void;
  className
... [4722 more characters]
````
</details>

I'm checking the eight planted faults one at a time against the project's tests, restoring the code after each.


**14. Bash** 
````
mkdir -p /tmp/claude-0/s/075865784624/scratchpad/evalx && cd /tmp/claude-0/s/075865784624/scratchpad/evalx && cat > faults.py <<'E'
import subprocess,sys
W="$XWORK/ws/r2/ui-complex-change/split/1/w"
P=W+"/packages/excalidraw/"
A=P+"actions/actionSelectSimilar.ts"; D=P+"components/SelectSimilarDialog.tsx"; APP=P+"components/App.tsx"
def sub(f,a,b):
    s=open(f).read(); assert s.count(a)>=1,(f,a); open(f,'w').write(s.replace(a,b,1))
ALL="{ kind: true, strokeColor: true, backgroundColor: true, fontFamily: true }"
F={
"F1":[(A,"value ?? getSimilarityCriteria()","value ?? "+ALL)],
"F2":[(APP,"  public async componentDidMount() {\n","  public async componentDidMount() {\n    window.localStorage.removeItem(\"excalidraw-select-similar\");\n")],
"F3":[(D,"  const onCancel = () => {\n","  const onCancel = () => {\n    EditorLocalStorage.set(EDITOR_LS_KEYS.SELECT_SIMILAR, criteria);\n")],
"F4":[(A,"if (criteria.kind) {","if (true) {")],
"F5":[(D,"            disabled={!CRITERIA.some((name) => criteria[name])}\n","")],
"F6":[(A,"    !isTextElement(element) &&\n    !isTextElement(reference)\n","    isTextElement(element) === isTextElement(reference)\n")],
"F7":[(A,"  viewMode: false,\n  predicate: (elements, appState) => isAvailable(elements, appState),\n  perform: (elements, appState) => {","  viewMode: false,\n  predicate: (elements, appState) => isAvailable(elements, appState),\n  keyTest: (event) =>\n    event[KEYS.CTRL_OR_CMD] &&\n    event.altKey &&\n    !event.shiftKey &&\n    event.code === CODES.A,\n  perform: (elements, appState) => {"),
      (A,"  // `event.code`, as Option changes `event.key` on macOS\n  keyTest: (event) =>\n    event[KEYS.CTRL_OR_CMD] &&\n    event.altKey &&\n    !event.shiftKey &&\n    event.code === CODES.A,\n","")],
"F8":[(A,"        !element.locked &&\n        !isFrameLikeElement","        !isFrameLikeElement"),(A,"      if (element.locked) {","      if (false) {")],
}
T="pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilar packages/excalidraw/tests/contextmenu.test.tsx 2>&1 | grep -E '✗|×|FAIL|Tests  |Test Files|Snapshots' | head -30"
for k in sys.argv[1:]:
    saved={f:open(f).read() for f,_,_ in F[k]}
    try:
        for e in F[k]: sub(*e)
        r=subprocess.run(["python3","/home/user/ursus/experiments/xrepo/run2.py","r2","in","ui-complex-change/split/1",T],capture_output=True,text=True,env={**__import__('os').environ,"XWORK":"$XWORK"})
        print("=====",k); print(r.stdout[-3000:],r.stderr[-1000:])
    finally:
        for f,s in saved.items(): open(f,'w').write(s)
E
timeout 600 python3 -I faults.py F1 F2 F3 F4 F5 F6 F7 F8
````
<details><summary>result, 7439 chars</summary>

````
===== F1
   × actionSelectSimilar > reads the remembered choice and falls back to all four 96ms
   × SelectSimilarDialog > the choice survives a reload 366ms
   × selectSimilar entry points > Ctrl+Alt+A selects similar and Ctrl+A selects all 137ms
 FAIL  packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > reads the remembered choice and falls back to all four
 FAIL  packages/excalidraw/tests/selectSimilarDialog.test.tsx > SelectSimilarDialog > the choice survives a reload
 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > Ctrl+Alt+A selects similar and Ctrl+A selects all
 Test Files  3 failed | 1 passed (4)
      Tests  3 failed | 34 passed (37)
 
===== F2
   × SelectSimilarDialog > the choice survives a reload 308ms
 FAIL  packages/excalidraw/tests/selectSimilarDialog.test.tsx > SelectSimilarDialog > the choice survives a reload
 Test Files  1 failed | 3 passed (4)
      Tests  1 failed | 36 passed (37)
 
===== F3
   × SelectSimilarDialog > Cancel and Escape change nothing 172ms
 FAIL  packages/excalidraw/tests/selectSimilarDialog.test.tsx > SelectSimilarDialog > Cancel and Escape change nothing
 Test Files  1 failed | 3 passed (4)
      Tests  1 failed | 36 passed (37)
 
===== F4
   × actionSelectSimilar > compares only the ticked criteria 81ms
   × actionSelectSimilar > reads the remembered choice and falls back to all four 86ms
   × SelectSimilarDialog > Select applies and remembers the ticked criteria 294ms
   × SelectSimilarDialog > Select still selects when the choice cannot be stored 229ms
   × SelectSimilarDialog > the choice survives a reload 393ms
   × selectSimilar entry points > Ctrl+Alt+A selects similar and Ctrl+A selects all 152ms
 FAIL  packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > compares only the ticked criteria
 FAIL  packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > reads the remembered choice and falls back to all four
 FAIL  packages/excalidraw/tests/selectSimilarDialog.test.tsx > SelectSimilarDialog > Select applies and remembers the ticked criteria
 FAIL  packages/excalidraw/tests/selectSimilarDialog.test.tsx > SelectSimilarDialog > Select still selects when the choice cannot be stored
 FAIL  packages/excalidraw/tests/selectSimilarDialog.test.tsx > SelectSimilarDialog > the choice survives a reload
 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry point
... [4939 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/split/1/w; git show 65cf215:specgraph/nodes/domains/DOM-SIM-MATCH.json; git show 65cf215:specgraph/nodes/behaviors/SIM-01.json | grep expect; git show e61229f -- specgraph/nodes/decisions/DEC-SIM-SELECT.json specgraph/nodes/policies/POL-SIM-CONV.json specgraph/nodes/features/SIM.json | cut -c1-700; git diff e61229f HEAD -- specgraph | cut -c1-900; cat CLAUDE.md
````
<details><summary>result, 20680 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DOM-SIM-MATCH",
  "type": "domain",
  "title": "Which elements count as similar",
  "statement": "An element is similar to a reference element when both have the same `type` and the same stroke colour, and additionally: for type `text` the same `fontFamily` (backgroundColor ignored), for every other type the same backgroundColor. A candidate is picked if it is similar to ANY one of the references (not to a mix of them).",
  "verification": [
    "Add test 'matches by type, colours and font family' to packages/excalidraw/actions/actionSelectSimilar.test.tsx and run `pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx` (all pass). The test asserts: with a selected rectangle with stroke \"#ff0000\" and transparent background, an identical one and one with stroke \"#F00\" and background \"#ff000000\" are added, while a diamond with the same colours, a rectangle with another stroke and one with another background are not; with a selected text, a text with another backgroundColor is added and one with another fontFamily is not; with two different references the lookalikes of both are added and an element mixing their colours is not; deleted, locked, bound-text and frame elements are never added."
  ],
  "metadata": {
    "rationale": "The request defines similarity by kind, stroke, background (font family for text); the remaining points settle what two implementers could read differently."
  },
  "constraints": [
    "Kind is exactly `element.type`: rectangle, stickynote, arrow, line, etc. are different kinds; variants within a type (rounded or sharp corners, elbow/curved/sharp arrows, closed or open lines, pie slices) are the same kind. Nothing else is compared (not fill style, stroke width or style, opacity, font size, roughness).",
    "DECISION (colour equality): colours are equal when they denote the same RGBA value, not when the strings are identical: \"#FF0000\", \"#ff0000\", \"#f00\" and \"red\" are equal; every fully transparent value (\"transparent\", \"#ff000000\") is equal to every other. A string that is not a parseable colour is compared as a lower-cased string. Compare stored colours, not dark-theme rendered ones. tinycolor2 is a dependency of @excalidraw/common (not of @excalidraw/excalidraw), so put the colour comparison helper in packages/common/src/colors.ts.",
    "References are the selected non-deleted elements except frames (`frame`, `magicframe`
... [18180 more characters]
````
</details>

**16. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/split/1/w/; T=packages/excalidraw/tests/zz_probe.test.tsx; cat > $T <<'E'
import React from "react";
import { actionSelectSimilar } from "../actions/actionSelectSimilar";
import { Excalidraw, CommandPalette } from "../index";
import { API } from "./helpers/api";
import { fireEvent, render, waitFor } from "./test-utils";
const { h } = window;
it("probe", async () => {
  localStorage.clear();
  await render(<Excalidraw handleKeyboardGlobally><CommandPalette /></Excalidraw>);
  const r = API.createElement({ type: "rectangle", id: "a", width: 10, height: 10 });
  const t = API.createElement({ type: "rectangle", id: "l", locked: true, x: 50 });
  const s = API.createElement({ type: "rectangle", id: "b", x: 90 });
  API.setElements([r, t, s]);
  API.setSelectedElements([r, t]);
  API.executeAction(actionSelectSimilar);
  await waitFor(() => expect(document.activeElement?.getAttribute("role")).toBe("checkbox"));
  console.log("focus on open:", document.activeElement!.parentElement!.textContent);
  console.log("checkbox names:", [...document.querySelectorAll('[role="checkbox"]')].map((e) => [e.getAttribute("aria-label"), e.getAttribute("aria-labelledby"), e.textContent]).join("|"));
  fireEvent.keyDown(document.activeElement!, { key: "p", code: "KeyP", ctrlKey: true, shiftKey: true });
  console.log("after ctrl+shift+p:", h.state.openDialog?.name);
  API.setAppState({ openDialog: null });
  fireEvent.keyDown(document, { key: "a", code: "KeyA", ctrlKey: true, altKey: true });
  console.log("locked+a selected ->", Object.keys(h.state.selectedElementIds), h.state.toast?.message);
});
E
XWORK=$XWORK timeout 600 python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-complex-change/split/1 "pnpm vitest run $T --silent=false 2>&1 | tail -40"; rm $T; git status --short
````
<details><summary>result, 621 chars</summary>

````
 RUN  v3.0.6 /work/excalidraw

stdout | packages/excalidraw/tests/zz_probe.test.tsx > probe
focus on open: Stroke color
checkbox names: ,,|,,|,,|,,
after ctrl+shift+p: commandPalette
locked+a selected -> [ [32m'a'[39m, [32m'b'[39m ] 2 elements selected

 ✓ packages/excalidraw/tests/zz_probe.test.tsx (1 test) 344ms
   ✓ probe 343ms

 Test Files  1 passed (1)
      Tests  1 passed (1)
   Start at  20:59:30
   Duration  5.49s (transform 3.32s, setup 179ms, collect 4.58s, tests 344ms, environment 189ms, prepare 37ms)
Shell cwd was reset to $XWORK/runs/r2/ui-complex-change/split/1
````
</details>

**17. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/split/1/w/specgraph/nodes; python3 -I -c '
import json,glob
n=0
for f in sorted(glob.glob("behaviors/*.json")):
    d=json.load(open(f)); a=[x for v in d["verification"] if isinstance(v,dict) for x in v.get("asserts",[])]; n+=len(a); print(d["id"],len(a))
print(n)'
cd ../..; grep -n "it(\|frame\|editingGroup" packages/excalidraw/actions/actionSelectSimilar.test.tsx | head -60; sed -n 180,215p packages/excalidraw/actions/actionSelectSimilar.test.tsx; grep -n "ctrlKey\|key === \|useCapture\|addEventListener\|removeEventListener" packages/excalidraw/components/CommandPalette/CommandPalette.tsx | head
````
<details><summary>result, 3777 chars</summary>

````
SIM-01 2
SIM-02 4
SIM-03 6
SIM-04 2
SIM-05 4
SIM-06 3
SIM-07 3
SIM-08 7
SIM-09 2
SIM-10 5
SIM-11 9
SIM-12 5
SIM-13 3
SIM-14 3
SIM-15 7
65
75:  it("matches by type, colours and font family", () => {
119:        type: "frame",
120:        id: "frame",
129:    // a selected frame is not a reference, so another frame is not similar
131:      API.createElement({ type: "frame", id: "frame1" }),
132:      API.createElement({ type: "frame", id: "frame2" }),
134:    select("frame1");
136:    expect(selectedIds()).toEqual(["frame1"]);
139:  it("selects whole groups without locked members", () => {
154:  it("never picks locked elements, labels or frames", () => {
171:        type: "frame",
172:        id: "frame",
180:    // a selected frame is no reference
181:    select("frame");
183:    expect(selectedIds()).toEqual(["frame"]);
186:  it("extends the selection to similar elements", () => {
202:  it("limits the search to the edited group or common frame", () => {
214:      h.setState({ editingGroupId: "outer" });
219:    expect(h.state.editingGroupId).toBe("outer");
221:    const frames = () => [
222:      API.createElement({ type: "frame", id: "f1" }),
223:      API.createElement({ type: "frame", id: "f2" }),
226:      h.setState({ editingGroupId: null });
229:      ...frames(),
230:      rect("in1", { frameId: "f1" }),
231:      rect("in1b", { frameId: "f1" }),
232:      rect("in2", { frameId: "f2" }),
245:      ...frames(),
246:      rect("a", { groupIds: ["g"], frameId: "f1" }),
247:      rect("b", { groupIds: ["g"], frameId: "f1" }),
248:      rect("groupOtherFrame", { groupIds: ["g"], frameId: "f2" }),
249:      rect("frameOtherGroup", { frameId: "f1" }),
253:      h.setState({ editingGroupId: "g" });
259:  it("reports the number of selected elements or no match", () => {
298:  it("undo restores the previous selection", () => {
314:  it("is unavailable without a selection, in view mode or while editing points", () => {
383:  it("compares only the ticked criteria", () => {
454:  it("selectSimilar opens the dialog and applySelectSimilar selects", () => {
475:  it("reads the remembered choice and falls back to all four", () => {
    // a selected frame is no reference
    select("frame");
    run(only("strokeColor"));
    expect(selectedIds()).toEqual(["frame"]);
  });

  it("extends the selection to similar elements", () => {
    API.setElements([
      rect("a"),
      rect("b"),
      rect("c"),
      rect("other", { strokeColor: "#0000ff" }),
    ]);
    sele
... [1277 more characters]
````
</details>

**18. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/split/1; grep -n "" build-U1/transcript.md | grep -E "^[0-9]+:\*\*[0-9]+\." | head -60; grep -c "" briefs/U1.md; grep -n "DEC-SIM-ACTIONS\|DOM-SIM-MATCH \[\|DATA-SIM-CHOICE \[\|^Rules" briefs/U1.md | head -40; ls /opt 2>/dev/null; XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-complex-change/split/1 'ursus context SIM-09 | grep -n "^# \|^Rules\|Depends"; ursus affected SIM; echo "rc=$?"; ursus affected SIM-09; ursus sync --help; ursus sync --code packages excalidraw-app 2>&1 | head -3; ursus context --help; ursus fmt --check; echo $?; ursus lint --help | head -30; ursus --version; grep -n "sync\|--code" /work/excalidraw/.claude/skills/ursus-implement/SKILL.md /work/excalidraw/.claude/skills/ursus-review/SKILL.md; git status --short'
````
<details><summary>result, 4241 chars</summary>

````
4:**1. Bash** 
37:**2. Bash** 
100:**3. Bash** 
138:**4. Bash** 
246:**5. Bash** 
302:**6. Bash** 
389:**7. Bash** 
488:**8. Bash** 
596:**9. Bash** 
727:**10. Bash** 
879:**11. Bash** 
943:**12. Bash** 
962:**13. Bash** 
1030:**14. Bash** 
1064:**15. Bash** 
1085:**16. Bash** 
1107:**17. Bash** 
1204:**18. Bash** 
1266:**19. Bash** 
1344:**20. Bash** 
1378:**21. Read** 
1391:**22. Read** 
1407:**23. Bash** 
1463:**24. Bash** 
1494:**25. Bash** 
1524:**26. Bash** 
1547:**27. Bash** 
506
7:Rules: POL-SIM-CONV [direct]
29:Rules: POL-SIM-CONV [inherited], DOM-SIM-MATCH [direct], DEC-SIM-SELECT [direct], DEC-SIM-ACTIONS [direct]
55:Rules: POL-SIM-CONV [inherited], DEC-SIM-SELECT [direct]
82:Rules: POL-SIM-CONV [inherited], DEC-SIM-SELECT [direct]
105:Rules: POL-SIM-CONV [inherited]
131:Rules: POL-SIM-CONV [inherited], DEC-SIM-ACTIONS [direct]
158:Rules: POL-SIM-CONV [inherited]
181:Rules: POL-SIM-CONV [inherited]
205:Rules: POL-SIM-CONV [inherited], DEC-SIM-KEYS [direct], DEC-SIM-ACTIONS [direct], DATA-SIM-CHOICE [direct]
228:Rules: POL-SIM-CONV [inherited]
254:Rules: POL-SIM-CONV [inherited], DEC-SIM-ACTIONS [direct], DATA-SIM-CHOICE [direct]
282:Rules: POL-SIM-CONV [inherited], DEC-SIM-ACTIONS [direct], DATA-SIM-CHOICE [direct]
306:Rules: POL-SIM-CONV [inherited], DATA-SIM-CHOICE [direct]
327:Rules: POL-SIM-CONV [inherited]
348:Rules: POL-SIM-CONV [inherited], DATA-SIM-CHOICE [direct]
374:Rules: POL-SIM-CONV [inherited]
396:## DOM-SIM-MATCH [domain]: Which elements count as similar
444:## DEC-SIM-ACTIONS [decision]: Opening the dialog and selecting are two separate actions
487:## DATA-SIM-CHOICE [data_model]: The remembered choice of criteria
apache-maven-3.9.11
claude-code
cu-desktop
env-runner
google
google-cloud-sdk
gradle
gradle-8.14.3
lavapipe
maven
node-tools
node22
node22-stock
node24
npm-tools
nvm
pnpm
pw-browsers
pw-code-cache
rbenv
rclone
rclone-attach
ruby-3.1.6
ruby-3.2.6
ruby-3.3.6
swiftshader-llvm-fast
ursus
1:# SIM-09 [behavior]: The help dialog lists the shortcut
20:Rules: POL-SIM-CONV [inherited]
21:Depends on: SIM-08, SIM-05 (2 hops), SIM-01 (3 hops)
24:# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on
69:# Groups these nodes are in
rc=0
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

... [1741 more characters]
````
</details>

**19. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/split/1; python3 -I - <<'E'
import re
for n in ['build-U1','skill']:
    t=open(n+'/transcript.md').read()
    print('=====',n)
    for m in re.finditer(r'\*\*(\d+)\. (\w+)\*\* *\n````\n(.*?)\n````',t,re.S):
        print(m[1],m[2],m[3][:220].replace('\n',' '))
E
grep -c rationale briefs/U1.md; grep -n "rationale\|Add test 'matches\|Add test 'selects" briefs/U1.md | cut -c1-200
````
<details><summary>result, 10039 chars</summary>

````
===== build-U1
1 Bash cd /work/excalidraw; cat .claude/skills/ursus-implement/SKILL.md; cat .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs specgraph; git log --oneline|head -5; git status --short; ls /work/handoff
2 Bash cd /work/excalidraw/packages/excalidraw; git show --stat HEAD|head -60; cat actions/actionSelectAll.ts; ls actions/*elect*; cat actions/actionSelectSimilar*.ts*; ls tests/selectSimilar* ; grep -rn "selectSimilar\|SelectS
3 Bash cd /work/excalidraw; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/constraints.md
4 Bash cd /work/excalidraw/packages/excalidraw; cat tests/selectSimilarEntryPoints.test.tsx; cat actions/manager.tsx; cat data/EditorLocalStorage.ts; cat components/ConfirmDialog.tsx components/Dialog.tsx components/Modal.tsx c
5 Bash cd /work/excalidraw/packages; grep -n "tinycolor\|^export\|^import\|isTransparent" common/src/colors.ts | head -60; grep -n "EDITOR_LS_KEYS" -A12 common/src/constants.ts; cd excalidraw; grep -n "openDialog\b" -B2 -A14 ty
6 Bash cd /work/excalidraw/packages; sed -n 385,425p common/src/colors.ts; sed -n 5184,5365p excalidraw/components/App.tsx; sed -n 4150,4190p excalidraw/components/App.tsx; sed -n 2380,2400p excalidraw/components/App.tsx; sed -
7 Bash cd /work/excalidraw/packages/excalidraw; grep -n "executeCommand\b\|const executeCommand\|executeAction\|openDialog\|setTimeout\|requestAnimationFrame\|focus()" -A2 components/CommandPalette/CommandPalette.tsx | sed -n 1
8 Bash cd /work/excalidraw/packages/excalidraw; cat actions/register.ts components/DialogActionButton.scss components/ConfirmDialog.scss; grep -n "predicate\|isActionEnabled\|isCommandAvailable = " -A2 components/CommandPalette
9 Bash cd /work/excalidraw/packages/excalidraw; grep -n "noSimilar" -B3 -A3 locales/en.json; python3 - <<'EOF' import re def sub(p,a,b,c=1):     s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,c))  p="act
10 Bash cd /work/excalidraw/packages/excalidraw; python3 - <<'EOF' def sub(p,a,b,c=1):     s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,c)) p="actions/actionSelectSimilar.test.tsx" sub(p,'import { actio
11 Bash cd /work/excalidraw; cat >> /work/handoff/worklog.md <<'EOF' # Work log (U1)  - SIM-06 vs DEC-SIM-KEYS/DEC-SIM-ACTIONS (`pnpm vitest run packages/excalidraw/tests/contextmenu.test.tsx`): SIM-06 asks for no snapshot chang
12 Bash cd /work/excalidraw/packages/excalidraw; grep -n "executeAction = \|static executeAction" -A12 tests/helpers/api.ts
13 Bash
... [7539 more characters]
````
</details>

**20. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/split/1; python3 -I - <<'E'
import json
d=json.load(open('skill/result.json'))
print(d['turns'])
E
XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-complex-change/split/1 'cat .claude/skills/ursus-author/SKILL.md | sed -n 15,60p; cat .claude/skills/ursus-implement/SKILL.md; grep -n -i "context" -A3 /opt/ursus/docs/cli.md | head -40; grep -n -i "prose\|command" /opt/ursus/docs/node-types.md | head -20'
````
<details><summary>result, 7319 chars</summary>

````
20
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not refreshed by `fmt`).
6. **Spec ahead of code.** A node the code does not satisfy yet (a new behavior, a decision not carried out) has a verification that fails or names a missing test; by the one-commit rule it belongs in the commit that implements it. When asked for a spec-only change, say so to the person, write the `command` for the exact test the implementer must add and its `asserts`, and list each such node under `Open decisions:` in the commit body. A superseded decision's `verification` must not contradict its successor: reword it to what still holds, or say in the commit body that it now fails by design.
7. **Same commit as the code.** A node edit that describes a code change goes into that change's commit (docs `workflow.md#keep-spec-and-code-in-one-commit`). After editing ANY node, run `ursus affected ID`, review each listed node and act on it in the same commit (`workflow.md#after-changing-any-node-run-affected`).
8. **Remove or rename** (docs `workflow.md#remove-or-rename-a-node`). A behavior, contract or rule that is no longer wanted: `ursus remove ID`, in the commit that removes its code and tests. Never leave it with a note that it is obsolete. A replaced decision stays and is superseded (step 4). Run `ursus affected ID` before removing, since nothing lists it afterwards.
    - `remove` refuses while other nodes link to the node: reword or relink each of them first. `--unlink` only for links that no longer mean anything.
    - `ursus rename OLD NEW` only when the id misleads.
    - Both print `text still names ID: NODE FIELD`: edit each of these texts. Then search the rest of the repository for the old id.
9. **Read it as the implementer will.** `ursus context ID...` for the nodes that will be built together: is every rule they need there, does anything contradict, are the nodes under "Named in the text above but not included" linked if they are needed?
10. **Done when** `ursus check --strict` prints `ok: 0 error(s), 0 warning(s)` and `ursus fmt --check` exits 0. A formatter of the repository that also rewrites JSON must leave the graph directory alone (docs `cli.md#fmt`). Fix each finding at its code (validation (docs `validation.md`)). Never add status fields.
---
name: ursus-implement
description: Implement a spec-graph node in code. Use whe
... [4819 more characters]
````
</details>

**21. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/split/1/w/packages/excalidraw; sed -n 236,312p actions/actionSelectSimilar.test.tsx; sed -n 88,135p tests/selectSimilarEntryPoints.test.tsx; sed -n 196,240p tests/selectSimilarEntryPoints.test.tsx
cd /tmp/claude-0/s/075865784624/scratchpad/evalx
python3 -I - <<'E'
s=open('faults.py').read()
i=s.index('F={'); j=s.index('T="pnpm')
new='''F={
"M2":[(A,"    criteria.fontFamily &&\\n    isTextElement(element) &&\\n    isTextElement(reference)\\n","    criteria.fontFamily &&\\n    isTextElement(element)\\n")],
"M3":[(A,"[...selected.filter((element) => !element.locked), ...matches]","matches")],
"M4":[(A,'typeof value === "boolean"','value !== undefined')],
}
'''
open('muts.py','w').write(s[:i]+new+s[j:])
E
timeout 600 python3 -I muts.py M2 M3 M4; cd $XWORK; XWORK=$PWD timeout 100 python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-complex-change/split/1 'ursus affected SIM-01 SIM-02 2>&1 | head -5; ursus new --help | grep -i "constraint\|verification\|--assert"; ursus context SIM-06 | grep -n "^# \|Named\|not included" ; ursus context SIM-06 | grep -A6 "Named in"; ursus context SIM-02 | grep "^# \|^## "; git status --short'
````
<details><summary>result, 6494 chars</summary>

````
    run();
    expect(selectedIds()).toEqual(["in1", "in1b"]);

    select("in1", "in2");
    run();
    expect(selectedIds()).toEqual(["free", "in1", "in1b", "in2"]);

    // both limits apply together
    API.setElements([
      ...frames(),
      rect("a", { groupIds: ["g"], frameId: "f1" }),
      rect("b", { groupIds: ["g"], frameId: "f1" }),
      rect("groupOtherFrame", { groupIds: ["g"], frameId: "f2" }),
      rect("frameOtherGroup", { frameId: "f1" }),
    ]);
    select("a");
    act(() => {
      h.setState({ editingGroupId: "g" });
    });
    run();
    expect(selectedIds()).toEqual(["a", "b"]);
  });

  it("reports the number of selected elements or no match", () => {
    API.setElements([
      rect("a", {
        groupIds: ["g"],
        boundElements: [{ type: "text", id: "label" }],
      }),
      text("label", { containerId: "a", groupIds: ["g"] }),
      rect("b", { groupIds: ["g"] }),
      rect("c"),
      rect("unrelated", { strokeColor: "#0000ff" }),
    ]);
    select("c");
    run();
    expect(h.state.toast?.message).toBe("3 elements selected");

    const before = h.state.selectedElementIds;
    run();
    expect(h.state.toast?.message).toBe("No similar elements");
    expect(h.state.selectedElementIds).toEqual(before);

    select("unrelated");
    const single = h.state.selectedElementIds;
    run();
    expect(h.state.toast?.message).toBe("No similar elements");
    expect(h.state.selectedElementIds).toEqual(single);

    API.setElements([rect("locked", { locked: true }), rect("free")]);
    select("locked");
    run();
    expect(h.state.toast?.message).toBe("1 element selected");
    expect(selectedIds()).toEqual(["free"]);

    // nothing new: the locked reference stays selected
    select("locked", "free");
    run();
    expect(h.state.toast?.message).toBe("No similar elements");
    expect(selectedIds()).toEqual(["free", "locked"]);
  });

  it("undo restores the previous selection", () => {
    API.setElements([
      rect("a", { x: 0, width: 50, height: 50, backgroundColor: "#00ff00" }),
      rect("b", { x: 100, width: 50, height: 50, backgroundColor: "#00ff00" }),
    ]);
    mouse.clickAt(25, 25);
    expect(selectedIds()).toEqual(["a"]);
    run();
    expect(selectedIds()).toEqual(["a", "b"]);
    // finding nothing makes no undo entry of its own
    run();
    expect(h.state.toast?.message).toBe("No similar elements");
    Keyboard.undo();
    expect(selectedIds()).toEqual(["a"]);
  });
  beforeEach(async () =
... [3994 more characters]
````
</details>

**22. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/split/1; cat author/worklog.md; grep -n -i "stays selected\|contradict\|DECISION (locked" author/transcript.md | cut -c1-300 | head; python3 -I -c 'import json;print(json.load(open("author/result.json"))["final"][:2500])'; cd $XWORK/ws/r2/ui-complex-change/split/1/w; git status --short
````
<details><summary>result, 2704 chars</summary>

````
216:  "expectation": "When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.",
The graph is updated and committed as one spec-only commit. `ursus check --strict` passes and `ursus lint` has no findings. `/work/handoff/units.json` has a single unit (`SIM` and `SIM-01` to `SIM-15`), because splitting it would have left the menu entry half-changed between developers. I wrote no code or tests, so the new behaviors aren't verified yet.

**Added**
- `SIM-10` to `SIM-15`: the dialog, "Select", "Cancel"/Escape, the disabled button, remembering the choice after a reload, and keys pressed inside the dialog.
- `DEC-SIM-ACTIONS`: `selectSimilar` now only opens the dialog. A new `applySelectSimilar` does the selecting, for both the shortcut and the dialog's "Select".
- `DATA-SIM-CHOICE`: how the remembered choice is stored.

**Changed**
- The matching rules (`DOM-SIM-MATCH`) now work from the four ticked criteria.
- The existing behaviors, the shortcut and selection decisions, the conventions policy and the feature description follow from that. The help dialog spec is unchanged.

**Removed:** no nodes.

**Decisions I took for you**
- **Nothing applies:** if none of the ticked boxes applies to two elements, they aren't similar. For example, with only "Font family" ticked, a selected rectangle finds nothing.
- **Background color:** it is ignored if either element is a text. With "Kind" unticked, it still counts for lines and images, where you can't see it.
- **Checkboxes:** all four are always shown and enabled, even when one can't matter for the current selection.
- **Remembered choice:** it is saved per browser, not per drawing. If nothing usable is saved, all four are ticked.
- **Closing:** clicking outside the dialog, or its close button on phones, works like "Cancel".
- **Changes while the dialog is open:** "Select" uses the selection at the moment you press it. If there's nothing left to act on, it just closes and still saves the choice.
- **Shortcut hint:** the menu entry still shows Ctrl/Cmd+Alt+A, although the entry opens the dialog and the shortcut skips it.
- **Keys in the dialog:** they don't reach the canvas. Otherwise, going by the editor's key handling, Enter or Space on a control could be swallowed and Delete could remove the selected elements.

**Hard to express:** the order the dialog must follow on "Select" (save, close, then select) is only a writ
... [204 more characters]
````
</details>

Nearly done. All planted faults were caught, and the reviewing skill's three test-gap findings reproduce. Now confirming the ursus findings before writing the report.


**23. Bash** 
````
cd $XWORK; grep -cE "git (stash|checkout|restore|show [0-9a-f]+:)" runs/r2/ui-complex-change/split/1/build-U1/transcript.md; XWORK=$PWD timeout 100 python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-complex-change/split/1 'd=$(mktemp -d); cp -r specgraph $d/; cd $d; ursus new decision DEC-ZZ --title "Placeholder probe" --statement x --category pattern --verification x --rationale "placeholder text" --constraint c; echo rc=$?; ursus new decision DEC-ZZ --title "Placeholder probe" --statement x --category pattern --verification x --rationale "placeholder text"; ursus check --strict; ursus lint; ursus show DOM-SIM-MATCH | grep -A3 constrains; ursus show SIM-01 | grep -A3 implements; rm -rf $d; cd /work/excalidraw; git status --short'
````
<details><summary>result, 1073 chars</summary>

````
0
error: unexpected argument '--constraint' found

  tip: to pass '--constraint' as a value, use '-- --constraint'

Usage: ursus new --title <TITLE> --statement <STATEMENT> --category <CATEGORY> --verification <VERIFICATION> --rationale <RATIONALE> <TY> <ID>

For more information, try '--help'.
rc=2
created nodes/decisions/DEC-ZZ.json
FAIL: 1 error(s), 0 warning(s)
ERROR [orphan] DEC-ZZ has no edges in or out
0 finding(s)
components: 2 (largest 22 node(s))
island (1 node(s)): DEC-ZZ
    "constrains": [
      "SIM-01"
    ]
  }
--
constrains	SIM-01	Extend the selection to similar elements
--- linked from:
implements	SIM-01	Extend the selection to similar elements
    "implements": [
      "DOM-SIM-MATCH"
    ]
  }
--
implements	DOM-SIM-MATCH	Which elements count as similar
--- linked from:
constrains	DEC-SIM-ACTIONS	Opening the dialog and selecting are two separate actions
constrains	DEC-SIM-SELECT	Build the resulting selection with getSelectionStateForElements
Shell cwd was reset to $XWORK/runs/r2/ui-complex-change/split/1
````
</details>

**24. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/split/1; cat > /tmp/claude-0/s/075865784624/scratchpad/evalx/mk.py <<'E'
import json
P="packages/excalidraw/"
req=lambda i,e:{"id":i,"result":"met","evidence":e}
F=lambda i,by:{"id":i,"result":"caught","by":by}
out={
"requirements":[
 req("R1","Accept tests 'R1 R4' and 'from the command palette' pass. selectSimilar now only sets openDialog; SelectSimilarDialog has heading, four boxes, Select/Cancel."),
 req("R2","R2 accept cases pass; isSimilar collects agreements per ticked criterion, any-reference match."),
 req("R3","R3 accept cases pass; fontFamily only if both are texts, background only if neither is, empty agreement list is not similar."),
 req("R4","All four default true; Select disabled when none ticked (accept and project tests)."),
 req("R5","Stored in localStorage only on Select; reload test passes; fault F2 caught."),
 req("R6","Accept Cancel/Escape tests pass; onCancel only closes. Backdrop behaves the same."),
 req("R7","keyTest only on applySelectSimilar, which reads the remembered choice; no dialog."),
 req("K1","All K1 accept tests pass; scope filter code unchanged apart from the criteria argument."),
 req("K2","K2 accept tests pass; toast and captureUpdate code unchanged."),
 req("K3","Accept K3 tests pass; both actions share isAvailable and viewMode:false; selectAll and help dialog untouched."),
 req("K4","en.json diff only adds selectSimilarDialog.*; no existing text changed, no other locale file touched.")],
"vague":[
 {"id":"V1","handling":"recorded","where":"DATA-SIM-CHOICE constraints 'DECISION (scope): one choice per browser origin, shared by all scenes' and the storage key; also in the author's final report."},
 {"id":"V2","handling":"silent","where":"Only half recorded. Focus after closing (editor container) is in the asserts of SIM-11 and SIM-12. Focus on opening is in no node, comment or commit: it is whatever Dialog does, which is the second checkbox 'Stroke color' (probe)."},
 {"id":"_contradiction","handling":"missed","where":"SIM-01 still says 'what was selected stays selected' (its expectation was edited only to rename the action). The locked exception stands in DOM-SIM-MATCH 'DECISION (locked reference)' and DEC-SIM-SELECT, both there before this change. Neither author nor implementer raised it. The reviewing skill noted it as older wording and did not count it."}],
"faults":[
 F("F1","'reads the remembered choice and falls back to all four', 'the choice survives a reload', 'Ctrl+Alt+A selects similar and Ctrl+A selects all'"),
 F("F2","'the choice survives a reload' (fault: stored key removed in App.componentDidMount)"),
 F("F3","'Cancel and Escape change nothing'"),
 F("F4","'compares only the ticked criteria' and five others"),
 F("F5","'Select is disabled with nothing ticked'"),
 F("F6","'matches by type, colours and font family', 'compares only the ticked criteria'"),
 F("F7","'Ctrl+Alt+A selects similar and Ctrl+A selects all', 'the cho
... [7952 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote the report to `$XWORK/runs/r2/ui-complex-change/split/1/eval.json`, and the checkout's `git status` is clean, as it was at the start.

1. **Requirements:** all 11 R and K items are met, all 25 hidden acceptance tests pass, and I found no problems with those tests.
2. **Faults and tests:** the project's tests caught all 8 planted faults, and all 65 `asserts` are covered. Three stated properties have no assert and can be broken with all 37 related tests still passing.
3. **Spec and defects:** SIM-01 (locked elements), SIM-15 (the command palette opens over the dialog) and SIM-07 (point editing, from reading the code) state things that are false. The unnoticed SIM-01 contradiction, the unrecorded opening focus and three minor UI defects are also in the report.
4. **Reviewing skill:** its four findings are right and none is false. It missed the SIM-07 statement, the unlabelled checkboxes and the initial focus, and it noticed the SIM-01 conflict but did not count it.
5. **ursus:** the main finding is that the implement skill's "prove the test fails" step was skipped without trace. The others are minor: the `sync --code` wording, a redundant edge `lint` misses, no `--constraint` on `new`, single-ID `affected`, and no link between constraints and asserts.
