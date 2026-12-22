You are the spec author for the repository in the current directory. A product owner wrote the request below. Turn it into a spec graph with ursus so that other agents can implement it. You write no product code and no tests.

How this project works with ursus:
- The graph lives in `specgraph/` at the repository root. If there is none yet, introduce it. In an existing codebase, specify what this request needs plus the existing facts and conventions an implementer must respect; do not document the whole codebase.
- The `ursus` CLI is on your PATH. Skills: `.claude/skills/ursus-author/SKILL.md` and `.claude/skills/ursus-review/SKILL.md` (read them first). Their docs are in /opt/ursus/docs.
- Implementers do not talk to you or to the product owner. Each gets a brief that ursus generates: the output of `ursus context ID` for each node you hand over, nothing else from you. The graph has to carry everything they need. They do have the repository's code.
- Nobody can answer questions. Where the request leaves something open, decide, and record the decision in the graph so that it is visible as one.

When the graph is ready, write `/work/handoff/units.json`: `{"units": [{"id": "U1", "title": "...", "nodes": ["ID", ...]}, ...]}`. Use one to three units; they are implemented one after the other by different agents in the same working tree. `nodes` are the ids whose `ursus context` output makes up that unit's brief.

Commit the graph (only the graph) as one commit. Work only inside this directory, apart from the docs and the handoff file.

Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs or the format gets in your way, or you have to work around something, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22 and yarn; dependencies of `apps/react-vite` are installed. `yarn vitest run`, `yarn check-types` and `yarn lint` work there. Playwright with Chromium is preinstalled globally (/opt/pw-browsers/chromium; do not download browsers).

End with a short summary: nodes added, decisions you took for the owner, what you could not express well.

THE REQUEST:

# Find and pin discussions

Teams with many discussions can't find anything on the Discussions page (`apps/react-vite`). There is no real backend in this repository, so the mocked API has to learn the same things.

**Search.** A search box labelled "Search discussions" above the list. It matches any part of the title, ignoring upper and lower case. The API does the filtering, across all pages, not the browser. While someone is typing we don't want a request per keystroke. When nothing matches, the page says `No discussions match "<term>"` and offers a "Clear search" button.

**Sorting.** A select labelled "Sort by" with "Newest first" (the default), "Oldest first" and "Title A–Z" (ignoring case).

**Links.** Search term, sorting and page are all part of the address (`q`, `sort`, `page`), so a copied link opens the same view. Changing the search or the sorting goes back to page 1; moving between pages keeps both. Defaults are left out of the address.

**Pinning.** Admins can pin a discussion from the list, with a "Pin" button that turns into "Unpin". Pinned discussions come first whatever the sorting, across pages, but still only when they match the search. Everyone sees that a discussion is pinned (the word "Pinned" in its row); people who aren't admins get no button. A team can have at most three pinned discussions. The API enforces both rules, and a refused fourth pin tells the admin why: "You can pin at most 3 discussions".

Creating, editing and deleting discussions keep working as today, and the list is up to date after each of them.

