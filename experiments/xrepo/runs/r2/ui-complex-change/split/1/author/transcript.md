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
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, but `check` does not notice two that compete: look at the rules in `ursus context` for that.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not ref
... [5285 more characters]
````
</details>

**2. Bash** 
````
cd /work/excalidraw; cat specgraph/graph.json; find specgraph/nodes -type f | xargs wc -c; ursus stats; ursus check --strict
````
<details><summary>result, 2521 chars</summary>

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
 3036 specgraph/nodes/domains/DOM-SIM-MATCH.json
 1498 specgraph/nodes/policies/POL-SIM-CONV.json
 1586 specgraph/nodes/decisions/DEC-SIM-SELECT.json
  995 specgraph/nodes/decisions/DEC-SIM-KEYS.json
 1693 specgraph/nodes/behaviors/SIM-03.json
 1183 specgraph/nodes/behaviors/SIM-01.json
 1368 specgraph/nodes/behaviors/SIM-06.json
 1603 specgraph/nodes/behaviors/SIM-02.json
 1019 specgraph/nodes/behaviors/SIM-04.json
 1062 specgraph/nodes/behaviors/SIM-07.json
 1007 specgraph/nodes/behaviors/SIM-09.json
  926 specgraph/nodes/behaviors/SIM-08.json
 1403 specgraph/nodes/behaviors/SIM-05.json
  486 specgraph/nodes/features/SIM.json
18865 total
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
ok: 0 e
... [21 more characters]
````
</details>

**3. Bash** 
````
cd /opt/ursus/docs; cat node-types.md edge-types.md minimalism.md cli.md
````
<details><summary>result, 2157 chars</summary>

````
<persisted-output>
Output too large (30.8KB). Full output saved to: /root/.claude/projects/-work-excalidraw/bb441480-3e5d-454f-86d2-e587cf905d5b/tool-results/bgo52ipal.txt

Preview (first 2KB):
# Node types

There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`decision`, `domain`, `policy`, `foundation`) are the core ones; the others are extensions.

All node schemas set `additionalProperties: false`: a field that is not listed for a type is an error.

## Fields common to every node

| Field | Rule |
|---|---|
| `$schema` | optional; when present exactly `https://ursus.invalid/schemas/node.schema.json` |
| `id` | required, see [identifiers](concepts.md#identifiers) |
| `type` | required, one of the 14 types |
| `title` | required, 3 to 140 characters (grouping and behavior: at most 100) |
| `links` | optional object of [edge lists](edge-types.md) |
| `metadata` | optional, informative: `rationale`, `notes`, `owner`, `tags[]`, `rejected_alternatives[]` (each `{title >= 3 chars, reason >= 10 chars}`) |

## Summary matrix

Required fields per kind (`R` required, `o` optional, `-` forbidden).

| Kind | `description` | `expectation` | `statement` | `verification` | `constraints` | `pins` |
|---|---|---|---|---|---|---|
| grouping (`feature`, `layer`) | R | - | - | - | - | - |
| `behavior` | - | R | - | R (string) | o | - |
| contract-shaped (all others) | - | - | R | R (array, 1+) | o | o |

Plus: `decision` requires `category` and `metadata.rationale`; `policy` requires `severity`; `artifact` requires `artifact`. These three fields are forbidden on every other type.

## Grouping nodes

Non-normative containers. They organise the graph and are the targets that carry [propagation](constraints.md).

=== "feature"

    Vertical grouping: a user-visible capability. Contains behaviors (and other groupings).

    - requires `description`; id at most 20 characters
    - no `expectation`, `statement`, `category`, `severity`, `constraints`, `verification`, `pins`, `artifact`

=== "layer"

...
</persisted-output>
Shell cwd was reset to /work/excalidraw
````
</details>

**4. Bash** 
````
cd /work/excalidraw/specgraph; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 19331 chars</summary>

````
=== nodes/behaviors/SIM-01.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SIM-01",
  "type": "behavior",
  "title": "Extend the selection to similar elements",
  "expectation": "When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.",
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
    "A similar element that belongs to a group brings its whole group, as clicking it would, even if other members do not match or lie outside the searched frame. Members that are locked or deleted are still left out.",
    "Only the selection (and the toast, SIM-03) changes: no element is modified, and the active tool stays as it is."
  ],
  "links": {
    "implements": [
      "DOM-SIM-MATCH"
    ]
  }
}
=== nodes/behaviors/SIM-02.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SIM-02",
  "type": "behavior",
  "title": "Search is limited to the edited group or the common frame",
  "expectation": "When `selectSimilar` runs while a group is being edited or with all selected elements in one frame, only that group or frame is searched.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
      "asserts": [
        "a test 'limits the search to the edited group or common frame' exists and passes",
        "with a group being edited, a lookalike outside the group is not selected and editingGroupId is unchanged",
        "with the selection in one frame, lookalikes outside the frame and in another frame are not selected",
        "with selected elements in two different frames, an unframed lookalike is selected."
      ]
    }
  ],
  "constraints": [
    "While `appState.editingGroupId` is set, candidates are only elements whose groupIds include it, and editingGroupId stays set; a match in a nested subgroup selects that subgroup.",
    "`getCommonFrameId(selected)` from @excalidraw/element (selected without bound text) gives the common frame: non-null means candidates need t
... [16831 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-excalidraw/bb441480-3e5d-454f-86d2-e587cf905d5b/tool-results/bgo52ipal.txt"
}
````
<details><summary>result, 33572 chars</summary>

````
1	# Node types
2	
3	There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`decision`, `domain`, `policy`, `foundation`) are the core ones; the others are extensions.
4	
5	All node schemas set `additionalProperties: false`: a field that is not listed for a type is an error.
6	
7	## Fields common to every node
8	
9	| Field | Rule |
10	|---|---|
11	| `$schema` | optional; when present exactly `https://ursus.invalid/schemas/node.schema.json` |
12	| `id` | required, see [identifiers](concepts.md#identifiers) |
13	| `type` | required, one of the 14 types |
14	| `title` | required, 3 to 140 characters (grouping and behavior: at most 100) |
15	| `links` | optional object of [edge lists](edge-types.md) |
16	| `metadata` | optional, informative: `rationale`, `notes`, `owner`, `tags[]`, `rejected_alternatives[]` (each `{title >= 3 chars, reason >= 10 chars}`) |
17	
18	## Summary matrix
19	
20	Required fields per kind (`R` required, `o` optional, `-` forbidden).
21	
22	| Kind | `description` | `expectation` | `statement` | `verification` | `constraints` | `pins` |
23	|---|---|---|---|---|---|---|
24	| grouping (`feature`, `layer`) | R | - | - | - | - | - |
25	| `behavior` | - | R | - | R (string) | o | - |
26	| contract-shaped (all others) | - | - | R | R (array, 1+) | o | o |
27	
28	Plus: `decision` requires `category` and `metadata.rationale`; `policy` requires `severity`; `artifact` requires `artifact`. These three fields are forbidden on every other type.
29	
30	## Grouping nodes
31	
32	Non-normative containers. They organise the graph and are the targets that carry [propagation](constraints.md).
33	
34	=== "feature"
35	
36	    Vertical grouping: a user-visible capability. Contains behaviors (and other groupings).
37	
38	    - requires `description`; id at most 20 characters
39	    - no `expectation`, `statement`, `category`, `severity`, `constraints`, `verification`, `pins`, `artifact`
40	
41	=== "layer"
42	
43	    Horizontal grouping shared by many features: platform, data, UI kit. Layers are special for propagation, see [Layers and foundations](layers.md).
44	
45	    - same field rules as `feature`
46	    - a layer must not `depends_on` a feature (`layer_depends_feature`)
47	
48	## behavior
49	
50	One trigger, one behavior, one outcome.
51	
52	- requires `expectation` (at least 10 characters) and `verification` (a non-empty array of structured [checks](#verification-entries); plai
... [31072 more characters]
````
</details>

**6. Bash** 
````
cd /work/excalidraw; grep -rniE "selectSimilar|SelectSimilar|select similar|selectAllSimilar" --include=*.ts --include=*.tsx --include=*.json packages excalidraw-app | grep -v node_modules | grep -v '/dist/' | grep -v __snapshots__
````
<details><summary>result, 2926 chars</summary>

````
packages/excalidraw/actions/actionSelectSimilar.ts:49:export const actionSelectSimilar = register({
packages/excalidraw/actions/actionSelectSimilar.ts:50:  name: "selectSimilar",
packages/excalidraw/actions/actionSelectSimilar.ts:51:  label: "labels.selectSimilar",
packages/excalidraw/actions/actionSelectSimilar.ts:124:              ? t("toast.selectSimilar_one")
packages/excalidraw/actions/actionSelectSimilar.ts:125:              : t("toast.selectSimilar_many", { count: nextSelected.length }),
packages/excalidraw/actions/index.ts:9:export { actionSelectSimilar } from "./actionSelectSimilar";
packages/excalidraw/actions/actionSelectAll.ts:69:  // Ctrl/Cmd+Alt+A is selectSimilar's
packages/excalidraw/actions/actionSelectSimilar.test.tsx:15:import { actionSelectSimilar } from "./actionSelectSimilar";
packages/excalidraw/actions/actionSelectSimilar.test.tsx:46:const run = () => API.executeAction(actionSelectSimilar);
packages/excalidraw/actions/actionSelectSimilar.test.tsx:53:describe("actionSelectSimilar", () => {
packages/excalidraw/actions/actionSelectSimilar.test.tsx:273:      h.app.actionManager.isActionEnabled(actionSelectSimilar);
packages/excalidraw/actions/types.ts:59:  | "selectSimilar"
packages/excalidraw/actions/shortcuts.ts:22:      | "selectSimilar"
packages/excalidraw/actions/shortcuts.ts:83:  selectSimilar: [getShortcutKey("CtrlOrCmd+Alt+A")],
packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx:10:const LABEL = "Select similar";
packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx:58:  menu.querySelector('[data-testid="selectSimilar"]');
packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx:80:describe("selectSimilar entry points", () => {
packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx:89:  it("context menu offers select similar", () => {
packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx:111:  it("command palette offers select similar", async () => {
packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx:152:  it("help dialog lists the select similar shortcut", async () => {
packages/excalidraw/tests/contextmenu.test.tsx:124:      "selectSimilar",
packages/excalidraw/tests/contextmenu.test.tsx:214:      "selectSimilar",
packages/excalidraw/tests/contextmenu.test.tsx:267:      "selectSimilar",
packages/excalidraw/locales/en.json:16:    "selectSimilar": "Select similar",
packages/excalidraw/locales/en.json:627:    "selectSimilar_one": "1 element selected",
packages/excalidraw/locales/en.json:628: 
... [426 more characters]
````
</details>

**7. Bash** 
````
cd /work/excalidraw/packages/excalidraw; cat actions/actionSelectSimilar.ts actions/actionSelectAll.ts actions/actionSelectSimilar.test.tsx tests/selectSimilarEntryPoints.test.tsx; cat ../common/src/colors.ts | grep -n -B3 -A30 "isColorEqual\|areColorsEqual\|tinycolor" | head -80
````
<details><summary>result, 21993 chars</summary>

````
import {
  getCommonFrameId,
  getNonDeletedElements,
  getSelectedElements,
  isBoundToContainer,
  isElementInGroup,
  isFrameLikeElement,
  isTextElement,
} from "@excalidraw/element";

import { areColorsEqual, CODES, KEYS } from "@excalidraw/common";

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

export const actionSelectSimilar = register({
  name: "selectSimilar",
  label: "labels.selectSimilar",
  icon: selectAllIcon,
  trackEvent: { category: "canvas" },
  viewMode: false,
  predicate: (elements, appState) => isAvailable(elements, appState),
  // `event.code`, as Option changes `event.key` on macOS
  keyTest: (event) =>
    event[KEYS.CTRL_OR_CMD] &&
    event.altKey &&
    !event.shiftKey &&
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
        (!commonFrameId || 
... [19493 more characters]
````
</details>

**8. Bash** 
````
cd /work/excalidraw/packages/excalidraw; cat actions/manager.tsx; cat components/CommandPalette/CommandPalette.tsx | sed -n 80,700p; sed -n 240,330p components/App.contextMenu.tsx; grep -rn "openDialog" types.ts appState.ts components/LayerUI.tsx; ls components | grep -i dialog; grep -rn "EditorLocalStorage\|EDITOR_LS_KEYS" --include=*.ts* . ../common/src | grep -v test | head -30
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (33KB). Full output saved to: /root/.claude/projects/-work-excalidraw/bb441480-3e5d-454f-86d2-e587cf905d5b/tool-results/bkibjyzpm.txt

Preview (first 2KB):
import React from "react";

import { isPromiseLike } from "@excalidraw/common";

import type {
  ExcalidrawElement,
  OrderedExcalidrawElement,
} from "@excalidraw/element/types";

import { trackEvent } from "../analytics";

import type { AppClassProperties, AppState } from "../types";
import type {
  Action,
  UpdaterFn,
  ActionName,
  ActionResult,
  PanelComponentProps,
  ActionSource,
} from "./types";

const trackAction = (
  action: Action,
  source: ActionSource,
  appState: Readonly<AppState>,
  elements: readonly ExcalidrawElement[],
  app: AppClassProperties,
  value: any,
) => {
  if (action.trackEvent) {
    try {
      if (typeof action.trackEvent === "object") {
        const shouldTrack = action.trackEvent.predicate
          ? action.trackEvent.predicate(appState, elements, value)
          : true;
        if (shouldTrack) {
          trackEvent(
            action.trackEvent.category,
            action.trackEvent.action || action.name,
            `${source} (${
              app.editorInterface.formFactor === "phone" ? "mobile" : "desktop"
            })`,
          );
        }
      }
    } catch (error) {
      console.error("error while logging action:", error);
    }
  }
};

export class ActionManager {
  actions = {} as Record<ActionName, Action>;

  updater: (actionResult: ActionResult | Promise<ActionResult>) => void;

  getAppState: () => Readonly<AppState>;
  getElementsIncludingDeleted: () => readonly OrderedExcalidrawElement[];
  app: AppClassProperties;

  constructor(
    updater: UpdaterFn,
    getAppState: () => AppState,
    getElementsIncludingDeleted: () => readonly OrderedExcalidrawElement[],
    app: AppClassProperties,
  ) {
    this.updater = (actionResult) => {
      if (isPromiseLike(actionResult)) {
        actionResult.then((actionResult) => {
          return updater(actionResult);
        });
      } else {
        return updater(actionResult);
      }
    };
    this.getAppState = getAppState;
...
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 80,400p actions/manager.tsx
````
<details><summary>result, 4724 chars</summary>

````
  registerAction(action: Action) {
    this.actions[action.name] = action;
  }

  registerAll(actions: readonly Action[]) {
    actions.forEach((action) => this.registerAction(action));
  }

  private isActionBlockedByViewportTransition = (action: Action) =>
    action.navigation === true && this.app.viewport.isLockedTransitionPending;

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
      !(this.app.isNavigationEnabled() && ac
... [2224 more characters]
````
</details>

**10. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "openDialog\|OpenDialog" -A2 types.ts | head -60; grep -n "openDialog" appState.ts components/LayerUI.tsx components/App.tsx | head -60; ls components | grep -i "dialog\|checkbox"; grep -rn "EditorLocalStorage\|EDITOR_LS_KEYS\|CheckboxItem" --include=*.ts* . ../common/src ../../excalidraw-app | grep -v "node_modules\|test\|dist" | head -30
````
<details><summary>result, 6539 chars</summary>

````
207:  openDialog: AppState["openDialog"];
208-  editingGroupId: AppState["editingGroupId"]; // TODO: move to interactive canvas if possible
209-  selectedElementIds: AppState["selectedElementIds"]; // TODO: move to interactive canvas if possible
--
423:  openDialog:
424-    | null
425-    | { name: "imageExport"; confirmClipboardSize?: boolean }
--
1337:  setOpenDialog: App["setOpenDialog"];
1338-  insertEmbeddableElement: App["insertEmbeddableElement"];
1339-  onMagicframeToolSelect: App["onMagicframeToolSelect"];
appState.ts:155:    openDialog: null,
appState.ts:313:  openDialog: { browser: false, export: false, server: false },
components/LayerUI.tsx:203:      appState.openDialog?.name !== "elementLinkSelector",
components/LayerUI.tsx:251:      appState.openDialog?.name !== "imageExport"
components/LayerUI.tsx:263:        onCloseRequest={() => setAppState({ openDialog: null })}
components/LayerUI.tsx:380:      appState.openDialog?.name !== "elementLinkSelector";
components/LayerUI.tsx:385:      appState.openDialog?.name !== "elementLinkSelector";
components/LayerUI.tsx:576:                  appState.openDialog?.name !== "elementLinkSelector" &&
components/LayerUI.tsx:821:      {appState.openDialog?.name === "ttd" && <TTDDialog __fallback />}
components/LayerUI.tsx:893:      {appState.openDialog?.name === "help" && (
components/LayerUI.tsx:896:            setAppState({ openDialog: null });
components/LayerUI.tsx:901:      {defaultUIEnabled && appState.openDialog?.name === "elementLinkSelector" && (
components/LayerUI.tsx:903:          sourceElementId={appState.openDialog.sourceElementId}
components/LayerUI.tsx:906:              openDialog: null,
components/LayerUI.tsx:917:      {defaultUIEnabled && appState.openDialog?.name === "charts" && (
components/LayerUI.tsx:919:          data={appState.openDialog.data}
components/LayerUI.tsx:920:          rawText={appState.openDialog.rawText}
components/LayerUI.tsx:923:              openDialog: null,
components/LayerUI.tsx:995:            dialogOpen={appState.openDialog?.name === "imageExport"}
components/App.tsx:1939:                  (this.state.openDialog?.name === "elementLinkSelector"
components/App.tsx:2354:              this.state.openDialog?.name === "elementLinkSelector",
components/App.tsx:2482:                            this.state.openDialog?.name !==
components/App.tsx:4433:      (prevState.openDialog?.name === "elementLinkSelector" ||
components/App.tsx:4434:        this.state.openDialog?.name === "e
... [4039 more characters]
````
</details>

**11. Bash** 
````
cd /work/excalidraw/packages/excalidraw; cat ../common/src/editorInterface.ts | head -5; cat data/EditorLocalStorage.ts components/Dialog.tsx components/ConfirmDialog.tsx components/CheckboxItem.tsx; grep -n "executeAction\|perform\|closeCommandPalette\|openDialog" components/CommandPalette/CommandPalette.tsx | head -40
````
<details><summary>result, 10576 chars</summary>

````
export type StylesPanelMode = "compact" | "full" | "mobile";

export type EditorInterface = Readonly<{
  formFactor: "phone" | "tablet" | "desktop";
  desktopUIMode: "compact" | "full";
import type { EDITOR_LS_KEYS } from "@excalidraw/common";

import type { JSONValue } from "../types";

export class EditorLocalStorage {
  static has(key: typeof EDITOR_LS_KEYS[keyof typeof EDITOR_LS_KEYS]) {
    try {
      return !!window.localStorage.getItem(key);
    } catch (error: any) {
      console.warn(`localStorage.getItem error: ${error.message}`);
      return false;
    }
  }

  static get<T extends JSONValue>(
    key: typeof EDITOR_LS_KEYS[keyof typeof EDITOR_LS_KEYS],
  ) {
    try {
      const value = window.localStorage.getItem(key);
      if (value) {
        return JSON.parse(value) as T;
      }
      return null;
    } catch (error: any) {
      console.warn(`localStorage.getItem error: ${error.message}`);
      return null;
    }
  }

  static set = (
    key: typeof EDITOR_LS_KEYS[keyof typeof EDITOR_LS_KEYS],
    value: JSONValue,
  ) => {
    try {
      window.localStorage.setItem(key, JSON.stringify(value));
      return true;
    } catch (error: any) {
      console.warn(`localStorage.setItem error: ${error.message}`);
      return false;
    }
  };

  static delete = (
    name: typeof EDITOR_LS_KEYS[keyof typeof EDITOR_LS_KEYS],
  ) => {
    try {
      window.localStorage.removeItem(name);
    } catch (error: any) {
      console.warn(`localStorage.removeItem error: ${error.message}`);
    }
  };
}
import clsx from "clsx";
import React, { useEffect, useState } from "react";

import { KEYS, queryFocusableElements } from "@excalidraw/common";

import { useSetAtom } from "../editor-jotai";
import { useCallbackRefState } from "../hooks/useCallbackRefState";
import { t } from "../i18n";

import {
  useExcalidrawContainer,
  useEditorInterface,
  useExcalidrawSetAppState,
} from "./App.context";
import { Island } from "./Island";
import { isLibraryMenuOpenAtom } from "./libraryMenuAtoms";
import { Modal } from "./Modal";
import { CloseIcon } from "./icons";

import "./Dialog.scss";

export type DialogSize = number | "small" | "regular" | "wide" | undefined;

export interface DialogProps {
  children: React.ReactNode;
  className?: string;
  size?: DialogSize;
  onCloseRequest(): void;
  title: React.ReactNode | false;
  /** `true` focuses the first control (after the close button), "dialog" the
   * dialog itself */
  autofocus?: boolean | "dialo
... [8076 more characters]
````
</details>

I'm reading how dialogs, the command palette and local storage work, so the new specs match the code.


**12. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 180,240p components/CommandPalette/CommandPalette.tsx; sed -n 300,345p components/CommandPalette/CommandPalette.tsx; sed -n 695,800p components/CommandPalette/CommandPalette.tsx
````
<details><summary>result, 6642 chars</summary>

````
        if (isCommandPaletteToggleShortcut(event)) {
          event.preventDefault();
          event.stopPropagation();
          setAppState((appState) => {
            const nextState =
              appState.openDialog?.name === "commandPalette"
                ? null
                : ({ name: "commandPalette" } as const);

            if (nextState) {
              trackEvent("command_palette", "open", "shortcut");
            }

            return {
              openDialog: nextState,
            };
          });
        }
      };
      window.addEventListener(EVENT.KEYDOWN, commandPaletteShortcut, {
        capture: true,
      });
      return () =>
        window.removeEventListener(EVENT.KEYDOWN, commandPaletteShortcut, {
          capture: true,
        });
    }, [setAppState]);

    if (uiAppState.openDialog?.name !== "commandPalette") {
      return null;
    }

    return <CommandPaletteInner {...props} />;
  },
  {
    defaultItems,
  },
);

function CommandPaletteInner({
  customCommandPaletteItems,
}: CommandPaletteProps) {
  const app = useApp();
  const uiAppState = useUIAppState();
  const setAppState = useExcalidrawSetAppState();
  const appProps = useAppProps();
  const actionManager = useExcalidrawActionManager();

  const [recentIds, setRecentIds] = useAtom(recentPaletteItemIdsAtom);
  const [allCommands, setAllCommands] = useState<
    MarkRequired<CommandPaletteItem, "haystack" | "order">[] | null
  >(null);

  const inputRef = useRef<HTMLInputElement>(null);

  const stableDeps = useStable({
    uiAppState,
    customCommandPaletteItems,
    appProps,
  });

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
          action.viewMode === true || VIEW_MODE_AC
... [4142 more characters]
````
</details>

**13. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 418,450p types.ts; sed -n 885,935p components/LayerUI.tsx; cat components/Modal.tsx; grep -n "EDITOR_LS_KEYS" -A12 ../common/src/constants.ts; grep -n "UIOptions\|canvasActions" components/App.contextMenu.tsx | head; sed -n 5315,5365p components/App.tsx; grep -n "Escape\|KEYS.ESCAPE" components/App.tsx actions/actionDeselect.ts* actions/actionFinalize.tsx | head -20; grep -n "openDialog" data/restore.ts actions/actionToggle*.tsx | head
````
<details><summary>result, 7426 chars</summary>

````
    | "compactStrokeStyles"
    | "compactOtherProperties"
    | "compactArrowProperties"
    | null;
  openSidebar: { name: SidebarName; tab?: SidebarTabName } | null;
  openDialog:
    | null
    | { name: "imageExport"; confirmClipboardSize?: boolean }
    | { name: "help" | "jsonExport" }
    | { name: "ttd"; tab: "text-to-diagram" | "mermaid" }
    | { name: "commandPalette" }
    | { name: "settings" }
    | { name: "elementLinkSelector"; sourceElementId: ExcalidrawElement["id"] }
    | { name: "charts"; data: Spreadsheet; rawText: string };
  /**
   * Reflects user preference for whether the default sidebar should be docked.
   *
   * NOTE this is only a user preference and does not reflect the actual docked
   * state of the sidebar, because the host apps can override this through
   * a DefaultSidebar prop, which is not reflected back to the appState.
   */
  defaultSidebarDockedPreference: boolean;

  lastPointerDownWith: PointerType;
  previousSelectedElementIds: { [id: string]: true };
  toast: {
    message: React.ReactNode;
    closable?: boolean;
    duration?: number;
    /** a link-like button after the message; it closes the toast, too */
    action?: { label: string; onClick: () => void };
  } | null;
  zenModeEnabled: boolean;
            onSelect={(color, event) => {
              setEyeDropperState((state) => {
                return state?.keepOpenOnAlt && event.altKey ? state : null;
              });
              eyeDropperState?.onSelect?.(color, event);
            }}
          />
        )}
      {appState.openDialog?.name === "help" && (
        <HelpDialog
          onClose={() => {
            setAppState({ openDialog: null });
          }}
        />
      )}
      <ActiveConfirmDialog />
      {defaultUIEnabled && appState.openDialog?.name === "elementLinkSelector" && (
        <ElementLinkDialog
          sourceElementId={appState.openDialog.sourceElementId}
          onClose={() => {
            setAppState({
              openDialog: null,
            });
          }}
          scene={app.scene}
          appState={appState}
          generateLinkForSelection={generateLinkForSelection}
        />
      )}
      <tunnels.OverwriteConfirmDialogTunnel.Out />
      {renderImageExportDialog()}
      {renderJSONExportDialog()}
      {defaultUIEnabled && appState.openDialog?.name === "charts" && (
        <PasteChartDialog
          data={appState.openDialog.data}
          rawText={appState.openDialog.rawText}
          onClo
... [4926 more characters]
````
</details>

**14. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "onKeyDown\|handleKeyboardGlobally\|<LayerUI\|UIEnabled" components/App.tsx | head -30; sed -n 5366,5500p components/App.tsx | grep -n "ENTER\|SPACE\|isInputLike\|actionManager" ; grep -n "executeAction" -B4 -A3 components/ContextMenu.tsx; grep -n "defaultUIEnabled" components/LayerUI.tsx | head -3; cat components/DialogActionButton.tsx; ls ../../excalidraw-app/.. ; grep -n "Ctrl\|selectSimilar" components/HelpDialog.tsx | sed -n 1,5p
````
<details><summary>result, 3950 chars</summary>

````
1012:  public isDefaultUIEnabled(props: Pick<AppProps, "ui"> = this.props): boolean {
2195:            onKeyDown={(event) => {
2366:            "excalidraw--ui-hidden": !this.isDefaultUIEnabled(),
2369:              this.isDefaultUIEnabled() &&
2389:        onKeyDown={
2390:          this.props.handleKeyboardGlobally || !this.isInteractionEnabled()
2392:            : this.onKeyDown
2422:                          <LayerUI
2425:                            defaultUIEnabled={this.isDefaultUIEnabled()}
2426:                            zoomUIEnabled={this.isUIControlEnabled("zoom")}
2427:                            scrollBackToContentUIEnabled={this.isUIControlEnabled(
2476:                          {this.isDefaultUIEnabled() && <CursorHint />}
2477:                          {this.isDefaultUIEnabled() &&
2480:                          {this.isDefaultUIEnabled() &&
2497:                          {this.isDefaultUIEnabled() &&
2518:                          {this.isDefaultUIEnabled() &&
2691:                          {this.isDefaultUIEnabled() &&
2698:                          {this.isDefaultUIEnabled() &&
4087:            this.props.handleKeyboardGlobally
4159:            this.props.handleKeyboardGlobally
4175:    if (this.props.handleKeyboardGlobally) {
4180:          this.onKeyDown,
5184:  private onKeyDown = withBatchedUpdates(
8064:    const onKeyDown = this.onKeyDownFromPointerDownHandler(pointerDownState);
8074:      this.ownerWindow.addEventListener(EVENT.KEYDOWN, onKeyDown);
8079:      pointerDownState.eventListeners.onKeyDown = onKeyDown;
8318:        onKeyDown: null,
9082:  private onKeyDownFromPointerDownHandler(
9840:        pointerDownState.eventListeners.onKeyDown!,
19:      if (this.actionManager.handleKeyDown(event)) {
169-              // we need update state before executing the action in case
170-              // the action uses the appState it's being passed (that still
171-              // contains a defined contextMenu) to return the next state.
172-              onClose(() => {
173:                actionManager.executeAction(item, "contextMenu");
174-              });
175-            }}
176-          >
122:  defaultUIEnabled: boolean;
184:  defaultUIEnabled,
201:      defaultUIEnabled &&
import clsx from "clsx";

import Spinner from "./Spinner";

import "./DialogActionButton.scss";

import type { ReactNode } from "react";

interface DialogActionButtonProps {
  label: string;
  children?: ReactNode;
  actionType?: "primary" | "danger";
  isLo
... [1450 more characters]
````
</details>

**15. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 2189,2215p components/App.tsx; grep -n "KEYS.ENTER\|KEYS.SPACE\|isInputLike" components/App.tsx | head -30; sed -n '/key === KEYS.ENTER) {/,+40p' components/App.tsx | sed -n 1,50p; grep -n "isWritableElement = " -A16 ../common/src/utils.ts
````
<details><summary>result, 4208 chars</summary>

````
              this.scene.mutateElement(f, {
                name: e.target.value,
              });
            }}
            onFocus={(e) => e.target.select()}
            onBlur={() => this.resetEditingFrame(f)}
            onKeyDown={(event) => {
              // for some inexplicable reason, `onBlur` triggered on ESC
              // does not reset `state.editingFrame` despite being called,
              // and we need to reset it here as well
              if (event.key === KEYS.ESCAPE || event.key === KEYS.ENTER) {
                this.resetEditingFrame(f);
              }
            }}
            style={{
              background: applyDarkModeFilter(
                this.state.viewBackgroundColor,
                isDarkTheme,
              ),
              zIndex: 2,
              border: "none",
              display: "block",
              padding: `${FRAME_NAME_EDIT_PADDING}px`,
              borderRadius: 4,
              boxShadow: "inset 0 0 0 1px var(--color-primary)",
              fontFamily: "Assistant",
              fontSize: `${FRAME_STYLE.nameFontSize}px`,
52:  isInputLike,
2199:              if (event.key === KEYS.ESCAPE || event.key === KEYS.ENTER) {
5224:      if (!isInputLike(event.target)) {
5226:          (event.key === KEYS.ESCAPE || event.key === KEYS.ENTER) &&
5241:          event.key === KEYS.ENTER
5249:          (event.key === KEYS.ESCAPE || event.key === KEYS.ENTER) &&
5329:        (isArrowKey(event.key) && isInputLike(event.target))
5563:      } else if (event.key === KEYS.ENTER) {
5609:      if (event.key === KEYS.SPACE && gesture.pointers.size === 0) {
5701:    if (event.key === KEYS.SPACE) {
              if (event.key === KEYS.ESCAPE || event.key === KEYS.ENTER) {
                this.resetEditingFrame(f);
              }
            }}
            style={{
              background: applyDarkModeFilter(
                this.state.viewBackgroundColor,
                isDarkTheme,
              ),
              zIndex: 2,
              border: "none",
              display: "block",
              padding: `${FRAME_NAME_EDIT_PADDING}px`,
              borderRadius: 4,
              boxShadow: "inset 0 0 0 1px var(--color-primary)",
              fontFamily: "Assistant",
              fontSize: `${FRAME_STYLE.nameFontSize}px`,
              transform: `translate(-${FRAME_NAME_EDIT_PADDING}px, ${FRAME_NAME_EDIT_PADDING}px)`,
              color: isDarkTheme
                ? FRAME_STYLE.nameColorDarkTheme
              
... [1708 more characters]
````
</details>

**16. Bash** 
````
cd /work/excalidraw; grep -n '"cancel"\|"select"' packages/excalidraw/locales/en.json | head; cat > /tmp/spec.py <<'EOF'
import json, subprocess, glob
G='specgraph/nodes/'
def path(i): return glob.glob(G+'*/'+i+'.json')[0]
def load(i): return json.load(open(path(i)))
def save(n): open(path(n['id']),'w').write(json.dumps(n,indent=2,ensure_ascii=False)+'\n')
def ur(*a): subprocess.run(['ursus',*a],check=True)
T='pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx'
D='pnpm vitest run packages/excalidraw/tests/selectSimilarDialog.test.tsx'
E='pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx'
def chk(cmd,name,*a): return {"command":cmd,"asserts":[f"a test '{name}' exists and passes",*a]}

# --- domain
n=load('DOM-SIM-MATCH')
n['statement']="Similarity is judged per pair (candidate, reference) against a choice of four criteria, `SimilarityCriteria = { kind, strokeColor, backgroundColor, fontFamily }` (booleans; in the UI \"Kind\", \"Stroke color\", \"Background color\", \"Font family\"). A ticked criterion APPLIES to a pair as follows: kind and strokeColor to every pair; backgroundColor only if neither element is a text; fontFamily only if both are texts. The pair is similar when at least one ticked criterion applies and the two agree in every ticked criterion that applies. A candidate is picked if it is similar to ANY one of the references (not to a mix of them)."
n['constraints'][0]="Kind is exactly `element.type`: rectangle, stickynote, arrow, line, etc. are different kinds; variants within a type (rounded or sharp corners, elbow/curved/sharp arrows, closed or open lines, pie slices) are the same kind. Nothing outside the four criteria is ever compared (not fill style, stroke width or style, opacity, font size, roughness)."
n['constraints'].insert(1,"With kind unticked, elements of different types can be similar. The stored `strokeColor`/`backgroundColor` is compared for every type, also where it has no visible effect (e.g. the background of a line or image), except that the background never counts for a text.")
n['constraints'].insert(2,"DECISION (nothing applies): a pair to which no ticked criterion applies is not similar, e.g. two rectangles with only fontFamily ticked, or a text and anything with only backgroundColor ticked. With no criterion ticked nothing is similar.")
n['verification'].append({"command":T,"asserts":[
 "a test 'compares only the ticked criteria' exists and passes; it runs applySelectSimilar with explicit criteria",
 "only strokeColor: a selected rectangle picks up an ellipse and a text of the same stroke colour (whatever their background or font), not an element with another stroke",
 "only kind: a rectangle picks up rectangles of any colour, no ellipse",
 "only backgroundColor: a rectangle picks up an ellipse with the same background but no text even if its stored background is equal; a selected text picks up nothing",
 "only fontFamily: a text picks up texts of the same font wi
... [15942 more characters]
````
<details><summary>result, 722 chars</summary>

````
276:    "cancel": "Cancel",
826:      "select": "Select",
created nodes/decisions/DEC-SIM-ACTIONS.json
created nodes/data_models/DATA-SIM-CHOICE.json
created nodes/behaviors/SIM-10.json
created nodes/behaviors/SIM-11.json
created nodes/behaviors/SIM-12.json
created nodes/behaviors/SIM-13.json
created nodes/behaviors/SIM-14.json
created nodes/behaviors/SIM-15.json
formatted nodes/decisions/DEC-SIM-SELECT.json
1 file(s) changed
ok: 0 error(s), 0 warning(s)
[redundant_edge] SIM-06: SIM-06 depends_on SIM-05 is implied via SIM-10
[redundant_edge] SIM-07: SIM-07 depends_on SIM-05 is implied via SIM-10
[redundant_edge] SIM-11: SIM-11 depends_on SIM-01 is implied via SIM-03
3 finding(s)
components: 1 (largest 22 node(s))
````
</details>

**17. Bash** 
````
cd /work/excalidraw; ursus unlink SIM-06 depends_on SIM-05; ursus unlink SIM-07 depends_on SIM-05; ursus unlink SIM-11 depends_on SIM-01
sed -i 's/"statement": "The action computes the matching elements/"statement": "`applySelectSimilar` computes the matching elements/' specgraph/nodes/decisions/DEC-SIM-SELECT.json
ursus fmt; ursus check --strict; ursus lint; git status --short
ids="SIM SIM-01 SIM-02 SIM-03 SIM-04 SIM-05 SIM-06 SIM-07 SIM-08 SIM-09 SIM-10 SIM-11 SIM-12 SIM-13 SIM-14 SIM-15"
ursus context $ids > /tmp/ctx.txt; wc -c /tmp/ctx.txt; grep -n -A8 "Named in the text" /tmp/ctx.txt
mkdir -p /work/handoff; python3 -I -c "import json,sys;json.dump({'units':[{'id':'U1','title':'Select similar: choose what counts','nodes':sys.argv[1].split()}]},open('/work/handoff/units.json','w'),indent=2)" "$ids"
echo "" > /work/handoff/worklog.md
````
<details><summary>result, 1045 chars</summary>

````
unlinked
unlinked
unlinked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 22 node(s))
 M specgraph/graph.json
 M specgraph/nodes/behaviors/SIM-01.json
 M specgraph/nodes/behaviors/SIM-02.json
 M specgraph/nodes/behaviors/SIM-03.json
 M specgraph/nodes/behaviors/SIM-04.json
 M specgraph/nodes/behaviors/SIM-05.json
 M specgraph/nodes/behaviors/SIM-06.json
 M specgraph/nodes/behaviors/SIM-07.json
 M specgraph/nodes/behaviors/SIM-08.json
 M specgraph/nodes/decisions/DEC-SIM-KEYS.json
 M specgraph/nodes/decisions/DEC-SIM-SELECT.json
 M specgraph/nodes/domains/DOM-SIM-MATCH.json
 M specgraph/nodes/features/SIM.json
 M specgraph/nodes/policies/POL-SIM-CONV.json
?? specgraph/nodes/behaviors/SIM-10.json
?? specgraph/nodes/behaviors/SIM-11.json
?? specgraph/nodes/behaviors/SIM-12.json
?? specgraph/nodes/behaviors/SIM-13.json
?? specgraph/nodes/behaviors/SIM-14.json
?? specgraph/nodes/behaviors/SIM-15.json
?? specgraph/nodes/data_models/
?? specgraph/nodes/decisions/DEC-SIM-ACTIONS.json
32753 /tmp/ctx.txt
````
</details>

**18. Bash** 
````
cd /work/excalidraw; git add specgraph; git commit -q -F - <<'EOF'
spec: select similar lets the user choose what counts

Spec only; the code does not satisfy these nodes yet.

Open decisions: DOM-SIM-MATCH, DEC-SIM-ACTIONS, DATA-SIM-CHOICE,
SIM-01, SIM-05, SIM-06, SIM-07, SIM-08, SIM-10, SIM-11, SIM-12, SIM-13,
SIM-14, SIM-15
EOF
git status --short; git log --stat --oneline -1 | tail -2; cat /work/handoff/units.json
````
<details><summary>result, 532 chars</summary>

````
 specgraph/nodes/policies/POL-SIM-CONV.json       | 17 ++++++----
 22 files changed, 363 insertions(+), 41 deletions(-)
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
}
````
</details>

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

**Hard to express:** the order the dialog must follow on "Select" (save, close, then select) is only a written constraint in `SIM-11`. Getting it wrong would reopen the dialog, which the listed test should catch.
