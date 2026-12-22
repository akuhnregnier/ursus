You are a developer on the repository in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the `ursus context` output for this unit's nodes; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units of the same project may already be committed.

Rules:
- Implement what the spec says, with tests. Follow the repository's own conventions.
- Whenever the spec leaves you without something you need, contradicts itself or the code, write it down when it happens in `/work/handoff/worklog.md`: which node, what was missing or wrong, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), and what you did. Then make the most sensible choice and go on. Log it there too when a tool, its docs or the format gets in your way: what you tried, what happened, what you wanted instead, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.

Workstation: Node 22 and pnpm; dependencies are installed. The full test suite takes minutes; run the parts that matter with `pnpm vitest run <file>` and run everything at most once at the end. Playwright with Chromium is preinstalled globally (do not download browsers).

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U2: Entry points: context menu, command palette, Ctrl/Cmd+Alt+A, help dialog):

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
  "statement": "keyTest of selectSimilar is `event[KEYS.CTRL_OR_CMD] && event.altKey && !event.shiftKey && event.code === CODES.A` (add `A: \"KeyA\"` to CODES in packages/common/src/keys.ts). actionSelectAll's keyTest additionally requires `!event.altKey`.",
  "category": "interface",
  "verification": [
    "pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx"
  ],
  "metadata": {
    "rationale": "With Option, macOS changes event.key, so Alt shortcuts here match event.code (see actionStyles). On Windows and Linux Ctrl+Alt+A has key \"a\", which actionSelectAll's keyTest also matches today, and ActionManager cancels a shortcut that two actions match. AltGr+A on Windows outside text fields also triggers it, which is accepted."
  }
}

## Effective constraints (0)

## Contained in (0)

## Depends on, transitive (0)


---

# SIM-06 [behavior]: Offered in the element context menu

{
  "expectation": "When the user opens the context menu of an element outside view mode, it offers \"Select similar\".",
  "verification": "Add test 'context menu offers select similar' to packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx and run `pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx` (all pass). The test asserts: right-clicking an element shows [data-testid=\"selectSimilar\"] and clicking it extends the selection; the canvas menu and the view-mode element menu do not have it. Also `pnpm vitest run packages/excalidraw/tests/contextmenu.test.tsx` passes.",
  "constraints": [
    "Add it to the element menu in packages/excalidraw/components/App.contextMenu.tsx `getItems`, directly before `actionSelectAllElementsInFrame`. Not in the canvas menu and not in the view-mode menu.",
    "tests/contextmenu.test.tsx asserts the exact number of items of the element menu and snapshots the menu: add \"selectSimilar\" to its expected list, update with `pnpm vitest run packages/excalidraw/tests/contextmenu.test.tsx -u` and check the snapshot diff contains only the new item."
  ]
}

## Effective constraints (3)
- own: Add it to the element menu in packages/excalidraw/components/App.contextMenu.tsx `getItems`, directly before `actionSelectAllElementsInFrame`. Not in the canvas menu and not in the view-mode menu.
- own: tests/contextmenu.test.tsx asserts the exact number of items of the element menu and snapshots the menu: add "selectSimilar" to its expected list, update with `pnpm vitest run packages/excalidraw/tests/contextmenu.test.tsx -u` and check the snapshot diff contains only the new item.
- POL-SIM-CONV (Repository conventions for the selectSimilar action) [inherited]: The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.

## Contained in (1)
- SIM (Select similar elements) [1 hop(s)]

## Depends on, transitive (2)
- SIM-05 (Unavailable without a selection, in view mode or while editing points) [1 hop(s)]: With nothing selected, in view mode, or while a line's points are being edited, `selectSimilar` is not available and running it changes nothing.
- SIM-01 (Extend the selection to similar elements) [2 hop(s)]: When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.


---

# SIM-07 [behavior]: Offered in the command palette

{
  "expectation": "When something is selected and view mode is off, the command palette offers \"Select similar\" and choosing it runs the action.",
  "verification": "Add test 'command palette offers select similar' to packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx and run `pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx` (all pass). The test asserts: (see tests/commandPalette.test.tsx for opening the palette; render <CommandPalette /> inside <Excalidraw>) the command is listed with a selection and runs; it is absent with nothing selected and in view mode.",
  "constraints": [
    "Add `actionManager.actions.selectSimilar` to `elementsCommands` in components/CommandPalette/CommandPalette.tsx; that list already requires a selection, and the shortcut shown comes from actions/shortcuts.ts."
  ]
}

## Effective constraints (2)
- own: Add `actionManager.actions.selectSimilar` to `elementsCommands` in components/CommandPalette/CommandPalette.tsx; that list already requires a selection, and the shortcut shown comes from actions/shortcuts.ts.
- POL-SIM-CONV (Repository conventions for the selectSimilar action) [inherited]: The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.

## Contained in (1)
- SIM (Select similar elements) [1 hop(s)]

## Depends on, transitive (2)
- SIM-05 (Unavailable without a selection, in view mode or while editing points) [1 hop(s)]: With nothing selected, in view mode, or while a line's points are being edited, `selectSimilar` is not available and running it changes nothing.
- SIM-01 (Extend the selection to similar elements) [2 hop(s)]: When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.


---

# SIM-08 [behavior]: Ctrl/Cmd+Alt+A runs select similar

{
  "expectation": "When the user presses Ctrl/Cmd+Alt+A, `selectSimilar` runs; Ctrl/Cmd+A still selects everything.",
  "verification": "Add test 'Ctrl+Alt+A selects similar and Ctrl+A selects all' to packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx and run `pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx` (all pass). The test asserts: fireEvent.keyDown(document, { key: \"a\", code: \"KeyA\", ctrlKey: true, altKey: true }) selects only lookalikes; the same with key \"å\" (macOS Option) does too; { key: \"a\", code: \"KeyA\", ctrlKey: true } selects all. The first event must carry both key and code, else the clash with selectAll is not exercised."
}

## Effective constraints (2)
- POL-SIM-CONV (Repository conventions for the selectSimilar action) [inherited]: The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.
- DEC-SIM-KEYS (Shortcut matches the physical key and selectAll must ignore Alt) [direct]: keyTest of selectSimilar is `event[KEYS.CTRL_OR_CMD] && event.altKey && !event.shiftKey && event.code === CODES.A` (add `A: "KeyA"` to CODES in packages/common/src/keys.ts). actionSelectAll's keyTest additionally requires `!event.altKey`.

## Contained in (1)
- SIM (Select similar elements) [1 hop(s)]

## Depends on, transitive (2)
- SIM-05 (Unavailable without a selection, in view mode or while editing points) [1 hop(s)]: With nothing selected, in view mode, or while a line's points are being edited, `selectSimilar` is not available and running it changes nothing.
- SIM-01 (Extend the selection to similar elements) [2 hop(s)]: When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.


---

# SIM-09 [behavior]: The help dialog lists the shortcut

{
  "expectation": "When the user opens the help dialog, it lists \"Select similar\" with Ctrl/Cmd+Alt+A.",
  "verification": "Add test 'help dialog lists the select similar shortcut' to packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx and run `pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx` (all pass). The test asserts: opening the help dialog shows a row with \"Select similar\" whose keys include Ctrl, Alt and A.",
  "constraints": [
    "In components/HelpDialog.tsx add a <Shortcut label={t(\"labels.selectSimilar\")} shortcuts={[getShortcutKey(\"CtrlOrCmd+Alt+A\")]} /> directly after the \"Select all\" one.",
    "Add `selectSimilar` to `ShortcutName` and `shortcutMap` in actions/shortcuts.ts (context menu and palette show it from there)."
  ]
}

## Effective constraints (3)
- own: In components/HelpDialog.tsx add a <Shortcut label={t("labels.selectSimilar")} shortcuts={[getShortcutKey("CtrlOrCmd+Alt+A")]} /> directly after the "Select all" one.
- own: Add `selectSimilar` to `ShortcutName` and `shortcutMap` in actions/shortcuts.ts (context menu and palette show it from there).
- POL-SIM-CONV (Repository conventions for the selectSimilar action) [inherited]: The action is an ordinary editor action named `selectSimilar`, built like packages/excalidraw/actions/actionSelectAll.ts, and its user-visible texts are translatable.

## Contained in (1)
- SIM (Select similar elements) [1 hop(s)]

## Depends on, transitive (3)
- SIM-08 (Ctrl/Cmd+Alt+A runs select similar) [1 hop(s)]: When the user presses Ctrl/Cmd+Alt+A, `selectSimilar` runs; Ctrl/Cmd+A still selects everything.
- SIM-05 (Unavailable without a selection, in view mode or while editing points) [2 hop(s)]: With nothing selected, in view mode, or while a line's points are being edited, `selectSimilar` is not available and running it changes nothing.
- SIM-01 (Extend the selection to similar elements) [3 hop(s)]: When `selectSimilar` runs with a selection, every element similar to a selected one (DOM-SIM-MATCH) is added to the selection; what was selected stays selected.

