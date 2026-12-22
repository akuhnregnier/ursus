# ui-complex / sk-audit


**1. Skill** 
````
{
 "skill": "ursus-audit"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-audit
````
</details>

**2. Bash** 
````
cd /work/excalidraw; cat .claude/skills/ursus-audit/SKILL.md; ls /opt/ursus/docs specgraph /work/handoff; git status --short | head; git log --oneline | head -5
````
<details><summary>result, 1500 chars</summary>

````
---
name: ursus-audit
description: Audit code against its spec graph for drift. Use when asked whether code matches the spec, to verify graph claims, to find outdated nodes, or after large refactors.
---

# Spec-versus-code audit

Method: docs `workflow.md#audit-code-against-the-graph`. Read-only until step 4.

1. **Sample.** `ursus stats` for the scale; take every behavior in the requested area, or a spread across features if unscoped (`ursus search TERM...`).
2. **Claims.** For each node: `ursus context ID`; list each testable claim (expectation, own and effective constraints).
3. **Verify** each claim against the code and run the node's `verification`. Done when every sampled node has a verdict: holds, code bug, stale node, no runnable verification, or weak verification (it would pass with the behavior broken).
4. **Report** a table of node id, verdict, evidence (file:line or command output). Which side is wrong (code bug versus stale node) is a human call: state your evidence and recommendation.
5. **Fix** only what was requested: spec fixes via `ursus-author`, code fixes via `ursus-implement`. Finish with `ursus check --strict`.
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
0395e99a Add spec graph
b144b974 feat: add entry points for selectSimilar
8a597601 feat: add selectSimilar action
db250e08 Initial commit
````
</details>

**3. Bash** 
````
cd /work/excalidraw; cat /opt/ursus/docs/workflow.md; ursus stats; ursus --help; ursus check --strict; cat specgraph/graph.json | head -c 6000; ls specgraph/nodes
````
<details><summary>result, 10412 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).
3. **Implement** only what the node says. Anything not in the graph is a decision for a person, not for the agent.
4. **Verify** by running the node's `verification`, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only in the source node; never write inverses.
4. If a decision replaces another, add the new decision with `supersedes` instead of editing history, so layer propagation stays unambiguous. Reword the superseded decision's `verification` to what still holds, so it does not contradict its successor.
5. Run the check; fix every finding at its code ([error codes](validation.md#integrity-codes)).
6. If nodes pinned by others changed, 
... [7912 more characters]
````
</details>

**4. Bash** 
````
cd /work/excalidraw; for i in SIM POL-SIM-CONV DOM-SIM-MATCH DEC-SIM-SELECT DEC-SIM-KEYS; do echo "=== $i"; ursus show $i; cat specgraph/nodes/*/$i.json; done; for i in 1 2 3 4 5 6 7 8 9; do echo "=== SIM-0$i"; ursus context SIM-0$i; done
````
<details><summary>result, 2168 chars</summary>

````
<persisted-output>
Output too large (37.1KB). Full output saved to: /root/.claude/projects/-work-excalidraw/59ba3c72-15bd-410d-9967-7369437d1819/tool-results/bmgfwh8vd.txt

Preview (start and end):
=== SIM
{
  "id": "SIM",
  "type": "feature",
  "title": "Select similar elements",
  "description": "A 'Select similar' action in the Excalidraw editor (packages/excalidraw) that extends the selection to every element that looks like a selected one, so that e.g. all red boxes can be restyled at once.",
  "links": {
    "contains": [
      "SIM-01",
      "SIM-02",
      "SIM-03",
      "SIM-04",
      "SIM-05",
      "SIM-06",
      "SIM-07",
      "SIM-08",
      "SIM-09"
    ]
  }
}
[… 35.2KB omitted …]
    "Add `selectSimilar` to `ShortcutName` and `shortcutMap` in actions/shortcuts.ts (context menu and palette show it from there)."
  ]
}

## Effective constraints (3)
- own: In components/HelpDialog.tsx add a <Shortcut label={t("labels.selectSimilar")} shortcuts={[getShortcutKey("CtrlOrCmd+Alt+A")]} /> directly after the "Select all" one.
- own: Add `selectSimilar` to `ShortcutName` and `shortcutMap` in actions/shortcuts.ts (context menu and palette show it from there).
- POL-SIM-CONV (Repository conventions for the selectSimilar action) [inherited]: The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.

## Contained in (1)
- SIM (Select similar elements) [1 hop(s)]

## Depends on, transitive (3)
- SIM-08 (Ctrl/Cmd+Alt+A runs select similar) [1 hop(s)]: When the user presses Ctrl/Cmd+Alt+A, `selectSimilar` runs; Ctrl/Cmd+A still selects everything.
- SIM-05 (Unavailable without a selection, in view mode or while editing points) [2 hop(s)]: With nothing selected, in view mode, or while a line's points are being edited, `selectSimilar` is not available and running it changes nothing.
- SIM-01 (Extend the selection to similar elements) [3 hop(s)]: When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/excalidraw; git show --stat HEAD~1 HEAD~2 | cat
````
<details><summary>result, 2091 chars</summary>

````
commit b144b974c89ebb79892dc2054a63073fda0a58f8
Author: Dev <dev@localhost>
Date:   Tue Dec 22 12:35:56 2026 +0000

    feat: add entry points for selectSimilar
    
    Context menu, command palette, Ctrl/Cmd+Alt+A and help dialog.
    selectAll no longer matches when Alt is held.

 packages/common/src/keys.ts                        |   1 +
 packages/excalidraw/actions/actionSelectAll.ts     |   3 +-
 packages/excalidraw/actions/actionSelectSimilar.ts |   8 +-
 packages/excalidraw/actions/shortcuts.ts           |   2 +
 packages/excalidraw/components/App.contextMenu.tsx |   2 +
 .../components/CommandPalette/CommandPalette.tsx   |   1 +
 packages/excalidraw/components/HelpDialog.tsx      |   4 +
 .../tests/__snapshots__/contextmenu.test.tsx.snap  | 410 +++++++++++++++++++++
 packages/excalidraw/tests/contextmenu.test.tsx     |   3 +
 .../tests/selectSimilarEntryPoints.test.tsx        | 175 +++++++++
 10 files changed, 607 insertions(+), 2 deletions(-)

commit 8a5976018dca03b47a79aa18494c8aec6692b209
Author: Dev <dev@localhost>
Date:   Tue Dec 22 12:27:59 2026 +0000

    feat: add selectSimilar action
    
    Extends the selection to elements with the same type and colours (font
    family for text), within the edited group or common frame, and reports the
    result in a toast.

 packages/common/src/colors.test.ts                 |  16 ++
 packages/common/src/colors.ts                      |  24 ++
 .../actions/actionSelectSimilar.test.tsx           | 304 +++++++++++++++++++++
 packages/excalidraw/actions/actionSelectSimilar.ts | 155 +++++++++++
 packages/excalidraw/actions/index.ts               |   1 +
 packages/excalidraw/actions/types.ts               |   1 +
 packages/excalidraw/locales/en.json                |   6 +-
 7 files changed, 506 insertions(+), 1 deletion(-)
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-excalidraw/59ba3c72-15bd-410d-9967-7369437d1819/tool-results/bmgfwh8vd.txt"
}
````
<details><summary>result, 39581 chars</summary>

````
1	=== SIM
2	{
3	  "id": "SIM",
4	  "type": "feature",
5	  "title": "Select similar elements",
6	  "description": "A 'Select similar' action in the Excalidraw editor (packages/excalidraw) that extends the selection to every element that looks like a selected one, so that e.g. all red boxes can be restyled at once.",
7	  "links": {
8	    "contains": [
9	      "SIM-01",
10	      "SIM-02",
11	      "SIM-03",
12	      "SIM-04",
13	      "SIM-05",
14	      "SIM-06",
15	      "SIM-07",
16	      "SIM-08",
17	      "SIM-09"
18	    ]
19	  }
20	}
21	--- links out:
22	contains	SIM-01	Extend the selection to similar elements
23	contains	SIM-02	Search is limited to the edited group or the common frame
24	contains	SIM-03	A message reports the result
25	contains	SIM-04	Undo restores the previous selection
26	contains	SIM-05	Unavailable without a selection, in view mode or while editing points
27	contains	SIM-06	Offered in the element context menu
28	contains	SIM-07	Offered in the command palette
29	contains	SIM-08	Ctrl/Cmd+Alt+A runs select similar
30	contains	SIM-09	The help dialog lists the shortcut
31	--- linked from:
32	constrains	POL-SIM-CONV	Repository conventions for the selectSimilar action
33	{
34	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
35	  "id": "SIM",
36	  "type": "feature",
37	  "title": "Select similar elements",
38	  "description": "A 'Select similar' action in the Excalidraw editor (packages/excalidraw) that extends the selection to every element that looks like a selected one, so that e.g. all red boxes can be restyled at once.",
39	  "links": {
40	    "contains": ["SIM-01", "SIM-02", "SIM-03", "SIM-04", "SIM-05", "SIM-06", "SIM-07", "SIM-08", "SIM-09"]
41	  }
42	}
43	=== POL-SIM-CONV
44	{
45	  "id": "POL-SIM-CONV",
46	  "type": "policy",
47	  "title": "Repository conventions for the selectSimilar action",
48	  "statement": "The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.",
49	  "severity": "hard",
50	  "verification": [
51	    "pnpm test:typecheck",
52	    "pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components"
53	  ],
54	  "constraints": [
55	    "Define `actionSelectSimilar` with `register()` in packages/excalidraw/actions/actionSelectSimilar.ts, export it from actions/index.ts, and add \"selectSimilar\" to the `ActionName` union in actions/types.ts. Label `labels.selectSimi
... [37081 more characters]
````
</details>

**7. Bash** 
````
cd /work/excalidraw/packages; cat excalidraw/actions/actionSelectSimilar.ts excalidraw/actions/actionSelectAll.ts; git diff HEAD~3 HEAD~1 -- common/src excalidraw/locales excalidraw/actions/index.ts excalidraw/actions/types.ts; git diff HEAD~2 HEAD~1 -- . ':!*.snap' ':!*.test.tsx'
````
<details><summary>result, 16124 chars</summary>

````
import {
  getCommonFrameId,
  getNonDeletedElements,
  getSelectedElements,
  isBoundToContainer,
  isFrameLikeElement,
  isTextElement,
} from "@excalidraw/element";

import { areColorsEqual, CODES, KEYS } from "@excalidraw/common";

import { CaptureUpdateAction } from "@excalidraw/history";

import type {
  ExcalidrawElement,
  NonDeletedExcalidrawElement,
} from "@excalidraw/element/types";

import { getSelectionStateForElements } from "../components/App.selection";

import { selectAllIcon } from "../components/icons";

import { t } from "../i18n";

import { register } from "./register";

import type { AppState } from "../types";

const isSimilar = (
  element: ExcalidrawElement,
  reference: ExcalidrawElement,
) => {
  if (
    element.type !== reference.type ||
    !areColorsEqual(element.strokeColor, reference.strokeColor)
  ) {
    return false;
  }
  if (isTextElement(element) && isTextElement(reference)) {
    return element.fontFamily === reference.fontFamily;
  }
  return areColorsEqual(element.backgroundColor, reference.backgroundColor);
};

/** the selected elements, without text bound to a container */
const getSelection = (
  elements: readonly NonDeletedExcalidrawElement[],
  appState: Pick<AppState, "selectedElementIds">,
) =>
  getSelectedElements(elements, appState).filter(
    (element) => !isBoundToContainer(element),
  );

const isAvailable = (
  elements: readonly ExcalidrawElement[],
  appState: AppState,
) =>
  !appState.viewModeEnabled &&
  !appState.selectedLinearElement?.isEditing &&
  getSelection(getNonDeletedElements(elements), appState).length > 0;

/**
 * The elements similar to any of the selected ones, within the edited group
 * and the frame common to the selection (if any).
 */
const getSimilarElements = (
  elements: readonly NonDeletedExcalidrawElement[],
  selectedElements: readonly NonDeletedExcalidrawElement[],
  { editingGroupId }: AppState,
) => {
  const references = selectedElements.filter(
    (element) => !isFrameLikeElement(element),
  );
  const commonFrameId = getCommonFrameId(selectedElements);

  return elements.filter(
    (element) =>
      !element.locked &&
      !isFrameLikeElement(element) &&
      !isBoundToContainer(element) &&
      (!editingGroupId || element.groupIds.includes(editingGroupId)) &&
      (!commonFrameId || element.frameId === commonFrameId) &&
      references.some((reference) => isSimilar(element, reference)),
  );
};

export const actionSelectSimilar = register({
  name: "sele
... [13624 more characters]
````
</details>

**8. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "getSelectionStateForElements = \|export const getSelectionStateForElements" -A90 components/App.selection.ts; grep -n "elementsCommands\|predicate\|actionToCommand\|isCommandAvailable\|viewMode" components/CommandPalette/CommandPalette.tsx; grep -n "predicate\|getItems\|viewMode\|locked" components/App.contextMenu.tsx components/ContextMenu.tsx actions/manager.tsx
````
<details><summary>result, 7378 chars</summary>

````
280:export const getSelectionStateForElements = (
281-  targetElements: readonly NonDeletedExcalidrawElement[],
282-  allElements: readonly NonDeletedExcalidrawElement[],
283-  appState: AppState,
284-  deep = false,
285-) => {
286-  const elements = targetElements.filter(
287-    (element) => !isBoundToContainer(element),
288-  );
289-
290-  let editingGroupId = appState.editingGroupId;
291-  if (deep) {
292-    const innermostGroupIds = new Set(
293-      elements.map((element) => element.groupIds[0] ?? null),
294-    );
295-    editingGroupId =
296-      innermostGroupIds.size === 1 ? [...innermostGroupIds][0] : null;
297-  }
298-
299-  // frames win over their children: frames selected, or selected through
300-  // the groups (not when deep, selecting no groups)
301-  const selectedFrameIds = deep
302-    ? new Set<ExcalidrawElement["id"]>()
303-    : getFramesSelectedViaGroups(elements, allElements, editingGroupId);
304-  for (const element of elements) {
305-    if (isFrameLikeElement(element)) {
306-      selectedFrameIds.add(element.id);
307-    }
308-  }
309-  const selectedElementIds: Record<ExcalidrawElement["id"], true> = {};
310-  for (const element of elements) {
311-    if (!element.frameId || !selectedFrameIds.has(element.frameId)) {
312-      selectedElementIds[element.id] = true;
313-    }
314-  }
315-
316-  return withLinearElementEditor(
317-    deep
318-      ? {
319-          selectedElementIds: makeNextSelectedElementIds(
320-            selectedElementIds,
321-            appState,
322-          ),
323-          selectedGroupIds: {},
324-          editingGroupId,
325-        }
326-      : selectGroupsForSelectedElements(
327-          { editingGroupId, selectedElementIds },
328-          allElements,
329-          appState,
330-          null,
331-        ),
332-    allElements,
333-    appState,
334-  );
335-};
336-
337-/**
338- * The selection with the given elements added, with their groups (within the
339- * edited group) — and the line editor of a lone selected line or arrow.
340- *
341- * A frame and its children aren't selected at the same time: an added frame
342- * deselects its children, an added child of a selected (or added) frame is
343- * left out, and adding elements grouped with frames deselects those frames'
344- * children (and leaves the added ones out). In the element link selector, the
345- * added elements replace the selection (unless one's group is selected).
346- *
347- * @param allElements the (non-deleted)
... [4878 more characters]
````
</details>

**9. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "it(\|test(\|describe(" actions/actionSelectSimilar.test.tsx tests/selectSimilarEntryPoints.test.tsx; cat actions/actionSelectSimilar.test.tsx tests/selectSimilarEntryPoints.test.tsx; grep -n "export const getSelectedElements" -A45 ../element/src/selection.ts; grep -n "export const getCommonFrameId" -A25 ../element/src/frame.ts
````
<details><summary>result, 18449 chars</summary>

````
actions/actionSelectSimilar.test.tsx:61:describe("actionSelectSimilar", () => {
actions/actionSelectSimilar.test.tsx:66:  it("matches by type, colours and font family", () => {
actions/actionSelectSimilar.test.tsx:138:  it("extends the selection to similar elements", () => {
actions/actionSelectSimilar.test.tsx:155:  it("selects whole groups without locked members", () => {
actions/actionSelectSimilar.test.tsx:170:  it("limits the search to the edited group or common frame", () => {
actions/actionSelectSimilar.test.tsx:215:  it("reports the number of selected elements or no match", () => {
actions/actionSelectSimilar.test.tsx:254:  it("undo restores the previous selection", () => {
actions/actionSelectSimilar.test.tsx:268:  it("is unavailable without a selection, in view mode or while editing points", () => {
tests/selectSimilarEntryPoints.test.tsx:82:describe("select similar entry points", () => {
tests/selectSimilarEntryPoints.test.tsx:91:  it("context menu offers select similar", async () => {
tests/selectSimilarEntryPoints.test.tsx:111:  it("command palette offers select similar", async () => {
tests/selectSimilarEntryPoints.test.tsx:139:  it("Ctrl+Alt+A selects similar and Ctrl+A selects all", async () => {
tests/selectSimilarEntryPoints.test.tsx:159:  it("help dialog lists the select similar shortcut", async () => {
import React from "react";

import type { ExcalidrawElement } from "@excalidraw/element/types";

import { Excalidraw } from "../index";
import { API } from "../tests/helpers/api";
import { Keyboard, Pointer } from "../tests/helpers/ui";
import { act, render } from "../tests/test-utils";

import { actionSelectSimilar } from "./actionSelectSimilar";

const { h } = window;

const mouse = new Pointer("mouse");

type RectOptions = Partial<
  Pick<
    ExcalidrawElement,
    | "x"
    | "y"
    | "width"
    | "height"
    | "strokeColor"
    | "backgroundColor"
    | "isDeleted"
    | "locked"
    | "groupIds"
    | "frameId"
    | "boundElements"
  >
>;

const rect = (opts: RectOptions = {}) =>
  API.createElement({
    strokeColor: "#ff0000",
    backgroundColor: "transparent",
    ...opts,
    type: "rectangle",
  });

const execute = () => {
  act(() => {
    h.app.actionManager.executeAction(actionSelectSimilar);
  });
};

const select = (...elements: { id: string }[]) => {
  API.setAppState({
    selectedElementIds: Object.fromEntries(
      elements.map((element) => [element.id, true as const]),
    ),
  });
};

const expectSelected = (
... [15949 more characters]
````
</details>

**10. Bash** 
````
cd /work/excalidraw; git status --short; (pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx packages/excalidraw/tests/contextmenu.test.tsx packages/common/src/colors.test.ts 2>&1 | tail -25); pnpm test:typecheck 2>&1 | tail -5; pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components 2>&1 | tail -10; git status --short
````
<details><summary>result, 1794 chars</summary>

````
   ✓ actionSelectSimilar > matches by type, colours and font family 1247ms
   ✓ actionSelectSimilar > extends the selection to similar elements 369ms
   ✓ actionSelectSimilar > selects whole groups without locked members 428ms
   ✓ actionSelectSimilar > limits the search to the edited group or common frame 542ms
   ✓ actionSelectSimilar > is unavailable without a selection, in view mode or while editing points 318ms
 ✓ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx (4 tests) 3739ms
   ✓ select similar entry points > context menu offers select similar 1732ms
   ✓ select similar entry points > command palette offers select similar 1144ms
   ✓ select similar entry points > Ctrl+Alt+A selects similar and Ctrl+A selects all 484ms
   ✓ select similar entry points > help dialog lists the select similar shortcut 379ms
 ✓ packages/excalidraw/tests/contextmenu.test.tsx (14 tests) 6140ms
   ✓ contextMenu element > shows context menu for canvas 873ms
   ✓ contextMenu element > shows context menu for element 946ms
   ✓ contextMenu element > shows context menu for element 697ms
   ✓ contextMenu element > shows 'Group selection' in context menu for multiple selected elements 631ms
   ✓ contextMenu element > shows 'Ungroup selection' in context menu for group inside selected elements 1020ms
   ✓ contextMenu element > selecting 'Copy styles' in context menu copies styles 422ms
   ✓ contextMenu element > selecting 'Add to library' in context menu adds element to library 377ms
   ✓ contextMenu element > selecting 'Bring to front' in context menu brings element to front 329ms

 Test Files  4 passed (4)
      Tests  65 passed (65)
   Start at  13:04:55
   Duration  14.38s (transform 5.67s, setup 1.67s, collect 19.54s, tests 13.31s, environment 1.87s, prepare 328ms)

$ tsc
````
</details>

All the existing verifications pass. Next I'm checking the claims the tests may not cover, using code reading, temporary probe tests and mutations.


**11. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 300,440p components/CommandPalette/CommandPalette.tsx; sed -n 705,725p components/CommandPalette/CommandPalette.tsx; sed -n 150,300p components/App.contextMenu.tsx; sed -n 120,160p actions/manager.tsx; grep -n "getFramesSelectedViaGroups = " -A35 components/App.selection.ts; grep -n "withLinearElementEditor = " -A30 components/App.selection.ts; grep -n "selectGroupsForSelectedElements = \|const selectGroupsForSelectedElements\|const _selectGroups\|selectGroupsForSelectedElements" components/App.selection.ts ../element/src/groups.ts | head
````
<details><summary>result, 14625 chars</summary>

````
        return action.icon(uiAppState, app.scene.getNonDeletedElements());
      }
      return action.icon;
    };

    let commandsFromActions: CommandPaletteItem[] = [];

    const actionToCommand = (
      action: Action,
      category: string,
      transformer?: (
        command: CommandPaletteItem,
        action: Action,
      ) => CommandPaletteItem,
    ): CommandPaletteItem => {
      const command: CommandPaletteItem = {
        id: action.name,
        label: getActionLabel(action),
        icon: getActionIcon(action),
        category,
        shortcut: getShortcutFromShortcutName(action.name as ShortcutName),
        keywords: action.keywords,
        predicate: action.predicate,
        // same rule as for the action's shortcut: in view mode only actions
        // which opt in can run
        viewMode:
          action.viewMode === true || VIEW_MODE_ACTIONS.has(action.name),
        perform: () => {
          actionManager.executeAction(action, "commandPalette");
        },
      };

      return transformer ? transformer(command, action) : command;
    };

    if (uiAppState && app.scene && actionManager) {
      const elementsCommands: CommandPaletteItem[] = [
        actionManager.actions.group,
        actionManager.actions.ungroup,
        actionManager.actions.cut,
        actionManager.actions.copy,
        actionManager.actions.deleteSelectedElements,
        actionManager.actions.wrapSelectionInFrame,
        actionManager.actions.toggleWrap,
        actionManager.actions.copyStyles,
        actionManager.actions.pasteStyles,
        actionManager.actions.bringToFront,
        actionManager.actions.bringForward,
        actionManager.actions.sendBackward,
        actionManager.actions.sendToBack,
        actionManager.actions.alignTop,
        actionManager.actions.alignBottom,
        actionManager.actions.alignLeft,
        actionManager.actions.alignRight,
        actionManager.actions.alignVerticallyCentered,
        actionManager.actions.alignHorizontallyCentered,
        actionManager.actions.duplicateSelection,
        actionManager.actions.flipHorizontal,
        actionManager.actions.flipVertical,
        actionManager.actions.zoomToFitSelection,
        actionManager.actions.zoomToFitSelectionInViewport,
        actionManager.actions.increaseFontSize,
        actionManager.actions.decreaseFontSize,
        actionManager.actions.toggleLinearEditor,
        actionManager.actions.cropEditor,
        actionManager.actions.
... [12125 more characters]
````
</details>

**12. Bash** 
````
cd /work/excalidraw; cat > /tmp/mut.py <<'EOF'
import subprocess,sys
F="packages/excalidraw/actions/actionSelectSimilar.ts"
orig=open(F).read()
M={
"locked candidates allowed":("      !element.locked &&\n",""),
"frames allowed as references":("(element) => !isFrameLikeElement(element),\n  );","(element) => true,\n  );"),
"locked selected kept as targets":("...selectedElements.filter((element) => !element.locked),","...selectedElements,"),
"no-match records undo":("CaptureUpdateAction.EVENTUALLY","CaptureUpdateAction.IMMEDIATELY"),
"no-match overwrites selection":("          ...appState,\n          toast: { message: t(\"toast.noSimilarElements\") },","          ...appState,\n          ...selectionState,\n          selectedElementIds,\n          toast: { message: t(\"toast.noSimilarElements\") },"),
"shift accepted":("    !event.shiftKey &&\n",""),
"match on event.key":("event.code === CODES.A","event.key === KEYS.A"),
}
try:
  for n,(a,b) in M.items():
    assert orig.count(a)==1,n
    open(F,"w").write(orig.replace(a,b))
    r=subprocess.run("pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx",shell=True,capture_output=True,text=True)
    print(n,"SURVIVES" if r.returncode==0 else "killed")
finally: open(F,"w").write(orig)
EOF
python3 -I /tmp/mut.py
cat > packages/excalidraw/actions/zz_probe.test.tsx <<'EOF'
import React from "react";
import { Excalidraw } from "../index";
import { API } from "../tests/helpers/api";
import { act, render } from "../tests/test-utils";
import { actionSelectSimilar } from "./actionSelectSimilar";
const { h } = window;
const rect = (o: any = {}) => API.createElement({ type: "rectangle", strokeColor: "#ff0000", backgroundColor: "transparent", ...o });
const run = (els: any[], sel: any[]) => {
  API.setElements(els);
  API.setAppState({ selectedElementIds: Object.fromEntries(sel.map((e) => [e.id, true as const])) });
  act(() => { h.app.actionManager.executeAction(actionSelectSimilar); });
  return { ids: Object.keys(h.state.selectedElementIds), toast: h.state.toast?.message, groups: h.state.selectedGroupIds, linear: !!h.state.selectedLinearElement };
};
describe("probe", () => {
  beforeEach(async () => { await render(<Excalidraw />); });
  it("frame + outside rect, lookalike inside frame", () => {
    const f = API.createElement({ type: "frame", id: "f" });
    const child = rect({ id: "child", frameId: "f" });
    const out = rect({ id: "out" });
    console.log("P1", JSON.stringify(run([child, f, out], [f, out])));
  });
  it("frame + outside rect, lookalikes inside and outside", () => {
    const f = API.createElement({ type: "frame", id: "f" });
    console.log("P2", JSON.stringify(run([rect({ id: "child", frameId: "f" }), f, rect({ id: "out" }), rect({ id: "out2" })], [f, { id: "out" }])));
  });
  it("lookalike grouped with a frame", () => {
    const f = API.createElement({ type: "frame", id: "f", groupIds: ["g"] });
    console.l
... [1054 more characters]
````
<details><summary>result, 850 chars</summary>

````
locked candidates allowed SURVIVES
frames allowed as references SURVIVES
locked selected kept as targets SURVIVES
no-match records undo SURVIVES
no-match overwrites selection SURVIVES
shift accepted SURVIVES
match on event.key killed
P1 {"ids":["f","out"],"toast":"No similar elements","groups":{},"linear":false}
P2 {"ids":["f","out","out2"],"toast":"3 elements selected","groups":{},"linear":false}
P3 {"ids":["ref","m","f"],"toast":"3 elements selected","groups":{"g":true},"linear":false}
P4 {"ids":["a"],"toast":"No similar elements","groups":{},"linear":false}
 Test Files  1 passed (1)
      Tests  4 passed (4)
packages/common/src/keys.ts:20:  A: "KeyA",
packages/excalidraw/actions/actionSelectSimilar.ts:99:    event.code === CODES.A,
 packages/excalidraw/locales/en.json | 6 +++++-
 1 file changed, 5 insertions(+), 1 deletion(-)
tc=0
es=0
````
</details>

**13. Bash** 
````
cd /work/excalidraw; cat > /tmp/mut2.py <<'EOF'
import subprocess
A="packages/excalidraw/actions/actionSelectSimilar.ts"
M=[("selectAll ignores !altKey","packages/excalidraw/actions/actionSelectAll.ts"," && !event.altKey",""),
("locked removal dropped",A,"delete selectedElementIds[element.id];",""),
("group limit dropped",A,"(!editingGroupId || element.groupIds.includes(editingGroupId)) &&",""),
("frame limit dropped",A,"(!commonFrameId || element.frameId === commonFrameId) &&",""),
("change not captured",A,"CaptureUpdateAction.IMMEDIATELY","CaptureUpdateAction.EVENTUALLY"),
("perform guard dropped",A,"if (!isAvailable(elements, appState)) {","if (false) {"),
("predicate always true",A,"predicate: (elements, appState) => isAvailable(elements, appState),","predicate: () => true,"),
]
for n,f,a,b in M:
    o=open(f).read(); assert o.count(a)==1,n
    try:
        open(f,"w").write(o.replace(a,b))
        r=subprocess.run("pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx",shell=True,capture_output=True)
        print(n,"SURVIVES" if r.returncode==0 else "killed")
    finally: open(f,"w").write(o)
EOF
python3 -I /tmp/mut2.py; rm /tmp/mut.py /tmp/mut2.py; git status --short; ursus check --strict; ursus lint; ls /work/handoff
````
<details><summary>result, 278 chars</summary>

````
selectAll ignores !altKey killed
locked removal dropped killed
group limit dropped killed
frame limit dropped killed
change not captured killed
perform guard dropped killed
predicate always true killed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 14 node(s))
````
</details>

**14. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log: spec-graph audit

- **Skill, step 1 (scope)** (minor). "Audit against the whole graph", but the skill and workflow.md speak only of behaviors. The policy, domain and decision nodes have their own claims and verifications. Wanted: say whether they get verdicts. Did: gave every node a verdict.
- **Skill, step 3 (verdicts)** (major). No verdict fits "code follows one node and thereby breaks another" (DEC-SIM-SELECT "frames win" vs SIM-01 "what was selected stays selected"). `check --strict` and `lint` do not see it. Wanted: a "nodes conflict" verdict. Did: reported it as its own verdict.
- **Skill, step 3 (weak verification)** (minor). No method is given for showing that a test "would pass with the behavior broken", and "read-only until step 4" seems to rule out the obvious one. Did: temporarily mutated the source, ran the two test files, restored it.
EOF
cd /work/excalidraw; git status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**The code matches the graph apart from one conflict inside the graph itself, which affects SIM-01 when frames are involved.** Several tests are also too weak to catch a broken implementation.

The four relevant test files pass (65 tests), and typecheck, eslint, `ursus check --strict` and `ursus lint` are clean. I changed nothing in the repository; temporary edits and probe tests are reverted.

In the table, "weak" means I broke that rule in the code and the two `selectSimilar` test files still passed.

| Node | Verdict | Evidence |
|---|---|---|
| SIM-01 (extend selection) | **Nodes conflict** (details below) | Probe tests; `components/App.selection.ts:299-314` |
| SIM-02 (group/frame limit) | Holds | Removing either limit fails a test |
| SIM-03 (result message) | Holds; weak verification | Two breaks pass: recording an undo entry when nothing matches, and overwriting the selection in that case |
| SIM-04 (undo) | Holds | Not capturing the change fails a test |
| SIM-05 (unavailable states) | Holds | Removing the `predicate` or the guard in `perform` fails a test |
| SIM-06 (context menu) | Holds; node wording is incomplete | `App.contextMenu.tsx`; its tests pass |
| SIM-07 (command palette) | Holds; node wording is incomplete | `CommandPalette.tsx` requires a selection and the action's `predicate` |
| SIM-08 (shortcut) | Holds; weak verification | Accepting Shift as well passes. Tested in jsdom only, not in a real browser or on macOS |
| SIM-09 (help dialog) | Holds | Test passes; the position after "Select all" I checked by reading `HelpDialog.tsx` |
| DOM-SIM-MATCH (what is similar) | Holds; weak verification | Two breaks pass: allowing locked candidates, and using frames as references |
| DEC-SIM-SELECT (selection helper) | Holds; weak verification; part of the conflict | Keeping locked selected elements as targets passes |
| DEC-SIM-KEYS (key matching) | Holds; weak verification | Dropping `!event.shiftKey` passes; dropping `!event.altKey` from select all fails a test |
| POL-SIM-CONV (conventions) | Holds; weak verification | Typecheck and eslint can't check the icon, tracking, exact English texts or "en.json only". I checked these by reading the code and diff |

SIM, the feature node, only groups the others and has no verification of its own.

All paths are under `packages/excalidraw/`.

### The conflict: SIM-01 against DEC-SIM-SELECT
SIM-01 says every similar element is added and what was selected stays selected. DEC-SIM-SELECT requires a helper in which a selected frame takes precedence over its children. The code follows the decision.

- **Lookalike inside a selected frame:** with a frame and an outside rectangle selected, a matching rectangle inside the frame is not added. The message says "No similar elements". With another match outside the frame, the count leaves the inside one out.
- **Frame in a group:** a child of the frame and an outside rectangle are selected. The rectangle has a match that is grouped with the frame. The action selects the frame and **deselects the child you had selected**.

**Recommendation:** treat the first case as intended and say so in SIM-01 and SIM-03. It matters for restyling, because restyling the selected frame does not restyle that child. The second case is rarer and contradicts "stays selected" outright. I would fix it in code unless you accept that frames always win. Which side changes is your call.

### Other suggested changes (none made)
- **SIM-06 and SIM-07 wording:** both promise the entry whenever view mode is off and there is a selection. SIM-05 and the code also hide it while a line's points are being edited. Add that exception to both.
- **Missing test assertions:**
  - A locked match inside a group must not pull in the rest of the group.
  - With only a frame selected, nothing should match.
  - A run with no match should leave the selection and undo history untouched.
  - A locked selected element in a group should not be used as a target.
  - Ctrl+Shift+Alt+A should not run the action.

I did not run the full test suite. The work log is at `/work/handoff/worklog.md`.
