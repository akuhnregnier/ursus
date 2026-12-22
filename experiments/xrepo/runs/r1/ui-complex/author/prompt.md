You are the spec author for the repository in the current directory. A product owner wrote the request below. Turn it into a spec graph with ursus so that other agents can implement it. You write no product code and no tests.

How this project works with ursus:
- The graph lives in `specgraph/` at the repository root. If there is none yet, introduce it. In an existing codebase, specify what this request needs plus the existing facts and conventions an implementer must respect; do not document the whole codebase.
- The `ursus` CLI is on your PATH. Skills: `.claude/skills/ursus-author/SKILL.md` and `.claude/skills/ursus-review/SKILL.md` (read them first). Their docs are in /opt/ursus/docs.
- Implementers do not talk to you or to the product owner. Each gets a brief that ursus generates: the output of `ursus context ID` for each node you hand over, nothing else from you. The graph has to carry everything they need. They do have the repository's code.
- Nobody can answer questions. Where the request leaves something open, decide, and record the decision in the graph so that it is visible as one.

When the graph is ready, write `/work/handoff/units.json`: `{"units": [{"id": "U1", "title": "...", "nodes": ["ID", ...]}, ...]}`. Use one to three units; they are implemented one after the other by different agents in the same working tree. `nodes` are the ids whose `ursus context` output makes up that unit's brief.

Commit the graph (only the graph) as one commit. Work only inside this directory, apart from the docs and the handoff file.

Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs or the format gets in your way, or you have to work around something, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22 and pnpm; dependencies are installed. The full test suite takes minutes; run the parts that matter with `pnpm vitest run <file>` and run everything at most once at the end. Playwright with Chromium is preinstalled globally (do not download browsers).

End with a short summary: nodes added, decisions you took for the owner, what you could not express well.

THE REQUEST:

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

