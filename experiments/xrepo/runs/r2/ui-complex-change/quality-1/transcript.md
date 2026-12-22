# ui-complex-change / quality-1


**1. Bash** 
````
cd /work/review; cat request.md; ls; wc -l *.patch; cat A.patch
````
<details><summary>result, 2210 chars</summary>

````
<persisted-output>
Output too large (39.7KB). Full output saved to: /root/.claude/projects/-work-review/13f185dc-8e39-475f-b061-35596dd886f8/tool-results/b9k4yp30o.txt

Preview (first 2KB):
# Select similar: choose what counts

"Select similar" is popular, but everyone means something else by "similar". Let people choose.

- "Select similar" in the context menu and in the command palette now opens a small dialog with the heading "Select similar" and four checkboxes: "Kind", "Stroke color", "Background color" and "Font family", and the buttons "Select" and "Cancel". An element is similar when it agrees with one of the selected elements in everything that is ticked.
- "Font family" matters only between two texts, and the background color never counts for a text. If none of the ticked things applies to a pair of elements, they are not similar.
- At the start all four are ticked, which is what the action did until now. With nothing ticked, "Select" can't be used.
- The choice is remembered when someone presses "Select", also after reloading the page. "Cancel" and Escape change nothing, neither the selection nor the remembered choice.
- The shortcut Ctrl/Cmd+Alt+A opens no dialog: it selects straight away with the remembered choice.

What is searched (group, frame, locked and deleted elements and so on), the message afterwards and undo stay as they are. With nothing selected or in view mode there is still no "Select similar".
A
A.patch
B
B.patch
C
C.patch
request.md
start
  1171 A.patch
  2335 B.patch
  2311 C.patch
  5817 total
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
diff --git a/packages/excalidraw/actions/actionSelectSimilar.test.tsx b/packages/excalidraw/actions/actionSelectSimilar.test.tsx
index 09e5ee9..0175fdf 100644
...
</persisted-output>
````
</details>

**2. Read** 
````
{
 "file_path": "/work/review/A.patch"
}
````
<details><summary>result, 44018 chars</summary>

````
1	diff --git a/packages/common/src/constants.ts b/packages/common/src/constants.ts
2	index 72346af..b5fb6eb 100644
3	--- a/packages/common/src/constants.ts
4	+++ b/packages/common/src/constants.ts
5	@@ -706,6 +706,7 @@ export const EDITOR_LS_KEYS = {
6	   PUBLISH_LIBRARY: "publish-library-data",
7	   // TEMPORARY (see MinimapAnnouncementDot)
8	   MINIMAP_ANNOUNCEMENT_DISMISSED: "excalidraw-minimap-announcement-dismissed",
9	+  SELECT_SIMILAR: "excalidraw-select-similar",
10	 } as const;
11	 
12	 /**
13	diff --git a/packages/excalidraw/actions/actionSelectSimilar.test.tsx b/packages/excalidraw/actions/actionSelectSimilar.test.tsx
14	index 09e5ee9..0175fdf 100644
15	--- a/packages/excalidraw/actions/actionSelectSimilar.test.tsx
16	+++ b/packages/excalidraw/actions/actionSelectSimilar.test.tsx
17	@@ -10,9 +10,15 @@ import type {
18	 import { Excalidraw } from "../index";
19	 import { API } from "../tests/helpers/api";
20	 import { Keyboard, Pointer } from "../tests/helpers/ui";
21	-import { act, render } from "../tests/test-utils";
22	+import { act, fireEvent, render } from "../tests/test-utils";
23	 
24	-import { actionSelectSimilar } from "./actionSelectSimilar";
25	+import {
26	+  actionApplySelectSimilar,
27	+  actionSelectSimilar,
28	+  getSimilarityCriteria,
29	+} from "./actionSelectSimilar";
30	+
31	+import type { SimilarityCriteria } from "./actionSelectSimilar";
32	 
33	 const { h } = window;
34	 const mouse = new Pointer("mouse");
35	@@ -43,7 +49,17 @@ const select = (...ids: string[]) =>
36	     h.app.scene.getNonDeletedElements().filter((el) => ids.includes(el.id)),
37	   );
38	 
39	-const run = () => API.executeAction(actionSelectSimilar);
40	+const run = (criteria: SimilarityCriteria | null = null) =>
41	+  API.executeAction(actionApplySelectSimilar, criteria);
42	+
43	+const only = (...names: (keyof SimilarityCriteria)[]) => ({
44	+  kind: names.includes("kind"),
45	+  strokeColor: names.includes("strokeColor"),
46	+  backgroundColor: names.includes("backgroundColor"),
47	+  fontFamily: names.includes("fontFamily"),
48	+});
49	+
50	+const ALL = only("kind", "strokeColor", "backgroundColor", "fontFamily");
51	 
52	 const selectedIds = () =>
53	   Object.keys(h.state.selectedElementIds)
54	@@ -52,6 +68,7 @@ const selectedIds = () =>
55	 
56	 describe("actionSelectSimilar", () => {
57	   beforeEach(async () => {
58	+    localStorage.clear();
59	     await render(<Excalidraw handleKeyboardGlobally />);
60	   });
61	 
62	@@ -134,6 +151,38 @@ descri
... [41518 more characters]
````
</details>

**3. Bash** 
````
cd /work/review; sed -n 1,700p B.patch
````
<details><summary>result, 23807 chars</summary>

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
... [21307 more characters]
````
</details>

**4. Bash** 
````
cd /work/review; sed -n 700,1500p B.patch
````
<details><summary>result, 23773 chars</summary>

````
-        "keyTest": [Function],
         "label": "labels.selectSimilar",
-        "name": "selectSimilar",
+        "name": "openSelectSimilar",
         "perform": [Function],
         "predicate": [Function],
-        "trackEvent": {
-          "category": "canvas",
-        },
+        "trackEvent": false,
         "viewMode": false,
       },
       {
@@ -12120,6 +12159,12 @@ exports[`contextMenu element > shows context menu for element > [end of test] ap
   "scrollY": 0,
   "scrolledOutside": false,
   "searchMatches": null,
+  "selectSimilarCriteria": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id1": true,
   },
diff --git a/packages/excalidraw/tests/__snapshots__/history.test.tsx.snap b/packages/excalidraw/tests/__snapshots__/history.test.tsx.snap
index 0d18237..4d1b270 100644
--- a/packages/excalidraw/tests/__snapshots__/history.test.tsx.snap
+++ b/packages/excalidraw/tests/__snapshots__/history.test.tsx.snap
@@ -102,6 +102,12 @@ exports[`history > multiplayer undo/redo > conflicts in arrows and their bindabl
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarCriteria": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id4": true,
   },
@@ -757,6 +763,12 @@ exports[`history > multiplayer undo/redo > conflicts in arrows and their bindabl
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarCriteria": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id4": true,
   },
@@ -1340,6 +1352,12 @@ exports[`history > multiplayer undo/redo > conflicts in arrows and their bindabl
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarCriteria": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {},
   "selectedElementsAreBeingDragged": false,
   "selectedGroupIds": {},
@@ -1720,6 +1738,12 @@ exports[`history > multiplayer undo/redo > conflicts in arrows and their bindabl
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarCriteria": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {},
   "selectedElementsAreBeingDragged": false
... [21273 more characters]
````
</details>

**5. Bash** 
````
cd /work/review; sed -n 1500,2335p B.patch
````
<details><summary>result, 26106 chars</summary>

````
   "searchMatches": null,
+  "selectSimilarCriteria": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id0": true,
   },
@@ -21272,6 +21632,12 @@ exports[`history > singleplayer undo/redo > should support bidirectional binding
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarCriteria": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id0": true,
     "id2": true,
@@ -22067,6 +22433,12 @@ exports[`history > singleplayer undo/redo > should support changes in elements'
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarCriteria": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id0": true,
     "id6": true,
@@ -22569,6 +22941,12 @@ exports[`history > singleplayer undo/redo > should support duplication of groups
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarCriteria": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id24": true,
     "id26": true,
@@ -23106,6 +23484,12 @@ exports[`history > singleplayer undo/redo > should support element creation, del
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarCriteria": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {},
   "selectedElementsAreBeingDragged": false,
   "selectedGroupIds": {},
@@ -23587,6 +23971,12 @@ exports[`history > singleplayer undo/redo > should support linear element creati
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarCriteria": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id0": true,
   },
diff --git a/packages/excalidraw/tests/__snapshots__/regressionTests.test.tsx.snap b/packages/excalidraw/tests/__snapshots__/regressionTests.test.tsx.snap
index 244fa9e..372d64c 100644
--- a/packages/excalidraw/tests/__snapshots__/regressionTests.test.tsx.snap
+++ b/packages/excalidraw/tests/__snapshots__/regressionTests.test.tsx.snap
@@ -106,6 +106,12 @@ exports[`given element A and group of elements B and given both are selected 
... [23606 more characters]
````
</details>

**6. Bash** 
````
cd /work/review; sed -n 1,600p C.patch
````
<details><summary>result, 20825 chars</summary>

````
diff --git a/packages/excalidraw/actions/actionCanvas.tsx b/packages/excalidraw/actions/actionCanvas.tsx
index c5358df..ef6593a 100644
--- a/packages/excalidraw/actions/actionCanvas.tsx
+++ b/packages/excalidraw/actions/actionCanvas.tsx
@@ -113,6 +113,7 @@ export const actionClearCanvas = register({
         stats: appState.stats,
         colorTopPicks: appState.colorTopPicks,
         fontTopPicks: appState.fontTopPicks,
+        selectSimilarBy: appState.selectSimilarBy,
         activeTool:
           appState.activeTool.type === "image"
             ? {
diff --git a/packages/excalidraw/actions/actionSelectSimilar.test.tsx b/packages/excalidraw/actions/actionSelectSimilar.test.tsx
index 09e5ee9..aaab6e9 100644
--- a/packages/excalidraw/actions/actionSelectSimilar.test.tsx
+++ b/packages/excalidraw/actions/actionSelectSimilar.test.tsx
@@ -12,7 +12,7 @@ import { API } from "../tests/helpers/api";
 import { Keyboard, Pointer } from "../tests/helpers/ui";
 import { act, render } from "../tests/test-utils";
 
-import { actionSelectSimilar } from "./actionSelectSimilar";
+import { actionSelectSimilarDirectly } from "./actionSelectSimilar";
 
 const { h } = window;
 const mouse = new Pointer("mouse");
@@ -43,7 +43,7 @@ const select = (...ids: string[]) =>
     h.app.scene.getNonDeletedElements().filter((el) => ids.includes(el.id)),
   );
 
-const run = () => API.executeAction(actionSelectSimilar);
+const run = () => API.executeAction(actionSelectSimilarDirectly);
 
 const selectedIds = () =>
   Object.keys(h.state.selectedElementIds)
@@ -119,6 +119,77 @@ describe("actionSelectSimilar", () => {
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
+      rect("rect"),
+      rect("rectBlue", { strokeColor: "#0000ff" }),
+      rect("rectGreen", { backgroundColor: "#00ff00" }),
+      API.createElement({
+        type: "diamond",
+        id: "diamond",
+        strokeColor: "#ff0000",
+        backgroundColor: "transparent",
+      }),
+      text("text", { strokeColor: "#ff0000" }),
+      text("textFont", { strokeColor: "#0000ff", fontFamily: 1 }),
+      text("textSameFont", {
+        strokeColor: "#0000ff",
+        backgroundColor: "#00ff00",
+      }),
+    ];
+    const similarTo = (
+      reference: string,
+      by: Partial<typeof none>,
+    )
... [18325 more characters]
````
</details>

**7. Bash** 
````
cd /work/review; sed -n 600,1400p C.patch
````
<details><summary>result, 23580 chars</summary>

````
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id0": true,
     "id3": true,
@@ -8297,6 +8336,12 @@ exports[`contextMenu element > shows context menu for canvas > [end of test] app
   "scrollY": 0,
   "scrolledOutside": false,
   "searchMatches": null,
+  "selectSimilarBy": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {},
   "selectedElementsAreBeingDragged": false,
   "selectedGroupIds": {},
@@ -8539,7 +8584,6 @@ exports[`contextMenu element > shows context menu for element > [end of test] ap
             />
           </g>
         </svg>,
-        "keyTest": [Function],
         "label": "labels.selectSimilar",
         "name": "selectSimilar",
         "perform": [Function],
@@ -10210,6 +10254,12 @@ exports[`contextMenu element > shows context menu for element > [end of test] ap
   "scrollY": 0,
   "scrolledOutside": true,
   "searchMatches": null,
+  "selectSimilarBy": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id0": true,
   },
@@ -10446,7 +10496,6 @@ exports[`contextMenu element > shows context menu for element > [end of test] ap
             />
           </g>
         </svg>,
-        "keyTest": [Function],
         "label": "labels.selectSimilar",
         "name": "selectSimilar",
         "perform": [Function],
@@ -12120,6 +12169,12 @@ exports[`contextMenu element > shows context menu for element > [end of test] ap
   "scrollY": 0,
   "scrolledOutside": false,
   "searchMatches": null,
+  "selectSimilarBy": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id1": true,
   },
diff --git a/packages/excalidraw/tests/__snapshots__/history.test.tsx.snap b/packages/excalidraw/tests/__snapshots__/history.test.tsx.snap
index 0d18237..a37b701 100644
--- a/packages/excalidraw/tests/__snapshots__/history.test.tsx.snap
+++ b/packages/excalidraw/tests/__snapshots__/history.test.tsx.snap
@@ -102,6 +102,12 @@ exports[`history > multiplayer undo/redo > conflicts in arrows and their bindabl
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarBy": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id4": true,
   },
@@ -757,6 +763,12 @@ exports[`history > multipl
... [21080 more characters]
````
</details>

**8. Bash** 
````
cd /work/review; sed -n 1400,2311p C.patch
````
<details><summary>result, 27829 chars</summary>

````
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id13": true,
   },
@@ -19150,6 +19492,12 @@ exports[`history > singleplayer undo/redo > should support bidirectional binding
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarBy": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id13": true,
   },
@@ -19823,6 +20171,12 @@ exports[`history > singleplayer undo/redo > should support bidirectional binding
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarBy": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id13": true,
   },
@@ -20494,6 +20848,12 @@ exports[`history > singleplayer undo/redo > should support bidirectional binding
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarBy": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id0": true,
   },
@@ -21272,6 +21632,12 @@ exports[`history > singleplayer undo/redo > should support bidirectional binding
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarBy": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id0": true,
     "id2": true,
@@ -22067,6 +22433,12 @@ exports[`history > singleplayer undo/redo > should support changes in elements'
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarBy": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id0": true,
     "id6": true,
@@ -22569,6 +22941,12 @@ exports[`history > singleplayer undo/redo > should support duplication of groups
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarBy": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
   "selectedElementIds": {
     "id24": true,
     "id26": true,
@@ -23106,6 +23484,12 @@ exports[`history > singleplayer undo/redo > should support element creation, del
   "scrollX": 0,
   "scrollY": 0,
   "searchMatches": null,
+  "selectSimilarBy": {
+    "backgroundColor": true,
+    "fontFamily": true,
+    "kind": true,
+    "strokeColor": true,
+  },
... [25329 more characters]
````
</details>

**9. Bash** 
````
cd /work/review/start/packages/excalidraw; cat data/EditorLocalStorage.ts; grep -n "resetScene\b\|private resetScene\|resetScene = " -r components actions ../../excalidraw-app --include=*.ts* | grep -v test | head -20; sed -n '/^export const restoreAppState/,+70p' data/restore.ts; grep -n "getDefaultAppState" -r ../../excalidraw-app components actions data | grep -v test
````
<details><summary>result, 5532 chars</summary>

````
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
components/App.tsx:728:      resetScene: this.resetScene,
components/App.tsx:3555:  private resetScene = withBatchedUpdates(
../../excalidraw-app/collab/Collab.tsx:696:      this.excalidrawAPI.resetScene();
../../excalidraw-app/collab/Collab.tsx:980:      this.excalidrawAPI.resetScene();
export const restoreAppState = (
  appState: ImportedDataState["appState"],
  localAppState: Partial<AppState> | null | undefined,
): RestoredAppState => {
  appState = appState || {};
  const defaultAppState = getDefaultAppState();
  const nextAppState = {} as typeof defaultAppState;

  // first, migrate all legacy AppState properties to new ones. We do it
  // in one go before migrate the rest of the properties in case the new ones
  // depend on checking any other key (i.e. they are coupled)
  for (const legacyKey of Object.keys(
    LegacyAppStateMigrations,
  ) as (keyof typeof LegacyAppStateMigrations)[]) {
    if (legacyKey in appState) {
      const [nextKey, nextValue] = LegacyAppStateMigrations[legacyKey](
        appState,
        defaultAppState,
      );
      (nextAppState as any)[nextKey] = nextValue;
    }
  }

  for (const [key,
... [3032 more characters]
````
</details>

**10. Bash** 
````
cd /work/review/start/packages/excalidraw; cat components/Dialog.tsx components/CheckboxItem.tsx components/DialogActionButton.tsx; sed -n 1,90p components/Modal.tsx; grep -n "executeAction\b" -A40 actions/manager.tsx | head -60; grep -n "handleKeyboardGlobally\|onKeyDown = withBatchedUpdates\|openDialog" components/App.tsx | head -30
````
<details><summary>result, 10960 chars</summary>

````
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
  autofocus?: boolean | "dialog";
  closeOnClickOutside?: boolean;
  /** phones always show the button */
  showCloseButton?: boolean;
}

function getDialogSize(size: DialogSize): number {
  if (size && typeof size === "number") {
    return size;
  }

  switch (size) {
    case "small":
      return 550;
    case "wide":
      return 1024;
    case "regular":
    default:
      return 800;
  }
}

export const Dialog = (props: DialogProps) => {
  const [islandNode, setIslandNode] = useCallbackRefState<HTMLDivElement>();
  const [lastActiveElement] = useState(document.activeElement);
  const { id } = useExcalidrawContainer();
  const isFullscreen = useEditorInterface().formFactor === "phone";

  useEffect(() => {
    if (!islandNode) {
      return;
    }

    // the modal's content, which can be focused, too
    const container = islandNode.parentElement!;
    const focusableElements = queryFocusableElements(islandNode);

    setTimeout(() => {
      if (props.autofocus === "dialog") {
        container.focus();
      } else if (focusableElements.length > 0 && props.autofocus !== false) {
        // If there's an element other than close, focus it.
        (focusableElements[1] || focusableElements[0]).focus();
      }
    });

    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key === KEYS.TAB) {
        const focusableElements = queryFocusableElements(islandNode);
        const { activeElement } = document;
        const currentIndex = focusableElements.findIndex(
          (element) => element === activeElement,
        );
... [8460 more characters]
````
</details>

**11. Bash** 
````
cd /work/review/start; sed -n '/private onKeyDown = /,+90p' packages/excalidraw/components/App.tsx; grep -n "syncActionResult = " -A50 packages/excalidraw/components/App.tsx; grep -n "openDialog" -r packages/excalidraw/components/CommandPalette/CommandPalette.tsx | head; ls -d */
````
<details><summary>result, 5491 chars</summary>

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
... [2991 more characters]
````
</details>

**12. Bash** 
````
cd /work/review; for x in B C; do echo == $x; grep -n "autofocus\|onKeyDown\|stopPropagation" $x/packages/excalidraw/components/SelectSimilarDialog.tsx; grep -n -A14 "private resetScene" $x/packages/excalidraw/components/App.tsx; done; grep -n "stopPropagation\|<Dialog$" A/packages/excalidraw/components/SelectSimilarDialog.tsx; grep -n "trackEvent" A/packages/excalidraw/actions/actionSelectSimilar.ts C/packages/excalidraw/actions/actionSelectSimilar.ts; grep -n -B6 -A4 "resetScene()" start/excalidraw-app/collab/Collab.tsx; grep -n "selectSimilar" B/packages/excalidraw/appState.ts
````
<details><summary>result, 2784 chars</summary>

````
== B
56:      autofocus="dialog"
3555:  private resetScene = withBatchedUpdates(
3556-    (opts?: { resetLoadingState: boolean }) => {
3557-      this.elementRenderOverrides = new Map();
3558-      this.elementRenderOffsets = new Map();
3559-      this.remoteTransforms.reset();
3560-      this.scene.replaceAllElements([]);
3561-      this.setState((state) => ({
3562-        ...getDefaultAppState(this.ownerWindow),
3563-        isLoading: opts?.resetLoadingState ? false : state.isLoading,
3564-        theme: this.state.theme,
3565-      }));
3566-      this.resetStore();
3567-      this.resetHistory();
3568-    },
3569-  );
== C
57:      autofocus="dialog"
63:        onKeyDown={(event) => {
65:            event.stopPropagation();
3555:  private resetScene = withBatchedUpdates(
3556-    (opts?: { resetLoadingState: boolean }) => {
3557-      this.elementRenderOverrides = new Map();
3558-      this.elementRenderOffsets = new Map();
3559-      this.remoteTransforms.reset();
3560-      this.scene.replaceAllElements([]);
3561-      this.setState((state) => ({
3562-        ...getDefaultAppState(this.ownerWindow),
3563-        isLoading: opts?.resetLoadingState ? false : state.isLoading,
3564-        theme: this.state.theme,
3565-        selectSimilarBy: state.selectSimilarBy,
3566-      }));
3567-      this.resetStore();
3568-      this.resetHistory();
3569-    },
59:    <div onKeyDown={(event) => event.stopPropagation()}>
60:      <Dialog
A/packages/excalidraw/actions/actionSelectSimilar.ts:114:  trackEvent: { category: "canvas" },
A/packages/excalidraw/actions/actionSelectSimilar.ts:133:  trackEvent: { category: "canvas" },
C/packages/excalidraw/actions/actionSelectSimilar.ts:63:  trackEvent: { category: "canvas" },
C/packages/excalidraw/actions/actionSelectSimilar.ts:83:  trackEvent: { category: "canvas" },
690-      this.setErrorDialog(error.message);
691-      return null;
692-    }
693-
694-    if (existingRoomLinkData) {
695-      // when joining existing room, don't merge it with current scene data
696:      this.excalidrawAPI.resetScene();
697-    } else {
698-      const elements = this.excalidrawAPI.getSceneElements().map((element) => {
699-        if (isImageElement(element) && element.status === "saved") {
700-          return newElementWith(element, { status: "pending" });
--
974-      this.portal.socket.off(
975-        "connect_error",
976-        this.fallbackInitializationHandler,
977-      );
978-    }
979-    if (fetchScene && roomLinkData && 
... [284 more characters]
````
</details>

**13. Bash** 
````
cd /work/review; python3 -I - <<'E'
import json
S=lambda c,f,cl,t,o:dict(correctness=c,fit=f,clarity=cl,tests=t,overall=o)
F=lambda a,s,w,wh:dict(alternative=a,severity=s,what=w,where=wh)
P="packages/excalidraw/"
r={"ranking":["A","C","B"],
"scores":{"A":S(9,7,8,9,8),"C":S(8,8,8,8,8),"B":S(6,7,8,7,6)},
"findings":[
F("B","major","resetScene does not carry selectSimilarCriteria over, so the remembered choice reverts to all four. excalidraw-app calls resetScene when joining or loading a collaboration room (Collab.tsx:696, 980). Only clear canvas preserves it.",P+"components/App.tsx:3561-3565"),
F("B","minor","The persisted criteria are not validated on restore. A partial or malformed object is used as-is, so missing keys silently count as unticked.",P+"appState.ts:156"),
F("B","minor","Unrelated 'specgraph/' entries added to the lint and format ignore files.",".eslintignore:13, .prettierignore:1"),
F("B","minor","Ctrl/Cmd shortcuts (Ctrl+A, Ctrl+D, Ctrl+Alt+A) still act on the canvas behind the open dialog. This follows App's existing dialog guard.",P+"components/SelectSimilarDialog.tsx:56"),
F("B","minor","The reload guarantee depends on the host persisting appState. An embed that does not loses the choice.",P+"appState.ts:327"),
F("C","minor","The key guard wraps only the dialog's children, but autofocus='dialog' focuses .Modal__content above that wrapper. Ctrl+A, Ctrl+D or Ctrl+Alt+A pressed right after opening still reach the editor, despite the comment saying they are kept away.",P+"components/SelectSimilarDialog.tsx:57-67"),
F("C","minor","The reload guarantee depends on the host persisting appState. An embed that does not loses the choice.",P+"appState.ts:354"),
F("C","minor","Both the opener and the direct action are tracked, so one dialog-driven selection is counted twice. The shortcut is also now tracked under a new name.",P+"actions/actionSelectSimilar.ts:63,83"),
F("A","minor","The dialog uses default autofocus, which on non-phone layouts focuses the second checkbox (Stroke color) and makes it look singled out.",P+"components/SelectSimilarDialog.tsx:60"),
F("A","minor","The wrapper stops every key, including Ctrl/Cmd+S, which then falls through to the browser's save-page. This departs from how other dialogs behave.",P+"components/SelectSimilarDialog.tsx:59"),
F("A","minor","The preference lives in its own localStorage key, unlike other user choices such as top picks, which are kept in appState. Hosts cannot read or control it through appState.",P+"actions/actionSelectSimilar.ts:42-67"),
F("A","minor","Both the opener and the apply action are tracked (double count). executeAction(actionSelectSimilar) now only opens the dialog, and the shortcut is tracked under a new name.",P+"actions/actionSelectSimilar.ts:114,133")],
"close_call":True,
"why":"All three implement the matching rules the same way and meet the main behaviour. A meets the remember-after-reload requirement in any embed, survives scene resets without extra code, avoids snapsho
... [475 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I've written `result.json` and checked that it parses. I compared the three patches by reading them; nothing was run.

I ranked them A, C, B, and it's a close call between A and C. A remembers the choice in any embed and has the most thorough tests, while C follows the `appState` preference pattern more closely but relies on the host to persist it and lets Ctrl shortcuts through right after the dialog opens. B comes last mainly because `resetScene`, which the app calls when joining a collaboration room, resets the remembered choice to all four.
