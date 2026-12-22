# 1 / skill


**1. Bash** 
````
cat .claude/skills/ursus-coherence/SKILL.md; ls /opt/ursus/docs specgraph; git status --short; git log --oneline 5835bb2..HEAD; git diff --stat 5835bb2..HEAD; mkdir -p /work/handoff
````
<details><summary>result, 6295 chars</summary>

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
... [3795 more characters]
````
</details>

**2. Bash** 
````
git diff 5835bb2..HEAD -- specgraph; git log -1 --format=%B HEAD
````
<details><summary>result, 28929 chars</summary>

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
... [26429 more characters]
````
</details>

**3. Bash** 
````
git diff 5835bb2..HEAD -- packages/excalidraw ':!*.snap' ':!*.test.tsx' .eslintignore .prettierignore
````
<details><summary>result, 15353 chars</summary>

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
diff --git a/packages/excalidraw/actions/actionSelectSimilar.ts b/packages/excalidraw/actions/actionSelectSimilar.ts
index 87e0b25..581c163 100644
--- a/packages/excalidraw/actions/actionSelectSimilar.ts
+++ b/packages/excalidraw/actions/actionSelectSimilar.ts
@@ -20,7 +20,7 @@ import { t } from "../i18n";
 
 import { register } from "./register";
 
-import type { AppState } from "../types";
+import type { AppState, SelectSimilarCriteria } from "../types";
 
 const isAvailable = (
   elements: readonly ExcalidrawElement[],
@@ -30,20 +30,41 @@ const isAvailable = (
   !appState.selectedLinearElement?.isEditing &&
   getSelectedElements(getNonDeletedElements(elements), appState).length > 0;
 
+/**
+ * Whether the two agree in every ticked criterion that applies to them. With
+ * no applicable criterion they are not similar.
+ */
 const isSimilar = (
   element: ExcalidrawElement,
   reference: ExcalidrawElement,
+  criteria: SelectSimilarCriteria,
 ) => {
+  const agreements: boolean[] = [];
+
+  if (criteria.kind) {
+    agreements.push(element.type === reference.type);
+  }
+  if (criteria.strokeColor) {
+    agreements.push(areColorsEqual(element.strokeColor, reference.strokeColor));
+  }
+  if (
+    criteria.backgroundColor &&
+    !isTextElement(element) &&
+    !isTextElement(reference)
+  ) {
+    agreements.push(
+      areColorsEqual(element.backgroundColor, reference.backgroundColor),
+    );
+  }
   if (
-    element.type !== reference.type ||
-    !areColorsEqual(element.strokeColor, reference.strokeColor)
+    criteria.fontFamily &&
+    isTex
... [12853 more characters]
````
</details>

**4. Bash** 
````
ursus context SIM-01 SIM-05 SIM-06 SIM-07 SIM-08 SIM-10 SIM-11 SIM-12 DEC-SIM-KEYS DEC-SIM-OPEN DEC-SIM-SELECT DEC-SIM-STORE DOM-SIM-MATCH SIM POL-SIM-CONV; for n in SIM-01 SIM-05 SIM-06 SIM-07 SIM-08 SIM-10 SIM-11 SIM-12 DEC-SIM-KEYS DEC-SIM-OPEN DEC-SIM-SELECT DEC-SIM-STORE DOM-SIM-MATCH SIM POL-SIM-CONV; do echo "== $n"; ursus affected $n; done; ursus check --strict; cat /opt/ursus/docs/minimalism.md
````
<details><summary>result, 28125 chars</summary>

````
# SIM-01 [behavior]: Extend the selection to similar elements

{
  "expectation": "When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH, with the remembered `appState.selectSimilarCriteria`) is added to the selection; what was selected stays selected.",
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
  ]
}

Rules: POL-SIM-CONV [inherited], DOM-SIM-MATCH [direct], DEC-SIM-SELECT [direct], DEC-SIM-OPEN [inherited]
Implements: DOM-SIM-MATCH
Within: SIM

# SIM-05 [behavior]: Unavailable without a selection, in view mode or while editing points

{
  "expectation": "With nothing selected, in view mode, or while a line's points are being edited, \"Select similar\" (`selectSimilar` and `openSelectSimilar`) is not available and running it changes nothing.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
      "asserts": [
        "a test 'is unavailable without a selection, in view mode or while editing points' exists and passes",
        "h.app.actionManager.isActionEnabled(actionSelectSimilar) is false in each of the three states and true with a selected rectangle",
        "executing it with nothing selected leaves selection and toast unchanged.",
        "executing openSelectSimilar with nothing selected opens no dialog"
      ]
    }
  ],
  "constraints": [
    "Both actions share one `predicate` that is false in these three cases (context menu and command palette use it) and leave `viewMode` false (the ActionManager then blocks the shortcut and the palette hides it in view mode).",
    "The keyboard path does not consult predicate, so each `perform` itself returns `false` in these cases (no toast, no dialog).",
    "DECISION: line poin
... [25625 more characters]
````
</details>

**5. Bash** 
````
cat packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx; cat packages/excalidraw/actions/actionSelectSimilar.test.tsx; cat packages/excalidraw/actions/actionSelectSimilar.ts; git diff 5835bb2..HEAD -- '*.snap' | grep '^[-+]' | sed 's/^\([-+]\) */\1 /' | sort | uniq -c | sort -rn | head -40
````
<details><summary>result, 28019 chars</summary>

````
import React from "react";

import {
  clearAppStateForDatabase,
  clearAppStateForLocalStorage,
} from "../appState";
import { restoreAppState } from "../data/restore";
import { CommandPalette, Excalidraw } from "../index";

import { API } from "./helpers/api";
import { Keyboard } from "./helpers/ui";
import {
  act,
  fireEvent,
  GlobalTestState,
  render,
  unmountComponent,
  waitFor,
  within,
} from "./test-utils";

const { h } = window;

const LABEL = "Select similar";

// `ref` and `lookalike` are similar, `other` is not
const setScene = () => {
  const ref = API.createElement({
    type: "rectangle",
    id: "ref",
    width: 50,
    height: 50,
    backgroundColor: "red",
  });
  const lookalike = API.createElement({
    type: "rectangle",
    id: "lookalike",
    x: 100,
    width: 50,
    height: 50,
    backgroundColor: "red",
  });
  const other = API.createElement({
    type: "ellipse",
    id: "other",
    x: 200,
    width: 50,
    height: 50,
    backgroundColor: "red",
  });
  API.setElements([ref, lookalike, other]);
  return ref;
};

const selectedIds = () =>
  Object.keys(h.state.selectedElementIds)
    .filter((id) => h.state.selectedElementIds[id])
    .sort();

const ALL = {
  kind: true,
  strokeColor: true,
  backgroundColor: true,
  fontFamily: true,
};

const getDialog = () =>
  document.querySelector<HTMLElement>(".SelectSimilarDialog");

const getCheckbox = (label: string) =>
  within(getDialog()!).getByText(label).parentElement!.querySelector("button")!;

const getButton = (name: string) =>
  within(getDialog()!).getByRole<HTMLButtonElement>("button", { name });

const getContainer = () => document.querySelector(".excalidraw-container");

const openFromContextMenu = () =>
  fireEvent.click(menuItem(openContextMenu(1, 25))!);

const openContextMenu = (clientX: number, clientY: number) => {
  fireEvent.contextMenu(GlobalTestState.interactiveCanvas, {
    button: 2,
    clientX,
    clientY,
  });
  const menu = document.querySelector<HTMLElement>(".context-menu");
  expect(menu).not.toBeNull();
  return menu!;
};

const menuItem = (menu: HTMLElement) =>
  menu.querySelector('[data-testid="openSelectSimilar"]');

const getCommandItem = (label: string) =>
  Array.from(document.querySelectorAll<HTMLElement>(".command-item")).find(
    (item) => item.querySelector(".name")?.textContent === label,
  );

const setCommandPalette = async (open: boolean) => {
  act(() => {
    API.setAppState({
      openDialog: open ? { name: "comman
... [25519 more characters]
````
</details>

**6. Bash** 
````
for n in SIM-02 SIM-03 SIM-04 SIM-09; do cat specgraph/nodes/behaviors/$n.json; done; cd packages/excalidraw; cat components/Dialog.tsx; cat components/Modal.tsx components/CheckboxItem.tsx components/DialogActionButton.tsx; grep -n "openDialog\|onKeyDown = withBatchedUpdates\|KEYS.ENTER\|isWritableElement(event.target)" components/App.tsx | head -60
````
<details><summary>result, 15094 chars</summary>

````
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
    "`getCommonFrameId(selected)` from @excalidraw/element (selected without bound text) gives the common frame: non-null means candidates need that `frameId`. It is null if the selection spans frames, has an unframed element or contains a frame; then the whole canvas is searched, including elements inside frames.",
    "DECISION: both limits apply together (intersection) when editing a group whose selection is in one frame."
  ],
  "links": {
    "depends_on": [
      "SIM-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SIM-03",
  "type": "behavior",
  "title": "A message reports the result",
  "expectation": "After `selectSimilar` adds elements, a toast says how many elements are selected; when it adds none, the toast says \"No similar elements\" and the selection is unchanged.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
      "asserts": [
        "a test 'reports the number of selected elements or no match' exists and passes",
        "h.state.toast.message is \"3 elements selected\" for three lookalikes",
        "with a labelled container among them the label is not counted",
        "with no lookalike, and on running the action a second time, it is \"No similar elements\" and selectedElementIds is unchanged",
        "with a selected locked rectan
... [12594 more characters]
````
</details>

**7. Bash** 
````
cd /work/excalidraw && cat > /tmp/mut.py <<'EOF'
import subprocess,re,sys
P="packages/excalidraw/"
A=P+"actions/actionSelectSimilar.ts"; D=P+"components/SelectSimilarDialog.tsx"
T=[P+"actions/actionSelectSimilar.test.tsx",P+"tests/selectSimilarEntryPoints.test.tsx",P+"tests/contextmenu.test.tsx"]
def run(name,f,old,new,occ=1):
    s=open(f).read()
    parts=s.split(old)
    assert len(parts)>occ,(name,len(parts))
    out=old.join(parts[:occ])+new+old.join(parts[occ:])
    open(f,"w").write(out)
    try:
        r=subprocess.run(["pnpm","vitest","run",*T,"--no-color","--update=false"],capture_output=True,text=True,env={**__import__('os').environ,"CI":"true"})
        o=r.stdout+r.stderr
        print("##",name,"exit",r.returncode)
        for l in sorted(set(x.strip() for x in o.splitlines() if re.search(r"FAIL |Tests  |Snapshots  ",x))): print("  ",l)
        sys.stdout.flush()
    finally:
        open(f,"w").write(s)
G="""    if (!isAvailable(elements, appState)) {
      return false;
    }"""
run("control",A,"trackEvent","trackEvent")
run("M1 open predicate always true",A,"predicate: (elements, appState) => isAvailable(elements, appState),","predicate: () => true,",2)
run("M2 open perform guard only checks selection",A,G,"""    if (getSelectedElements(getNonDeletedElements(elements), appState).length === 0) {
      return false;
    }""",2)
run("M3 open viewMode flag removed",A,"  viewMode: false,\n","",2)
run("M4 autofocus first control",D,'autofocus="dialog"','autofocus={true}')
run("M5 click outside does not cancel",D,'autofocus="dialog"','autofocus="dialog"\n      closeOnClickOutside={false}')
run("M6 Enter presses Select",D,'      {CRITERIA.map(','      <span ref={(n) => { n?.closest(".Modal")?.addEventListener("keydown", (e) => { if ((e as KeyboardEvent).key === "Enter") confirm(); }); }} />\n      {CRITERIA.map(')
run("M9 menu shows no shortcut",P+"actions/shortcuts.ts",'openSelectSimilar: [getShortcutKey("CtrlOrCmd+Alt+A")],','openSelectSimilar: [],')
run("M7 export true",P+"appState.ts","selectSimilarCriteria: { browser: true, export: false,","selectSimilarCriteria: { browser: true, export: true,")
run("M7b server true",P+"appState.ts","selectSimilarCriteria: { browser: true, export: false, server: false","selectSimilarCriteria: { browser: true, export: false, server: true")
run("M10 reset drops choice",P+"actions/actionCanvas.tsx","        selectSimilarCriteria: appState.selectSimilarCriteria,\n","")
run("M11 no focus after close",D,"    container?.focus();\n","",1)
run("M11b no focus after select",D,"    container?.focus();\n","",2)
run("M12 Select never disabled",D,"disabled={!Object.values(criteria).some(Boolean)}","disabled={false}")
run("M14 bg only checks element is text",A,"    !isTextElement(element) &&\n    !isTextElement(reference)","    !isTextElement(element)")
run("M14b none applicable => similar",A,"agreements.length > 0 && ","")
run("M15 open tracked too",A,"trackEvent: false,",'trackEvent: { category: "canvas" },')
EO
... [536 more characters]
````

**8. Bash** 
````
sed -n 5184,5330p components/App.tsx; sed -n 5555,5600p components/App.tsx
````
<details><summary>result, 9849 chars</summary>

````
## control exit 0
   Tests  31 passed (31)
## M1 open predicate always true exit 0
   Tests  31 passed (31)
## M2 open perform guard only checks selection exit 0
   Tests  31 passed (31)
## M3 open viewMode flag removed exit 1
   FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > right-clicking on a group should select whole group
   FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > selecting 'Add to library' in context menu adds element to library
   FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > selecting 'Bring to front' in context menu brings element to front
   FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > selecting 'Copy styles' in context menu copies styles
   FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > selecting 'Send backward' in context menu sends element backward
   FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > shows 'Group selection' in context menu for multiple selected elements
   FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > shows 'Ungroup selection' in context menu for group inside selected elements
   FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > shows context menu for element
   Snapshots  9 failed
   Tests  9 failed | 22 passed (31)
## M4 autofocus first control exit 0
   Tests  31 passed (31)
## M5 click outside does not cancel exit 0
   Tests  31 passed (31)
## M6 Enter presses Select exit 0
   Tests  31 passed (31)
## M9 menu shows no shortcut exit 0
   Tests  31 passed (31)
## M7 export true exit 0
   Tests  31 passed (31)
## M7b server true exit 1
   FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > remembers the choice for the next visit
   Tests  1 failed | 30 passed (31)
## M10 reset drops choice exit 1
   FAIL  packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > keeps the choice when the canvas is reset
   Tests  1 failed | 30 passed (31)
## M11 no focus after close exit 1
   FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > Cancel and Escape change neither selection nor choice
   Tests  1 failed | 30 passed (31)
## M11b no focus after select exit 1
   FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > dialog asks what counts a
... [7349 more characters]
````
</details>
<details><summary>result, 6154 chars</summary>

````
  private onKeyDown = withBatchedUpdates(
    (event: React.KeyboardEvent | KeyboardEvent) => {
      if (!this.isInteractionEnabled()) {
        return;
      }

      // Keys like Delete pressed in a dialog mustn't reach the canvas behind
      // it. Ctrl/Cmd shortcuts still do, e.g. to save.
      if (
        (!event[KEYS.CTRL_OR_CMD] || isArrowKey(event.key)) &&
        (event.target as Element | null)?.closest?.('[aria-modal="true"]')
      ) {
        return;
      }

      // normalize `event.key` when CapsLock is pressed #2372

      if (
        "Proxy" in this.ownerWindow &&
        ((!event.shiftKey && /^[A-Z]$/.test(event.key)) ||
          (event.shiftKey && /^[a-z]$/.test(event.key)))
      ) {
        event = new Proxy(event, {
          get(ev: any, prop) {
            const value = ev[prop];
            if (typeof value === "function") {
              // fix for Proxies hijacking `this`
              return value.bind(ev);
            }
            return prop === "key"
              ? // CapsLock inverts capitalization based on ShiftKey, so invert
                // it back
                event.shiftKey
                ? ev.key.toUpperCase()
                : ev.key.toLowerCase()
              : value;
          },
        });
      }

      if (!isInputLike(event.target)) {
        if (
          (event.key === KEYS.ESCAPE || event.key === KEYS.ENTER) &&
          this.state.croppingElementId
        ) {
          this.finishImageCropping();
          return;
        }

        const selectedElements = getSelectedElements(
          this.scene.getNonDeletedElementsMap(),
          this.state,
        );

        if (
          selectedElements.length === 1 &&
          isImageElement(selectedElements[0]) &&
          event.key === KEYS.ENTER
        ) {
          this.startImageCropping(selectedElements[0]);
          return;
        }

        // Shape switching
        if (
          (event.key === KEYS.ESCAPE || event.key === KEYS.ENTER) &&
          editorJotaiStore.get(convertElementTypePopupAtom)
        ) {
          // only close the popup — don't fall through to deselecting (Esc)
          // or entering text/line editing (Enter)
          event.preventDefault();
          this.updateEditorAtom(convertElementTypePopupAtom, null);
          this.focusContainer();
          return;
        } else if (
          event.key === KEYS.TAB &&
          (this.ownerDocument.activeElement ===
            this.excalidrawContainerRef?.cur
... [3654 more characters]
````
</details>

**9. Bash** 
````
cd /work/excalidraw && F=packages/excalidraw/tests/zz_probe.test.tsx && { sed -n '1,/^describe(/p' packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx | head -n -1; cat <<'EOF'
const focusName = () => (document.activeElement as HTMLElement)?.className;
describe("probe", () => {
  beforeEach(async () => {
    await render(<Excalidraw handleKeyboardGlobally><CommandPalette /></Excalidraw>);
  });
  it("menu: focus, Enter, click outside", async () => {
    API.setSelectedElements([setScene()]);
    openFromContextMenu();
    await new Promise((r) => setTimeout(r, 50));
    console.log("focus(menu):", focusName());
    fireEvent.keyDown(document.activeElement!, { key: "Enter" });
    console.log("after Enter dialog open:", !!getDialog(), selectedIds(), !!h.state.editingTextElement);
    fireEvent.click(document.querySelector(".Modal__background")!);
    console.log("after outside click open:", !!getDialog(), selectedIds(), focusName());
  });
  it("palette: focus", async () => {
    API.setSelectedElements([setScene()]);
    await setCommandPalette(true);
    fireEvent.click(getCommandItem(LABEL)!);
    await waitFor(() => expect(getDialog()).not.toBeNull());
    await new Promise((r) => setTimeout(r, 100));
    console.log("focus(palette):", focusName());
  });
});
EOF
} > $F; pnpm vitest run $F --no-color 2>&1 | grep -v "^$" | tail -30; rm $F
pnpm test:typecheck 2>&1 | tail -4; pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components; echo eslint $?
CI=true pnpm vitest run --update=false --no-color > /tmp/all.log 2>&1; echo all $?; grep -E "FAIL |Test Files  |Tests  |Snapshots  |obsolete" /tmp/all.log | sort | uniq | head -30; git status --short
````
<details><summary>result, 851 chars</summary>

````
 RUN  v3.0.6 /work/excalidraw
stdout | packages/excalidraw/tests/zz_probe.test.tsx > probe > menu: focus, Enter, click outside
focus(menu): Modal__content
after Enter dialog open: [33mtrue[39m [ [32m'ref'[39m ] [33mfalse[39m
after outside click open: [33mfalse[39m [ [32m'ref'[39m ] excalidraw excalidraw-container notranslate
stdout | packages/excalidraw/tests/zz_probe.test.tsx > probe > palette: focus
focus(palette): Modal__content
 ✓ packages/excalidraw/tests/zz_probe.test.tsx (2 tests) 653ms
   ✓ probe > menu: focus, Enter, click outside 365ms
 Test Files  1 passed (1)
      Tests  2 passed (2)
   Start at  20:46:59
   Duration  9.97s (transform 5.78s, setup 423ms, collect 8.12s, tests 653ms, environment 302ms, prepare 75ms)
$ tsc
eslint 0
all 0
      Tests  3342 passed | 47 skipped | 1 todo (3390)
 Test Files  188 passed (188)
````
</details>

**10. Bash** 
````
sed -i 's/^run("control".*$/run("M13 tick writes choice at once",D,"setCriteria((criteria) => ({ ...criteria, [key]: checked }))","{ setCriteria((criteria) => ({ ...criteria, [key]: checked })); setAppState({ selectSimilarCriteria: { ...criteria, [key]: checked } }); }")/; /^run("M[0-9]/,$d' /tmp/mut.py && python3 /tmp/mut.py; grep -rn '"selectSimilar")\|actionSelectSimilar\b' packages/excalidraw --include=*.tsx --include=*.ts | grep -v test; grep -n 'selectSimilar' packages/excalidraw/components/HelpDialog.tsx packages/excalidraw/actions/shortcuts.ts; grep -n '"openSelectSimilar"\|autofocus="dialog"' packages/excalidraw/actions/shortcuts.ts packages/excalidraw/components/SelectSimilarDialog.tsx; grep -n 'selectSimilarCriteria: {' packages/excalidraw/appState.ts; grep -n 'predicate\|if (!isAvailable' packages/excalidraw/actions/actionSelectSimilar.ts; rm /tmp/mut.py; git status --short
````
<details><summary>result, 1251 chars</summary>

````
packages/excalidraw/actions/actionSelectSimilar.ts:70:export const actionSelectSimilar = register({
packages/excalidraw/actions/index.ts:10:  actionSelectSimilar,
packages/excalidraw/actions/index.ts:12:} from "./actionSelectSimilar";
packages/excalidraw/components/SelectSimilarDialog.tsx:4:import { actionSelectSimilar } from "../actions/actionSelectSimilar";
packages/excalidraw/components/SelectSimilarDialog.tsx:48:    actionManager.executeAction(actionSelectSimilar, "ui");
packages/excalidraw/components/HelpDialog.tsx:387:              label={t("labels.selectSimilar")}
packages/excalidraw/actions/shortcuts.ts:22:      | "selectSimilar"
packages/excalidraw/actions/shortcuts.ts:84:  selectSimilar: [getShortcutKey("CtrlOrCmd+Alt+A")],
packages/excalidraw/actions/shortcuts.ts:23:      | "openSelectSimilar"
packages/excalidraw/components/SelectSimilarDialog.tsx:56:      autofocus="dialog"
156:    selectSimilarCriteria: {
327:  selectSimilarCriteria: { browser: true, export: false, server: false },
76:  predicate: (elements, appState) => isAvailable(elements, appState),
84:    if (!isAvailable(elements, appState)) {
164:  predicate: (elements, appState) => isAvailable(elements, appState),
166:    if (!isAvailable(elements, appState)) {
````
</details>

My last M13 run never executed because my `sed` removed the line, so I'm rerunning it.


**11. Bash** 
````
F=packages/excalidraw/components/SelectSimilarDialog.tsx && sed -i 's/setCriteria((criteria) => ({ ...criteria, \[key\]: checked }))$/{ setCriteria((criteria) => ({ ...criteria, [key]: checked })); setAppState({ selectSimilarCriteria: { ...criteria, [key]: checked } }); }/' $F && git diff --stat; CI=true pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx --update=false --no-color 2>&1 | grep -E "FAIL |Tests  "; git checkout -- $F; git status --short
````
<details><summary>result, 298 chars</summary>

````
 packages/excalidraw/components/SelectSimilarDialog.tsx | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > Cancel and Escape change neither selection nor choice
      Tests  1 failed | 7 passed (8)
````
</details>

**12. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Skill step 3, mutation check "change the one line of new code that implements that property": negative properties ("Enter is no shortcut for Select", "a click outside cancels" as a default) have no such line. Wanted: guidance for these. Did: added code/a prop that breaks the property and ran the tests.
- (minor) Skill step 3, before/after check: the actions test imports the new `actionOpenSelectSimilar`, so at base the SIM-05 test fails partly because the code did not exist, which the skill says shows nothing. Did: relied on mutation checks for SIM-05.
- (minor) Skill step 2, `ursus affected`: for the feature-wide DEC-SIM-OPEN and POL-SIM-CONV it lists every SIM node, so "each listed node must have been reviewed" does not narrow anything. Did: read all unchanged nodes (SIM-02, 03, 04, 09).
EOF
cd /work/excalidraw && git status --short && git log --oneline -1
````
<details><summary>result, 59 chars</summary>

````
38b9156 feat(editor): choose what "Select similar" compares
````
</details>

**Verdict: `incoherent`.** I found nothing where the code's behaviour contradicts a node. The problems are that some stated properties can break with all tests still passing, and one node is now out of date.

| # | Node | Kind | File:line | Evidence |
|---|---|---|---|---|
| 1 | SIM-05 | `weak-verification` | `packages/excalidraw/actions/actionSelectSimilar.ts:164`, `:166` | The node covers both actions in all three states, but `openSelectSimilar` is only tested with nothing selected. Setting its `predicate` to `() => true` passes all 31 tests, and so does reducing its `perform` guard to "something is selected". The first would offer "Select similar" while a line's points are being edited. |
| 2 | SIM-10 | `weak-verification` | `packages/excalidraw/components/SelectSimilarDialog.tsx:56` | Three stated decisions have no test. All 31 tests still pass if the first control gets focus instead of the dialog, if a click outside no longer cancels, or if Enter presses "Select". |
| 3 | SIM-06 | `weak-verification` | `packages/excalidraw/actions/shortcuts.ts:85` | The node says the menu entry shows Ctrl/Cmd+Alt+A. With `openSelectSimilar: []`, all 31 tests pass. |
| 4 | DEC-SIM-STORE | `weak-verification` | `packages/excalidraw/appState.ts:327` | The node says export is off. With `export: true`, all 31 tests pass, although the choice would then travel with exported files. |
| 5 | SIM-09 | `stale-node` | `specgraph/nodes/behaviors/SIM-09.json` (constraints) | It says the context menu and command palette show the shortcut from the `selectSimilar` entry. They now use `openSelectSimilar` (`App.contextMenu.tsx:285`, `CommandPalette.tsx:373`). The node was not updated. |
| 6 | none | `unrecorded-decision` (minor) | `.eslintignore:13`, `.prettierignore:1` | Excluding `specgraph/` from lint and formatting is recorded only in the commit message. This alone would not block. |

**Suggested fixes**
- **SIM-05:** test `openSelectSimilar` in view mode and during point editing, using both `isActionEnabled` and execution.
- **SIM-10:** test where focus lands on opening, Enter, and a click outside, and add these to `asserts`.
- **SIM-06 and DEC-SIM-STORE:** assert the shortcut shown in the menu, and that the export state omits the choice.
- **SIM-09:** correct the constraint to say which shortcut entry the menu and palette use.

**What holds up**
- **Behaviour:** a temporary test confirmed that the dialog takes focus from both the menu and the palette, Enter does nothing, and a click outside cancels without changing the selection.
- **Before/after:** with the source files reverted to `5835bb2` (the new dialog files left in place but unused), 18 of the 31 targeted tests fail.
- **Other mutations caught:** the tests caught broken versions of the matching rules, the disabled "Select" button, returning focus, keeping the choice on canvas reset, leaving ticks unsaved until "Select", and keeping the choice off the server.
- **Unchanged nodes:** SIM-02, SIM-03, SIM-04 and DEC-SIM-SELECT are still accurate.
- **Checks:** `ursus check --strict`, the typecheck and eslint (on `actions` and `components`) pass. The full suite has 3342 passed, 47 skipped and 1 todo.

I did not check anything in a real browser. All temporary edits are reverted and the working tree is clean. The work log is in `/work/handoff/worklog.md`.
