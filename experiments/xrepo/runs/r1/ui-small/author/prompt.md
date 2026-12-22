You are the spec author for the repository in the current directory. A product owner wrote the request below. Turn it into a spec graph with ursus so that other agents can implement it. You write no product code and no tests.

How this project works with ursus:
- The graph lives in `specgraph/` at the repository root. If there is none yet, introduce it. In an existing codebase, specify what this request needs plus the existing facts and conventions an implementer must respect; do not document the whole codebase.
- The `ursus` CLI is on your PATH. Skills: `.claude/skills/ursus-author/SKILL.md` and `.claude/skills/ursus-review/SKILL.md` (read them first). Their docs are in /opt/ursus/docs.
- Implementers do not talk to you or to the product owner. Each gets a brief that ursus generates: the output of `ursus context ID` for each node you hand over, nothing else from you. The graph has to carry everything they need. They do have the repository's code.
- Nobody can answer questions. Where the request leaves something open, decide, and record the decision in the graph so that it is visible as one.

When the graph is ready, write `/work/handoff/units.json`: `{"units": [{"id": "U1", "title": "...", "nodes": ["ID", ...]}, ...]}`. Use one to three units; they are implemented one after the other by different agents in the same working tree. `nodes` are the ids whose `ursus context` output makes up that unit's brief.

Commit the graph (only the graph) as one commit. Work only inside this directory, apart from the docs and the handoff file.

Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs or the format gets in your way, or you have to work around something, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with a short summary: nodes added, decisions you took for the owner, what you could not express well.

THE REQUEST:

# Reading queue

I keep a pile of articles to read in open tabs. Build a small single-page web app that holds the queue instead. React with TypeScript, built with Vite, managed with npm; `npm run build` must leave a static site in `dist/`. No backend: everything stays in the browser and survives a reload. If the saved data is damaged, start with an empty queue instead of a broken page.

**Adding.** A form with fields labelled "Title", "Link" and "Minutes" (reading time, whole number from 1) and a button "Add to queue". Title is required and the link must be an http or https address. Problems are shown next to the field they belong to, in a way a screen reader announces, and nothing is added. The same article can't be queued twice: a link that differs only by a trailing slash or by its `#fragment` is the same article, and the message is "Already in your queue". After adding, the form is empty again and ready for the next title.

**The queue.** A list; each entry shows the title as a link that opens in a new tab, its minutes, a checkbox "Mark <title> as read" and a button "Remove <title>". Unread entries come first in the order they were added; read ones follow, most recently read first.

**Filter.** Show "All", "Unread" or "Read". The choice is part of the address (`?show=unread`, `?show=read`, nothing for all), so reloading keeps it and the browser's back button undoes it.

**Summary.** Above the list, what is left to read, always for the whole queue whatever the filter: `3 unread · 42 min`, and from an hour on `3 unread · 1 h 12 min` (`2 h` when it is even).

**Removing** happens at once, with an "Undo" button on offer for 5 seconds that puts the entry back exactly where and how it was.

**Keyboard.** Pressing `/` jumps to the Title field, except while typing in a field. Everything works without a mouse, and after removing an entry the keyboard focus must not get lost.

It should follow the system's light or dark appearance and be readable in both.

