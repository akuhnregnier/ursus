You are the spec author for the project in the current directory. The product owner wrote the request below. Turn it into a spec graph with ursus for the whole product. There is no code yet. You write no product code and no tests; other developers implement what you specify.

How this project works with ursus:
- The graph lives in `specgraph/` at the repository root. The `ursus` CLI is on your PATH. Skills: `.claude/skills/ursus-author/SKILL.md` and `.claude/skills/ursus-review/SKILL.md` (read them first). Their docs are in /opt/ursus/docs.
- The developers do not talk to you or to the product owner. Each gets a brief that ursus generates, the output of `ursus context ID...` for the nodes of one unit, nothing else from you. The graph has to carry everything they need.
- Nobody can answer questions. Where the request leaves something open or contradicts itself, decide, and record the decision in the graph so that it is visible as one.

When the graph is ready, write `/work/handoff/units.json`: `{"units": [{"id": "U1", "title": "...", "nodes": ["ID", ...]}, ...]}`. Use as many units as make sense, at most five. The units are implemented one after the other by different developers in the same working tree. `nodes` holds behaviors, features and foundations only: the rules, decisions, domains and contracts that a unit needs reach it through the links of the graph.

Commit the graph (only the graph) as one commit. Work only inside this directory, apart from the docs and the handoff file.

Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs or the format gets in your way, or you have to work around something, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with a short summary: what you added, changed and removed, decisions you took for the owner, what you could not express well.

THE REQUEST:

# Tripboard: plan a trip together at one screen

We plan our trips sitting together in front of one laptop. Spreadsheets are too fiddly. Build **Tripboard**, a web app that runs entirely in the browser: no server, no accounts, one trip at a time, everything saved in the browser right away.

Setup: React with TypeScript. `npm install`, `npm run build` puts a static site into `dist/`, `npm test` runs the tests. It must work when `dist/` is served from any folder.

**Trip.** At first there is a form with "Trip name", "First day" (a date) and "Number of days" (1 to 60) and the button "Create trip". After that, the trip name is the main heading and there is one region per day, called "Day 1", "Day 2" and so on, which also shows the date.

**Entries.** Each day has a button "Add entry" that opens a form with "What", "Time" (optional) and "Note" (optional) and a "Save" button. The entries of a day are a list, in the order in which people put them. Each has the buttons "Edit <what>" and "Remove <what>".

**Moving things.** Entries can be dragged with the mouse to any place in any day. The same works without a mouse: each entry has "Move <what> up" and "Move <what> down". At the top or bottom of a day an entry goes on into the neighbouring day. The focus stays on the button, so that one can press it several times.

**Travellers and costs.** Under "Travellers", people are added with "Traveller name" and the button "Add traveller". An entry can cost something: its form also has "Cost", "Currency" (EUR, USD, GBP, CHF, JPY), "Paid by" and, under "Shared by", a checkbox for each traveller, all ticked at first. Costs are shown with their entry. Under "Exchange rates" people enter for each currency in use what one unit is worth in euros ("USD in EUR" and so on). A region "Balance" shows what everyone is owed or owes in euros, such as `Ann: +12.50 EUR` or `Ben: -12.50 EUR`; the balances always add up to exactly zero. While a rate is missing, it says so instead of showing wrong numbers.

**Packing list.** Under "Packing list", things are added with "Item" and "Add item" and ticked off when packed; a line says "2 of 5 packed". The templates "City", "Beach" and "Hiking" add a sensible list with one click, without adding anything twice.

**Search.** "Search trip" shows only the entries whose title or note contains the text, ignoring capitals, still under their days. If there are none, it says `Nothing found for "<text>"`.

**Files.** "Export trip" downloads the whole trip as a JSON file named after it. "Import trip" (a file field) opens such a file; since that replaces the current trip, the app asks first. A file that isn't a trip is refused with "This is not a Tripboard file", and nothing changes. Importing can't be undone, that's why we ask.

**Printing.** "Print" opens the browser's print dialog. On paper there are all days with their entries, notes and costs, the balance and the packing list, but no buttons or forms, also when a search is active.

**Undo.** "Undo" takes back every change, one after the other, at least the last twenty, and so does Ctrl/Cmd+Z unless one is typing. When there is nothing to take back, the button is disabled.

Some of us only have a phone with them on the way. And it would be a pity if a trip got lost because someone had it open twice.

