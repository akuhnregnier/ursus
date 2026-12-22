You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U5: Export, import and printing):

# FILE-01 [behavior]: Export the trip

{
  "expectation": "The button \"Export trip\" downloads the whole trip as a Tripboard file named after the trip.",
  "verification": [
    {
      "command": "npx playwright test -g \"FILE-01:\"",
      "asserts": [
        "a trip named `Rome 2026` downloads as `Rome 2026.json`",
        "the content has entries, costs, travellers, rates and packing list",
        "characters \\ / : * ? \" < > | and control characters become `-`; leading and trailing dots and spaces are removed; if nothing is left the name is trip.json",
        "non-ASCII names are kept"
      ]
    }
  ]
}

Rules: DEC-UNDO [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-FILE, DOM-TRIP
Depends on: TRIP-01, FND-APP (2 hops), DEC-STACK (3 hops)
Within: FILE

# FILE-02 [behavior]: Import a trip

{
  "expectation": "Choosing a Tripboard file in the file field \"Import trip\" asks `Replace the current trip? This cannot be undone.` and on yes replaces the trip with the file's.",
  "verification": [
    {
      "command": "npx playwright test -g \"FILE-02:\"",
      "asserts": [
        "export, change, import restores the exported trip exactly",
        "declining changes nothing, including the undo history",
        "after accepting, the undo history is empty, Undo is disabled and the new trip survives reload",
        "another open tab shows the imported trip",
        "choosing the same file again asks again",
        "without a trip (create form) the file is loaded without asking"
      ]
    }
  ],
  "constraints": [
    "Ask with window.confirm, after the file has been validated.",
    "The field is available both on the create form and on the trip view. Reset its value after each choice."
  ]
}

Rules: DEC-UNDO [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-FILE, DOM-TRIP
Depends on: FILE-01, UNDO-01, ENTRY-02 (2 hops), ENTRY-03 (2 hops), MOVE-01 (2 hops), TRIP-01 (2 hops), ENTRY-01 (3 hops), FND-APP (3 hops), DEC-STACK (4 hops), TRIP-02 (4 hops)
Within: FILE

# FILE-03 [behavior]: Refuse a file that is not a trip

{
  "expectation": "Choosing a file that is not a valid Tripboard file shows `This is not a Tripboard file` and changes nothing.",
  "verification": [
    {
      "command": "npx playwright test -g \"FILE-03:\"",
      "asserts": [
        "a text file, some other JSON and a damaged Tripboard file are each refused without a confirmation question",
        "trip and undo history are unchanged",
        "it is also shown on the create form",
        "the message disappears after a later successful import or other change"
      ]
    }
  ]
}

Rules: DEC-UNDO [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-FILE, DOM-TRIP
Depends on: FILE-02, FILE-01 (2 hops), UNDO-01 (2 hops), ENTRY-02 (3 hops), ENTRY-03 (3 hops), MOVE-01 (3 hops), TRIP-01 (3 hops), ENTRY-01 (4 hops), FND-APP (4 hops), DEC-STACK (5 hops), TRIP-02 (5 hops)
Within: FILE

# PRINT-01 [behavior]: Print the trip

{
  "expectation": "The button \"Print\" opens the browser's print dialog, and on paper there are the trip name, all days with dates and all entries with time, note and cost, the balance and the packing list, but no buttons or forms.",
  "verification": [
    {
      "command": "npx playwright test -g \"PRINT-01:\"",
      "asserts": [
        "the button calls window.print",
        "in print media no button, input, select, textarea, form or form message is visible",
        "all days, including empty ones, and all entries are visible with a search active, and `Nothing found` is not",
        "an entry whose edit form is open is printed with its saved values",
        "the balance (or its missing-rate message) and every packing item are visible, with packed and unpacked told apart by a mark such as ☑ and ☐",
        "the Travellers and Exchange rates regions are left out"
      ]
    }
  ],
  "constraints": [
    "An entry's saved content stays in the DOM (hidden on screen only) while its edit form replaces it.",
    "The packed mark is CSS generated content, since the checkbox itself is not printed.",
    "Black on white; an entry is not split across pages (break-inside: avoid)."
  ]
}

Rules: DEC-PRINT-DOM [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: COST-04, PACK-02, SEARCH-01, COST-03 (2 hops), ENTRY-01 (2 hops), PACK-01 (2 hops), COST-02 (3 hops), TRIP-01 (3 hops), TRIP-02 (3 hops), COST-01 (4 hops), ENTRY-02 (4 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: PRINT

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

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

## DOM-FILE [domain]: Tripboard file format

{
  "statement": "A Tripboard file is UTF-8 JSON {\"format\":\"tripboard\",\"version\":1,\"trip\":Trip} with Trip exactly as in the data model; history is not included. A file is a trip only if it parses, has this format and version, and the trip satisfies every invariant of the data model. Unknown extra fields are dropped.",
  "verification": [
    {
      "command": "npx vitest run tests/unit/file.test.ts",
      "asserts": [
        "serialise then parse returns an equal trip",
        "each of: invalid JSON, other format or version, missing field, wrong type, dangling traveller id, 61 days, impossible date is rejected"
      ]
    }
  ],
  "metadata": {
    "rationale": "Import replaces the trip irreversibly, so anything doubtful is refused as a whole and never partly loaded."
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

## DEC-PRINT-DOM [decision]: Search hides on screen only; print-only differences are CSS

{
  "category": "pattern",
  "statement": "Entries and days that a search hides stay in the DOM and are hidden by a class that applies only within @media screen. What differs on paper is done with @media print rules, never with a second copy of the content in the DOM and not relying on beforeprint events. So printing, from the button or the browser menu, always shows the whole trip.",
  "verification": [
    {
      "command": "npx playwright test -g \"SEARCH-01:\"",
      "asserts": [
        "with a search active, a non-matching entry is not visible on screen but is visible after page.emulateMedia({media:'print'})"
      ]
    }
  ],
  "metadata": {
    "rationale": "Print must show everything even while a search is active, and duplicated content would confuse screen readers and tests.",
    "rejected_alternatives": [
      {
        "title": "Separate print view",
        "reason": "Duplicates every text in the DOM and drifts from the screen view."
      }
    ]
  }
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

## UNDO-01 [behavior]: Undo button takes back the latest change

{
  "expectation": "The button \"Undo\" restores the trip as it was before the latest change; with nothing to take back it is disabled.",
  "constraints": [
    "Undo is not itself a step: it puts back the newest history entry and removes it from history, through the store function of DEC-STORE."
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

## MOVE-01 [behavior]: Move an entry with the up and down buttons

{
  "expectation": "Each entry has buttons \"Move <what> up\" and \"Move <what> down\" that move it one place; at the top of a day, up moves it to the end of the previous day, and at the bottom, down moves it to the start of the next day.",
  "constraints": [
    "Use aria-disabled, not the disabled attribute, at the ends, or focus would be lost.",
    "Move commands address the entry by id."
  ]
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

## COST-04 [behavior]: Show the balance

{
  "expectation": "The region \"Balance\" shows one line per traveller, in the order added, with what they are owed (+) or owe (-) in euros, such as `Ann: +12.50 EUR`, `Ben: -12.50 EUR` or `Cat: 0.00 EUR`.",
  "constraints": [
    "Each line is one element with exactly that text, with an ASCII hyphen-minus and no thousands separators."
  ]
}

## PACK-02 [behavior]: Tick items off

{
  "expectation": "Each item has a checkbox named after it; a line in the region says how many are packed, such as `2 of 5 packed`."
}

## SEARCH-01 [behavior]: Search entries by title or note

{
  "expectation": "While the field \"Search trip\" has text, only entries whose What or Note contains it, ignoring capitals, are shown, each still under its day; days without a match are hidden.",
  "constraints": [
    "The text is trimmed; only spaces means no search.",
    "The message appears also when the trip has no entries at all.",
    "`<text>` in the message is the typed text without its outer spaces."
  ]
}

## COST-03 [behavior]: Enter exchange rates

{
  "expectation": "The region \"Exchange rates\" has, for each non-euro currency in use, a field \"<CODE> in EUR\" (such as \"USD in EUR\") for what one unit is worth in euros.",
  "constraints": [
    "Every input event stores the rate if the text is valid and removes it otherwise. All stores made during one focus of the field form a single undo step; if any other change happened in between (in any tab), a new step starts.",
    "While focused the field keeps the typed text; invalid non-empty text shows `Enter a number above 0`. Otherwise it shows the stored rate.",
    "Fields are listed in the order USD, GBP, CHF, JPY. With no currency in use besides EUR the region says `No exchange rates needed`.",
    "Valid text is, after trimming and reading ',' as '.', a rate as DOM-TRIP defines it with digits on both sides of any point: `1.`, `.5`, more than 8 decimals and more than 1000000 are invalid.",
    "An invalid rate is not a refused input in the sense of POL-UI: it does remove the stored rate.",
    "A visit that leaves the trip as it found it leaves no undo step. The window losing and regaining the focus does not end the visit."
  ]
}

## PACK-01 [behavior]: Add packing items

{
  "expectation": "In the region \"Packing list\", entering \"Item\" and pressing \"Add item\" (or Enter) appends the thing to the list, unticked, and clears the field.",
  "constraints": [
    "A blank item is refused with `Please enter an item`; `<item>` in the other message is the text as typed, without its outer spaces."
  ]
}

## COST-02 [behavior]: Give an entry a cost

{
  "expectation": "The entry form also has \"Cost\", \"Currency\" (EUR, USD, GBP, CHF, JPY; EUR preselected), \"Paid by\" (a select of the travellers, the first preselected) and a group \"Shared by\" with a checkbox per traveller labelled with the name, all ticked at first; a saved cost is shown with its entry as `12.50 USD, paid by Ann, shared by Ann, Ben`.",
  "constraints": [
    "\"Cost\" is a text input with inputmode=decimal; accept up to 9 digits before the separator, '.' or ',', and no thousands separators.",
    "Refusal messages: `Enter a cost such as 12.50`, `Add a traveller first`, `Tick at least one person`.",
    "For an entry that has no cost yet, every traveller is ticked unless the person unticked them in this form, including one who appears while the form is open.",
    "The cost fields are saved as one field in the sense of DEC-FORMS; if the chosen payer no longer exists at Save, refuse.",
    "If the chosen payer is gone, Paid by shows nobody and Save says `Choose who paid`. A traveller who is gone is no longer among the sharers.",
    "Cost counts as changed only if its text, Currency, the payer or a tick differ from what the form was opened with; with no cost text then and now it is unchanged. An unchanged cost of a stored entry is neither checked nor written.",
    "The sharers are shown, and stored when saved, in the order of the Travellers list."
  ]
}

## COST-01 [behavior]: Add travellers

{
  "expectation": "In the region \"Travellers\", entering \"Traveller name\" and pressing \"Add traveller\" (or Enter) adds the person to the listed travellers and clears the field.",
  "constraints": [
    "A blank name is refused with `Please enter a traveller name`."
  ]
}

# Groups these nodes are in

## FILE [feature]: Export and import

{
  "description": "Carrying the trip to another browser or keeping a copy."
}

## PRINT [feature]: Printing

{
  "description": "A paper copy of the plan."
}

Named in the text above but not included: DEC-FORMS (Entry form behaviour, also while the trip changes elsewhere)

