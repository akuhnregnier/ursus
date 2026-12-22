You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U4: Packing list, export and import):

# PACK-01 [behavior]: Add items and tick them off

{
  "expectation": "In the region \"Packing list\", \"Item\" and \"Add item\" add a thing with a checkbox named by the item; the region shows the count as \"2 of 5 packed\".",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"PACK-01:\"",
      "asserts": [
        "\"0 of 0 packed\" at first",
        "ticking and unticking updates the count and survives reload",
        "a blank item is refused; an item already there ignoring case is refused with \"<item> is already on the list\"",
        "adding and ticking are each one undo step"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Depends on: TRIP-02, TRIP-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
Within: PACK

# PACK-02 [behavior]: Templates add a sensible list in one click

{
  "expectation": "The buttons \"City\", \"Beach\" and \"Hiking\" append that template's items, unpacked, skipping every item already on the list ignoring case.",
  "constraints": [
    "City: Passport, Phone charger, Toothbrush, Comfortable shoes, Umbrella, Day bag",
    "Beach: Passport, Phone charger, Toothbrush, Swimsuit, Towel, Sunscreen, Sunglasses, Sun hat, Flip-flops",
    "Hiking: Passport, Phone charger, Toothbrush, Hiking boots, Rain jacket, Water bottle, First aid kit, Sunscreen, Map"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"PACK-02:\"",
      "asserts": [
        "each template adds exactly its items",
        "clicking twice adds nothing the second time",
        "overlapping templates and hand-typed items (e.g. \"toothbrush\") are not doubled",
        "ticks of existing items stay",
        "one Undo removes what one click added; a click that adds nothing is no step"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Depends on: PACK-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: PACK

# FILE-01 [behavior]: Export the trip

{
  "expectation": "\"Export trip\" downloads the whole trip as a JSON file named after it, \"<trip name>.json\".",
  "constraints": [
    "In the file name replace each of / \\ : * ? \" < > | and control characters with \"-\", strip leading and trailing dots and spaces, cut to 100 characters; if nothing is left use trip.json; keep other characters such as umlauts",
    "Shown only when there is a trip"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"FILE-01:\"",
      "asserts": [
        "the download's name is the trip name plus .json",
        "its content has all days, entries, costs, travellers, rates and packing state",
        "exporting changes nothing"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: API-FILE, DOM-TRIP
Depends on: TRIP-02, TRIP-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
Within: FILE

# FILE-02 [behavior]: Import a trip after asking

{
  "expectation": "Choosing a trip file in the file field \"Import trip\" asks with a confirm dialog before replacing the current trip and, if confirmed, shows the imported trip.",
  "constraints": [
    "Use window.confirm with: Replace \"<current name>\" with \"<new name>\"? This cannot be undone.",
    "The file is checked before asking; reset the field's value after every attempt",
    "Import uses replaceTrip, so the undo history is emptied: this settles 'Undo takes back every change' against 'importing can't be undone'",
    "An open entry form is closed and the search field is cleared"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"FILE-02:\"",
      "asserts": [
        "the dialog names both trips and says it cannot be undone",
        "accept: everything of the file is shown, survives reload, and Undo is disabled",
        "cancel: nothing changes, undo history included",
        "with no trip (create form) the file is imported without asking",
        "the same file can be chosen again right after",
        "an exported file imports to an identical trip"
      ]
    }
  ],
  "metadata": {
    "notes": "Import on the create form is an addition by the spec author, so that a phone can receive a trip without creating a dummy one first."
  }
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: API-FILE, DOM-TRIP
Depends on: FILE-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: FILE

# FILE-03 [behavior]: Refuse a file that is not a trip

{
  "expectation": "Choosing a file that is not a valid trip file shows \"This is not a Tripboard file\" in an alert, without a dialog, and changes nothing.",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"FILE-03:\"",
      "asserts": [
        "text, an image, other JSON and a tampered trip file are refused",
        "trip, storage and undo history are unchanged",
        "a file over 5 MB is refused the same way",
        "a following good import clears the message"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: API-FILE
Depends on: FILE-02, FILE-01 (2 hops), TRIP-02 (3 hops), TRIP-01 (4 hops), FND-APP (5 hops), DEC-STACK (6 hops)
Within: FILE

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
    "Invalid input saves nothing, keeps what was typed (exchange rate fields differ, see COST-03) and shows a short message with role=\"alert\" that names the field; the message goes away after a successful save",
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
    },
    {
      "command": "npm run test:e2e -- --grep \"POL-PHONE:\"",
      "asserts": [
        "creating a trip and adding, editing and removing an entry work by tap at 360px with 200-character unbroken text, without horizontal scrolling and with controls at least 40px high",
        "moving, undoing and searching work by tap at 360px, without horizontal scrolling and with controls at least 40px high",
        "adding travellers, saving a cost by ticking and entering a rate work by tap at 360px with a 200-character traveller name, without horizontal scrolling and with controls and checkbox rows at least 40px high"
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

## API-FILE [api_contract]: The trip file format

{
  "statement": "A trip file is UTF-8 JSON: {\"format\":\"tripboard\",\"version\":1,\"trip\":Trip} with Trip exactly as in DOM-TRIP. It holds the whole trip and no undo history.",
  "constraints": [
    "Reading accepts a file only if it parses (a leading BOM is allowed), format and version are exactly these, every required field has the right type and every invariant of DOM-TRIP holds; unknown extra fields are dropped",
    "Everything the app can create must be accepted: parsing an exported file gives back the same trip"
  ],
  "verification": [
    {
      "command": "npm run test:unit -- tests/unit/file.test.ts",
      "asserts": [
        "round trip of a full trip is identical",
        "rejects non-JSON, other JSON, another version, a missing field, 0 or 61 days, a cost with an unknown payer or empty sharedBy, a non-integer amount, a bad date, duplicate ids"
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

# Groups these nodes are in

## PACK [feature]: Packing list

{
  "description": "Things to take along."
}

## FILE [feature]: Export and import

{
  "description": "Keep a trip as a file and move it between devices."
}

Named in the text above but not included: SAVE-04 (Storage problems are told, never silently ignored), SAVE-02 (Other tabs follow changes at once), COST-03 (Enter exchange rates for the currencies in use), PHONE-01 (The whole app works on a 360px touch screen), MOVE-02 (Move an entry up or down with buttons)

