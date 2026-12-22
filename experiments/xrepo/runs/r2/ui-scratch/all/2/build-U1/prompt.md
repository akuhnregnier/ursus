You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Scaffolding, trip, entries, saving and two tabs):

# FND-APP [foundation]: Project scaffolding, build and test setup

{
  "statement": "The repository root is a Vite + React + TypeScript (strict) project. `npm install` then `npm run build` type-checks and writes a static site to dist/. `npm test` runs all unit tests (Vitest, tests/unit/**/*.test.ts) and then all browser tests (Playwright Test, tests/e2e/**/*.spec.ts) once, without watch mode, and exits non-zero if any fails.",
  "constraints": [
    "Vite `base` is './', so dist/ works when served from any folder, at any depth; no absolute asset URLs and no URL routing.",
    "playwright.config.ts builds the app and serves dist/ itself (webServer) from a sub-folder URL such as http://localhost:PORT/some/folder/, never from the server root, and every browser test runs against that URL.",
    "Chromium: set use.launchOptions.executablePath to '/opt/pw-browsers/chromium' when that file exists, otherwise leave it unset. Never download browsers on this workstation.",
    "Each browser test title starts with the id of the behavior or policy it verifies followed by a colon (for example `ENTRY-01: ...`), because the verification commands select tests with -g \"ID:\".",
    "Vitest only picks up tests/unit/, Playwright only tests/e2e/."
  ],
  "verification": [
    {
      "command": "npm install && npm run build && npm test",
      "asserts": [
        "the build succeeds and dist/index.html exists and refers to its assets with relative URLs",
        "npm test runs both Vitest and Playwright and terminates",
        "the browser tests load the app from a sub-folder URL"
      ]
    }
  ]
}

Rules: POL-UI [direct+layer via PLATFORM], POL-PHONE [direct+layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: DEC-STACK
Within: PLATFORM

# TRIP-01 [behavior]: Create a trip

{
  "expectation": "While there is no trip, the app shows only a form with \"Trip name\", \"First day\" (date field), \"Number of days\" and the button \"Create trip\" (plus \"Import trip\" once files are built); submitting valid values creates the trip and shows it.",
  "verification": [
    {
      "command": "npx playwright test -g \"TRIP-01:\"",
      "asserts": [
        "the form is shown on first visit",
        "after submitting, the trip name is the only level-1 heading and the form is gone",
        "the trip is still there after a reload",
        "empty or blank name, missing date, and 0, 61, 1.5 or empty days are each refused with a message and nothing is stored",
        "1 and 60 days are accepted",
        "if a trip has been stored meanwhile (written to localStorage without a storage event), submitting the form does not replace it"
      ]
    }
  ],
  "constraints": [
    "The form does its own validation (noValidate) so that the messages are the app's.",
    "Creating the trip is not an undo step: history starts empty.",
    "Undo, the regions and the other controls appear only once there is a trip."
  ]
}

Rules: POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-TRIP
Depends on: FND-APP, DEC-STACK (2 hops)
Within: TRIP

# TRIP-02 [behavior]: One region per day with its date

{
  "expectation": "Once a trip exists, there is one region per day, in order, with the accessible name \"Day 1\", \"Day 2\" and so on, each also showing its date in the form `Mon 4 May 2026`.",
  "verification": [
    {
      "command": "npx playwright test -g \"TRIP-02:\"",
      "asserts": [
        "a 3-day trip starting 2026-12-31 has exactly the regions Day 1 to Day 3 showing Thu 31 Dec 2026, Fri 1 Jan 2027, Sat 2 Jan 2027",
        "the date is not part of the region's name",
        "the dates are the same with the browser in Pacific/Auckland and America/Los_Angeles"
      ]
    }
  ],
  "constraints": [
    "The date is in a <time datetime=\"YYYY-MM-DD\"> element and formatted with fixed English names, independent of the browser locale."
  ]
}

Rules: POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-TRIP
Depends on: TRIP-01, FND-APP (2 hops), DEC-STACK (3 hops)
Within: TRIP

# ENTRY-01 [behavior]: Add an entry

{
  "expectation": "Each day has a button \"Add entry\" that opens a form with \"What\", \"Time\" (optional) and \"Note\" (optional, multi-line) and a \"Save\" button; saving appends the entry to the end of that day's list.",
  "verification": [
    {
      "command": "npx playwright test -g \"ENTRY-01:\"",
      "asserts": [
        "the entry is the last list item of that day only, showing what, time and note",
        "two entries keep the order in which they were added even if their times say otherwise",
        "a blank What is refused with `Please enter what`",
        "an entry without time and note works",
        "entries survive a reload"
      ]
    }
  ],
  "constraints": [
    "Each day's entries are a list (<ul>/<li>); \"Time\" is a time input."
  ]
}

Rules: DEC-FORMS [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-TRIP
Depends on: TRIP-02, TRIP-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
Within: ENTRY

# ENTRY-02 [behavior]: Edit an entry

{
  "expectation": "The button \"Edit <what>\" of an entry opens the entry form filled with its values; Save changes the entry in place.",
  "verification": [
    {
      "command": "npx playwright test -g \"ENTRY-02:\"",
      "asserts": [
        "the form shows the current values",
        "after Save the entry has the new values at the same position and its buttons carry the new name",
        "Cancel and Escape change nothing",
        "saving unchanged values adds no undo history entry to the stored document"
      ]
    }
  ]
}

Rules: DEC-FORMS [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-TRIP
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: ENTRY

# ENTRY-03 [behavior]: Remove an entry

{
  "expectation": "The button \"Remove <what>\" removes that entry at once, without asking.",
  "verification": [
    {
      "command": "npx playwright test -g \"ENTRY-03:\"",
      "asserts": [
        "only that entry disappears, also when another has the same name",
        "it stays removed after reload",
        "focus lands on that day's Add entry button"
      ]
    }
  ]
}

Rules: DEC-FORMS [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: ENTRY

# SYNC-01 [behavior]: A second tab never loses work

{
  "expectation": "When the trip is open in two tabs and it is changed in one, the other shows the change without a reload, and its next change keeps it.",
  "verification": [
    {
      "command": "npx playwright test -g \"SYNC-01:\"",
      "asserts": [
        "an entry added in tab A appears in tab B without reload",
        "adding in B afterwards leaves both entries, also after reload",
        "a tab whose storage event was not delivered (document changed directly in localStorage) still keeps the stored entry when it makes its next change",
        "unreadable stored text is preserved under tripboard.unreadable"
      ]
    }
  ]
}

Rules: POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: TRIP

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## POL-UI [policy]: Control names, messages and keyboard use

{
  "severity": "hard",
  "statement": "All texts are English. Every control has as its accessible name exactly the words the graph quotes (inputs by a visible <label>, buttons by their text or aria-label). A part the graph calls a region is a <section> labelled by its heading, so that its accessible name is exactly the quoted title. Everything except mouse dragging works with the keyboard alone, with a visible focus indicator. Refused input is explained in a role=\"alert\" next to the form, keeps what was typed, and changes nothing. Text entered by people is shown as text, never interpreted as HTML.",
  "verification": [
    {
      "command": "npx playwright test -g \"POL-UI:\"",
      "asserts": [
        "the controls of the screens built so far are found by role and exact accessible name",
        "a name containing <b> is shown literally",
        "a trip can be created and an entry added using only the keyboard"
      ]
    }
  ],
  "metadata": {
    "rationale": "The owner named the controls; tests and assistive technology find them by these names."
  }
}

## POL-PHONE [policy]: Usable on a phone

{
  "severity": "hard",
  "statement": "On a 360 x 640 CSS px touch screen every function except mouse dragging is usable: index.html has a width=device-width viewport meta tag, the page never scrolls horizontally (long words and names wrap), layout is a single column there, and buttons, checkboxes (with their label) and fields are at least 44 px high. Nothing is reachable only by hover.",
  "verification": [
    {
      "command": "npx playwright test -g \"POL-PHONE:\"",
      "asserts": [
        "at 360x640 with hasTouch, document.scrollWidth does not exceed 360 with a 60-character word in every free-text value shown",
        "the controls of the screens built so far are at least 44 px high (for checkboxes, the clickable label)"
      ]
    }
  ],
  "metadata": {
    "rationale": "Some travellers only have a phone on the way. Moving entries works there with the Move up/down buttons, so touch dragging is not needed."
  }
}

## DEC-STACK [decision]: React + TypeScript, plain CSS, no runtime libraries beyond React

{
  "category": "stack",
  "statement": "Runtime dependencies are only react and react-dom. State, drag and drop (native HTML5 drag-and-drop events), dates and money are written in the project; styling is plain CSS. Layout of src/: model/ (pure TypeScript functions on the trip, no React, no browser APIs), store/ (persistence, undo history, subscription), ui/ (React components).",
  "constraints": [
    "The built app makes no network requests besides loading its own files: no server, accounts, analytics, CDN fonts or scripts.",
    "Do not use APIs that exist only in secure contexts (crypto.randomUUID, navigator.locks): the site may be served over plain http, e.g. to a phone on the local network. Ids are random strings built with Math.random and Date.now."
  ],
  "verification": [
    {
      "command": "npx vitest run tests/unit/architecture.test.ts",
      "asserts": [
        "package.json lists only react and react-dom under dependencies",
        "src/model imports nothing from react, src/store or src/ui"
      ]
    }
  ],
  "metadata": {
    "rationale": "The product is small; fixed boundaries let several developers extend one code base without diverging.",
    "rejected_alternatives": [
      {
        "title": "Drag-and-drop or state library",
        "reason": "Adds a dependency and a second set of conventions for something the platform already does."
      }
    ]
  }
}

## DEC-STORE [decision]: One stored document is the truth; every change is a command applied to it

{
  "category": "architecture",
  "statement": "Everything saved lives in localStorage under the key `tripboard` as one JSON document {\"version\":1,\"trip\":Trip|null,\"history\":Trip[]} (history = previous trips, newest last, for Undo). Every change goes through one store function that, synchronously in the same task: reads the document from localStorage again, applies a pure command from src/model to THAT trip (commands address days by index and entries, travellers and items by id), pushes the previous trip onto history if the result differs (except where a node says several changes form one step), trims history to the newest 50, writes the document, and re-renders. The UI never writes a trip object it has held in React state.",
  "constraints": [
    "The app listens to the `storage` event and shows what another tab saved, without a reload. Two open tabs therefore show the same trip and history, and a change in one never removes a change made in the other.",
    "A command whose target no longer exists (removed in another tab) changes nothing unless a node says otherwise.",
    "A command that changes nothing writes no history step.",
    "If writing fails (quota or blocked storage), retry once with history cut to the newest 20; if it still fails, the change is not applied and a role=\"alert\" says `This change could not be saved`.",
    "If the stored text cannot be read as a valid document, copy it unchanged to the key `tripboard.unreadable`, show the create-trip form with the alert `The saved trip could not be read`, and only then allow writes.",
    "Search text and open forms are UI state: not stored, not undoable."
  ],
  "verification": [
    {
      "command": "npx playwright test -g \"SYNC-\"",
      "asserts": [
        "changes made alternately in two tabs of one browser context are all present in both and after reload",
        "the stored document has the stated shape and at most 50 history entries"
      ]
    }
  ],
  "metadata": {
    "rationale": "The owner fears losing a trip that is open twice. Re-reading before each write makes a stale tab harmless, and keeping history in the same document means Undo can never restore a snapshot that silently drops the other tab's newer work.",
    "rejected_alternatives": [
      {
        "title": "Lock out the second tab",
        "reason": "Stops people from using two windows and needs reliable detection of closed tabs."
      },
      {
        "title": "Undo history per tab in memory",
        "reason": "Undo in a stale tab would overwrite changes made in the other one."
      }
    ]
  }
}

## DEC-SCOPE [decision]: Deliberately not built

{
  "category": "interface",
  "statement": "Not part of this version: renaming the trip or changing its dates or length, deleting the trip or starting another one (other than by import), removing or renaming travellers or packing items, redo, offline installation (service worker), dragging by touch, more than one trip. Do not add controls for these.",
  "verification": [
    {
      "kind": "manual",
      "steps": [
        "Open the app with a trip and look through every control"
      ],
      "expected": "There is no control for any of the listed features"
    }
  ],
  "metadata": {
    "rationale": "The request does not ask for them; a mistake just made is reversed with Undo. The owner may overrule any of these."
  }
}

## DOM-TRIP [domain]: Trip data model

{
  "statement": "Trip = {id, name, firstDay: \"YYYY-MM-DD\", days: Entry[][] (1 to 60, index 0 = Day 1), travellers: {id,name}[], rates: {USD?,GBP?,CHF?,JPY?: decimal string}, packing: {id,name,packed: boolean}[]}. Entry = {id, what, time: \"\" | \"HH:MM\", note: string, cost: null | {amountMinor: integer, currency: \"EUR\"|\"USD\"|\"GBP\"|\"CHF\"|\"JPY\", paidBy: travellerId, sharedBy: travellerId[]}}. Define the complete type from the start, also fields a later unit first uses.",
  "constraints": [
    "name, what, traveller names and item names are trimmed and non-empty; a note keeps its line breaks.",
    "Ids are unique within their kind. paidBy and every sharedBy id name existing travellers; sharedBy is non-empty without repeats.",
    "Traveller names are unique, and so are packing item names, both compared trimmed and ignoring capitals.",
    "amountMinor is in the currency's smallest unit (cents; whole yen for JPY), from 1 to 99999999999. A rate is a string of digits with optional '.' and up to 8 decimals, greater than 0 and at most 1000000.",
    "The order of entries within a day is the order people gave them; it is never sorted by time or anything else.",
    "Date arithmetic is done on calendar dates (in UTC), so that no time zone or daylight-saving change can skip or repeat a day."
  ],
  "verification": [
    {
      "command": "npx vitest run tests/unit/trip.test.ts",
      "asserts": [
        "the validator accepts a full valid trip and rejects one violation of each stated invariant",
        "dates of consecutive days are consecutive across a daylight-saving change, month end, year end and 29 February"
      ]
    }
  ],
  "metadata": {
    "rationale": "One shared shape for storage, undo, export and import."
  }
}

## DEC-FORMS [decision]: Entry form behaviour, also while the trip changes elsewhere

{
  "category": "interface",
  "statement": "At most one entry form is open at a time (opening another discards it). The add form appears in its day, the edit form in place of its entry. It has \"Save\" and \"Cancel\"; Escape cancels. Opening focuses \"What\"; Save and Cancel return focus to the button that opened it. Saving an edit applies only the fields the person changed in the form to the entry as stored now, with Cost, Currency, Paid by and Shared by counting as one field. If the entry no longer exists, the form's contents are added as an entry at the end of the day it was opened in. If the trip is gone or has been replaced (other trip id), the form closes.",
  "verification": [
    {
      "command": "npx playwright test -g \"ENTRY-02:\"",
      "asserts": [
        "with a form open, a change of another field in a second tab survives Save",
        "saving an entry removed meanwhile adds it again",
        "only one form is open at a time"
      ]
    }
  ],
  "metadata": {
    "rationale": "A form can stay open while another tab, or Undo, changes the same entry; neither what was typed nor the other change may vanish silently."
  }
}

# Groups these nodes are in

## PLATFORM [layer]: App platform

{
  "description": "Scaffolding, stack, state handling and the rules every screen follows."
}

## TRIP [feature]: Create and see the trip

{
  "description": "The create form and the day-by-day view of the one trip."
}

## ENTRY [feature]: Entries

{
  "description": "Adding, editing and removing the things planned on a day."
}


