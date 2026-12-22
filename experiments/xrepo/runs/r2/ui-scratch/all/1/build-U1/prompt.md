You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Scaffolding, store, trip, entries, saving and two tabs):

# FND-APP [foundation]: Project scaffolding: Vite, React, TypeScript, test runners

{
  "statement": "The repository root is an npm project (Vite, React, TypeScript in strict mode, compile target ES2020 or later). `npm install` then `npm run build` type-checks and writes a static site to dist/. `npm run test:unit` runs Vitest (files tests/unit/**), `npm run test:e2e` builds and runs Playwright (files tests/e2e/**) against dist/, `npm test` runs both and fails if either fails. There is an index page titled Tripboard with <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">.",
  "constraints": [
    "The Playwright web server serves dist/ from a sub-folder URL (for example http://localhost:PORT/some/folder/), never from the server root, so every e2e test also proves that the site works from any folder",
    "Playwright config: use launchOptions.executablePath '/opt/pw-browsers/chromium' only if that file exists, else the default browser; do not download browsers on a machine that has it",
    "Extra arguments reach the runner: `npm run test:e2e -- --grep X` and `npm run test:unit -- <file>` work",
    "Every Playwright test title starts with the id of the node it verifies followed by a colon, e.g. \"MOVE-02: up at the top of a day goes to the day before\"",
    ".gitignore covers node_modules, dist and test output"
  ],
  "verification": [
    {
      "command": "npm install && npm run build && npm test",
      "asserts": [
        "install, build and both test runners succeed",
        "dist/ holds a static site that loads with all assets from a sub-folder"
      ]
    }
  ]
}

Rules: DEC-STACK [direct], POL-PHONE [direct]
Depends on: DEC-STACK

# TRIP-01 [behavior]: Create a trip

{
  "expectation": "With no trip stored, the page shows the heading \"Tripboard\", a form with \"Trip name\", \"First day\" (date input), \"Number of days\" (number input, empty at first) and the button \"Create trip\", plus the \"Import trip\" file field once FILE-02 is built; submitting valid values stores a trip with that many empty days.",
  "constraints": [
    "Creating is a commit whose change returns the existing trip unchanged if one is already stored"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"TRIP-01:\"",
      "asserts": [
        "the form is shown when nothing is stored",
        "submitting the form in a tab when another tab has already created a trip does not replace that trip",
        "a blank name, a missing date, and 0, 61, 2.5 or an empty number of days are refused with an alert",
        "1 and 60 days are accepted",
        "after creating, the form is gone and the trip view shows"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Depends on: FND-APP, DEC-STACK (2 hops)
Within: TRIP

# TRIP-02 [behavior]: Show the trip with one region per day

{
  "expectation": "With a trip stored, the trip name is the only level-1 heading and there is one region per day named exactly \"Day 1\", \"Day 2\", ..., in order, each showing its date (first day plus n-1), its list of entries and the button \"Add entry\".",
  "constraints": [
    "Date text is fixed English like \"Mon 3 May 2027\", in a <time datetime=\"YYYY-MM-DD\"> element, not part of the region name; compute with UTC arithmetic",
    "Page order: trip name and global actions, the days, then Travellers, Exchange rates, Balance, Packing list (those are added by later behaviors)"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"TRIP-02:\"",
      "asserts": [
        "name is the h1 and the region names are exactly Day 1..Day n",
        "dates are consecutive across a month end, a year end, 29 February and a DST change, also with the browser in a time zone west of UTC and east of UTC"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Depends on: TRIP-01, FND-APP (2 hops), DEC-STACK (3 hops)
Within: TRIP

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

# SAVE-01 [behavior]: Every change survives closing the page

{
  "expectation": "Each change is in storage as soon as it is made, so reloading the page at any moment shows the same trip.",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"SAVE-01:\"",
      "asserts": [
        "a created trip and added, edited and removed entries are there after reload, without any extra save action"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: SAVE

# SAVE-02 [behavior]: Other tabs follow changes at once

{
  "expectation": "When the trip is open in two tabs and one changes it, the other shows the change without reloading.",
  "constraints": [
    "If the entry being edited, or the day of an open form, no longer exists after the change (removed, undone, trip replaced by import), the form closes without saving",
    "Otherwise an open form stays open with what was typed; its Save writes the form's fields over the entry as it is then (last save wins, Undo gets the other version back)"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"SAVE-02:\"",
      "asserts": [
        "with two pages of one browser context, an entry added in one appears in the other",
        "creating a trip in one tab replaces the form in the other"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: SAVE-01, ENTRY-01 (2 hops), TRIP-02 (3 hops), TRIP-01 (4 hops), FND-APP (5 hops), DEC-STACK (6 hops)
Within: SAVE

# SAVE-03 [behavior]: A tab never overwrites changes made elsewhere

{
  "expectation": "A change made in a tab is applied to the latest stored trip, so changes made in other tabs before it are all kept.",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"SAVE-03:\"",
      "asserts": [
        "alternating changes in two tabs are all present in both and after reload",
        "Save of a form opened before the other tab's changes keeps those changes to other entries",
        "Save for an entry that the other tab has removed does not bring it back and loses nothing else"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: SAVE-02, SAVE-01 (2 hops), ENTRY-01 (3 hops), TRIP-02 (4 hops), TRIP-01 (5 hops), FND-APP (6 hops), DEC-STACK (7 hops)
Within: SAVE

# SAVE-04 [behavior]: Storage problems are told, never silently ignored

{
  "expectation": "If storage cannot be written or read, the app says so in an alert and does not destroy what is stored.",
  "constraints": [
    "On a quota error drop the oldest history steps until the write fits; only if it fails with an empty history is the change refused",
    "A form whose Save failed stays open with what was typed",
    "If storage is not available at all, or the unreadable value cannot be copied, show the alert and write nothing"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"SAVE-04:\"",
      "asserts": [
        "when setItem throws, the screen keeps showing the stored trip and an alert says \"Could not save\"",
        "when only the history is too big, the change is saved after dropping the oldest undo steps",
        "an unreadable stored value is copied to the key \"tripboard.unreadable\", an alert says \"The saved trip could not be read\" and the create form is shown"
      ]
    }
  ]
}

Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: SAVE-01, ENTRY-01 (2 hops), TRIP-02 (3 hops), TRIP-01 (4 hops), FND-APP (5 hops), DEC-STACK (6 hops)
Within: SAVE

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## DEC-STACK [decision]: Static client-only React app that needs no server and no secure context

{
  "category": "stack",
  "statement": "Vite + React + TypeScript, built with a relative base ('./'). No server code, no network requests at runtime (no CDN fonts or scripts), no accounts, no client-side router with path URLs, no service worker. No API that exists only in secure contexts (crypto.randomUUID, navigator.locks and the like): ids come from Date.now/Math.random or crypto.getRandomValues. No UI, state or drag-and-drop library is required; adding one is allowed if every behavior still holds.",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"SAVE-01:\"",
      "asserts": [
        "the built app runs from a sub-folder URL"
      ]
    },
    "Review: src/ makes no fetch/XHR, loads nothing from another origin, and does not use crypto.randomUUID or navigator.locks"
  ],
  "metadata": {
    "rationale": "The owner asked for React with TypeScript, a static site in any folder and no server. It may be opened over plain http (e.g. from a laptop to a phone), where secure-context APIs are missing and would crash the app.",
    "rejected_alternatives": [
      {
        "title": "Offline-capable PWA",
        "reason": "Not requested; a service worker needs a secure context and complicates serving from any folder."
      }
    ]
  }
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

# Groups these nodes are in

## TRIP [feature]: Creating a trip and seeing its days

{
  "description": "Start a trip and see one region per day."
}

## ENTRY [feature]: Entries

{
  "description": "Add, edit and remove what happens on a day."
}

## SAVE [feature]: Saving

{
  "description": "Everything is saved in the browser at once and no trip gets lost."
}

Named in the text above but not included: MOVE-02 (Move an entry up or down with buttons), FILE-02 (Import a trip after asking), PHONE-01 (The whole app works on a 360px touch screen), API-FILE (The trip file format)

