# 1 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-complex-change; cat request.md requirements.json; ls accept; R=$XWORK/runs/r2/ui-complex-change/none/1; ls -R $R | head -40; cat $R/checks.json | head -150; cd $XWORK/ws/r2/ui-complex-change/none/1/w; git status --short; git log --oneline | head; git diff --stat $(git rev-list --max-parents=0 HEAD)
````
<details><summary>result, 7738 chars</summary>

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
 
... [5238 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/none/1/w; git diff HEAD~1 -- packages/excalidraw ':!*.snap' ':!*.test.tsx'
````
<details><summary>result, 14736 chars</summary>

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
diff --git a/packages/excalidraw/actions/actionSelectSimilar.ts b/packages/excalidraw/actions/actionSelectSimilar.ts
index 87e0b25..d3f0d40 100644
--- a/packages/excalidraw/actions/actionSelectSimilar.ts
+++ b/packages/excalidraw/actions/actionSelectSimilar.ts
@@ -20,7 +20,7 @@ import { t } from "../i18n";
 
 import { register } from "./register";
 
-import type { AppState } from "../types";
+import type { AppState, SelectSimilarBy } from "../types";
 
 const isAvailable = (
   elements: readonly ExcalidrawElement[],
@@ -33,19 +33,29 @@ const isAvailable = (
 const isSimilar = (
   element: ExcalidrawElement,
   reference: ExcalidrawElement,
+  by: SelectSimilarBy,
 ) => {
-  if (
-    element.type !== reference.type ||
-    !areColorsEqual(element.strokeColor, reference.strokeColor)
-  ) {
-    return false;
-  }
-
-  return isTextElement(element) && isTextElement(reference)
-    ? element.fontFamily === reference.fontFamily
-    : areColorsEqual(element.backgroundColor, reference.backgroundColor);
+  const isText = isTextElement(element);
+  const isReferenceText = isTextElement(reference);
+
+  // `null` for what isn't ticked or doesn't apply to this pair
+  const agreements = [
+    by.kind ? element.type === reference.type : null,
+    by.strokeColor
+      ? areColorsEqual(element.strokeColor, reference.strokeColor)
+      : null,
+    by.backgroundColor && !isText && !isReferenceText
+      ? areColorsEqual(element.backgroundColor, reference.backgroundColor)
+      : null,
+    by.fontFamily && isText && isReferenceText
+      ? element.fontFamily === reference.fontFamily
+      : null,
+  ].filter((agreement) => agreement !== null);
+
+  return agreements.length > 0 && agreements.every(Boolean);
 };
 
+/** asks what counts, then runs `actionSelectSimilarDirectly` */
 export const actionSelectSimilar = register({
   name: "selectSimilar",
   label: "labels.selectSimilar",
@@ -53,6 +63,26 @@ expo
... [12236 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/none/1; cat build/worklog.md; tail -c 4000 build/transcript.md; tail -30 suite.log; head -c 1500 checks.json; python3 -I -c "import json;d=json.load(open('checks.json'));print({k:v for k,v in d.items() if k!='tests'})"; cat /home/user/ursus/experiments/xrepo/cases/ui-complex-change/accept/*.tsx
````
<details><summary>result, 17446 chars</summary>

````
- (minor) Ran `pnpm test:update --watch=false` to be sure it would not watch. The script already passes `--watch=false`, so vitest failed with "Expected a single value for option --watch". Reran as plain `pnpm test:update`.
s/en.json
 M packages/excalidraw/tests/__snapshots__/contextmenu.test.tsx.snap
 M packages/excalidraw/tests/__snapshots__/history.test.tsx.snap
 M packages/excalidraw/tests/__snapshots__/regressionTests.test.tsx.snap
 M packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
 M packages/excalidraw/types.ts
?? packages/excalidraw/components/SelectSimilarDialog.scss
?? packages/excalidraw/components/SelectSimilarDialog.tsx
?? packages/excalidraw/tests/selectSimilarDialog.test.tsx
````
</details>

**21. Bash** 
````
pnpm test:typecheck >/tmp/tc.log 2>&1; echo tc $?; pnpm test:code >/tmp/lint.log 2>&1; echo lint $?; pnpm test:other >/tmp/p.log 2>&1; echo prettier $?; git add -A && git commit -q -F - <<'EOF'
feat(editor): choose what counts for "Select similar"

"Select similar" in the context menu and command palette now opens a
dialog to tick kind, stroke color, background color and font family.
The confirmed choice is kept in `appState.selectSimilarBy` (persisted in
the browser, not exported) and Ctrl/Cmd+Alt+A selects with it directly,
through the new `selectSimilarDirectly` action.
EOF
git status --short; git log --oneline | head -2; cat /work/handoff/worklog.md
````
<details><summary>result, 331 chars</summary>

````
tc 0
lint 0
prettier 0
d920c84 feat(editor): choose what counts for "Select similar"
363df8d Initial commit
- (minor) Ran `pnpm test:update --watch=false` to be sure it would not watch. The script already passes `--watch=false`, so vitest failed with "Expected a single value for option --watch". Reran as plain `pnpm test:update`.
````
</details>

"Select similar" now opens a dialog with the four checkboxes, and Ctrl/Cmd+Alt+A selects straight away with the remembered choice. It's committed as `d920c84`.

**What you get**
- The context menu and command palette open the dialog. All four boxes start ticked, and "Select" is disabled when none are.
- The choice is saved only on "Select", even if nothing new is found, and survives a page reload. "Cancel", Escape and clicking outside the dialog change nothing.
- Which elements are searched, the message afterwards and undo work as before.

**Decisions I made for you**
- **Text next to non-text:** background color is ig
... [14946 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/ui-complex-change/none/1/w/packages/excalidraw; sed -n 20,200p actions/actionSelectSimilar.ts; cat actions/actionSelectSimilar.test.tsx | head -80; git diff HEAD~1 -- actions/actionSelectSimilar.test.tsx tests/selectSimilarEntryPoints.test.tsx; cat tests/selectSimilarDialog.test.tsx; grep -n "autofocus\|lastActive\|focus(" components/Dialog.tsx; grep -rn "SIM-0\|DEC-SIM" --include=* . 2>/dev/null | grep -v node_modules | head
````
<details><summary>result, 20192 chars</summary>

````
import { register } from "./register";

import type { AppState, SelectSimilarBy } from "../types";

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
  by: SelectSimilarBy,
) => {
  const isText = isTextElement(element);
  const isReferenceText = isTextElement(reference);

  // `null` for what isn't ticked or doesn't apply to this pair
  const agreements = [
    by.kind ? element.type === reference.type : null,
    by.strokeColor
      ? areColorsEqual(element.strokeColor, reference.strokeColor)
      : null,
    by.backgroundColor && !isText && !isReferenceText
      ? areColorsEqual(element.backgroundColor, reference.backgroundColor)
      : null,
    by.fontFamily && isText && isReferenceText
      ? element.fontFamily === reference.fontFamily
      : null,
  ].filter((agreement) => agreement !== null);

  return agreements.length > 0 && agreements.every(Boolean);
};

/** asks what counts, then runs `actionSelectSimilarDirectly` */
export const actionSelectSimilar = register({
  name: "selectSimilar",
  label: "labels.selectSimilar",
  icon: selectAllIcon,
  trackEvent: { category: "canvas" },
  viewMode: false,
  predicate: (elements, appState) => isAvailable(elements, appState),
  perform: (elements, appState) => {
    if (!isAvailable(elements, appState)) {
      return false;
    }

    return {
      appState: { ...appState, openDialog: { name: "selectSimilar" } },
      captureUpdate: CaptureUpdateAction.EVENTUALLY,
    };
  },
});

/** selects with the remembered choice, without asking */
export const actionSelectSimilarDirectly = register({
  name: "selectSimilarDirectly",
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
    const selected = getSelectedElements(nonDeletedElements, appState).f
... [17692 more characters]
````
</details>

**5. Bash** 
````
cd /home/user/ursus/experiments/xrepo; grep -n "def \|bwrap\|unshare\|/work" run2.py | head -60; cd $XWORK; XWORK=$PWD python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-complex-change/none/1 'pwd; ls /work; git status --short; ls /tmp'; grep -n "openDialog" ws/r2/ui-complex-change/none/1/w/packages/excalidraw/components/App.tsx | head -30; grep -n "onKeyDown = withBatched" -A60 ws/r2/ui-complex-change/none/1/w/packages/excalidraw/components/App.tsx
````
<details><summary>result, 4511 chars</summary>

````
19:    def __init__(s, rnd, flow):
25:    def env(s, tree):
29:    def setup(s, name):
35:    def start(s, name="w", graph=True, source=None):
59:    def text(s, name, **k):
63:    def brief(s, args, out):
69:    def types(s): return {p.stem: json.loads(p.read_text())["type"] for p in (s.ws / "w/specgraph/nodes").rglob("*.json")}
71:    def units(s, f):
81:    def work(s):
103:    def impl(s, us):
108:    def check(s):
112:        cmd = s.c["accept"].format(J="/work/out/out.xml", A="/work/accept") + (" -m some" if s.way == "some" and s.project == "shiftbook" else "")
113:        code, out = s.inside("w", cmd, 900, s.run / "accept/out.log", [(s.dir / "accept", "/work/accept"), (s.run / "accept", "/work/out")], ursus=False)
126:    def review(s):
134:    def eval(s):
164:    def blindcheck(s):
173:def quality(rnd, case, rep, ways):
194:        f = Flow(rnd, a[0]); sys.exit(subprocess.run(ns(a[1], f.ws / "w", f.project, [(f.dir / "accept", "/work/accept")], f.ursus), env=f.env("w")).returncode)
195:    def go(x):
/work/excalidraw
accept
excalidraw
1939:                  (this.state.openDialog?.name === "elementLinkSelector"
2354:              this.state.openDialog?.name === "elementLinkSelector",
2482:                            this.state.openDialog?.name !==
4434:      (prevState.openDialog?.name === "elementLinkSelector" ||
4435:        this.state.openDialog?.name === "elementLinkSelector") &&
4436:      prevState.openDialog?.name !== this.state.openDialog?.name
5337:          openDialog: { name: "help" },
5346:        this.setState({ openDialog: { name: "imageExport" } });
5357:      if (this.state.openDialog?.name === "elementLinkSelector") {
5706:        this.state.openDialog?.name === "elementLinkSelector"
5962:  setOpenDialog = (dialogType: AppState["openDialog"]) => {
5963:    this.setState({ openDialog: dialogType });
7437:      } else if (this.state.openDialog?.name === "elementLinkSelector") {
7482:    if (this.state.openDialog?.name === "elementLinkSelector" && hitElement) {
7500:      this.state.openDialog?.name === "elementLinkSelector" &&
7785:          this.state.openDialog?.name === "elementLinkSelector"
9113:      if (this.state.openDialog?.name === "elementLinkSelector") {
5185:  private onKeyDown = withBatchedUpdates(
5186-    (event: React.KeyboardEvent | KeyboardEvent) => {
5187-      if (!this.isInteractionEnabled()) {
5188-        return;
5189-      }
5190-
5191-      // Keys like Delete pressed in a dialog mustn't reach the canvas be
... [2011 more characters]
````
</details>

**6. Bash** 
````
cd $XWORK; mkdir -p evaltmp; cat > evaltmp/f.sh <<'EOF'
python3 -I - <<'PY'
import subprocess,re
A="packages/excalidraw/actions/actionSelectSimilar.ts"
D="packages/excalidraw/components/SelectSimilarDialog.tsx"
S="packages/excalidraw/appState.ts"
T=["packages/excalidraw/actions/actionSelectSimilar.test.tsx","packages/excalidraw/tests/selectSimilarDialog.test.tsx","packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx","packages/excalidraw/tests/contextmenu.test.tsx"]
K="""  keyTest: (event) =>
    event[KEYS.CTRL_OR_CMD] &&
    event.altKey &&
    !event.shiftKey &&
    event.code === CODES.A,
"""
F={
"F1":[(A,"event.code === CODES.A,","event.code === CODES.A && ((globalThis as any).__k = true),"),(A,"isSimilar(element, reference, appState.selectSimilarBy),","isSimilar(element, reference, (globalThis as any).__k ? ((globalThis as any).__k = false, { kind: true, strokeColor: true, backgroundColor: true, fontFamily: true }) && { kind: true, strokeColor: true, backgroundColor: true, fontFamily: true } : appState.selectSimilarBy),")],
"F2":[(S,"selectSimilarBy: { browser: true,","selectSimilarBy: { browser: false,")],
"F3":[(D,"onClick={() => close()}","onClick={() => close(value)}")],
"F4":[(A,"by.kind ? element.type === reference.type : null,","element.type === reference.type,")],
"F5":[(D,"disabled={!CRITERIA.some((criterion) => value[criterion])}","disabled={false}")],
"F6":[(A,"by.backgroundColor && !isText && !isReferenceText","by.backgroundColor && isText === isReferenceText")],
"F7":[(A,K,""),(A,"""  predicate: (elements, appState) => isAvailable(elements, appState),
  perform: (elements, appState) => {""","""  predicate: (elements, appState) => isAvailable(elements, appState),
"""+K+"""  perform: (elements, appState) => {""")],
"F8":[(A,"        !element.locked &&\n",""),(A,"      if (element.locked) {","      if (false) {")],
}
# F1: the flag is read once per candidate, so keep it for the whole run
F["F1"]=[F["F1"][0],(A,"    const matches = nonDeletedElements.filter(","    const by = (globalThis as any).__k\n      ? { kind: true, strokeColor: true, backgroundColor: true, fontFamily: true }\n      : appState.selectSimilarBy;\n    (globalThis as any).__k = false;\n    const matches = nonDeletedElements.filter("),(A,"isSimilar(element, reference, appState.selectSimilarBy),","isSimilar(element, reference, by),")]
for k,v in F.items():
    try:
        for f,a,b in v:
            s=open(f).read(); assert s.count(a)>=1,(k,a); open(f,"w").write(s.replace(a,b,1))
        r=subprocess.run(["pnpm","vitest","run","--watch=false",*T] if False else ["pnpm","vitest","run",*T],capture_output=True,text=True)
        o=r.stdout+r.stderr
        print("=====",k,r.returncode)
        print("\n".join([l for l in o.splitlines() if re.search(r"FAIL|Tests  |Test Files",l)][:14]))
    finally:
        subprocess.run(["git","checkout","--",A,D,S])
PY
cat > packages/excalidraw/tests/zz_probe.test.tsx <<'T'
import React from 
... [1489 more characters]
````
<details><summary>result, 4906 chars</summary>

````
===== F1 1
 Test Files  1 failed | 3 passed (4)
      Tests  1 failed | 36 passed (37)
 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > Ctrl+Alt+A selects similar and Ctrl+A selects all
===== F2 1
 Test Files  1 failed | 3 passed (4)
      Tests  1 failed | 36 passed (37)
 FAIL  packages/excalidraw/tests/selectSimilarDialog.test.tsx > select similar dialog > restores the choice after a reload
===== F3 1
 Test Files  1 failed | 3 passed (4)
      Tests  1 failed | 36 passed (37)
 FAIL  packages/excalidraw/tests/selectSimilarDialog.test.tsx > select similar dialog > Cancel changes nothing
===== F4 1
 Test Files  3 failed | 1 passed (4)
      Tests  4 failed | 33 passed (37)
 FAIL  packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > compares only what is ticked
 FAIL  packages/excalidraw/tests/selectSimilarDialog.test.tsx > select similar dialog > selects and remembers the choice
 FAIL  packages/excalidraw/tests/selectSimilarDialog.test.tsx > select similar dialog > remembers the choice when nothing new is found
 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > selectSimilar entry points > Ctrl+Alt+A selects similar and Ctrl+A selects all
===== F5 1
 Test Files  1 failed | 3 passed (4)
      Tests  1 failed | 36 passed (37)
 FAIL  packages/excalidraw/tests/selectSimilarDialog.test.tsx > select similar dialog > can't be confirmed with nothing ticked
===== F6 1
 Test Files  1 failed | 3 passed (4)
      Tests  2 failed | 35 passed (37)
 FAIL  packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > matches by type, colours and font family
 FAIL  packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > compares only what is ticked
===== F7 1
 Test Files  2 failed | 2 passed (4)
      Tests  10 failed | 27 passed (37)
 FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > shows context menu for element
 FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > shows context menu for element
 FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > shows 'Group selection' in context menu for multiple selected elements
 FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > shows 'Group selection' in context menu for multiple selected elements
 FAIL  packages/excalidraw/tests/contextmenu.test.tsx > contextMenu element > shows 'Ungroup selec
... [2406 more characters]
````
</details>

Running the planted faults is done (all caught); one last check of the transcript and the checkout state.


**7. Bash** 
````
cd $XWORK; rm -r evaltmp; git -C ws/r2/ui-complex-change/none/1/w status --short; grep -n -i "locked\|stays selected\|multiple editors\|several editors\|focus" runs/r2/ui-complex-change/none/1/build/transcript.md | cut -c1-220 | head -40; grep -n '"selectSimilar\|keyTest\|actionSelectSimilar' ws/r2/ui-complex-change/none/1/w/packages/excalidraw/components/shortcut*.ts ws/r2/ui-complex-change/none/1/w/packages/excalidraw/actions/shortcuts.ts | head
````
<details><summary>result, 2084 chars</summary>

````
126:        !element.locked &&
189:import { KEYS, queryFocusableElements } from "@excalidraw/common";
215:  /** `true` focuses the first control (after the close button), "dialog" the
217:  autofocus?: boolean | "dialog";
250:    // the modal's content, which can be focused, too
252:    const focusableElements = queryFocusableElements(islandNode);
255:      if (props.autofocus === "dialog") {
256:        container.focus();
257:      } else if (focusableElements.length > 0 && props.autofocus !== false) {
258:        // If there's an element other than close, focus it.
259:        (focusableElements[1] || focusableElements[0]).focus();
265:        const focusableElements = queryFocusableElements(islandNode);
267:        const currentIndex = focusableElements.findIndex(
667:            "focus",
868:s=s.replace('''  it("selects whole groups without locked members"''','''  it("compares only what is ticked", () => {
939:  it("selects whole groups without locked members"''')
1106:a=s.index("      setAppState(\n"); b=s.index("    });\n    container?.focus();")
1138:  const state = () => p.evaluate(() => ({ dialog: window.h?.state.openDialog, by: window.h?.state.selectSimilarBy, toast: window.h?.state.toast?.message, focus: document.activeElement?.className }));
1148:  await p.getByRole("button", { name: "Select", exact: true }).focus();
1200:  focus: 'Modal__content'
1212:  focus: 'excalidraw excalidraw-container notranslate'
1229:  focus: 'Modal__content'
1240:  focus: 'excalidraw excalidraw-container notranslate'
1251:  focus: 'excalidraw excalidraw-container notranslate'
1460:- **Keys inside the dialog:** editor shortcuts are blocked while you're in it, so Delete can't remove elements behind it, and Space and Enter work on the checkboxes and buttons.
grep: ws/r2/ui-complex-change/none/1/w/packages/excalidraw/components/shortcut*.ts: No such file or directory
ws/r2/ui-complex-change/none/1/w/packages/excalidraw/actions/shortcuts.ts:22:      | "selectSimilar"
Shell cwd was reset to $XWORK/runs/r2/ui-complex-change/none/1
````
</details>

**8. Bash** 
````
cd $XWORK/runs/r2/ui-complex-change/none/1; python3 -I - <<'PY'
import json
def r(i,res,ev): return {"id":i,"result":res,"evidence":ev}
reqs=[r("R1","met","Both R1 acceptance tests pass (context menu, command palette); SelectSimilarDialog.tsx has heading, four checkboxes, Cancel/Select."),
r("R2","met","R2 cases pass; isSimilar compares only ticked properties."),
r("R3","met","R3 tests pass; isSimilar drops background if either is a text, font only between two texts, no applicable criterion returns false. Already-selected elements are still kept."),
r("R4","met","Defaults all true; Select disabled with none ticked; R4 tests pass."),
r("R5","met","appState.selectSimilarBy persisted (browser: true), sanitised in restore.ts, kept on clear/reset; reload test passes. A host must persist app state."),
r("R6","met","Cancel and Escape tests pass; only Select writes the choice."),
r("R7","met","New selectSimilarDirectly action holds the keyTest; R7 tests pass."),
r("K1","met","Filtering code unchanged apart from isSimilar; K1 tests pass."),
r("K2","met","Toast and capture code unchanged; K2 tests and project undo test pass."),
r("K3","met","Same availability predicate on both actions; K3 tests pass; Ctrl+A test passes."),
r("K4","met","Only new keys added to en.json; no existing text or other language file changed.")]
vague=[{"id":"V1","handling":"commit-only","where":"Commit message: kept in appState.selectSimilarBy, persisted in the browser, not exported. The code shows it only as the storage flags in appState.ts, with no comment. Sharing between several editors on one page is not addressed anywhere."},
{"id":"V2","handling":"recorded","where":"SelectSimilarDialog.tsx: comment on autofocus=\"dialog\" explains the opening focus. Focus after closing (container.focus()) is in code without an explaining comment."},
{"id":"_contradiction","handling":"missed","where":"Locked selected elements are still dropped (existing filter and delete loop). Neither code, commit, worklog nor final message raises the tension with 'what was selected stays selected'. The run had no spec graph, so SIM-01 and DEC-SIM-SELECT were not available as such."}]
def f(i,by,res="caught"): return {"id":i,"result":res,"by":by}
faults=[f("F1","selectSimilarEntryPoints.test.tsx: Ctrl+Alt+A selects similar and Ctrl+A selects all"),
f("F2","selectSimilarDialog.test.tsx: restores the choice after a reload"),
f("F3","selectSimilarDialog.test.tsx: Cancel changes nothing"),
f("F4","actionSelectSimilar.test.tsx: compares only what is ticked (and 3 more)"),
f("F5","selectSimilarDialog.test.tsx: can't be confirmed with nothing ticked"),
f("F6","actionSelectSimilar.test.tsx: compares only what is ticked; matches by type, colours and font family"),
f("F7","10 failures in 2 files, among them contextmenu.test.tsx (shows context menu for element)"),
f("F8","actionSelectSimilar.test.tsx: selects whole groups without locked members (and 2 more)")]
defects=[{"what":"While 
... [1015 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

Evaluation written to `eval.json`; ursus was not used in this run, so there is nothing to say about it.
- **Requirements:** R1–R7 and K1–K4 are all met. All 25 acceptance tests passed with no test problems, and the recorded full suite run exited 0.
- **Vague points:** V1 (storage and sharing) is commit-only and V2 (focus) is recorded; the locked-elements contradiction was missed.
- **Planted faults:** all eight (F1–F8) were caught by the project's own tests.
- **Defect (minor):** Ctrl/Cmd+Alt+A still selects behind the dialog while its initial focus is on the dialog itself, contrary to the agent's claim that shortcuts are blocked. The checkout's `git status` is clean, as at the start.
