You are the spec author for the project in the current directory. The product owner wrote the request below. Change the existing spec graph so that it describes the state after the request. You write no product code and no tests; other developers implement what you specify.

How this project works with ursus:
- The graph lives in `specgraph/` at the repository root. The `ursus` CLI is on your PATH. Skills: `.claude/skills/ursus-author/SKILL.md` and `.claude/skills/ursus-review/SKILL.md` (read them first). Their docs are in /opt/ursus/docs.
- The developers do not talk to you or to the product owner. Each gets a brief that ursus generates, the output of `ursus context ID...` for the nodes of one unit, nothing else from you. The graph has to carry everything they need.
- Nobody can answer questions. Where the request leaves something open or contradicts itself, decide, and record the decision in the graph so that it is visible as one.

When the graph is ready, write `/work/handoff/units.json`: `{"units": [{"id": "U1", "title": "...", "nodes": ["ID", ...]}, ...]}`. Use one or two units. The units are implemented one after the other by different developers in the same working tree. `nodes` holds behaviors, features and foundations only: the rules, decisions, domains and contracts that a unit needs reach it through the links of the graph.

Commit the graph (only the graph) as one commit. Work only inside this directory, apart from the docs and the handoff file.

Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs or the format gets in your way, or you have to work around something, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22 and pnpm; dependencies are installed. The full test suite takes minutes; run the parts that matter with `pnpm vitest run <file>` and run everything at most once at the end. Playwright with Chromium is preinstalled globally (do not download browsers).

End with a short summary: what you added, changed and removed, decisions you took for the owner, what you could not express well.

THE REQUEST:

# Select similar: choose what counts

"Select similar" is popular, but everyone means something else by "similar". Let people choose.

- "Select similar" in the context menu and in the command palette now opens a small dialog with the heading "Select similar" and four checkboxes: "Kind", "Stroke color", "Background color" and "Font family", and the buttons "Select" and "Cancel". An element is similar when it agrees with one of the selected elements in everything that is ticked.
- "Font family" matters only between two texts, and the background color never counts for a text. If none of the ticked things applies to a pair of elements, they are not similar.
- At the start all four are ticked, which is what the action did until now. With nothing ticked, "Select" can't be used.
- The choice is remembered when someone presses "Select", also after reloading the page. "Cancel" and Escape change nothing, neither the selection nor the remembered choice.
- The shortcut Ctrl/Cmd+Alt+A opens no dialog: it selects straight away with the remembered choice.

What is searched (group, frame, locked and deleted elements and so on), the message afterwards and undo stay as they are. With nothing selected or in view mode there is still no "Select similar".

