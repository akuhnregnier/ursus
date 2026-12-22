You are a developer on the repository in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the `ursus context` output for this unit's nodes; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units of the same project may already be committed.

Rules:
- Implement what the spec says, with tests. Follow the repository's own conventions.
- Whenever the spec leaves you without something you need, contradicts itself or the code, write it down when it happens in `/work/handoff/worklog.md`: which node, what was missing or wrong, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), and what you did. Then make the most sensible choice and go on. Log it there too when a tool, its docs or the format gets in your way: what you tried, what happened, what you wanted instead, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Scaffold, adding, the list, summary and persistence):

# FND-APP [foundation]: Project scaffold, scripts and test harness

{
  "statement": "The repository is a Vite React-TypeScript app at its root (index.html, src/, package.json). package.json scripts: \"preview\" = \"vite preview\"; \"build\" = type-check then \"vite build\" into dist/ (a type error fails the build); \"test\" = \"vitest run\"; \"test:e2e\" = \"playwright test\". vite.config sets base: \"./\" so dist/ works from any path. Vitest only collects src/**/*.test.ts(x). Playwright tests live in e2e/*.spec.ts; playwright.config.ts has a webServer that runs \"npm run build && npm run preview -- --port 4173 --strictPort\" with reuseExistingServer: false, so tests always exercise a fresh dist/. The Chromium project sets launchOptions.executablePath to \"/opt/pw-browsers/chromium\" when that file exists (never run \"playwright install\"). Every Playwright test title starts with the id of the behavior it verifies followed by a colon, e.g. \"ADD-01: adds an entry\"; each test starts with empty localStorage (the default fresh context; do not clear storage in an init script that also runs on reload). .gitignore covers node_modules, dist and Playwright output. @axe-core/playwright is a dev dependency for accessibility checks.",
  "verification": [
    "npm ci && npm run build && test -f dist/index.html"
  ]
}

## Effective constraints (5)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [inherited]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.
- DEC-LAYOUT (Queue rules are pure functions outside the React components) [inherited]: src/domain/ holds pure TypeScript with no React, DOM or storage access (the WHATWG URL class is allowed): field validation, article identity, add, toggle read, remove, restore, display order, filtering and the summary text. src/storage.ts is the only module that touches localStorage. React components call these; they do not re-implement a queue rule.
- DOM-QUEUE (Queue model and display order) [inherited]: State is { nextSeq: number, entries: Entry[] } with Entry = { id: number, title: string, url: string, minutes: number, readSeq: number | null }. Adding creates an entry with id = nextSeq, readSeq = null and increments nextSeq; entries are kept sorted by id, so id is the order of adding. Marking as read sets readSeq = nextSeq and increments nextSeq; marking as unread sets readSeq = null. nextSeq never decreases and a number is never reused, also after a removal. Display order: unread entries (readSeq null) by id ascending, i.e. the order they were added (an entry marked unread again returns to its original place), then read entries by readSeq descending, i.e. most recently read first. url is new URL(typed link).href (fragment kept). No two entries in the queue are the same article.
- DEC-UI (Page structure, control types and exact accessible names) [inherited]: One page, top to bottom: h1 "Reading queue"; the add form (inputs with visible <label>s "Title", "Link", "Minutes"; submit button "Add to queue"; each field's error element directly next to it); the summary line; the filter (a group labelled "Show" with three buttons "All", "Unread", "Read", the current one aria-pressed="true", the others "false"); the undo area; the list (a <ul>, one <li> per shown entry). An entry holds: the title as <a href=url target="_blank" rel="noopener noreferrer">; the minutes as "<n> min" (always in minutes, e.g. "90 min"); a checkbox with accessible name exactly "Mark <title> as read" (checked when read; the name does not change); a button with accessible name exactly "Remove <title>" (visible text may be shorter, e.g. "Remove", with aria-label). When the queue has no entries show "Nothing in your queue yet"; when it has entries but the filter matches none show "Nothing here"; in both cases there is no <li>. Long titles and links wrap; no horizontal scrolling at 320px width. UI language is English.
- POL-A11Y (Keyboard operable, named controls, focus never lost) [inherited]: Everything works with the keyboard alone: only native focusable elements (a, button, input) as controls, in DOM order, no positive tabindex, and a clearly visible focus indicator (never "outline: none" without a replacement). Every control has an accessible name. After any action keyboard focus is on a meaningful element, never dropped to <body>; this includes entries that React re-orders or removes (a moved DOM node can lose focus, so restore it explicitly).

## Contained in (1)
- APP (Reading queue) [1 hop(s)]

## Depends on, transitive (1)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [1 hop(s)]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.


---

# DEC-STACK [decision]: React, TypeScript, Vite and npm; no other runtime dependencies

{
  "statement": "The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.",
  "category": "stack",
  "verification": [
    "npm run build exits 0 and leaves dist/index.html; package.json \"dependencies\" lists only react and react-dom"
  ],
  "metadata": {
    "rationale": "React, TypeScript, Vite, npm and no backend are the product owner's words; the dependency limit is the spec author's choice because the app is small enough to need nothing else."
  }
}

## Effective constraints (0)

## Contained in (0)

## Depends on, transitive (0)


---

# DEC-LAYOUT [decision]: Queue rules are pure functions outside the React components

{
  "statement": "src/domain/ holds pure TypeScript with no React, DOM or storage access (the WHATWG URL class is allowed): field validation, article identity, add, toggle read, remove, restore, display order, filtering and the summary text. src/storage.ts is the only module that touches localStorage. React components call these; they do not re-implement a queue rule.",
  "category": "architecture",
  "verification": [
    "npx vitest run src/domain (unit tests of the pure functions) && ! grep -rnE \"from .react|localStorage|document\\.|window\\.\" src/domain --include=*.ts --exclude=*.test.ts"
  ],
  "metadata": {
    "rationale": "Two agents build this one after the other in the same tree; a fixed seam keeps the second from duplicating rules inside components."
  }
}

## Effective constraints (0)

## Contained in (0)

## Depends on, transitive (0)


---

# DOM-QUEUE [domain]: Queue model and display order

{
  "statement": "State is { nextSeq: number, entries: Entry[] } with Entry = { id: number, title: string, url: string, minutes: number, readSeq: number | null }. Adding creates an entry with id = nextSeq, readSeq = null and increments nextSeq; entries are kept sorted by id, so id is the order of adding. Marking as read sets readSeq = nextSeq and increments nextSeq; marking as unread sets readSeq = null. nextSeq never decreases and a number is never reused, also after a removal. Display order: unread entries (readSeq null) by id ascending, i.e. the order they were added (an entry marked unread again returns to its original place), then read entries by readSeq descending, i.e. most recently read first. url is new URL(typed link).href (fragment kept). No two entries in the queue are the same article.",
  "verification": [
    "npx vitest run src/domain/queue.test.ts  # tests assert the display order, including re-reading (moves to the front of the read group), unreading (returns to the original place) and that ids are not reused after removing the newest entry"
  ]
}

## Effective constraints (0)

## Contained in (0)

## Depends on, transitive (0)


---

# DEC-IDENT [decision]: When two links are the same article

{
  "statement": "Two links are the same article when their keys are equal. Key: parse with new URL(), then protocol + \"//\" + username:password@ (only if present) + host + pathname with all trailing \"/\" removed + search. The #fragment is ignored. Everything else counts: http and https differ, as do \"www.\" and no \"www.\", the query string (including order and a trailing slash inside it) and the case of the path. What URL parsing itself normalises (scheme and host case, default port, surrounding spaces) does not count.",
  "category": "interface",
  "verification": [
    "npx vitest run src/domain/identity.test.ts  # same article: https://x.test/a vs https://x.test/a/ , #one vs #two, https://x.test vs https://x.test/ , https://x.test/a/?q=1 vs https://x.test/a?q=1 , HTTPS://X.test:443/a vs https://x.test/a; different: http vs https, ?q=1 vs ?q=2, ?q=a vs ?q=a/ , /A vs /a"
  ],
  "metadata": {
    "rationale": "The owner named trailing slash and fragment. Spec author decided the rest: only differences that the URL standard itself erases are additionally ignored, because guessing further (www, http/https, tracking parameters) could refuse a genuinely different article."
  }
}

## Effective constraints (0)

## Contained in (0)

## Depends on, transitive (0)


---

# DEC-FIELDS [decision]: Field rules and error messages of the add form

{
  "statement": "Title: trimmed; must not be empty; stored trimmed. Message \"Enter a title\". Link: trimmed; must parse with new URL() and have protocol http: or https:. Message \"Enter an http or https link\" (also for an empty field). Minutes: trimmed; must match /^[0-9]+$/, be a safe integer and be at least 1 (\"05\" is 5; \"\", \"0\", \"-1\", \"+3\", \"1.5\", \"1e2\" are rejected). Message \"Enter a whole number from 1\". No upper limits of our own, no prefilled values. A duplicate article shows \"Already in your queue\" at the Link field. The form has noValidate, so the browser's own validation bubbles never replace these messages; Minutes is an input type=\"text\" with inputMode=\"numeric\" (a number input hides what was typed), Link has inputMode=\"url\".",
  "category": "interface",
  "verification": [
    "npx vitest run src/domain/fields.test.ts  # each accepted and rejected example above"
  ],
  "metadata": {
    "rationale": "The owner gave the rules (title required, http/https link, whole minutes from 1, the duplicate message); the other message texts and the edge cases are the spec author's decisions so that implementation and tests agree."
  }
}

## Effective constraints (0)

## Contained in (0)

## Depends on, transitive (0)


---

# DEC-STORE [decision]: Saved data format and what counts as damaged

{
  "statement": "One localStorage key \"reading-queue\" holds JSON { \"version\": 1, \"nextSeq\": number, \"entries\": [...] } with entries as in DOM-QUEUE. It is written on every change to the queue (not merely on load, so damaged data stays in place until the user changes something). No key: empty queue with nextSeq 1. The data is damaged, and the whole queue starts empty (no partial salvage), when any of these fails: valid JSON object; version is 1; nextSeq is a positive safe integer; entries is an array; every entry has id (positive safe integer, unique, below nextSeq), title (non-empty after trim), url (string that new URL() parses with protocol http: or https:), minutes (safe integer at least 1), readSeq (null, or positive safe integer below nextSeq, unique among read entries); no two entries are the same article. Entries are sorted by id after loading. Open tabs of the app are not synchronised with each other: the last one to change wins.",
  "category": "interface",
  "verification": [
    "npx vitest run src/storage.test.ts  # load/save tests cover a round trip and each damage case"
  ],
  "metadata": {
    "rationale": "The owner asked for data that survives a reload and an empty queue when it is damaged. Spec author decided: all-or-nothing validation (simple and predictable; a stored non-http url must never become a link) and no cross-tab sync (not requested)."
  }
}

## Effective constraints (0)

## Contained in (0)

## Depends on, transitive (0)


---

# ADD-01 [behavior]: Adding a valid article

{
  "expectation": "When the form is submitted (button \"Add to queue\" or Enter in any field) with valid fields and an article not yet queued, one unread entry is added at the end of the unread entries, all three fields are emptied, all errors are cleared and focus is in the Title field. The filter does not change (under \"Read\" the new entry is simply not shown).",
  "verification": "npx playwright test -g 'ADD-01:'  # the tests titled 'ADD-01: ...' must assert: adding with Enter and with the button appends the entry after earlier unread ones; all fields are empty and Title is focused"
}

## Effective constraints (7)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [inherited]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.
- DEC-LAYOUT (Queue rules are pure functions outside the React components) [inherited]: src/domain/ holds pure TypeScript with no React, DOM or storage access (the WHATWG URL class is allowed): field validation, article identity, add, toggle read, remove, restore, display order, filtering and the summary text. src/storage.ts is the only module that touches localStorage. React components call these; they do not re-implement a queue rule.
- DOM-QUEUE (Queue model and display order) [inherited]: State is { nextSeq: number, entries: Entry[] } with Entry = { id: number, title: string, url: string, minutes: number, readSeq: number | null }. Adding creates an entry with id = nextSeq, readSeq = null and increments nextSeq; entries are kept sorted by id, so id is the order of adding. Marking as read sets readSeq = nextSeq and increments nextSeq; marking as unread sets readSeq = null. nextSeq never decreases and a number is never reused, also after a removal. Display order: unread entries (readSeq null) by id ascending, i.e. the order they were added (an entry marked unread again returns to its original place), then read entries by readSeq descending, i.e. most recently read first. url is new URL(typed link).href (fragment kept). No two entries in the queue are the same article.
- DEC-IDENT (When two links are the same article) [direct]: Two links are the same article when their keys are equal. Key: parse with new URL(), then protocol + "//" + username:password@ (only if present) + host + pathname with all trailing "/" removed + search. The #fragment is ignored. Everything else counts: http and https differ, as do "www." and no "www.", the query string (including order and a trailing slash inside it) and the case of the path. What URL parsing itself normalises (scheme and host case, default port, surrounding spaces) does not count.
- DEC-FIELDS (Field rules and error messages of the add form) [direct]: Title: trimmed; must not be empty; stored trimmed. Message "Enter a title". Link: trimmed; must parse with new URL() and have protocol http: or https:. Message "Enter an http or https link" (also for an empty field). Minutes: trimmed; must match /^[0-9]+$/, be a safe integer and be at least 1 ("05" is 5; "", "0", "-1", "+3", "1.5", "1e2" are rejected). Message "Enter a whole number from 1". No upper limits of our own, no prefilled values. A duplicate article shows "Already in your queue" at the Link field. The form has noValidate, so the browser's own validation bubbles never replace these messages; Minutes is an input type="text" with inputMode="numeric" (a number input hides what was typed), Link has inputMode="url".
- DEC-UI (Page structure, control types and exact accessible names) [inherited]: One page, top to bottom: h1 "Reading queue"; the add form (inputs with visible <label>s "Title", "Link", "Minutes"; submit button "Add to queue"; each field's error element directly next to it); the summary line; the filter (a group labelled "Show" with three buttons "All", "Unread", "Read", the current one aria-pressed="true", the others "false"); the undo area; the list (a <ul>, one <li> per shown entry). An entry holds: the title as <a href=url target="_blank" rel="noopener noreferrer">; the minutes as "<n> min" (always in minutes, e.g. "90 min"); a checkbox with accessible name exactly "Mark <title> as read" (checked when read; the name does not change); a button with accessible name exactly "Remove <title>" (visible text may be shorter, e.g. "Remove", with aria-label). When the queue has no entries show "Nothing in your queue yet"; when it has entries but the filter matches none show "Nothing here"; in both cases there is no <li>. Long titles and links wrap; no horizontal scrolling at 320px width. UI language is English.
- POL-A11Y (Keyboard operable, named controls, focus never lost) [inherited]: Everything works with the keyboard alone: only native focusable elements (a, button, input) as controls, in DOM order, no positive tabindex, and a clearly visible focus indicator (never "outline: none" without a replacement). Every control has an accessible name. After any action keyboard focus is on a meaningful element, never dropped to <body>; this includes entries that React re-orders or removes (a moved DOM node can lose focus, so restore it explicitly).

## Contained in (2)
- ADD (Adding articles) [1 hop(s)]
- APP (Reading queue) [2 hop(s)]

## Depends on, transitive (2)
- FND-APP (Project scaffold, scripts and test harness) [1 hop(s)]: The repository is a Vite React-TypeScript app at its root (index.html, src/, package.json). package.json scripts: "preview" = "vite preview"; "build" = type-check then "vite build" into dist/ (a type error fails the build); "test" = "vitest run"; "test:e2e" = "playwright test". vite.config sets base: "./" so dist/ works from any path. Vitest only collects src/**/*.test.ts(x). Playwright tests live in e2e/*.spec.ts; playwright.config.ts has a webServer that runs "npm run build && npm run preview -- --port 4173 --strictPort" with reuseExistingServer: false, so tests always exercise a fresh dist/. The Chromium project sets launchOptions.executablePath to "/opt/pw-browsers/chromium" when that file exists (never run "playwright install"). Every Playwright test title starts with the id of the behavior it verifies followed by a colon, e.g. "ADD-01: adds an entry"; each test starts with empty localStorage (the default fresh context; do not clear storage in an init script that also runs on reload). .gitignore covers node_modules, dist and Playwright output. @axe-core/playwright is a dev dependency for accessibility checks.
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [2 hop(s)]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.


---

# ADD-02 [behavior]: Invalid fields are reported next to the field and nothing is added

{
  "expectation": "When the form is submitted with one or more invalid fields, every invalid field shows its message next to it at once, nothing is added, typed values stay, and focus moves to the first invalid field in the order Title, Link, Minutes. Each field has its own always-rendered element with role=\"alert\" (empty while valid) that receives the message; an invalid input has aria-invalid=\"true\" and aria-describedby pointing at that element. Messages stay until the next submit, which re-evaluates all fields.",
  "verification": "npx playwright test -g 'ADD-02:'  # the tests titled 'ADD-02: ...' must assert: submitting an empty form shows all three messages, each referenced by its own input's aria-describedby and in a role=alert element, with aria-invalid and Title focused; a ftp: link and minutes \"0\" and \"1.5\" are rejected; list and summary are unchanged; a corrected resubmit clears the messages and adds"
}

## Effective constraints (6)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [inherited]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.
- DEC-LAYOUT (Queue rules are pure functions outside the React components) [inherited]: src/domain/ holds pure TypeScript with no React, DOM or storage access (the WHATWG URL class is allowed): field validation, article identity, add, toggle read, remove, restore, display order, filtering and the summary text. src/storage.ts is the only module that touches localStorage. React components call these; they do not re-implement a queue rule.
- DOM-QUEUE (Queue model and display order) [inherited]: State is { nextSeq: number, entries: Entry[] } with Entry = { id: number, title: string, url: string, minutes: number, readSeq: number | null }. Adding creates an entry with id = nextSeq, readSeq = null and increments nextSeq; entries are kept sorted by id, so id is the order of adding. Marking as read sets readSeq = nextSeq and increments nextSeq; marking as unread sets readSeq = null. nextSeq never decreases and a number is never reused, also after a removal. Display order: unread entries (readSeq null) by id ascending, i.e. the order they were added (an entry marked unread again returns to its original place), then read entries by readSeq descending, i.e. most recently read first. url is new URL(typed link).href (fragment kept). No two entries in the queue are the same article.
- DEC-FIELDS (Field rules and error messages of the add form) [direct]: Title: trimmed; must not be empty; stored trimmed. Message "Enter a title". Link: trimmed; must parse with new URL() and have protocol http: or https:. Message "Enter an http or https link" (also for an empty field). Minutes: trimmed; must match /^[0-9]+$/, be a safe integer and be at least 1 ("05" is 5; "", "0", "-1", "+3", "1.5", "1e2" are rejected). Message "Enter a whole number from 1". No upper limits of our own, no prefilled values. A duplicate article shows "Already in your queue" at the Link field. The form has noValidate, so the browser's own validation bubbles never replace these messages; Minutes is an input type="text" with inputMode="numeric" (a number input hides what was typed), Link has inputMode="url".
- DEC-UI (Page structure, control types and exact accessible names) [inherited]: One page, top to bottom: h1 "Reading queue"; the add form (inputs with visible <label>s "Title", "Link", "Minutes"; submit button "Add to queue"; each field's error element directly next to it); the summary line; the filter (a group labelled "Show" with three buttons "All", "Unread", "Read", the current one aria-pressed="true", the others "false"); the undo area; the list (a <ul>, one <li> per shown entry). An entry holds: the title as <a href=url target="_blank" rel="noopener noreferrer">; the minutes as "<n> min" (always in minutes, e.g. "90 min"); a checkbox with accessible name exactly "Mark <title> as read" (checked when read; the name does not change); a button with accessible name exactly "Remove <title>" (visible text may be shorter, e.g. "Remove", with aria-label). When the queue has no entries show "Nothing in your queue yet"; when it has entries but the filter matches none show "Nothing here"; in both cases there is no <li>. Long titles and links wrap; no horizontal scrolling at 320px width. UI language is English.
- POL-A11Y (Keyboard operable, named controls, focus never lost) [inherited]: Everything works with the keyboard alone: only native focusable elements (a, button, input) as controls, in DOM order, no positive tabindex, and a clearly visible focus indicator (never "outline: none" without a replacement). Every control has an accessible name. After any action keyboard focus is on a meaningful element, never dropped to <body>; this includes entries that React re-orders or removes (a moved DOM node can lose focus, so restore it explicitly).

## Contained in (2)
- ADD (Adding articles) [1 hop(s)]
- APP (Reading queue) [2 hop(s)]

## Depends on, transitive (2)
- FND-APP (Project scaffold, scripts and test harness) [1 hop(s)]: The repository is a Vite React-TypeScript app at its root (index.html, src/, package.json). package.json scripts: "preview" = "vite preview"; "build" = type-check then "vite build" into dist/ (a type error fails the build); "test" = "vitest run"; "test:e2e" = "playwright test". vite.config sets base: "./" so dist/ works from any path. Vitest only collects src/**/*.test.ts(x). Playwright tests live in e2e/*.spec.ts; playwright.config.ts has a webServer that runs "npm run build && npm run preview -- --port 4173 --strictPort" with reuseExistingServer: false, so tests always exercise a fresh dist/. The Chromium project sets launchOptions.executablePath to "/opt/pw-browsers/chromium" when that file exists (never run "playwright install"). Every Playwright test title starts with the id of the behavior it verifies followed by a colon, e.g. "ADD-01: adds an entry"; each test starts with empty localStorage (the default fresh context; do not clear storage in an init script that also runs on reload). .gitignore covers node_modules, dist and Playwright output. @axe-core/playwright is a dev dependency for accessibility checks.
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [2 hop(s)]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.


---

# ADD-03 [behavior]: An article already queued is refused

{
  "expectation": "When the form is submitted with a link that is the same article as an entry in the queue (read or unread, shown by the current filter or not), \"Already in your queue\" is shown at the Link field like any other field error and nothing is added. The check runs whenever the link itself is valid, together with the other field checks. A removed entry is not in the queue, so its article can be added again.",
  "verification": "npx playwright test -g 'ADD-03:'  # the tests titled 'ADD-03: ...' must assert: adding the same link with a trailing slash and with a different #fragment is refused with \"Already in your queue\" at the Link field; values stay and nothing is added"
}

## Effective constraints (7)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [inherited]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.
- DEC-LAYOUT (Queue rules are pure functions outside the React components) [inherited]: src/domain/ holds pure TypeScript with no React, DOM or storage access (the WHATWG URL class is allowed): field validation, article identity, add, toggle read, remove, restore, display order, filtering and the summary text. src/storage.ts is the only module that touches localStorage. React components call these; they do not re-implement a queue rule.
- DOM-QUEUE (Queue model and display order) [inherited]: State is { nextSeq: number, entries: Entry[] } with Entry = { id: number, title: string, url: string, minutes: number, readSeq: number | null }. Adding creates an entry with id = nextSeq, readSeq = null and increments nextSeq; entries are kept sorted by id, so id is the order of adding. Marking as read sets readSeq = nextSeq and increments nextSeq; marking as unread sets readSeq = null. nextSeq never decreases and a number is never reused, also after a removal. Display order: unread entries (readSeq null) by id ascending, i.e. the order they were added (an entry marked unread again returns to its original place), then read entries by readSeq descending, i.e. most recently read first. url is new URL(typed link).href (fragment kept). No two entries in the queue are the same article.
- DEC-IDENT (When two links are the same article) [direct]: Two links are the same article when their keys are equal. Key: parse with new URL(), then protocol + "//" + username:password@ (only if present) + host + pathname with all trailing "/" removed + search. The #fragment is ignored. Everything else counts: http and https differ, as do "www." and no "www.", the query string (including order and a trailing slash inside it) and the case of the path. What URL parsing itself normalises (scheme and host case, default port, surrounding spaces) does not count.
- DEC-FIELDS (Field rules and error messages of the add form) [direct]: Title: trimmed; must not be empty; stored trimmed. Message "Enter a title". Link: trimmed; must parse with new URL() and have protocol http: or https:. Message "Enter an http or https link" (also for an empty field). Minutes: trimmed; must match /^[0-9]+$/, be a safe integer and be at least 1 ("05" is 5; "", "0", "-1", "+3", "1.5", "1e2" are rejected). Message "Enter a whole number from 1". No upper limits of our own, no prefilled values. A duplicate article shows "Already in your queue" at the Link field. The form has noValidate, so the browser's own validation bubbles never replace these messages; Minutes is an input type="text" with inputMode="numeric" (a number input hides what was typed), Link has inputMode="url".
- DEC-UI (Page structure, control types and exact accessible names) [inherited]: One page, top to bottom: h1 "Reading queue"; the add form (inputs with visible <label>s "Title", "Link", "Minutes"; submit button "Add to queue"; each field's error element directly next to it); the summary line; the filter (a group labelled "Show" with three buttons "All", "Unread", "Read", the current one aria-pressed="true", the others "false"); the undo area; the list (a <ul>, one <li> per shown entry). An entry holds: the title as <a href=url target="_blank" rel="noopener noreferrer">; the minutes as "<n> min" (always in minutes, e.g. "90 min"); a checkbox with accessible name exactly "Mark <title> as read" (checked when read; the name does not change); a button with accessible name exactly "Remove <title>" (visible text may be shorter, e.g. "Remove", with aria-label). When the queue has no entries show "Nothing in your queue yet"; when it has entries but the filter matches none show "Nothing here"; in both cases there is no <li>. Long titles and links wrap; no horizontal scrolling at 320px width. UI language is English.
- POL-A11Y (Keyboard operable, named controls, focus never lost) [inherited]: Everything works with the keyboard alone: only native focusable elements (a, button, input) as controls, in DOM order, no positive tabindex, and a clearly visible focus indicator (never "outline: none" without a replacement). Every control has an accessible name. After any action keyboard focus is on a meaningful element, never dropped to <body>; this includes entries that React re-orders or removes (a moved DOM node can lose focus, so restore it explicitly).

## Contained in (2)
- ADD (Adding articles) [1 hop(s)]
- APP (Reading queue) [2 hop(s)]

## Depends on, transitive (3)
- ADD-02 (Invalid fields are reported next to the field and nothing is added) [1 hop(s)]: When the form is submitted with one or more invalid fields, every invalid field shows its message next to it at once, nothing is added, typed values stay, and focus moves to the first invalid field in the order Title, Link, Minutes. Each field has its own always-rendered element with role="alert" (empty while valid) that receives the message; an invalid input has aria-invalid="true" and aria-describedby pointing at that element. Messages stay until the next submit, which re-evaluates all fields.
- FND-APP (Project scaffold, scripts and test harness) [2 hop(s)]: The repository is a Vite React-TypeScript app at its root (index.html, src/, package.json). package.json scripts: "preview" = "vite preview"; "build" = type-check then "vite build" into dist/ (a type error fails the build); "test" = "vitest run"; "test:e2e" = "playwright test". vite.config sets base: "./" so dist/ works from any path. Vitest only collects src/**/*.test.ts(x). Playwright tests live in e2e/*.spec.ts; playwright.config.ts has a webServer that runs "npm run build && npm run preview -- --port 4173 --strictPort" with reuseExistingServer: false, so tests always exercise a fresh dist/. The Chromium project sets launchOptions.executablePath to "/opt/pw-browsers/chromium" when that file exists (never run "playwright install"). Every Playwright test title starts with the id of the behavior it verifies followed by a colon, e.g. "ADD-01: adds an entry"; each test starts with empty localStorage (the default fresh context; do not clear storage in an init script that also runs on reload). .gitignore covers node_modules, dist and Playwright output. @axe-core/playwright is a dev dependency for accessibility checks.
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [3 hop(s)]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.


---

# QUEUE-01 [behavior]: The queue lists each entry with link, minutes, checkbox and remove button

{
  "expectation": "When the page shows a queue with entries, each shown entry has its title as a link opening in a new tab, its minutes, the \"Mark <title> as read\" checkbox and the \"Remove <title>\" button, in the queue's display order. What the checkbox and the button do is specified by QUEUE-02 and REMOVE-01; without those, only the controls themselves are built.",
  "verification": "npx playwright test -g 'QUEUE-01:'  # the tests titled 'QUEUE-01: ...' must assert: after adding two entries: order of <li>s, link href and target=_blank and rel containing noopener, \"<n> min\", exact names of checkbox and button; \"Nothing in your queue yet\" on an empty queue"
}

## Effective constraints (5)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [inherited]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.
- DEC-LAYOUT (Queue rules are pure functions outside the React components) [inherited]: src/domain/ holds pure TypeScript with no React, DOM or storage access (the WHATWG URL class is allowed): field validation, article identity, add, toggle read, remove, restore, display order, filtering and the summary text. src/storage.ts is the only module that touches localStorage. React components call these; they do not re-implement a queue rule.
- DOM-QUEUE (Queue model and display order) [inherited]: State is { nextSeq: number, entries: Entry[] } with Entry = { id: number, title: string, url: string, minutes: number, readSeq: number | null }. Adding creates an entry with id = nextSeq, readSeq = null and increments nextSeq; entries are kept sorted by id, so id is the order of adding. Marking as read sets readSeq = nextSeq and increments nextSeq; marking as unread sets readSeq = null. nextSeq never decreases and a number is never reused, also after a removal. Display order: unread entries (readSeq null) by id ascending, i.e. the order they were added (an entry marked unread again returns to its original place), then read entries by readSeq descending, i.e. most recently read first. url is new URL(typed link).href (fragment kept). No two entries in the queue are the same article.
- DEC-UI (Page structure, control types and exact accessible names) [inherited]: One page, top to bottom: h1 "Reading queue"; the add form (inputs with visible <label>s "Title", "Link", "Minutes"; submit button "Add to queue"; each field's error element directly next to it); the summary line; the filter (a group labelled "Show" with three buttons "All", "Unread", "Read", the current one aria-pressed="true", the others "false"); the undo area; the list (a <ul>, one <li> per shown entry). An entry holds: the title as <a href=url target="_blank" rel="noopener noreferrer">; the minutes as "<n> min" (always in minutes, e.g. "90 min"); a checkbox with accessible name exactly "Mark <title> as read" (checked when read; the name does not change); a button with accessible name exactly "Remove <title>" (visible text may be shorter, e.g. "Remove", with aria-label). When the queue has no entries show "Nothing in your queue yet"; when it has entries but the filter matches none show "Nothing here"; in both cases there is no <li>. Long titles and links wrap; no horizontal scrolling at 320px width. UI language is English.
- POL-A11Y (Keyboard operable, named controls, focus never lost) [inherited]: Everything works with the keyboard alone: only native focusable elements (a, button, input) as controls, in DOM order, no positive tabindex, and a clearly visible focus indicator (never "outline: none" without a replacement). Every control has an accessible name. After any action keyboard focus is on a meaningful element, never dropped to <body>; this includes entries that React re-orders or removes (a moved DOM node can lose focus, so restore it explicitly).

## Contained in (2)
- QUEUE (The queue) [1 hop(s)]
- APP (Reading queue) [2 hop(s)]

## Depends on, transitive (3)
- ADD-01 (Adding a valid article) [1 hop(s)]: When the form is submitted (button "Add to queue" or Enter in any field) with valid fields and an article not yet queued, one unread entry is added at the end of the unread entries, all three fields are emptied, all errors are cleared and focus is in the Title field. The filter does not change (under "Read" the new entry is simply not shown).
- FND-APP (Project scaffold, scripts and test harness) [2 hop(s)]: The repository is a Vite React-TypeScript app at its root (index.html, src/, package.json). package.json scripts: "preview" = "vite preview"; "build" = type-check then "vite build" into dist/ (a type error fails the build); "test" = "vitest run"; "test:e2e" = "playwright test". vite.config sets base: "./" so dist/ works from any path. Vitest only collects src/**/*.test.ts(x). Playwright tests live in e2e/*.spec.ts; playwright.config.ts has a webServer that runs "npm run build && npm run preview -- --port 4173 --strictPort" with reuseExistingServer: false, so tests always exercise a fresh dist/. The Chromium project sets launchOptions.executablePath to "/opt/pw-browsers/chromium" when that file exists (never run "playwright install"). Every Playwright test title starts with the id of the behavior it verifies followed by a colon, e.g. "ADD-01: adds an entry"; each test starts with empty localStorage (the default fresh context; do not clear storage in an init script that also runs on reload). .gitignore covers node_modules, dist and Playwright output. @axe-core/playwright is a dev dependency for accessibility checks.
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [3 hop(s)]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.


---

# QUEUE-03 [behavior]: The queue survives a reload

{
  "expectation": "When the page is reloaded after entries were added, marked read or unread, or removed, the same entries are shown with the same read state and the same order.",
  "verification": "npx playwright test -g 'QUEUE-03:'  # the tests titled 'QUEUE-03: ...' must assert: add three, reload: same entries, order, links, minutes and summary; then add one more and reload again: all four in order"
}

## Effective constraints (6)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [inherited]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.
- DEC-LAYOUT (Queue rules are pure functions outside the React components) [inherited]: src/domain/ holds pure TypeScript with no React, DOM or storage access (the WHATWG URL class is allowed): field validation, article identity, add, toggle read, remove, restore, display order, filtering and the summary text. src/storage.ts is the only module that touches localStorage. React components call these; they do not re-implement a queue rule.
- DOM-QUEUE (Queue model and display order) [inherited]: State is { nextSeq: number, entries: Entry[] } with Entry = { id: number, title: string, url: string, minutes: number, readSeq: number | null }. Adding creates an entry with id = nextSeq, readSeq = null and increments nextSeq; entries are kept sorted by id, so id is the order of adding. Marking as read sets readSeq = nextSeq and increments nextSeq; marking as unread sets readSeq = null. nextSeq never decreases and a number is never reused, also after a removal. Display order: unread entries (readSeq null) by id ascending, i.e. the order they were added (an entry marked unread again returns to its original place), then read entries by readSeq descending, i.e. most recently read first. url is new URL(typed link).href (fragment kept). No two entries in the queue are the same article.
- DEC-UI (Page structure, control types and exact accessible names) [inherited]: One page, top to bottom: h1 "Reading queue"; the add form (inputs with visible <label>s "Title", "Link", "Minutes"; submit button "Add to queue"; each field's error element directly next to it); the summary line; the filter (a group labelled "Show" with three buttons "All", "Unread", "Read", the current one aria-pressed="true", the others "false"); the undo area; the list (a <ul>, one <li> per shown entry). An entry holds: the title as <a href=url target="_blank" rel="noopener noreferrer">; the minutes as "<n> min" (always in minutes, e.g. "90 min"); a checkbox with accessible name exactly "Mark <title> as read" (checked when read; the name does not change); a button with accessible name exactly "Remove <title>" (visible text may be shorter, e.g. "Remove", with aria-label). When the queue has no entries show "Nothing in your queue yet"; when it has entries but the filter matches none show "Nothing here"; in both cases there is no <li>. Long titles and links wrap; no horizontal scrolling at 320px width. UI language is English.
- POL-A11Y (Keyboard operable, named controls, focus never lost) [inherited]: Everything works with the keyboard alone: only native focusable elements (a, button, input) as controls, in DOM order, no positive tabindex, and a clearly visible focus indicator (never "outline: none" without a replacement). Every control has an accessible name. After any action keyboard focus is on a meaningful element, never dropped to <body>; this includes entries that React re-orders or removes (a moved DOM node can lose focus, so restore it explicitly).
- DEC-STORE (Saved data format and what counts as damaged) [direct]: One localStorage key "reading-queue" holds JSON { "version": 1, "nextSeq": number, "entries": [...] } with entries as in DOM-QUEUE. It is written on every change to the queue (not merely on load, so damaged data stays in place until the user changes something). No key: empty queue with nextSeq 1. The data is damaged, and the whole queue starts empty (no partial salvage), when any of these fails: valid JSON object; version is 1; nextSeq is a positive safe integer; entries is an array; every entry has id (positive safe integer, unique, below nextSeq), title (non-empty after trim), url (string that new URL() parses with protocol http: or https:), minutes (safe integer at least 1), readSeq (null, or positive safe integer below nextSeq, unique among read entries); no two entries are the same article. Entries are sorted by id after loading. Open tabs of the app are not synchronised with each other: the last one to change wins.

## Contained in (2)
- QUEUE (The queue) [1 hop(s)]
- APP (Reading queue) [2 hop(s)]

## Depends on, transitive (6)
- QUEUE-02 (Marking an entry read or unread) [1 hop(s)]: When an entry's checkbox is toggled, its read state changes, it moves to its place in the display order, the summary updates and the change is saved. Focus stays on that entry's checkbox. If the entry leaves the view because of the filter, focus moves to the checkbox of the entry now at the same position in the shown list, else of the last shown entry, else to the pressed filter button.
- QUEUE-06 (Choosing All, Unread or Read) [2 hop(s)]: When a filter button is pressed, only matching entries are shown (in display order), that button becomes aria-pressed="true" and keeps focus, and the address gets ?show=unread or ?show=read, or no "show" parameter for All, as a new history entry without reloading the page. Pressing the already current filter adds no history entry.
- QUEUE-01 (The queue lists each entry with link, minutes, checkbox and remove button) [3 hop(s)]: When the page shows a queue with entries, each shown entry has its title as a link opening in a new tab, its minutes, the "Mark <title> as read" checkbox and the "Remove <title>" button, in the queue's display order. What the checkbox and the button do is specified by QUEUE-02 and REMOVE-01; without those, only the controls themselves are built.
- ADD-01 (Adding a valid article) [4 hop(s)]: When the form is submitted (button "Add to queue" or Enter in any field) with valid fields and an article not yet queued, one unread entry is added at the end of the unread entries, all three fields are emptied, all errors are cleared and focus is in the Title field. The filter does not change (under "Read" the new entry is simply not shown).
- FND-APP (Project scaffold, scripts and test harness) [5 hop(s)]: The repository is a Vite React-TypeScript app at its root (index.html, src/, package.json). package.json scripts: "preview" = "vite preview"; "build" = type-check then "vite build" into dist/ (a type error fails the build); "test" = "vitest run"; "test:e2e" = "playwright test". vite.config sets base: "./" so dist/ works from any path. Vitest only collects src/**/*.test.ts(x). Playwright tests live in e2e/*.spec.ts; playwright.config.ts has a webServer that runs "npm run build && npm run preview -- --port 4173 --strictPort" with reuseExistingServer: false, so tests always exercise a fresh dist/. The Chromium project sets launchOptions.executablePath to "/opt/pw-browsers/chromium" when that file exists (never run "playwright install"). Every Playwright test title starts with the id of the behavior it verifies followed by a colon, e.g. "ADD-01: adds an entry"; each test starts with empty localStorage (the default fresh context; do not clear storage in an init script that also runs on reload). .gitignore covers node_modules, dist and Playwright output. @axe-core/playwright is a dev dependency for accessibility checks.
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [6 hop(s)]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.


---

# QUEUE-04 [behavior]: Damaged saved data gives an empty queue, not a broken page

{
  "expectation": "When the page loads and the saved data is damaged (as defined by DEC-STORE), the app renders normally with an empty queue and adding works and is kept across a reload. When localStorage cannot be read or written (access throws, quota exceeded), the app still works for the current page view without an error page.",
  "verification": "npx playwright test -g 'QUEUE-04:'  # the tests titled 'QUEUE-04: ...' must assert: for each of: \"not json\", \"null\", \"[]\", \"{}\", a wrong version, entries not an array, one entry with a javascript: url, minutes 0, a duplicate id, two entries of the same article -- the page shows \"Nothing in your queue yet\", has no uncaught errors, and an added entry survives reload; and with Storage.prototype.setItem and getItem made to throw, adding still shows the entry"
}

## Effective constraints (7)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [inherited]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.
- DEC-LAYOUT (Queue rules are pure functions outside the React components) [inherited]: src/domain/ holds pure TypeScript with no React, DOM or storage access (the WHATWG URL class is allowed): field validation, article identity, add, toggle read, remove, restore, display order, filtering and the summary text. src/storage.ts is the only module that touches localStorage. React components call these; they do not re-implement a queue rule.
- DOM-QUEUE (Queue model and display order) [inherited]: State is { nextSeq: number, entries: Entry[] } with Entry = { id: number, title: string, url: string, minutes: number, readSeq: number | null }. Adding creates an entry with id = nextSeq, readSeq = null and increments nextSeq; entries are kept sorted by id, so id is the order of adding. Marking as read sets readSeq = nextSeq and increments nextSeq; marking as unread sets readSeq = null. nextSeq never decreases and a number is never reused, also after a removal. Display order: unread entries (readSeq null) by id ascending, i.e. the order they were added (an entry marked unread again returns to its original place), then read entries by readSeq descending, i.e. most recently read first. url is new URL(typed link).href (fragment kept). No two entries in the queue are the same article.
- DEC-IDENT (When two links are the same article) [direct]: Two links are the same article when their keys are equal. Key: parse with new URL(), then protocol + "//" + username:password@ (only if present) + host + pathname with all trailing "/" removed + search. The #fragment is ignored. Everything else counts: http and https differ, as do "www." and no "www.", the query string (including order and a trailing slash inside it) and the case of the path. What URL parsing itself normalises (scheme and host case, default port, surrounding spaces) does not count.
- DEC-UI (Page structure, control types and exact accessible names) [inherited]: One page, top to bottom: h1 "Reading queue"; the add form (inputs with visible <label>s "Title", "Link", "Minutes"; submit button "Add to queue"; each field's error element directly next to it); the summary line; the filter (a group labelled "Show" with three buttons "All", "Unread", "Read", the current one aria-pressed="true", the others "false"); the undo area; the list (a <ul>, one <li> per shown entry). An entry holds: the title as <a href=url target="_blank" rel="noopener noreferrer">; the minutes as "<n> min" (always in minutes, e.g. "90 min"); a checkbox with accessible name exactly "Mark <title> as read" (checked when read; the name does not change); a button with accessible name exactly "Remove <title>" (visible text may be shorter, e.g. "Remove", with aria-label). When the queue has no entries show "Nothing in your queue yet"; when it has entries but the filter matches none show "Nothing here"; in both cases there is no <li>. Long titles and links wrap; no horizontal scrolling at 320px width. UI language is English.
- POL-A11Y (Keyboard operable, named controls, focus never lost) [inherited]: Everything works with the keyboard alone: only native focusable elements (a, button, input) as controls, in DOM order, no positive tabindex, and a clearly visible focus indicator (never "outline: none" without a replacement). Every control has an accessible name. After any action keyboard focus is on a meaningful element, never dropped to <body>; this includes entries that React re-orders or removes (a moved DOM node can lose focus, so restore it explicitly).
- DEC-STORE (Saved data format and what counts as damaged) [direct]: One localStorage key "reading-queue" holds JSON { "version": 1, "nextSeq": number, "entries": [...] } with entries as in DOM-QUEUE. It is written on every change to the queue (not merely on load, so damaged data stays in place until the user changes something). No key: empty queue with nextSeq 1. The data is damaged, and the whole queue starts empty (no partial salvage), when any of these fails: valid JSON object; version is 1; nextSeq is a positive safe integer; entries is an array; every entry has id (positive safe integer, unique, below nextSeq), title (non-empty after trim), url (string that new URL() parses with protocol http: or https:), minutes (safe integer at least 1), readSeq (null, or positive safe integer below nextSeq, unique among read entries); no two entries are the same article. Entries are sorted by id after loading. Open tabs of the app are not synchronised with each other: the last one to change wins.

## Contained in (2)
- QUEUE (The queue) [1 hop(s)]
- APP (Reading queue) [2 hop(s)]

## Depends on, transitive (3)
- ADD-01 (Adding a valid article) [1 hop(s)]: When the form is submitted (button "Add to queue" or Enter in any field) with valid fields and an article not yet queued, one unread entry is added at the end of the unread entries, all three fields are emptied, all errors are cleared and focus is in the Title field. The filter does not change (under "Read" the new entry is simply not shown).
- FND-APP (Project scaffold, scripts and test harness) [2 hop(s)]: The repository is a Vite React-TypeScript app at its root (index.html, src/, package.json). package.json scripts: "preview" = "vite preview"; "build" = type-check then "vite build" into dist/ (a type error fails the build); "test" = "vitest run"; "test:e2e" = "playwright test". vite.config sets base: "./" so dist/ works from any path. Vitest only collects src/**/*.test.ts(x). Playwright tests live in e2e/*.spec.ts; playwright.config.ts has a webServer that runs "npm run build && npm run preview -- --port 4173 --strictPort" with reuseExistingServer: false, so tests always exercise a fresh dist/. The Chromium project sets launchOptions.executablePath to "/opt/pw-browsers/chromium" when that file exists (never run "playwright install"). Every Playwright test title starts with the id of the behavior it verifies followed by a colon, e.g. "ADD-01: adds an entry"; each test starts with empty localStorage (the default fresh context; do not clear storage in an init script that also runs on reload). .gitignore covers node_modules, dist and Playwright output. @axe-core/playwright is a dev dependency for accessibility checks.
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [3 hop(s)]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.


---

# QUEUE-05 [behavior]: Summary of what is left to read

{
  "expectation": "Above the list one line says what is left to read over all unread entries, whatever the filter: \"<count> unread · <time>\" (separator U+00B7 with one space on each side). Under 60 minutes the time is \"<m> min\"; from 60 on \"<h> h <m> min\", or \"<h> h\" when m is 0. Nothing unread gives \"0 unread · 0 min\". Hours are not turned into days.",
  "verification": "npx playwright test -g 'QUEUE-05:' && npx vitest run src/domain/summary.test.ts  # the tests titled 'QUEUE-05: ...' must assert: the exact texts \"0 unread · 0 min\", \"1 unread · 59 min\", \"2 unread · 1 h\", \"3 unread · 1 h 12 min\", \"4 unread · 2 h\" as entries are added; each checked right after the add; the unit tests cover 0, 59, 60, 61, 72, 120 and 1500 minutes"
}

## Effective constraints (5)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [inherited]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.
- DEC-LAYOUT (Queue rules are pure functions outside the React components) [inherited]: src/domain/ holds pure TypeScript with no React, DOM or storage access (the WHATWG URL class is allowed): field validation, article identity, add, toggle read, remove, restore, display order, filtering and the summary text. src/storage.ts is the only module that touches localStorage. React components call these; they do not re-implement a queue rule.
- DOM-QUEUE (Queue model and display order) [inherited]: State is { nextSeq: number, entries: Entry[] } with Entry = { id: number, title: string, url: string, minutes: number, readSeq: number | null }. Adding creates an entry with id = nextSeq, readSeq = null and increments nextSeq; entries are kept sorted by id, so id is the order of adding. Marking as read sets readSeq = nextSeq and increments nextSeq; marking as unread sets readSeq = null. nextSeq never decreases and a number is never reused, also after a removal. Display order: unread entries (readSeq null) by id ascending, i.e. the order they were added (an entry marked unread again returns to its original place), then read entries by readSeq descending, i.e. most recently read first. url is new URL(typed link).href (fragment kept). No two entries in the queue are the same article.
- DEC-UI (Page structure, control types and exact accessible names) [inherited]: One page, top to bottom: h1 "Reading queue"; the add form (inputs with visible <label>s "Title", "Link", "Minutes"; submit button "Add to queue"; each field's error element directly next to it); the summary line; the filter (a group labelled "Show" with three buttons "All", "Unread", "Read", the current one aria-pressed="true", the others "false"); the undo area; the list (a <ul>, one <li> per shown entry). An entry holds: the title as <a href=url target="_blank" rel="noopener noreferrer">; the minutes as "<n> min" (always in minutes, e.g. "90 min"); a checkbox with accessible name exactly "Mark <title> as read" (checked when read; the name does not change); a button with accessible name exactly "Remove <title>" (visible text may be shorter, e.g. "Remove", with aria-label). When the queue has no entries show "Nothing in your queue yet"; when it has entries but the filter matches none show "Nothing here"; in both cases there is no <li>. Long titles and links wrap; no horizontal scrolling at 320px width. UI language is English.
- POL-A11Y (Keyboard operable, named controls, focus never lost) [inherited]: Everything works with the keyboard alone: only native focusable elements (a, button, input) as controls, in DOM order, no positive tabindex, and a clearly visible focus indicator (never "outline: none" without a replacement). Every control has an accessible name. After any action keyboard focus is on a meaningful element, never dropped to <body>; this includes entries that React re-orders or removes (a moved DOM node can lose focus, so restore it explicitly).

## Contained in (2)
- QUEUE (The queue) [1 hop(s)]
- APP (Reading queue) [2 hop(s)]

## Depends on, transitive (3)
- ADD-01 (Adding a valid article) [1 hop(s)]: When the form is submitted (button "Add to queue" or Enter in any field) with valid fields and an article not yet queued, one unread entry is added at the end of the unread entries, all three fields are emptied, all errors are cleared and focus is in the Title field. The filter does not change (under "Read" the new entry is simply not shown).
- FND-APP (Project scaffold, scripts and test harness) [2 hop(s)]: The repository is a Vite React-TypeScript app at its root (index.html, src/, package.json). package.json scripts: "preview" = "vite preview"; "build" = type-check then "vite build" into dist/ (a type error fails the build); "test" = "vitest run"; "test:e2e" = "playwright test". vite.config sets base: "./" so dist/ works from any path. Vitest only collects src/**/*.test.ts(x). Playwright tests live in e2e/*.spec.ts; playwright.config.ts has a webServer that runs "npm run build && npm run preview -- --port 4173 --strictPort" with reuseExistingServer: false, so tests always exercise a fresh dist/. The Chromium project sets launchOptions.executablePath to "/opt/pw-browsers/chromium" when that file exists (never run "playwright install"). Every Playwright test title starts with the id of the behavior it verifies followed by a colon, e.g. "ADD-01: adds an entry"; each test starts with empty localStorage (the default fresh context; do not clear storage in an init script that also runs on reload). .gitignore covers node_modules, dist and Playwright output. @axe-core/playwright is a dev dependency for accessibility checks.
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [3 hop(s)]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.

