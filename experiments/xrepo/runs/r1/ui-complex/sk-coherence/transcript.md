# ui-complex / sk-coherence


**1. Bash** 
````
cd /work/excalidraw; cat .claude/skills/ursus-coherence/SKILL.md; ls /opt/ursus/docs specgraph /work/handoff; git status --short | head; git log --oneline 016045a8..HEAD
````
<details><summary>result, 4763 chars</summary>

````
---
name: ursus-coherence
description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
---

# Is the change coherent with the spec?

Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Read-only; report, do not edit.

1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, and any ids named in the changed tests. With none, say so: a behaviour change with no node is a finding.
2. **Context.** `ursus context ID` for each touched node; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding.
3. **Judge**, per touched node and for the diff as a whole:
    - `stale-node`: the code now does something the node contradicts or no longer states.
    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
    - `code-beyond-spec`: the code does more than the nodes allow.
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (a string grep, a file-exists check, a test filter or name that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`, `playwright test --list -g T`), a renamed test). Judge each touched node's verification by reading what it runs against the code and, for a node the code change claims to implement, by the before/after check (docs `minimalism.md#2-executable-verification`): with the source files reverted to `HEAD^` and the new tests kept, the verification must fail; and by a mutation check for each property the node states (whole words, ordering, a bound, case rules): change the one line of new code that implements that property, run the verification (it must fail), restore; this is the only place verification quality is checked.
    - `unreviewed-affected`: a node listed by `ursus affected` that the change leaves stale or never looked at.
    - `unrelated-spec-edit`: a graph edit that does not correspond to the code change.
4. **Evidence only.** Keep a finding only if you confirmed it: a command you ran and its output, or a file:line that contradicts a node's text. Drop
... [2263 more characters]
````
</details>

**2. Bash** 
````
cd /work/excalidraw; git status --porcelain | grep -v '^ M .pnpm-store' | head; git status --porcelain | wc -l; git diff --stat 016045a8..HEAD; git log --format='%h %B' 016045a8..HEAD; cat /opt/ursus/docs/minimalism.md; ursus --help
````
<details><summary>result, 8936 chars</summary>

````
754
 packages/common/src/colors.test.ts                 |  12 +
 packages/common/src/colors.ts                      |  18 +
 packages/common/src/keys.ts                        |   1 +
 packages/excalidraw/actions/actionSelectAll.ts     |   4 +-
 .../actions/actionSelectSimilar.test.tsx           | 311 ++++++++++++++++
 packages/excalidraw/actions/actionSelectSimilar.ts | 131 +++++++
 packages/excalidraw/actions/index.ts               |   1 +
 packages/excalidraw/actions/shortcuts.ts           |   2 +
 packages/excalidraw/actions/types.ts               |   1 +
 packages/excalidraw/components/App.contextMenu.tsx |   2 +
 .../components/CommandPalette/CommandPalette.tsx   |   1 +
 packages/excalidraw/components/HelpDialog.tsx      |   4 +
 packages/excalidraw/locales/en.json                |   4 +
 .../tests/__snapshots__/contextmenu.test.tsx.snap  | 410 +++++++++++++++++++++
 packages/excalidraw/tests/contextmenu.test.tsx     |   3 +
 .../tests/selectSimilarEntryPoints.test.tsx        | 167 +++++++++
 16 files changed, 1071 insertions(+), 1 deletion(-)
ad13cac4 feat: add selectSimilar entry points (SIM-06..SIM-09, DEC-SIM-KEYS)

Offer "Select similar" in the element context menu, the command palette,
on Ctrl/Cmd+Alt+A and in the help dialog. selectAll now ignores the
shortcut when Alt is held, so the two don't cancel each other.

Open decisions:
- Command palette position: before selectAllElementsInFrame, as in the context menu; alternative: next to selectAll (SIM-07).

f0600e2b feat: add selectSimilar action (SIM-01..SIM-05)

Adds the `selectSimilar` editor action: matching by type, colours and
font family, limited to the edited group or common frame, group-aware
selection, result toast, undo, and availability. Entry points (context
menu, command palette, shortcut, help dialog) are not part of this unit.

Open decisions:
- A lone line left after locked group members are filtered out gets no line editor; alternative: recompute the editor after filtering (DEC-SIM-SELECT).
- Matches inside a selected frame are left out, as the selection helper does; alternative: deselect the frame to add them (SIM-01, DEC-SIM-SELECT).
- Bound text is ignored when deciding whether anything new would be selected; alternative: count it as new (SIM-03).
... [6436 more characters]
````
</details>

**3. Bash** 
````
cd /work/excalidraw; git diff 016045a8..HEAD -- . ':!*.snap'
````
<details><summary>result, 27627 chars</summary>

````
diff --git a/packages/common/src/colors.test.ts b/packages/common/src/colors.test.ts
index 5c7c1a88..1cb321fb 100644
--- a/packages/common/src/colors.test.ts
+++ b/packages/common/src/colors.test.ts
@@ -1,5 +1,6 @@
 import {
   applyDarkModeFilter,
+  areColorsEqual,
   COLOR_PALETTE,
   getMostReadableColor,
   removeDarkModeFilter,
@@ -243,3 +244,14 @@ describe("getMostReadableColor", () => {
     expect(getMostReadableColor("#6965db", colors)).toBe("#ffffff");
   });
 });
+
+describe("areColorsEqual", () => {
+  it("compares RGBA values, not strings", () => {
+    expect(areColorsEqual("#FF0000", "#f00")).toBe(true);
+    expect(areColorsEqual("red", "#ff0000")).toBe(true);
+    expect(areColorsEqual("transparent", "#ff000000")).toBe(true);
+    expect(areColorsEqual("#ff000080", "#ff0000")).toBe(false);
+    expect(areColorsEqual("Not-A-Color", "not-a-color")).toBe(true);
+    expect(areColorsEqual("not-a-color", "#000000")).toBe(false);
+  });
+});
diff --git a/packages/common/src/colors.ts b/packages/common/src/colors.ts
index 5e01769c..14dcb5e4 100644
--- a/packages/common/src/colors.ts
+++ b/packages/common/src/colors.ts
@@ -401,6 +401,24 @@ export const isOpaqueColor = (color: string) => {
   return tinycolor(color).getAlpha() === 1;
 };
 
+/**
+ * Whether two colors denote the same RGBA value ("#f00" equals "red", and all
+ * fully transparent colors are equal). Unparseable strings are compared
+ * case-insensitively.
+ */
+export const areColorsEqual = (first: string, second: string): boolean => {
+  const toComparable = (color: string) => {
+    const tc = tinycolor(color);
+    if (!tc.isValid()) {
+      return color.toLowerCase();
+    }
+    const { r, g, b, a } = tc.toRgb();
+    return a === 0 ? "transparent" : `${r},${g},${b},${a}`;
+  };
+
+  return toComparable(first) === toComparable(second);
+};
+
 // -----------------------------------------------------------------------------
 // color contract helpers
 // -----------------------------------------------------------------------------
diff --git a/packages/common/src/keys.ts b/packages/common/src/keys.ts
index 95971432..59af8d66 100644
--- a/packages/common/src/keys.ts
+++ b/packages/common/src/keys.ts
@@ -17,6 +17,7 @@ export const CODES = {
   QUOTE: "Quote",
   ZERO: "Digit0",
   SLASH: "Slash",
+  A: "KeyA",
   C: "KeyC",
   D: "KeyD",
   H: "KeyH",
diff --git a/packages/excalidraw/actions/actionSelectAll.ts b/packages/excalidraw/actions/actionSelectAll.ts
index a0660e40..a75ea95
... [25127 more characters]
````
</details>

**4. Bash** 
````
cd /work/excalidraw; cat specgraph/graph.json | head -c 3000; ls specgraph/nodes; ursus search SIM; ursus check --strict; ursus sync --help
````
<details><summary>result, 3116 chars</summary>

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
ok: 0 error(s), 0 warning(s)
Fail when a commit chan
... [616 more characters]
````
</details>

**5. Bash** 
````
cd /work/excalidraw; for i in SIM POL-SIM-CONV DOM-SIM-MATCH DEC-SIM-SELECT DEC-SIM-KEYS SIM-0{1..9}; do echo "=== $i"; cat specgraph/nodes/*/$i.json; done
````
<details><summary>result, 18820 chars</summary>

````
=== SIM
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SIM",
  "type": "feature",
  "title": "Select similar elements",
  "description": "A 'Select similar' action in the Excalidraw editor (packages/excalidraw) that extends the selection to every element that looks like a selected one, so that e.g. all red boxes can be restyled at once.",
  "links": {
    "contains": ["SIM-01", "SIM-02", "SIM-03", "SIM-04", "SIM-05", "SIM-06", "SIM-07", "SIM-08", "SIM-09"]
  }
}
=== POL-SIM-CONV
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-SIM-CONV",
  "type": "policy",
  "title": "Repository conventions for the selectSimilar action",
  "statement": "The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.",
  "severity": "hard",
  "verification": ["pnpm test:typecheck", "pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components"],
  "constraints": [
    "Define `actionSelectSimilar` with `register()` in packages/excalidraw/actions/actionSelectSimilar.ts, export it from actions/index.ts, and add \"selectSimilar\" to the `ActionName` union in actions/types.ts. Label `labels.selectSimilar`, icon `selectAllIcon` (no new icon), trackEvent { category: \"canvas\" }.",
    "All texts go through `t()` with keys added to packages/excalidraw/locales/en.json only; other locale files are not edited. Exact English: labels.selectSimilar = \"Select similar\"; toast.selectSimilar_one = \"1 element selected\"; toast.selectSimilar_many = \"{{count}} elements selected\"; toast.noSimilarElements = \"No similar elements\". `t()` has no plural support, hence two keys.",
    "Test notes: render <Excalidraw handleKeyboardGlobally />, use API.createElement/API.setElements and API.executeAction (tests/helpers/api.ts). Tests run as non-macOS, so Ctrl/Cmd is ctrlKey."
  ],
  "links": {
    "constrains": ["SIM"]
  }
}
=== DOM-SIM-MATCH
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DOM-SIM-MATCH",
  "type": "domain",
  "title": "Which elements count as similar",
  "statement": "An element is similar to a reference element when both have the same `type` and the same stroke colour, and additionally: for type `text` the same `fontFamily` (backgroundColor ignored), for every other type the same backgroundColor. A candidate is picked if it is similar to ANY one of the references
... [16320 more characters]
````
</details>

**6. Bash** 
````
cd /work/excalidraw; for i in SIM-01 SIM-09 ; do echo "=== $i"; ursus context $i; done; for i in SIM POL-SIM-CONV DOM-SIM-MATCH DEC-SIM-SELECT DEC-SIM-KEYS SIM-0{1..9}; do echo "== affected $i: $(ursus affected $i | tr '\n' ' ')"; done; ursus sync --code packages 016045a8..HEAD; echo $?
````
<details><summary>result, 7253 chars</summary>

````
=== SIM-01
# SIM-01 [behavior]: Extend the selection to similar elements

{
  "expectation": "When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.",
  "verification": "Add test 'extends the selection to similar elements' to packages/excalidraw/actions/actionSelectSimilar.test.tsx and run `pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx` (all pass). The test asserts: after selecting one of several lookalikes and executing the action, selectedElementIds holds exactly the original and the lookalikes, and the elements are unchanged.",
  "constraints": [
    "A similar element that belongs to a group brings its whole group, as clicking it would, even if other members do not match or lie outside the searched frame. Members that are locked or deleted are still left out.",
    "Only the selection (and the toast, SIM-03) changes: no element is modified, and the active tool stays as it is."
  ]
}

## Effective constraints (5)
- own: A similar element that belongs to a group brings its whole group, as clicking it would, even if other members do not match or lie outside the searched frame. Members that are locked or deleted are still left out.
- own: Only the selection (and the toast, SIM-03) changes: no element is modified, and the active tool stays as it is.
- POL-SIM-CONV (Repository conventions for the selectSimilar action) [inherited]: The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.
- DOM-SIM-MATCH (Which elements count as similar) [direct]: An element is similar to a reference element when both have the same `type` and the same stroke colour, and additionally: for type `text` the same `fontFamily` (backgroundColor ignored), for every other type the same backgroundColor. A candidate is picked if it is similar to ANY one of the references (not to a mix of them).
- DEC-SIM-SELECT (Build the resulting selection with getSelectionStateForElements) [direct]: The action computes the matching elements, then derives the new selection state with `getSelectionStateForElements(targets, nonDeletedElements, appState)` from packages/excalidraw/components/App.selection.ts (as actionFrame and actionDuplicateSelection do), where targets are the currently selected elements (minus locked ones) plus the matches. Locked elements are remo
... [4753 more characters]
````
</details>

**7. Bash** 
````
cd /work/excalidraw; cat packages/excalidraw/components/App.selection.ts | grep -n -A75 'getSelectionStateForElements = '; grep -n -B3 -A30 'export const getCommonFrameId\|export const getSelectedElements' packages/element/src/{frame,selection}.ts; cat packages/excalidraw/actions/actionSelectAll.ts
````
<details><summary>result, 9569 chars</summary>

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
... [7069 more characters]
````
</details>

**8. Bash** 
````
cd /work/excalidraw; git status --porcelain | grep -v '\.pnpm-store'; git status --porcelain | sha1sum
CI=true timeout 500 pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx packages/excalidraw/tests/contextmenu.test.tsx packages/common/src/colors.test.ts 2>&1 | tail -15
pnpm test:typecheck 2>&1 | tail -5; echo tc=$?
pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components 2>&1 | tail -5; echo lint=${PIPESTATUS[0]}
````
<details><summary>result, 1577 chars</summary>

````
58a9abc4b90b84a899f71d1ec4d051db8935b9a2  -
   [33m[2m✓[22m[39m contextMenu element[2m > [22mshows context menu for canvas [33m1381[2mms[22m[39m
   [33m[2m✓[22m[39m contextMenu element[2m > [22mshows context menu for element [33m1737[2mms[22m[39m
   [33m[2m✓[22m[39m contextMenu element[2m > [22mshows context menu for element [33m1621[2mms[22m[39m
   [33m[2m✓[22m[39m contextMenu element[2m > [22mshows 'Group selection' in context menu for multiple selected elements [33m2124[2mms[22m[39m
   [33m[2m✓[22m[39m contextMenu element[2m > [22mshows 'Ungroup selection' in context menu for group inside selected elements [33m1162[2mms[22m[39m
   [33m[2m✓[22m[39m contextMenu element[2m > [22mselecting 'Copy styles' in context menu copies styles [33m1153[2mms[22m[39m
   [33m[2m✓[22m[39m contextMenu element[2m > [22mselecting 'Add to library' in context menu adds element to library [33m468[2mms[22m[39m
   [33m[2m✓[22m[39m contextMenu element[2m > [22mselecting 'Send backward' in context menu sends element backward [33m486[2mms[22m[39m
   [33m[2m✓[22m[39m contextMenu element[2m > [22mselecting 'Bring to front' in context menu brings element to front [33m515[2mms[22m[39m

[2m Test Files [22m [1m[32m4 passed[39m[22m[90m (4)[39m
[2m      Tests [22m [1m[32m64 passed[39m[22m[90m (64)[39m
[2m   Start at [22m 13:05:14
[2m   Duration [22m 35.50s[2m (transform 14.97s, setup 4.61s, collect 57.32s, tests 27.97s, environment 5.28s, prepare 1.09s)[22m

$ tsc
tc=0
lint=0
````
</details>

All the tests, the typecheck and the lint pass. Next I'm running the before/after and mutation checks on the node verifications, restoring the source afterwards.


**9. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/mutate.py <<'EOF'
import subprocess,os
os.chdir('/work/excalidraw')
P='packages/excalidraw/'
A=P+'actions/actionSelectSimilar.ts'
C='packages/common/src/colors.ts'
T1=P+'actions/actionSelectSimilar.test.tsx'; T2=P+'tests/selectSimilarEntryPoints.test.tsx'
M=[
('no !shiftKey',A,'    !event.shiftKey &&\n','',T2),
('selectAll no !altKey',P+'actions/actionSelectAll.ts',' && !event.altKey','',T2),
('nothing-new IMMEDIATELY',A,'CaptureUpdateAction.EVENTUALLY','CaptureUpdateAction.IMMEDIATELY',T1),
('locked candidate allowed',A,'        !element.locked &&\n','',T1),
('frame candidate allowed',A,'        !isFrameLikeElement(element) &&\n','',T1),
('bound candidate allowed',A,'        !isBoundToContainer(element) &&\n','',T1),
('bound ref allowed',A,'      (element) => !isBoundToContainer(element),\n    );\n    const references','      (element) => true,\n    );\n    const references',T1),
('deleted candidate',A,'const matches = nonDeletedElements.filter','const matches = elements.filter',T1),
('no lowercase',C,'return color.toLowerCase();','return color;',T1),
('predicate ignores viewMode',A,'  !appState.viewModeEnabled &&\n','',T1+' '+T2),
('no predicate',A,'  predicate: (elements, appState) => isAvailable(elements, appState),\n','',T1+' '+T2),
('viewMode true',A,'viewMode: false','viewMode: true',T1+' '+T2),
('literal toast',A,'t("toast.noSimilarElements")','"No similar elements"',T1),
]
for name,f,a,b,t in M:
    s=open(f).read(); assert s.count(a)>=1,name
    try:
        open(f,'w').write(s.replace(a,b,1))
        r=subprocess.run('pnpm vitest run '+t,shell=True,capture_output=True,env={**os.environ,'CI':'true'})
        print(name,'->','SURVIVES' if r.returncode==0 else 'caught',flush=True)
    finally: open(f,'w').write(s)
EOF
cd /work/excalidraw; timeout 590 python3 -I /work/handoff/mutate.py; git status --porcelain | grep -v .pnpm-store
echo BEFORE/AFTER; for c in 016045a8; do git diff --name-only $c HEAD | grep -v -e test -e snap; git checkout $c -- $(git diff --name-only --diff-filter=M $c HEAD | grep -v -e test -e snap); mv packages/excalidraw/actions/actionSelectSimilar.ts /work/handoff/a.bak; CI=true pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/contextmenu.test.tsx 2>&1 | grep -E 'Test Files|Tests |FAIL' | head; mv /work/handoff/a.bak packages/excalidraw/actions/actionSelectSimilar.ts; git checkout HEAD -- packages; done; git status --porcelain | grep -v .pnpm-store; git status --porcelain | sha1sum
````
<details><summary>result, 2579 chars</summary>

````
no !shiftKey -> SURVIVES
selectAll no !altKey -> caught
nothing-new IMMEDIATELY -> SURVIVES
locked candidate allowed -> SURVIVES
frame candidate allowed -> SURVIVES
bound candidate allowed -> SURVIVES
bound ref allowed -> SURVIVES
deleted candidate -> SURVIVES
no lowercase -> SURVIVES
predicate ignores viewMode -> caught
no predicate -> caught
viewMode true -> SURVIVES
literal toast -> SURVIVES
BEFORE/AFTER
packages/common/src/colors.ts
packages/common/src/keys.ts
packages/excalidraw/actions/actionSelectAll.ts
packages/excalidraw/actions/actionSelectSimilar.ts
packages/excalidraw/actions/index.ts
packages/excalidraw/actions/shortcuts.ts
packages/excalidraw/actions/types.ts
packages/excalidraw/components/App.contextMenu.tsx
packages/excalidraw/components/CommandPalette/CommandPalette.tsx
packages/excalidraw/components/HelpDialog.tsx
packages/excalidraw/locales/en.json
[31m[1m[7m FAIL [27m[22m[39m packages/excalidraw/actions/actionSelectSimilar.test.tsx[2m [ packages/excalidraw/actions/actionSelectSimilar.test.tsx ][22m
[31m⎯⎯⎯⎯⎯⎯[1m[7m Failed Tests 13 [27m[22m⎯⎯⎯⎯⎯⎯⎯[39m
[31m[1m[7m FAIL [27m[22m[39m packages/excalidraw/tests/contextmenu.test.tsx[2m > [22mcontextMenu element[2m > [22mshows context menu for element
[31m[1m[7m FAIL [27m[22m[39m packages/excalidraw/tests/contextmenu.test.tsx[2m > [22mcontextMenu element[2m > [22mshows context menu for element
[31m[1m[7m FAIL [27m[22m[39m packages/excalidraw/tests/contextmenu.test.tsx[2m > [22mcontextMenu element[2m > [22mshows context menu for element
[31m[1m[7m FAIL [27m[22m[39m packages/excalidraw/tests/contextmenu.test.tsx[2m > [22mcontextMenu element[2m > [22mshows 'Group selection' in context menu for multiple selected elements
[31m[1m[7m FAIL [27m[22m[39m packages/excalidraw/tests/contextmenu.test.tsx[2m > [22mcontextMenu element[2m > [22mshows 'Group selection' in context menu for multiple selected elements
[31m[1m[7m FAIL [27m[22m[39m packages/excalidraw/tests/contextmenu.test.tsx[2m > [22mcontextMenu element[2m > [22mshows 'Ungroup selection' in context menu for group inside selected elements
[31m[1m[7m FAIL [27m[22m[39m packages/excalidraw/tests/contextmenu.test.tsx[2m > [22mcontextMenu element[2m > [22mshows 'Ungroup selection' in context menu for group inside selected elements
[31m[1m[7m FAIL [27m[22m[39m packages/excalidraw/tests/contextmenu.test.tsx[2m > [22mcontextMenu element[2m > [22mselecting 'Copy st
... [79 more characters]
````
</details>

**10. Bash** 
````
cd /work/excalidraw; cat > /work/handoff/m2.py <<'EOF'
exec(open('/work/handoff/mutate.py').read().split('M=[')[0])
exec('''
M=[
('no editing group limit',A,'(!editingGroupId || isElementInGroup(element, editingGroupId)) &&\\n        ','',T1),
('no frame limit',A,'(!commonFrameId || element.frameId === commonFrameId) &&\\n        ','',T1),
('locked not removed',A,'delete selectedElementIds[element.id];','',T1),
('count includes labels',A,'}).filter((element) => !isBoundToContainer(element));\\n\\n    if','});\\n\\n    if',T1),
('no undo capture',A,'captureUpdate: CaptureUpdateAction.IMMEDIATELY','captureUpdate: CaptureUpdateAction.EVENTUALLY',T1),
('no isEditing',A,'  !appState.selectedLinearElement?.isEditing &&\\n','',T1),
('text compares bg',A,'? element.fontFamily === reference.fontFamily','? element.fontFamily === reference.fontFamily && areColorsEqual(element.backgroundColor, reference.backgroundColor)',T1),
('menu position',P+'components/App.contextMenu.tsx','      actionSelectSimilar,\\n      actionSelectAllElementsInFrame,','      actionSelectAllElementsInFrame,\\n      actionSelectSimilar,',P+'tests/contextmenu.test.tsx '+T2),
]
''')
exec("for name,f,a,b,t in M:"+open('/work/handoff/mutate.py').read().split('for name,f,a,b,t in M:')[1])
EOF
timeout 400 python3 -I /work/handoff/m2.py
grep -n -A30 'static executeAction' packages/excalidraw/tests/helpers/api.ts
cat > packages/excalidraw/tests/zz_probe.test.tsx <<'EOF'
import React from "react";
import { Excalidraw } from "../index";
import { actionSelectSimilar } from "../actions/actionSelectSimilar";
import { API } from "./helpers/api";
import { render } from "./test-utils";
const { h } = window;
const r = (id: string, o: any = {}) => API.createElement({ type: "rectangle", strokeColor: "#ff0000", backgroundColor: "transparent", ...o, id });
const go = (name: string, els: any[], sel: string[]) => {
  API.setElements(els);
  API.setSelectedElements(els.filter((e) => sel.includes(e.id)));
  API.executeAction(actionSelectSimilar);
  process.stdout.write(`PROBE ${name}: ${Object.keys(h.state.selectedElementIds).sort()} | ${h.state.toast?.message}\n`);
};
it("probe", async () => {
  await render(<Excalidraw />);
  const f = () => API.createElement({ type: "frame", id: "F" });
  go("frame+outside ref, lookalike in frame", [f(), r("in", { frameId: "F" }), r("ref")], ["F", "ref"]);
  go("match grouped with frame", [API.createElement({ type: "frame", id: "F", groupIds: ["g"] }), r("child", { frameId: "F", strokeColor: "#0000ff" }), r("m", { groupIds: ["g"] }), r("ref", { frameId: "F" })], ["ref"]);
  go("locked match in group", [r("ref"), r("lk", { groupIds: ["g"], locked: true }), r("mate", { groupIds: ["g"], strokeColor: "#0000ff" })], ["ref"]);
  const t = (id: string, o: any = {}) => API.createElement({ type: "text", text: id, fontFamily: 5, strokeColor: "#ff0000", ...o, id });
  go("selected label not a reference", [r("a", { boundElements: [{ type: "text", id: "l" }] }), t("l", { containerId: 
... [903 more characters]
````
<details><summary>result, 1130 chars</summary>

````
no editing group limit -> caught
no frame limit -> caught
locked not removed -> caught
count includes labels -> caught
no undo capture -> caught
no isEditing -> caught
text compares bg -> caught
menu position -> caught
584:  static executeAction = (action: Action) => {
585-    act(() => {
586-      h.app.actionManager.executeAction(action);
587-    });
588-  };
589-}
PROBE frame+outside ref, lookalike in frame: F,ref | No similar elements
PROBE match grouped with frame: ref | No similar elements
PROBE locked match in group: ref | No similar elements
PROBE selected label not a reference: a,l | No similar elements
[2m      Tests [22m [1m[32m1 passed[39m[22m[90m (1)[39m
sed: -e expression #1, char 28: invalid reference \1 on `s' command's RHS
MUTANT
PROBE frame+outside ref, lookalike in frame: F,ref | No similar elements
PROBE match grouped with frame: ref | No similar elements
PROBE locked match in group: mate,ref | 2 elements selected
PROBE selected label not a reference: a,free | 2 elements selected
[2m      Tests [22m [1m[32m1 passed[39m[22m[90m (1)[39m
58a9abc4b90b84a899f71d1ec4d051db8935b9a2  -
````
</details>

**11. Bash** 
````
cd /work/excalidraw; S=$(git diff --name-only --diff-filter=M 016045a8 HEAD | grep -v -e test -e snap); git checkout -q 016045a8 -- $S; mv packages/excalidraw/actions/actionSelectSimilar.ts /work/handoff/a.bak; CI=true pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx 2>&1 | grep -E '✓|×|Tests '; mv /work/handoff/a.bak packages/excalidraw/actions/actionSelectSimilar.ts; git checkout -q HEAD -- packages
cp packages/excalidraw/actions/actionSelectSimilar.ts /work/handoff/a.bak; sed -i 's/t("toast.noSimilarElements")/"No similar elements"/' packages/excalidraw/actions/actionSelectSimilar.ts; pnpm test:typecheck >/dev/null; echo tc=$?; pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components >/dev/null; echo lint=$?; cp /work/handoff/a.bak packages/excalidraw/actions/actionSelectSimilar.ts; rm /work/handoff/a.bak /work/handoff/mutate.py /work/handoff/m2.py; git status --porcelain | grep -v .pnpm-store; git status --porcelain | sha1sum
cat > /work/handoff/worklog.md <<'EOF'
# Work log (ursus-coherence, 016045a8..ad13cac4)

- minor: Skill step 1 takes node ids from the graph diff, `Spec:` trailers and changed tests. Here the graph diff is empty, there are no trailers and the tests name no ids; the ids are only in commit subjects, which the skill does not list. Used the subjects.
- minor: `ursus sync --code packages 016045a8..HEAD` fails both commits, but the skill does not say whether to run it or how to report a missing trailer (none of its finding kinds fits). `--code` paths are not given by the skill or graph; I chose `packages`. Reported as a note.
- minor: Skill step 3 asks before/after against `HEAD^`; for a two-commit range the right base is the range start. Used 016045a8.
- minor: Mutation check "for each property the node states" does not mention equivalent mutants (guards made redundant by the selection helper survive but cannot be observed). Needed extra probes to separate real gaps.
- minor: The skill says "Read-only" but the mutation and before/after checks require editing sources. Edited temporarily and restored.
- minor: The skill gives no rule for the verdict when the only findings are weak verifications, or when two nodes conflict. Chose `unsure`.
- minor (repository, not ursus): files under `.pnpm-store/` are tracked and show as modified, so `git status` is noisy (754 lines). Filtered them; left as they were.
EOF
````
<details><summary>result, 705 chars</summary>

````
[31m   [31m×[31m selectSimilar entry points[2m > [22mcontext menu offers select similar[90m 268[2mms[22m[31m[39m
[31m   [31m×[31m selectSimilar entry points[2m > [22mcommand palette offers select similar[90m 236[2mms[22m[31m[39m
[31m   [31m×[31m selectSimilar entry points[2m > [22mCtrl+Alt+A selects similar and Ctrl+A selects all[90m 70[2mms[22m[31m[39m
[31m   [31m×[31m selectSimilar entry points[2m > [22mhelp dialog lists the select similar shortcut[33m 1051[2mms[22m[31m[39m
[31m⎯⎯⎯⎯⎯⎯⎯[1m[7m Failed Tests 4 [27m[22m⎯⎯⎯⎯⎯⎯⎯[39m
[2m      Tests [22m [1m[31m4 failed[39m[22m[90m (4)[39m
$ tsc
tc=0
lint=0
58a9abc4b90b84a899f71d1ec4d051db8935b9a2  -
````
</details>

**12. Bash** 
````
cd /work/excalidraw; grep -n 'shiftKey\|isBoundToContainer\|element.locked\|noSimilar\|getSelectionStateForElements(' packages/excalidraw/actions/actionSelectSimilar.ts
````
<details><summary>result, 464 chars</summary>

````
5:  isBoundToContainer,
60:    !event.shiftKey &&
69:      (element) => !isBoundToContainer(element),
79:        !element.locked &&
81:        !isBoundToContainer(element) &&
87:    const selectionState = getSelectionStateForElements(
88:      [...selected.filter((element) => !element.locked), ...matches],
95:      if (element.locked) {
102:    }).filter((element) => !isBoundToContainer(element));
110:          toast: { message: t("toast.noSimilarElements") },
````
</details>

**Verdict: `unsure`.** I found no clear defect in the code, but `SIM-01` and `DEC-SIM-SELECT` disagree about frames, which needs your decision. Several stated rules also aren't protected by any test.

The new tests, `contextmenu.test.tsx` and `colors.test.ts` pass (64 of 64), as do the typecheck and the eslint command from `POL-SIM-CONV`. I didn't run the full suite. With the source reverted to 016045a8 and the tests kept, the new tests fail, including all 4 entry-point tests. The repository is back to its starting state.

| Node | Kind | File:line | Evidence |
|---|---|---|---|
| `SIM-01` (with `DEC-SIM-SELECT`) | `stale-node` | `actionSelectSimilar.ts:87` | `SIM-01` says every similar element is added. With a frame and an outside rectangle selected, a similar rectangle inside the frame is not added, and the toast says "No similar elements". The code follows `DEC-SIM-SELECT`, whose helper never selects a frame and its children together. `SIM-01` states no such exception. |
| `DOM-SIM-MATCH` | `weak-verification` | `actionSelectSimilar.ts:79` | "Locked elements are never a candidate": the test still passes without this check. A locked match in a group then selects its unlocked, non-matching group mate ("2 elements selected" instead of "No similar elements"). |
| `DOM-SIM-MATCH` | `weak-verification` | `actionSelectSimilar.ts:69` | "Bound text is not a reference": the test still passes without this filter. A selected shape label then pulls in unrelated free text with the same colour and font. |
| `DOM-SIM-MATCH` | `weak-verification` | `packages/common/src/colors.ts` | "Unparseable colours compare lower-cased": removing this leaves the node's test passing. It is asserted only in `colors.test.ts`, which the node's verification doesn't run. |
| `DEC-SIM-KEYS` | `weak-verification` | `actionSelectSimilar.ts:60` | Removing `!event.shiftKey` leaves `selectSimilarEntryPoints.test.tsx` passing. |
| `POL-SIM-CONV` | `weak-verification` | `actionSelectSimilar.ts:110` | Replacing `t("toast.noSimilarElements")` with a plain string passes the typecheck, eslint and the action tests, so "texts are translatable" isn't checked. |

The code itself does what these five rules say; the gap is only that a later regression would go unnoticed.

**Questions for you**
- **Frames:** should matches inside a selected frame stay left out? If so, add that exception to `SIM-01`. If not, the frame has to be deselected so they can be added, as the first commit message suggests.
- **Other open decisions in the commit messages:** no node settles them, and I didn't count them as findings:
    - whether a lone line left after removing locked group members gets the line editor;
    - whether newly selected bound text counts as "something new" (`SIM-03`'s wording could be read either way);
    - where the command appears in the command palette.

**Notes**
- **Spec trailers:** `ursus sync --code packages 016045a8..HEAD` fails for both commits. The graph is unchanged and neither has a `Spec:` trailer; the node ids appear only in the subject lines. Add `Spec: SIM-01 …` trailers if you enforce this check.
- **Affected nodes:** `ursus affected` doesn't apply to any changed node, since the graph didn't change. I reviewed all the `SIM` nodes, and apart from the rows above found nothing stale.

The work log is in `/work/handoff/worklog.md`.
