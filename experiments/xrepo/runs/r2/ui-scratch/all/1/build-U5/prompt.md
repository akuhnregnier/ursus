You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U5: Printing and phone):

# PRINT-01 [behavior]: Print the whole trip

{
  "expectation": "\"Print\" opens the browser's print dialog, and on paper there are the trip name, all days with dates and all entries with time, note and cost, the balance and the packing list with what is packed, but no buttons or form fields.",
  "constraints": [
    "Do it with print CSS, so the browser's own print menu gives the same result; nothing is cut off by fixed heights or scroll containers, and long text wraps",
    "Without a trip there is no Print button"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"PRINT-01:\"",
      "asserts": [
        "Print calls window.print",
        "with print media emulated no button, input, select, textarea or file field is visible",
        "all entries are visible although a search is active, and the \"Nothing found\" message is not",
        "an entry whose edit form is open is printed with its saved content; an open add form is not",
        "packed and unpacked items are told apart, as ☑ and ☐ text",
        "the balance, or the missing-rate message, is visible"
      ]
    }
  ]
}

Rules: DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: COST-05, PACK-01, SEARCH-01, COST-04 (2 hops), MOVE-02 (2 hops), TRIP-02 (2 hops), COST-03 (3 hops), ENTRY-01 (3 hops), TRIP-01 (3 hops), COST-02 (4 hops), FND-APP (4 hops), COST-01 (5 hops), DEC-STACK (5 hops), ENTRY-02 (5 hops)
Within: PRINT

# PHONE-01 [behavior]: The whole app works on a 360px touch screen

{
  "expectation": "On a 360 by 640 touch viewport one can create or import a trip and use every function by tapping.",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"PHONE-01:\"",
      "asserts": [
        "with hasTouch and isMobile, a full round (create, entry with cost, move across days by buttons, traveller, rate, packing, search, undo, export, import) works by tap",
        "document scrollWidth is at most 360 at every step, also with a 200-character unbroken title, name and item",
        "buttons, fields and checkbox rows are at least 40px high"
      ]
    }
  ]
}

Rules: DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: FILE-02, PRINT-01, COST-05 (2 hops), FILE-01 (2 hops), PACK-01 (2 hops), SEARCH-01 (2 hops), COST-04 (3 hops), MOVE-02 (3 hops), TRIP-02 (3 hops), COST-03 (4 hops), ENTRY-01 (4 hops), TRIP-01 (4 hops), COST-02 (5 hops), FND-APP (5 hops), COST-01 (6 hops), DEC-STACK (6 hops), ENTRY-02 (6 hops)
Within: PHONE

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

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
        "adding travellers, saving a cost by ticking and entering a rate work by tap at 360px with a 200-character traveller name, without horizontal scrolling and with controls and checkbox rows at least 40px high",
        "adding and ticking packing items, a template, export and import work by tap at 360px with a 200-character item and trip name, without horizontal scrolling and with controls at least 40px high"
      ]
    }
  ],
  "metadata": {
    "rationale": "The request says some people only have a phone on the way, while dragging is described for a mouse."
  }
}

## COST-05 [behavior]: Say when a rate is missing

{
  "expectation": "While a currency in use has no rate, the \"Balance\" region shows no amounts but the message \"Balance needs the exchange rate for USD\", naming all missing currencies separated by \", \"."
}

## PACK-01 [behavior]: Add items and tick them off

{
  "expectation": "In the region \"Packing list\", \"Item\" and \"Add item\" add a thing with a checkbox named by the item; the region shows the count as \"2 of 5 packed\".",
  "constraints": [
    "A blank item shows \"Item: enter a name.\"; \"<item>\" in the other message is the trimmed text as typed. An item is taken if it matches lower-cased, checked against the stored trip at the moment of saving"
  ]
}

## SEARCH-01 [behavior]: Search trip filters the entries

{
  "expectation": "While the field \"Search trip\" holds text, only entries whose title or note contains it, ignoring capitals, are shown, each still in its day region; if none does, the message Nothing found for \"<text>\" is shown.",
  "constraints": [
    "Leading and trailing spaces of the query are ignored; only spaces means no search",
    "Compare with toLowerCase on both sides",
    "Hide non-matching entries with a CSS class that applies to the screen only (@media screen), not by leaving them out of the DOM, so that printing shows everything",
    "An entry saved while a search is active that does not match is hidden like any other; an open form is never hidden",
    "<text> in the message is the field's value as typed, spaces at the ends included",
    "If the entry whose button should get the focus back (after Save or Cancel) is hidden by the search, the focus goes to its day's \"Add entry\""
  ]
}

## COST-04 [behavior]: Show the balance

{
  "expectation": "The region \"Balance\" lists every traveller with what they are owed or owe in euros, as `Ann: +12.50 EUR`, `Ben: -12.50 EUR` or `Cat: 0.00 EUR`.",
  "constraints": [
    "One list item per traveller in traveller order; with no travellers the region says \"No travellers yet\""
  ]
}

## MOVE-02 [behavior]: Move an entry up or down with buttons

{
  "expectation": "Each entry has \"Move <what> up\" and \"Move <what> down\", which move it one place; up from the top of a day makes it the last entry of the day before, down from the bottom makes it the first entry of the next day.",
  "constraints": [
    "At those two ends the button has aria-disabled=\"true\" (not the disabled attribute, which would drop the focus)",
    "After a move, focus the same button of the moved entry and keep it in view",
    "While a search is active both buttons of every entry are aria-disabled and do nothing: a place among hidden entries would be invisible",
    "The buttons show \"Up\" and \"Down\"; the full quoted text is their accessible name"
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

## COST-03 [behavior]: Enter exchange rates for the currencies in use

{
  "expectation": "The region \"Exchange rates\" has one field named like \"USD in EUR\" for each non-EUR currency that some entry's cost uses; what one types there is saved at once as that currency's rate.",
  "constraints": [
    "Text input with inputmode=\"decimal\"; while focused it shows what was typed, otherwise the stored rate with a point and no trailing zeros",
    "Each input event commits the parsed value (or no rate, if not valid or empty) with a group unique to this stay in the field: from focus until blur or Enter; the alert for invalid text appears on blur or Enter",
    "After blur an invalid text is not kept (the field shows the stored rate, so it is empty): this goes before POL-UI's keeping of typed text. The alert stays until a valid or empty text is typed or the currency has a rate again",
    "With no foreign currency in use the region has only its heading"
  ]
}

## ENTRY-01 [behavior]: Add an entry

{
  "expectation": "\"Add entry\" in a day opens a form in that day with \"What\", \"Time\" (time input, optional), \"Note\" (textarea, optional), \"Save\" and \"Cancel\"; Save appends the entry to the end of that day's list, showing what, time and note (line breaks kept).",
  "constraints": [
    "At most one entry form is open in the whole app; opening another one discards the first",
    "Focus moves to What when the form opens, and back to the button that opened it after Save or Cancel",
    "The list is an ul or ol with one li per entry"
  ]
}

## TRIP-01 [behavior]: Create a trip

{
  "expectation": "With no trip stored, the page shows the heading \"Tripboard\", a form with \"Trip name\", \"First day\" (date input), \"Number of days\" (number input, empty at first) and the button \"Create trip\", plus the \"Import trip\" file field once FILE-02 is built; submitting valid values stores a trip with that many empty days.",
  "constraints": [
    "Creating is a commit whose change returns the existing trip unchanged if one is already stored"
  ]
}

## COST-02 [behavior]: Give an entry a cost and show it

{
  "expectation": "The entry form also has \"Cost\", \"Currency\" (EUR, USD, GBP, CHF, JPY), \"Paid by\" and a group \"Shared by\" with one checkbox per traveller, named by the traveller; a saved cost is shown with its entry like \"45.00 USD, paid by Ann, shared by Ann, Ben\".",
  "constraints": [
    "Cost is a text input with inputmode=\"decimal\" accepting comma or point; empty means no cost and the other cost fields are then ignored",
    "With no travellers, say \"Add a traveller first\" when a cost is entered",
    "A traveller who appears while the form is open is ticked if the entry has no saved cost, otherwise unticked",
    "Shown amounts have two decimals and a point (JPY none), no thousands separators; sharers are listed in traveller order",
    "An amount is digits with at most one comma or point, with spaces around it ignored: no sign, exponent or thousands separators, at most 2 digits after the comma or point and none for JPY (so 1.230 EUR and 100.0 JPY are refused); the edit form shows the saved amount as it is shown with the entry",
    "If the chosen payer is gone while the form is open (Undo), Paid by shows the first traveller; travellers who are gone are not saved as sharers",
    "If another tab took away a traveller the form names before this tab saw it, Save stores nothing, keeps the form open with an alert, and a second Save applies to the travellers now shown"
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

## COST-01 [behavior]: Add travellers

{
  "expectation": "In the region \"Travellers\", \"Traveller name\" and the button \"Add traveller\" add a person to the list of travellers.",
  "constraints": [
    "A name is taken if it matches when lower-cased, checked again against the stored trip at the moment of saving"
  ]
}

## DEC-STACK [decision]: Static client-only React app that needs no server and no secure context

{
  "category": "stack",
  "statement": "Vite + React + TypeScript, built with a relative base ('./'). No server code, no network requests at runtime (no CDN fonts or scripts), no accounts, no client-side router with path URLs, no service worker. No API that exists only in secure contexts (crypto.randomUUID, navigator.locks and the like): ids come from Date.now/Math.random or crypto.getRandomValues. No UI, state or drag-and-drop library is required; adding one is allowed if every behavior still holds."
}

## ENTRY-02 [behavior]: Edit an entry

{
  "expectation": "\"Edit <what>\" replaces the entry with the same form, filled with its values; Save changes that entry in place, and Cancel leaves it as it was."
}

## FILE-02 [behavior]: Import a trip after asking

{
  "expectation": "Choosing a trip file in the file field \"Import trip\" asks with a confirm dialog before replacing the current trip and, if confirmed, shows the imported trip.",
  "constraints": [
    "Use window.confirm with: Replace \"<current name>\" with \"<new name>\"? This cannot be undone.",
    "The file is checked before asking; reset the field's value after every attempt",
    "Import uses replaceTrip, so the undo history is emptied: this settles 'Undo takes back every change' against 'importing can't be undone'",
    "An open entry form is closed and the search field is cleared",
    "If the imported trip cannot be saved (SAVE-04), an open form and the search text stay"
  ]
}

## FILE-01 [behavior]: Export the trip

{
  "expectation": "\"Export trip\" downloads the whole trip as a JSON file named after it, \"<trip name>.json\".",
  "constraints": [
    "In the file name replace each of / \\ : * ? \" < > | and control characters with \"-\", strip leading and trailing dots and spaces, cut to 100 characters; if nothing is left use trip.json; keep other characters such as umlauts",
    "Shown only when there is a trip",
    "\"100 characters\" are code points of the name without \".json\"; the steps apply in the order given, so a cut name may end in a space or dot"
  ]
}

# Groups these nodes are in

## PRINT [feature]: Printing

{
  "description": "The trip on paper."
}

## PHONE [feature]: Phone use

{
  "description": "The app on a small touch screen."
}

Named in the text above but not included: SAVE-04 (Storage problems are told, never silently ignored)

