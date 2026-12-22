You are a developer on the repository in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the `ursus context` output for this unit's nodes; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units of the same project may already be committed.

Rules:
- Implement what the spec says, with tests. Follow the repository's own conventions.
- Whenever the spec leaves you without something you need, contradicts itself or the code, write it down when it happens in `/work/handoff/worklog.md`: which node, what was missing or wrong, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), and what you did. Then make the most sensible choice and go on. Log it there too when a tool, its docs or the format gets in your way: what you tried, what happened, what you wanted instead, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.

Workstation: Node 22 and pnpm; dependencies are installed. The full test suite takes minutes; run the parts that matter with `pnpm vitest run <file>` and run everything at most once at the end. Playwright with Chromium is preinstalled globally (do not download browsers).

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: selectSimilar action: matching, scope, groups, message, undo, availability):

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
  "statement": "An element is similar to a reference element when both have the same `type` and the same stroke colour, and additionally: for type `text` the same `fontFamily` (backgroundColor ignored), for every other type the same backgroundColor. A candidate is picked if it is similar to ANY one of the references (not to a mix of them).",
  "verification": [
    "Add test 'matches by type, colours and font family' to packages/excalidraw/actions/actionSelectSimilar.test.tsx and run `pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx` (all pass). The test asserts: with a selected rectangle with stroke \"#ff0000\" and transparent background, an identical one and one with stroke \"#F00\" and background \"#ff000000\" are added, while a diamond with the same colours, a rectangle with another stroke and one with another background are not; with a selected text, a text with another backgroundColor is added and one with another fontFamily is not; with two different references the lookalikes of both are added and an element mixing their colours is not; deleted, locked, bound-text and frame elements are never added."
  ],
  "metadata": {
    "rationale": "The request defines similarity by kind, stroke, background (font family for text); the remaining points settle what two implementers could read differently."
  },
  "constraints": [
    "Kind is exactly `element.type`: rectangle, stickynote, arrow, line, etc. are different kinds; variants within a type (rounded or sharp corners, elbow/curved/sharp arrows, closed or open lines, pie slices) are the same kind. Nothing else is compared (not fill style, stroke width or style, opacity, font size, roughness).",
    "DECISION (colour equality): colours are equal when they denote the same RGBA value, not when the strings are identical: \"#FF0000\", \"#ff0000\", \"#f00\" and \"red\" are equal; every fully transparent value (\"transparent\", \"#ff000000\") is equal to every other. A string that is not a parseable colour is compared as a lower-cased string. Compare stored colours, not dark-theme rendered ones. tinycolor2 is a dependency of @excalidraw/common (not of @excalidraw/excalidraw), so put the colour comparison helper in packages/common/src/colors.ts.",
    "References are the selected non-deleted elements except frames (`frame`, `magicframe`) and text bound to a container. If none remain (e.g. only a frame is selected) nothing is similar.",
    "Never a candidate: deleted elements; locked elements; text with a `containerId` (label of a shape, sticky note or arrow; `isBoundToContainer`); frames and magic frames.",
    "DECISION (locked reference): a locked element that is selected (possible through its context menu) still serves as a reference, but is not part of the resulting selection when the selection changes."
  ]
}

## Effective constraints (5)
- own: Kind is exactly `element.type`: rectangle, stickynote, arrow, line, etc. are different kinds; variants within a type (rounded or sharp corners, elbow/curved/sharp arrows, closed or open lines, pie slices) are the same kind. Nothing else is compared (not fill style, stroke width or style, opacity, font size, roughness).
- own: DECISION (colour equality): colours are equal when they denote the same RGBA value, not when the strings are identical: "#FF0000", "#ff0000", "#f00" and "red" are equal; every fully transparent value ("transparent", "#ff000000") is equal to every other. A string that is not a parseable colour is compared as a lower-cased string. Compare stored colours, not dark-theme rendered ones. tinycolor2 is a dependency of @excalidraw/common (not of @excalidraw/excalidraw), so put the colour comparison helper in packages/common/src/colors.ts.
- own: References are the selected non-deleted elements except frames (`frame`, `magicframe`) and text bound to a container. If none remain (e.g. only a frame is selected) nothing is similar.
- own: Never a candidate: deleted elements; locked elements; text with a `containerId` (label of a shape, sticky note or arrow; `isBoundToContainer`); frames and magic frames.
- own: DECISION (locked reference): a locked element that is selected (possible through its context menu) still serves as a reference, but is not part of the resulting selection when the selection changes.

## Contained in (0)

## Depends on, transitive (0)


---

# DEC-SIM-SELECT [decision]: Build the resulting selection with getSelectionStateForElements

{
  "statement": "The action computes the matching elements, then derives the new selection state with `getSelectionStateForElements(targets, nonDeletedElements, appState)` from packages/excalidraw/components/App.selection.ts (as actionFrame and actionDuplicateSelection do), where targets are the currently selected elements (minus locked ones) plus the matches. Locked elements are removed from the returned `selectedElementIds` afterwards.",
  "category": "pattern",
  "verification": [
    "Add test 'selects whole groups without locked members' to packages/excalidraw/actions/actionSelectSimilar.test.tsx and run `pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx` (all pass). The test asserts: a match inside a group selects every unlocked, non-deleted member and sets the group id in selectedGroupIds; a locked member of that group is not in selectedElementIds."
  ],
  "metadata": {
    "rationale": "The helper already does what clicking does: selects whole groups relative to the group being edited, drops bound text from targets, stops a frame and its children being selected together and sets the linear element editor. Hand-building selectedElementIds, as actionSelectAll does, gets these wrong. It adds all non-deleted group members, including locked ones, hence the filter afterwards."
  }
}

## Effective constraints (0)

## Contained in (0)

## Depends on, transitive (0)


---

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
- DEC-SIM-SELECT (Build the resulting selection with getSelectionStateForElements) [direct]: The action computes the matching elements, then derives the new selection state with `getSelectionStateForElements(targets, nonDeletedElements, appState)` from packages/excalidraw/components/App.selection.ts (as actionFrame and actionDuplicateSelection do), where targets are the currently selected elements (minus locked ones) plus the matches. Locked elements are removed from the returned `selectedElementIds` afterwards.

## Contained in (1)
- SIM (Select similar elements) [1 hop(s)]

## Depends on, transitive (0)


---

# SIM-02 [behavior]: Search is limited to the edited group or the common frame

{
  "expectation": "When `selectSimilar` runs while a group is being edited or with all selected elements in one frame, only that group or frame is searched.",
  "verification": "Add test 'limits the search to the edited group or common frame' to packages/excalidraw/actions/actionSelectSimilar.test.tsx and run `pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx` (all pass). The test asserts: with a group being edited, a lookalike outside the group is not selected and editingGroupId is unchanged; with the selection in one frame, lookalikes outside the frame and in another frame are not selected; with selected elements in two different frames, an unframed lookalike is selected.",
  "constraints": [
    "While `appState.editingGroupId` is set, candidates are only elements whose groupIds include it, and editingGroupId stays set; a match in a nested subgroup selects that subgroup.",
    "`getCommonFrameId(selected)` from @excalidraw/element (selected without bound text) gives the common frame: non-null means candidates need that `frameId`. It is null if the selection spans frames, has an unframed element or contains a frame; then the whole canvas is searched, including elements inside frames.",
    "DECISION: both limits apply together (intersection) when editing a group whose selection is in one frame."
  ]
}

## Effective constraints (5)
- own: While `appState.editingGroupId` is set, candidates are only elements whose groupIds include it, and editingGroupId stays set; a match in a nested subgroup selects that subgroup.
- own: `getCommonFrameId(selected)` from @excalidraw/element (selected without bound text) gives the common frame: non-null means candidates need that `frameId`. It is null if the selection spans frames, has an unframed element or contains a frame; then the whole canvas is searched, including elements inside frames.
- own: DECISION: both limits apply together (intersection) when editing a group whose selection is in one frame.
- POL-SIM-CONV (Repository conventions for the selectSimilar action) [inherited]: The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.
- DEC-SIM-SELECT (Build the resulting selection with getSelectionStateForElements) [direct]: The action computes the matching elements, then derives the new selection state with `getSelectionStateForElements(targets, nonDeletedElements, appState)` from packages/excalidraw/components/App.selection.ts (as actionFrame and actionDuplicateSelection do), where targets are the currently selected elements (minus locked ones) plus the matches. Locked elements are removed from the returned `selectedElementIds` afterwards.

## Contained in (1)
- SIM (Select similar elements) [1 hop(s)]

## Depends on, transitive (1)
- SIM-01 (Extend the selection to similar elements) [1 hop(s)]: When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.


---

# SIM-03 [behavior]: A message reports the result

{
  "expectation": "After `selectSimilar` adds elements, a toast says how many elements are selected; when it adds none, the toast says \"No similar elements\" and the selection is unchanged.",
  "verification": "Add test 'reports the number of selected elements or no match' to packages/excalidraw/actions/actionSelectSimilar.test.tsx and run `pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx` (all pass). The test asserts: h.state.toast.message is \"3 elements selected\" for three lookalikes; with a labelled container among them the label is not counted; with no lookalike, and on running the action a second time, it is \"No similar elements\" and selectedElementIds is unchanged; with a selected locked rectangle and one unlocked lookalike it is \"1 element selected\" and only the unlocked one is selected.",
  "constraints": [
    "The toast is set by returning `appState.toast: { message }` from perform.",
    "The count is the number of selected elements in the resulting selection, not counting text bound to a container (which group selection puts into selectedElementIds).",
    "DECISION: \"none found\" means the resulting selection would contain no element that was not selected before, also when lookalikes exist but are all selected already. Then selectedElementIds, selectedGroupIds and editingGroupId are not touched (locked elements included) and no undo entry is made (`CaptureUpdateAction.EVENTUALLY`)."
  ]
}

## Effective constraints (5)
- own: The toast is set by returning `appState.toast: { message }` from perform.
- own: The count is the number of selected elements in the resulting selection, not counting text bound to a container (which group selection puts into selectedElementIds).
- own: DECISION: "none found" means the resulting selection would contain no element that was not selected before, also when lookalikes exist but are all selected already. Then selectedElementIds, selectedGroupIds and editingGroupId are not touched (locked elements included) and no undo entry is made (`CaptureUpdateAction.EVENTUALLY`).
- POL-SIM-CONV (Repository conventions for the selectSimilar action) [inherited]: The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.
- DEC-SIM-SELECT (Build the resulting selection with getSelectionStateForElements) [direct]: The action computes the matching elements, then derives the new selection state with `getSelectionStateForElements(targets, nonDeletedElements, appState)` from packages/excalidraw/components/App.selection.ts (as actionFrame and actionDuplicateSelection do), where targets are the currently selected elements (minus locked ones) plus the matches. Locked elements are removed from the returned `selectedElementIds` afterwards.

## Contained in (1)
- SIM (Select similar elements) [1 hop(s)]

## Depends on, transitive (1)
- SIM-01 (Extend the selection to similar elements) [1 hop(s)]: When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.


---

# SIM-04 [behavior]: Undo restores the previous selection

{
  "expectation": "When the user undoes after `selectSimilar` changed the selection, the selection from before the action is restored.",
  "verification": "Add test 'undo restores the previous selection' to packages/excalidraw/actions/actionSelectSimilar.test.tsx and run `pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx` (all pass). The test asserts: click one rectangle, execute the action, Keyboard.undo(): only the clicked rectangle is selected.",
  "constraints": [
    "Return `captureUpdate: CaptureUpdateAction.IMMEDIATELY` when the selection changes.",
    "In the test, make the initial selection in a way history records (click with the Pointer helper). A selection set only with API.setSelectedElements/setState is not captured, so undo would not return to it."
  ]
}

## Effective constraints (3)
- own: Return `captureUpdate: CaptureUpdateAction.IMMEDIATELY` when the selection changes.
- own: In the test, make the initial selection in a way history records (click with the Pointer helper). A selection set only with API.setSelectedElements/setState is not captured, so undo would not return to it.
- POL-SIM-CONV (Repository conventions for the selectSimilar action) [inherited]: The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.

## Contained in (1)
- SIM (Select similar elements) [1 hop(s)]

## Depends on, transitive (1)
- SIM-01 (Extend the selection to similar elements) [1 hop(s)]: When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.


---

# SIM-05 [behavior]: Unavailable without a selection, in view mode or while editing points

{
  "expectation": "With nothing selected, in view mode, or while a line's points are being edited, `selectSimilar` is not available and running it changes nothing.",
  "verification": "Add test 'is unavailable without a selection, in view mode or while editing points' to packages/excalidraw/actions/actionSelectSimilar.test.tsx and run `pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx` (all pass). The test asserts: h.app.actionManager.isActionEnabled(actionSelectSimilar) is false in each of the three states and true with a selected rectangle; executing it with nothing selected leaves selection and toast unchanged.",
  "constraints": [
    "The action has a `predicate` that is false in these three cases (context menu and command palette use it) and leaves `viewMode` unset/false (the ActionManager then blocks the shortcut and the palette hides it in view mode).",
    "The keyboard path does not consult predicate, so `perform` itself returns `false` in these cases (no toast).",
    "DECISION: line point editing (`selectedLinearElement.isEditing`) is treated like actionSelectAll treats it: unavailable."
  ]
}

## Effective constraints (4)
- own: The action has a `predicate` that is false in these three cases (context menu and command palette use it) and leaves `viewMode` unset/false (the ActionManager then blocks the shortcut and the palette hides it in view mode).
- own: The keyboard path does not consult predicate, so `perform` itself returns `false` in these cases (no toast).
- own: DECISION: line point editing (`selectedLinearElement.isEditing`) is treated like actionSelectAll treats it: unavailable.
- POL-SIM-CONV (Repository conventions for the selectSimilar action) [inherited]: The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.

## Contained in (1)
- SIM (Select similar elements) [1 hop(s)]

## Depends on, transitive (1)
- SIM-01 (Extend the selection to similar elements) [1 hop(s)]: When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.

