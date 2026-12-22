You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22 and pnpm; dependencies are installed. The full test suite takes minutes; run the parts that matter with `pnpm vitest run <file>` and run everything at most once at the end. Playwright with Chromium is preinstalled globally (do not download browsers).

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Select similar: choose what counts):

# SIM [feature]: Select similar elements

{
  "description": "A 'Select similar' feature in the Excalidraw editor (packages/excalidraw) that extends the selection to every element that agrees with a selected one in the things the user chooses (kind, stroke color, background color, font family), so that e.g. all red boxes can be restyled at once."
}

Rules: POL-SIM-CONV [direct]
Contains: SIM-01 (Extend the selection to similar elements), SIM-02 (Search is limited to the edited group or the common frame), SIM-03 (A message reports the result), SIM-04 (Undo restores the previous selection), SIM-05 (Unavailable without a selection, in view mode or while editing points), SIM-06 (Offered in the element context menu), SIM-07 (Offered in the command palette), SIM-08 (Ctrl/Cmd+Alt+A selects similar without the dialog), SIM-09 (The help dialog lists the shortcut), SIM-10 (The dialog shows the four criteria), SIM-11 (Select uses the ticked criteria and closes the dialog), SIM-12 (Cancel and Escape change nothing), SIM-13 (Select is disabled with nothing ticked), SIM-14 (The choice survives a reload), SIM-15 (Keys pressed in the dialog do not act on the canvas)

# SIM-01 [behavior]: Extend the selection to similar elements

{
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
  ]
}

Rules: POL-SIM-CONV [inherited], DOM-SIM-MATCH [direct], DEC-SIM-SELECT [direct], DEC-SIM-ACTIONS [direct]
Implements: DOM-SIM-MATCH
Within: SIM

# SIM-02 [behavior]: Search is limited to the edited group or the common frame

{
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
    "`getCommonFrameId(selected)` from @excalidraw/element (selected without bound text) gives the common frame: non-null means candidates need that `frameId`. It is null if the selection spans frames, has an unframed element or contains a frame; then the whole canvas is searched, including elements inside frames.",
    "DECISION: both limits apply together (intersection) when editing a group whose selection is in one frame."
  ]
}

Rules: POL-SIM-CONV [inherited], DEC-SIM-SELECT [direct]
Depends on: SIM-01
Within: SIM

# SIM-03 [behavior]: A message reports the result

{
  "expectation": "After `applySelectSimilar` adds elements, a toast says how many elements are selected; when it adds none, the toast says \"No similar elements\" and the selection is unchanged.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
      "asserts": [
        "a test 'reports the number of selected elements or no match' exists and passes",
        "h.state.toast.message is \"3 elements selected\" for three lookalikes",
        "with a labelled container among them the label is not counted",
        "with no lookalike, and on running the action a second time, it is \"No similar elements\" and selectedElementIds is unchanged",
        "with a selected locked rectangle and one unlocked lookalike it is \"1 element selected\" and only the unlocked one is selected."
      ]
    }
  ],
  "constraints": [
    "The toast is set by returning `appState.toast: { message }` from perform.",
    "The count is the number of selected elements in the resulting selection, not counting text bound to a container (which group selection puts into selectedElementIds).",
    "DECISION: \"none found\" means the resulting selection would contain no element that was not selected before, also when lookalikes exist but are all selected already. Then selectedElementIds, selectedGroupIds and editingGroupId are not touched (locked elements included) and no undo entry is made (`CaptureUpdateAction.EVENTUALLY`)."
  ]
}

Rules: POL-SIM-CONV [inherited], DEC-SIM-SELECT [direct]
Depends on: SIM-01
Within: SIM

# SIM-04 [behavior]: Undo restores the previous selection

{
  "expectation": "When the user undoes after `applySelectSimilar` changed the selection, the selection from before the action is restored.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
      "asserts": [
        "a test 'undo restores the previous selection' exists and passes",
        "click one rectangle, execute the action, Keyboard.undo(): only the clicked rectangle is selected."
      ]
    }
  ],
  "constraints": [
    "Return `captureUpdate: CaptureUpdateAction.IMMEDIATELY` when the selection changes.",
    "In the test, make the initial selection in a way history records (click with the Pointer helper). A selection set only with API.setSelectedElements/setState is not captured, so undo would not return to it."
  ]
}

Rules: POL-SIM-CONV [inherited]
Depends on: SIM-01
Within: SIM

# SIM-05 [behavior]: Unavailable without a selection, in view mode or while editing points

{
  "expectation": "With nothing selected, in view mode, or while a line's points are being edited, neither `selectSimilar` nor `applySelectSimilar` is available: running them changes nothing and opens no dialog.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
      "asserts": [
        "a test 'is unavailable without a selection, in view mode or while editing points' exists and passes",
        "isActionEnabled is false for actionSelectSimilar and actionApplySelectSimilar in each of the three states and true for both with a selected rectangle",
        "executing either with nothing selected, in view mode or while editing points leaves selection, toast and openDialog unchanged",
        "Ctrl+Alt+A with nothing selected leaves selection and toast unchanged"
      ]
    }
  ],
  "constraints": [
    "Both actions have the same `predicate`, false in these three cases (context menu and command palette use that of selectSimilar), and leave `viewMode` unset/false (the ActionManager then blocks the shortcut and the palette hides the command in view mode).",
    "The keyboard path and the dialog do not consult predicate, so both `perform`s return `false` in these cases (no toast, no dialog).",
    "DECISION: line point editing (`selectedLinearElement.isEditing`) is treated like actionSelectAll treats it: unavailable."
  ]
}

Rules: POL-SIM-CONV [inherited], DEC-SIM-ACTIONS [direct]
Depends on: SIM-01
Within: SIM

# SIM-06 [behavior]: Offered in the element context menu

{
  "expectation": "When the user opens the context menu of an element outside view mode, it offers \"Select similar\", and choosing it opens the Select similar dialog.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx",
      "asserts": [
        "a test 'context menu offers select similar' exists and passes (update the existing one)",
        "right-clicking an element shows [data-testid=\"selectSimilar\"]; clicking it shows the dialog and leaves the selection as it was; pressing \"Select\" then extends the selection",
        "the canvas menu and the view-mode element menu do not have it."
      ]
    },
    {
      "command": "pnpm vitest run packages/excalidraw/tests/contextmenu.test.tsx"
    }
  ],
  "constraints": [
    "The item is the action `selectSimilar` in the element menu of packages/excalidraw/components/App.contextMenu.tsx, directly before `actionSelectAllElementsInFrame`. Not in the canvas menu and not in the view-mode menu. It is already there; `applySelectSimilar` is in no menu.",
    "tests/contextmenu.test.tsx must keep passing without snapshot changes to the menu items."
  ]
}

Rules: POL-SIM-CONV [inherited]
Depends on: SIM-10, SIM-05 (2 hops), SIM-01 (3 hops)
Within: SIM

# SIM-07 [behavior]: Offered in the command palette

{
  "expectation": "When something is selected and view mode is off, the command palette offers \"Select similar\" and choosing it opens the Select similar dialog.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx",
      "asserts": [
        "a test 'command palette offers select similar' exists and passes (update the existing one)",
        "the command is listed once with a selection; choosing it shows the dialog, and the dialog stays open after the palette has closed",
        "it is absent with nothing selected and in view mode."
      ]
    }
  ],
  "constraints": [
    "`actionManager.actions.selectSimilar` stays in `elementsCommands` of components/CommandPalette/CommandPalette.tsx. `applySelectSimilar` is not added to the palette."
  ]
}

Rules: POL-SIM-CONV [inherited]
Depends on: SIM-10, SIM-05 (2 hops), SIM-01 (3 hops)
Within: SIM

# SIM-08 [behavior]: Ctrl/Cmd+Alt+A selects similar without the dialog

{
  "expectation": "When the user presses Ctrl/Cmd+Alt+A, the selection is extended at once with the remembered choice (DATA-SIM-CHOICE) and no dialog opens; Ctrl/Cmd+A still selects everything.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx",
      "asserts": [
        "a test 'Ctrl+Alt+A selects similar and Ctrl+A selects all' exists and passes",
        "fireEvent.keyDown(document, { key: \"a\", code: \"KeyA\", ctrlKey: true, altKey: true }) selects only lookalikes",
        "the same with key \"å\" (macOS Option) does too",
        "{ key: \"a\", code: \"KeyA\", ctrlKey: true } selects all. The first event must carry both key and code, else the clash with selectAll is not exercised.",
        "with nothing remembered all four criteria are used; no dialog is shown and openDialog stays null",
        "with a remembered choice of only strokeColor, the shortcut also selects an element of another kind with the same stroke",
        "the shortcut does not write the remembered choice"
      ]
    }
  ]
}

Rules: POL-SIM-CONV [inherited], DEC-SIM-KEYS [direct], DEC-SIM-ACTIONS [direct], DATA-SIM-CHOICE [direct]
Depends on: SIM-05, SIM-01 (2 hops)
Within: SIM

# SIM-09 [behavior]: The help dialog lists the shortcut

{
  "expectation": "When the user opens the help dialog, it lists \"Select similar\" with Ctrl/Cmd+Alt+A.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx",
      "asserts": [
        "a test 'help dialog lists the select similar shortcut' exists and passes",
        "opening the help dialog shows a row with \"Select similar\" whose keys include Ctrl, Alt and A."
      ]
    }
  ],
  "constraints": [
    "In components/HelpDialog.tsx add a <Shortcut label={t(\"labels.selectSimilar\")} shortcuts={[getShortcutKey(\"CtrlOrCmd+Alt+A\")]} /> directly after the \"Select all\" one.",
    "Add `selectSimilar` to `ShortcutName` and `shortcutMap` in actions/shortcuts.ts (context menu and palette show it from there)."
  ]
}

Rules: POL-SIM-CONV [inherited]
Depends on: SIM-08, SIM-05 (2 hops), SIM-01 (3 hops)
Within: SIM

# SIM-10 [behavior]: The dialog shows the four criteria

{
  "expectation": "When `selectSimilar` runs, a dialog opens with the heading \"Select similar\", checkboxes \"Kind\", \"Stroke color\", \"Background color\" and \"Font family\" ticked as remembered, and the buttons \"Select\" and \"Cancel\".",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/tests/selectSimilarDialog.test.tsx",
      "asserts": [
        "a test 'shows the heading, the checkboxes and the buttons' exists and passes",
        "heading, the four checkbox labels in that order and both buttons are shown",
        "with nothing remembered all four are ticked",
        "with a stored choice the checkboxes show it",
        "opening the dialog changes neither selection, toast nor the stored value"
      ]
    }
  ],
  "constraints": [
    "New component packages/excalidraw/components/SelectSimilarDialog.tsx, rendered by components/LayerUI.tsx while `openDialog?.name === \"selectSimilar\"` (like HelpDialog, not gated on `defaultUIEnabled`). Build it from `Dialog` (size \"small\"), `CheckboxItem` and `DialogActionButton`.",
    "DECISION: all four checkboxes are always shown and enabled, also when one cannot matter for the current selection (e.g. \"Font family\" with no text selected)."
  ]
}

Rules: POL-SIM-CONV [inherited], DEC-SIM-ACTIONS [direct], DATA-SIM-CHOICE [direct]
Depends on: SIM-05, SIM-01 (2 hops)
Within: SIM

# SIM-11 [behavior]: Select uses the ticked criteria and closes the dialog

{
  "expectation": "When the user presses \"Select\" in the dialog, the dialog closes, the selection is extended using the ticked criteria, and those criteria become the remembered choice.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/tests/selectSimilarDialog.test.tsx",
      "asserts": [
        "a test 'Select applies and remembers the ticked criteria' exists and passes",
        "after unticking all but \"Stroke color\" and pressing \"Select\", an element of another kind with the same stroke is selected",
        "the dialog is gone and openDialog is null",
        "the toast reports the count; with no match it says \"No similar elements\"",
        "the stored value equals the ticked boxes, also when nothing new was found",
        "one Keyboard.undo() restores the selection from before",
        "afterwards document.activeElement is the editor container"
      ]
    }
  ],
  "constraints": [
    "In this order: store the choice, close the dialog with `flushSync(() => setAppState({ openDialog: null }))`, then `actionManager.executeAction(actionApplySelectSimilar, \"ui\", criteria)`. The action result spreads the current appState, so executing before the close is flushed reopens the dialog. Then focus the editor container (as ConfirmDialog does).",
    "DECISION: the selection at the time of pressing \"Select\" is used. If the action has become unavailable meanwhile (e.g. a collaborator deleted the selected element), the dialog closes, the choice is still remembered and nothing else happens."
  ]
}

Rules: POL-SIM-CONV [inherited], DEC-SIM-ACTIONS [direct], DATA-SIM-CHOICE [direct]
Depends on: SIM-03, SIM-04, SIM-10, SIM-01 (2 hops), SIM-05 (2 hops)
Within: SIM

# SIM-12 [behavior]: Cancel and Escape change nothing

{
  "expectation": "When the user leaves the dialog by \"Cancel\" or Escape, it closes and neither the selection nor the remembered choice changes.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/tests/selectSimilarDialog.test.tsx",
      "asserts": [
        "a test 'Cancel and Escape change nothing' exists and passes",
        "for each of \"Cancel\" and Escape (keydown on the focused element inside the dialog), after unticking a box: openDialog is null, selectedElementIds is unchanged, no toast appears and the stored value is what it was (also when nothing was stored)",
        "reopening shows the previous choice, not the unticked state",
        "document.activeElement is the editor container afterwards"
      ]
    }
  ],
  "constraints": [
    "DECISION: every other way of closing (click on the backdrop, the close button shown on phones) behaves like \"Cancel\"."
  ]
}

Rules: POL-SIM-CONV [inherited], DATA-SIM-CHOICE [direct]
Depends on: SIM-10, SIM-05 (2 hops), SIM-01 (3 hops)
Within: SIM

# SIM-13 [behavior]: Select is disabled with nothing ticked

{
  "expectation": "While no checkbox is ticked, the \"Select\" button is disabled.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/tests/selectSimilarDialog.test.tsx",
      "asserts": [
        "a test 'Select is disabled with nothing ticked' exists and passes",
        "after unticking all four the button has the disabled attribute, and clicking it keeps the dialog open and changes neither selection nor stored value",
        "ticking one box enables it again"
      ]
    }
  ],
  "constraints": []
}

Rules: POL-SIM-CONV [inherited]
Depends on: SIM-10, SIM-05 (2 hops), SIM-01 (3 hops)
Within: SIM

# SIM-14 [behavior]: The choice survives a reload

{
  "expectation": "When the page is reloaded after \"Select\" was pressed, the dialog and the shortcut use the choice made then.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/tests/selectSimilarDialog.test.tsx",
      "asserts": [
        "a test 'the choice survives a reload' exists and passes",
        "after \"Select\" with only \"Stroke color\" ticked, unmounting and rendering a new <Excalidraw> (localStorage kept), the dialog shows only \"Stroke color\" ticked",
        "and in that new editor Ctrl+Alt+A selects by stroke colour only"
      ]
    }
  ],
  "constraints": []
}

Rules: POL-SIM-CONV [inherited], DATA-SIM-CHOICE [direct]
Depends on: SIM-08, SIM-11, SIM-03 (2 hops), SIM-04 (2 hops), SIM-05 (2 hops), SIM-10 (2 hops), SIM-01 (3 hops)
Within: SIM

# SIM-15 [behavior]: Keys pressed in the dialog do not act on the canvas

{
  "expectation": "While focus is in the Select similar dialog, key presses operate the dialog only and neither edit the canvas nor change the selection.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/tests/selectSimilarDialog.test.tsx",
      "asserts": [
        "a test 'keys in the dialog do not reach the editor' exists and passes",
        "run with and without handleKeyboardGlobally",
        "with one rectangle selected, keydown Enter on the focused \"Select\" button is not defaultPrevented and starts no text editing",
        "keydown Space on a checkbox is not defaultPrevented",
        "keydown Delete and Ctrl+A inside the dialog leave elements and selection unchanged",
        "Escape still closes the dialog and Tab still moves within it"
      ]
    }
  ],
  "constraints": [
    "DECISION: needed because keydown bubbles from the dialog's portal to the editor's handler, which would cancel Enter and Space on the controls and delete the selection on Delete. Stop propagation of keydown at the dialog's content (inside SelectSimilarDialog, leaving `Dialog`/`Modal` behaviour for other dialogs unchanged); Modal's Escape handling and Dialog's Tab handling must keep working."
  ]
}

Rules: POL-SIM-CONV [inherited]
Depends on: SIM-10, SIM-05 (2 hops), SIM-01 (3 hops)
Within: SIM

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## POL-SIM-CONV [policy]: Repository conventions for the selectSimilar action

{
  "statement": "The feature consists of ordinary editor actions built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.",
  "severity": "hard",
  "verification": [
    "pnpm test:typecheck",
    "pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components"
  ],
  "constraints": [
    "`actionSelectSimilar` (name \"selectSimilar\") and `actionApplySelectSimilar` (name \"applySelectSimilar\") are both defined with `register()` in packages/excalidraw/actions/actionSelectSimilar.ts, exported from actions/index.ts and listed in the `ActionName` union in actions/types.ts. Both: label `labels.selectSimilar`, icon `selectAllIcon` (no new icon), trackEvent { category: \"canvas\" }.",
    "All texts go through `t()` with keys added to packages/excalidraw/locales/en.json only; other locale files are not edited. Exact English: labels.selectSimilar = \"Select similar\" (also the dialog heading); selectSimilarDialog.kind = \"Kind\"; selectSimilarDialog.strokeColor = \"Stroke color\"; selectSimilarDialog.backgroundColor = \"Background color\"; selectSimilarDialog.fontFamily = \"Font family\"; selectSimilarDialog.select = \"Select\"; the Cancel button uses buttons.cancel = \"Cancel\"; toast.selectSimilar_one = \"1 element selected\"; toast.selectSimilar_many = \"{{count}} elements selected\"; toast.noSimilarElements = \"No similar elements\". `t()` has no plural support, hence two keys.",
    "Test notes: render <Excalidraw handleKeyboardGlobally />, use API.createElement/API.setElements and API.executeAction (tests/helpers/api.ts). Tests run as non-macOS, so Ctrl/Cmd is ctrlKey. Call `localStorage.clear()` before each test so no remembered choice leaks between tests. Existing tests that execute actionSelectSimilar and expect a selection now execute actionApplySelectSimilar."
  ]
}

## DOM-SIM-MATCH [domain]: Which elements count as similar

{
  "statement": "Similarity is judged per pair (candidate, reference) against a choice of four criteria, `SimilarityCriteria = { kind, strokeColor, backgroundColor, fontFamily }` (booleans; in the UI \"Kind\", \"Stroke color\", \"Background color\", \"Font family\"). A ticked criterion APPLIES to a pair as follows: kind and strokeColor to every pair; backgroundColor only if neither element is a text; fontFamily only if both are texts. The pair is similar when at least one ticked criterion applies and the two agree in every ticked criterion that applies. A candidate is picked if it is similar to ANY one of the references (not to a mix of them).",
  "verification": [
    "Add test 'matches by type, colours and font family' to packages/excalidraw/actions/actionSelectSimilar.test.tsx and run `pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx` (all pass). The test asserts: with a selected rectangle with stroke \"#ff0000\" and transparent background, an identical one and one with stroke \"#F00\" and background \"#ff000000\" are added, while a diamond with the same colours, a rectangle with another stroke and one with another background are not; with a selected text, a text with another backgroundColor is added and one with another fontFamily is not; with two different references the lookalikes of both are added and an element mixing their colours is not; deleted, locked, bound-text and frame elements are never added.",
    {
      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
      "asserts": [
        "a test 'compares only the ticked criteria' exists and passes; it runs applySelectSimilar with explicit criteria",
        "only strokeColor: a selected rectangle picks up an ellipse and a text of the same stroke colour (whatever their background or font), not an element with another stroke",
        "only kind: a rectangle picks up rectangles of any colour, no ellipse",
        "only backgroundColor: a rectangle picks up an ellipse with the same background but no text even if its stored background is equal; a selected text picks up nothing",
        "only fontFamily: a text picks up texts of the same font with other colours and no rectangle; a selected rectangle picks up nothing",
        "backgroundColor + fontFamily: two texts are compared by font only, two rectangles by background only, a text and a rectangle are not similar",
        "kind unticked, strokeColor + backgroundColor: a selected text and a rectangle with the same stroke and different backgrounds are similar (only the stroke applies)",
        "strokeColor + fontFamily: two texts of equal stroke and different font are not similar",
        "all four unticked: nothing is added"
      ]
    }
  ],
  "metadata": {
    "rationale": "The request lets people choose what counts. It says font family matters only between two texts, background never counts for a text, and a pair to which nothing ticked applies is not similar; the rest settles what two implementers could read differently."
  },
  "constraints": [
    "Kind is exactly `element.type`: rectangle, stickynote, arrow, line, etc. are different kinds; variants within a type (rounded or sharp corners, elbow/curved/sharp arrows, closed or open lines, pie slices) are the same kind. Nothing outside the four criteria is ever compared (not fill style, stroke width or style, opacity, font size, roughness).",
    "With kind unticked, elements of different types can be similar. The stored `strokeColor`/`backgroundColor` is compared for every type, also where it has no visible effect (e.g. the background of a line or image), except that the background never counts for a text.",
    "DECISION (nothing applies): a pair to which no ticked criterion applies is not similar, e.g. two rectangles with only fontFamily ticked, or a text and anything with only backgroundColor ticked. With no criterion ticked nothing is similar.",
    "DECISION (colour equality): colours are equal when they denote the same RGBA value, not when the strings are identical: \"#FF0000\", \"#ff0000\", \"#f00\" and \"red\" are equal; every fully transparent value (\"transparent\", \"#ff000000\") is equal to every other. A string that is not a parseable colour is compared as a lower-cased string. Compare stored colours, not dark-theme rendered ones. tinycolor2 is a dependency of @excalidraw/common (not of @excalidraw/excalidraw), so put the colour comparison helper in packages/common/src/colors.ts.",
    "References are the selected non-deleted elements except frames (`frame`, `magicframe`) and text bound to a container. If none remain (e.g. only a frame is selected) nothing is similar.",
    "Never a candidate: deleted elements; locked elements; text with a `containerId` (label of a shape, sticky note or arrow; `isBoundToContainer`); frames and magic frames.",
    "DECISION (locked reference): a locked element that is selected (possible through its context menu) still serves as a reference, but is not part of the resulting selection when the selection changes."
  ]
}

## DEC-SIM-SELECT [decision]: Build the resulting selection with getSelectionStateForElements

{
  "statement": "`applySelectSimilar` computes the matching elements, then derives the new selection state with `getSelectionStateForElements(targets, nonDeletedElements, appState)` from packages/excalidraw/components/App.selection.ts (as actionFrame and actionDuplicateSelection do), where targets are the currently selected elements (minus locked ones) plus the matches. Locked elements are removed from the returned `selectedElementIds` afterwards.",
  "category": "pattern",
  "verification": [
    "Add test 'selects whole groups without locked members' to packages/excalidraw/actions/actionSelectSimilar.test.tsx and run `pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx` (all pass). The test asserts: a match inside a group selects every unlocked, non-deleted member and sets the group id in selectedGroupIds; a locked member of that group is not in selectedElementIds."
  ],
  "metadata": {
    "rationale": "The helper already does what clicking does: selects whole groups relative to the group being edited, drops bound text from targets, stops a frame and its children being selected together and sets the linear element editor. Hand-building selectedElementIds, as actionSelectAll does, gets these wrong. It adds all non-deleted group members, including locked ones, hence the filter afterwards."
  }
}

## DEC-SIM-ACTIONS [decision]: Opening the dialog and selecting are two separate actions

{
  "statement": "`selectSimilar` only opens the dialog: its perform returns appState with `openDialog: { name: \"selectSimilar\" }` (add that member to the `openDialog` union in types.ts) and `captureUpdate: CaptureUpdateAction.EVENTUALLY`; it selects nothing and has no keyTest. `applySelectSimilar` does the selecting: `perform(elements, appState, value)` uses `value` (a `SimilarityCriteria`) when given and the remembered choice when `value` is null. The shortcut and the dialog's \"Select\" button both run it; no menu or palette lists it.",
  "category": "architecture",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
      "asserts": [
        "a test 'selectSimilar opens the dialog and applySelectSimilar selects' exists and passes",
        "executing actionSelectSimilar sets openDialog.name to \"selectSimilar\" and leaves selectedElementIds and toast unchanged",
        "executing actionApplySelectSimilar with criteria as value uses them and not the remembered choice, and opens no dialog"
      ]
    }
  ],
  "metadata": {
    "rationale": "A perform cannot tell whether it was reached by menu, palette or shortcut (value is null for all), so the two different reactions need two actions. The name selectSimilar stays with the menu entry, so its test id, palette entry and shortcut hint keep working.",
    "rejected_alternatives": [
      {
        "title": "One action branching on the source",
        "reason": "ActionManager does not pass the source to perform."
      },
      {
        "title": "Dialog calls the selection code directly",
        "reason": "It would bypass the action result path that records undo history."
      }
    ]
  }
}

## DEC-SIM-KEYS [decision]: Shortcut matches the physical key and selectAll must ignore Alt

{
  "statement": "Only `applySelectSimilar` has a keyTest: `event[KEYS.CTRL_OR_CMD] && event.altKey && !event.shiftKey && event.code === CODES.A` (`CODES.A` is in packages/common/src/keys.ts). `selectSimilar` has none. actionSelectAll's keyTest additionally requires `!event.altKey`.",
  "category": "interface",
  "verification": [
    "pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx"
  ],
  "metadata": {
    "rationale": "With Option, macOS changes event.key, so Alt shortcuts here match event.code (see actionStyles). On Windows and Linux Ctrl+Alt+A has key \"a\", which actionSelectAll's keyTest also matches today, and ActionManager cancels a shortcut that two actions match. AltGr+A on Windows outside text fields also triggers it, which is accepted."
  }
}

## DATA-SIM-CHOICE [data_model]: The remembered choice of criteria

{
  "statement": "The remembered choice is a `SimilarityCriteria` (DOM-SIM-MATCH) stored as JSON in localStorage under `EDITOR_LS_KEYS.SELECT_SIMILAR = \"excalidraw-select-similar\"` (packages/common/src/constants.ts), read and written with `EditorLocalStorage` (packages/excalidraw/data/EditorLocalStorage.ts). It is read from storage each time it is needed. Only the dialog's \"Select\" button writes it.",
  "verification": [
    {
      "command": "pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx",
      "asserts": [
        "a test 'reads the remembered choice and falls back to all four' exists and passes",
        "a valid stored value is used by applySelectSimilar without value",
        "nothing stored, invalid JSON, a wrong shape and all-false each behave as all four ticked"
      ]
    }
  ],
  "constraints": [
    "DECISION (default and bad data): when nothing is stored, storage cannot be read, the value is not an object with four boolean fields of these names, or all four are false, the choice is all four true.",
    "DECISION (scope): one choice per browser origin, shared by all scenes; it is not part of appState, the scene file or collaboration. If writing fails (storage blocked or full), the selection still happens with the ticked criteria and no error is shown."
  ]
}


