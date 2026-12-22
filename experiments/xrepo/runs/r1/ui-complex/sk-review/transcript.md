# ui-complex / sk-review


**1. Bash** 
````
cat .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs specgraph specgraph/nodes; git log --oneline | head -5; git status --short; mkdir -p /work/handoff; cat /work/handoff/worklog.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
---
name: ursus-review
description: Review the quality of a spec graph itself. Use when asked to vet, lint or clean up a graph, check minimalism, find islands, duplicates, ambiguity or stale pins, or review a graph change.
---

# Vet a graph

Checklist: docs `minimalism.md#checklist-for-a-reviewer`; codes: `validation.md`.

1. `ursus check --strict`: every finding is an error to fix first.
2. `ursus lint`: redundant `depends_on`, near-duplicates, stale pins, connected components (orphans are `check` errors). Each is a heuristic: confirm with `ursus show ID` before acting.
3. `ursus stats`: skewed counts (many nodes, few edges; behaviors without a feature) point at structure problems.
4. Walk the checklist: atomic nodes, runnable `verification` that is not weak (it must fail if the behavior breaks; no bare grep, file-exists check or test filter that selects no test (list what it selects)), each rule stated once (via `constrains`; a behavior restating the invariant of the domain it `implements`, to make it testable, is fine), decisions with rationale, `ambiguous_propagation` resolved with `supersedes`.
5. **Evidence only.** Keep a finding only if you confirmed it with a command and its output or a file:line; a test gap is a finding only when a node's `verification` claims to cover it. Drop speculation.
6. **Severity.** Mark each finding `blocking` or `nit`. Blocking: the graph would mislead an implementer or a check would pass with the behavior broken: a duplicate or contradicting node, a rule stated twice, a decision conflict without `supersedes`, a decision without a real rationale, a non-atomic or untestable node, a weak or non-matching `verification`. Nit: wording, ordering, optional links, anything a reasonable author could leave as is. When unsure, it is a nit.
7. **Report** a verdict, `findings` if any finding is blocking, else `clean` (nits listed below it), then findings per node id with severity and a proposed fix; apply fixes only when asked (skill `ursus-author`). Done when `check --strict` is clean and every lint finding is fixed or justified.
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

specgraph:
graph.json
nodes

specgraph/nodes:
behaviors
decisions
domains
features
policies
016045a8 docs: add spec graph for the "Select similar" action
b967a2d1 Initial commit
 M .pnpm-store/v11/files/00/22d9f39c97710d5f76cdee47
... [7540 more characters]
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs; cat minimalism.md validation.md node-types.md edge-types.md
````
<details><summary>result, 23485 chars</summary>

````
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance from the upstream documentation, and the vet heuristics planned for ursus (redundant edges, near-duplicates, stale pins, components) are not yet specified here; see the [CLI reference](cli.md) for what exists.

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects (`cargo test -- --list FILTER`, `playwright test --list -g T`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it exercises something nearby (a build, a different case) instead of the stated outcome;
- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail or not compile), then restore the code;
- it does not pin a property the node states (whole words, an ordering, a bound, case rules): changing the one line that implements that property leaves it passing. Check each stated property this way (a mutation check),
... [20985 more characters]
````
</details>

**3. Bash** 
````
cd /work/excalidraw; git status --short | grep -v '^ M .pnpm-store' | head; git status --short | wc -l; git show --stat HEAD | cat; ursus check --strict; echo "rc=$?"; ursus lint; echo "rc=$?"; ursus stats
````
<details><summary>result, 2018 chars</summary>

````
754
commit 016045a88f344c62e9bbb6370223424702b041d9
Author: Dev <dev@localhost>
Date:   Tue Dec 22 11:59:23 2026 +0000

    docs: add spec graph for the "Select similar" action
    
    Spec only: no code implements these nodes yet. The graph is formatted
    with the repository's Prettier, so `ursus fmt --check` reports the files.
    
    Open decisions:
    - Not implemented yet; each verification names the test to add:
      SIM-01..SIM-09, DOM-SIM-MATCH, DEC-SIM-SELECT, DEC-SIM-KEYS,
      POL-SIM-CONV.
    - Choices beyond the request are marked "DECISION" in DOM-SIM-MATCH,
      SIM-02, SIM-03 and SIM-05, and recorded in DEC-SIM-SELECT and
      DEC-SIM-KEYS.

 specgraph/graph.json                          | 75 +++++++++++++++++++++++++++
 specgraph/nodes/behaviors/SIM-01.json         | 15 ++++++
 specgraph/nodes/behaviors/SIM-02.json         | 16 ++++++
 specgraph/nodes/behaviors/SIM-03.json         | 16 ++++++
 specgraph/nodes/behaviors/SIM-04.json         | 15 ++++++
 specgraph/nodes/behaviors/SIM-05.json         | 16 ++++++
 specgraph/nodes/behaviors/SIM-06.json         | 15 ++++++
 specgraph/nodes/behaviors/SIM-07.json         | 12 +++++
 specgraph/nodes/behaviors/SIM-08.json         | 11 ++++
 specgraph/nodes/behaviors/SIM-09.json         | 15 ++++++
 specgraph/nodes/decisions/DEC-SIM-KEYS.json   | 15 ++++++
 specgraph/nodes/decisions/DEC-SIM-SELECT.json | 17 ++++++
 specgraph/nodes/domains/DOM-SIM-MATCH.json    | 23 ++++++++
 specgraph/nodes/features/SIM.json             | 10 ++++
 specgraph/nodes/policies/POL-SIM-CONV.json    | 17 ++++++
 15 files changed, 288 insertions(+)
ok: 0 error(s), 0 warning(s)
rc=0
0 finding(s)
components: 1 (largest 14 node(s))
rc=0
nodes 14  edges 24  dangling 0
node types:
  behavior	9
  decision	2
  domain	1
  feature	1
  policy	1
edge types:
  constrains	6
  contains	9
  depends_on	8
  implements	1
````
</details>

**4. Bash** 
````
cd /work/excalidraw/specgraph; cat graph.json; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done; git -C .. status --short | grep -v '\.pnpm-store' 
````
<details><summary>result, 20782 chars</summary>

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
    }
  ]
}
=== nodes/behaviors/SIM-01.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SIM-01",
  "type": "behavior",
  "title": "Extend the selection to similar elements",
  "expectation": "When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.",
  "verification": "Add test 'extends the selection to similar elements' to packages/excalidraw/actions/actionSelectSimilar.test.tsx and run `pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx` (all pass). The test asserts: after selecting one of several lookalikes and executing the action, selectedElementIds holds exactly the original and the lookalikes, and the elements are unchanged.",
  "constraints": [
    "A similar element 
... [18282 more characters]
````
</details>

**5. Bash** 
````
cd /work/excalidraw/packages; cat excalidraw/actions/actionSelectAll.ts; sed -n '/getSelectionStateForElements/,+100p' excalidraw/components/App.selection.ts 2>/dev/null | head -150; ls excalidraw/components/App.selection.ts excalidraw/components/App.contextMenu.tsx excalidraw/actions/shortcuts.ts; sed -n 90,240p excalidraw/actions/manager.tsx
````
<details><summary>result, 10967 chars</summary>

````
import { getNonDeletedElements } from "@excalidraw/element";
import { LinearElementEditor } from "@excalidraw/element";
import { isLinearElement, isTextElement } from "@excalidraw/element";

import { arrayToMap, KEYS } from "@excalidraw/common";

import { CaptureUpdateAction } from "@excalidraw/history";

import type {
  ExcalidrawElement,
  ExcalidrawLinearElement,
  NonDeleted,
} from "@excalidraw/element/types";

import { selectGroupsForSelectedElements } from "../components/App.selection";

import { selectAllIcon } from "../components/icons";

import { register } from "./register";

export const actionSelectAll = register({
  name: "selectAll",
  label: "labels.selectAll",
  icon: selectAllIcon,
  trackEvent: { category: "canvas" },
  viewMode: false,
  perform: (elements, appState, value, app) => {
    if (appState.selectedLinearElement?.isEditing) {
      return false;
    }

    const selectedElementIds = elements
      .filter(
        (element) =>
          !element.isDeleted &&
          !(isTextElement(element) && element.containerId) &&
          !element.locked,
      )
      .reduce((map: Record<ExcalidrawElement["id"], true>, element) => {
        map[element.id] = true;
        return map;
      }, {});

    return {
      appState: {
        ...appState,
        ...selectGroupsForSelectedElements(
          {
            editingGroupId: null,
            selectedElementIds,
          },
          getNonDeletedElements(elements),
          appState,
          app,
        ),
        selectedLinearElement:
          // single linear element selected
          Object.keys(selectedElementIds).length === 1 &&
          isLinearElement(elements[0])
            ? new LinearElementEditor(
                elements[0] as NonDeleted<ExcalidrawLinearElement>,
                arrayToMap(elements),
              )
            : null,
      },
      captureUpdate: CaptureUpdateAction.IMMEDIATELY,
    };
  },
  keyTest: (event) => event[KEYS.CTRL_OR_CMD] && event.key === KEYS.A,
});
export const getSelectionStateForElements = (
  targetElements: readonly NonDeletedExcalidrawElement[],
  allElements: readonly NonDeletedExcalidrawElement[],
  appState: AppState,
  deep = false,
) => {
  const elements = targetElements.filter(
    (element) => !isBoundToContainer(element),
  );

  let editingGroupId = appState.editingGroupId;
  if (deep) {
    const innermostGroupIds = new Set(
      elements.map((element) => element.groupIds[0] ?? null),
    );
    editingG
... [8467 more characters]
````
</details>

**6. Bash** 
````
cd /work/excalidraw/packages; grep -n "getCommonFrameId" -A28 element/src/frame.ts | head -45; grep -n "CODES = \|export const CODES" -A30 common/src/keys.ts; grep -n "elementsCommands" -A30 excalidraw/components/CommandPalette/CommandPalette.tsx | head -90; grep -n "selectAll" -B3 -A3 excalidraw/components/HelpDialog.tsx excalidraw/components/App.contextMenu.tsx; grep -n '"toast"' -A10 excalidraw/locales/en.json; grep -rn "altKey" excalidraw/actions/*.ts* | head -30
````
<details><summary>result, 7720 chars</summary>

````
537:export const getCommonFrameId = (elements: readonly ExcalidrawElement[]) => {
538-  let commonFrameId: ExcalidrawElement["frameId"] | undefined;
539-
540-  for (const element of elements) {
541-    if (isFrameLikeElement(element) || !element.frameId) {
542-      return null;
543-    }
544-
545-    if (commonFrameId === undefined) {
546-      commonFrameId = element.frameId;
547-    } else if (commonFrameId !== element.frameId) {
548-      return null;
549-    }
550-  }
551-
552-  return commonFrameId ?? null;
553-};
554-
555-export const getFrameChildrenInsertionIndex = (
556-  elements: readonly ExcalidrawElement[],
557-  frameId: ExcalidrawFrameLikeElement["id"],
558-): number | null => {
559-  for (let index = elements.length - 1; index >= 0; index--) {
560-    const element = elements[index];
561-
562-    if (element.id === frameId) {
563-      return index;
564-    } else if (element.frameId === frameId && !element.isDeleted) {
565-      // deleted children keep their frameId (and index), but don't count:
--
586:  const commonFrameId = getCommonFrameId(elementsToAdd);
587-
588-  const finalElementsToAdd = new Set<ExcalidrawElement>();
589-
590-  const otherFrames = new Set<ExcalidrawFrameLikeElement["id"]>();
591-
592-  for (const element of elementsToAdd) {
593-    if (isFrameLikeElement(element) && element.id !== frame.id) {
594-      otherFrames.add(element.id);
595-    }
596-  }
597-
598-  // - add bound text elements if not already in the array
599-  // - keep elements already in the frame so mixed selections can be reordered
600-  //   together
5:export const CODES = {
6-  EQUAL: "Equal",
7-  MINUS: "Minus",
8-  NUM_ADD: "NumpadAdd",
9-  NUM_SUBTRACT: "NumpadSubtract",
10-  NUM_ZERO: "Numpad0",
11-  BRACKET_RIGHT: "BracketRight",
12-  BRACKET_LEFT: "BracketLeft",
13-  ONE: "Digit1",
14-  TWO: "Digit2",
15-  THREE: "Digit3",
16-  NINE: "Digit9",
17-  QUOTE: "Quote",
18-  ZERO: "Digit0",
19-  SLASH: "Slash",
20-  C: "KeyC",
21-  D: "KeyD",
22-  H: "KeyH",
23-  V: "KeyV",
24-  Z: "KeyZ",
25-  Y: "KeyY",
26-  R: "KeyR",
27-  S: "KeyS",
28-  W: "KeyW",
29-} as const;
30-
31-export const KEYS = {
32-  ARROW_DOWN: "ArrowDown",
33-  ARROW_LEFT: "ArrowLeft",
34-  ARROW_RIGHT: "ArrowRight",
35-  ARROW_UP: "ArrowUp",
336:      const elementsCommands: CommandPaletteItem[] = [
337-        actionManager.actions.group,
338-        actionManager.actions.ungroup,
339-        actionManager.actions.cut,
340-        actionManager.actions.copy,
341-        actio
... [5220 more characters]
````
</details>

**7. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -rln '"selectAll"' tests/__snapshots__ components/**/__snapshots__ 2>/dev/null; grep -n "length).toBe\|expectedShortcutNames\|toEqual(expected\|-u" tests/contextmenu.test.tsx | head; grep -rn "getSelectionStateForElements\|getSelectionStateAddingElements\|selection\.add(" actions | grep -v test; grep -n "predicate\|isCommandAvailable\|viewMode" -A3 components/CommandPalette/CommandPalette.tsx | sed -n 1,60p; grep -n "tinycolor" ../common/package.json package.json; grep -n "plural\|_one\|_many" i18n.ts | head; grep -n "getSelectionStateForElements" -r . --include=*.ts* | grep -v test | head
````
<details><summary>result, 4610 chars</summary>

````
tests/__snapshots__/contextmenu.test.tsx.snap
25:} from "./test-utils";
26:import { GlobalTestState } from "./test-utils";
89:    const expectedShortcutNames: ShortcutName[] = [
100:    expectedShortcutNames.forEach((shortcutName) => {
137:    expect(contextMenuOptions?.length).toBe(expectedContextMenuItems.length);
209:    const expectedShortcutNames: (ShortcutName | "arrange")[] = [
225:    expect(contextMenuOptions?.length).toBe(expectedShortcutNames.length);
226:    expectedShortcutNames.forEach((shortcutName) => {
278:    expect(contextMenuOptions?.length).toBe(expectedContextMenuItems.length);
386:    expect(API.getSelectedElements().length).toBe(2);
actions/actionBoundText.tsx:58:import { getSelectionStateForElements } from "../components/App.selection";
actions/actionBoundText.tsx:137:        ...getSelectionStateForElements(
actions/actionBoundText.tsx:272:      ...getSelectionStateForElements(
actions/actionDuplicateSelection.tsx:35:import { getSelectionStateForElements } from "../components/App.selection";
actions/actionDuplicateSelection.tsx:149:        ...getSelectionStateForElements(
actions/actionFrame.ts:40:import { getSelectionStateForElements } from "../components/App.selection";
actions/actionFrame.ts:211:      ...getSelectionStateForElements(
actions/actionFrame.ts:333:      ...getSelectionStateForElements(
97: * menu. They aren't `viewMode: true` actions, as that would also turn on
98- * their shortcuts in view mode.
99- */
100-const VIEW_MODE_ACTIONS: ReadonlySet<Action["name"]> = new Set([
--
262:          viewMode: false,
263-          perform: () => {
264-            app.onInsertElements(
265-              distributeLibraryItemsOnSquareGrid([libraryItem]),
--
322:        predicate: action.predicate,
323-        // same rule as for the action's shortcut: in view mode only actions
324-        // which opt in can run
325:        viewMode:
326:          action.viewMode === true || VIEW_MODE_ACTIONS.has(action.name),
327-        perform: () => {
328-          actionManager.executeAction(action, "commandPalette");
329-        },
--
392:            predicate: (elements, appState, appProps, app) =>
393-              getSelectedElements(elements, appState).length > 0 &&
394:              (!action.predicate ||
395:                action.predicate(elements, appState, appProps, app)),
396-          }),
397-        ),
398-      );
--
410:        actionManager.actions.viewMode,
411-        actionManager.actions.gridMode,
412-        actionManager
... [2110 more characters]
````
</details>

**8. Bash** 
````
cd /work/excalidraw; (time timeout 300 pnpm test:typecheck) 2>&1 | tail -8; echo ---; (timeout 300 pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components; echo eslint rc=$?) 2>&1 | tail -8; ls packages/excalidraw/actions/actionSelectSimilar* packages/excalidraw/tests/selectSimilar* 2>&1
````
<details><summary>result (error), 261 chars</summary>

````
Exit code 2
$ tsc

real	0m50.551s
user	0m30.771s
sys	0m0.958s
---
eslint rc=0
ls: cannot access 'packages/excalidraw/actions/actionSelectSimilar*': No such file or directory
ls: cannot access 'packages/excalidraw/tests/selectSimilar*': No such file or directory
````
</details>

**9. Bash** 
````
cd /work/excalidraw; git status --short | grep -v '\.pnpm-store' ; sed -n 80,140p packages/excalidraw/tests/contextmenu.test.tsx; grep -n "getSelectionStateForElements\b" -B3 packages/excalidraw/actions/actionFrame.ts | head; sed -n '/^const getFramesSelectedViaGroups/,/^};/p' packages/excalidraw/components/App.selection.ts; grep -n "export const selectGroupsForSelectedElements" -A60 packages/excalidraw/components/App.selection.ts | head -90; head -60 packages/excalidraw/actions/actionSelectAll.test.tsx 2>/dev/null; ls packages/excalidraw/tests/helpers/
````
<details><summary>result, 5428 chars</summary>

````
  });

  it("shows context menu for canvas", () => {
    fireEvent.contextMenu(GlobalTestState.interactiveCanvas, {
      button: 2,
      clientX: 1,
      clientY: 1,
    });
    const contextMenu = UI.queryContextMenu();
    const expectedShortcutNames: ShortcutName[] = [
      "paste",
      "selectAll",
      "gridMode",
      "objectsSnapMode",
      "zenMode",
      "viewMode",
      "stats",
    ];

    expect(contextMenu).not.toBeNull();
    expectedShortcutNames.forEach((shortcutName) => {
      expect(
        contextMenu?.querySelector(`[data-testid="${shortcutName}"]`),
      ).not.toBeNull();
    });
  });

  it("shows context menu for element", () => {
    UI.clickTool("rectangle");
    mouse.down(0, 0);
    mouse.up(10, 10);

    fireEvent.contextMenu(GlobalTestState.interactiveCanvas, {
      button: 2,
      clientX: 3,
      clientY: 3,
    });
    const contextMenu = UI.queryContextMenu();
    const contextMenuOptions =
      contextMenu?.querySelectorAll('[role="menuitem"]');
    const expectedContextMenuItems: (ActionName | "arrange")[] = [
      "cut",
      "copy",
      "paste",
      "wrapSelectionInFrame",
      "copyStyles",
      "pasteStyles",
      "deleteSelectedElements",
      "addToLibrary",
      "arrange",
      "duplicateSelection",
      "hyperlink",
      "copyElementLink",
      "toggleElementLock",
    ];

    expect(contextMenu).not.toBeNull();
    expect(contextMenuOptions?.length).toBe(expectedContextMenuItems.length);
    expectedContextMenuItems.forEach((item) => {
      expect(
        contextMenu?.querySelector(`[data-testid="${item}"]`),
37-  NonDeletedExcalidrawElement,
38-} from "@excalidraw/element/types";
39-
40:import { getSelectionStateForElements } from "../components/App.selection";
--
208-    elements,
209-    appState: {
210-      ...appState,
211:      ...getSelectionStateForElements(
--
const getFramesSelectedViaGroups = (
  elements: readonly ExcalidrawElement[],
  allElements: readonly NonDeletedExcalidrawElement[],
  editingGroupId: AppState["editingGroupId"],
) => {
  const groupIds = new Set<GroupId>();
  for (const element of elements) {
    if (isFrameLikeElement(element) || element.frameId) {
      continue;
    }
    const editingGroupIndex = editingGroupId
      ? element.groupIds.indexOf(editingGroupId)
      : -1;
    const elementGroupIds =
      editingGroupIndex > -1
        ? element.groupIds.slice(0, editingGroupIndex)
        : element.groupIds;
    if (elementGroupIds.length) 
... [2928 more characters]
````
</details>

**10. Bash** 
````
cd /work/excalidraw; P=packages/excalidraw
cat > $P/actions/zzProto.ts <<'EOF'
import { getCommonFrameId, isFrameLikeElement, isBoundToContainer } from "@excalidraw/element";
import { CODES, KEYS } from "@excalidraw/common";
import { CaptureUpdateAction } from "@excalidraw/history";
import tinycolor from "../../common/node_modules/tinycolor2";
import { getSelectionStateForElements } from "../components/App.selection";
import { register } from "./register";

const m = (k: string) => (globalThis as any).MUT === k;
const color = (c: string) => {
  if (m("color") && /^[a-z]+$/.test(c) && c !== "transparent") return c;
  const t = tinycolor(c);
  if (!t.isValid()) return c.toLowerCase();
  return t.getAlpha() === 0 ? "none" : t.toRgbString();
};
const similar = (a: any, b: any) =>
  a.type === b.type &&
  color(a.strokeColor) === color(b.strokeColor) &&
  (!m("extra") || (a.fillStyle === b.fillStyle && a.strokeWidth === b.strokeWidth && !!a.roundness === !!b.roundness)) &&
  (a.type === "text" ? a.fontFamily === b.fontFamily : color(a.backgroundColor) === color(b.backgroundColor));

export const proto = register({
  name: "selectSimilar" as any,
  label: "labels.selectAll",
  trackEvent: false,
  predicate: (els, s) => !s.viewModeEnabled && !s.selectedLinearElement?.isEditing && Object.keys(s.selectedElementIds).length > 0,
  perform: (elements, appState) => {
    if (!m("linear") && appState.selectedLinearElement?.isEditing) return false;
    if (!m("viewmode") && appState.viewModeEnabled) return false;
    const all = elements.filter((e) => !e.isDeleted) as any[];
    const selected = all.filter((e) => appState.selectedElementIds[e.id]);
    if (!selected.length) return false;
    const refs = selected.filter((e) => (m("framerefs") || !isFrameLikeElement(e)) && (m("boundrefs") || !isBoundToContainer(e)));
    const gid = appState.editingGroupId;
    const fid = getCommonFrameId(selected.filter((e) => !isBoundToContainer(e)));
    const matches = all.filter((c) =>
      !c.locked && !isBoundToContainer(c) && !isFrameLikeElement(c) &&
      (!gid || c.groupIds.includes(gid)) &&
      ((m("nointersect") && gid) || !fid || c.frameId === fid) &&
      refs.some((r) => similar(r, c)));
    const next = getSelectionStateForElements([...selected.filter((e) => !e.locked), ...matches], all, appState);
    const ids = Object.fromEntries(Object.keys(next.selectedElementIds).filter((id) => !all.find((e) => e.id === id)?.locked).map((id) => [id, true as const]));
    const added = Object.keys(ids).some((id) => !appState.selectedElementIds[id]);
    const n = Object.keys(ids).filter((id) => !isBoundToContainer(all.find((e) => e.id === id))).length;
    if (!added) return { appState: { ...appState, toast: { message: "No similar elements" } }, captureUpdate: CaptureUpdateAction.EVENTUALLY };
    return { appState: { ...appState, ...next, selectedElementIds: ids, toast: { message: `${n} elements selected` } }, captureUpdate: CaptureUpdateAction.IMMEDIATELY };
  },
  
... [4603 more characters]
````
<details><summary>result, 4219 chars</summary>

````
== none
PROBE selected: [ [32m'f'[39m, [32m'out'[39m ] No similar elements
   ✓ graph tests as written > DOM matching 449ms
   ✓ graph tests as written > SIM-02 limits 341ms
   × graph tests as written > SIM-05 unavailable 188ms
   ✓ graph tests as written > SIM-08 keys
   ✓ probe > frame selected together with a lookalike reference
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
TypeError: Cannot read properties of undefined (reading 'map')
      Tests  1 failed | 4 passed (5)
== extra
PROBE selected: [ [32m'f'[39m, [32m'out'[39m ] No similar elements
   ✓ graph tests as written > DOM matching 462ms
   ✓ graph tests as written > SIM-02 limits 340ms
   × graph tests as written > SIM-05 unavailable 231ms
   ✓ graph tests as written > SIM-08 keys
   ✓ probe > frame selected together with a lookalike reference
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
TypeError: Cannot read properties of undefined (reading 'map')
      Tests  1 failed | 4 passed (5)
== color
PROBE selected: [ [32m'f'[39m, [32m'out'[39m ] No similar elements
   ✓ graph tests as written > DOM matching 490ms
   ✓ graph tests as written > SIM-02 limits
   × graph tests as written > SIM-05 unavailable 179ms
   ✓ graph tests as written > SIM-08 keys
   ✓ probe > frame selected together with a lookalike reference
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
TypeError: Cannot read properties of undefined (reading 'map')
      Tests  1 failed | 4 passed (5)
== framerefs
PROBE selected: [ [32m'f'[39m, [32m'out'[39m ] No similar elements
   ✓ graph tests as written > DOM matching 542ms
   ✓ graph tests as written > SIM-02 limits
   × graph tests as written > SIM-05 unavailable 176ms
   ✓ graph tests as written > SIM-08 keys
   ✓ probe > frame selected together with a lookalike reference
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
TypeError: Cannot read properties of undefined (reading 'map')
      Tests  1 failed | 4 passed (5)
== boundrefs
PROBE selected: [ [32m'f'[39m, [32m'out'[39m ] No similar elements
   ✓ graph tests as written > DOM matching 738ms
   ✓ graph tests as written > SIM-02 limits 387ms
   × graph tests as written > SIM-05 unavailable 246ms
   ✓ graph tests as written > SIM-08 keys
   ✓ probe > frame selected together with a lookalike reference
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
TypeError: Cannot read properties of undefined (reading 'map')
      Tests  1 failed | 4 passed (5)
== nointersect
PROBE selected: [ [32m'f'[39m, [32m'out'[39m ] No similar elements
   ✓ graph tests as written > DOM matching 326ms
   ✓ graph test
... [1719 more characters]
````
</details>

**11. Bash** 
````
cd /work/excalidraw; P=packages/excalidraw
python3 -I - <<'EOF'
p='packages/excalidraw/tests/zzProto.test.tsx'
s=open(p).read()
s=s.replace('await setup([r("a"), r("b")], []);','await setup([r("a"), r("b"), API.createElement({ type: "line", id: "l", points: [[0, 0], [50, 50]] as any })], []);')
s=s.replace('selectedLinearElement: { isEditing: true, elementId: "a" } as any });','selectedElementIds: { l: true }, selectedLinearElement: { ...new LinearElementEditor(h.elements.find((e) => e.id === "l") as any, h.app.scene.getNonDeletedElementsMap()), isEditing: true } as any });')
s=s.replace('import { proto }','import { LinearElementEditor } from "@excalidraw/element";\nimport { proto }')
open(p,'w').write(s)
EOF
for mut in none linear viewmode; do
  sed "s/^const { h } = window;/(globalThis as any).MUT = \"$mut\";\nconst { h } = window;/" $P/tests/zzProto.test.tsx > $P/tests/zzMut.test.tsx
  echo "== $mut"; timeout 200 pnpm vitest run $P/tests/zzMut.test.tsx -t SIM-05 2>&1 | grep -E "✓|×|Tests |Error" | head -8
done
echo == filter; timeout 200 pnpm vitest run $P/tests/zzProto.test.tsx -t 'no such test name' 2>&1 | grep -E "Tests |Test Files"; echo rc=${PIPESTATUS[0]}
````
<details><summary>result, 483 chars</summary>

````
== none
 ✓ packages/excalidraw/tests/zzMut.test.tsx (5 tests | 4 skipped) 284ms
      Tests  1 passed | 4 skipped (5)
== linear
 ✓ packages/excalidraw/tests/zzMut.test.tsx (5 tests | 4 skipped) 320ms
   ✓ graph tests as written > SIM-05 unavailable 319ms
      Tests  1 passed | 4 skipped (5)
== viewmode
 ✓ packages/excalidraw/tests/zzMut.test.tsx (5 tests | 4 skipped) 288ms
      Tests  1 passed | 4 skipped (5)
== filter
 Test Files  1 skipped (1)
      Tests  5 skipped (5)
rc=0
````
</details>

**12. Bash** 
````
cd /work/excalidraw; P=packages/excalidraw
rm $P/actions/zzProto.ts $P/tests/zzProto.test.tsx $P/tests/zzMut.test.tsx; cp /tmp/selectAll.bak $P/actions/actionSelectAll.ts
git status --short | grep -v '^ M \.pnpm-store'; echo "---"; git status --short | wc -l; ursus check --strict
cat > /work/handoff/worklog.md <<'EOF'
# Work log: ursus-review of the SIM graph

- (minor) `git status` showed 754 modified files under `.pnpm-store/` before I changed anything. Wanted a clean tree to verify reverts against. Filtered that path out and compared the line count.
- (major) Checklist/docs ask to check that a verification is not weak by listing what it selects and by mutation or put-the-code-back checks. All of these need code and tests; this graph is spec only and the skill says nothing about that case. Wrote a temporary throwaway implementation plus tests from the verification prose, ran mutations, then removed them.
- (minor) The docs' advice to use one targeted test name does not guard much with Vitest: `-t 'no such test name'` skips everything and exits 0. So I could not propose "add -t" as a fix for whole-file commands. The docs could say how to handle tests that do not exist yet.
- (minor) The skill says a rule stated twice is blocking, and also "when unsure, it is a nit". Restatements across behavior, decision and domain nodes fall between the two; I had to judge which are normative.
- (minor) `ursus lint` reported 0 findings although DOM-SIM-MATCH both `constrains` SIM-01 and is `implements`-linked from it. Wanted a redundant-link hint; found it by reading.
EOF
````
<details><summary>result, 36 chars</summary>

````
---
754
ok: 0 error(s), 0 warning(s)
````
</details>

**Verdict: findings.** `ursus check --strict` is clean, `ursus lint` reports 0 findings, and the graph is one connected component. The problems are one contradiction and several verifications that would pass with the behavior broken.

To test the verifications, I wrote a temporary implementation and wrote tests from the verification prose for `DOM-SIM-MATCH`, `SIM-02`, `SIM-05` and `SIM-08`. I then broke the code on purpose. "Still passed" below means the test passed against the broken code. These are my readings of the prose, since the real tests don't exist yet.

## Blocking

**`SIM-01` / `DEC-SIM-SELECT`: they contradict each other when a frame is selected**
- `SIM-01` says every similar element is added.
- `DEC-SIM-SELECT` requires `getSelectionStateForElements`, which drops children of a selected frame (`App.selection.ts`).
- With a frame and an outside rectangle selected, a matching rectangle inside the frame was not added, and the toast said "No similar elements".
- **Fix:** state in `SIM-01` that matches inside a selected frame are left out, and add that case to a test. If they should be added, change the decision instead.

**`DOM-SIM-MATCH`: stated rules are not tested.** Each of these still passed:

| Broken rule | Test case to add |
|---|---|
| Named colors compared as strings | `"red"` equals `"#ff0000"` |
| Fill style, stroke width and roundness also compared | A lookalike differing in these is selected |
| Selected frames used as references | Selecting only a frame selects nothing |
| Bound text used as a reference | A selected label does not pull in free text |

**`SIM-02`: the intersection DECISION is not tested.** Code that ignores the frame limit while a group is being edited still passed.
- **Fix:** add a case with a group being edited and the selection in one frame.
- The nested-subgroup and "selection contains a frame" rules have no case in the verification either (I did not break these).

**`SIM-05`: "running it changes nothing" is only tested with nothing selected.** Removing either the view-mode check or the point-editing check from `perform` still passed.
- **Fix:** run the action in all three states and assert that selection and toast are unchanged.

**`DEC-SIM-KEYS`: `!event.shiftKey` is not tested.** Removing it still passed the `SIM-08` test, which this decision's verification relies on.
- **Fix:** assert that Ctrl+Alt+Shift+A does not run the action.

**`SIM-03`: a stated DECISION is not tested.** It says that when nothing new is found, locked elements stay selected. No case in the verification combines a selected locked element with nothing to add (from reading it, not from breaking code).
- **Fix:** add that case and assert the selection is unchanged.

**`POL-SIM-CONV`: the verification passes with nothing built.** `pnpm test:typecheck` and the `eslint` command both succeed today. Neither would catch hard-coded English or a missing `en.json` key.
- **Fix:** add a named test that asserts the action is registered as `selectSimilar` and that its label and toasts come from the `en.json` keys. A test that checks only the English output would not catch hard-coded strings.

**`SIM-01` / `DEC-SIM-SELECT`: the group and locked-member rule is stated twice and tested in only one place.** It is a constraint on `SIM-01` and also part of the decision's statement. Only the decision's verification tests it, so `SIM-01`'s own test can pass with groups broken.
- **Fix:** move the group test to `SIM-01` and keep the decision about which helper to use.

## Nits
- **All nodes with shared test files:** each command runs the whole file, so once the file exists it passes even if that node's test was never added. Adding `-t` alone doesn't help, because a name that matches nothing skips every test and exits 0. Check that the named test is listed as run.
- **`DOM-SIM-MATCH`:** it both `constrains` `SIM-01` and is `implements`-linked from it; one link is enough.
- **`POL-SIM-CONV`:** it mixes naming, translation strings and test notes. The test notes could move to metadata.
- **`SIM-06`:** the required position in the menu isn't tested, and updating the snapshot with `-u` accepts any position.
- **`SIM-06`, `SIM-07`, `SIM-09`:** the shortcut label in the menu and palette comes from `SIM-09`'s `shortcutMap` change. Neither `SIM-06` nor `SIM-07` tests it or depends on `SIM-09`.
- **`SIM-01`:** "the active tool stays as it is" isn't tested.
- **`DEC-SIM-SELECT`:** `getSelectionStateAddingElements` in the same file is built for adding to a selection. It is worth listing as a rejected alternative, with the reason.

No fixes are applied. My temporary files and edits are removed, `ursus check --strict` is still clean, and the only changes `git status` shows are under `.pnpm-store/`, which was already modified before I started. The work log is in `/work/handoff/worklog.md`. I did not run the full test suite, since the repository is unchanged.
