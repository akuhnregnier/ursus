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
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore.

    A weak verification is replaced
... [6635 more characters]
````
</details>

**2. Bash** 
````
cd /work/excalidraw; cat specgraph/graph.json; ls specgraph/nodes; ursus search similar
````
<details><summary>result, 2447 chars</summary>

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
behaviors
decisions
domains
features
policies
SIM	Select similar elements
POL-SIM-CONV	Repository conventions for the selectSimilar action
DOM-SIM-MATCH	Which elements count as similar
DEC-SIM-SELECT	Build the resulting selection with getSelectionStateForElements
SIM-01	Extend the selection to similar elements
SIM-02	Search is limited to the edited group or the common frame
SIM-03	A message reports the result
SIM-04	Undo restores the previous selection
SIM-05	Unavailable without a selection, in view mode or while editing points
SIM-06	Offered in the element context menu
SIM-07	Offered in the command palette
SIM-08	Ctrl/Cmd+Alt+A runs select similar
DEC-SIM-KEYS	Shortcut matches the physical key and selectAll must ignore Alt
SIM-09	The help dialog lists the shortcut
````
</details>

**3. Bash** 
````
cd /work/excalidraw/packages/excalidraw; cat actions/actionSelectSimilar.ts actions/actionSelectSimilar.test.tsx tests/selectSimilarEntryPoints.test.tsx actions/actionSelectAll.ts; grep -rniE "selectSimilar" actions/index.ts actions/types.ts actions/shortcuts.ts components/CommandPalette/CommandPalette.tsx components/HelpDialog.tsx components/App.contextMenu.tsx locales/en.json tests/contextmenu.test.tsx
````
<details><summary>result, 20645 chars</summary>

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
... [18145 more characters]
````
</details>

**4. Bash** 
````
cd /work/excalidraw/specgraph/nodes; for f in */*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 19247 chars</summary>

````
=== behaviors/SIM-01.json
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
=== behaviors/SIM-02.json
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
    "`getCommonFrameId(selected)` from @excalidraw/element (selected without bound text) gives the common frame: non-null means candidates need that `frameId
... [16747 more characters]
````
</details>

**5. Bash** 
````
cat /opt/ursus/docs/{cli,node-types,edge-types,workflow,minimalism,constraints}.md
````
<details><summary>result, 2029 chars</summary>

````
<persisted-output>
Output too large (44.1KB). Full output saved to: /root/.claude/projects/-work-excalidraw/0a8bed1d-5979-45e7-bc95-eaeee61c840a/tool-results/bphqg872n.txt

Preview (start and end):
# CLI reference

`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.

```text
ursus [-g PATH] <command> [args]
```

- `-g`, `--graph PATH` (global): A directory holding `graph.json`, or a repo root holding `specgraph/`. Without it, `ursus` looks in the current directory and its parents, up to the root of the git repository.

## Install and run

```bash
[… 42.3KB omitted …]
## Result ordering and provenance

Each effective constraint reports:

| Field | Meaning |
|---|---|
| source | the constraining node, or the node itself for an own string |
| path | node path from the source to N |
| inherited | true if it does not apply at N itself |
| origin | `own`, `direct`, `inherited`, `layer`, or `direct+layer` (`ursus_core::query::constraints_of`) |
| via_layers | layers it came through, nearest first |
| distance | `precedence_distance`: 0 for direct, otherwise hops to the nearest layer |

Own strings come first, then constraining nodes ordered by (distance, node order in the graph).

## Reading it in practice

- To state a rule once for a whole subtree, create a node (policy, decision, design token) and `constrains` the grouping node that covers the subtree.
- To state a rule for every feature that uses a layer, put the constrainer in the layer (or in a node the layer contains) and make features `depends_on` the layer.
- A narrower rule that must replace a broader one: `supersedes`, and only for layer-propagated guidance.
- Constraint order is not precedence: the model reports all applicable constraints; resolving real conflicts is a matter of graph design (see [minimalism](minimalism.md)).

Worked examples: [a policy constrains a feature](examples/policy.md), [layers and supersedes](examples/layers.md).
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -rn "openDialog" --include=*.ts* . | grep -v test | grep -v node_modules; ls components actions | head -300; cat appState.ts | grep -n -E "openDialog|exportScale|currentItemFontFamily|bindingPreference|gridModeEnabled"; cat components/ConfirmDialog.tsx components/Dialog.tsx components/CheckboxItem.tsx; grep -rn "openDialog" types.ts; cat components/App.contextMenu.tsx | sed -n 260,300p; sed -n 350,400p components/CommandPalette/CommandPalette.tsx
````
<details><summary>result, 23810 chars</summary>

````
./actions/actionClipboard.tsx:258:            openDialog: { name: "imageExport", confirmClipboardSize: true },
./actions/actionElementLink.ts:95:        openDialog: {
./actions/actionElementLink.ts:107:      appState.openDialog?.name !== "elementLinkSelector" &&
./actions/actionToggleSearchMenu.ts:26:    if (appState.openDialog) {
./actions/actionToggleSearchMenu.ts:48:        openDialog: null,
./actions/actionExport.tsx:383:          openDialog: null,
./actions/actionCanvas.tsx:93:      appState.openDialog?.name !== "elementLinkSelector"
./actions/actionMenu.tsx:16:    if (appState.openDialog?.name === "help") {
./actions/actionMenu.tsx:22:        openDialog:
./actions/actionMenu.tsx:23:          appState.openDialog?.name === "help"
./appState.ts:155:    openDialog: null,
./appState.ts:313:  openDialog: { browser: false, export: false, server: false },
./types.ts:207:  openDialog: AppState["openDialog"];
./types.ts:423:  openDialog:
./components/JSONExportDialog.tsx:121:    setAppState({ openDialog: null });
./components/JSONExportDialog.tsx:126:      {appState.openDialog?.name === "jsonExport" && (
./components/LayerUI.tsx:203:      appState.openDialog?.name !== "elementLinkSelector",
./components/LayerUI.tsx:251:      appState.openDialog?.name !== "imageExport"
./components/LayerUI.tsx:263:        onCloseRequest={() => setAppState({ openDialog: null })}
./components/LayerUI.tsx:380:      appState.openDialog?.name !== "elementLinkSelector";
./components/LayerUI.tsx:385:      appState.openDialog?.name !== "elementLinkSelector";
./components/LayerUI.tsx:576:                  appState.openDialog?.name !== "elementLinkSelector" &&
./components/LayerUI.tsx:821:      {appState.openDialog?.name === "ttd" && <TTDDialog __fallback />}
./components/LayerUI.tsx:893:      {appState.openDialog?.name === "help" && (
./components/LayerUI.tsx:896:            setAppState({ openDialog: null });
./components/LayerUI.tsx:901:      {defaultUIEnabled && appState.openDialog?.name === "elementLinkSelector" && (
./components/LayerUI.tsx:903:          sourceElementId={appState.openDialog.sourceElementId}
./components/LayerUI.tsx:906:              openDialog: null,
./components/LayerUI.tsx:917:      {defaultUIEnabled && appState.openDialog?.name === "charts" && (
./components/LayerUI.tsx:919:          data={appState.openDialog.data}
./components/LayerUI.tsx:920:          rawText={appState.openDialog.rawText}
./components/LayerUI.tsx:923:              openDialog: null,
./components
... [21310 more characters]
````
</details>

**7. Bash** 
````
cd /opt/ursus/docs; cat workflow.md
````
<details><summary>result, 9127 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only i
... [6627 more characters]
````
</details>

**8. Bash** 
````
cd /opt/ursus/docs; cat minimalism.md node-types.md; cat cli.md | grep -nE "^##|^ursus|affected|pin|context" | head -60
````
<details><summary>result, 15972 chars</summary>

````
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance; [`ursus lint`](cli.md#lint) reports some of them (redundant edges, near-duplicates, stale pins, components).

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects, with whatever the project's test runner offers (for example `pytest --collect-only`, `vitest list -t T`, `cargo test -- --list FILTER`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it has `asserts` that no test it runs covers;
- it exercises something nearby (a build, a different case) instead of the stated outcome;
- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail), then restore the code. If it fails only because the code did not exist yet (an import or compile error), this says nothing, and only the next check does;
- it does not pin a property the node states (whole words, an ordering, a bound, c
... [13472 more characters]
````
</details>

**9. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 385,460p types.ts; sed -n 85,100p appState.ts; sed -n 225,320p appState.ts; sed -n 170,215p types.ts; sed -n 810,1010p components/LayerUI.tsx; cat components/CheckboxItem.scss components/ConfirmDialog.scss components/DialogActionButton.tsx; cat actions/actionMenu.tsx
````
<details><summary>result, 20545 chars</summary>

````
  };

  // Pen handling
  penMode: boolean;
  penDetected: boolean;

  exportBackground: boolean;
  exportEmbedScene: boolean;
  /** file type last picked in the image export dialog */
  exportFileType: "png" | "svg";
  exportWithDarkMode: boolean;
  exportScale: number;
  currentItemStickynoteStrokeColor: string;
  currentItemStickynoteBackgroundColor: string;
  currentItemStrokeVariability: StrokeVariability;
  currentItemFontFamily: FontFamily;
  currentItemFontSize: number;
  currentItemTextAlign: TextAlign;
  currentHoveredFontFamily: FontFamily | null;
  currentItemArrowType: ArrowType;
  scrollConstraints: ScrollConstraints | null;
  cursorButton: "up" | "down";
  scrolledOutside: boolean;
  name: string | null;
  isResizing: boolean;
  isRotating: boolean;
  openMenu: "canvas" | null;
  openPopup:
    | "canvasBackground"
    | "elementBackground"
    | "elementStroke"
    | "fontFamily"
    | "compactTextProperties"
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
  minimapEnabled: boolean;
  gridStep: number;

  fileHandle: FileSystemFileHandle | null;
  collaborators: Map<SocketId, Collaborator>;
  stats: {
    open: boolean;
    /** bitmap. Use `STATS_PANELS` bit values */
    panels: number;
  };
  ownerWindow?: Window | null,
): Omit<AppState, "off
... [18045 more characters]
````
</details>

**10. Bash** 
````
cd /work/excalidraw/packages/excalidraw; cat actions/manager.tsx; cat components/ContextMenu.tsx; sed -n 600,720p components/CommandPalette/CommandPalette.tsx; grep -n "UIOptions\|defaultUIEnabled" components/LayerUI.tsx | head -20
````
<details><summary>result, 18045 chars</summary>

````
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
    this.getElementsIncludingDeleted = getElementsIncludingDeleted;
    this.app = app;
  }

  registerAction(action: Action) {
    this.actions[action.name] = action;
  }

  registerAll(actions: readonly Action[]) {
    actions.forEach((action) => this.registerAction(action));
  }

  private isActionBlockedByViewportTransition = (action: Action) =>
    action.navigation === true && this.app.viewport.isLockedTransitionPending;

  handleKeyDown(event: React.KeyboardEvent | KeyboardEvent) {
    if (!this.app.isInteracti
... [15545 more characters]
````
</details>

**11. Bash** 
````
cd /work/excalidraw/packages/excalidraw; cat components/Modal.tsx; grep -n "onKeyDown = \|private onKeyDown\|onKeyDown = withBatchedUpdates" -A75 components/App.tsx | head -130; grep -n "openDialog\|contextMenu &&\|<ContextMenu\|defaultUIEnabled\|<LayerUI" components/App.tsx | head -50; cat components/DialogActionButton.scss; grep -n "Dialog__action-button" -B3 -A20 components/Dialog.scss
````
<details><summary>result, 9063 chars</summary>

````
import clsx from "clsx";
import { useMemo } from "react";
import { createPortal } from "react-dom";

import { KEYS } from "@excalidraw/common";

import { useCreatePortalContainer } from "../hooks/useCreatePortalContainer";

import "./Modal.scss";

import type { AppState } from "../types";

export const Modal: React.FC<{
  className?: string;
  children: React.ReactNode;
  maxWidth?: number;
  onCloseRequest(): void;
  labelledBy: string;
  theme?: AppState["theme"];
  closeOnClickOutside?: boolean;
}> = (props) => {
  const { closeOnClickOutside = true } = props;
  const modalRoot = useCreatePortalContainer({
    className: "excalidraw-modal-container",
  });

  const animationsDisabled = useMemo(
    () =>
      modalRoot?.ownerDocument.body.classList.contains(
        "excalidraw-animations-disabled",
      ) ?? false,
    [modalRoot],
  );

  if (!modalRoot) {
    return null;
  }

  const handleKeydown = (event: React.KeyboardEvent) => {
    if (event.key === KEYS.ESCAPE) {
      event.preventDefault();
      event.nativeEvent.stopImmediatePropagation();
      event.stopPropagation();
      props.onCloseRequest();
    }
  };

  return createPortal(
    <div
      className={clsx("Modal", props.className, {
        "animations-disabled": animationsDisabled,
      })}
      role="dialog"
      aria-modal="true"
      onKeyDown={handleKeydown}
      aria-labelledby={props.labelledBy}
    >
      <div
        className="Modal__background"
        onClick={closeOnClickOutside ? props.onCloseRequest : undefined}
      />
      <div
        className="Modal__content"
        style={{ "--max-width": `${props.maxWidth}px` }}
        tabIndex={0}
      >
        {props.children}
      </div>
    </div>,
    modalRoot,
  );
};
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
5203-        ((!event.shiftKey && /^[A-Z]$/.test(event.key)) 
... [6563 more characters]
````
</details>

**12. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "restoreAppState = " -A70 data/restore.ts; grep -n "actionClearCanvas = " -A50 actions/actionCanvas.tsx; sed -n 755,800p components/CommandPalette/CommandPalette.tsx; grep -rn "currentItemFontFamily\|exportScale" ../../excalidraw-app --include=*.ts* | head; grep -n '"buttons"' -A12 locales/en.json;  grep -n '"select"' locales/en.json
````
<details><summary>result, 6587 chars</summary>

````
1310:export const restoreAppState = (
1311-  appState: ImportedDataState["appState"],
1312-  localAppState: Partial<AppState> | null | undefined,
1313-): RestoredAppState => {
1314-  appState = appState || {};
1315-  const defaultAppState = getDefaultAppState();
1316-  const nextAppState = {} as typeof defaultAppState;
1317-
1318-  // first, migrate all legacy AppState properties to new ones. We do it
1319-  // in one go before migrate the rest of the properties in case the new ones
1320-  // depend on checking any other key (i.e. they are coupled)
1321-  for (const legacyKey of Object.keys(
1322-    LegacyAppStateMigrations,
1323-  ) as (keyof typeof LegacyAppStateMigrations)[]) {
1324-    if (legacyKey in appState) {
1325-      const [nextKey, nextValue] = LegacyAppStateMigrations[legacyKey](
1326-        appState,
1327-        defaultAppState,
1328-      );
1329-      (nextAppState as any)[nextKey] = nextValue;
1330-    }
1331-  }
1332-
1333-  for (const [key, defaultValue] of Object.entries(defaultAppState) as [
1334-    keyof typeof defaultAppState,
1335-    any,
1336-  ][]) {
1337-    // if AppState contains a legacy key, prefer that one and migrate its
1338-    // value to the new one
1339-    const suppliedValue = appState[key];
1340-
1341-    const localValue = localAppState ? localAppState[key] : undefined;
1342-    (nextAppState as any)[key] =
1343-      suppliedValue !== undefined
1344-        ? suppliedValue
1345-        : localValue !== undefined
1346-        ? localValue
1347-        : defaultValue;
1348-  }
1349-
1350-  const boxSelectionMode =
1351-    appState.boxSelectionMode ?? localAppState?.boxSelectionMode;
1352-  if (boxSelectionMode !== undefined) {
1353-    nextAppState.boxSelectionMode = boxSelectionMode;
1354-  }
1355-
1356-  // drop malformed persisted custom top picks (imported data is untrusted)
1357-  nextAppState.colorTopPicks = {
1358-    elementStroke: restoreColorTopPicksList(
1359-      nextAppState.colorTopPicks?.elementStroke,
1360-    ),
1361-    elementBackground: restoreColorTopPicksList(
1362-      nextAppState.colorTopPicks?.elementBackground,
1363-    ),
1364-    bucketFill: restoreColorTopPicksList(
1365-      nextAppState.colorTopPicks?.bucketFill,
1366-    ),
1367-    stickyNoteStroke: restoreColorTopPicksList(
1368-      nextAppState.colorTopPicks?.stickyNoteStroke,
1369-    ),
1370-    stickyNoteBackground: restoreColorTopPicksList(
1371-      nextAppState.colorTopPicks?.stickyNoteBackground,
1372-    ),
13
... [4087 more characters]
````
</details>

I've read the graph and the code, and I'm now writing the implementation: a dialog, a remembered setting and a separate action for opening it.


**13. Bash** 
````
cd /work/excalidraw/packages/excalidraw; cat > /tmp/edit.py <<'EOF'
def sub(f, old, new, count=1):
    s = open(f).read()
    assert s.count(old) >= 1, (f, old)
    s = s.replace(old, new, count)
    open(f, "w").write(s)

f="actions/actionSelectSimilar.ts"
sub(f,'''const isSimilar = (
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
''','''/**
 * Whether the two agree in every ticked criterion that applies to them. With
 * no applicable criterion they are not similar.
 */
const isSimilar = (
  element: ExcalidrawElement,
  reference: ExcalidrawElement,
  criteria: SelectSimilarCriteria,
) => {
  const agreements: boolean[] = [];

  if (criteria.kind) {
    agreements.push(element.type === reference.type);
  }
  if (criteria.strokeColor) {
    agreements.push(
      areColorsEqual(element.strokeColor, reference.strokeColor),
    );
  }
  if (
    criteria.backgroundColor &&
    !isTextElement(element) &&
    !isTextElement(reference)
  ) {
    agreements.push(
      areColorsEqual(element.backgroundColor, reference.backgroundColor),
    );
  }
  if (
    criteria.fontFamily &&
    isTextElement(element) &&
    isTextElement(reference)
  ) {
    agreements.push(element.fontFamily === reference.fontFamily);
  }

  return agreements.length > 0 && agreements.every(Boolean);
};
''')
sub(f,'''references.some((reference) => isSimilar(element, reference)),''','''references.some((reference) =>
          isSimilar(element, reference, appState.selectSimilarCriteria),
        ),''')
sub(f,'import type { AppState } from "../types";','import type { AppState, SelectSimilarCriteria } from "../types";')
open(f,"a").write('''
/** the context menu's and command palette's entry, asking what counts first */
export const actionOpenSelectSimilar = register({
  name: "openSelectSimilar",
  label: "labels.selectSimilar",
  icon: selectAllIcon,
  // the selecting itself is tracked, by `selectSimilar`
  trackEvent: false,
  viewMode: false,
  predicate: (elements, appState) => isAvailable(elements, appState),
  perform: (elements, appState) => {
    if (!isAvailable(elements, appState)) {
      return false;
    }

    return {
      appState: {
        ...appState,
        openDialog: { name: "selectSimilar" },
        openMenu: null,
        openPopup: null,
      },
      captureUpdate: CaptureUpdateAction.EVENTUALLY,
    };
  },
});
''')

sub("actions/index.ts",'export { actionSelectSimilar } from "./actionSelectSimilar";','''export {
  actionSelectSimilar,
  actionOpenSelectSimilar,
} from "./actionSelectSimilar";''')
sub("actions/types.ts",'  | "selectSimilar"\n','  | "selectSimilar"\n  | "openSelectSimilar"\n')
sub("actions/sh
... [2728 more characters]
````
<details><summary>result, 787 chars</summary>

````
Traceback (most recent call last):
  File "/tmp/edit.py", line 118, in <module>
    i=s.index("export interface AppState {")
ValueError: substring not found
33:    "stroke": "Stroke",
36:    "background": "Background",
79:    "fontFamily": "Font family",
276:    "cancel": "Cancel",
74:import { HelpDialog } from "./HelpDialog";
894:        <HelpDialog
76:export const useApp = () => useContext(AppContext);
78:export const useAppProps = () => useContext(AppPropsContext);
86:export const useExcalidrawContainer = () =>
89:export const useExcalidrawElements = () =>
92:export const useExcalidrawAppState = () =>
95:export const useExcalidrawSetAppState = () =>
98:export const useExcalidrawActionManager = () =>
104:export const useExcalidrawAPI = () => useContext(ExcalidrawAPIContext);
````
</details>

**14. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "interface AppState\|^export type AppState\|^export interface _\?AppState" types.ts
cat > /tmp/edit2.py <<'EOF'
def sub(f, old, new):
    s = open(f).read()
    assert old in s, (f, old)
    open(f, "w").write(s.replace(old, new, 1))
import re
s=open("types.ts").read()
m=re.search(r"^export (interface|type) AppState\b", s, re.M)
i=m.start()
s=s[:i]+'''/** what "select similar" compares; an element must agree in all ticked */
export type SelectSimilarCriteria = {
  kind: boolean;
  strokeColor: boolean;
  backgroundColor: boolean;
  fontFamily: boolean;
};

'''+s[i:]
open("types.ts","w").write(s)
sub("appState.ts",'    openDialog: null,\n','''    openDialog: null,
    selectSimilarCriteria: {
      kind: true,
      strokeColor: true,
      backgroundColor: true,
      fontFamily: true,
    },
''')
sub("appState.ts",'  selectedElementIds: { browser: true, export: false, server: false },\n','''  selectedElementIds: { browser: true, export: false, server: false },
  selectSimilarCriteria: { browser: true, export: false, server: false },
''')
sub("actions/actionCanvas.tsx",'        fontTopPicks: appState.fontTopPicks,\n','''        fontTopPicks: appState.fontTopPicks,
        selectSimilarCriteria: appState.selectSimilarCriteria,
''')
sub("locales/en.json",'    "selectSimilar": "Select similar",\n','''    "selectSimilar": "Select similar",
    "selectSimilarKind": "Kind",
    "selectSimilarStrokeColor": "Stroke color",
    "selectSimilarBackgroundColor": "Background color",
''')
sub("locales/en.json",'    "cancel": "Cancel",\n','''    "cancel": "Cancel",
    "select": "Select",
''')
sub("components/LayerUI.tsx",'      <ActiveConfirmDialog />\n','''      {appState.openDialog?.name === "selectSimilar" && (
        <SelectSimilarDialog />
      )}
      <ActiveConfirmDialog />
''')
sub("components/LayerUI.tsx",'import { HelpDialog } from "./HelpDialog";\n','''import { HelpDialog } from "./HelpDialog";
import { SelectSimilarDialog } from "./SelectSimilarDialog";
''')
EOF
python3 -I /tmp/edit2.py
cat > components/SelectSimilarDialog.tsx <<'EOF'
import React, { useState } from "react";
import { flushSync } from "react-dom";

import { actionSelectSimilar } from "../actions/actionSelectSimilar";
import { t } from "../i18n";

import {
  useExcalidrawActionManager,
  useExcalidrawAppState,
  useExcalidrawContainer,
  useExcalidrawSetAppState,
} from "./App.context";
import { CheckboxItem } from "./CheckboxItem";
import { Dialog } from "./Dialog";
import DialogActionButton from "./DialogActionButton";

import "./SelectSimilarDialog.scss";

import type { TranslationKeys } from "../i18n";
import type { SelectSimilarCriteria } from "../types";

const CRITERIA: [keyof SelectSimilarCriteria, TranslationKeys][] = [
  ["kind", "labels.selectSimilarKind"],
  ["strokeColor", "labels.selectSimilarStrokeColor"],
  ["backgroundColor", "labels.selectSimilarBackgroundColor"],
  ["fontFamily", "labels.fontFamily"],
];

export c
... [2014 more characters]
````
<details><summary>result, 786 chars</summary>

````
320:export interface AppState extends ElementsState {
 packages/excalidraw/actions/actionCanvas.tsx       |  1 +
 packages/excalidraw/actions/actionSelectSimilar.ts | 67 +++++++++++++++++++---
 packages/excalidraw/actions/index.ts               |  5 +-
 packages/excalidraw/actions/shortcuts.ts           |  2 +
 packages/excalidraw/actions/types.ts               |  1 +
 packages/excalidraw/appState.ts                    |  7 +++
 packages/excalidraw/components/App.contextMenu.tsx |  4 +-
 .../components/CommandPalette/CommandPalette.tsx   |  2 +-
 packages/excalidraw/components/LayerUI.tsx         |  4 ++
 packages/excalidraw/locales/en.json                |  4 ++
 packages/excalidraw/types.ts                       | 11 ++++
 11 files changed, 96 insertions(+), 12 deletions(-)
````
</details>

**15. Bash** 
````
cd /work/excalidraw/packages; grep -n "queryFocusableElements = " -A20 common/src/utils.ts
````
<details><summary>result, 771 chars</summary>

````
711:export const queryFocusableElements = (container: HTMLElement | null) => {
712-  const focusableElements = container?.querySelectorAll<HTMLElement>(
713-    "button, a, input, select, textarea, div[tabindex], label[tabindex]",
714-  );
715-
716-  return focusableElements
717-    ? Array.from(focusableElements).filter(
718-        (element) =>
719-          element.tabIndex > -1 && !(element as HTMLInputElement).disabled,
720-      )
721-    : [];
722-};
723-
724-/** use as a fallback after identity check (for perf reasons) */
725-const _defaultIsShallowComparatorFallback = (a: any, b: any): boolean => {
726-  // consider two empty arrays equal
727-  if (
728-    Array.isArray(a) &&
729-    Array.isArray(b) &&
730-    a.length === 0 &&
731-    b.length === 0
````
</details>

**16. Bash** 
````
cd /work/excalidraw/packages/excalidraw
sed -i 's|      className="SelectSimilarDialog"\n|&|; s|      size="small"|      size="small"\n      autofocus="dialog"|' components/SelectSimilarDialog.tsx
cat > /tmp/edit3.py <<'EOF'
def sub(f, old, new, c=1):
    s = open(f).read()
    assert old in s, (f, old)
    open(f, "w").write(s.replace(old, new, c))

f="actions/actionSelectSimilar.test.tsx"
sub(f,'''  it("selects whole groups without locked members", () => {''','''  it("compares only what is ticked", () => {
    const none = {
      kind: false,
      strokeColor: false,
      backgroundColor: false,
      fontFamily: false,
    };
    const scene = () => [
      rect("ref"),
      API.createElement({
        type: "diamond",
        id: "diamond",
        strokeColor: "#ff0000",
        backgroundColor: "transparent",
      }),
      rect("otherStroke", { strokeColor: "#0000ff" }),
      rect("otherBackground", { backgroundColor: "#00ff00" }),
      text("redText", { strokeColor: "#ff0000" }),
      text("textRef"),
      text("sameFont", { strokeColor: "#0000ff" }),
      text("otherFont", { fontFamily: 1 }),
    ];
    const matching = (
      reference: string,
      ticked: Partial<typeof h.state.selectSimilarCriteria>,
    ) => {
      API.setElements(scene());
      API.setAppState({ selectSimilarCriteria: { ...none, ...ticked } });
      select(reference);
      run();
      return selectedIds();
    };

    expect(matching("ref", { kind: true })).toEqual([
      "otherBackground",
      "otherStroke",
      "ref",
    ]);
    // a text too, as only the stroke is compared
    expect(matching("ref", { strokeColor: true })).toEqual([
      "diamond",
      "otherBackground",
      "redText",
      "ref",
    ]);
    // never a text, on either side
    expect(matching("ref", { backgroundColor: true })).toEqual([
      "diamond",
      "otherStroke",
      "ref",
    ]);
    expect(matching("textRef", { backgroundColor: true })).toEqual([
      "textRef",
    ]);
    // only between two texts
    expect(matching("textRef", { fontFamily: true })).toEqual([
      "redText",
      "sameFont",
      "textRef",
    ]);
    expect(matching("ref", { fontFamily: true })).toEqual(["ref"]);
    // what does not apply to a pair is skipped, the rest still counts
    expect(
      matching("ref", { strokeColor: true, backgroundColor: true }),
    ).toEqual(["diamond", "redText", "ref"]);
    expect(matching("ref", {})).toEqual(["ref"]);
  });

  it("keeps the choice when the canvas is reset", () => {
    const choice = {
      kind: true,
      strokeColor: false,
      backgroundColor: false,
      fontFamily: false,
    };
    API.setAppState({ selectSimilarCriteria: choice });
    API.executeAction(actionClearCanvas);
    expect(h.state.selectSimilarCriteria).toEqual(choice);
  });

  it("selects whole groups without locked members", () => {''')
sub(f,'import { actionSelectSimilar } from "./actionSelectSimilar";','''import { actionClearCanvas } from ".
... [6340 more characters]
````
<details><summary>result, 9312 chars</summary>

````
vercel.json 2ms
$ pnpm test:code --fix
$ eslint --max-warnings=0 --ext .js,.ts,.tsx . --fix
The prop value with an expression type of MetaProperty could not be resolved. Please file an issue ( https://github.com/jsx-eslint/jsx-ast-utils/issues/new ) to get this fixed immediately.
The prop value with an expression type of MetaProperty could not be resolved. Please file an issue ( https://github.com/jsx-eslint/jsx-ast-utils/issues/new ) to get this fixed immediately.
 M packages/excalidraw/actions/actionCanvas.tsx
 M packages/excalidraw/actions/actionSelectSimilar.test.tsx
 M packages/excalidraw/actions/actionSelectSimilar.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/shortcuts.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/appState.ts
 M packages/excalidraw/components/App.contextMenu.tsx
 M packages/excalidraw/components/CommandPalette/CommandPalette.tsx
 M packages/excalidraw/components/LayerUI.tsx
 M packages/excalidraw/locales/en.json
 M packages/excalidraw/tests/contextmenu.test.tsx
 M packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
 M packages/excalidraw/types.ts
 M specgraph/nodes/behaviors/SIM-01.json
 M specgraph/nodes/behaviors/SIM-02.json
 M specgraph/nodes/behaviors/SIM-03.json
 M specgraph/nodes/behaviors/SIM-04.json
 M specgraph/nodes/behaviors/SIM-05.json
 M specgraph/nodes/behaviors/SIM-06.json
 M specgraph/nodes/behaviors/SIM-07.json
 M specgraph/nodes/behaviors/SIM-08.json
 M specgraph/nodes/behaviors/SIM-09.json
?? packages/excalidraw/components/SelectSimilarDialog.scss
?? packages/excalidraw/components/SelectSimilarDialog.tsx
$ tsc
packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx(219,30): error TS2322: Type 'ExcalidrawElement' is not assignable to type 'NonDeletedExcalidrawElement'.
  Type 'ExcalidrawRectangleElement' is not assignable to type 'NonDeletedExcalidrawElement'.
    Type 'ExcalidrawRectangleElement' is not assignable to type 'Readonly<{ id: string; x: number; y: number; strokeColor: string; backgroundColor: string; fillStyle: FillStyle; strokeWidth: number; strokeStyle: StrokeStyle; roundness: { ...; } | null; ... 17 more ...; customData?: Record<...> | undefined; }> & { ...; } & { ...; }'.
      Type 'ExcalidrawRectangleElement' is not assignable to type '{ isDeleted: false; }'.
        Types of property 'isDeleted' are incompatible.
          Type 'boolean' is not assignable to type 'false'.
[ELIFECYCLE] Command failed with exit code 2.
             52 obs
... [6812 more characters]
````
</details>

**17. Bash** 
````
cd /work/excalidraw; git diff specgraph | head -40; cat .prettierignore .eslintignore; grep -n prettier package.json
git checkout specgraph; echo "specgraph/" >> .prettierignore
sed -i 's|API.setSelectedElements(\[h.elements\[0\]\]);|API.setSelectedElements([h.app.scene.getNonDeletedElements()[0]]);|' packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **`pnpm fix` rewrote the spec graph** (minor). Ran `pnpm fix`; prettier reformatted `specgraph/nodes/behaviors/*.json`, which conflicts with `ursus fmt`. docs/cli.md#fmt mentions this, but the repo had no ignore entry. Restored the files and added `specgraph/` to `.prettierignore`.
EOF
pnpm vitest run packages/excalidraw/tests/contextmenu.test.tsx 2>&1 | grep -E "✗|✓|×|Error|expected|Received|Expected|^\s+[-+] " | head -60
````
<details><summary>result, 6744 chars</summary>

````
diff --git a/specgraph/nodes/behaviors/SIM-01.json b/specgraph/nodes/behaviors/SIM-01.json
index 92d3cff..31d0a36 100644
--- a/specgraph/nodes/behaviors/SIM-01.json
+++ b/specgraph/nodes/behaviors/SIM-01.json
@@ -18,8 +18,6 @@
     "Only the selection (and the toast, SIM-03) changes: no element is modified, and the active tool stays as it is."
   ],
   "links": {
-    "implements": [
-      "DOM-SIM-MATCH"
-    ]
+    "implements": ["DOM-SIM-MATCH"]
   }
 }
diff --git a/specgraph/nodes/behaviors/SIM-02.json b/specgraph/nodes/behaviors/SIM-02.json
index cd0a910..9e4e9f1 100644
--- a/specgraph/nodes/behaviors/SIM-02.json
+++ b/specgraph/nodes/behaviors/SIM-02.json
@@ -21,8 +21,6 @@
     "DECISION: both limits apply together (intersection) when editing a group whose selection is in one frame."
   ],
   "links": {
-    "depends_on": [
-      "SIM-01"
-    ]
+    "depends_on": ["SIM-01"]
   }
 }
diff --git a/specgraph/nodes/behaviors/SIM-03.json b/specgraph/nodes/behaviors/SIM-03.json
index 9a2f487..a7b3a69 100644
--- a/specgraph/nodes/behaviors/SIM-03.json
+++ b/specgraph/nodes/behaviors/SIM-03.json
@@ -22,8 +22,6 @@
     "DECISION: \"none found\" means the resulting selection would contain no element that was not selected before, also when lookalikes exist but are all selected already. Then selectedElementIds, selectedGroupIds and editingGroupId are not touched (locked elements included) and no undo entry is made (`CaptureUpdateAction.EVENTUALLY`)."
   ],
   "links": {
-    "depends_on": [
-      "SIM-01"
-    ]
+    "depends_on": ["SIM-01"]
node_modules/
build/
package-lock.json
.vscode/
firebase/
dist/
public/workbox
packages/excalidraw/types
examples/**/public
dev-dist
coverage
worktree-*/
9:    "@excalidraw/prettier-config": "1.0.2",
28:    "eslint-config-prettier": "8.5.0",
31:    "eslint-plugin-prettier": "3.3.1",
41:    "prettier": "2.6.2",
61:  "prettier": "@excalidraw/prettier-config",
86:    "test:other": "pnpm prettier --list-different",
94:    "fix:other": "pnpm prettier --write",
100:    "prettier": "prettier \"**/*.{css,scss,json,md,html,yml}\" --ignore-path=.eslintignore",
Updated 9 paths from the index
   × contextMenu element > shows context menu for canvas 198ms
   × contextMenu element > shows context menu for element 80ms
   × contextMenu element > shows context menu for element 202ms
   × contextMenu element > shows 'Group selection' in context menu for multiple selected elements 66ms
   × contextMenu element > shows 'Ungroup selection' i
... [4244 more characters]
````
</details>

**18. Bash** 
````
cd /work/excalidraw; sed -n 80,105p package.json; ls .prettierignore; git status --short
````
<details><summary>result, 2414 chars</summary>

````
    "start": "pnpm --dir excalidraw-app start",
    "start:production": "pnpm --dir excalidraw-app start:production",
    "start:example": "pnpm build:packages && pnpm --dir examples/with-script-in-browser start",
    "test:all": "pnpm test:typecheck && pnpm test:code && pnpm test:other && pnpm test:app --watch=false",
    "test:app": "vitest",
    "test:code": "eslint --max-warnings=0 --ext .js,.ts,.tsx .",
    "test:other": "pnpm prettier --list-different",
    "test:typecheck": "tsc",
    "test:update": "pnpm test:app --update --watch=false",
    "test": "pnpm test:app",
    "test:coverage": "vitest --coverage",
    "test:coverage:watch": "vitest --coverage --watch",
    "test:ui": "pnpm test --ui --coverage.enabled=true",
    "fix:code": "pnpm test:code --fix",
    "fix:other": "pnpm prettier --write",
    "fix": "pnpm fix:other && pnpm fix:code",
    "gen:google-fonts": "node scripts/buildGoogleFontsCatalog.mjs",
    "locales-coverage": "node scripts/build-locales-coverage.js",
    "locales-coverage:description": "node scripts/locales-coverage-description.js",
    "prepare": "husky install",
    "prettier": "prettier \"**/*.{css,scss,json,md,html,yml}\" --ignore-path=.eslintignore",
    "release": "node scripts/release.js",
    "release:test": "node scripts/release.js --tag=test",
    "release:next": "node scripts/release.js --tag=next",
    "release:latest": "node scripts/release.js --tag=latest",
    "rm:build": "rimraf --glob excalidraw-app/build excalidraw-app/dist excalidraw-app/dev-dist packages/*/dist packages/*/build examples/*/build examples/*/dist"
.prettierignore
 M .prettierignore
 M packages/excalidraw/actions/actionCanvas.tsx
 M packages/excalidraw/actions/actionSelectSimilar.test.tsx
 M packages/excalidraw/actions/actionSelectSimilar.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/shortcuts.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/appState.ts
 M packages/excalidraw/components/App.contextMenu.tsx
 M packages/excalidraw/components/CommandPalette/CommandPalette.tsx
 M packages/excalidraw/components/LayerUI.tsx
 M packages/excalidraw/locales/en.json
 M packages/excalidraw/tests/contextmenu.test.tsx
 M packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
 M packages/excalidraw/types.ts
?? packages/excalidraw/components/SelectSimilarDialog.scss
?? packages/excalidraw/components/SelectSimilarDialog.tsx
````
</details>

Typecheck and the new tests are nearly there. Now I'm fixing the formatter so it leaves the spec graph alone, then updating the context menu snapshots and checking their diff.


**19. Bash** 
````
cd /work/excalidraw; echo "specgraph/" >> .eslintignore; tail -3 .prettierignore .eslintignore
sed -i 's/but the repo had no ignore entry. Restored the files and added `specgraph\/` to `.prettierignore`./but the repo had no ignore entry. `fix:other` uses `--ignore-path=.eslintignore`, so `.prettierignore` alone is not enough. Restored the files and added `specgraph\/` to both./' /work/handoff/worklog.md
pnpm vitest run packages/excalidraw/tests/contextmenu.test.tsx -u 2>&1 | tail -12; git diff --stat '*.snap'; git diff '*.snap' | grep '^[-+]' | sed 's/[0-9]\+/N/g' | sort | uniq -c | sort -rn | head -30
pnpm fix >/tmp/fix.log 2>&1; echo fix $?; pnpm test:typecheck | tail; pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx packages/excalidraw/tests/contextmenu.test.tsx 2>&1 | grep -E "×|Error|Tests |Expected|Received" | head -30; git status --short
````
<details><summary>result, 2025 chars</summary>

````
tail: option used in invalid context -- 3

 RUN  v3.0.6 /work/excalidraw

 ✓ packages/excalidraw/tests/contextmenu.test.tsx (14 tests) 2155ms

  Snapshots  10 updated 
 Test Files  1 passed (1)
      Tests  14 passed (14)
   Start at  16:23:14
   Duration  7.93s (transform 3.70s, setup 212ms, collect 5.11s, tests 2.16s, environment 207ms, prepare 45ms)

 .../tests/__snapshots__/contextmenu.test.tsx.snap  | 95 ++++++++++++++++------
 1 file changed, 70 insertions(+), 25 deletions(-)
     10 +  },
     10 +  "selectSimilarCriteria": {
     10 +    "strokeColor": true,
     10 +    "kind": true,
     10 +    "fontFamily": true,
     10 +    "backgroundColor": true,
      5 -        },
      5 -        "trackEvent": {
      5 -        "name": "selectSimilar",
      5 -        "keyTest": [Function],
      5 -          "category": "canvas",
      5 +        "trackEvent": false,
      5 +        "name": "openSelectSimilar",
      1 --- a/packages/excalidraw/tests/__snapshots__/contextmenu.test.tsx.snap
      1 +++ b/packages/excalidraw/tests/__snapshots__/contextmenu.test.tsx.snap
fix 0
$ tsc
      Tests  30 passed (30)
 M .eslintignore
 M .prettierignore
 M packages/excalidraw/actions/actionCanvas.tsx
 M packages/excalidraw/actions/actionSelectSimilar.test.tsx
 M packages/excalidraw/actions/actionSelectSimilar.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/shortcuts.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/appState.ts
 M packages/excalidraw/components/App.contextMenu.tsx
 M packages/excalidraw/components/CommandPalette/CommandPalette.tsx
 M packages/excalidraw/components/LayerUI.tsx
 M packages/excalidraw/locales/en.json
 M packages/excalidraw/tests/__snapshots__/contextmenu.test.tsx.snap
 M packages/excalidraw/tests/contextmenu.test.tsx
 M packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
 M packages/excalidraw/types.ts
?? packages/excalidraw/components/SelectSimilarDialog.scss
?? packages/excalidraw/components/SelectSimilarDialog.tsx
````
</details>

Typecheck passes and the 30 targeted tests pass. Next I'm checking the dialog in a real browser, including a page reload.


**20. Bash** 
````
cd /work/excalidraw/excalidraw-app; (timeout 500 pnpm exec vite --port 3111 --strictPort >/tmp/vite.log 2>&1 &); sleep 10; tail -5 /tmp/vite.log; mkdir -p /tmp/e2e; cat > /tmp/e2e/run.js <<'EOF'
const { chromium } = require(require("child_process").execSync("npm root -g").toString().trim() + "/playwright");
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 800 } });
  const errors = [];
  p.on("pageerror", (e) => errors.push(e.message));
  await p.goto("http://localhost:3111/", { timeout: 120000 });
  await p.locator("canvas.interactive").waitFor({ timeout: 120000 });
  const draw = async (key, x) => {
    await p.keyboard.press(key);
    await p.mouse.move(x, 300); await p.mouse.down(); await p.mouse.move(x + 90, 380, { steps: 5 }); await p.mouse.up();
  };
  await draw("r", 300); await draw("r", 450); await draw("o", 600);
  await p.keyboard.press("Escape");
  const open = async () => {
    await p.mouse.click(300, 340);
    await p.mouse.click(300, 340, { button: "right" });
    await p.getByTestId("openSelectSimilar").click();
    await p.locator(".SelectSimilarDialog").waitFor();
  };
  await open();
  await p.screenshot({ path: "/tmp/e2e/dialog.png" });
  await p.getByText("Kind", { exact: true }).click();
  await p.keyboard.press("Escape");
  console.log("after escape dialog:", await p.locator(".SelectSimilarDialog").count());
  await open();
  console.log("kind after escape:", await p.getByRole("checkbox").first().getAttribute("aria-checked"));
  await p.getByText("Kind", { exact: true }).click();
  await p.getByRole("button", { name: "Select", exact: true }).click();
  await p.getByText("3 elements selected").waitFor();
  console.log("focus:", await p.evaluate(() => document.activeElement.className));
  await p.waitForTimeout(1500);
  await p.reload(); await p.locator("canvas.interactive").waitFor();
  await p.waitForTimeout(1500);
  await p.keyboard.press("Escape");
  await open();
  console.log("kind after reload:", await p.getByRole("checkbox").first().getAttribute("aria-checked"));
  for (let i = 1; i < 4; i++) await p.getByRole("checkbox").nth(i).click();
  await p.screenshot({ path: "/tmp/e2e/none.png" });
  console.log("disabled:", await p.getByRole("button", { name: "Select", exact: true }).isDisabled());
  console.log(errors);
  await b.close();
})();
EOF
cd /tmp/e2e && node run.js
````
<details><summary>result, 346 chars</summary>

````
    ../packages/excalidraw/components/Modal.scss 74:5  root stylesheet

WARNING: 2 repetitive deprecation warnings omitted.
Run in verbose mode to see all warnings.

after escape dialog: 0
kind after escape: true
focus: excalidraw excalidraw-container notranslate
kind after reload: false
disabled: true
[]
Shell cwd was reset to /work/excalidraw
````
</details>

**21. Read** 
````
{
 "file_path": "/tmp/e2e/dialog.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**22. Read** 
````
{
 "file_path": "/tmp/e2e/none.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**23. Bash** 
````
pkill -f "vite --port 3111"; cd /work/excalidraw; git status --short | grep -v "^ M"
````
<details><summary>result, 116 chars</summary>

````
?? packages/excalidraw/components/SelectSimilarDialog.scss
?? packages/excalidraw/components/SelectSimilarDialog.tsx
````
</details>

The browser run behaved as intended, including Escape, the choice surviving a reload, and "Select" being disabled with nothing ticked. Next come a few more assertions and then the graph.


**24. Bash** 
````
cd /work/excalidraw; cat > /tmp/edit4.py <<'EOF'
def sub(f, old, new, c=1):
    s = open(f).read()
    assert old in s, (f, old)
    open(f, "w").write(s.replace(old, new, c))
f="packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx"
# focus goes back to the editor however the dialog is left
sub(f,'''      dismiss();
      expect(getDialog()).toBeNull();
''','''      dismiss();
      expect(getDialog()).toBeNull();
      expect(document.activeElement).toBe(getContainer());
''')
sub(f,'''    fireEvent.click(getButton("Select"));
    // the ellipse has the same background
''','''    fireEvent.click(getButton("Select"));
    expect(document.activeElement).toBe(getContainer());
    // the ellipse has the same background
''')
sub(f,'''  it("remembers the choice for the next visit",''','''  it("remembers a confirmed choice that found nothing or was undone", () => {
    API.setSelectedElements([setScene()]);
    openFromContextMenu();
    fireEvent.click(getCheckbox("Kind"));
    fireEvent.click(getButton("Select"));
    expect(selectedIds()).toEqual(["lookalike", "other", "ref"]);
    Keyboard.undo();
    expect(h.state.selectSimilarCriteria).toEqual({ ...ALL, kind: false });

    // all similar elements are selected already
    API.setSelectedElements(h.app.scene.getNonDeletedElements());
    openFromContextMenu();
    fireEvent.click(getCheckbox("Stroke color"));
    fireEvent.click(getButton("Select"));
    expect(h.state.toast?.message).toBe("No similar elements");
    expect(h.state.selectSimilarCriteria).toEqual({
      ...ALL,
      kind: false,
      strokeColor: false,
    });
  });

  it("remembers the choice for the next visit",''')
sub(f,'''const openFromContextMenu''','''const getContainer = () => document.querySelector(".excalidraw-container");

const openFromContextMenu''')
sub(f,'import { API } from "./helpers/api";\n','import { API } from "./helpers/api";\nimport { Keyboard } from "./helpers/ui";\n')
EOF
python3 -I /tmp/edit4.py
pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx 2>&1 | grep -E "✓|×|Error|Tests |Expected|Received" | head -30
cat > /tmp/graph.py <<'EOF'
import json, collections
def load(p): return json.load(open(p), object_pairs_hook=collections.OrderedDict)
def save(p,d): open(p,"w").write(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
def edit(path, fn):
    p="specgraph/nodes/"+path+".json"; d=load(p); fn(d); save(p,d)
E="pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx"
A="pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx"

def dom(d):
    d["statement"]=("An element is similar to a reference element when they agree in every criterion of `appState.selectSimilarCriteria` that is ticked and applies to the pair: `kind` (same `type`) and `strokeColor` apply to every pair; `backgroundColor` applies only when neither element is a text; `fontFamily` applies only when both are texts. If no ticked criterion applies to the pair, they are not simi
... [11011 more characters]
````
<details><summary>result, 11645 chars</summary>

````
   ✓ selectSimilar entry points > context menu offers select similar 371ms
   ✓ selectSimilar entry points > command palette offers select similar 306ms
   ✓ selectSimilar entry points > dialog asks what counts and selects with it
   ✓ selectSimilar entry points > Cancel and Escape change neither selection nor choice
   × selectSimilar entry points > remembers a confirmed choice that found nothing or was undone 169ms
   ✓ selectSimilar entry points > remembers the choice for the next visit
   ✓ selectSimilar entry points > Ctrl+Alt+A selects similar and Ctrl+A selects all
   ✓ selectSimilar entry points > help dialog lists the select similar shortcut
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
Error: Unable to fire a "click" event - please provide a DOM element.
      Tests  1 failed | 7 passed (8)
created nodes/behaviors/SIM-10.json
error: asserts need exactly one verification; add further checks in the node file
created nodes/behaviors/SIM-12.json
created nodes/decisions/DEC-SIM-STORE.json
created nodes/decisions/DEC-SIM-OPEN.json
linked
error: no node SIM-11
linked
linked
linked
error: no node SIM-11
linked
linked
formatted nodes/decisions/DEC-SIM-SELECT.json
formatted nodes/decisions/DEC-SIM-KEYS.json
2 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
fmtok
== DOM-SIM-MATCH
constrained	SIM-01	0	Extend the selection to similar elements
implementers	SIM-01	1	Extend the selection to similar elements
== POL-SIM-CONV
constrained	SIM	0	Select similar elements
constrained	SIM-01	0	Extend the selection to similar elements
constrained	SIM-02	0	Search is limited to the edited group or the common frame
constrained	SIM-03	0	A message reports the result
constrained	SIM-04	0	Undo restores the previous selection
constrained	SIM-05	0	Unavailable without a selection, in view mode or while editing points
constrained	SIM-06	0	Offered in the element context menu
constrained	SIM-07	0	Offered in the command palette
constrained	SIM-08	0	Ctrl/Cmd+Alt+A runs select similar
constrained	SIM-09	0	The help dialog lists the shortcut
constrained	SIM-10	0	A dialog asks what counts before selecting
constrained	SIM-12	0	Cancel and Escape change nothing
== SIM-01
dependents	SIM-02	1	Search is limited to the edited group or the common frame
dependents	SIM-03	1	A message reports the result
dependents	SIM-04	1	Undo restores the previous selection
dependents	SIM-05	1	Unavailable without a selection, in view mode or while editing points
dependents	SIM-10	1	A dialog asks what counts before select
... [9145 more characters]
````
</details>

**25. Bash** 
````
cd /work/excalidraw; cat >> /work/handoff/worklog.md <<'EOF'
- **`ursus new` with two verifications** (minor). Passed `--verification` twice, each followed by its `--assert`; it failed with "asserts need exactly one verification". The later `ursus link` calls for that node then failed too. Wanted per-verification asserts on the command line. Created the node with one and added the second in the JSON file.
EOF
pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx -t "found nothing" 2>&1 | grep -B5 -A15 "Unable to fire" | head -50
````
<details><summary>result, 1637 chars</summary>

````
 RUN  v3.0.6 /work/excalidraw

 ❯ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx (8 tests | 1 failed | 7 skipped) 421ms
   × selectSimilar entry points > remembers a confirmed choice that found nothing or was undone 410ms
     → Unable to fire a "click" event - please provide a DOM element.

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > remembers a confirmed choice that found nothing or was undone
Error: Unable to fire a "click" event - please provide a DOM element.
 ❯ createEvent node_modules/.pnpm/@testing-library+dom@10.4.0/node_modules/@testing-library/dom/dist/events.js:27:11
 ❯ Function.createEvent.<computed> [as click] node_modules/.pnpm/@testing-library+dom@10.4.0/node_modules/@testing-library/dom/dist/events.js:106:38
 ❯ Function.fireEvent.<computed> [as click] node_modules/.pnpm/@testing-library+dom@10.4.0/node_modules/@testing-library/dom/dist/events.js:110:68
 ❯ Function.fireEvent.<computed> [as click] node_modules/.pnpm/@testing-library+react@16.2.0_@testing-library+dom@10.4.0_@types+react-dom@19.0.4_@type_5aef3ee8b2555a079c2b9ce844db8ed7/node_modules/@testing-library/react/dist/fire-event.js:15:52
 ❯ openFromContextMenu packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx:79:13
     77| 
     78| const openFromContextMenu = () =>
     79|   fireEvent.click(menuItem(openContextMenu(1, 25))!);
       |             ^
     80| 
     81| const openContextMenu = (clientX: number, clientY: number) => {
 ❯ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx:266:5

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯
````
</details>

**26. Bash** 
````
cd /work/excalidraw; sed -n 250,272p packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
````
<details><summary>result, 889 chars</summary>

````
      expect(h.state.selectSimilarCriteria).toEqual(ALL);
      expect(h.state.toast).toBe(null);
    }
  });

  it("remembers a confirmed choice that found nothing or was undone", () => {
    API.setSelectedElements([setScene()]);
    openFromContextMenu();
    fireEvent.click(getCheckbox("Kind"));
    fireEvent.click(getButton("Select"));
    expect(selectedIds()).toEqual(["lookalike", "other", "ref"]);
    Keyboard.undo();
    expect(h.state.selectSimilarCriteria).toEqual({ ...ALL, kind: false });

    // all similar elements are selected already
    API.setSelectedElements(h.app.scene.getNonDeletedElements());
    openFromContextMenu();
    fireEvent.click(getCheckbox("Stroke color"));
    fireEvent.click(getButton("Select"));
    expect(h.state.toast?.message).toBe("No similar elements");
    expect(h.state.selectSimilarCriteria).toEqual({
      ...ALL,
      kind: false,
````
</details>

**27. Bash** 
````
cd /work/excalidraw; f=packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx; cp $f /tmp/bk.tsx; sed -i 's|    // all similar elements are selected already|    console.info("DBG", h.app.scene.getNonDeletedElements().map((e) => e.id), selectedIds(), document.querySelector(".context-menu") !== null);\n&|' $f; pnpm vitest run $f -t "found nothing" 2>&1 | grep -A6 DBG; cp /tmp/bk.tsx $f
````
<details><summary>result, 332 chars</summary>

````
DBG [] [] [33mfalse[39m

 ❯ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx (8 tests | 1 failed | 7 skipped) 502ms
   × selectSimilar entry points > remembers a confirmed choice that found nothing or was undone 493ms
     → Unable to fire a "click" event - please provide a DOM element.

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
````
</details>

The failure comes from the test itself: undo also removed the elements the test had injected. I'll rebuild the scene after the undo, then finish the graph node that didn't get created.


**28. Bash** 
````
cd /work/excalidraw; f=packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
sed -i 's|    API.setSelectedElements(h.app.scene.getNonDeletedElements());\n|X|; /\/\/ all similar elements are selected already/{n;s|.*|    setScene();\n    API.setSelectedElements(h.app.scene.getNonDeletedElements());|}' $f
pnpm vitest run $f 2>&1 | grep -E "×|Tests |Expected|Received|Error" 
E="pnpm vitest run $f"
ursus new behavior SIM-11 --title "The confirmed choice is remembered" --parent SIM \
 --expectation "When the user presses \"Select\" in the dialog, the ticked criteria are remembered, also after reloading the page." \
 --verification "$E" --assert "test 'remembers the choice for the next visit': the choice is in the browser storage state, not in the server state, survives restoreAppState of a file without it, and is in force in a newly mounted editor" --assert "test 'remembers a confirmed choice that found nothing or was undone': remembered although nothing was found; undo does not revert it"
python3 -I - <<'EOF'
import json,collections
p="specgraph/nodes/behaviors/SIM-11.json"; d=json.load(open(p),object_pairs_hook=collections.OrderedDict)
d["verification"].append({"command":"pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx","asserts":["test 'keeps the choice when the canvas is reset'"]})
open(p,"w").write(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
EOF
ursus link SIM-11 depends_on SIM-10; ursus link DEC-SIM-STORE constrains SIM-11
ursus fmt; ursus pin; ursus check --strict; ursus fmt --check && echo fmtok; ursus context SIM-09 SIM-10 SIM-11 SIM-12 | tail -90; ursus affected SIM; git diff specgraph/graph.json specgraph/nodes/decisions | head -60
````
<details><summary>result, 8385 chars</summary>

````
      Tests  8 passed (8)
created nodes/behaviors/SIM-11.json
linked
linked
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
fmtok
    }
  ]
}

Rules: POL-SIM-CONV [inherited], DEC-SIM-OPEN [inherited]
Depends on: SIM-10, SIM-01 (2 hops)
Within: SIM

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## POL-SIM-CONV [policy]: Repository conventions for the selectSimilar action

{
  "statement": "The actions behind \"Select similar\" (`selectSimilar`, which selects, and `openSelectSimilar`, which opens the dialog) are ordinary editor actions, built like packages/excalidraw/actions/actionSelectAll.ts, and their user-visible texts are translatable.",
  "severity": "hard",
  "verification": [
    "pnpm test:typecheck",
    "pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components"
  ],
  "constraints": [
    "Define both with `register()` in packages/excalidraw/actions/actionSelectSimilar.ts, export them from actions/index.ts, and add their names to the `ActionName` union in actions/types.ts. Label `labels.selectSimilar`, icon `selectAllIcon` (no new icon). `selectSimilar` has trackEvent { category: \"canvas\" }; `openSelectSimilar` has `trackEvent: false`, so that one use is tracked once.",
    "All texts go through `t()` with keys in packages/excalidraw/locales/en.json only; other locale files are not edited. Exact English: labels.selectSimilar = \"Select similar\"; labels.selectSimilarKind = \"Kind\"; labels.selectSimilarStrokeColor = \"Stroke color\"; labels.selectSimilarBackgroundColor = \"Background color\"; labels.fontFamily = \"Font family\"; buttons.select = \"Select\"; buttons.cancel = \"Cancel\"; toast.selectSimilar_one = \"1 element selected\"; toast.selectSimilar_many = \"{{count}} elements selected\"; toast.noSimilarElements = \"No similar elements\". `t()` has no plural support, hence two keys.",
    "Test notes: render <Excalidraw handleKeyboardGlobally />, use API.createElement/API.setElements and API.executeAction (tests/helpers/api.ts). Tests run as non-macOS, so Ctrl/Cmd is ctrlKey."
  ]
}

## DEC-SIM-OPEN [decision]: Opening the dialog and selecting are separate actions

{
  "statement": "`selectSimilar` selects with the remembered choice (shortcut, dialog button, programmatic use). `openSelectSimilar` only sets `appState.openDialog` to { name: \"selectSimilar\" } (context menu, command palette). The dialog is components/SelectSimilarDialog.tsx, rendere
... [5885 more characters]
````
</details>

The graph is clean. Next is the check the implement skill asks for: break each stated property in the source and confirm that a test fails.


**29. Bash** 
````
cd /work/excalidraw; cat >> /work/handoff/worklog.md <<'EOF'
- **`ursus fmt` reformatted nodes I had not edited** (minor). DEC-SIM-KEYS and DEC-SIM-SELECT were not in `ursus fmt` form in the base commit, so the diff has layout-only changes to them. Kept them, since `ursus fmt --check` must pass.
- **Undo in a test removed the injected elements** (minor). `API.setElements` is folded into the next history entry, so `Keyboard.undo()` also dropped the scene. Rebuilt the scene in the test.
EOF
cat > /tmp/mut.py <<'EOF'
import subprocess
P="packages/excalidraw/"
T=[P+"actions/actionSelectSimilar.test.tsx",P+"tests/selectSimilarEntryPoints.test.tsx"]
A=P+"actions/actionSelectSimilar.ts"; D=P+"components/SelectSimilarDialog.tsx"
M=[
 (A,"if (criteria.kind)","if (true)"),
 (A,"if (criteria.strokeColor)","if (true)"),
 (A,"criteria.backgroundColor &&","true &&"),
 (A,"!isTextElement(element) &&\n    !isTextElement(reference)","!(isTextElement(element) &&\n    isTextElement(reference))"),
 (A,"criteria.fontFamily &&","true &&"),
 (A,"isTextElement(element) &&\n    isTextElement(reference)\n  ) {\n    agreements.push(element.font","isTextElement(element)\n  ) {\n    agreements.push(element.font"),
 (A,"agreements.length > 0 && ",""),
 (A,"agreements.every(Boolean)","agreements.some(Boolean)"),
 (A,"trackEvent: false,\n  viewMode: false,\n  predicate: (elements, appState) => isAvailable(elements, appState),\n  perform: (elements, appState) => {\n    if (!isAvailable(elements, appState))","trackEvent: false,\n  viewMode: false,\n  predicate: (elements, appState) => isAvailable(elements, appState),\n  perform: (elements, appState) => {\n    if (false)"),
 (D,"useState(appState.selectSimilarCriteria)","useState({kind:true,strokeColor:true,backgroundColor:true,fontFamily:true})"),
 (D,"!Object.values(criteria).some(Boolean)","false"),
 (D,"setAppState({ selectSimilarCriteria: criteria, openDialog: null }),","setAppState({ openDialog: null }),"),
 (D,"flushSync(() => setAppState({ openDialog: null }));","flushSync(() => setAppState({ openDialog: null, selectSimilarCriteria: criteria }));"),
 (D,"    container?.focus();\n  };\n\n  const confirm","  };\n\n  const confirm"),
 (D,"executeAction(actionSelectSimilar, \"ui\");\n    container?.focus();","executeAction(actionSelectSimilar, \"ui\");"),
 (P+"appState.ts","selectSimilarCriteria: { browser: true, export: false, server: false }","selectSimilarCriteria: { browser: false, export: false, server: false }"),
 (P+"actions/actionCanvas.tsx","        selectSimilarCriteria: appState.selectSimilarCriteria,\n",""),
 (P+"appState.ts","      kind: true,\n","      kind: false,\n"),
]
for f,a,b in M:
    s=open(f).read(); assert a in s,(f,a)
    open(f,"w").write(s.replace(a,b,1))
    try:
        r=subprocess.run(["pnpm","vitest","run",*T],capture_output=True,text=True)
        print("caught" if r.returncode else "SURVIVED", f.split('/')[-1], a[:50].replace("\n"," "), flush=True)
    finally:
        open(f,"w").write(s)
EOF
... [550 more characters]
````
<details><summary>result, 2911 chars</summary>

````
caught actionSelectSimilar.ts if (criteria.kind)
caught actionSelectSimilar.ts if (criteria.strokeColor)
caught actionSelectSimilar.ts criteria.backgroundColor &&
caught actionSelectSimilar.ts !isTextElement(element) &&     !isTextElement(refe
caught actionSelectSimilar.ts criteria.fontFamily &&
SURVIVED actionSelectSimilar.ts isTextElement(element) &&     isTextElement(refere
caught actionSelectSimilar.ts agreements.length > 0 && 
caught actionSelectSimilar.ts agreements.every(Boolean)
caught actionSelectSimilar.ts trackEvent: false,   viewMode: false,   predicate:
caught SelectSimilarDialog.tsx useState(appState.selectSimilarCriteria)
caught SelectSimilarDialog.tsx !Object.values(criteria).some(Boolean)
caught SelectSimilarDialog.tsx setAppState({ selectSimilarCriteria: criteria, ope
caught SelectSimilarDialog.tsx flushSync(() => setAppState({ openDialog: null }))
caught SelectSimilarDialog.tsx     container?.focus();   };    const confirm
caught SelectSimilarDialog.tsx executeAction(actionSelectSimilar, "ui");     cont
caught appState.ts selectSimilarCriteria: { browser: true, export: fa
caught actionCanvas.tsx         selectSimilarCriteria: appState.selectSimi
caught appState.ts       kind: true, 
--- base source, new tests
⎯⎯⎯⎯⎯⎯ Failed Tests 18 ⎯⎯⎯⎯⎯⎯⎯
 Test Files  3 failed (3)
      Tests  18 failed | 13 passed (31)
 M .eslintignore
 M .prettierignore
 M packages/excalidraw/actions/actionCanvas.tsx
 M packages/excalidraw/actions/actionSelectSimilar.test.tsx
 M packages/excalidraw/actions/actionSelectSimilar.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/shortcuts.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/appState.ts
 M packages/excalidraw/components/App.contextMenu.tsx
 M packages/excalidraw/components/CommandPalette/CommandPalette.tsx
 M packages/excalidraw/components/LayerUI.tsx
 M packages/excalidraw/locales/en.json
 M packages/excalidraw/tests/__snapshots__/contextmenu.test.tsx.snap
 M packages/excalidraw/tests/contextmenu.test.tsx
 M packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
 M packages/excalidraw/types.ts
 M specgraph/graph.json
 M specgraph/nodes/behaviors/SIM-01.json
 M specgraph/nodes/behaviors/SIM-05.json
 M specgraph/nodes/behaviors/SIM-06.json
 M specgraph/nodes/behaviors/SIM-07.json
 M specgraph/nodes/behaviors/SIM-08.json
 M specgraph/nodes/decisions/DEC-SIM-KEYS.json
 M specgraph/nodes/decisions/DEC-SIM-SELECT.json
 M specgraph/nodes/domains/DOM-SIM-MATCH.json
 M spe
... [411 more characters]
````
</details>

One mutation survived: no test noticed if font family was compared when only one of the pair is a text. I'm adding that case.


**30. Bash** 
````
cd /work/excalidraw; cat > /tmp/edit5.py <<'EOF'
f="packages/excalidraw/actions/actionSelectSimilar.test.tsx"
s=open(f).read()
a='''    expect(matching("ref", {})).toEqual(["ref"]);'''
assert a in s
s=s.replace(a,'''    // the font family is skipped for a text next to a shape
    expect(
      matching("ref", { strokeColor: true, fontFamily: true }),
    ).toEqual(["diamond", "otherBackground", "redText", "ref"]);
'''+a)
open(f,"w").write(s)
EOF
python3 -I /tmp/edit5.py
sed -i 's|^M=\[|M=[\n (A,"isTextElement(element) \&\&\\n    isTextElement(reference)\\n  ) {\\n    agreements.push(element.font","isTextElement(element)\\n  ) {\\n    agreements.push(element.font"),\n]\n_=[|' /tmp/mut.py; python3 -I /tmp/mut.py
pnpm fix >/tmp/fix.log 2>&1; echo fix $?; pnpm test:typecheck; echo tsc $?; pnpm test:code >/tmp/lint.log 2>&1; echo lint $?; pnpm test:other >/tmp/o.log 2>&1; echo other $?; tail -4 /tmp/o.log
pnpm test:update 2>&1 | tail -40; git status --short | grep -E "snap|specgraph/graph"
````
<details><summary>result, 3276 chars</summary>

````
caught actionSelectSimilar.ts isTextElement(element) &&     isTextElement(refere
fix 0
$ tsc
packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx(266,29): error TS2345: Argument of type 'readonly Ordered<NonDeletedExcalidrawElement>[]' is not assignable to parameter of type 'NonDeletedExcalidrawElement[]'.
  The type 'readonly Ordered<NonDeletedExcalidrawElement>[]' is 'readonly' and cannot be assigned to the mutable type 'NonDeletedExcalidrawElement[]'.
[ELIFECYCLE] Command failed with exit code 2.
tsc 2
lint 0
other 0
$ pnpm prettier --list-different
$ prettier "**/*.{css,scss,json,md,html,yml}" --ignore-path=.eslintignore --list-different
 ✓ packages/excalidraw/components/dropdownMenu/DropdownMenu.test.tsx (3 tests) 1818ms
   ✓ Test <DropdownMenu/> > closes on Escape 441ms
   ✓ Test <DropdownMenu/> > closes main menu on outside pointer and touch events after reopening 831ms
   ✓ Test <DropdownMenu/> > closes more tools on outside pointer and touch events after reopening 545ms
 ✓ packages/excalidraw/components/TextField.test.tsx (1 test) 145ms
 ✓ packages/common/tests/queue.test.ts (2 tests) 108ms
 ✓ packages/excalidraw/hooks/useToolbarFolding.test.ts (5 tests) 3ms
 ✓ packages/excalidraw/components/Toast.test.tsx (2 tests) 291ms
 ✓ packages/excalidraw/components/positionElementBesideCursor.test.ts (4 tests) 5ms
 ✓ packages/excalidraw/tests/collaboratorPointers.test.tsx (2 tests) 486ms
 ✓ packages/excalidraw/tests/colorTopPicks.test.ts (2 tests) 5ms
 ✓ packages/element/tests/selection.test.ts (2 tests) 2ms
 ✓ packages/common/tests/url.test.tsx (1 test) 3ms
 ✓ packages/excalidraw/tests/element/newElement.test.ts (15 tests) 47ms
 ✓ packages/math/tests/segment.test.ts (5 tests) 8ms
 ✓ packages/excalidraw/tests/clients.test.ts (8 tests) 13ms
 ✓ packages/excalidraw/tests/App.test.tsx (1 test) 397ms
   ✓ Test <App/> > should show error modal when using brave and measureText API is not working 397ms
 ✓ packages/excalidraw/hooks/useSyncExternalStore.test.tsx (1 test) 14ms
 ✓ packages/math/tests/line.test.ts (3 tests) 7ms
 ✓ excalidraw-app/tests/MobileMenu.test.tsx (2 tests) 862ms
   ✓ Test MobileMenu > should set editor interface correctly 377ms
   ✓ Test MobileMenu > should initialize with welcome screen and hide once user interacts 482ms
 ✓ packages/math/tests/point.test.ts (1 test) 4ms
 ✓ excalidraw-app/tests/appRoutes.test.ts (1 test) 3ms
 ✓ packages/excalidraw/tests/shortcuts.test.tsx (1 test) 406ms
   ✓ shortcuts > Clear canvas shortcut should displa
... [776 more characters]
````
</details>

The full suite passes (3342 tests). One type error remains in my new test, and I need to confirm the updated snapshots contain only the new setting.


**31. Bash** 
````
cd /work/excalidraw; sed -i 's|API.setSelectedElements(h.app.scene.getNonDeletedElements());|API.setSelectedElements([...h.app.scene.getNonDeletedElements()]);|' packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
git diff packages/excalidraw/tests/__snapshots__/history.test.tsx.snap packages/excalidraw/tests/__snapshots__/regressionTests.test.tsx.snap | grep '^[-+]' | grep -v '^[-+][-+]' | sed 's/^\([-+]\) */\1/' | sort | uniq -c
pnpm test:typecheck; echo tsc $?; pnpm test:code >/tmp/lint.log 2>&1; echo lint $?; pnpm test:other >/dev/null 2>&1; echo other $?
pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx packages/excalidraw/tests/contextmenu.test.tsx 2>&1 | grep -E "Tests |Test Files"
ursus check --strict; ursus fmt --check && echo fmtok; git diff --stat | tail -3
````
<details><summary>result, 456 chars</summary>

````
    101 +"backgroundColor": true,
    101 +"fontFamily": true,
    101 +"kind": true,
    101 +"selectSimilarCriteria": {
    101 +"strokeColor": true,
    101 +},
$ tsc
tsc 0
lint 0
other 0
 Test Files  3 passed (3)
      Tests  31 passed (31)
ok: 0 error(s), 0 warning(s)
fmtok
 specgraph/nodes/features/SIM.json                  |  17 +-
 specgraph/nodes/policies/POL-SIM-CONV.json         |  15 +-
 30 files changed, 1142 insertions(+), 75 deletions(-)
````
</details>

**32. Bash** 
````
cd /work/excalidraw; git add -A; git commit -q -F - <<'EOF'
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
EOF
git status --short; ursus sync --code packages excalidraw-app; ursus check --strict; git log --oneline | head -2; cat /work/handoff/worklog.md
````
<details><summary>result, 2104 chars</summary>

````
error: git rev-list --no-merges --reverse excalidraw-app: usage: git rev-list [<options>] <commit>... [--] [<path>...]

  limiting output:
    --max-count=<n>
    --max-age=<epoch>
    --min-age=<epoch>
    --sparse
    --no-merges
    --min-parents=<n>
    --no-min-parents
    --max-parents=<n>
    --no-max-parents
    --remove-empty
    --all
    --branches
    --tags
    --remotes
    --stdin
    --exclude-hidden=[fetch|receive|uploadpack]
    --quiet
  ordering output:
    --topo-order
    --date-order
    --reverse
  formatting output:
    --parents
    --children
    --objects | --objects-edge
    --disk-usage[=human]
    --unpacked
    --header | --pretty
    --[no-]object-names
    --abbrev=<n> | --no-abbrev
    --abbrev-commit
    --left-right
    --count
  special purpose:
    --bisect
    --bisect-vars
    --bisect-all
ok: 0 error(s), 0 warning(s)
38b9156 feat(editor): choose what "Select similar" compares
5835bb2 Initial commit
# Work log

- **`pnpm fix` rewrote the spec graph** (minor). Ran `pnpm fix`; prettier reformatted `specgraph/nodes/behaviors/*.json`, which conflicts with `ursus fmt`. docs/cli.md#fmt mentions this, but the repo had no ignore entry. `fix:other` uses `--ignore-path=.eslintignore`, so `.prettierignore` alone is not enough. Restored the files and added `specgraph/` to both.
- **`ursus new` with two verifications** (minor). Passed `--verification` twice, each followed by its `--assert`; it failed with "asserts need exactly one verification". The later `ursus link` calls for that node then failed too. Wanted per-verification asserts on the command line. Created the node with one and added the second in the JSON file.
- **`ursus fmt` reformatted nodes I had not edited** (minor). DEC-SIM-KEYS and DEC-SIM-SELECT were not in `ursus fmt` form in the base commit, so the diff has layout-only changes to them. Kept them, since `ursus fmt --check` must pass.
- **Undo in a test removed the injected elements** (minor). `API.setElements` is folded into the next history entry, so `Keyboard.undo()` also dropped the scene. Rebuilt the scene in the test.
````
</details>

**33. Bash** 
````
cd /work/excalidraw; ursus sync --code packages --code excalidraw-app; echo $?; ursus sync --help 2>&1 | head -20
````
<details><summary>result, 752 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
0
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
````
</details>

**34. Bash** 
````
echo '- **`ursus sync --code PATH...`** (minor). The skill and docs write it as taking several paths, but `--code packages excalidraw-app` passed `excalidraw-app` on as the git range and failed with a `git rev-list` usage error. Used `--code` once per path.' >> /work/handoff/worklog.md
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

"Select similar" in the context menu and command palette now opens the dialog with your four checkboxes. Ctrl/Cmd+Alt+A selects straight away with the remembered choice. It's all in one commit (`38b9156`), with the spec graph updated to match.

**Behaviour that may not be obvious**
- With Kind unticked, things of different kinds can match, for example a text and a rectangle with the same stroke color.
- Background color is ignored whenever either element is a text. Font family is ignored unless both are texts.

**What I decided for you** (also listed in the commit message, so you can overrule any of them)
- The choice is stored in the browser only. It isn't saved into drawing files or sent to the server.
- "Reset the canvas" keeps the choice.
- Pressing "Select" remembers the choice even if nothing similar is found, and undo doesn't revert it.
- The menu entry still shows Ctrl/Cmd+Alt+A, although the shortcut skips the dialog.
- Enter doesn't press "Select". Clicking outside the dialog cancels it.
- I added `specgraph/` to `.eslintignore` and `.prettierignore`, because `pnpm fix` was reformatting the graph files.

**Checks**
- **Full test suite:** 3342 passed, 47 skipped, 1 todo. It updated 101 snapshots, and the history and regression ones only gain the new setting. The context menu snapshots also reflect the new menu action.
- **After the full run:** I fixed a type error in one of my tests and re-ran the three related test files (31 passed).
- **Type check, lint and format check:** all pass.
- **Spec graph:** `ursus check --strict`, `ursus fmt --check` and `ursus sync` pass.
- **Tests catch breakage:** the new tests fail against the old source. I also broke the new logic on purpose, one piece at a time. One break went unnoticed at first, so I added a test that catches it.
- **Real browser (Chromium):** Escape changed nothing, the choice survived a reload, and "Select" was disabled with nothing ticked.

The work log with the tool and repository snags is in `/work/handoff/worklog.md`.
