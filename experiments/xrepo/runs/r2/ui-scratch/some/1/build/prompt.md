You are a developer on the project in the current directory. Build only these features for now: ENTRY, MOVE, COST. The rest of the product comes later. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. There is no code yet.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (ENTRY, MOVE, COST):

# ENTRY [feature]: Entries

{
  "description": "Add, edit and remove what happens on a day."
}

Rules: DEC-STORE [direct], DEC-SCOPE [direct], POL-UI [direct], POL-PHONE [direct]
Contains: ENTRY-01 (Add an entry), ENTRY-02 (Edit an entry), ENTRY-03 (Remove an entry)

# ENTRY-01 [behavior]: Add an entry

{
  "expectation": "\"Add entry\" in a day opens a form in that day with \"What\", \"Time\" (time input, optional), \"Note\" (textarea, optional), \"Save\" and \"Cancel\"; Save appends the entry to the end of that day's list, showing what, time and note (line breaks kept).",
  "constraints": [
    "At most one entry form is open in the whole app; opening another one discards the first",
    "Focus moves to What when the form opens, and back to the button that opened it after Save or Cancel",
    "The list is an ul or ol with one li per entry"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"ENTRY-01:\"",
      "asserts": [
        "entries appear in the order added, not sorted by time",
        "time and note are optional and shown when given",
        "a blank What is refused with an alert",
        "Cancel adds nothing",
        "entries stay in their own day"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Depends on: TRIP-02, TRIP-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
Within: ENTRY

# ENTRY-02 [behavior]: Edit an entry

{
  "expectation": "\"Edit <what>\" replaces the entry with the same form, filled with its values; Save changes that entry in place, and Cancel leaves it as it was.",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"ENTRY-02:\"",
      "asserts": [
        "the form holds the current values",
        "Save keeps the entry's position and id",
        "emptying time or note removes it",
        "Cancel changes nothing"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: ENTRY

# ENTRY-03 [behavior]: Remove an entry

{
  "expectation": "\"Remove <what>\" removes that entry at once, without asking (Undo brings it back); focus goes to that day's \"Add entry\".",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"ENTRY-03:\"",
      "asserts": [
        "only the clicked entry goes, also when another has the same title",
        "no confirmation dialog",
        "focus is on Add entry of that day"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: ENTRY

# MOVE [feature]: Moving entries

{
  "description": "Rearrange entries within and between days, with and without a mouse."
}

Rules: DEC-STORE [direct], DEC-SCOPE [direct], POL-UI [direct], POL-PHONE [direct]
Contains: MOVE-01 (Drag an entry with the mouse to any place), MOVE-02 (Move an entry up or down with buttons)

# MOVE-01 [behavior]: Drag an entry with the mouse to any place

{
  "expectation": "Dragging an entry with the mouse and dropping it moves it to that place in the same or another day: before the entry it is dropped on if the pointer is in that entry's upper half, after it if in the lower half, and at the end of a day if dropped elsewhere in that day's region (also an empty day).",
  "constraints": [
    "While dragging, the place where the entry would land is visibly marked",
    "The entry whose form is open is not draggable; text can be selected normally in fields",
    "While a search is active (search text not empty), dragging is off"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"MOVE-01:\"",
      "asserts": [
        "drag to first, middle and last position within a day",
        "drag into another day at a given position and into an empty day",
        "drop outside any day, or at its own place, changes nothing and adds no undo step",
        "dragged files or selected text are ignored",
        "one Undo takes a drag back",
        "works with real mouse events (locator.dragTo or page.mouse), not synthetic DragEvents only"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: MOVE

# MOVE-02 [behavior]: Move an entry up or down with buttons

{
  "expectation": "Each entry has \"Move <what> up\" and \"Move <what> down\", which move it one place; up from the top of a day makes it the last entry of the day before, down from the bottom makes it the first entry of the next day.",
  "constraints": [
    "At those two ends the button has aria-disabled=\"true\" (not the disabled attribute, which would drop the focus)",
    "After a move, focus the same button of the moved entry and keep it in view",
    "While a search is active both buttons of every entry are aria-disabled and do nothing: a place among hidden entries would be invisible"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"MOVE-02:\"",
      "asserts": [
        "swap within a day",
        "crossing to the neighbouring day in both directions, also into an empty day",
        "pressing Enter several times in a row keeps moving the same entry, because focus stays on the same button of that entry, also across days",
        "up on the first entry of Day 1 and down on the last entry of the last day do nothing, add no undo step and keep focus",
        "one Undo per press"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: MOVE

# COST [feature]: Travellers, costs and balance

{
  "description": "Who goes, what things cost and who owes whom."
}

Rules: DEC-STORE [direct], DEC-SCOPE [direct], POL-UI [direct], POL-PHONE [direct]
Contains: COST-01 (Add travellers), COST-02 (Give an entry a cost and show it), COST-03 (Enter exchange rates for the currencies in use), COST-04 (Show the balance), COST-05 (Say when a rate is missing)

# COST-01 [behavior]: Add travellers

{
  "expectation": "In the region \"Travellers\", \"Traveller name\" and the button \"Add traveller\" add a person to the list of travellers.",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"COST-01:\"",
      "asserts": [
        "travellers are listed in the order added and survive reload",
        "a blank name or one that already exists ignoring case is refused with an alert",
        "one Undo removes the traveller"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: COST

# COST-02 [behavior]: Give an entry a cost and show it

{
  "expectation": "The entry form also has \"Cost\", \"Currency\" (EUR, USD, GBP, CHF, JPY), \"Paid by\" and a group \"Shared by\" with one checkbox per traveller, named by the traveller; a saved cost is shown with its entry like \"45.00 USD, paid by Ann, shared by Ann, Ben\".",
  "constraints": [
    "Cost is a text input with inputmode=\"decimal\" accepting comma or point; empty means no cost and the other cost fields are then ignored",
    "With no travellers, say \"Add a traveller first\" when a cost is entered",
    "A traveller who appears while the form is open is ticked if the entry has no saved cost, otherwise unticked",
    "Shown amounts have two decimals and a point (JPY none), no thousands separators; sharers are listed in traveller order"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"COST-02:\"",
      "asserts": [
        "for a new entry and for an entry without cost all checkboxes are ticked, Currency is EUR and Paid by is the first traveller",
        "editing shows the saved cost, payer and ticks",
        "an empty Cost saves an entry without cost and removes an existing one",
        "12,5 and 12.50 are the same amount; JPY is shown without decimals (3000 JPY)",
        "0, negative, text, 1.234 EUR, 1.5 JPY, over 10000000, nobody ticked, or no travellers yet are refused with an alert",
        "a traveller added later is not added to existing costs",
        "one Undo takes back a saved cost"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Depends on: COST-01, ENTRY-02, ENTRY-01 (2 hops), TRIP-02 (3 hops), TRIP-01 (4 hops), FND-APP (5 hops), DEC-STACK (6 hops)
Within: COST

# COST-03 [behavior]: Enter exchange rates for the currencies in use

{
  "expectation": "The region \"Exchange rates\" has one field named like \"USD in EUR\" for each non-EUR currency that some entry's cost uses; what one types there is saved at once as that currency's rate.",
  "constraints": [
    "Text input with inputmode=\"decimal\"; while focused it shows what was typed, otherwise the stored rate with a point and no trailing zeros",
    "Each input event commits the parsed value (or no rate, if not valid or empty) with a group unique to this stay in the field: from focus until blur or Enter; the alert for invalid text appears on blur or Enter"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"COST-03:\"",
      "asserts": [
        "fields appear and disappear with the costs, in the order USD, GBP, CHF, JPY",
        "0.92 and 0,92 are saved; the balance follows while typing, without pressing anything",
        "a rate survives reload, and comes back if its currency is used again",
        "clearing the field removes the rate",
        "0, negative, text or more than 6 decimals leave the rate missing and show an alert",
        "typing one rate and leaving the field is a single undo step"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-MONEY, DOM-TRIP
Depends on: COST-02, COST-01 (2 hops), ENTRY-02 (2 hops), ENTRY-01 (3 hops), TRIP-02 (4 hops), TRIP-01 (5 hops), FND-APP (6 hops), DEC-STACK (7 hops)
Within: COST

# COST-04 [behavior]: Show the balance

{
  "expectation": "The region \"Balance\" lists every traveller with what they are owed or owe in euros, as `Ann: +12.50 EUR`, `Ben: -12.50 EUR` or `Cat: 0.00 EUR`.",
  "constraints": [
    "One list item per traveller in traveller order; with no travellers the region says \"No travellers yet\""
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"COST-04:\"",
      "asserts": [
        "signs: + owed to them, - they owe, none for zero",
        "travellers without costs show 0.00 EUR",
        "mixed currencies with rates give the amounts of DOM-MONEY",
        "the shown amounts add to exactly zero with an uneven split",
        "it updates on every change, is unaffected by search"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-MONEY
Depends on: COST-03, COST-02 (2 hops), COST-01 (3 hops), ENTRY-02 (3 hops), ENTRY-01 (4 hops), TRIP-02 (5 hops), TRIP-01 (6 hops), FND-APP (7 hops), DEC-STACK (8 hops)
Within: COST

# COST-05 [behavior]: Say when a rate is missing

{
  "expectation": "While a currency in use has no rate, the \"Balance\" region shows no amounts but the message \"Balance needs the exchange rate for USD\", naming all missing currencies separated by \", \".",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"COST-05:\"",
      "asserts": [
        "no traveller amounts while a rate is missing",
        "all missing currencies are named in the order USD, GBP, CHF, JPY",
        "amounts appear as soon as the last rate is entered"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-MONEY
Depends on: COST-04, COST-03 (2 hops), COST-02 (3 hops), COST-01 (4 hops), ENTRY-02 (4 hops), ENTRY-01 (5 hops), TRIP-02 (6 hops), TRIP-01 (7 hops), FND-APP (8 hops), DEC-STACK (9 hops)
Within: COST

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## DEC-STORE [decision]: One stored document holds trip and undo history; every change goes through one commit function

{
  "category": "architecture",
  "statement": "All persistent state is one localStorage item, key \"tripboard\": JSON {\"version\":1,\"trip\":Trip|null,\"history\":[{\"trip\":Trip|null,\"group\":string|null}]} (history oldest first, at most 50; fewer than 20 only if the storage quota forces it, see SAVE-04). One store module is the only code that reads or writes it, and offers: commit(change, group?), undo(), replaceTrip(trip), and the current trip and history length as React state. commit reads the stored document afresh, applies `change` (a pure function from the latest trip to the next one) to it, pushes the previous trip onto history and writes the whole document with one setItem, synchronously in the event that caused it. If `change` returns the same trip object, nothing is written. UI code never keeps its own copy of trip data that it writes back.",
  "constraints": [
    "replaceTrip(trip) (used by import only) stores the trip with an empty history",
    "undo() reads the stored document afresh, restores the newest history snapshot and removes it; no redo",
    "Grouping: if `group` is given and equals the group of the newest history step, no new step is pushed (the older snapshot stays); if the result then equals that snapshot, the step is removed. All other commits have group null and never merge",
    "The store listens to the window 'storage' event for its key and shows the new document at once (see SAVE-02)",
    "Search text, open forms and half-typed input are per tab and never stored"
  ],
  "verification": [
    {
      "command": "npm run test:unit -- tests/unit/store.test.ts",
      "asserts": [
        "commit pushes exactly one history step and writes trip and history together",
        "a commit based on a stale in-memory view applies to the latest stored trip and keeps the other change",
        "a no-op change writes nothing",
        "history keeps at most 50 steps and at least the last 20",
        "commits with the same group form one step, and a net-zero group leaves none",
        "undo restores the previous trip, including null; replaceTrip empties history"
      ]
    }
  ],
  "metadata": {
    "rationale": "A trip must never be lost by having it open twice, everything is saved right away, and undo must agree between tabs and survive a reload. One document written through one function gives all three; later units only add change functions.",
    "notes": "Decided for the owner: undo history is persisted and shared by all tabs, so Undo takes back the newest change from whichever tab, also after a reload.",
    "rejected_alternatives": [
      {
        "title": "Undo history in memory per tab",
        "reason": "Undoing in one tab would restore a snapshot that silently discards what the other tab did."
      },
      {
        "title": "Lock out a second tab",
        "reason": "Locks go stale after crashes and need secure-context APIs; following the stored trip is simpler and loses nothing."
      }
    ]
  }
}

## DEC-SCOPE [decision]: What version 1 deliberately does not do

{
  "category": "interface",
  "statement": "Only the actions named in the specification exist. There is no sync between devices (a phone gets the trip as an exported file), no new/delete-trip action, no editing of trip name, first day or number of days after creation, no renaming or removing of travellers or packing items, no redo, no sorting of entries by time, no offline mode, and the UI is English only. Additions that the specification requires for safety or clarity (Cancel in the entry form, error messages) are fine.",
  "verification": [
    "Review: the UI offers no action beyond those in the behaviors"
  ],
  "metadata": {
    "rationale": "The request does not ask for these, and each adds destructive or ambiguous cases (for example removing a traveller who paid). Decided by the spec author; the owner may overrule, most likely for 'new trip' and removing packing items or travellers, which today are only possible via Undo or Import."
  }
}

## POL-UI [policy]: Controls, names, messages and input rules are the same everywhere

{
  "severity": "hard",
  "statement": "Every control is a native button, input, select or textarea whose accessible name is exactly the quoted text in the specification (visible label or button text). <what>, <item> and <name> stand for the user's text. Named regions are <section> elements labelled by a heading with exactly the quoted name. Every action works with keyboard alone, and focus is visible.",
  "constraints": [
    "Text fields are trimmed on saving (inner line breaks of a note stay). Maximum lengths, set as maxlength: trip name, What, traveller name, item 200; note 5000",
    "Invalid input saves nothing, keeps what was typed and shows a short message with role=\"alert\" that names the field; the message goes away after a successful save",
    "Buttons that submit a form also work by pressing Enter in its single-line fields; after adding a traveller or item the field is emptied and keeps the focus",
    "User text is rendered as text, never as HTML"
  ],
  "verification": [
    {
      "command": "npm run test:e2e",
      "asserts": [
        "tests locate controls by role and the exact accessible names",
        "invalid input shows an alert and changes nothing"
      ]
    }
  ]
}

## POL-PHONE [policy]: Everything is usable on a phone

{
  "severity": "hard",
  "statement": "At a viewport 360 CSS px wide every function works by tapping, the page never scrolls horizontally (also with long unbroken user text: wrap it), and buttons, fields and checkbox rows are at least 40 CSS px high. Nothing needs hover, a mouse or a keyboard. Dragging is for the mouse only; on touch, the Move buttons do the job and swiping over entries scrolls the page (no touch-action:none, no touch handlers that block scrolling).",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"PHONE-01:\"",
      "asserts": [
        "no horizontal scrolling at 360px",
        "controls are at least 40px high"
      ]
    }
  ],
  "metadata": {
    "rationale": "The request says some people only have a phone on the way, while dragging is described for a mouse."
  }
}

## DOM-TRIP [domain]: Trip data: days, entries, costs, travellers, rates, packing items

{
  "statement": "Trip = {name: string, firstDay: \"YYYY-MM-DD\", days: Entry[][], travellers: {id,name}[], rates: {USD?,GBP?,CHF?,JPY?: integer}, packing: {id,name,packed: boolean}[]}. days has 1 to 60 elements (one per day, in order); each is that day's entries in the order people put them. Entry = {id, title (the \"What\"), time: \"HH:MM\"|\"\", note: string, cost: null | Cost}. Cost = {amount: integer in minor units (cents; whole yen for JPY), currency: \"EUR\"|\"USD\"|\"GBP\"|\"CHF\"|\"JPY\", paidBy: traveller id, sharedBy: traveller ids}. A rate is euros per one unit of the currency, times 1000000, as an integer. Exactly one trip or none exists.",
  "constraints": [
    "name, title and item/traveller names are trimmed and 1 to 200 characters; note at most 5000",
    "ids are non-empty strings of at most 64 characters, unique within the trip",
    "firstDay is a real calendar date from 1900-01-01 to 2999-12-31",
    "cost.amount > 0 and at most 10000000 units (1000000000 cents, 10000000 yen); paidBy and every sharedBy id are existing travellers; sharedBy is non-empty without duplicates",
    "rates are > 0 and at most 100000000000 (100000 EUR per unit); there is no EUR rate",
    "traveller names are unique ignoring case, and so are packing item names"
  ],
  "verification": [
    "Reading a trip file rejects every break of these invariants: tested with the file format (API-FILE), when export and import are built"
  ]
}

## DOM-MONEY [domain]: Balances are computed in whole euro cents and always add up to zero

{
  "statement": "For each entry with a cost: convert the amount to euro cents, rounding half up (EUR unchanged; otherwise amount * rate / 1000000, times 100 more for JPY because its unit is a whole yen). Split these c cents among the n sharers: each owes floor(c/n), and the first c mod n sharers in the order of trip.travellers owe one cent more. The payer is credited c. A traveller's balance is credits minus debts: positive means they are owed. Compute with integers (BigInt), never floating point.",
  "constraints": [
    "The balances of all travellers add up to exactly 0 cents for any costs and rates",
    "The balance is missing if any entry's cost uses a non-EUR currency that has no rate; no partial amounts are computed then"
  ],
  "verification": [
    {
      "command": "npm run test:unit -- tests/unit/balance.test.ts",
      "asserts": [
        "10.00 EUR paid by Ann, shared by Ann, Ben, Cat gives +6.66, -3.33, -3.33 (Ann owes the extra cent)",
        "1000 JPY at rate 0.0062 is 620 cents",
        "half a cent rounds up, checked with an amount where floating point would round down",
        "random trips always sum to exactly 0",
        "a payer who is not a sharer is credited the whole amount"
      ]
    }
  ]
}

## TRIP-02 [behavior]: Show the trip with one region per day

{
  "expectation": "With a trip stored, the trip name is the only level-1 heading and there is one region per day named exactly \"Day 1\", \"Day 2\", ..., in order, each showing its date (first day plus n-1), its list of entries and the button \"Add entry\".",
  "constraints": [
    "Date text is fixed English like \"Mon 3 May 2027\", in a <time datetime=\"YYYY-MM-DD\"> element, not part of the region name; compute with UTC arithmetic",
    "Page order: trip name and global actions, the days, then Travellers, Exchange rates, Balance, Packing list (those are added by later behaviors)"
  ]
}

## TRIP-01 [behavior]: Create a trip

{
  "expectation": "With no trip stored, the page shows the heading \"Tripboard\", a form with \"Trip name\", \"First day\" (date input), \"Number of days\" (number input, empty at first) and the button \"Create trip\", plus the \"Import trip\" file field once FILE-02 is built; submitting valid values stores a trip with that many empty days.",
  "constraints": [
    "Creating is a commit whose change returns the existing trip unchanged if one is already stored"
  ]
}

## FND-APP [foundation]: Project scaffolding: Vite, React, TypeScript, test runners

{
  "statement": "The repository root is an npm project (Vite, React, TypeScript in strict mode, compile target ES2020 or later). `npm install` then `npm run build` type-checks and writes a static site to dist/. `npm run test:unit` runs Vitest (files tests/unit/**), `npm run test:e2e` builds and runs Playwright (files tests/e2e/**) against dist/, `npm test` runs both and fails if either fails. There is an index page titled Tripboard with <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">.",
  "constraints": [
    "The Playwright web server serves dist/ from a sub-folder URL (for example http://localhost:PORT/some/folder/), never from the server root, so every e2e test also proves that the site works from any folder",
    "Playwright config: use launchOptions.executablePath '/opt/pw-browsers/chromium' only if that file exists, else the default browser; do not download browsers on a machine that has it",
    "Extra arguments reach the runner: `npm run test:e2e -- --grep X` and `npm run test:unit -- <file>` work",
    "Every Playwright test title starts with the id of the node it verifies followed by a colon, e.g. \"MOVE-02: up at the top of a day goes to the day before\"",
    ".gitignore covers node_modules, dist and test output"
  ]
}

## DEC-STACK [decision]: Static client-only React app that needs no server and no secure context

{
  "category": "stack",
  "statement": "Vite + React + TypeScript, built with a relative base ('./'). No server code, no network requests at runtime (no CDN fonts or scripts), no accounts, no client-side router with path URLs, no service worker. No API that exists only in secure contexts (crypto.randomUUID, navigator.locks and the like): ids come from Date.now/Math.random or crypto.getRandomValues. No UI, state or drag-and-drop library is required; adding one is allowed if every behavior still holds."
}

Named in the text above but not included: SAVE-04 (Storage problems are told, never silently ignored), SAVE-02 (Other tabs follow changes at once), PHONE-01 (The whole app works on a 360px touch screen), API-FILE (The trip file format), FILE-02 (Import a trip after asking)

