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
  "description": "Adding, editing and removing the things planned on a day."
}

Rules: DEC-FORMS [direct], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: PLATFORM
Contains: ENTRY-01 (Add an entry), ENTRY-02 (Edit an entry), ENTRY-03 (Remove an entry)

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

# MOVE [feature]: Moving entries

{
  "description": "Reordering entries within and across days, by mouse or keyboard."
}

Rules: POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: PLATFORM
Contains: MOVE-01 (Move an entry with the up and down buttons), MOVE-02 (Drag an entry with the mouse)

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

# COST [feature]: Travellers, costs and balance

{
  "description": "Who travels, what entries cost, and who owes whom."
}

Rules: DEC-FORMS [direct], DEC-UNDO [direct], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: PLATFORM
Contains: COST-01 (Add travellers), COST-02 (Give an entry a cost), COST-03 (Enter exchange rates), COST-04 (Show the balance)

# COST-01 [behavior]: Add travellers

{
  "expectation": "In the region \"Travellers\", entering \"Traveller name\" and pressing \"Add traveller\" (or Enter) adds the person to the listed travellers and clears the field.",
  "verification": [
    {
      "command": "npx playwright test -g \"COST-01:\"",
      "asserts": [
        "travellers are listed in the order added and survive reload",
        "a blank name is refused",
        "`ann` after `Ann` is refused with `ann is already a traveller`",
        "Undo removes the last one"
      ]
    }
  ]
}

Rules: DEC-FORMS [inherited], DEC-UNDO [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-TRIP
Depends on: TRIP-01, FND-APP (2 hops), DEC-STACK (3 hops)
Within: COST

# COST-02 [behavior]: Give an entry a cost

{
  "expectation": "The entry form also has \"Cost\", \"Currency\" (EUR, USD, GBP, CHF, JPY; EUR preselected), \"Paid by\" (a select of the travellers, the first preselected) and a group \"Shared by\" with a checkbox per traveller labelled with the name, all ticked at first; a saved cost is shown with its entry as `12.50 USD, paid by Ann, shared by Ann, Ben`.",
  "verification": [
    {
      "command": "npx playwright test -g \"COST-02:\"",
      "asserts": [
        "the shown text has two decimals, none for JPY (`1200 JPY, ...`)",
        "`12,5` and `12.5` both save as 12.50",
        "an empty Cost saves the entry without a cost, and clearing it removes an existing cost",
        "0, negative, letters, three decimals, or decimals for JPY are refused",
        "a cost with no travellers or with nobody ticked is refused",
        "editing shows the stored payer, currency and ticks; a traveller added after the cost was saved is unticked for it",
        "changing only the note keeps the cost"
      ]
    }
  ],
  "constraints": [
    "\"Cost\" is a text input with inputmode=decimal; accept up to 9 digits before the separator, '.' or ',', and no thousands separators.",
    "Refusal messages: `Enter a cost such as 12.50`, `Add a traveller first`, `Tick at least one person`.",
    "For an entry that has no cost yet, every traveller is ticked unless the person unticked them in this form, including one who appears while the form is open.",
    "The cost fields are saved as one field in the sense of DEC-FORMS; if the chosen payer no longer exists at Save, refuse."
  ]
}

Rules: DEC-FORMS [inherited], DEC-UNDO [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-TRIP
Depends on: COST-01, ENTRY-02, ENTRY-01 (2 hops), TRIP-01 (2 hops), FND-APP (3 hops), TRIP-02 (3 hops), DEC-STACK (4 hops)
Within: COST

# COST-03 [behavior]: Enter exchange rates

{
  "expectation": "The region \"Exchange rates\" has, for each non-euro currency in use, a field \"<CODE> in EUR\" (such as \"USD in EUR\") for what one unit is worth in euros.",
  "verification": [
    {
      "command": "npx playwright test -g \"COST-03:\"",
      "asserts": [
        "a field appears when a currency comes into use and disappears when no entry uses it any more",
        "the balance follows a valid value as it is typed, without leaving the field",
        "`0,9` and `0.9` mean the same; 0.0062 is kept exactly",
        "empty, 0 or non-numeric text leaves the currency without a rate, so the balance reports it missing",
        "the rate survives reload",
        "typing a multi-digit rate is undone by one Undo, back to the previous rate"
      ]
    }
  ],
  "constraints": [
    "Every input event stores the rate if the text is valid and removes it otherwise. All stores made during one focus of the field form a single undo step; if any other change happened in between (in any tab), a new step starts.",
    "While focused the field keeps the typed text; invalid non-empty text shows `Enter a number above 0`. Otherwise it shows the stored rate.",
    "Fields are listed in the order USD, GBP, CHF, JPY. With no currency in use besides EUR the region says `No exchange rates needed`."
  ]
}

Rules: DEC-FORMS [inherited], DEC-UNDO [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-MONEY
Depends on: COST-02, COST-01 (2 hops), ENTRY-02 (2 hops), ENTRY-01 (3 hops), TRIP-01 (3 hops), FND-APP (4 hops), TRIP-02 (4 hops), DEC-STACK (5 hops)
Within: COST

# COST-04 [behavior]: Show the balance

{
  "expectation": "The region \"Balance\" shows one line per traveller, in the order added, with what they are owed (+) or owe (-) in euros, such as `Ann: +12.50 EUR`, `Ben: -12.50 EUR` or `Cat: 0.00 EUR`.",
  "verification": [
    {
      "command": "npx playwright test -g \"COST-04:\"",
      "asserts": [
        "30 USD paid by Ann shared by Ann, Ben, Cat at rate 0.9 shows Ann: +18.00 EUR, Ben: -9.00 EUR, Cat: -9.00 EUR",
        "10 EUR split three ways shows lines that add up to zero",
        "while any currency in use has no rate, no amount is shown and the region says `Missing exchange rate: USD, GBP` (the missing codes)",
        "editing, removing and undoing costs updates it",
        "without travellers it says `Add travellers to see the balance`"
      ]
    }
  ],
  "constraints": [
    "Each line is one element with exactly that text, with an ASCII hyphen-minus and no thousands separators."
  ]
}

Rules: DEC-FORMS [inherited], DEC-UNDO [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-MONEY
Depends on: COST-03, COST-02 (2 hops), COST-01 (3 hops), ENTRY-02 (3 hops), ENTRY-01 (4 hops), TRIP-01 (4 hops), FND-APP (5 hops), TRIP-02 (5 hops), DEC-STACK (6 hops)
Within: COST

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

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

## DOM-MONEY [domain]: Exact conversion and splitting of costs

{
  "statement": "The balance is computed in whole euro cents with integer arithmetic (BigInt for the conversion, no floating point). Each cost is converted on its own: cents = amountMinor x rate (x 100 for JPY, whose minor unit is the yen), rounded half up; EUR has rate 1. These cents are split equally among sharedBy: everyone gets floor(cents / n), and the remaining cents go one each to the first sharers in the order of the Travellers list. The payer is credited the cents, each sharer debited their share; a balance is the sum of these.",
  "constraints": [
    "The balances of all travellers add up to exactly zero.",
    "A currency is in use when some entry's cost has it; EUR needs no rate. A stored rate of an unused currency is kept but ignored."
  ],
  "verification": [
    {
      "command": "npx vitest run tests/unit/balance.test.ts",
      "asserts": [
        "10.00 EUR paid by Ann shared by Ann, Ben, Cat gives +6.66, -3.33, -3.33",
        "1000 JPY at rate 0.0062 is 620 cents",
        "a half cent rounds up (0.05 USD at 0.9 is 5 cents)",
        "balances sum to zero for many random trips"
      ]
    }
  ],
  "metadata": {
    "rationale": "Rounding each cost before splitting keeps the sum exactly zero; the request fixes the zero sum but not who bears the odd cent, so this decides it."
  }
}

## PLATFORM [layer]: App platform

{
  "description": "Scaffolding, stack, state handling and the rules every screen follows."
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
    "Undo, the regions and the other controls appear only once there is a trip."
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
  "expectation": "The button \"Undo\" restores the trip as it was before the latest change; with nothing to take back it is disabled."
}


