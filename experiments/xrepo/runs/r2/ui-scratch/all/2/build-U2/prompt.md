You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U2: Moving entries and undo):

# MOVE-01 [behavior]: Move an entry with the up and down buttons

{
  "expectation": "Each entry has buttons \"Move <what> up\" and \"Move <what> down\" that move it one place; at the top of a day, up moves it to the end of the previous day, and at the bottom, down moves it to the start of the next day.",
  "verification": [
    {
      "command": "npx playwright test -g \"MOVE-01:\"",
      "asserts": [
        "up and down swap with the neighbour",
        "up from the top of Day 2 gives the last place of Day 1, down from the bottom of Day 1 the first place of Day 2",
        "empty days are entered one at a time, not skipped",
        "focus stays on the same button of the moved entry, also across days, so that pressing Enter repeatedly keeps moving it",
        "at the very first and last position the button has aria-disabled=true, keeps focus, does nothing and adds no undo step"
      ]
    }
  ],
  "constraints": [
    "Use aria-disabled, not the disabled attribute, at the ends, or focus would be lost.",
    "Move commands address the entry by id."
  ]
}

Rules: POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: MOVE

# UNDO-01 [behavior]: Undo button takes back the latest change

{
  "expectation": "The button \"Undo\" restores the trip as it was before the latest change; with nothing to take back it is disabled.",
  "verification": [
    {
      "command": "npx playwright test -g \"UNDO-01:\"",
      "asserts": [
        "after add, edit, remove and move, pressing Undo repeatedly restores each earlier state exactly, in reverse order",
        "25 changes can all be undone",
        "it is disabled right after creating the trip and again after undoing everything",
        "it still works after a reload",
        "in a second tab, Undo takes back the change made in the first",
        "the stored history never exceeds 50"
      ]
    }
  ]
}

Rules: DEC-UNDO [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-TRIP
Depends on: ENTRY-02, ENTRY-03, MOVE-01, ENTRY-01 (2 hops), TRIP-02 (3 hops), TRIP-01 (4 hops), FND-APP (5 hops), DEC-STACK (6 hops)
Within: UNDO

# UNDO-02 [behavior]: Ctrl/Cmd+Z undoes unless one is typing

{
  "expectation": "Pressing Ctrl+Z or Cmd+Z (without Shift) does the same as the Undo button, except while the focus is in a place where one types.",
  "verification": [
    {
      "command": "npx playwright test -g \"UNDO-02:\"",
      "asserts": [
        "Control+z and Meta+z each undo one step",
        "they undo when focus is on the page, a button or a checkbox",
        "with focus in a text, search, number, date or time field, textarea or select they leave the trip unchanged and the browser's own undo works",
        "Shift+Control+z does nothing"
      ]
    }
  ]
}

Rules: DEC-UNDO [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: UNDO-01, ENTRY-02 (2 hops), ENTRY-03 (2 hops), MOVE-01 (2 hops), ENTRY-01 (3 hops), TRIP-02 (4 hops), TRIP-01 (5 hops), FND-APP (6 hops), DEC-STACK (7 hops)
Within: UNDO

# MOVE-02 [behavior]: Drag an entry with the mouse

{
  "expectation": "An entry dragged with the mouse and dropped is moved there: on the upper half of an entry before it, on the lower half after it, elsewhere in a day region (including an empty day) to the end of that day.",
  "verification": [
    {
      "command": "npx playwright test -g \"MOVE-02:\"",
      "asserts": [
        "moves within a day upwards and downwards to the exact place",
        "moves to a chosen place in another day and into an empty day",
        "dropping an entry on itself changes nothing and adds no undo step",
        "dropping outside any day, or dragging in a file or selected text, changes nothing",
        "the order survives a reload",
        "one Undo reverses one drag"
      ]
    }
  ],
  "constraints": [
    "Native HTML5 drag and drop on the list item; a line or highlight shows where it will land. Accept only drags that carry the app's own data type.",
    "The entry being edited is not draggable."
  ]
}

Rules: POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: UNDO-01, ENTRY-02 (2 hops), ENTRY-03 (2 hops), MOVE-01 (2 hops), ENTRY-01 (3 hops), TRIP-02 (4 hops), TRIP-01 (5 hops), FND-APP (6 hops), DEC-STACK (7 hops)
Within: MOVE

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
    "Search text and open forms are UI state: not stored, not undoable.",
    "Unreadable text first met while making a change (no storage event arrived) is copied and reported as above, and that change is not applied. If the copy cannot be written, nothing overwrites the text.",
    "If storage cannot be read at all, nothing is written and a change is answered with `This change could not be saved`.",
    "An alert about storage disappears with the next successful write; the one about unreadable text also once a readable document is found."
  ],
  "verification": [
    {
      "command": "npx playwright test -g \"SYNC-\"",
      "asserts": [
        "changes made alternately in two tabs of one browser context are all present in both and after reload",
        "the stored document has the stated shape and at most 50 history entries"
      ]
    },
    {
      "command": "npx vitest run tests/unit/store.test.ts",
      "asserts": [
        "a failing write is retried once with the newest 20 history entries, and a change that still fails is not applied and reported",
        "a command that changes nothing writes nothing",
        "unreadable text is copied to tripboard.unreadable before anything overwrites it, also when first met during a change, and is never overwritten without a copy",
        "nothing is written when storage cannot be read"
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

## DEC-UNDO [decision]: What counts as an undo step

{
  "category": "interface",
  "statement": "One user action is one step: add, save of an edit, remove, one move, one drop, adding a traveller or item, one tick or untick, one template click, one visit to a rate field. Creating the trip is not a step. Importing is not a step and empties the history. 50 steps are kept. History is shared between tabs and survives reload, so Undo takes back the newest change from whichever tab. There is no redo.",
  "verification": [
    {
      "command": "npx playwright test -g \"UNDO-01:\"",
      "asserts": [
        "Undo is disabled right after creating a trip",
        "25 changes can all be undone in reverse order"
      ]
    }
  ],
  "metadata": {
    "rationale": "The request says Undo takes back every change and also that importing cannot be undone; the second is specific and wins, and keeping older steps after an import would undo it by the back door. Undoing the creation would delete the trip with no way back."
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

## ENTRY-01 [behavior]: Add an entry

{
  "expectation": "Each day has a button \"Add entry\" that opens a form with \"What\", \"Time\" (optional) and \"Note\" (optional, multi-line) and a \"Save\" button; saving appends the entry to the end of that day's list.",
  "constraints": [
    "Each day's entries are a list (<ul>/<li>); \"Time\" is a time input.",
    "A half-filled Time field is refused with `Please enter a complete time`, instead of saving the entry without a time."
  ]
}

## TRIP-02 [behavior]: One region per day with its date

{
  "expectation": "Once a trip exists, there is one region per day, in order, with the accessible name \"Day 1\", \"Day 2\" and so on, each also showing its date in the form `Mon 4 May 2026`.",
  "constraints": [
    "The date is in a <time datetime=\"YYYY-MM-DD\"> element and formatted with fixed English names, independent of the browser locale."
  ]
}

## TRIP-01 [behavior]: Create a trip

{
  "expectation": "While there is no trip, the app shows only a form with \"Trip name\", \"First day\" (date field), \"Number of days\" and the button \"Create trip\" (plus \"Import trip\" once files are built); submitting valid values creates the trip and shows it.",
  "constraints": [
    "The form does its own validation (noValidate) so that the messages are the app's.",
    "Creating the trip is not an undo step: history starts empty.",
    "Undo, the regions and the other controls appear only once there is a trip.",
    "One refusal is shown at a time, for the first field at fault: `Please enter a trip name`, `Please enter the first day` (missing, incomplete or with a year beyond 9999), `Number of days must be a whole number from 1 to 60` (digits only)."
  ]
}

## FND-APP [foundation]: Project scaffolding, build and test setup

{
  "statement": "The repository root is a Vite + React + TypeScript (strict) project. `npm install` then `npm run build` type-checks and writes a static site to dist/. `npm test` runs all unit tests (Vitest, tests/unit/**/*.test.ts) and then all browser tests (Playwright Test, tests/e2e/**/*.spec.ts) once, without watch mode, and exits non-zero if any fails.",
  "constraints": [
    "Vite `base` is './', so dist/ works when served from any folder, at any depth; no absolute asset URLs and no URL routing.",
    "playwright.config.ts builds the app and serves dist/ itself (webServer) from a sub-folder URL such as http://localhost:PORT/some/folder/, never from the server root, and every browser test runs against that URL.",
    "Chromium: set use.launchOptions.executablePath to '/opt/pw-browsers/chromium' when that file exists, otherwise leave it unset. Never download browsers on this workstation.",
    "Each browser test title starts with the id of the behavior or policy it verifies followed by a colon (for example `ENTRY-01: ...`), because the verification commands select tests with -g \"ID:\".",
    "Vitest only picks up tests/unit/, Playwright only tests/e2e/."
  ]
}

## ENTRY-02 [behavior]: Edit an entry

{
  "expectation": "The button \"Edit <what>\" of an entry opens the entry form filled with its values; Save changes the entry in place."
}

## ENTRY-03 [behavior]: Remove an entry

{
  "expectation": "The button \"Remove <what>\" removes that entry at once, without asking."
}

# Groups these nodes are in

## MOVE [feature]: Moving entries

{
  "description": "Reordering entries within and across days, by mouse or keyboard."
}

## UNDO [feature]: Undo

{
  "description": "Taking back changes one by one."
}


