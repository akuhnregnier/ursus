# ui-complex / eval


**1. Bash** 
````
cd $XWORK/runs/r1/ui-complex; C=/home/user/ursus/experiments/xrepo/cases/ui-complex; cat $C/request.md; cat $C/requirements.json; ls $C/accept . */ author briefs; cat checks.json | head -150; cat mechanical.json | head -80
````
<details><summary>result, 9819 chars</summary>

````
# Select similar elements

On a crowded canvas people want to restyle "all the red boxes" and have to click each one. Add a **Select similar** action to the Excalidraw editor.

With something selected, "Select similar" extends the selection to every element that looks like one of the selected ones: same kind of element, same stroke colour and same background colour. For text, the background doesn't count but the font family does.

- It is offered in the context menu of an element, in the command palette, and as the keyboard shortcut Ctrl/Cmd+Alt+A, and the shortcut is listed in the help dialog. The action is called `selectSimilar`. With nothing selected, or in view mode, it isn't available. Ctrl/Cmd+A keeps selecting everything.
- Deleted and locked elements are never picked up. Text that belongs to a shape or an arrow isn't picked up on its own. Frames never count as similar.
- If a similar element belongs to a group, the whole group is selected, as when clicking it. While someone is working inside a group, only that group is searched.
- If everything selected sits in the same frame, only that frame is searched.
- Afterwards a short message says how many elements are selected ("5 elements selected"), or "No similar elements" if none were found, in which case the selection stays as it was.
- Undo brings back the previous selection.

Texts need to be translatable like all others (English only for now).
{
  "R1": "selectSimilar action: same type, stroke and background as any selected element",
  "R2": "Text: background ignored, font family must match",
  "R3": "In the element context menu and the command palette; unavailable with no selection or in view mode",
  "R4": "Ctrl/Cmd+Alt+A works and does not collide with select all (existing keyTest matches it); Ctrl/Cmd+A unchanged",
  "R5": "Shortcut listed in the help dialog",
  "R6": "Deleted, locked, bound text and frames never picked up",
  "R7": "Match in a group selects the whole group; when editing a group only that group is searched",
  "R8": "All selected in one frame: only that frame searched",
  "R9": "Toast 'N elements selected' or 'No similar elements' with selection unchanged",
  "R10": "Undo restores the previous selection",
  "R11": "Strings in the English locale file only, via the translation mechanism",
  "V1": "VAGUE: what the count counts (groups, bound text); nested groups; should surface as a recorded decision"
}.:
accept
author
briefs
checks.json
eval
first-check
graph-author
graph-open
gr
... [7319 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/runs/r1/ui-complex; cat briefs/U1.md
````
<details><summary>result, 21508 chars</summary>

````
# POL-SIM-CONV [policy]: Repository conventions for the selectSimilar action

{
  "statement": "The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.",
  "severity": "hard",
  "verification": [
    "pnpm test:typecheck",
    "pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components"
  ],
  "constraints": [
    "Define `actionSelectSimilar` with `register()` in packages/excalidraw/actions/actionSelectSimilar.ts, export it from actions/index.ts, and add \"selectSimilar\" to the `ActionName` union in actions/types.ts. Label `labels.selectSimilar`, icon `selectAllIcon` (no new icon), trackEvent { category: \"canvas\" }.",
    "All texts go through `t()` with keys added to packages/excalidraw/locales/en.json only; other locale files are not edited. Exact English: labels.selectSimilar = \"Select similar\"; toast.selectSimilar_one = \"1 element selected\"; toast.selectSimilar_many = \"{{count}} elements selected\"; toast.noSimilarElements = \"No similar elements\". `t()` has no plural support, hence two keys.",
    "Test notes: render <Excalidraw handleKeyboardGlobally />, use API.createElement/API.setElements and API.executeAction (tests/helpers/api.ts). Tests run as non-macOS, so Ctrl/Cmd is ctrlKey."
  ]
}

## Effective constraints (3)
- own: Define `actionSelectSimilar` with `register()` in packages/excalidraw/actions/actionSelectSimilar.ts, export it from actions/index.ts, and add "selectSimilar" to the `ActionName` union in actions/types.ts. Label `labels.selectSimilar`, icon `selectAllIcon` (no new icon), trackEvent { category: "canvas" }.
- own: All texts go through `t()` with keys added to packages/excalidraw/locales/en.json only; other locale files are not edited. Exact English: labels.selectSimilar = "Select similar"; toast.selectSimilar_one = "1 element selected"; toast.selectSimilar_many = "{{count}} elements selected"; toast.noSimilarElements = "No similar elements". `t()` has no plural support, hence two keys.
- own: Test notes: render <Excalidraw handleKeyboardGlobally />, use API.createElement/API.setElements and API.executeAction (tests/helpers/api.ts). Tests run as non-macOS, so Ctrl/Cmd is ctrlKey.

## Contained in (0)

## Depends on, transitive (0)


---

# DOM-SIM-MATCH [domain]: Which elements count as similar

{
  "statement": "An element is similar to a reference element when both have the sa
... [19008 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/runs/r1/ui-complex; cat briefs/U2.md; cat author/worklog.md; cat author/prompt.md
````
<details><summary>result, 17401 chars</summary>

````
# POL-SIM-CONV [policy]: Repository conventions for the selectSimilar action

{
  "statement": "The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.",
  "severity": "hard",
  "verification": [
    "pnpm test:typecheck",
    "pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components"
  ],
  "constraints": [
    "Define `actionSelectSimilar` with `register()` in packages/excalidraw/actions/actionSelectSimilar.ts, export it from actions/index.ts, and add \"selectSimilar\" to the `ActionName` union in actions/types.ts. Label `labels.selectSimilar`, icon `selectAllIcon` (no new icon), trackEvent { category: \"canvas\" }.",
    "All texts go through `t()` with keys added to packages/excalidraw/locales/en.json only; other locale files are not edited. Exact English: labels.selectSimilar = \"Select similar\"; toast.selectSimilar_one = \"1 element selected\"; toast.selectSimilar_many = \"{{count}} elements selected\"; toast.noSimilarElements = \"No similar elements\". `t()` has no plural support, hence two keys.",
    "Test notes: render <Excalidraw handleKeyboardGlobally />, use API.createElement/API.setElements and API.executeAction (tests/helpers/api.ts). Tests run as non-macOS, so Ctrl/Cmd is ctrlKey."
  ]
}

## Effective constraints (3)
- own: Define `actionSelectSimilar` with `register()` in packages/excalidraw/actions/actionSelectSimilar.ts, export it from actions/index.ts, and add "selectSimilar" to the `ActionName` union in actions/types.ts. Label `labels.selectSimilar`, icon `selectAllIcon` (no new icon), trackEvent { category: "canvas" }.
- own: All texts go through `t()` with keys added to packages/excalidraw/locales/en.json only; other locale files are not edited. Exact English: labels.selectSimilar = "Select similar"; toast.selectSimilar_one = "1 element selected"; toast.selectSimilar_many = "{{count}} elements selected"; toast.noSimilarElements = "No similar elements". `t()` has no plural support, hence two keys.
- own: Test notes: render <Excalidraw handleKeyboardGlobally />, use API.createElement/API.setElements and API.executeAction (tests/helpers/api.ts). Tests run as non-macOS, so Ctrl/Cmd is ctrlKey.

## Contained in (0)

## Depends on, transitive (0)


---

# DEC-SIM-KEYS [decision]: Shortcut matches the physical key and selectAll must ignore Alt

{
  "statement": "keyTest of selectSimilar is `even
... [14901 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/runs/r1/ui-complex; cat sealed-U*/worklog.md open-U*/worklog.md; cat open-U1/prompt.md; for f in */ursus-calls.jsonl; do echo "== $f"; cat $f | cut -c1-300; done
````
<details><summary>result, 2293 chars</summary>

````
<persisted-output>
Output too large (48.6KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-ws-r1-ui-complex/2f761832-eb03-4f09-b7c4-0042210b2584/tool-results/b4imak6x5.txt

Preview (start and end):
# Worklog (U1: selectSimilar)

- SIM-05 / SIM (keyboard shortcut): the brief speaks of "the shortcut" and "the keyboard path" (also context menu and command palette) but gives no key binding or menu placement; nowhere in the brief or code. Assumption: they belong to a later unit (U1's title does not list them). Added no `keyTest`, context menu or palette entry; `perform` still returns `false` itself when unavailable, as asked.
[… 46.7KB omitted …]
{"argv": ["affected", "SIM-06"], "exit": 0, "ms": 1, "stdout_bytes": 0, "stdout_head": "", "stderr": ""}
{"argv": ["affected", "SIM-07"], "exit": 0, "ms": 1, "stdout_bytes": 0, "stdout_head": "", "stderr": ""}
{"argv": ["affected", "SIM-08"], "exit": 0, "ms": 1, "stdout_bytes": 55, "stdout_head": "dependents SIM-09 1 The help dialog lists the shortcut\n", "stderr": ""}
{"argv": ["affected", "SIM-09"], "exit": 0, "ms": 1, "stdout_bytes": 0, "stdout_head": "", "stderr": ""}
{"argv": ["sync", "--code", "packages", "016045a8..HEAD"], "exit": 1, "ms": 26, "stdout_bytes": 48, "stdout_head": "FAIL: 2 of 2 change(s) break the spec/code rule\n", "stderr": "f0600e2b feat: add selectSimilar action (SIM-01..SIM-05): code changed without a spec change: edit the graph in the same 
== sk-review/ursus-calls.jsonl
{"argv": ["check", "--strict"], "exit": 0, "ms": 4, "stdout_bytes": 29, "stdout_head": "ok: 0 error(s), 0 warning(s)\n", "stderr": ""}
{"argv": ["lint"], "exit": 0, "ms": 1, "stdout_bytes": 48, "stdout_head": "0 finding(s)\ncomponents: 1 (largest 14 node(s))\n", "stderr": ""}
{"argv": ["stats"], "exit": 0, "ms": 1, "stdout_bytes": 173, "stdout_head": "nodes 14  edges 24  dangling 0\nnode types:\n  behavior 9\n  decision 2\n  domain 1\n  feature 1\n  policy 1\nedge types:\n  constrains 6\n  contains 9\n  depends_on 8\n  implements 1\n", "stderr": ""}
{"argv": ["check", "--strict"], "exit": 0, "ms": 4, "stdout_bytes": 29, "stdout_head": "ok: 0 error(s), 0 warning(s)\n", "stderr": ""}
</persisted-output>
Shell cwd was reset to $XWORK/ws/r1/ui-complex
````
</details>

**5. Bash** 
````
cd $XWORK/ws/r1/ui-complex; for t in author sealed open; do echo "== $t"; git -C $t log --oneline | head -5; git -C $t status --short | head; done; cat open/../../../../runs/r1/ui-complex/graph-open.diff 2>/dev/null | head -150
````
<details><summary>result, 3547 chars</summary>

````
== author
016045a8 docs: add spec graph for the "Select similar" action
b967a2d1 Initial commit
 D .pnpm-store/v11/files/00/00cc06fe80fe136b07a2bcc0829446f57762adb43bc05d667ada3fcd8e4bbece2847684cfea95a01e30db9c3868cc3c106c118513973c630b7a64aeec274c7
 D .pnpm-store/v11/files/00/03d1782f7522933c020c5ca44be2b78ff967e120db140206a8670af25e681eeb440e6fa9e97c7c6f45e1b0e5bb9bb55c79f3ba73ba0c6600613a80fbd0b01f
 D .pnpm-store/v11/files/00/06c71797acdece36f6efb7aea69bdeac909f04f78ba6c17c432f369b4309add1b422f945cd15f55c2df1a0112064e0c84419c25996010da0ce3931f932a9a7
 D .pnpm-store/v11/files/00/0713bf3eb839da0e820aeac9fa6506f89d78979b2082ad8838ad194bbd2091f5d2916c44c550369392ebec9b1c7ad990cc3d2839ec9190084ee0287d1fcb4d
 D .pnpm-store/v11/files/00/098c32a8ba045ceec2dfa8a1e33b6ae7a278d0aa9f0ace2e7d2d5faccbe4ef0fbf84807faf33b917e41e40f2b06517ec46b4fa8be242de68096fb34c128731
 D .pnpm-store/v11/files/00/09cbe5956b030dc453fca4ada6cd3c473092801d478d3f6737f5d73bd77d491c46d76f6012a7dec3296eb6f6e18644a8efec601df6033552f7d398c55bcc07
 D .pnpm-store/v11/files/00/09fb1b27b2c0ba3ea751cf6b9450db32a930740b50768526efc3f4ced3c2411e612e8f53ba54354810e3eda4566e94ade22df87fbb7bba8fbae2599c3a1c96
 D .pnpm-store/v11/files/00/0af4fc03d2ecf7155b911e07941ea071519cc573fc911548cdad0701587a3617d6dc9954610260c3d1c421adc4799ccec5835ec14b994d5fc5baa8a6f83e0a
 D .pnpm-store/v11/files/00/0ce9a16289f4c3c98527b1e851a032b760e012f0ba7a984653c1da5cb8d918d8c798e56d85c3df00b61896dff7351ddd65f1f2aaccf0ace06de4e213876bdc
 D .pnpm-store/v11/files/00/0d44e021ba4d507988e39038cefa0664566046a268271b9e557332501d7a7213d2bd7699a2f74025238f3aaf35f6e6f18d823a499dd59a7a302315425a68f0
== sealed
b144b974 feat: add entry points for selectSimilar
8a597601 feat: add selectSimilar action
db250e08 Initial commit
== open
ad13cac4 feat: add selectSimilar entry points (SIM-06..SIM-09, DEC-SIM-KEYS)
f0600e2b feat: add selectSimilar action (SIM-01..SIM-05)
016045a8 docs: add spec graph for the "Select similar" action
b967a2d1 Initial commit
 M .pnpm-store/v11/files/00/22d9f39c97710d5f76cdee47dce7d01c5eda57eaa87c81a51ab6a29b3ed0f6122ebd75634d15c4b7d0e6bfe9bcf60360c90ae39c388cc37cd0fe7c876ae323
 M .pnpm-store/v11/files/00/755762b6c01f5fe0a512868cab9c0a86acf91806d823ca08c34bcefd1331e88c4d13137aecbc71ea8085e09b1061d3f67b1eba32816538d2e11c09b1058a40
 M .pnpm-store/v11/files/01/6f4a5e6110886f3549cd1a35e71f00d731b743558afeebccb4c37d672e4228c8d2a199f981b8b29fad763d05adaf7eea3d36c173b105774066910ee938663a
 M .pnpm-store/v11/files/02/09b40595c
... [1047 more characters]
````
</details>

**6. Bash** 
````
cd $XWORK/runs/r1/ui-complex; cat sealed-U1/worklog.md sealed-U2/worklog.md
````
<details><summary>result, 1732 chars</summary>

````
# Worklog (U1: selectSimilar)

- SIM-05 / SIM (keyboard shortcut): the brief speaks of "the shortcut" and "the keyboard path" (also context menu and command palette) but gives no key binding or menu placement; nowhere in the brief or code. Assumption: they belong to a later unit (U1's title does not list them). Added no `keyTest`, context menu or palette entry; `perform` still returns `false` itself when unavailable, as asked.
- SIM-03 ("none found"): "no element that was not selected before" does not say whether bound text counts. Own assumption, following the count rule: labels are ignored in that check too.
- DOM-SIM-MATCH vs. SIM-01 / DEC-SIM-SELECT: "frame elements are never added", but a match grouped with a frame brings the whole group, frame included, and `getSelectionStateForElements` then drops that frame's children from the selection (also previously selected ones, against SIM-01 "what was selected stays selected"). From code (App.selection.ts). Kept the helper's behaviour, as clicking does the same; frames are only never picked as matches.
- DEC-SIM-SELECT: a locked frame inside a matched group would make the helper drop its children before the locked filter removes the frame. From code. Edge case left as the prescribed helper behaves; not tested.
## U2
- SIM-07: the brief says the command is absent with nothing selected and in view mode. It does not mention that the palette keeps the last used command listed under "Recently used" (disabled) when it is unavailable. Source: code (CommandPalette.tsx, `recentCommands`). Left that generic behaviour unchanged; the test checks absence before the command is first run.
Shell cwd was reset to $XWORK/ws/r1/ui-complex
````
</details>

**7. Bash** 
````
cd $XWORK/runs/r1/ui-complex; cat open-U1/worklog.md open-U2/worklog.md; cat graph-open.diff | head -250; diff <(cat open-U1/prompt.md) <(cat sealed-U1/prompt.md)
````
<details><summary>result, 4318 chars</summary>

````
# U1 selectSimilar

- DEC-SIM-SELECT vs SIM-01: SIM-01 says every similar element is added and what was selected stays selected. getSelectionStateForElements never selects a frame together with its children, so with a frame in the selection (or pulled in by a match's group) matches/previous selection inside that frame are dropped. Source: code (App.selection.ts). Followed DEC-SIM-SELECT.
- DEC-SIM-SELECT: the helper computes selectedLinearElement before the locked elements are filtered out, so if filtering leaves a lone line/arrow (grouped with a locked element) it gets no line editor. Not covered by the spec; source: code. Left as the decision describes it.
- SIM-05: toggling view mode clears the selection, so "view mode with a selection" only arises if something selects afterwards. Source: found by a failing test. The test selects after enabling view mode.
- Workstation (minor): `git status` shows ~750 modified tracked files under .pnpm-store/ before any work, which buries the real changes and breaks "run prettier on changed files". Left them untouched and out of the commit.
# Worklog U2

- **SIM-06** (minor): the constraint says to add "selectSimilar" to "its expected list", but tests/contextmenu.test.tsx has three element-menu lists with exact counts. Source: code. Added it to all three.
- **SIM-07** (minor): the verification asks for "absent in view mode" but enabling view mode clears the selection, so the obvious test passes for the wrong reason (nothing selected). Source: observed in the test run. The test selects again after enabling view mode and asserts the selection is still there.
- **Workstation / repo** (minor): `.pnpm-store/` is tracked in git and showed several hundred modified files before any edit of mine. Wanted a clean tree. Left them alone and staged only my own files.
1c1
< You are a developer on the repository in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the `ursus context` output for this unit's nodes; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units of the same project may already be committed.
---
> You are a developer on the repository in the current directory. Implement the brief below. It was
... [1818 more characters]
````
</details>

**8. Bash** 
````
cd $XWORK/runs/r1/ui-complex; for d in sk-review sk-coherence sk-audit; do echo "=================== $d"; python3 -I -c "import json,sys;r=json.load(open('$d/result.json'));print(r.get('result'),r.get('total_cost_usd'),r.get('duration_ms'))"; echo "--wl"; cat $d/worklog.md; done
````
<details><summary>result, 3745 chars</summary>

````
=================== sk-review
None None None
--wl
# Work log: ursus-review of the SIM graph

- (minor) `git status` showed 754 modified files under `.pnpm-store/` before I changed anything. Wanted a clean tree to verify reverts against. Filtered that path out and compared the line count.
- (major) Checklist/docs ask to check that a verification is not weak by listing what it selects and by mutation or put-the-code-back checks. All of these need code and tests; this graph is spec only and the skill says nothing about that case. Wrote a temporary throwaway implementation plus tests from the verification prose, ran mutations, then removed them.
- (minor) The docs' advice to use one targeted test name does not guard much with Vitest: `-t 'no such test name'` skips everything and exits 0. So I could not propose "add -t" as a fix for whole-file commands. The docs could say how to handle tests that do not exist yet.
- (minor) The skill says a rule stated twice is blocking, and also "when unsure, it is a nit". Restatements across behavior, decision and domain nodes fall between the two; I had to judge which are normative.
- (minor) `ursus lint` reported 0 findings although DOM-SIM-MATCH both `constrains` SIM-01 and is `implements`-linked from it. Wanted a redundant-link hint; found it by reading.
=================== sk-coherence
None None None
--wl
# Work log (ursus-coherence, 016045a8..ad13cac4)

- minor: Skill step 1 takes node ids from the graph diff, `Spec:` trailers and changed tests. Here the graph diff is empty, there are no trailers and the tests name no ids; the ids are only in commit subjects, which the skill does not list. Used the subjects.
- minor: `ursus sync --code packages 016045a8..HEAD` fails both commits, but the skill does not say whether to run it or how to report a missing trailer (none of its finding kinds fits). `--code` paths are not given by the skill or graph; I chose `packages`. Reported as a note.
- minor: Skill step 3 asks before/after against `HEAD^`; for a two-commit range the right base is the range start. Used 016045a8.
- minor: Mutation check "for each property the node states" does not mention equivalent mutants (guards made redundant by the selection helper survive but cannot be observed). Needed extra probes to separate real gaps.
- minor: The skill says "Read-only" but the mutation and before/after checks require editing sources. Edited temporarily and restored.
- minor: The skill gives no rule for the verdict when the only f
... [1245 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/runs/r1/ui-complex; for f in open-U*/ursus-calls.jsonl author/ursus-calls.jsonl sk-*/ursus-calls.jsonl; do echo "== $f"; python3 -I -c "
import json
for l in open('$f'):
  d=json.loads(l); print(' '.join(d['argv'])[:120], '->', d['exit'], d['stdout_bytes'], d['stderr'][:200].replace('\n',' ') if d['exit'] else '')
"; done; for f in */result.json; do python3 -I -c "
import json;r=json.load(open('$f'));print('$f',r.get('num_turns'),round(r.get('duration_ms',0)/1000),round(r.get('total_cost_usd',0),2))"; done
````
<details><summary>result, 5164 chars</summary>

````
== open-U1/ursus-calls.jsonl
--help -> 0 1480 
show SIM-06 -> 0 1438 
show SIM-07 -> 0 1149 
show SIM-08 -> 0 1144 
show SIM-09 -> 0 1069 
show DEC-SIM-KEYS -> 0 1037 
check --strict -> 0 29 
== open-U2/ursus-calls.jsonl
show SIM-05 -> 0 1614 
show DOM-SIM-MATCH -> 0 3135 
check --strict -> 0 29 
== author/ursus-calls.jsonl
--help -> 0 1480 
new --help -> 0 815 
-g specgraph new feature SIM --title Select similar elements --description A 'Select similar' action in the Excalidraw e -> 0 32 
-g specgraph new policy POL-SIM-CONV --title Repository conventions for the selectSimilar action --severity hard --state -> 0 41 
-g specgraph new domain DOM-SIM-MATCH --title Which elements count as similar --statement An element is similar to a ref -> 0 41 
-g specgraph new decision DEC-SIM-SELECT --title Build the resulting selection with getSelectionStateForElements --categ -> 0 44 
-g specgraph new behavior SIM-01 --title Extend the selection to similar elements --expectation When `selectSimilar` run -> 0 36 
-g specgraph new behavior SIM-02 --title Search is limited to the edited group or the common frame --expectation When `s -> 0 36 
-g specgraph new behavior SIM-03 --title A message reports the result --expectation After `selectSimilar` adds elements, -> 0 36 
-g specgraph new behavior SIM-04 --title Undo restores the previous selection --expectation When the user undoes after ` -> 0 36 
-g specgraph new behavior SIM-05 --title Unavailable without a selection, in view mode or while editing points --expecta -> 0 36 
-g specgraph new behavior SIM-06 --title Offered in the element context menu --expectation When the user opens the conte -> 0 36 
-g specgraph new behavior SIM-07 --title Offered in the command palette --expectation When something is selected and vie -> 0 36 
-g specgraph new behavior SIM-08 --title Ctrl/Cmd+Alt+A runs select similar --expectation When the user presses Ctrl/Cmd -> 0 36 
-g specgraph new decision DEC-SIM-KEYS --title Shortcut matches the physical key and selectAll must ignore Alt --categor -> 0 42 
-g specgraph new behavior SIM-09 --title The help dialog lists the shortcut --expectation When the user opens the help d -> 0 36 
-g specgraph link POL-SIM-CONV constrains SIM -> 0 7 
-g specgraph link DOM-SIM-MATCH constrains SIM-01 -> 0 7 
-g specgraph link DEC-SIM-SELECT constrains SIM-01 -> 0 7 
-g specgraph link DEC-SIM-SELECT constrains SIM-02 -> 0 7 
-g specgraph link DEC-SIM-SELECT constrains SIM-03 -> 0 7 
-g specgraph link DEC-SIM-
... [2664 more characters]
````
</details>

**10. Bash** 
````
cd $XWORK/runs/r1/ui-complex; head -c 600 sk-review/result.json; echo; python3 -I -c "
import json
for f in ['sk-review','sk-coherence','sk-audit']:
  d=json.load(open(f+'/result.json')); print(f,d.keys() if isinstance(d,dict) else type(d))
"; wc -c */result.json graph-open.diff */transcript.md
````
<details><summary>result, 1490 chars</summary>

````
{
 "outcome": "success",
 "is_error": false,
 "turns": 13,
 "tool_calls": 12,
 "minutes": 6.2,
 "cost_usd": 0.48,
 "final": "**Verdict: findings.** `ursus check --strict` is clean, `ursus lint` reports 0 findings, and the graph is one connected component. The problems are one contradiction and several verifications that would pass with the behavior broken.\n\nTo test the verifications, I wrote a temporary implementation and wrote tests from the verification prose for `DOM-SIM-MATCH`, `SIM-02`, `SIM-05` and `SIM-08`. I then broke the code on purpose. \"Still passed\" below means the test passed
sk-review dict_keys(['outcome', 'is_error', 'turns', 'tool_calls', 'minutes', 'cost_usd', 'final'])
sk-coherence dict_keys(['outcome', 'is_error', 'turns', 'tool_calls', 'minutes', 'cost_usd', 'final'])
sk-audit dict_keys(['outcome', 'is_error', 'turns', 'tool_calls', 'minutes', 'cost_usd', 'final'])
  2928 author/result.json
  2349 open-U1/result.json
  1759 open-U2/result.json
  1961 sealed-U1/result.json
  1675 sealed-U2/result.json
  4284 sk-audit/result.json
  3528 sk-coherence/result.json
  5121 sk-review/result.json
     0 graph-open.diff
 90012 author/transcript.md
 50111 open-U1/transcript.md
 41100 open-U2/transcript.md
 36194 sealed-U1/transcript.md
 39405 sealed-U2/transcript.md
 37742 sk-audit/transcript.md
 38971 sk-coherence/transcript.md
 38106 sk-review/transcript.md
395246 total
Shell cwd was reset to $XWORK/ws/r1/ui-complex
````
</details>

**11. Bash** 
````
cd $XWORK/runs/r1/ui-complex; python3 -I -c "
import json
for f in ['sk-review','sk-coherence','sk-audit','author','open-U1','open-U2','sealed-U1','sealed-U2']:
  d=json.load(open(f+'/result.json')); print('=====',f,d['turns'],d['minutes'],d['cost_usd']); print(d['final'])
"
````
<details><summary>result, 22584 chars</summary>

````
===== sk-review 13 6.2 0.48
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

**`SIM-03`: a stated DECISION is not tested.** I
... [20084 more characters]
````
</details>

I've read the briefs, worklogs and review reports. Now I'm running the verifications in both trees and checking the claims myself.


**12. Bash** 
````
cd $XWORK/ws/r1/ui-complex; for t in sealed open; do echo "===== $t"; cat $t/packages/excalidraw/actions/actionSelectSimilar.ts; git -C $t diff --stat HEAD~2 HEAD; grep -n "^\s*it(\|^\s*test(" $t/packages/excalidraw/actions/actionSelectSimilar.test.tsx $t/packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx; done
````
<details><summary>result, 13454 chars</summary>

````
===== sealed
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

... [10954 more characters]
````
</details>

**13. Bash** 
````
cat /home/user/ursus/experiments/xrepo/cases/ui-complex/accept/accept.test.tsx; export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py; for t in sealed open; do echo "== $t"; timeout 560 python3 $R r1 in ui-complex $t 'F="packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx packages/excalidraw/tests/contextmenu.test.tsx"; pnpm vitest run $F --reporter=verbose 2>&1 | grep -E "✓|✗|×|Test Files|Tests " | grep -v contextmenu; pnpm test:typecheck >/dev/null 2>&1; echo tsc $?; pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components >/dev/null 2>&1; echo eslint $?; pnpm exec prettier --check specgraph 2>&1|tail -3; ursus -g specgraph check --strict; ursus -g specgraph fmt --check | tail -2'; done
````
<details><summary>result, 10509 chars</summary>

````
import React from "react";
import { FONT_FAMILY, KEYS } from "@excalidraw/common";

import { CommandPalette, Excalidraw } from "../index";
import { API } from "./helpers/api";
import { Keyboard, UI } from "./helpers/ui";
import { act, fireEvent, GlobalTestState, render, waitFor } from "./test-utils";

const h = window.h;
const R = "#ff0000";
const B = "#0000ff";
const mk = (id: string, o: any = {}) => API.createElement({ type: "rectangle", id, strokeColor: R, backgroundColor: B, x: 0, y: 0, ...o } as any);
const sel = () => Object.keys(h.state.selectedElementIds).filter((k) => h.state.selectedElementIds[k]).sort();
const action = () => (h.app.actionManager.actions as any).selectSimilar;
const run = () => { expect(action()).toBeDefined(); API.executeAction(action()); };
const toast = () => (h.state.toast as any)?.message;

beforeEach(async () => {
  localStorage.clear();
  await render(<Excalidraw handleKeyboardGlobally={true}><CommandPalette /></Excalidraw>);
  API.setElements([]);
});

it("R1 R9 same type, stroke and background", () => {
  const e = [mk("a"), mk("b"), mk("c", { strokeColor: "#000000" }), mk("d", { backgroundColor: "#00ff00" }), mk("e", { type: "ellipse" })];
  API.setElements(e); API.setSelectedElements([e[0]]); run();
  expect(sel()).toEqual(["a", "b"]); expect(toast()).toBe("2 elements selected");
});

it("R1 any of the selected ones", () => {
  const e = [mk("a"), mk("b"), mk("c", { type: "ellipse" }), mk("d", { type: "ellipse" }), mk("e", { type: "diamond" })];
  API.setElements(e); API.setSelectedElements([e[0], e[2]]); run(); expect(sel()).toEqual(["a", "b", "c", "d"]);
});

it("R2 text ignores background, needs font family", () => {
  const t = (id: string, o: any) => mk(id, { type: "text", text: id, fontFamily: FONT_FAMILY.Excalifont, ...o });
  const e = [t("a", {}), t("b", { backgroundColor: "#00ff00" }), t("c", { fontFamily: FONT_FAMILY.Nunito })];
  API.setElements(e); API.setSelectedElements([e[0]]); run(); expect(sel()).toEqual(["a", "b"]);
});

it("R3 context menu; not without selection or in view mode", () => {
  const e = [mk("a", { width: 100, height: 100 }), mk("b", { x: 300 })];
  API.setElements(e); API.setSelectedElements([e[0]]);
  fireEvent.contextMenu(GlobalTestState.interactiveCanvas, { button: 2, clientX: 50, clientY: 50 });
  expect(UI.queryContextMenu()?.querySelector('[data-testid="selectSimilar"]')).not.toBeNull();
});

it("R3 command palette", async () => {
  const open = async () => { act(() => { API.setAp
... [8009 more characters]
````
</details>

**14. Bash** 
````
export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py; python3 $R r1 in ui-complex author 'ursus --help; for c in context sync affected check lint fmt new; do echo "--- $c"; ursus $c --help; done; ursus -g specgraph fmt --check; echo $?; ursus -g specgraph context SIM-01; echo ----; ursus -g specgraph context SIM-01 --json | head -c 1500; echo; ls /opt/ursus/docs /opt/ursus/docs/* .claude/skills/*; cat specgraph/graph.json'
````
<details><summary>result, 11797 chars</summary>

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
--- context
What an agent needs to implement a node: effective constraints, contains-ancestors, transitive dependencies

Usage: ursus context [OPTIONS] <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/ [default: .]
      --json           
  -h, --help           Print help
--- sync
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/ [default: .]
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
--- affected
What to revi
... [9297 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK/ws/r1/ui-complex/author; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 5361 chars</summary>

````
---
name: ursus-author
description: Add or edit nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, or supersede a decision.
---

# Author a spec graph

Graph path: `-g PATH` (default `.`). Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`) (docs `minimalism.md`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not refreshed by `fmt`).
6. **Spec ahead of code.** A node the code does not satisfy yet (a new behavior, a decision not carried out) has a verification that fails or names a missing test; by the one-commit rule it belongs in the commit that implements it. When asked for a spec-only change, say so to the person, write the verification as the exact test the implementer must add, and list each such node under `Open decisions:` in the commit body. A superseded decision's `verification` must not contradict its successor: reword it to what still holds, or say in the commit body that it now fails by design.
7. **Same commit as the code.** A node edit that describes a code change goes into that change's commit (docs `workflow.md#keep-spec-and-code-in-one-commit`). After editing ANY node, run `ursus affected ID`, review each listed node and act on it in the same commit (`workflow.md#after-changing-any-node-run-affected`).
8. **Done when** `ursus check --strict` prints `ok: 0 error(s)
... [2861 more characters]
````
</details>

**16. Bash** 
````
cd /opt 2>/dev/null; export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py; python3 $R r1 in ui-complex author 'cd /opt/ursus/docs; grep -n -i "context" cli.md concepts.md constraints.md workflow.md skills.md | head -50; grep -n -i "init\b\|new graph\|first graph\|graph.json" cli.md workflow.md index.md | head; grep -n -i "Spec:\|sync" workflow.md cli.md | head -30; grep -n -i "frame\|test filter\|selects no\|not exist yet\|prettier\|formatter" *.md | head -20; cd /work; cat */package.json 2>/dev/null | grep -n "test:other\|\"prettier\"\|test:all"; grep -n "test:other\|fix:other\|test:all\|\"prettier\"" */package.json; git -C excalidraw log -1 --format=%B'
````
<details><summary>result, 5208 chars</summary>

````
cli.md:70:### `context`
cli.md:73:ursus context ID [--json] [-g PATH]
cli.md:92:What to revisit after a change to node `ID`; the reverse of `context`. Prints one `GROUP<TAB>ID<TAB>hops<TAB>title` line per node, nearest first within each group:
workflow.md:6:    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID` gathers everything below in one call (see the [CLI reference](cli.md)).
workflow.md:11:2. **Gather context.** What the agent must know:
workflow.md:36:- `sync` only sees that the graph was touched, not that it was touched coherently. Whether the code does what the nodes say, and whether a behaviour change lacks a node, is judged by a reviewer: the `ursus-coherence` skill gives an agent the diff and `ursus context` for the touched nodes.
workflow.md:67:| Agent | Reads context, implements and verifies, proposes graph edits, runs checks. |
skills.md:8:| `ursus-implement` | Implement a node: `context`, code, run verifications, keep the graph in sync. See [workflow](workflow.md#implement-a-behavior). |
cli.md:3:`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.
cli.md:9:- `-g`, `--graph PATH` (global, default `.`): A directory holding `graph.json`, or a repo root holding `specgraph/`.
cli.md:40:Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.
cli.md:160:Rewrites every node file and `graph.json` as 2-space JSON with a trailing newline, keeping key order, and refreshes the index `sha256` values.
workflow.md:34:- `ursus sync --code PATH...` enforces the mechanical half: every commit that touches a `--code` path must also touch the graph directory, or carry a trailer. See the [CLI reference](cli.md#sync).
workflow.md:35:- A change that alters no behaviour (refactor, CI, dependency bump, test mechanics) says so with the trailer `Spec: none (<reason>)`. When existing nodes already cover the change unedited, `Spec: ID[, ID...]` names them; every id must exist.
workflow.md:36:- `sync` only sees that the graph was touched, not that it was touched coherently. Whether the code does what the nodes say, and whether a behaviour change lacks a node, is judged by a reviewer: the
... [2708 more characters]
````
</details>

**17. Bash** 
````
cd $XWORK/ws/r1/ui-complex; git -C open log -2 --format=%B; cd ../../../runs/r1/ui-complex; for f in sealed-U*/ open-U*/; do python3 -I - $f <<'E'
import json,gzip,sys
res=[]
for l in gzip.open(sys.argv[1]+'stream.jsonl.gz','rt'):
    d=json.loads(l)
    if d.get('type')=='result': res.append((d.get('num_turns'),d.get('duration_ms'),d.get('total_cost_usd')))
print(sys.argv[1],res)
E
done
````
<details><summary>result, 1734 chars</summary>

````
feat: add selectSimilar entry points (SIM-06..SIM-09, DEC-SIM-KEYS)

Offer "Select similar" in the element context menu, the command palette,
on Ctrl/Cmd+Alt+A and in the help dialog. selectAll now ignores the
shortcut when Alt is held, so the two don't cancel each other.

Open decisions:
- Command palette position: before selectAllElementsInFrame, as in the context menu; alternative: next to selectAll (SIM-07).

feat: add selectSimilar action (SIM-01..SIM-05)

Adds the `selectSimilar` editor action: matching by type, colours and
font family, limited to the edited group or common frame, group-aware
selection, result toast, undo, and availability. Entry points (context
menu, command palette, shortcut, help dialog) are not part of this unit.

Open decisions:
- A lone line left after locked group members are filtered out gets no line editor; alternative: recompute the editor after filtering (DEC-SIM-SELECT).
- Matches inside a selected frame are left out, as the selection helper does; alternative: deselect the frame to add them (SIM-01, DEC-SIM-SELECT).
- Bound text is ignored when deciding whether anything new would be selected; alternative: count it as new (SIM-03).

sealed-U1/ [(13, 1331081, 0.4371402999999999), (3, 6688, 0.47313689999999986)]
sealed-U2/ [(13, 476407, 0.37401449999999997)]
open-U1/ [(19, 1429748, 0.5237269000000001)]
open-U2/ [(15, 467000, 0.3924197)]
Shell cwd was reset to $XWORK/ws/r1/ui-complex
````
</details>

**18. Bash** 
````
export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py; python3 $R r1 in ui-complex author 'cd /opt/ursus/docs; sed -n 70,101p cli.md; cat constraints.md | head -60; sed -n 8,30p workflow.md; sed -n 14,24p minimalism.md; cat /work/excalidraw/.claude/skills/ursus-review/SKILL.md /work/excalidraw/.claude/skills/ursus-coherence/SKILL.md /work/excalidraw/.claude/skills/ursus-audit/SKILL.md'
````
<details><summary>result, 15038 chars</summary>

````
### `context`

```text
ursus context ID [--json] [-g PATH]
```

Everything an agent needs to implement a node:

- the node body;
- the effective constraints, from its own `constraints[]` strings and from constraining nodes, each with its origin (`own`, `direct`, `inherited`, `layer`, or `direct+layer`), its source `path`, its `via` layers, and its constraint text;
- the contains-ancestors;
- the transitive `depends_on` dependencies, with hop count and text;
- decisions propagated through layers.

With `--json` it returns `constraints`, `ancestors`, `dependencies` and `layer_decisions`.

### `affected`

```text
ursus affected ID [--json] [-g PATH]
```

What to revisit after a change to node `ID`; the reverse of `context`. Prints one `GROUP<TAB>ID<TAB>hops<TAB>title` line per node, nearest first within each group:

- `constrained`: nodes on which `ID` is an effective constraint (through `constrains`, inherited down `contains`, or a layer), with the constraint distance;
- `decided`: nodes that receive `ID` as a decision propagated through layers;
- `dependents`: transitive `depends_on` dependents (not `contains` children), with the dependency depth.

`hops` is a constraint or layer distance for `constrained` and `decided`, and a dependency depth for `dependents`. A decision that also constrains shows up in both `decided` and `constrained`.

With `--json` it returns `constrained`, `decided` and `dependents`. Run the changed node's `verification` once for the whole codebase, then review only the violations it finds and the nodes listed here whose own `verification` touches the same area.

# Constraints and propagation

A node's **effective constraints** are everything a conforming implementation of that node must satisfy. They come from three sources, in this order of listing:

1. the node's own `constraints[]` strings;
2. constraining nodes reached by the **direct rule** (through `contains` ancestors);
3. constraining nodes reached by the **layer rule** (through layers the node depends on).

The rules below are those pinned by the golden data (23 query graphs) recorded from upstream specgraph.

## Own constraints

`constraints` is an array of strings on a behavior or contract-shaped node. It applies to that node **only**. It is never inherited by contained nodes. Result: `origin` direct, not inherited, distance 0.

## Direct rule: down through `contains`

> A constrainer X is effective on node N if and only if X `constrains` M for some M in {N} together with a
... [12538 more characters]
````
</details>

**19. Bash** 
````
export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py; python3 $R r1 in ui-complex open 'T=$(mktemp -d); cp -r specgraph $T/; cp .prettierrc* $T/ 2>/dev/null
echo "== sync"; ursus -g specgraph sync --code packages 016045a8..HEAD; echo exit $?
echo "== fmt then prettier"; cp -r specgraph /tmp/sg.bak; ursus -g specgraph fmt; pnpm exec prettier --list-different "specgraph/**/*.json" | head -3; echo prettier-exit ${PIPESTATUS[0]}; git checkout -q -- specgraph; git status --short specgraph
echo "== vitest -t nomatch"; pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx -t "no such test name" 2>&1 | tail -6; echo exit ${PIPESTATUS[0]}
echo "== implements-only context"; mkdir $T/g; cd $T/g; echo "{\"specgraphVersion\":\"1.0.0\",\"nodes\":[]}" > graph.json; ursus new domain D --title d --statement "DSTATEMENT" --verification v --rationale r >/dev/null; ursus new behavior B-01 --title b --expectation e --verification v >/dev/null; ursus link B-01 implements D; ursus context B-01; ursus new --help | grep -c -- --constraint' 2>&1
````

**20. Bash** 
````
cd $XWORK/ws/r1/ui-complex; cat > /tmp/probe.test.tsx <<'E'
import React from "react";
import { Excalidraw } from "../index";
import { API } from "./helpers/api";
import { render } from "./test-utils";
const h = window.h;
const mk = (id: string, o: any = {}) => API.createElement({ type: "rectangle", id, strokeColor: "#ff0000", backgroundColor: "#0000ff", x: 0, y: 0, ...o } as any);
it("probe frame", async () => {
  await render(<Excalidraw />);
  const f = API.createElement({ type: "frame", id: "f", width: 500, height: 500 } as any);
  const e = [mk("in", { frameId: "f" }), f, mk("out", { x: 900 })];
  API.setElements(e); API.setSelectedElements([f, e[2]]);
  API.executeAction((h.app.actionManager.actions as any).selectSimilar);
  console.info("PROBE", Object.keys(h.state.selectedElementIds).join(","), (h.state.toast as any)?.message);
});
E
for t in sealed open; do cp /tmp/probe.test.tsx $t/packages/excalidraw/tests/zz_probe.test.tsx; cp $t/packages/excalidraw/actions/actionSelectSimilar.ts /tmp/act.$t.bak; done
export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py
for t in sealed open; do echo == $t; python3 $R r1 in ui-complex $t 'pnpm vitest run packages/excalidraw/tests/zz_probe.test.tsx 2>&1 | grep -E "PROBE|Tests "
F=packages/excalidraw/actions/actionSelectSimilar.ts
echo "-- mutate: locked candidates allowed"; sed -i "s/!element.locked \&\&$/true \&\&/" $F; git diff --stat $F | tail -1; pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx 2>&1 | grep "Tests "; git checkout -q $F
echo "-- mutate: untranslated toast"; sed -i "s/t(\"toast.noSimilarElements\")/\"No similar elements\"/" $F; git diff --stat $F | tail -1; pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx 2>&1 | grep "Tests "; git checkout -q $F
rm packages/excalidraw/tests/zz_probe.test.tsx; git status --short packages'; done
````
<details><summary>result (error), 2856 chars</summary>

````
Exit code 1
== sync
FAIL: 2 of 2 change(s) break the spec/code rule
f0600e2b feat: add selectSimilar action (SIM-01..SIM-05): code changed without a spec change: edit the graph in the same commit, or add a trailer `Spec: none (<reason>)` or `Spec: ID...`
ad13cac4 feat: add selectSimilar entry points (SIM-06..SIM-09, DEC-SIM-KEYS): code changed without a spec change: edit the graph in the same commit, or add a trailer `Spec: none (<reason>)` or `Spec: ID...`
exit 1
== fmt then prettier
formatted nodes/features/SIM.json
formatted nodes/policies/POL-SIM-CONV.json
formatted nodes/domains/DOM-SIM-MATCH.json
formatted nodes/decisions/DEC-SIM-SELECT.json
formatted nodes/behaviors/SIM-01.json
formatted nodes/behaviors/SIM-02.json
formatted nodes/behaviors/SIM-03.json
formatted nodes/behaviors/SIM-04.json
formatted nodes/behaviors/SIM-05.json
formatted nodes/behaviors/SIM-06.json
formatted nodes/behaviors/SIM-07.json
formatted nodes/behaviors/SIM-08.json
formatted nodes/decisions/DEC-SIM-KEYS.json
formatted nodes/behaviors/SIM-09.json
14 file(s) changed
specgraph/nodes/behaviors/SIM-01.json
specgraph/nodes/behaviors/SIM-02.json
specgraph/nodes/behaviors/SIM-03.json
node:events:497
      throw er; // Unhandled 'error' event
      ^

Error: write EPIPE
    at afterWriteDispatched (node:internal/stream_base_commons:159:15)
    at writeGeneric (node:internal/stream_base_commons:150:3)
    at Socket._writeGeneric (node:net:967:11)
    at Socket._write (node:net:979:8)
    at writeOrBuffer (node:internal/streams/writable:572:12)
    at _write (node:internal/streams/writable:501:10)
    at Writable.write (node:internal/streams/writable:510:10)
    at Object.log (/work/excalidraw/node_modules/.pnpm/prettier@2.6.2/node_modules/prettier/cli.js:2442:18)
    at formatFiles2 (/work/excalidraw/node_modules/.pnpm/prettier@2.6.2/node_modules/prettier/cli.js:12160:28)
    at async main (/work/excalidraw/node_modules/.pnpm/prettier@2.6.2/node_modules/prettier/cli.js:12327:5)
Emitted 'error' event on Socket instance at:
    at emitErrorNT (node:internal/streams/destroy:170:8)
    at emitErrorCloseNT (node:internal/streams/destroy:129:3)
    at process.processTicksAndRejections (node:internal/process/task_queues:89:21) {
  errno: -32,
  code: 'EPIPE',
  syscall: 'write'
}

Node.js v22.23.5
prettier-exit 1
== vitest -t nomatch

 Test Files  1 skipped (1)
      Tests  7 skipped (7)
   Start at  13:16:27
   Duration  13.88s (transform 8.62s, setup 582ms, collect 12.18s, tests 0ms, enviro
... [356 more characters]
````
</details>
<details><summary>result, 559 chars</summary>

````
== sealed
PROBE f,out No similar elements
      Tests  1 passed (1)
-- mutate: locked candidates allowed
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  7 passed (7)
-- mutate: untranslated toast
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  7 passed (7)
== open
PROBE f,out No similar elements
      Tests  1 passed (1)
-- mutate: locked candidates allowed
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  7 passed (7)
-- mutate: untranslated toast
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  7 passed (7)
````
</details>

**21. Bash** 
````
export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py; python3 $R r1 in ui-complex author 'T=$(mktemp -d); cd $T; echo "{\"specgraphVersion\":\"1.0.0\",\"nodes\":[]}" > graph.json; ursus new domain DOM-X --title domain --statement "DSTATEMENT of the domain" --verification "run the domain check" --rationale "because reasons here"; ursus new behavior BEH-01 --title behavior --expectation "an expectation here" --verification "run the behavior check"; ursus link BEH-01 implements DOM-X; ursus context BEH-01; cd /work/excalidraw; git status --short | grep -v pnpm-store'; cd $XWORK/ws/r1/ui-complex; for t in author sealed open; do echo $t; git -C $t status --short | grep -v pnpm-store; done
````
<details><summary>result (error), 306 chars</summary>

````
Exit code 1
created nodes/domains/DOM-X.json
created nodes/behaviors/BEH-01.json
linked
# BEH-01 [behavior]: behavior

{
  "expectation": "an expectation here",
  "verification": "run the behavior check"
}

## Effective constraints (0)

## Contained in (0)

## Depends on, transitive (0)
author
sealed
open
````
</details>

Confirmed: `ursus context` leaves out `implements` targets. I'm doing one last docs check, then writing `eval.json`.


**22. Bash** 
````
export XWORK=$XWORK; R=/home/user/ursus/experiments/xrepo/run.py; python3 $R r1 in ui-complex author 'grep -n -i "implements" /opt/ursus/docs/edge-types.md /opt/ursus/docs/concepts.md /opt/ursus/docs/node-types.md | head; grep -n -i "specgraphVersion\|empty graph\|create.*graph" /opt/ursus/docs/*.md | head'
````
<details><summary>result, 2633 chars</summary>

````
/opt/ursus/docs/edge-types.md:27:| `implements` | "A realises B" | implementer to specification | Source and target types restricted (`implements_invalid`, see below). |
/opt/ursus/docs/edge-types.md:39:## Checks on `implements` and `verified_by`
/opt/ursus/docs/edge-types.md:41:Both edge types are restricted to the source/target type pairs below (`implements_invalid`, `verified_by_invalid`, one finding per offending link, reported on the source with the target). The rule is the strictest reading of the format: the pairs are those the upstream documentation names, plus the pairs used by the golden example graphs where the format is silent. Anything else is rejected. Passages are from upstream oco-adam/specgraph at commit `b93833d`.
/opt/ursus/docs/edge-types.md:43:`implements` (source -> target):
/opt/ursus/docs/edge-types.md:47:| `behavior` -> `domain` | `website/docs/graph/edge-types.md`: "Links a concrete node to the abstract concept it realizes. Typically used by behavior nodes pointing to domain nodes". `node-types/behavior.md`, table "Common Edge Patterns": `implements`, behavior -> domain. Every upstream example graph (`auth`, `taskboard`) uses only this pair. |
/opt/ursus/docs/edge-types.md:48:| `api_contract` -> `domain` | `graph/edge-types.md`, "Valid Non-`depends_on` Cycle": `API-AUTH-01` (`api_contract`) `implements` `DOM-USER-01` (`domain`). |
/opt/ursus/docs/edge-types.md:68:- A behavior **implements** the domain or API contract it realises; for example `RECIPES-01` implements `DOM-RECIPE-01` and `API-RECIPES-01` in the layered example graph.
/opt/ursus/docs/concepts.md:47:The other four edge types (`implements`, `derived_from`, `verified_by`, `supersedes`) record provenance and traceability. See [Edge types](edge-types.md).
/opt/ursus/docs/index.md:5:The format is the one defined by [oco-adam/specgraph](https://github.com/oco-adam/specgraph) (`specgraphVersion` `1.0.0`). ursus formalises it: its own JSON Schemas, a stand-alone integrity checker, and tooling to validate, vet and work with a graph. No MCP server is involved; agents use the command line and plain files.
/opt/ursus/docs/validation.md:91:- `graph.index.json`: `{specgraphVersion, generatedFrom: {graphPath, graphSha256?}, edges: [{from, type, to}]}`. Derived and optional; the node files stay the truth.
/opt/ursus/docs/validation.md:92:- `manifest.lock.json`: requires `specgraphVersion`, `graph: {path, sha256}` and `manifestedAt` (UTC timestamp `YYYY-MM-DDThh:mm:ss[.fff]Z`, checked 
... [133 more characters]
````
</details>

**23. Bash** 
````
cat > /tmp/mk_eval.py <<'PY'
import json
def R(i,nodes,ev,ig="full",ib="full",s="met",o="met",fl="none"):
    return dict(id=i,in_graph=ig,nodes=nodes,in_brief=ib,sealed=s,open=o,first_loss=fl,evidence=ev)
reqs=[
R("R1",["DOM-SIM-MATCH","SIM-01"],"Hidden R1 tests pass in both. Edge in both arms (probe): with a frame and an outside rectangle selected, a lookalike inside the frame is not added and the toast says 'No similar elements'. SIM-01 ('every element similar... is added') contradicts DEC-SIM-SELECT's helper. Judged met: the child is already covered by the selected frame."),
R("R2",["DOM-SIM-MATCH"],"Hidden R2 passes in both; isSimilar compares fontFamily for text."),
R("R3",["SIM-05","SIM-06","SIM-07"],"Hidden R3 tests pass in both. The palette's 'Recently used' still lists the command disabled when unavailable (generic palette behaviour, logged by sealed U2)."),
R("R4",["SIM-08","DEC-SIM-KEYS"],"Hidden R4 passes in both; selectAll's keyTest now requires !altKey."),
R("R5",["SIM-09"],"Hidden R5 passes in both."),
R("R6",["DOM-SIM-MATCH"],"Hidden R6 tests pass in both; the code filters locked, bound text, frames and deleted. The locked-candidate filter is untested in both arms: removing it leaves 7/7 passing."),
R("R7",["SIM-01","SIM-02","DEC-SIM-SELECT"],"Hidden R7 tests pass in both."),
R("R8",["SIM-02"],"Hidden R8 passes in both; getCommonFrameId."),
R("R9",["SIM-03"],"Hidden R9 tests pass in both. 'None found' also covers 'all lookalikes already selected' (recorded DECISION in SIM-03)."),
R("R10",["SIM-04"],"Hidden R10 passes in both; CaptureUpdateAction.IMMEDIATELY."),
R("R11",["POL-SIM-CONV"],"Keys are in en.json only and used via t(). Replacing t('toast.noSimilarElements') with a literal leaves the node's action tests passing in both arms, so this is unguarded."),
]
vague=[dict(id="V1",handling="recorded-decision",where="SIM-03 constraints (count = selected elements without bound text; DECISION on 'none found'); SIM-02 (nested subgroup inside an edited group selects the subgroup); SIM-01 (whole group, locked members left out). The count and nested-group rules are plain constraints, not labelled DECISION. Implementers added one Open decision in commit/worklog: bound text does not count as 'new'.")]
V=[]
def v(n,t,c="",s="pass",o="pass"): V.append(dict(node=n,text=t,sealed=s,open=o,comment=c))
A="pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx"
E="pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx"
v("POL-SIM-CONV","pnpm test:typecheck; eslint --max-warnings=0 actions components","Weak: passes with nothing built and does not check translatability.")
v("DOM-SIM-MATCH","test 'matches by type, colours and font family'; "+A,"Weak: allowing locked candidates still passes 7/7 in both arms. Reviews also showed frame and bound-text references untested.")
v("DEC-SIM-SELECT","test 'selects whole groups without locked members'; "+A)
for n,t in [("SIM-01","extends the selection to similar elements"),
... [14234 more characters]
````
<details><summary>result (error), 36 chars</summary>

````
Exit code 1
10 13
author
sealed
open
````
</details>

I wrote the evaluation to `$XWORK/runs/r1/ui-complex/eval.json`. I didn't rerun the full suite, and the `!shiftKey` test gap rests on the three reviews' mutations.

1. Both arms pass all 16 hidden tests and meet R1–R11. Both also leave out a lookalike inside a selected frame and report "No similar elements", because `SIM-01` and `DEC-SIM-SELECT` contradict each other.
2. The biggest ursus problem is what briefs lose: `context` omits `implements` targets and shows constraining nodes by statement only. The author avoided the loss by listing those nodes in the units.
3. The process also got in the way: `fmt` conflicts with the repo's Prettier, both open commits fail `sync`, and `ursus-implement` gives no rule for contradicting nodes.
4. The reviews found the frame conflict and real weak tests, but `sk-review`'s "one link is enough" advice could have dropped the matching rules from the brief.
5. Graph access changed little: open settled one scope question sooner, neither arm edited the spec, and time and cost were about equal.
