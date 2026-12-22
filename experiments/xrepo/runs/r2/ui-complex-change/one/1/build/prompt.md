You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Code and graph belong together: when you are done, both describe the new state. Work the way the project requires: the skills are in `.claude/skills/` (`ursus-author`, `ursus-implement` and others; read the ones you need first), their docs in /opt/ursus/docs.
- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs, the graph or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22 and pnpm; dependencies are installed. The full test suite takes minutes; run the parts that matter with `pnpm vitest run <file>` and run everything at most once at the end. Playwright with Chromium is preinstalled globally (do not download browsers).

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

THE REQUEST:

# Select similar: choose what counts

"Select similar" is popular, but everyone means something else by "similar". Let people choose.

- "Select similar" in the context menu and in the command palette now opens a small dialog with the heading "Select similar" and four checkboxes: "Kind", "Stroke color", "Background color" and "Font family", and the buttons "Select" and "Cancel". An element is similar when it agrees with one of the selected elements in everything that is ticked.
- "Font family" matters only between two texts, and the background color never counts for a text. If none of the ticked things applies to a pair of elements, they are not similar.
- At the start all four are ticked, which is what the action did until now. With nothing ticked, "Select" can't be used.
- The choice is remembered when someone presses "Select", also after reloading the page. "Cancel" and Escape change nothing, neither the selection nor the remembered choice.
- The shortcut Ctrl/Cmd+Alt+A opens no dialog: it selects straight away with the remembered choice.

What is searched (group, frame, locked and deleted elements and so on), the message afterwards and undo stay as they are. With nothing selected or in view mode there is still no "Select similar".

