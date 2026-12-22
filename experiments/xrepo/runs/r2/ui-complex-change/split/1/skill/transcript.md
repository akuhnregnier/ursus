# 1 / skill


**1. Bash** 
````
cat .claude/skills/ursus-coherence/SKILL.md; ls /opt/ursus/docs specgraph; git log --oneline 65cf215..HEAD; git status --short; git diff --stat 65cf215..HEAD; mkdir -p /work/handoff
````
<details><summary>result, 6306 chars</summary>

````
---
name: ursus-coherence
description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
---

# Is the change coherent with the spec?

Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Report only: commit nothing. Change code for a check in a temporary copy or restore it at once.

1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, ids in commit messages and changed tests, and nodes whose `verification` runs a changed test. The rules and contracts that `context` shows for them are in scope too when the change carries them out. With no node at all, say so: a behaviour change with no node is a finding.
2. **Context.** `ursus context ID...` with all touched nodes; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding. For a node the change removes or renames, run `affected` in a checkout of the base, and search the graph and the repository for the old id.
3. **Judge**, per touched node and for the diff as a whole:
    - `contradicts-node`: the code does not do what a node says. Fix the code.
    - `stale-node`: the code is right and the node no longer says so, or two nodes contradict each other. Fix the graph.
    - `unrecorded-decision`: a choice others can notice stands only in the commit message or the code.
    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
    - `code-beyond-spec`: the code does more than the nodes allow.
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (docs `minimalism.md#2-executable-verification`). Judge each touched node's verification by reading what it runs against the code (every entry of `asserts` needs a test that covers it) and, for a node the code change claims to implement, by the before/after check: with the source files reverted to the base of the range and the new tests kept, the verification must fail (an import error for code that did not exist shows nothing); and by a mutation check for each property the node states (whole words, ordering, a 
... [3806 more characters]
````
</details>

**2. Bash** 
````
git diff 65cf215..HEAD -- specgraph; git log 65cf215..HEAD --format='%H%n%B'
````
<details><summary>result, 2171 chars</summary>

````
<persisted-output>
Output too large (44.1KB). Full output saved to: /root/.claude/projects/-work-excalidraw/6df80fad-3206-4d5a-b9c5-3d292fc41053/tool-results/b87hujo2h.txt

Preview (start and end):
diff --git a/specgraph/graph.json b/specgraph/graph.json
index 32b009d..a1161c9 100644
--- a/specgraph/graph.json
+++ b/specgraph/graph.json
@@ -70,6 +70,46 @@
       "id": "SIM-09",
       "path": "nodes/behaviors/SIM-09.json",
       "expectedType": "behavior"
+    },
+    {
+      "id": "DEC-SIM-ACTIONS",
+      "path": "nodes/decisions/DEC-SIM-ACTIONS.json",
+      "expectedType": "decision"
+    },
+    {
+      "id": "DATA-SIM-CHOICE",
[… 42.2KB omitted …]
+    "Test notes: render <Excalidraw handleKeyboardGlobally />, use API.createElement/API.setElements and API.executeAction (tests/helpers/api.ts). Tests run as non-macOS, so Ctrl/Cmd is ctrlKey. Call `localStorage.clear()` before each test so no remembered choice leaks between tests. Existing tests that execute actionSelectSimilar and expect a selection now execute actionApplySelectSimilar."
   ],
   "links": {
-    "constrains": ["SIM"]
+    "constrains": [
+      "SIM"
+    ]
   }
 }
bdf22ad6e8d033e4251d2288946086b14111709b
feat: let the user choose what counts in "Select similar"

"Select similar" now opens a dialog with the criteria kind, stroke color,
background color and font family, remembered in localStorage.
Ctrl/Cmd+Alt+A runs the new applySelectSimilar action with the remembered
choice.

API.executeAction in the test helpers now passes an optional value.

Open decisions:
- context menu snapshot drops selectSimilar's `keyTest` lines, against "no snapshot changes to the menu items" (alternative: keep a keyTest that never matches) (SIM-06)

e61229f7a9286dd8edef98e29e5ba04a5d171162
spec: select similar lets the user choose what counts

Spec only; the code does not satisfy these nodes yet.

Open decisions: DOM-SIM-MATCH, DEC-SIM-ACTIONS, DATA-SIM-CHOICE,
SIM-01, SIM-05, SIM-06, SIM-07, SIM-08, SIM-10, SIM-11, SIM-12, SIM-13,
SIM-14, SIM-15
</persisted-output>
````
</details>

**3. Bash** 
````
git diff 65cf215..HEAD -- packages ':!*.test.tsx'; cat /opt/ursus/docs/minimalism.md /opt/ursus/docs/cli.md
````
<details><summary>result, 2195 chars</summary>

````
<persisted-output>
Output too large (32.1KB). Full output saved to: /root/.claude/projects/-work-excalidraw/6df80fad-3206-4d5a-b9c5-3d292fc41053/tool-results/bqcy8wh80.txt

Preview (start and end):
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
[… 30.2KB omitted …]
Orphans are not a lint finding: [`check`](#check) reports them as errors.

After the findings, `lint` prints the weakly connected components (edge direction ignored; dangling links connect nothing):

```text
components: 3 (largest 180 node(s))
island (2 node(s)): ZED ZED-01
island (1 node(s)): LONE
```

`components: N (largest M node(s))` gives the count and the size of the largest component. Every other component is listed as an `island`, biggest first, with its node ids in graph order. Informational only: a graph with several components is not an error, but islands are worth a look.

## Decisions

!!! info "Schema ids"
    ursus uses its own ids, `https://ursus.invalid/schemas/{graph,node,graph-index,manifest-lock}.schema.json`, which are never fetched. `$schema` is optional; when present it must be exactly the id of the document's kind, any other value is a schema error.

!!! info "Golden data"
    The golden data was recorded against upstream specgraph, with paths made relative. The suite covers check cases (70 after the U5 rules),  in both modes, 20 query graphs, and 410 schema verdicts.

!!! info "Constraint semantics"
    Constraint and propagation rules use the fixed specgraph defaults: `contains`, `constrains`, `depends_on`, `supersedes`, layer type `layer`, grouping types `feature` and `layer`, and decision type `decision`. There is no mapping layer.

Not in this release: `--json` for `check` and `lint`, a configurable mapping, and MCP support.
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-excalidraw/6df80fad-3206-4d5a-b9c5-3d292fc41053/tool-results/b87hujo2h.txt"
}
````
<details><summary>result, 47936 chars</summary>

````
1	diff --git a/specgraph/graph.json b/specgraph/graph.json
2	index 32b009d..a1161c9 100644
3	--- a/specgraph/graph.json
4	+++ b/specgraph/graph.json
5	@@ -70,6 +70,46 @@
6	       "id": "SIM-09",
7	       "path": "nodes/behaviors/SIM-09.json",
8	       "expectedType": "behavior"
9	+    },
10	+    {
11	+      "id": "DEC-SIM-ACTIONS",
12	+      "path": "nodes/decisions/DEC-SIM-ACTIONS.json",
13	+      "expectedType": "decision"
14	+    },
15	+    {
16	+      "id": "DATA-SIM-CHOICE",
17	+      "path": "nodes/data_models/DATA-SIM-CHOICE.json",
18	+      "expectedType": "data_model"
19	+    },
20	+    {
21	+      "id": "SIM-10",
22	+      "path": "nodes/behaviors/SIM-10.json",
23	+      "expectedType": "behavior"
24	+    },
25	+    {
26	+      "id": "SIM-11",
27	+      "path": "nodes/behaviors/SIM-11.json",
28	+      "expectedType": "behavior"
29	+    },
30	+    {
31	+      "id": "SIM-12",
32	+      "path": "nodes/behaviors/SIM-12.json",
33	+      "expectedType": "behavior"
34	+    },
35	+    {
36	+      "id": "SIM-13",
37	+      "path": "nodes/behaviors/SIM-13.json",
38	+      "expectedType": "behavior"
39	+    },
40	+    {
41	+      "id": "SIM-14",
42	+      "path": "nodes/behaviors/SIM-14.json",
43	+      "expectedType": "behavior"
44	+    },
45	+    {
46	+      "id": "SIM-15",
47	+      "path": "nodes/behaviors/SIM-15.json",
48	+      "expectedType": "behavior"
49	     }
50	   ]
51	 }
52	diff --git a/specgraph/nodes/behaviors/SIM-01.json b/specgraph/nodes/behaviors/SIM-01.json
53	index 92d3cff..e157d3f 100644
54	--- a/specgraph/nodes/behaviors/SIM-01.json
55	+++ b/specgraph/nodes/behaviors/SIM-01.json
56	@@ -3,7 +3,7 @@
57	   "id": "SIM-01",
58	   "type": "behavior",
59	   "title": "Extend the selection to similar elements",
60	-  "expectation": "When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.",
61	+  "expectation": "When `applySelectSimilar` runs with a selection, every element similar to a selected one under the criteria used (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.",
62	   "verification": [
63	     {
64	       "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
65	diff --git a/specgraph/nodes/behaviors/SIM-02.json b/specgraph/nodes/behaviors/SIM-02.json
66	index cd0a910..b90ef7e 100644
67	--- a/specgraph/nodes/behaviors/SIM-02.json
68	+++ b/specgraph/nodes/behaviors/SIM-02.j
... [45436 more characters]
````
</details>

**5. Bash** 
````
git diff 65cf215..HEAD -- packages/excalidraw/actions packages/excalidraw/components packages/excalidraw/types.ts packages/excalidraw/locales packages/excalidraw/tests/helpers packages/excalidraw/tests/__snapshots__
````
<details><summary>result, 23594 chars</summary>

````
diff --git a/packages/excalidraw/actions/actionSelectSimilar.test.tsx b/packages/excalidraw/actions/actionSelectSimilar.test.tsx
index 09e5ee9..0175fdf 100644
--- a/packages/excalidraw/actions/actionSelectSimilar.test.tsx
+++ b/packages/excalidraw/actions/actionSelectSimilar.test.tsx
@@ -10,9 +10,15 @@ import type {
 import { Excalidraw } from "../index";
 import { API } from "../tests/helpers/api";
 import { Keyboard, Pointer } from "../tests/helpers/ui";
-import { act, render } from "../tests/test-utils";
+import { act, fireEvent, render } from "../tests/test-utils";
 
-import { actionSelectSimilar } from "./actionSelectSimilar";
+import {
+  actionApplySelectSimilar,
+  actionSelectSimilar,
+  getSimilarityCriteria,
+} from "./actionSelectSimilar";
+
+import type { SimilarityCriteria } from "./actionSelectSimilar";
 
 const { h } = window;
 const mouse = new Pointer("mouse");
@@ -43,7 +49,17 @@ const select = (...ids: string[]) =>
     h.app.scene.getNonDeletedElements().filter((el) => ids.includes(el.id)),
   );
 
-const run = () => API.executeAction(actionSelectSimilar);
+const run = (criteria: SimilarityCriteria | null = null) =>
+  API.executeAction(actionApplySelectSimilar, criteria);
+
+const only = (...names: (keyof SimilarityCriteria)[]) => ({
+  kind: names.includes("kind"),
+  strokeColor: names.includes("strokeColor"),
+  backgroundColor: names.includes("backgroundColor"),
+  fontFamily: names.includes("fontFamily"),
+});
+
+const ALL = only("kind", "strokeColor", "backgroundColor", "fontFamily");
 
 const selectedIds = () =>
   Object.keys(h.state.selectedElementIds)
@@ -52,6 +68,7 @@ const selectedIds = () =>
 
 describe("actionSelectSimilar", () => {
   beforeEach(async () => {
+    localStorage.clear();
     await render(<Excalidraw handleKeyboardGlobally />);
   });
 
@@ -134,6 +151,38 @@ describe("actionSelectSimilar", () => {
     expect(h.state.selectedGroupIds).toEqual({ group: true });
   });
 
+  it("never picks locked elements, labels or frames", () => {
+    API.setElements([
+      rect("ref"),
+      // none of these may bring its group along
+      rect("locked", { groupIds: ["g1"], locked: true }),
+      rect("lockedMember", { groupIds: ["g1"], strokeColor: "#0000ff" }),
+      text("label", {
+        groupIds: ["g2"],
+        containerId: "container",
+        strokeColor: "#ff0000",
+      }),
+      rect("container", {
+        groupIds: ["g2"],
+        strokeColor: "#0000ff",
+        boundElements: [{ type: "text", i
... [21094 more characters]
````
</details>

**6. Bash** 
````
cat /opt/ursus/docs/minimalism.md; grep -n -A12 '^### `\?\(context\|affected\|check\|sync\|lint\)' /opt/ursus/docs/cli.md
````
<details><summary>result, 9554 chars</summary>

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
... [7054 more characters]
````
</details>

**7. Bash** 
````
ursus context SIM-01 SIM-02 SIM-03 SIM-04 SIM-05 SIM-06 SIM-07 SIM-08 SIM-10 SIM-11 SIM-12 SIM-13 SIM-14 SIM-15 DOM-SIM-MATCH DATA-SIM-CHOICE DEC-SIM-ACTIONS DEC-SIM-KEYS DEC-SIM-SELECT POL-SIM-CONV SIM > /tmp/ctx.txt; wc -c /tmp/ctx.txt; ursus check --strict; ursus lint; ursus sync 65cf215..HEAD --code packages; for i in SIM DOM-SIM-MATCH DEC-SIM-ACTIONS DATA-SIM-CHOICE DEC-SIM-KEYS DEC-SIM-SELECT POL-SIM-CONV SIM-{01,02,03,04,05,06,07,08,10,11,12,13,14,15}; do echo "== $i"; ursus affected $i | cut -f1,2 | tr '\n' ' '; echo; done; ls specgraph/nodes/*; cat specgraph/nodes/behaviors/SIM-09.json
````
<details><summary>result, 3182 chars</summary>

````
33416 /tmp/ctx.txt
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 22 node(s))
ok: 0 of 2 change(s) break the spec/code rule
== SIM

== DOM-SIM-MATCH
constrained	SIM-01 implementers	SIM-01 
== DEC-SIM-ACTIONS
constrained	SIM-01 constrained	SIM-05 constrained	SIM-08 constrained	SIM-10 constrained	SIM-11 
== DATA-SIM-CHOICE
constrained	SIM-08 constrained	SIM-10 constrained	SIM-11 constrained	SIM-12 constrained	SIM-14 
== DEC-SIM-KEYS
constrained	SIM-08 
== DEC-SIM-SELECT
constrained	SIM-01 constrained	SIM-02 constrained	SIM-03 
== POL-SIM-CONV
constrained	SIM constrained	SIM-01 constrained	SIM-02 constrained	SIM-03 constrained	SIM-04 constrained	SIM-05 constrained	SIM-06 constrained	SIM-07 constrained	SIM-08 constrained	SIM-09 constrained	SIM-10 constrained	SIM-11 constrained	SIM-12 constrained	SIM-13 constrained	SIM-14 constrained	SIM-15 
== SIM-01
dependents	SIM-02 dependents	SIM-03 dependents	SIM-04 dependents	SIM-05 dependents	SIM-08 dependents	SIM-10 dependents	SIM-11 dependents	SIM-06 dependents	SIM-07 dependents	SIM-09 dependents	SIM-12 dependents	SIM-13 dependents	SIM-14 dependents	SIM-15 
== SIM-02

== SIM-03
dependents	SIM-11 dependents	SIM-14 
== SIM-04
dependents	SIM-11 dependents	SIM-14 
== SIM-05
dependents	SIM-08 dependents	SIM-10 dependents	SIM-06 dependents	SIM-07 dependents	SIM-09 dependents	SIM-11 dependents	SIM-12 dependents	SIM-13 dependents	SIM-14 dependents	SIM-15 
== SIM-06

== SIM-07

== SIM-08
dependents	SIM-09 dependents	SIM-14 
== SIM-10
dependents	SIM-06 dependents	SIM-07 dependents	SIM-11 dependents	SIM-12 dependents	SIM-13 dependents	SIM-15 dependents	SIM-14 
== SIM-11
dependents	SIM-14 
== SIM-12

== SIM-13

== SIM-14

== SIM-15

specgraph/nodes/behaviors:
SIM-01.json
SIM-02.json
SIM-03.json
SIM-04.json
SIM-05.json
SIM-06.json
SIM-07.json
SIM-08.json
SIM-09.json
SIM-10.json
SIM-11.json
SIM-12.json
SIM-13.json
SIM-14.json
SIM-15.json

specgraph/nodes/data_models:
DATA-SIM-CHOICE.json

specgraph/nodes/decisions:
DEC-SIM-ACTIONS.json
DEC-SIM-KEYS.json
DEC-SIM-SELECT.json

specgraph/nodes/domains:
DOM-SIM-MATCH.json

specgraph/nodes/features:
SIM.json

specgraph/nodes/policies:
POL-SIM-CONV.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SIM-09",
  "type": "behavior",
  "title": "The help dialog lists the shortcut",
  "expectation": "When the user opens the help dialog, it lists \"Select similar\" with Ctrl/Cmd+Alt+A.",
  "verification": [
    {
      "command": "pnpm vitest run pack
... [682 more characters]
````
</details>

**8. Bash** 
````
cat packages/excalidraw/tests/selectSimilarDialog.test.tsx packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
````
<details><summary>result, 16739 chars</summary>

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

... [14239 more characters]
````
</details>

**9. Bash** 
````
cat packages/excalidraw/actions/actionSelectSimilar.ts packages/excalidraw/data/EditorLocalStorage.ts packages/excalidraw/components/{Dialog,Modal,CheckboxItem,DialogActionButton}.tsx; grep -n "areColorsEqual" -A30 packages/common/src/colors.ts
````
<details><summary>result, 16629 chars</summary>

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

import {
  areColorsEqual,
  CODES,
  EDITOR_LS_KEYS,
  KEYS,
} from "@excalidraw/common";

import { CaptureUpdateAction } from "@excalidraw/history";

import type { ExcalidrawElement } from "@excalidraw/element/types";

import { getSelectionStateForElements } from "../components/App.selection";
import { selectAllIcon } from "../components/icons";
import { EditorLocalStorage } from "../data/EditorLocalStorage";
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

export type SimilarityCriteria = {
  kind: boolean;
  strokeColor: boolean;
  backgroundColor: boolean;
  fontFamily: boolean;
};

/** the remembered choice, or all four criteria if there is no usable one */
export const getSimilarityCriteria = (): SimilarityCriteria => {
  const stored = EditorLocalStorage.get<SimilarityCriteria>(
    EDITOR_LS_KEYS.SELECT_SIMILAR,
  );
  const { kind, strokeColor, backgroundColor, fontFamily } = stored ?? {};
  const values = [kind, strokeColor, backgroundColor, fontFamily];

  if (
    values.every((value) => typeof value === "boolean") &&
    values.some(Boolean)
  ) {
    return {
      kind: kind!,
      strokeColor: strokeColor!,
      backgroundColor: backgroundColor!,
      fontFamily: fontFamily!,
    };
  }

  return {
    kind: true,
    strokeColor: true,
    backgroundColor: true,
    fontFamily: true,
  };
};

const isSimilar = (
  element: ExcalidrawElement,
  reference: ExcalidrawElement,
  criteria: SimilarityCriteria,
) => {
  // the ticked criteria which apply to this pair: does the pair agree in each?
  const agreements: boolean[] = [];

  if (criteria.kind) {
    agreements.push(element.type === reference.type);
  }
  if (criteria.strokeColor) {
    agreements.push(areColorsEqual(element.strokeColor, reference.strokeColor));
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
    criteri
... [14129 more characters]
````
</details>

**10. Bash** 
````
cat packages/excalidraw/actions/actionSelectSimilar.test.tsx
````
<details><summary>result, 15369 chars</summary>

````
import React from "react";

import { LinearElementEditor } from "@excalidraw/element";

import type {
  ExcalidrawLinearElement,
  NonDeleted,
} from "@excalidraw/element/types";

import { Excalidraw } from "../index";
import { API } from "../tests/helpers/api";
import { Keyboard, Pointer } from "../tests/helpers/ui";
import { act, fireEvent, render } from "../tests/test-utils";

import {
  actionApplySelectSimilar,
  actionSelectSimilar,
  getSimilarityCriteria,
} from "./actionSelectSimilar";

import type { SimilarityCriteria } from "./actionSelectSimilar";

const { h } = window;
const mouse = new Pointer("mouse");

type Options = Parameters<typeof API.createElement>[0];

const rect = (id: string, opts: Partial<Options> = {}) =>
  API.createElement({
    type: "rectangle",
    strokeColor: "#ff0000",
    backgroundColor: "transparent",
    ...opts,
    id,
  });

const text = (id: string, opts: Partial<Options> = {}) =>
  API.createElement({
    type: "text",
    text: id,
    strokeColor: "#000000",
    fontFamily: 5,
    ...opts,
    id,
  });

const select = (...ids: string[]) =>
  API.setSelectedElements(
    h.app.scene.getNonDeletedElements().filter((el) => ids.includes(el.id)),
  );

const run = (criteria: SimilarityCriteria | null = null) =>
  API.executeAction(actionApplySelectSimilar, criteria);

const only = (...names: (keyof SimilarityCriteria)[]) => ({
  kind: names.includes("kind"),
  strokeColor: names.includes("strokeColor"),
  backgroundColor: names.includes("backgroundColor"),
  fontFamily: names.includes("fontFamily"),
});

const ALL = only("kind", "strokeColor", "backgroundColor", "fontFamily");

const selectedIds = () =>
  Object.keys(h.state.selectedElementIds)
    .filter((id) => h.state.selectedElementIds[id])
    .sort();

describe("actionSelectSimilar", () => {
  beforeEach(async () => {
    localStorage.clear();
    await render(<Excalidraw handleKeyboardGlobally />);
  });

  it("matches by type, colours and font family", () => {
    API.setElements([
      rect("ref"),
      rect("same"),
      rect("sameColours", {
        strokeColor: "#F00",
        backgroundColor: "#ff000000",
      }),
      API.createElement({
        type: "diamond",
        id: "diamond",
        strokeColor: "#ff0000",
        backgroundColor: "transparent",
      }),
      rect("otherStroke", { strokeColor: "#0000ff" }),
      rect("otherBackground", { backgroundColor: "#00ff00" }),
      rect("deleted", { isDeleted: true }),
      rect("locked", {
... [12869 more characters]
````
</details>

**11. Bash** 
````
rm /tmp/ctx.txt; T="packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilarDialog.test.tsx packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx packages/excalidraw/tests/contextmenu.test.tsx"; CI=true pnpm vitest run $T 2>&1 | tail -15; pnpm test:typecheck 2>&1 | tail -5; pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components | tail; git status --short
grep -rnE "addEventListener\(\s*(EVENT\.KEYDOWN|\"keydown\")|EVENT\.KEYDOWN|useCapture|capture: true" packages/excalidraw --include=*.ts* excalidraw-app | grep -v test | grep -iE "keydown|KEYDOWN"; grep -n "selectSimilar\" &&" -B30 packages/excalidraw/components/LayerUI.tsx | head -60; grep -n "openDialog" packages/excalidraw/appState.ts
````
<details><summary>result, 5693 chars</summary>

````
 [32m✓[39m packages/excalidraw/tests/selectSimilarDialog.test.tsx [2m([22m[2m8 tests[22m[2m)[22m[33m 4174[2mms[22m[39m
   [33m[2m✓[22m[39m SelectSimilarDialog[2m > [22mshows the heading, the checkboxes and the buttons [33m608[2mms[22m[39m
   [33m[2m✓[22m[39m SelectSimilarDialog[2m > [22mSelect applies and remembers the ticked criteria [33m878[2mms[22m[39m
   [33m[2m✓[22m[39m SelectSimilarDialog[2m > [22mSelect still selects when the choice cannot be stored [33m314[2mms[22m[39m
   [33m[2m✓[22m[39m SelectSimilarDialog[2m > [22mCancel and Escape change nothing [33m1330[2mms[22m[39m
   [33m[2m✓[22m[39m SelectSimilarDialog[2m > [22mthe choice survives a reload [33m465[2mms[22m[39m
 [32m✓[39m packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx [2m([22m[2m4 tests[22m[2m)[22m[33m 1004[2mms[22m[39m
   [33m[2m✓[22m[39m selectSimilar entry points[2m > [22mcontext menu offers select similar [33m410[2mms[22m[39m
   [33m[2m✓[22m[39m selectSimilar entry points[2m > [22mcommand palette offers select similar [33m370[2mms[22m[39m

[2m Test Files [22m [1m[32m4 passed[39m[22m[90m (4)[39m
[2m      Tests [22m [1m[32m37 passed[39m[22m[90m (37)[39m
[2m   Start at [22m 20:44:48
[2m   Duration [22m 15.25s[2m (transform 6.36s, setup 1.67s, collect 24.77s, tests 12.38s, environment 1.60s, prepare 335ms)[22m

$ tsc
packages/excalidraw/components/Popover.tsx:83:    container.addEventListener("keydown", handleKeyDown);
packages/excalidraw/components/TopPicksDnD/topPicksDnD.tsx:694:      ownerWindow.addEventListener("keydown", onKeyDown, true);
packages/excalidraw/components/ElementLinkDialog.tsx:107:    window.addEventListener("keydown", handleKeyDown);
packages/excalidraw/components/SearchMenu.tsx:333:    return addEventListener(app.ownerWindow, EVENT.KEYDOWN, eventHandler, {
packages/excalidraw/components/CommandPalette/CommandPalette.tsx:199:      window.addEventListener(EVENT.KEYDOWN, commandPaletteShortcut, {
packages/excalidraw/components/CommandPalette/CommandPalette.tsx:203:        window.removeEventListener(EVENT.KEYDOWN, commandPaletteShortcut, {
packages/excalidraw/components/CommandPalette/CommandPalette.tsx:860:    window.addEventListener(EVENT.KEYDOWN, handleKeyDown, {
packages/excalidraw/components/CommandPalette/CommandPalette.tsx:864:      window.removeEventListener(EVENT.KEYDOWN, handleKeyDown, {
packages/excalidraw/components/App.tsx:4090:       
... [3193 more characters]
````
</details>

Tests and typecheck pass. I'm now checking whether any key handlers get past the dialog, then breaking the code on purpose to see whether the tests catch it.


**12. Bash** 
````
sed -n 180,215p packages/excalidraw/components/CommandPalette/CommandPalette.tsx; for l in 4085 4160 4178 8060 9835; do echo "== $l"; sed -n "${l},$((l+15))p" packages/excalidraw/components/App.tsx; done
cat > zz_probe.test.tsx <<'EOF'
import React from "react";
import { actionSelectSimilar } from "./packages/excalidraw/actions/actionSelectSimilar";
import { CommandPalette, Excalidraw } from "./packages/excalidraw/index";
import { API } from "./packages/excalidraw/tests/helpers/api";
import { fireEvent, render, waitFor, act } from "./packages/excalidraw/tests/test-utils";
const { h } = window;
it("probe", async () => {
  await render(<Excalidraw handleKeyboardGlobally><CommandPalette /></Excalidraw>);
  const r = API.createElement({ type: "rectangle", id: "r" });
  API.setElements([r]);
  API.setSelectedElements([r]);
  for (const init of [{ key: "/", code: "Slash", ctrlKey: true }, { key: "P", code: "KeyP", ctrlKey: true, shiftKey: true }]) {
    API.setAppState({ openDialog: null });
    API.executeAction(actionSelectSimilar);
    await waitFor(() => expect(document.querySelector(".SelectSimilarDialog")?.contains(document.activeElement)).toBe(true));
    const notPrevented = fireEvent.keyDown(document.activeElement!, init);
    await act(() => new Promise((res) => setTimeout(res, 50)));
    console.log(init.key, notPrevented, h.state.openDialog, !!document.querySelector(".SelectSimilarDialog"));
  }
});
EOF
CI=true pnpm vitest run zz_probe.test.tsx 2>&1 | grep -vE "^\s*$" | tail -25
````
<details><summary>result, 4519 chars</summary>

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
== 4085
          // navigation action shortcuts (canvas zoom & zoom-to-fit)
          addEventListener(
            this.props.handleKeyboardGlobally
              ? this.ownerDocument
              : this.excalidrawContainerRef.current,
            EVENT.KEYDOWN,
            this.handleNavigationModeKeyDown as EventListener,
            false,
          ),
          // wheel zoom is anchored on `viewport.lastPosition`
          addEventListener(
            this.ownerDocument,
            EVENT.POINTER_MOVE,
            this.updateCurrentCursorPosition,
            { passive: false },
          ),
== 4160
              ? this.ownerDocument
              : this.excalidrawContainerRef.current,
            EVENT.KEYDOWN,
            this.preventBrowserZoomKeyDown as EventListener,
            false,
          ),
        );
      }
      return;
    }

    // -------------------------------------------------------------------------
    //                        view+edit mode listeners
    // -------------------------------------------------------------------------

    if (this.props.handleKeyboardGlobally) {
== 4178
          this.ownerDocument,
          EVENT.KEYDOWN,
          this.onKeyDown,
          false,
        ),
      );
    }

    this.onRemoveEventListenersEmitter.once(
      addEventListener(
        this.excalidrawContainerRef.current,
        EVENT.WHEEL,
        this.wheel.handle,
        { passive: false },
      ),
      addEventListener(this.ownerDocument, EVENT.COPY, this.clipboard.onCop
... [2019 more characters]
````
</details>

That probe confirmed one real gap: the command palette shortcuts get through the dialog. Now the mutation checks.


**13. Bash** 
````
rm zz_probe.test.tsx && cat > zz_mut.py <<'EOF'
import subprocess,re,sys,pathlib
A='packages/excalidraw/actions/actionSelectSimilar.ts'
D='packages/excalidraw/components/SelectSimilarDialog.tsx'
C='packages/common/src/colors.ts'
T={'a':'packages/excalidraw/actions/actionSelectSimilar.test.tsx','d':'packages/excalidraw/tests/selectSimilarDialog.test.tsx','e':'packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx'}
M=[
('kind',A,'agreements.push(element.type === reference.type);','agreements.push(true);','a'),
('stroke',A,'agreements.push(areColorsEqual(element.strokeColor, reference.strokeColor));','agreements.push(true);','a'),
('bg-text-excl',A,'    !isTextElement(element) &&\n    !isTextElement(reference)\n','    !isTextElement(element)\n','a'),
('bg-text-excl-cand',A,'    !isTextElement(element) &&\n    !isTextElement(reference)\n','    !isTextElement(reference)\n','a'),
('font-both',A,'    isTextElement(element) &&\n    isTextElement(reference)\n  ) {\n    agreements.push(element','    isTextElement(element)\n  ) {\n    agreements.push(element','a'),
('nothing-applies',A,'agreements.length > 0 && ','','a'),
('any-ref',A,'references.some(','references.every(','a'),
('locked-cand',A,'        !element.locked &&\n','','a'),
('frame-cand',A,'        !isFrameLikeElement(element) &&\n','','a'),
('bound-cand',A,'        !isBoundToContainer(element) &&\n        (!editing','        (!editing','a'),
('frame-ref',A,'(element) => !isFrameLikeElement(element),\n  ','(element) => true,\n  ','a'),
('locked-ref',A,'[...selected.filter((element) => !element.locked), ...matches]','[...matches]','a'),
('colour-case',C,'return color.toLowerCase();','return color;','a'),
('transparent',C,'return a === 0 ? "transparent" : ','return ','a'),
('value-over-stored',A,'value ?? getSimilarityCriteria()','getSimilarityCriteria()','a'),
('all-false',A,' &&\n    values.some(Boolean)','','a'),
('type-check',A,'values.every((value) => typeof value === "boolean")','values.every((value) => value !== undefined)','a'),
('nomatch-undo',A,'captureUpdate: CaptureUpdateAction.EVENTUALLY,\n      };\n    }\n\n    return {','captureUpdate: CaptureUpdateAction.IMMEDIATELY,\n      };\n    }\n\n    return {','a'),
('open-guard',A,'  perform: (elements, appState) => {\n    if (!isAvailable(elements, appState)) {\n      return false;\n    }\n','  perform: (elements, appState) => {\n','a'),
('apply-guard',A,'  perform: (elements, appState, value) => {\n    if (!isAvailable(elements, appState)) {\n      return false;\n    }\n','  perform: (elements, appState, value) => {\n','a'),
('shift',A,'    !event.shiftKey &&\n','','e'),
('store',D,'    EditorLocalStorage.set(EDITOR_LS_KEYS.SELECT_SIMILAR, criteria);\n','','d'),
('flush',D,'const close = () => flushSync(() => setAppState({ openDialog: null }));','const close = () => setAppState({ openDialog: null });','d'),
('focus-select',D,'"ui", criteria);\n    container?.focus();','"ui", criteria);','d'),
('focus-cancel',D,'close();\n    containe
... [994 more characters]
````
<details><summary>result, 2924 chars</summary>

````
kind CAUGHT ['actionSelectSimilar > compares only the ticked criteria', 'actionSelectSimilar > matches by type, colours and font family', 'actionSelectSimilar > reads the remembered choice and falls back to all four']
stroke CAUGHT ['actionSelectSimilar > compares only the ticked criteria', 'actionSelectSimilar > extends the selection to similar elements', 'actionSelectSimilar > matches by type, colours and font family']
bg-text-excl CAUGHT ['actionSelectSimilar > compares only the ticked criteria']
bg-text-excl-cand CAUGHT ['actionSelectSimilar > compares only the ticked criteria']
font-both SURVIVED []
nothing-applies CAUGHT ['actionSelectSimilar > compares only the ticked criteria']
any-ref CAUGHT ['actionSelectSimilar > matches by type, colours and font family', 'actionSelectSimilar > never picks locked elements, labels or frames']
locked-cand CAUGHT ['actionSelectSimilar > never picks locked elements, labels or frames']
frame-cand CAUGHT ['actionSelectSimilar > never picks locked elements, labels or frames']
bound-cand SURVIVED []
frame-ref CAUGHT ['actionSelectSimilar > never picks locked elements, labels or frames']
locked-ref SURVIVED []
colour-case SURVIVED []
transparent CAUGHT ['actionSelectSimilar > matches by type, colours and font family']
value-over-stored CAUGHT ['actionSelectSimilar > compares only the ticked criteria', 'actionSelectSimilar > selectSimilar opens the dialog and applySelectSimilar selects']
all-false CAUGHT ['actionSelectSimilar > reads the remembered choice and falls back to all four']
type-check SURVIVED []
nomatch-undo SURVIVED []
open-guard CAUGHT ['actionSelectSimilar > is unavailable without a selection, in view mode or while editing points']
apply-guard CAUGHT ['actionSelectSimilar > is unavailable without a selection, in view mode or while editing points']
shift CAUGHT ['selectSimilar entry points > Ctrl+Alt+A selects similar and Ctrl+A selects all']
store CAUGHT ['SelectSimilarDialog > Select applies and remembers the ticked criteria', 'SelectSimilarDialog > the choice survives a reload']
flush CAUGHT ['SelectSimilarDialog > Select applies and remembers the ticked criteria', 'SelectSimilarDialog > Select still selects when the choice cannot be stored']
focus-select CAUGHT ['SelectSimilarDialog > Select applies and remembers the ticked criteria']
focus-cancel CAUGHT ['SelectSimilarDialog > Cancel and Escape change nothing']
disabled CAUGHT ['SelectSimilarDialog > Select is disabled with nothing ticked']
stopprop CAUG
... [424 more characters]
````
</details>

**14. Bash** 
````
cat specgraph/nodes/behaviors/SIM-0{1,2}.json specgraph/nodes/behaviors/SIM-03.json; grep -n "getSelectionStateForElements = " -A45 packages/excalidraw/components/App.selection.ts; grep -n "lower\|not parseable\|unparse" -i packages/common/src/colors.test.ts packages/common/tests/colors.test.ts 2>/dev/null | head
S=$(git diff --name-only 65cf215..HEAD -- packages | grep -vE "test|__snapshots__|\.scss|SelectSimilarDialog.tsx")
git checkout -q 65cf215 -- $S && CI=true NO_COLOR=1 pnpm vitest run packages/excalidraw/tests/selectSimilarDialog.test.tsx packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx packages/excalidraw/actions/actionSelectSimilar.test.tsx 2>&1 | grep -E "FAIL|Test Files|Tests |Error:" | sort | uniq -c | head -40; git checkout -q HEAD -- $S; git status --short
````
<details><summary>result, 10243 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SIM-01",
  "type": "behavior",
  "title": "Extend the selection to similar elements",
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
    "A similar element that belongs to a group brings its whole group, as clicking it would, even if other members do not match or lie outside the searched frame. Members that are locked or deleted are still left out.",
    "Only the selection (and the toast, SIM-03) changes: no element is modified, and the active tool stays as it is."
  ],
  "links": {
    "implements": [
      "DOM-SIM-MATCH"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SIM-02",
  "type": "behavior",
  "title": "Search is limited to the edited group or the common frame",
  "expectation": "When `applySelectSimilar` runs while a group is being edited or with all selected elements in one frame, only that group or frame is searched.",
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
    "`getCommonFrameId(selected)` from @excalidraw/element (selected without bound text) gives the common frame: non-null means candidates need that `frameId`. It is null if t
... [7743 more characters]
````
</details>

Three of the survivors look like real test gaps. I'll confirm that each one changes behaviour, not just code.


**15. Bash** 
````
cat > zz_probe.test.tsx <<'EOF'
import React from "react";
import { actionApplySelectSimilar } from "./packages/excalidraw/actions/actionSelectSimilar";
import { Excalidraw } from "./packages/excalidraw/index";
import { API } from "./packages/excalidraw/tests/helpers/api";
import { render } from "./packages/excalidraw/tests/test-utils";
const { h } = window;
const sel = () => Object.keys(h.state.selectedElementIds).sort();
const c = (o: any) => ({ kind: false, strokeColor: false, backgroundColor: false, fontFamily: false, ...o });
it("probe", async () => {
  localStorage.clear();
  await render(<Excalidraw />);
  const rect = (id: string) => API.createElement({ type: "rectangle", id, strokeColor: "#ff0000", backgroundColor: "#00ff00" });
  const text = API.createElement({ type: "text", id: "text", text: "t", strokeColor: "#ff0000" });
  API.setElements([rect("rect"), text]);
  API.setSelectedElements([h.elements[0] as any]);
  API.executeAction(actionApplySelectSimilar, c({ strokeColor: true, fontFamily: true }));
  console.log("font: rect ref picks text ->", JSON.stringify(sel()));
  API.setElements([rect("r1"), rect("r2"), text]);
  API.setSelectedElements([h.elements[0], h.elements[2]] as any);
  API.executeAction(actionApplySelectSimilar, c({ backgroundColor: true }));
  console.log("stays: text+r1, bg only ->", JSON.stringify(sel()));
  API.setElements([rect("a"), API.createElement({ type: "ellipse", id: "e", strokeColor: "#ff0000" })]);
  API.setSelectedElements([h.elements[0] as any]);
  localStorage.setItem("excalidraw-select-similar", JSON.stringify({ ...c({ strokeColor: true }), kind: 0 }));
  API.executeAction(actionApplySelectSimilar, null);
  console.log("bad shape kind:0 ->", JSON.stringify(sel()));
});
EOF
cat > zz_mut.py <<'EOF'
import subprocess,pathlib,os
p=pathlib.Path('packages/excalidraw/actions/actionSelectSimilar.ts'); src=p.read_text()
M={'original':('',''),
'font':('    isTextElement(element) &&\n    isTextElement(reference)\n  ) {\n    agreements.push(element','    isTextElement(element)\n  ) {\n    agreements.push(element'),
'stays':('[...selected.filter((element) => !element.locked), ...matches]','[...matches]'),
'shape':('values.every((value) => typeof value === "boolean")','values.every((value) => value !== undefined)')}
try:
  for n,(a,b) in M.items():
    p.write_text(src.replace(a,b) if a else src)
    r=subprocess.run(['pnpm','vitest','run','zz_probe.test.tsx'],capture_output=True,text=True,env={**os.environ,'NO_COLOR':'1','CI':'true'})
    print('##',n,[l for l in r.stdout.splitlines() if '->' in l])
finally: p.write_text(src)
EOF
python3 -I zz_mut.py; rm zz_mut.py zz_probe.test.tsx; git status --short
````
<details><summary>result, 535 chars</summary>

````
## original ['font: rect ref picks text -> ["rect","text"]', 'stays: text+r1, bg only -> ["r1","r2","text"]', 'bad shape kind:0 -> ["a"]']
## font ['font: rect ref picks text -> ["rect"]', 'stays: text+r1, bg only -> ["r1","r2","text"]', 'bad shape kind:0 -> ["a"]']
## stays ['font: rect ref picks text -> ["rect","text"]', 'stays: text+r1, bg only -> ["r1","r2"]', 'bad shape kind:0 -> ["a"]']
## shape ['font: rect ref picks text -> ["rect","text"]', 'stays: text+r1, bg only -> ["r1","r2","text"]', 'bad shape kind:0 -> ["a","e"]']
````
</details>

**16. Bash** 
````
grep -rn "<CommandPalette\|<AppCommandPalette\|CommandPalette\b" excalidraw-app --include=*.tsx | head; grep -n "isCommandPaletteToggleShortcut = " -A14 packages/excalidraw/components/CommandPalette/CommandPalette.tsx; CI=true NO_COLOR=1 pnpm vitest run 2>&1 | tail -20; git status --short
````
<details><summary>result, 1880 chars</summary>

````
excalidraw-app/App.tsx:14:import { CommandPalette } from "@excalidraw/excalidraw/components/CommandPalette/CommandPalette";
excalidraw-app/App.tsx:15:import { DEFAULT_CATEGORIES } from "@excalidraw/excalidraw/components/CommandPalette/categories";
excalidraw-app/App.tsx:1134:        <CommandPalette
excalidraw-app/components/AppMainMenu.tsx:39:      <MainMenu.DefaultItems.CommandPalette className="highlighted" />
160:const isCommandPaletteToggleShortcut = (event: KeyboardEvent) => {
161-  return (
162-    !event.altKey &&
163-    event[KEYS.CTRL_OR_CMD] &&
164-    ((event.shiftKey && event.key.toLowerCase() === KEYS.P) ||
165-      event.key === KEYS.SLASH)
166-  );
167-};
168-
169-type CommandPaletteProps = {
170-  customCommandPaletteItems?: CommandPaletteItem[];
171-};
172-
173-export const CommandPalette = Object.assign(
174-  (props: CommandPaletteProps) => {
 ✓ packages/excalidraw/tests/App.test.tsx (1 test) 305ms
   ✓ Test <App/> > should show error modal when using brave and measureText API is not working 304ms
 ✓ packages/excalidraw/hooks/useSyncExternalStore.test.tsx (1 test) 15ms
 ✓ excalidraw-app/tests/MobileMenu.test.tsx (2 tests) 373ms
 ✓ packages/math/tests/line.test.ts (3 tests) 2ms
 ✓ packages/math/tests/point.test.ts (1 test) 3ms
 ✓ excalidraw-app/tests/appRoutes.test.ts (1 test) 2ms
 ✓ packages/excalidraw/tests/shortcuts.test.tsx (1 test) 194ms
 ✓ packages/sloppy/tests/fills.test.ts (1 test) 11ms
 ✓ packages/math/tests/vector.test.ts (1 test) 2ms
stderr | excalidraw-app/tests/firebase.test.ts
Error JSON parsing firebase config. Supplied value: undefined

 ✓ excalidraw-app/tests/firebase.test.ts (1 test) 2ms

 Test Files  189 passed (189)
      Tests  3348 passed | 47 skipped | 1 todo (3396)
   Start at  20:52:48
   Duration  238.13s (transform 8.61s, setup 45.49s, collect 176.27s, tests 376.67s, environment 64.71s, prepare 13.14s)
````
</details>

**17. Bash** 
````
ursus context SIM-01 SIM-02 SIM-03 SIM-04 SIM-05 SIM-06 SIM-07 SIM-08 SIM-09 SIM-10 SIM-11 SIM-12 SIM-13 SIM-14 SIM-15 DOM-SIM-MATCH DATA-SIM-CHOICE DEC-SIM-ACTIONS DEC-SIM-KEYS DEC-SIM-SELECT POL-SIM-CONV SIM
````
<details><summary>result, 1908 chars</summary>

````
<persisted-output>
Output too large (33.6KB). Full output saved to: /root/.claude/projects/-work-excalidraw/6df80fad-3206-4d5a-b9c5-3d292fc41053/tool-results/bhcklhmfg.txt

Preview (start and end):
# SIM-01 [behavior]: Extend the selection to similar elements

{
  "expectation": "When `applySelectSimilar` runs with a selection, every element similar to a selected one under the criteria used (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
      "asserts": [
        "a test 'extends the selection to similar elements' exists and passes",
[… 31.9KB omitted …]
  ]
}


# SIM [feature]: Select similar elements

{
  "description": "A 'Select similar' feature in the Excalidraw editor (packages/excalidraw) that extends the selection to every element that agrees with a selected one in the things the user chooses (kind, stroke color, background color, font family), so that e.g. all red boxes can be restyled at once."
}

Rules: POL-SIM-CONV [direct]
Contains: SIM-01 (Extend the selection to similar elements), SIM-02 (Search is limited to the edited group or the common frame), SIM-03 (A message reports the result), SIM-04 (Undo restores the previous selection), SIM-05 (Unavailable without a selection, in view mode or while editing points), SIM-06 (Offered in the element context menu), SIM-07 (Offered in the command palette), SIM-08 (Ctrl/Cmd+Alt+A selects similar without the dialog), SIM-09 (The help dialog lists the shortcut), SIM-10 (The dialog shows the four criteria), SIM-11 (Select uses the ticked criteria and closes the dialog), SIM-12 (Cancel and Escape change nothing), SIM-13 (Select is disabled with nothing ticked), SIM-14 (The choice survives a reload), SIM-15 (Keys pressed in the dialog do not act on the canvas)
</persisted-output>
````
</details>

**18. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-excalidraw/6df80fad-3206-4d5a-b9c5-3d292fc41053/tool-results/bhcklhmfg.txt"
}
````
<details><summary>result, 36414 chars</summary>

````
1	# SIM-01 [behavior]: Extend the selection to similar elements
2	
3	{
4	  "expectation": "When `applySelectSimilar` runs with a selection, every element similar to a selected one under the criteria used (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.",
5	  "verification": [
6	    {
7	      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
8	      "asserts": [
9	        "a test 'extends the selection to similar elements' exists and passes",
10	        "after selecting one of several lookalikes and executing the action, selectedElementIds holds exactly the original and the lookalikes, and the elements are unchanged."
11	      ]
12	    }
13	  ],
14	  "constraints": [
15	    "A similar element that belongs to a group brings its whole group, as clicking it would, even if other members do not match or lie outside the searched frame. Members that are locked or deleted are still left out.",
16	    "Only the selection (and the toast, SIM-03) changes: no element is modified, and the active tool stays as it is."
17	  ]
18	}
19	
20	Rules: POL-SIM-CONV [inherited], DOM-SIM-MATCH [direct], DEC-SIM-SELECT [direct], DEC-SIM-ACTIONS [direct]
21	Implements: DOM-SIM-MATCH
22	Within: SIM
23	
24	# SIM-02 [behavior]: Search is limited to the edited group or the common frame
25	
26	{
27	  "expectation": "When `applySelectSimilar` runs while a group is being edited or with all selected elements in one frame, only that group or frame is searched.",
28	  "verification": [
29	    {
30	      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
31	      "asserts": [
32	        "a test 'limits the search to the edited group or common frame' exists and passes",
33	        "with a group being edited, a lookalike outside the group is not selected and editingGroupId is unchanged",
34	        "with the selection in one frame, lookalikes outside the frame and in another frame are not selected",
35	        "with selected elements in two different frames, an unframed lookalike is selected."
36	      ]
37	    }
38	  ],
39	  "constraints": [
40	    "While `appState.editingGroupId` is set, candidates are only elements whose groupIds include it, and editingGroupId stays set; a match in a nested subgroup selects that subgroup.",
41	    "`getCommonFrameId(selected)` from @excalidraw/element (selected without bound text) gives the common frame: non-null means candidates need that `frameId`. It is null
... [33914 more characters]
````
</details>

**19. Bash** 
````
grep -n "stopPropagation\|Keys pressed" packages/excalidraw/components/SelectSimilarDialog.tsx; grep -n "isTextElement(element) &&\|typeof value === \|selected.filter((element) => !element.locked)" packages/excalidraw/actions/actionSelectSimilar.ts; grep -n "capture: true" -B2 packages/excalidraw/components/CommandPalette/CommandPalette.tsx | head -4; grep -n 'kind: "no"\|check(only("fontFamily"), "rect"\|it("extends the selection' packages/excalidraw/actions/actionSelectSimilar.test.tsx
cat > /work/handoff/worklog.md <<'EOF'
# Work log: coherence review of 65cf215..HEAD

- **minor**: `ursus context` with all 22 touched or reached nodes printed 33 KB, over my tool's output limit. I first read the nodes through the graph diff, and read the whole brief from the saved file at the end. Wanted: a brief limited to what changed since a base commit.
- **minor**: skill step 3, before/after check. `actionSelectSimilar.test.tsx` imports a new export, so at the base most tests fail on `undefined`. As the skill says, that shows nothing. Only the dialog and entry-point files gave a usable result; for the rest I relied on mutations.
- **minor**: "a mutation check for each property the node states" is a lot of manual work for a whole feature and there is no tool for it. I wrote a throwaway script. Some survivors were equivalent mutants (label filter on candidates, capture mode of a no-op run); the skill does not say how to treat those. I left them out of the findings.
- **minor**: graph format. DOM-SIM-MATCH and DEC-SIM-SELECT still have a verification written as one prose string ("Add test ... and run `...`"), mixing command and asserts, so both had to be picked out by eye. `check` and `lint` accept it silently.
- **minor**: the skill has no kind or place for a gap that predates the range (colour case rule in DOM-SIM-MATCH, unchanged code). I reported it as a note, not a finding.
EOF
git status --short
````
<details><summary>result, 638 chars</summary>

````
57:    // Keys pressed in the dialog mustn't reach the editor's handler. The
59:    <div onKeyDown={(event) => event.stopPropagation()}>
55:    values.every((value) => typeof value === "boolean") &&
90:    !isTextElement(element) &&
99:    isTextElement(element) &&
169:      [...selected.filter((element) => !element.locked), ...matches],
198-      };
199-      window.addEventListener(EVENT.KEYDOWN, commandPaletteShortcut, {
200:        capture: true,
--
186:  it("extends the selection to similar elements", () => {
435:    check(only("fontFamily"), "rect", ["rect"]);
507:      JSON.stringify({ ...only("strokeColor"), kind: "no" }),
````
</details>

**Verdict: incoherent.** One behaviour contradicts its node, and three stated properties can break without any test failing.

| # | Node | Kind | Where | Evidence |
|---|---|---|---|---|
| 1 | SIM-15 | `contradicts-node` | `SelectSimilarDialog.tsx:59`, `CommandPalette.tsx:199` | The node says keys in the dialog "operate the dialog only". With focus in the dialog, Ctrl+/ and Ctrl+Shift+P both replaced it with the command palette. The palette listens on `window` in the capture phase, so the dialog's `stopPropagation` runs too late. `excalidraw-app` renders this palette. |
| 2 | DOM-SIM-MATCH | `weak-verification` | `actionSelectSimilar.ts:99` | "Font family applies only if both are texts": I removed the reference-side text check and all tests still passed. With that change, a rectangle reference with Stroke color and Font family ticked no longer picks up a text of the same colour. |
| 3 | SIM-01 | `weak-verification` | `actionSelectSimilar.ts:169` | "What was selected stays selected": I built the selection from matches only and all tests still passed. With Background color alone ticked, a selected text then drops out when rectangles match. No test has a selected element that isn't similar to itself and also adds matches. |
| 4 | DATA-SIM-CHOICE | `weak-verification` | `actionSelectSimilar.ts:55`, test line 507 | "Four boolean fields, else all four": I weakened the type check to `!== undefined` and all tests still passed. A stored `kind: 0` then matches by stroke only. The test uses `kind: "no"`, which is truthy and so gives the same result either way. |

**Fixes**
- **SIM-15:** either block the palette shortcut while this dialog is open, or narrow the node to say app-wide shortcuts still work. I only tested this dialog, but other dialogs probably behave the same, so which to do is your call.
- **Findings 2–4:** add one test case each, using the examples in the table.

**What I ran**
- **Tests and checks:** the full suite passed (189 files; 3348 tests passed, 47 skipped, 1 todo). Typecheck, the ESLint command in POL-SIM-CONV, `ursus check --strict`, `lint` and `sync` were clean.
- **Before/after:** with the source reverted to 65cf215, the dialog and entry-point tests failed. Most action tests failed only because the new export was missing, which proves nothing, so I relied on breaking the code on purpose for those.
- **Affected nodes:** I found nothing stale or half-removed. SIM-09 wasn't edited, and its text still holds.

**Notes, not counted in the verdict**
- **Older test gap:** DOM-SIM-MATCH says unparseable colour strings compare in lower case. Removing that lowercasing left the action tests passing. That code predates this range.
- **Older wording conflict:** SIM-01's "what was selected stays selected" has no exception for locked elements, but DOM-SIM-MATCH says a locked reference drops out.
- **Commit `bdf22ad`:** it lists the removed `keyTest` snapshot lines as an open decision. SIM-06 already allows exactly that change, so the graph needs nothing more.

The repository is as I found it. I briefly wrote one scratch file to `/tmp`, outside the directory you gave me, and removed it. The work log is in `/work/handoff/worklog.md`.
