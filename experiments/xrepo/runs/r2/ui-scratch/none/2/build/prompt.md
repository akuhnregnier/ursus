You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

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

