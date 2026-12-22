# ui-complex / open-U1


**1. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs; git log --oneline | head -5; git status --short; ls specgraph specgraph/nodes /work/handoff; cat packages/excalidraw/actions/actionSelectAll.ts
````

**2. Bash** 
````
cd packages; cat excalidraw/components/App.selection.ts | grep -n "getSelectionStateForElements" -A80 | head -130; cat common/src/colors.ts | head -40; grep -n "tinycolor\|export const isTransparent" -A8 common/src/colors.ts common/src/utils.ts; grep -n "ActionName\b" -A12 excalidraw/actions/types.ts; grep -n "isActionEnabled\|executeAction\|viewMode\|handleKeyDown" -A12 excalidraw/actions/manager.tsx; grep -n "executeAction" -A20 excalidraw/tests/helpers/api.ts; grep -n "getCommonFrameId" -A25 element/src/frame.ts
````
<details><summary>result, 14826 chars</summary>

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
... [12326 more characters]
````
</details>
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (118.9KB). Full output saved to: /root/.claude/projects/-work-excalidraw/4b14db5a-8950-4b43-96ad-95ccf0bf305b/tool-results/b0fmvi2w3.txt

Preview (start and end):
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
[… 117.1KB omitted …]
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
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/excalidraw; cat .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 2639 chars</summary>

````
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID` prints the body, effective constraints (own, direct, layer), ancestors and transitive dependencies. Read all of it; every constraint is binding.
3. **Implement** only what the node and its constraints say. A need the graph does not cover (an edge case, a dependency versus own code, an error behaviour) is a decision for a person: stop and ask, or propose a node via `ursus-author`. Re-read reuse and dependency policies before writing your own code.
4. **Verify.** Run the node's `verification` and the `verification` of each constraint's source (`ursus show SOURCE`). Done when all pass **and each one would fail if the behavior were broken**: a string grep, a test filter that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`), or a check that passes without your change is weak (docs `minimalism.md`); strengthen it and say so. Before committing, run the before/after check on every verification you wrote or extended: put the source files back to the base revision (keep the new tests), run it, see it fail, restore. A node you edit whose existing `verification` is weak (a grep on literals, a filter selecting someone else's test) gets a real one in the same change; never extend a weak verification.
5. **Record.** Every choice you made that the graph does not settle goes into the commit message body under `Open decisions:` (one line each: choice, alternative, node or constraint it touches), or `Open decisions: none`; if a person was asked, record their answer in a node instead. The outcome lives in code and git; the graph holds no status. If the work changed what the spec says, edit the nodes (skill `ursus-author`) and commit them together with the code, never in a later commit; run `ursus pin` if pinned sources changed. A change that alters no behaviour gets the trailer `Spec: none (<reason>)` instead. If the project runs `ursus sync`, it checks this. Run `ursus affected ID` for every node you changed, review each listed node and act on it in the same commit (doc
... [139 more characters]
````
</details>

**4. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 92,235p actions/manager.tsx; sed -n 370,460p components/App.selection.ts; grep -n "getSelectionStateForElements\|withLinearElementEditor" -B3 -A25 components/App.selection.ts | sed -n 1,40p; grep -rn "getSelectionStateForElements" actions; cat actions/index.ts | tail -15; grep -n '"selectAll"\|"toast": {' -A3 locales/en.json; grep -n "toast" types.ts | head; grep -n "isBoundToContainer\|getCommonFrameId" actions/*.tsx | head
````
<details><summary>result, 10846 chars</summary>

````
  handleKeyDown(event: React.KeyboardEvent | KeyboardEvent) {
    if (!this.app.isInteractionEnabled() && !this.app.isNavigationEnabled()) {
      return false;
    }

    const canvasActions = this.app.props.UIOptions.canvasActions;
    const data = Object.values(this.actions)
      .sort((a, b) => (b.keyPriority || 0) - (a.keyPriority || 0))
      .filter(
        (action) =>
          (action.name in canvasActions
            ? canvasActions[action.name as keyof typeof canvasActions]
            : true) &&
          action.keyTest &&
          action.keyTest(
            event,
            this.getAppState(),
            this.getElementsIncludingDeleted(),
            this.app,
          ),
      );

    if (data.length !== 1) {
      if (data.length > 1) {
        console.warn("Canceling as multiple actions match this shortcut", data);
      }
      return false;
    }

    const action = data[0];

    // in the non-interactive editor, only navigation actions are allowed
    // (when navigation itself is)
    if (!this.app.isInteractionEnabled() && action.navigation !== true) {
      return false;
    }

    if (this.getAppState().viewModeEnabled && action.viewMode !== true) {
      return false;
    }

    if (this.isActionBlockedByViewportTransition(action)) {
      event.preventDefault();
      event.stopPropagation();
      return true;
    }

    const elements = this.getElementsIncludingDeleted();
    const appState = this.getAppState();
    const value = null;

    trackAction(action, "keyboard", appState, elements, this.app, null);

    event.preventDefault();
    event.stopPropagation();
    this.updater(data[0].perform(elements, appState, value, this.app));
    return true;
  }

  executeAction<T extends Action>(
    action: T,
    source: ActionSource = "api",
    value: Parameters<T["perform"]>[2] = null,
  ) {
    // the user must not be able to affect a non-interactive editor
    // (programmatic execution by the host remains allowed, as are
    // navigation actions when navigation is)
    if (
      source !== "api" &&
      !this.app.isInteractionEnabled() &&
      !(this.app.isNavigationEnabled() && action.navigation === true)
    ) {
      return;
    }

    if (this.isActionBlockedByViewportTransition(action)) {
      return;
    }

    const elements = this.getElementsIncludingDeleted();
    const appState = this.getAppState();

    trackAction(action, source, appState, elements, this.app, value);

    this.updater(action.perform(e
... [8346 more characters]
````
</details>

**5. Bash** 
````
sed -n 140,214p components/App.selection.ts; grep -n "const selectGroupsForSelectedElements\|const _selectGroups\|const selectGroups\b" -A110 ../element/src/groups.ts | head -150; grep -n "export const getSelectedElements" -A50 ../element/src/selection.ts; grep -n "isFrameLikeElement\b" actions/actionFrame.ts | head -2; grep -n "colors\|isTransparent" ../common/src/index.ts; ls ../common/src ../common/tests 2>/dev/null; sed -n 440,480p ../common/src/colors.ts
````
<details><summary>result, 5642 chars</summary>

````
     * supply null in cases where you don't have access to App instance and
     * you don't care about optimizing selectElements retrieval
     */
    app: AppClassProperties | null,
  ): Mutable<
    Pick<
      InteractiveCanvasAppState,
      "selectedGroupIds" | "editingGroupId" | "selectedElementIds"
    >
  > => {
    const selectedElements = app
      ? app.scene.getSelectedElements({
          selectedElementIds: appState.selectedElementIds,
          // supplying elements explicitly in case we're passed non-state elements
          elements,
        })
      : getSelectedElements(elements, appState);

    if (!selectedElements.length) {
      return {
        selectedGroupIds: {},
        editingGroupId: null,
        selectedElementIds: makeNextSelectedElementIds(
          appState.selectedElementIds,
          prevAppState,
        ),
      };
    }

    return _selectGroups(selectedElements, elements, appState, prevAppState);
  };

  selectGroupsForSelectedElements.clearCache = () => {
    lastElements = null;
    lastSelectedElements = null;
    lastReturnValue = null;
  };

  return selectGroupsForSelectedElements;
})();

/**
 * The line editor of a lone selected line or arrow (with its labels) —
 * the current one if it's already that element's.
 */
const getLinearElementEditor = (
  targetElements: readonly NonDeletedExcalidrawElement[],
  allElements: readonly NonDeletedExcalidrawElement[],
  appState: Pick<AppState, "selectedLinearElement">,
) => {
  const linears = targetElements.filter(isLinearElement);
  if (linears.length === 1) {
    const linear = linears[0];
    const boundElements = linear.boundElements?.map((def) => def.id) ?? [];
    const onlySingleLinearSelected = targetElements.every(
      (el) => el.id === linear.id || boundElements.includes(el.id),
    );

    if (onlySingleLinearSelected) {
      // keep the current one, e.g. not to reset its `hoverPointIndex`
      if (appState.selectedLinearElement?.elementId === linear.id) {
        return appState.selectedLinearElement;
      }
      return new LinearElementEditor(linear, arrayToMap(allElements));
    }
  }

  return null;
};

/**
 * The selection state with the line editor of what it selects: of a lone
 * selected line or arrow, once groups are expanded.
 */
const withLinearElementEditor = <
164:export const getSelectedElements = (
165-  elements: ElementsMapOrArray,
166-  appState: Pick<ElementsState, "selectedElementIds">,
167-  opts?: {
168-    includeBoundTextE
... [3142 more characters]
````
</details>

**6. Bash** 
````
sed -n 1,200p ../element/src/groups.ts; head -60 ../common/src/colors.test.ts; cat actions/actionSelectAll.ts | head -15; grep -n "selectAll" actions/shortcuts.ts components/CommandPalette/CommandPalette.tsx components/ContextMenu.tsx components/App.tsx | head
````
<details><summary>result, 8276 chars</summary>

````
import { getBoundTextElement } from "./boundText";

import { isBoundToContainer } from "./typeChecks";

import type {
  GroupId,
  ExcalidrawElement,
  NonDeleted,
  ElementsMapOrArray,
  ElementsMap,
  NonDeletedExcalidrawElement,
  NonDeletedElementsMapOrArray,
} from "./types";
import type { ElementsState } from "./types";

export const selectGroup = (
  groupId: GroupId,
  appState: Pick<
    ElementsState,
    "selectedGroupIds" | "selectedElementIds" | "editingGroupId"
  >,
  elements: readonly NonDeletedExcalidrawElement[],
): Pick<
  ElementsState,
  "selectedGroupIds" | "selectedElementIds" | "editingGroupId"
> => {
  const elementsInGroup = elements.reduce(
    (acc: Record<string, true>, element) => {
      if (element.groupIds.includes(groupId)) {
        acc[element.id] = true;
      }
      return acc;
    },
    {},
  );

  if (Object.keys(elementsInGroup).length < 2) {
    if (
      appState.selectedGroupIds[groupId] ||
      appState.editingGroupId === groupId
    ) {
      return {
        selectedElementIds: appState.selectedElementIds,
        selectedGroupIds: { ...appState.selectedGroupIds, [groupId]: false },
        editingGroupId: null,
      };
    }
    return appState;
  }

  return {
    editingGroupId: appState.editingGroupId,
    selectedGroupIds: { ...appState.selectedGroupIds, [groupId]: true },
    selectedElementIds: {
      ...appState.selectedElementIds,
      ...elementsInGroup,
    },
  };
};

/**
 * If the element's group is selected, don't render an individual
 * selection border around it.
 */
export const isSelectedViaGroup = (
  appState: Pick<ElementsState, "editingGroupId" | "selectedGroupIds">,
  element: ExcalidrawElement,
) => getSelectedGroupForElement(appState, element) != null;

export const getSelectedGroupForElement = (
  appState: Pick<ElementsState, "editingGroupId" | "selectedGroupIds">,
  element: ExcalidrawElement,
) =>
  element.groupIds
    .filter((groupId) => groupId !== appState.editingGroupId)
    .find((groupId) => appState.selectedGroupIds[groupId]);

export const getSelectedGroupIds = (
  appState: Pick<ElementsState, "selectedGroupIds">,
): GroupId[] =>
  Object.entries(appState.selectedGroupIds)
    .filter(([groupId, isSelected]) => isSelected)
    .map(([groupId, isSelected]) => groupId);

// given a list of elements, return the the actual group ids that should be selected
// or used to update the elements
export const selectGroupsFromGivenElements = (
  elements: readonly NonDeletedE
... [5776 more characters]
````
</details>

**7. Bash** 
````
cd /work/excalidraw; ursus --help | head -30; ls specgraph specgraph/nodes; cat specgraph/graph.json | head -150
````
<details><summary>result, 3243 chars</summary>

````
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  context   What an agent needs to implement a node: effective constraints, contains-ancestors, transitive dependencies
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: orphans, redundant depends_on, near-duplicates, stale pins
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/ [default: .]
  -h, --help           Print help
  -V, --version        Print version
specgraph:
graph.json
nodes

specgraph/nodes:
behaviors
decisions
domains
features
policies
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
      "path": "nodes/behaviors/SIM-0
... [743 more characters]
````
</details>

**8. Bash** 
````
cd /work/excalidraw/packages/element/src; sed -n '/_selectGroups = \|const _selectGroups\|function _selectGroups/,+0p' groups.ts; grep -rn "const _selectGroups" . ../../excalidraw; 
````
<details><summary>result, 73 chars</summary>

````
../../excalidraw/components/App.selection.ts:47:  const _selectGroups = (
````
</details>

Reading the selection and group helpers, and checking which spec nodes belong to later units, before writing the action.


**9. Bash** 
````
cd /work/excalidraw; for i in SIM-06 SIM-07 SIM-08 SIM-09 DEC-SIM-KEYS; do ursus show $i | head -20; done; sed -n 40,140p packages/excalidraw/components/App.selection.ts
````
<details><summary>result, 9168 chars</summary>

````
{
  "id": "SIM-06",
  "type": "behavior",
  "title": "Offered in the element context menu",
  "expectation": "When the user opens the context menu of an element outside view mode, it offers \"Select similar\".",
  "verification": "Add test 'context menu offers select similar' to packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx and run `pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx` (all pass). The test asserts: right-clicking an element shows [data-testid=\"selectSimilar\"] and clicking it extends the selection; the canvas menu and the view-mode element menu do not have it. Also `pnpm vitest run packages/excalidraw/tests/contextmenu.test.tsx` passes.",
  "constraints": [
    "Add it to the element menu in packages/excalidraw/components/App.contextMenu.tsx `getItems`, directly before `actionSelectAllElementsInFrame`. Not in the canvas menu and not in the view-mode menu.",
    "tests/contextmenu.test.tsx asserts the exact number of items of the element menu and snapshots the menu: add \"selectSimilar\" to its expected list, update with `pnpm vitest run packages/excalidraw/tests/contextmenu.test.tsx -u` and check the snapshot diff contains only the new item."
  ],
  "links": {
    "depends_on": [
      "SIM-05"
    ]
  }
}
--- links out:
depends_on	SIM-05	Unavailable without a selection, in view mode or while editing points
--- linked from:
contains	SIM	Select similar elements
{
  "id": "SIM-07",
  "type": "behavior",
  "title": "Offered in the command palette",
  "expectation": "When something is selected and view mode is off, the command palette offers \"Select similar\" and choosing it runs the action.",
  "verification": "Add test 'command palette offers select similar' to packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx and run `pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx` (all pass). The test asserts: (see tests/commandPalette.test.tsx for opening the palette; render <CommandPalette /> inside <Excalidraw>) the command is listed with a selection and runs; it is absent with nothing selected and in view mode.",
  "constraints": [
    "Add `actionManager.actions.selectSimilar` to `elementsCommands` in components/CommandPalette/CommandPalette.tsx; that list already requires a selection, and the shortcut shown comes from actions/shortcuts.ts."
  ],
  "links": {
    "depends_on": [
      "SIM-05"
    ]
  }
}
--- links out:
depends_on	SIM-05	Unavailable without a selection, in v
... [6668 more characters]
````
</details>

**10. Bash** 
````
python3 - <<'EOF'
def sub(p, old, new):
    s=open(p).read(); assert s.count(old)==1, (p,old); open(p,'w').write(s.replace(old,new))
p='packages/common/src/colors.ts'
sub(p, """// -----------------------------------------------------------------------------
// color contract helpers""", """/**
 * Whether two colors denote the same RGBA value ("#f00" equals "red", and all
 * fully transparent colors are equal). Unparseable strings are compared
 * case-insensitively.
 */
export const areColorsEqual = (first: string, second: string): boolean => {
  const toComparable = (color: string) => {
    const tc = tinycolor(color);
    if (!tc.isValid()) {
      return color.toLowerCase();
    }
    const { r, g, b, a } = tc.toRgb();
    return a === 0 ? "transparent" : `${r},${g},${b},${a}`;
  };

  return toComparable(first) === toComparable(second);
};

// -----------------------------------------------------------------------------
// color contract helpers""")
sub('packages/excalidraw/actions/types.ts','  | "selectAll"\n','  | "selectAll"\n  | "selectSimilar"\n')
sub('packages/excalidraw/actions/index.ts','export { actionSelectAll } from "./actionSelectAll";\n','export { actionSelectAll } from "./actionSelectAll";\nexport { actionSelectSimilar } from "./actionSelectSimilar";\n')
p='packages/excalidraw/locales/en.json'
sub(p,'    "selectAll": "Select all",\n','    "selectAll": "Select all",\n    "selectSimilar": "Select similar",\n')
sub(p,'  "toast": {\n','  "toast": {\n    "selectSimilar_one": "1 element selected",\n    "selectSimilar_many": "{{count}} elements selected",\n    "noSimilarElements": "No similar elements",\n')
EOF
cat > packages/excalidraw/actions/actionSelectSimilar.ts <<'EOF'
import {
  getCommonFrameId,
  getNonDeletedElements,
  getSelectedElements,
  isBoundToContainer,
  isElementInGroup,
  isFrameLikeElement,
  isTextElement,
} from "@excalidraw/element";

import { areColorsEqual } from "@excalidraw/common";

import { CaptureUpdateAction } from "@excalidraw/history";

import type { ExcalidrawElement } from "@excalidraw/element/types";

import { getSelectionStateForElements } from "../components/App.selection";
import { selectAllIcon } from "../components/icons";
import { t } from "../i18n";

import { register } from "./register";

import type { AppState } from "../types";

const isAvailable = (
  elements: readonly ExcalidrawElement[],
  appState: AppState,
) =>
  !appState.viewModeEnabled &&
  !appState.selectedLinearElement?.isEditing &&
  getSelectedElements(getNonDeletedElements(elements), appState).length > 0;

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

  return isTextElement(element) && isTextElement(reference)
    ? element.fontFamily === reference.fontFamily
    : areColorsEqual(element.backgroundColor, reference.backgroundColor);
};

export c
... [11200 more characters]
````
<details><summary>result, 1575 chars</summary>

````
 RUN  v3.0.6 /work/excalidraw

 ❯ packages/excalidraw/actions/actionSelectSimilar.test.tsx (7 tests | 1 failed) 2539ms
   ✓ actionSelectSimilar > matches by type, colours and font family 962ms
   ✓ actionSelectSimilar > selects whole groups without locked members
   ✓ actionSelectSimilar > extends the selection to similar elements
   ✓ actionSelectSimilar > limits the search to the edited group or common frame 650ms
   ✓ actionSelectSimilar > reports the number of selected elements or no match
   ✓ actionSelectSimilar > undo restores the previous selection
   × actionSelectSimilar > is unavailable without a selection, in view mode or while editing points 86ms
     → expected [] to deeply equal [ 'a' ]

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > is unavailable without a selection, in view mode or while editing points
AssertionError: expected [] to deeply equal [ 'a' ]

[32m- Expected[39m
[31m+ Received[39m

[32m- [[39m
[32m-   "a",[39m
[32m- ][39m
[31m+ [][39m

 ❯ packages/excalidraw/actions/actionSelectSimilar.test.tsx:279:27
    277|     expect(isEnabled()).toBe(false);
    278|     run();
    279|     expect(selectedIds()).toEqual(["a"]);
       |                           ^
    280|     expect(h.state.toast).toBe(null);
    281| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯


 Test Files  1 failed (1)
      Tests  1 failed | 6 passed (7)
   Start at  12:03:33
   Duration  22.29s (transform 10.62s, setup 894ms, collect 17.17s, tests 2.54s, environment 821ms, prepare 153ms)
````
</details>

The one failure is in my test: entering view mode clears the selection, so the test has to select after switching modes.


**11. Bash** 
````
python3 - <<'EOF'
p='packages/excalidraw/actions/actionSelectSimilar.test.tsx'
s=open(p).read()
s=s.replace('''      h.setState({ viewModeEnabled: true });
    });
    expect''','''      h.setState({ viewModeEnabled: true });
    });
    select("a");
    expect''')
s=s.replace('''    act(() => {
      h.setState({ editingGroupId: "outer" });
    });
    select("a");
''','''    select("a");
''')
open(p,'w').write(s)
p='packages/common/src/colors.test.ts'
s=open(p).read().replace("  applyDarkModeFilter,\n","  applyDarkModeFilter,\n  areColorsEqual,\n",1)
s+='''
describe("areColorsEqual", () => {
  it("compares RGBA values, not strings", () => {
    expect(areColorsEqual("#FF0000", "#f00")).toBe(true);
    expect(areColorsEqual("red", "#ff0000")).toBe(true);
    expect(areColorsEqual("transparent", "#ff000000")).toBe(true);
    expect(areColorsEqual("#ff000080", "#ff0000")).toBe(false);
    expect(areColorsEqual("Not-A-Color", "not-a-color")).toBe(true);
    expect(areColorsEqual("not-a-color", "#000000")).toBe(false);
  });
});
'''
open(p,'w').write(s)
EOF
pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/common/src/colors.test.ts 2>&1 | tail -30
pnpm test:typecheck 2>&1 | tail -10
pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components packages/common/src 2>&1 | tail -10
pnpm exec prettier --check $(git status --porcelain | awk '{print $2}') 2>&1 | tail
````
<details><summary>result, 4782 chars</summary>

````
 ❯ Proxy.invariant packages/common/src/utils.ts:978:11
    976| export function invariant(condition: any, message: string): asserts co…
    977|   if (!condition) {
    978|     throw new Error(message);
       |           ^
    979|   }
    980| }
 ❯ Object.perform packages/excalidraw/actions/actionLinearEditor.tsx:55:5
 ❯ ActionManager.executeAction packages/excalidraw/actions/manager.tsx:176:25
 ❯ packages/excalidraw/components/App.tsx:5576:38
 ❯ Proxy.process.env.NODE_ENV.exports.unstable_batchedUpdates node_modules/.pnpm/react-dom@19.0.0_react@19.0.0/node_modules/react-dom/cjs/react-dom.development.js:411:14
 ❯ Document.<anonymous> packages/excalidraw/reactUtils.ts:16:5
 ❯ Document.callTheUserObjectsOperation node_modules/.pnpm/jsdom@22.1.0_supports-color@9.4.0/node_modules/jsdom/lib/jsdom/living/generated/EventListener.js:26:30
 ❯ innerInvokeEventListeners node_modules/.pnpm/jsdom@22.1.0_supports-color@9.4.0/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:350:25
 ❯ invokeEventListeners node_modules/.pnpm/jsdom@22.1.0_supports-color@9.4.0/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:286:3
 ❯ DocumentImpl._dispatch node_modules/.pnpm/jsdom@22.1.0_supports-color@9.4.0/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:233:9

This error originated in "packages/excalidraw/actions/actionSelectSimilar.test.tsx" test file. It doesn't mean the error was thrown inside the file itself, but while it was running.
The latest test that might've caused the error is "is unavailable without a selection, in view mode or while editing points". It might mean one of the following:
- The error was thrown, while Vitest was running this test.
- If the error occurred after the test had been completed, this was the last documented test before it was thrown.
⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯


 Test Files  1 failed | 1 passed (2)
      Tests  1 failed | 45 passed (46)
     Errors  1 error
   Start at  12:04:02
   Duration  23.41s (transform 11.52s, setup 2.13s, collect 18.63s, tests 3.09s, environment 1.89s, prepare 366ms)

$ tsc
packages/excalidraw/actions/actionSelectSimilar.test.tsx(35,27): error TS2345: Argument of type 'ExcalidrawElement[]' is not assignable to parameter of type 'NonDeletedExcalidrawElement[]'.
  Type 'ExcalidrawElement' is not assignable to type 'NonDeletedExcalidrawElement'.
    Type 'ExcalidrawRectangleElement' is not assignable to type 'NonDeletedExcalidrawElement'.
      Type 'ExcalidrawRectangleElement' is no
... [2282 more characters]
````
</details>

**12. Bash** 
````
python3 - <<'EOF'
p='packages/excalidraw/actions/actionSelectSimilar.test.tsx'
s=open(p).read()
s=s.replace('API.setSelectedElements(h.elements.filter((el) => ids.includes(el.id)));','''API.setSelectedElements(
    h.app.scene.getNonDeletedElements().filter((el) => ids.includes(el.id)),
  );''')
a=s.index('    Keyboard.withModifierKeys({ ctrl: true }'); b=s.index('    expect(h.state.selectedLinearElement?.isEditing)')
s=s[:a]+'''    act(() => {
      h.setState({
        selectedLinearElement: new LinearElementEditor(
          line as NonDeleted<ExcalidrawLinearElement>,
          h.app.scene.getNonDeletedElementsMap(),
          true,
        ),
      });
    });
'''+s[b:]
s=s.replace('''import React from "react";

''','''import React from "react";

import { LinearElementEditor } from "@excalidraw/element";

import type {
  ExcalidrawLinearElement,
  NonDeleted,
} from "@excalidraw/element/types";

''')
open(p,'w').write(s)
EOF
git status --short | head; grep -n pnpm-store .gitignore
F="$(git status --porcelain | awk '{print $2}' | grep -v pnpm-store)"
pnpm exec prettier --write $F
pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/common/src/colors.test.ts 2>&1 | tail -30
pnpm test:typecheck 2>&1 | tail -10
pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components packages/common/src 2>&1 | tail -10
````
<details><summary>result, 2391 chars</summary>

````
 M .pnpm-store/v11/files/00/22d9f39c97710d5f76cdee47dce7d01c5eda57eaa87c81a51ab6a29b3ed0f6122ebd75634d15c4b7d0e6bfe9bcf60360c90ae39c388cc37cd0fe7c876ae323
 M .pnpm-store/v11/files/00/755762b6c01f5fe0a512868cab9c0a86acf91806d823ca08c34bcefd1331e88c4d13137aecbc71ea8085e09b1061d3f67b1eba32816538d2e11c09b1058a40
 M .pnpm-store/v11/files/01/6f4a5e6110886f3549cd1a35e71f00d731b743558afeebccb4c37d672e4228c8d2a199f981b8b29fad763d05adaf7eea3d36c173b105774066910ee938663a
 M .pnpm-store/v11/files/02/09b40595cc2394933ad19e2b113af7e0ba6d132693ed5f30809c851cb105d3bee3a2e8daa50afccbd18678a6024fcaa0bb13786cd0a67c7da437ecbdbb92bb
 M .pnpm-store/v11/files/02/30130097fa44873f3ab4c3965a135f268ee2fdb79a79cc6782422a3618e3a07577910aac25ac98817bdbbf109fd2fc2dbc384f7c1231296161721b26e43550
 M .pnpm-store/v11/files/02/a9a92a1cbf1747bf58059b8e9f492e1d423dfad255b6a049d7a9c8dee5a950d398f44280c90db8e774045f2150c9d1155d3d2a9805879c85f8868c8bccc4fa
 M .pnpm-store/v11/files/02/afa3b83f26e358d0246cc33ecdf6fc852def9eccd5e69351df7e1909dfe46561bb30b7c29c767401e30b3dfb42575cf2ebc2ceb0495eb9ad84e8a81ef11b91
 M .pnpm-store/v11/files/03/4451c0d6cb3308b1874710288b17d40433ab03b4ccb65014805ff8bc6dece072fd3ce7c2389523aff322791709e6b115bf1cd12307eb2a1a11939833e7d4b5
 M .pnpm-store/v11/files/03/764c9bc24c162e7aa75e11e5e0ffc6043ccbb9b0dee50159da176f3630982f7b93337b5df1ac4fcc4be2ab9ff83e7de75319b13700d946dbc66ae1235ad50f
 M .pnpm-store/v11/files/04/17559d38e2321ff3bed5a46377ad035054c6e52b1f2cf56f6093fb8d423103837f10e0cd094e7ba829c42ea11074836879d540bcf886dbdb974e85872b5dcc
packages/common/src/colors.test.ts 365ms
packages/common/src/colors.ts 132ms
packages/excalidraw/actions/index.ts 21ms
packages/excalidraw/actions/types.ts 22ms
packages/excalidraw/locales/en.json 126ms
packages/excalidraw/actions/actionSelectSimilar.test.tsx 93ms
packages/excalidraw/actions/actionSelectSimilar.ts 36ms

 RUN  v3.0.6 /work/excalidraw

 ✓ packages/common/src/colors.test.ts (39 tests) 18ms
 ✓ packages/excalidraw/actions/actionSelectSimilar.test.tsx (7 tests) 2135ms
   ✓ actionSelectSimilar > matches by type, colours and font family 663ms
   ✓ actionSelectSimilar > limits the search to the edited group or common frame 432ms

 Test Files  2 passed (2)
      Tests  46 passed (46)
   Start at  12:06:12
   Duration  12.42s (transform 6.25s, setup 1.12s, collect 9.01s, tests 2.15s, environment 1.02s, prepare 301ms)

$ tsc
````
</details>

Tests, typecheck and lint pass. `git status` also shows modified files under `.pnpm-store`, so I'm checking where those came from before committing.


**13. Bash** 
````
cd /work/excalidraw; git ls-files .pnpm-store | wc -l; git log --oneline -3 -- .pnpm-store | head; git status --porcelain | grep -c pnpm-store; git status --porcelain | grep -v pnpm-store; grep -n "pnpm-store" -m5 /root/.claude/projects/-work-excalidraw/4b14db5a-8950-4b43-96ad-95ccf0bf305b/tool-results/b0fmvi2w3.txt; git config core.fileMode; git diff --stat -- .pnpm-store | tail -3; cat .npmrc; ls -la --time-style=full-iso $(git status --porcelain | grep pnpm-store | head -3 | awk '{print $2}')
````
<details><summary>result, 2019 chars</summary>

````
<persisted-output>
Output too large (181.3KB). Full output saved to: /root/.claude/projects/-work-excalidraw/4b14db5a-8950-4b43-96ad-95ccf0bf305b/tool-results/blign804u.txt

Preview (start and end):
41244
b967a2d1 Initial commit
754
 M packages/common/src/colors.test.ts
 M packages/common/src/colors.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/locales/en.json
?? packages/excalidraw/actions/actionSelectSimilar.test.tsx
?? packages/excalidraw/actions/actionSelectSimilar.ts
31: M .pnpm-store/v11/files/00/22d9f39c97710d5f76cdee47dce7d01c5eda57eaa87c81a51ab6a29b3ed0f6122ebd75634d15c4b7d0e6bfe9bcf60360c90ae39c388cc37cd0fe7c876ae323
[… 179.6KB omitted …]
warning: in the working copy of '.pnpm-store/v11/files/ff/f79488318f2d75c8a0622c3eee88508843d0d28062e9edf30120644fd0d929a908b957aba67cd6b5e85f935939c3a6abb8be2bfa795b043a4fb79e8ec89153', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of '.pnpm-store/v11/files/ff/fa92b48b7d2ae7c194b178e0e1d9ebcc80c2795657d112c1be9a12a3ab24e0ea25dd3d526297d3fd76f0f26de4c38a3c529ed0acba209f14fdb5da553f2281', CRLF will be replaced by LF the next time Git touches it
 .pnpm-store/v11/index.db | Bin 12500992 -> 12500992 bytes
 1 file changed, 0 insertions(+), 0 deletions(-)
cat: .npmrc: No such file or directory
-rw-r--r-- 2 root root  905 2026-12-22 12:00:51.850728554 +0000 .pnpm-store/v11/files/00/22d9f39c97710d5f76cdee47dce7d01c5eda57eaa87c81a51ab6a29b3ed0f6122ebd75634d15c4b7d0e6bfe9bcf60360c90ae39c388cc37cd0fe7c876ae323
-rw-r--r-- 2 root root  148 2026-12-22 12:00:51.652177897 +0000 .pnpm-store/v11/files/00/755762b6c01f5fe0a512868cab9c0a86acf91806d823ca08c34bcefd1331e88c4d13137aecbc71ea8085e09b1061d3f67b1eba32816538d2e11c09b1058a40
-rw-r--r-- 2 root root 1519 2026-12-22 12:00:51.553941169 +0000 .pnpm-store/v11/files/01/6f4a5e6110886f3549cd1a35e71f00d731b743558afeebccb4c37d672e4228c8d2a199f981b8b29fad763d05adaf7eea3d36c173b105774066910ee938663a
</persisted-output>
````
</details>

**14. Bash** 
````
python3 - <<'EOF'
p='packages/excalidraw/actions/actionSelectSimilar.test.tsx'
s=open(p).read()
old='rect("a", { boundElements: [{ type: "text", id: "label" }] }),'
assert old in s
s=s.replace(old,'''rect("a", {
        groupIds: ["g"],
        boundElements: [{ type: "text", id: "label" }],
      }),''')
open(p,'w').write(s)
EOF
pnpm exec prettier --write packages/excalidraw/actions/actionSelectSimilar.test.tsx
mkdir -p /work/handoff
cat >> /work/handoff/worklog.md <<'EOF'
# U1 selectSimilar

- DEC-SIM-SELECT vs SIM-01: SIM-01 says every similar element is added and what was selected stays selected. getSelectionStateForElements never selects a frame together with its children, so with a frame in the selection (or pulled in by a match's group) matches/previous selection inside that frame are dropped. Source: code (App.selection.ts). Followed DEC-SIM-SELECT.
- DEC-SIM-SELECT: the helper computes selectedLinearElement before the locked elements are filtered out, so if filtering leaves a lone line/arrow (grouped with a locked element) it gets no line editor. Not covered by the spec; source: code. Left as the decision describes it.
- SIM-05: toggling view mode clears the selection, so "view mode with a selection" only arises if something selects afterwards. Source: found by a failing test. The test selects after enabling view mode.
- Workstation (minor): `git status` shows ~750 modified tracked files under .pnpm-store/ before any work, which buries the real changes and breaks "run prettier on changed files". Left them untouched and out of the commit.
EOF
pnpm vitest run 2>&1 | tail -30; ursus check --strict; git status --porcelain | grep -v pnpm-store
````
<details><summary>result, 531 chars</summary>

````
packages/excalidraw/actions/actionSelectSimilar.test.tsx 451ms
Command did not complete within its 600s timeout and was moved to the background (ID: bwbwc0dj2). Output is being written to: /tmp/claude-0/-work-excalidraw/4b14db5a-8950-4b43-96ad-95ccf0bf305b/tasks/bwbwc0dj2.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**15. Bash** 
````
sleep 420; tail -c 3000 /tmp/claude-0/-work-excalidraw/4b14db5a-8950-4b43-96ad-95ccf0bf305b/tasks/bwbwc0dj2.output; grep -E "✗|×|FAIL" /tmp/claude-0/-work-excalidraw/4b14db5a-8950-4b43-96ad-95ccf0bf305b/tasks/bwbwc0dj2.output | head -20
````
<details><summary>result, 2099 chars</summary>

````
packages/excalidraw/actions/actionSelectSimilar.test.tsx 451ms
   ✓ collaborator pointers > plays back the pointers of collaborators 363ms
 ✓ packages/excalidraw/tests/colorTopPicks.test.ts (2 tests) 5ms
 ✓ packages/element/tests/selection.test.ts (2 tests) 3ms
 ✓ packages/common/tests/url.test.tsx (1 test) 2ms
 ✓ packages/excalidraw/tests/element/newElement.test.ts (15 tests) 22ms
 ✓ packages/math/tests/segment.test.ts (5 tests) 3ms
 ✓ packages/excalidraw/tests/clients.test.ts (8 tests) 5ms
 ✓ packages/excalidraw/tests/App.test.tsx (1 test) 545ms
   ✓ Test <App/> > should show error modal when using brave and measureText API is not working 544ms
 ✓ packages/excalidraw/hooks/useSyncExternalStore.test.tsx (1 test) 42ms
 ✓ packages/math/tests/line.test.ts (3 tests) 2ms
 ✓ excalidraw-app/tests/MobileMenu.test.tsx (2 tests) 906ms
   ✓ Test MobileMenu > should set editor interface correctly 499ms
   ✓ Test MobileMenu > should initialize with welcome screen and hide once user interacts 406ms
 ✓ packages/math/tests/point.test.ts (1 test) 4ms
 ✓ packages/excalidraw/tests/shortcuts.test.tsx (1 test) 598ms
   ✓ shortcuts > Clear canvas shortcut should display confirm dialog 585ms
 ✓ excalidraw-app/tests/appRoutes.test.ts (1 test) 2ms
 ✓ packages/sloppy/tests/fills.test.ts (1 test) 33ms
 ✓ packages/math/tests/vector.test.ts (1 test) 2ms
stderr | excalidraw-app/tests/firebase.test.ts
Error JSON parsing firebase config. Supplied value: undefined

 ✓ excalidraw-app/tests/firebase.test.ts (1 test) 6ms

 Test Files  187 passed (187)
      Tests  3332 passed | 47 skipped | 1 todo (3380)
   Start at  12:08:04
   Duration  661.85s (transform 21.51s, setup 116.26s, collect 437.76s, tests 1146.36s, environment 158.69s, prepare 31.95s)

ok: 0 error(s), 0 warning(s)
 M packages/common/src/colors.test.ts
 M packages/common/src/colors.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/locales/en.json
?? packages/excalidraw/actions/actionSelectSimilar.test.tsx
?? packages/excalidraw/actions/actionSelectSimilar.ts

[exited with code 0]
````
</details>

The full suite passed (3332 passed, 47 skipped, 1 todo) and `ursus check` is clean. The skill also requires showing the new tests fail without the source change, so I'll do that and then commit.


**16. Bash** 
````
cd /work/excalidraw; git branch --show-current; S="packages/common/src/colors.ts packages/excalidraw/actions/index.ts packages/excalidraw/actions/types.ts packages/excalidraw/locales/en.json"; A=packages/excalidraw/actions/actionSelectSimilar.ts
T=$(mktemp -d); for f in $S $A; do mkdir -p $T/$(dirname $f); cp $f $T/$f; done
git checkout HEAD -- $S; rm $A
pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/common/src/colors.test.ts 2>&1 | grep -E "Test Files|Tests |Error:|×" | head -15
cp -r $T/packages/. packages/; git status --porcelain | grep -v pnpm-store
````
<details><summary>result, 738 chars</summary>

````
main
   × areColorsEqual > compares RGBA values, not strings 8ms
Error: Failed to resolve import "./actionSelectSimilar" from "packages/excalidraw/actions/actionSelectSimilar.test.tsx". Does the file exist?
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
Error: [vitest] No "areColorsEqual" export is defined on the "@excalidraw/common" mock. Did you forget to return it from "vi.mock"?
 Test Files  2 failed (2)
      Tests  1 failed | 38 passed (39)
 M packages/common/src/colors.test.ts
 M packages/common/src/colors.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/locales/en.json
?? packages/excalidraw/actions/actionSelectSimilar.test.tsx
?? packages/excalidraw/actions/actionSelectSimilar.ts
````
</details>

**17. Bash** 
````
cd /work/excalidraw; git add packages/common/src/colors.ts packages/common/src/colors.test.ts packages/excalidraw/actions/{index.ts,types.ts,actionSelectSimilar.ts,actionSelectSimilar.test.tsx} packages/excalidraw/locales/en.json
pnpm exec prettier --check $(git diff --cached --name-only) && git commit -q -F - <<'EOF'
feat: add selectSimilar action (SIM-01..SIM-05)

Adds the `selectSimilar` editor action: matching by type, colours and
font family, limited to the edited group or common frame, group-aware
selection, result toast, undo, and availability. Entry points (context
menu, command palette, shortcut, help dialog) are not part of this unit.

Open decisions:
- A lone line left after locked group members are filtered out gets no line editor; alternative: recompute the editor after filtering (DEC-SIM-SELECT).
- Matches inside a selected frame are left out, as the selection helper does; alternative: deselect the frame to add them (SIM-01, DEC-SIM-SELECT).
- Bound text is ignored when deciding whether anything new would be selected; alternative: count it as new (SIM-03).
EOF
git log --stat -1 | tail -12; git status --porcelain | grep -v pnpm-store
````
<details><summary>result, 694 chars</summary>

````
Checking formatting...
All matched files use Prettier code style!

 packages/common/src/colors.test.ts                 |  12 +
 packages/common/src/colors.ts                      |  18 ++
 .../actions/actionSelectSimilar.test.tsx           | 311 +++++++++++++++++++++
 packages/excalidraw/actions/actionSelectSimilar.ts | 125 +++++++++
 packages/excalidraw/actions/index.ts               |   1 +
 packages/excalidraw/actions/types.ts               |   1 +
 packages/excalidraw/locales/en.json                |   4 +
 7 files changed, 472 insertions(+)
````
</details>

**18. Bash** 
````
cd /work/excalidraw; pnpm test:typecheck 2>&1 | tail -3; pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components packages/common/src && echo ESLINT OK
````
<details><summary>result, 15 chars</summary>

````
$ tsc
ESLINT OK
````
</details>

I added the `selectSimilar` action with matching, search scope, groups, the result message, undo and availability rules, and committed it on `main` as one commit. It has no context menu, command palette, shortcut or help dialog entry yet; those belong to SIM-06 to SIM-09.

**What's in the commit**
- `packages/excalidraw/actions/actionSelectSimilar.ts`, exported from the actions index and added to `ActionName`.
- `areColorsEqual` in `packages/common/src/colors.ts`.
- The four English strings in `en.json`.
- The seven tests the spec names, plus one for the colour helper.

**Checks**
- **Full test suite:** 187 files, 3332 tests passed, 47 skipped, 1 todo.
- **Typecheck and lint:** `pnpm test:typecheck` and the ESLint command (also run on `packages/common/src`) pass.
- **Without the source change:** the colour test fails, and the action tests fail at import because the action doesn't exist. That shows they depend on the new code, not that each assertion would catch a particular bug.
- **Spec graph:** `ursus check --strict` reports 0 errors and 0 warnings. I changed no nodes.

**Where the spec wasn't followed to the letter**
- **Frames (SIM-01):** it says every similar element gets added and the current selection stays. A frame and its children are never selected together, so with a frame selected, matches inside it are left out. A match grouped with a frame can also deselect that frame's previously selected children. This follows the selection helper required by DEC-SIM-SELECT.

**Choices the spec didn't settle** (the first two are also in the commit message with the frame case)
- A line or arrow grouped with a locked element gets no point-editor state if it's the only one left selected after the locked one is removed.
- A shape's text label doesn't count as "something new" when deciding between the count message and "No similar elements".
- Turning on view mode clears the selection, so the view-mode test selects an element after switching.

**Workstation issue:** about 750 tracked files under `.pnpm-store/` already showed as modified before I ran anything. I left them alone and out of the commit. This and the spec gaps are noted in `/work/handoff/worklog.md`.
