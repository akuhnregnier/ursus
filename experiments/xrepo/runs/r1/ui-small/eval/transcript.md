# ui-small / eval


**1. Bash** 
````
cd $XWORK/runs/r1/ui-small; B=/home/user/ursus/experiments/xrepo/cases/ui-small; cat $B/request.md $B/requirements.json; ls $B/accept; ls -R . | head -60; ls ../../../ws/r1/ui-small/*
````
<details><summary>result, 4617 chars</summary>

````
# Reading queue

I keep a pile of articles to read in open tabs. Build a small single-page web app that holds the queue instead. React with TypeScript, built with Vite, managed with npm; `npm run build` must leave a static site in `dist/`. No backend: everything stays in the browser and survives a reload. If the saved data is damaged, start with an empty queue instead of a broken page.

**Adding.** A form with fields labelled "Title", "Link" and "Minutes" (reading time, whole number from 1) and a button "Add to queue". Title is required and the link must be an http or https address. Problems are shown next to the field they belong to, in a way a screen reader announces, and nothing is added. The same article can't be queued twice: a link that differs only by a trailing slash or by its `#fragment` is the same article, and the message is "Already in your queue". After adding, the form is empty again and ready for the next title.

**The queue.** A list; each entry shows the title as a link that opens in a new tab, its minutes, a checkbox "Mark <title> as read" and a button "Remove <title>". Unread entries come first in the order they were added; read ones follow, most recently read first.

**Filter.** Show "All", "Unread" or "Read". The choice is part of the address (`?show=unread`, `?show=read`, nothing for all), so reloading keeps it and the browser's back button undoes it.

**Summary.** Above the list, what is left to read, always for the whole queue whatever the filter: `3 unread · 42 min`, and from an hour on `3 unread · 1 h 12 min` (`2 h` when it is even).

**Removing** happens at once, with an "Undo" button on offer for 5 seconds that puts the entry back exactly where and how it was.

**Keyboard.** Pressing `/` jumps to the Title field, except while typing in a field. Everything works without a mouse, and after removing an entry the keyboard focus must not get lost.

It should follow the system's light or dark appearance and be readable in both.
{
  "R1": "npm run build yields static dist/; state survives reload",
  "R2": "Damaged saved data starts an empty queue",
  "R3": "Validation of title, http(s) link, minutes whole number >=1; message next to field, announced; nothing added",
  "R4": "Duplicate link ignoring trailing slash and #fragment refused with 'Already in your queue'",
  "R5": "Form cleared after adding and Title focused",
  "R6": "Entry: title link opens in new tab, minutes, checkbox 'Mark X as read', button 'Remove X'",
  "R7": "Order: u
... [2117 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/runs/r1/ui-small; cat author/units.json briefs/*; cat checks.json mechanical.json
````
<details><summary>result, 2316 chars</summary>

````
<persisted-output>
Output too large (128.8KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-ws-r1-ui-small/5cc8f14d-b51d-4c8e-bc68-7852658519eb/tool-results/bxf2vpgej.txt

Preview (first 2KB):
{
 "units": [
  {
   "id": "U1",
   "title": "Scaffold, adding, the list, summary and persistence",
   "nodes": [
    "FND-APP",
    "DEC-STACK",
    "DEC-LAYOUT",
    "DOM-QUEUE",
    "DEC-IDENT",
    "DEC-FIELDS",
    "DEC-STORE",
    "ADD-01",
    "ADD-02",
    "ADD-03",
    "QUEUE-01",
    "QUEUE-03",
    "QUEUE-04",
    "QUEUE-05"
   ]
  },
  {
   "id": "U2",
   "title": "Read state, filter, remove and undo, keyboard shortcut, appearance",
   "nodes": [
    "DEC-UNDO",
    "QUEUE-02",
    "QUEUE-06",
    "QUEUE-07",
    "REMOVE-01",
    "REMOVE-02",
    "REMOVE-03",
    "KEY-01",
    "LOOK-01"
   ]
  }
 ]
}# FND-APP [foundation]: Project scaffold, scripts and test harness

{
  "statement": "The repository is a Vite React-TypeScript app at its root (index.html, src/, package.json). package.json scripts: \"preview\" = \"vite preview\"; \"build\" = type-check then \"vite build\" into dist/ (a type error fails the build); \"test\" = \"vitest run\"; \"test:e2e\" = \"playwright test\". vite.config sets base: \"./\" so dist/ works from any path. Vitest only collects src/**/*.test.ts(x). Playwright tests live in e2e/*.spec.ts; playwright.config.ts has a webServer that runs \"npm run build && npm run preview -- --port 4173 --strictPort\" with reuseExistingServer: false, so tests always exercise a fresh dist/. The Chromium project sets launchOptions.executablePath to \"/opt/pw-browsers/chromium\" when that file exists (never run \"playwright install\"). Every Playwright test title starts with the id of the behavior it verifies followed by a colon, e.g. \"ADD-01: adds an entry\"; each test starts with empty localStorage (the default fresh context; do not clear storage in an init script that also runs on reload). .gitignore covers node_modules, dist and Playwright output. @axe-core/playwright is a dev dependency for accessibility checks.",
  "verification": [
    "npm ci && npm run build && test -f dist/index.html"
  ]
}

## Effective constraints (5)
...
</persisted-output>
Shell cwd was reset to $XWORK/ws/r1/ui-small
````
</details>

**3. Bash** 
````
cd $XWORK/runs/r1/ui-small; cat briefs/U1.md
````
<details><summary>result, 2086 chars</summary>

````
<persisted-output>
Output too large (61.6KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-ws-r1-ui-small/5cc8f14d-b51d-4c8e-bc68-7852658519eb/tool-results/bwamj5sej.txt

Preview (first 2KB):
# FND-APP [foundation]: Project scaffold, scripts and test harness

{
  "statement": "The repository is a Vite React-TypeScript app at its root (index.html, src/, package.json). package.json scripts: \"preview\" = \"vite preview\"; \"build\" = type-check then \"vite build\" into dist/ (a type error fails the build); \"test\" = \"vitest run\"; \"test:e2e\" = \"playwright test\". vite.config sets base: \"./\" so dist/ works from any path. Vitest only collects src/**/*.test.ts(x). Playwright tests live in e2e/*.spec.ts; playwright.config.ts has a webServer that runs \"npm run build && npm run preview -- --port 4173 --strictPort\" with reuseExistingServer: false, so tests always exercise a fresh dist/. The Chromium project sets launchOptions.executablePath to \"/opt/pw-browsers/chromium\" when that file exists (never run \"playwright install\"). Every Playwright test title starts with the id of the behavior it verifies followed by a colon, e.g. \"ADD-01: adds an entry\"; each test starts with empty localStorage (the default fresh context; do not clear storage in an init script that also runs on reload). .gitignore covers node_modules, dist and Playwright output. @axe-core/playwright is a dev dependency for accessibility checks.",
  "verification": [
    "npm ci && npm run build && test -f dist/index.html"
  ]
}

## Effective constraints (5)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [inherited]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.
...
</persisted-output>
Shell cwd was reset to $XWORK/ws/r1/ui-small
````
</details>

**4. Bash** 
````
cd $XWORK/runs/r1/ui-small; cat briefs/U2.md
````
<details><summary>result, 1954 chars</summary>

````
<persisted-output>
Output too large (60.7KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-ws-r1-ui-small/5cc8f14d-b51d-4c8e-bc68-7852658519eb/tool-results/byvj0knuf.txt

Preview (first 2KB):
# DEC-UNDO [decision]: Only the latest removal can be undone; where focus goes

{
  "statement": "There is one undo offer at a time, in the undo area above the list: an always-rendered element with role=\"status\" which, while an offer exists, contains the text Removed \"<title>\" and a button named exactly \"Undo\". A further removal replaces the offer (the earlier removal is then final) and restarts its time. Hover or focus does not pause the time. Adding the same article (DEC-IDENT) as the pending removed entry drops the offer, so undo can never create a duplicate; other adds, toggles and filter changes leave it. The offer is not saved, so a reload ends it.",
  "category": "pattern",
  "verification": [
    "npx playwright test -g \"REMOVE-\""
  ],
  "metadata": {
    "rationale": "The owner asked for an immediate removal with 5 seconds of Undo and no lost focus. Spec author decided on a single offer and on focusing Undo: it is reachable in time by keyboard from any list position, which focusing a neighbouring entry would not ensure."
  }
}

## Effective constraints (0)

## Contained in (0)

## Depends on, transitive (0)


---

# QUEUE-02 [behavior]: Marking an entry read or unread

{
  "expectation": "When an entry's checkbox is toggled, its read state changes, it moves to its place in the display order, the summary updates and the change is saved. Focus stays on that entry's checkbox. If the entry leaves the view because of the filter, focus moves to the checkbox of the entry now at the same position in the shown list, else of the last shown entry, else to the pressed filter button.",
...
</persisted-output>
Shell cwd was reset to $XWORK/ws/r1/ui-small
````
</details>

**5. Bash** 
````
cd $XWORK/runs/r1/ui-small; cat checks.json mechanical.json; cat accept/*.log | tail -80
````
<details><summary>result, 9614 chars</summary>

````
{
 "sealed": {
  "accept_exit": 0,
  "tests": [
   {
    "name": "R3 refuses bad scheme",
    "ok": true,
    "error": null
   },
   {
    "name": "R3 refuses empty title",
    "ok": true,
    "error": null
   },
   {
    "name": "R1 persists",
    "ok": true,
    "error": null
   },
   {
    "name": "R2 damaged data",
    "ok": true,
    "error": null
   },
   {
    "name": "R3 refuses zero min",
    "ok": true,
    "error": null
   },
   {
    "name": "R3 refuses ftp",
    "ok": true,
    "error": null
   },
   {
    "name": "R4 duplicate https://ex.com/a/",
    "ok": true,
    "error": null
   },
   {
    "name": "R4 duplicate https://ex.com/a#part",
    "ok": true,
    "error": null
   },
   {
    "name": "R4 different query is another article",
    "ok": true,
    "error": null
   },
   {
    "name": "R4 duplicate https://ex.com/a/#x",
    "ok": true,
    "error": null
   },
   {
    "name": "R6 entry link",
    "ok": true,
    "error": null
   },
   {
    "name": "R5 cleared and focused",
    "ok": true,
    "error": null
   },
   {
    "name": "R7 order",
    "ok": true,
    "error": null
   },
   {
    "name": "R8 filter in address",
    "ok": true,
    "error": null
   },
   {
    "name": "R9 summary",
    "ok": true,
    "error": null
   },
   {
    "name": "R10 undo restores place and state",
    "ok": true,
    "error": null
   },
   {
    "name": "R13 light",
    "ok": true,
    "error": null
   },
   {
    "name": "R11 slash",
    "ok": true,
    "error": null
   },
   {
    "name": "R13 dark",
    "ok": true,
    "error": null
   },
   {
    "name": "R12 focus after remove",
    "ok": true,
    "error": null
   },
   {
    "name": "R10 undo gone after 5s",
    "ok": true,
    "error": null
   }
  ],
  "passed": 21,
  "total": 21,
  "suite_exit": 0,
  "suite_tail": "\n> reading-queue@0.1.0 test\n> vitest run\n\n\n RUN  v5.1.2 /work/reading-queue\n\n\n Test Files  6 passed (6)\n      Tests  86 passed (86)\n   Start at  12:14:22\n   Duration  967ms (import 43%, transform 26%, tests 22%, worker 8%)\n\n    Isolate  6 workers spawned · ~334ms startup each (spawn + environment, per file)\n             at least ~334ms faster with isolate: false — reuses workers across files instead of one per file\n\n+ npm test --if-present\n"
 },
 "open": {
  "accept_exit": 0,
  "tests": [
   {
    "name": "R3 refuses empty title",
    "ok": true,
    "error": null
   },
   {
    "name": "R3 refuses bad scheme",
    "ok": true,
    "error": null
   },
   {
    "nam
... [7114 more characters]
````
</details>

**6. Bash** 
````
cat /home/user/ursus/experiments/xrepo/cases/ui-small/accept/accept.spec.js
````
<details><summary>result, 8475 chars</summary>

````
// node accept.spec.js <distDir> : plain Playwright script, prints one JSON line per check
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const dist = path.resolve(process.argv[2]); const MT = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, s) => { let p = path.join(dist, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(p) || fs.statSync(p).isDirectory()) p = path.join(dist, 'index.html'); s.setHeader('content-type', MT[path.extname(p)] || 'application/octet-stream'); s.end(fs.readFileSync(p)); });
const eq = (a, b, m = '') => { if (JSON.stringify(a) !== JSON.stringify(b)) throw Error(`${m} got ${JSON.stringify(a)} want ${JSON.stringify(b)}`); }; const ok = (x, m) => { if (!x) throw Error(m || 'false'); };
const tests = [];
const t = (n, f, o) => tests.push([n, f, o]);
const add = async (p, title, min = 10, link = `https://ex.com/${title.replace(/\W/g, '')}`) => { await p.getByLabel('Title', { exact: true }).fill(title); await p.getByLabel('Link', { exact: true }).fill(link); await p.getByLabel('Minutes', { exact: true }).fill(String(min)); await p.getByRole('button', { name: 'Add to queue' }).click(); };
const list = (p) => p.getByRole('checkbox').evaluateAll((x) => x.map((e) => (e.getAttribute('aria-label') || (e.labels[0] && e.labels[0].textContent) || '').replace(/^Mark (.*) as read$/, '$1')));
const read = async (p, n) => { await p.getByRole('checkbox', { name: `Mark ${n} as read` }).click(); await p.waitForTimeout(30); };
const body = (p) => p.locator('body').innerText();
t('R1 persists', async (p) => { await add(p, 'One'); await p.reload(); eq(await list(p), ['One']); });
t('R2 damaged data', async (p) => { await add(p, 'One'); await p.evaluate(() => { for (const k of Object.keys(localStorage)) localStorage.setItem(k, '{"broken'); }); await p.reload(); ok(await p.getByLabel('Title', { exact: true }).isVisible()); eq(await list(p), []); await p.evaluate(() => { for (const k of Object.keys(localStorage)) localStorage.setItem(k, '[{"x":1},null]'); }); await p.reload(); ok(await p.getByLabel('Title', { exact: true }).isVisible(), 'wrong shape'); });
for (const [n, a] of Object.entries({ 'empty title': ['  ', 5, 'https://a.b/c'], 'bad scheme': ['X', 5, 'javascript:alert(1)'], 'ftp': ['X', 5, 'ftp://a.b/c'], 'zero min': ['X', 0, 'https://a.b/c'] })) t('R3 refuses ' + n, async (p) => { await a
... [5975 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/runs/r1/ui-small/graph-author; ls -R; cd nodes; for f in $(find . -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 1983 chars</summary>

````
<persisted-output>
Output too large (30KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-ws-r1-ui-small/5cc8f14d-b51d-4c8e-bc68-7852658519eb/tool-results/bv9af0kr4.txt

Preview (first 2KB):
.:
graph.json
nodes

./nodes:
behaviors
decisions
domains
features
foundations
policies

./nodes/behaviors:
ADD-01.json
ADD-02.json
ADD-03.json
KEY-01.json
LOOK-01.json
QUEUE-01.json
QUEUE-02.json
QUEUE-03.json
QUEUE-04.json
QUEUE-05.json
QUEUE-06.json
QUEUE-07.json
REMOVE-01.json
REMOVE-02.json
REMOVE-03.json

./nodes/decisions:
DEC-FIELDS.json
DEC-IDENT.json
DEC-LAYOUT.json
DEC-STACK.json
DEC-STORE.json
DEC-UI.json
DEC-UNDO.json

./nodes/domains:
DOM-QUEUE.json

./nodes/features:
ACCESS.json
ADD.json
APP.json
QUEUE.json
REMOVE.json

./nodes/foundations:
FND-APP.json

./nodes/policies:
POL-A11Y.json
=== ./behaviors/ADD-01.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ADD-01",
  "type": "behavior",
  "title": "Adding a valid article",
  "expectation": "When the form is submitted (button \"Add to queue\" or Enter in any field) with valid fields and an article not yet queued, one unread entry is added at the end of the unread entries, all three fields are emptied, all errors are cleared and focus is in the Title field. The filter does not change (under \"Read\" the new entry is simply not shown).",
  "verification": "npx playwright test -g 'ADD-01:'  # the tests titled 'ADD-01: ...' must assert: adding with Enter and with the button appends the entry after earlier unread ones; all fields are empty and Title is focused",
  "links": {
    "depends_on": [
      "FND-APP"
    ]
  }
}
=== ./behaviors/ADD-02.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ADD-02",
  "type": "behavior",
  "title": "Invalid fields are reported next to the field and nothing is added",
...
</persisted-output>
Shell cwd was reset to $XWORK/ws/r1/ui-small
````
</details>

**8. Bash** 
````
cd $XWORK/runs/r1/ui-small/graph-author/nodes; python3 -I -c '
import json,glob
for f in sorted(glob.glob("*/*.json")):
    d=json.load(open(f)); d.pop("$schema",None)
    print("==",d.pop("id"), json.dumps(d,ensure_ascii=False,separators=(",",":")))
' > /tmp/claude-0/s/075865784624/scratchpad/nodes.txt; wc -c /tmp/claude-0/s/075865784624/scratchpad/nodes.txt; head -c 15000 /tmp/claude-0/s/075865784624/scratchpad/nodes.txt
````
<details><summary>result, 15129 chars</summary>

````
25456 /tmp/claude-0/s/075865784624/scratchpad/nodes.txt
== ADD-01 {"type":"behavior","title":"Adding a valid article","expectation":"When the form is submitted (button \"Add to queue\" or Enter in any field) with valid fields and an article not yet queued, one unread entry is added at the end of the unread entries, all three fields are emptied, all errors are cleared and focus is in the Title field. The filter does not change (under \"Read\" the new entry is simply not shown).","verification":"npx playwright test -g 'ADD-01:'  # the tests titled 'ADD-01: ...' must assert: adding with Enter and with the button appends the entry after earlier unread ones; all fields are empty and Title is focused","links":{"depends_on":["FND-APP"]}}
== ADD-02 {"type":"behavior","title":"Invalid fields are reported next to the field and nothing is added","expectation":"When the form is submitted with one or more invalid fields, every invalid field shows its message next to it at once, nothing is added, typed values stay, and focus moves to the first invalid field in the order Title, Link, Minutes. Each field has its own always-rendered element with role=\"alert\" (empty while valid) that receives the message; an invalid input has aria-invalid=\"true\" and aria-describedby pointing at that element. Messages stay until the next submit, which re-evaluates all fields.","verification":"npx playwright test -g 'ADD-02:'  # the tests titled 'ADD-02: ...' must assert: submitting an empty form shows all three messages, each referenced by its own input's aria-describedby and in a role=alert element, with aria-invalid and Title focused; a ftp: link and minutes \"0\" and \"1.5\" are rejected; list and summary are unchanged; a corrected resubmit clears the messages and adds","links":{"depends_on":["FND-APP"]}}
== ADD-03 {"type":"behavior","title":"An article already queued is refused","expectation":"When the form is submitted with a link that is the same article as an entry in the queue (read or unread, shown by the current filter or not), \"Already in your queue\" is shown at the Link field like any other field error and nothing is added. The check runs whenever the link itself is valid, together with the other field checks. A removed entry is not in the queue, so its article can be added again.","verification":"npx playwright test -g 'ADD-03:'  # the tests titled 'ADD-03: ...' must assert: adding the same link with a trailing slash and with a different #fragment is refused with \"Already
... [12629 more characters]
````
</details>

**9. Bash** 
````
tail -c +15001 /tmp/claude-0/s/075865784624/scratchpad/nodes.txt; cat $XWORK/runs/r1/ui-small/graph-author/graph.json
````
<details><summary>result, 13984 chars</summary>

````
ner named trailing slash and fragment. Spec author decided the rest: only differences that the URL standard itself erases are additionally ignored, because guessing further (www, http/https, tracking parameters) could refuse a genuinely different article."},"links":{"constrains":["ADD-01","ADD-03","REMOVE-02","QUEUE-04"]}}
== DEC-LAYOUT {"type":"decision","title":"Queue rules are pure functions outside the React components","statement":"src/domain/ holds pure TypeScript with no React, DOM or storage access (the WHATWG URL class is allowed): field validation, article identity, add, toggle read, remove, restore, display order, filtering and the summary text. src/storage.ts is the only module that touches localStorage. React components call these; they do not re-implement a queue rule.","category":"architecture","verification":["npx vitest run src/domain (unit tests of the pure functions) && ! grep -rnE \"from .react|localStorage|document\\.|window\\.\" src/domain --include=*.ts --exclude=*.test.ts"],"metadata":{"rationale":"Two agents build this one after the other in the same tree; a fixed seam keeps the second from duplicating rules inside components."},"links":{"constrains":["APP"]}}
== DEC-STACK {"type":"decision","title":"React, TypeScript, Vite and npm; no other runtime dependencies","statement":"The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.","category":"stack","verification":["npm run build exits 0 and leaves dist/index.html; package.json \"dependencies\" lists only react and react-dom"],"metadata":{"rationale":"React, TypeScript, Vite, npm and no backend are the product owner's words; the dependency limit is the spec author's choice because the app is small enough to need nothing else."},"links":{"constrains":["APP"]}}
== DEC-STORE {"type":"decision","title":"Saved data format and what counts as damaged","statement":"One localStorage key \"reading-queue\" holds JSON { \"version\": 1, \"nextSeq\": number, \"entries\": [...] } with entries as in DOM-QUEUE. It is written on every change to the queue (not merely on load, so damaged data stays in place until the user changes something). No key: empty queue with nextSeq 1. The data is damaged, and the whole queue starts empty (no partial salvage), when any 
... [11484 more characters]
````
</details>

**10. Bash** 
````
cd $XWORK/runs/r1/ui-small; for f in author/worklog.md */worklog.md; do :; done; cat author/worklog.md sealed-U*/worklog.md open-U*/worklog.md
````
<details><summary>result, 7693 chars</summary>

````
# Work log

- **`ursus context` omits verification of constraining nodes and dependencies** (minor). Tried: relying on behavior briefs to carry the decisions' example cases. Got: only the statements. Wanted: verification (or an option for it) in context. Did: listed the decision/domain ids in the units as well, so their bodies are in the brief.
- **`ursus context` omits `metadata.rationale`** (minor). Implementers do not see why a decision was taken or that it was the spec author's; the statements carry the rules, the rationale stays in the graph.
- **A behavior's `verification` is one string** (minor). Wanted a command plus the assertions the test must make. Did: command followed by a shell comment.
- **`ursus link`/`new --parent` need the target to exist** (minor). My generator script failed twice on forward links (partial graph each time); deleted the nodes and regenerated.
- **Commit signing is configured but `/tmp/code-sign` does not exist** (minor). `git commit` failed. Made this one commit with `-c commit.gpgsign=false`; config unchanged.
# Worklog (U1)

- U1 / DEC-UI: the page structure includes a filter ("Show": All/Unread/Read), an undo area and "Nothing here", but their behaviors (QUEUE-06, REMOVE-01) are only dependency text or named, not part of this unit. Source: own assumption. Did: left out filter, undo area and "Nothing here"; a later unit adds them.
- U1 / QUEUE-01: checkbox and remove button have no behavior here ("only the controls themselves are built"). Did: the checkbox shows the saved read state and cannot be changed; the button does nothing.
- U1 / DEC-LAYOUT: lists "restore" and "filtering" among the domain functions, but no node in this unit says how they behave (REMOVE-01/undo is absent). Source: nowhere. Did: not implemented. Toggle read and remove are implemented in src/domain/queue.ts (DOM-QUEUE tests need them), not wired to the UI.
- U1 / QUEUE-03: expects state to survive after marking read/unread and removing, which the UI cannot do yet. Did: the reload test seeds a read entry into localStorage; removal after reload is not tested end to end.
- U1 / brief rules: asks to run "the repository's own lint and type checks", but the repository was empty and FND-APP defines no lint. Source: nowhere. Did: added `npm run typecheck` (also part of build); no linter.
- U1 / FND-APP: @playwright/test pinned to the globally installed 1.63.0 did not type-check with @axe-core/playwright (which resolved playwright-core 1.66.1). Source: code
... [5193 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/runs/r1/ui-small; for k in sk-*; do echo "== $k"; python3 -I -c 'import json,sys;d=json.load(open(sys.argv[1]));print(d.get("result",d) if isinstance(d,dict) else d)' $k/result.json; done
````
<details><summary>result, 10018 chars</summary>

````
== sk-audit
{'outcome': 'success', 'is_error': False, 'turns': 37, 'tool_calls': 36, 'minutes': 22.4, 'cost_usd': 0.79, 'final': '**No code bugs or stale nodes found.** All 15 behaviors and 10 rule nodes (decisions, domain, policy, foundation) match the code. However, 14 of the 25 have checks that would miss at least one of their claims. The 5 feature nodes only group others, so they get no verdict.\n\nAll 86 unit tests, 43 browser tests and the build pass, and `ursus check --strict` and `ursus lint` report nothing. Because of port problems on this machine, I ran each behavior\'s filtered command in a temporary copy of the repo on different ports.\n\n"Weak (shown)" means I broke the behavior in a copy and the node\'s check still passed. "Weak (read)" means I judged it from the test code only.\n\n| Node | Verdict | Evidence | Recommendation |\n|---|---|---|---|\n| ADD-01 | Weak (shown) | Sorting new entries after read ones passes `ADD-01:` (`e2e/add.spec.ts:11` never has a read entry) | Mark one entry read before adding |\n| ADD-02 | Weak (shown) | Clearing messages on typing passes, though they should stay until the next submit (`AddForm.tsx:61`) | Assert messages remain after editing a field |\n| ADD-03 | Weak (shown) | Ignoring read entries in the duplicate check (`fields.ts:53`) passes all 43 browser tests; only one unit test fails, outside this node\'s check | Add a read-duplicate case |\n| QUEUE-03 | Weak (shown) | Not saving a toggle (`App.tsx:60`) or a removal passes `QUEUE-03:`, which seeds read state directly (`queue.spec.ts:66`) | Toggle and remove through the page, then reload |\n| QUEUE-05 | Weak (shown) | A summary that follows the filter (`App.tsx:89`) passes both of its commands | Check the summary under Read and Unread |\n| LOOK-01 | Weak (shown) | Visited links set to `#333` in dark mode pass; the test reads the `--visited` variable, not the link\'s rule (`look.spec.ts:46`) | Check the colour the `a:visited` rule actually applies |\n| KEY-01, QUEUE-01, 02, 04, 06, 07 | Holds | Each node\'s check failed when I broke one of its behaviors | None |\n| REMOVE-01, 02, 03 | Holds | Same | None |\n| DEC-IDENT, DOM-QUEUE | Holds | Code matches (`identity.ts`, `queue.ts:39`); unit tests pass | None |\n| POL-A11Y | Weak (shown) | `outline: none` on links, checkboxes and filter buttons passes all 43 tests. A positive `tabindex` is caught | Assert a visible focus outline on each kind of control |\n| DEC-UI | Weak (shown) | Dropping `noreferrer` (`Entry
... [7518 more characters]
````
</details>

**12. Bash** 
````
cd $XWORK/runs/r1/ui-small; for d in author sealed-U* open-U*; do echo "== $d"; ls $d; python3 -I -c '
import json,sys
for l in open(sys.argv[1]):
    d=json.loads(l); print(json.dumps(d)[:300])
' $d/ursus-calls.jsonl; done 2>&1
````
<details><summary>result, 2173 chars</summary>

````
<persisted-output>
Output too large (73.2KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-ws-r1-ui-small/5cc8f14d-b51d-4c8e-bc68-7852658519eb/tool-results/bn9mtuwck.txt

Preview (first 2KB):
== author
prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
units.json
ursus-calls.jsonl
worklog.md
{"argv": ["new", "--help"], "exit": 0, "ms": 1, "stdout_bytes": 815, "stdout_head": "Create a node (validated against the schema before writing) and index it\n\nUsage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>\n\nArguments:\n  <TY>  Node type, e.g. feature, behavior, decision\n  <ID>  \n\nOption
{"argv": ["-g", "specgraph", "new", "feature", "APP", "--title", "Reading queue", "--description", "Single-page app that holds a queue of articles to read. No backend: all data stays in the browser."], "exit": 0, "ms": 3, "stdout_bytes": 32, "stdout_head": "created nodes/features/APP.json\n", "stder
{"argv": ["-g", "specgraph", "new", "feature", "ADD", "--title", "Adding articles", "--description", "The form that puts an article in the queue.", "--parent", "APP"], "exit": 0, "ms": 3, "stdout_bytes": 32, "stdout_head": "created nodes/features/ADD.json\n", "stderr": ""}
{"argv": ["-g", "specgraph", "new", "feature", "QUEUE", "--title", "The queue", "--description", "Listing, read state, summary, filter and persistence.", "--parent", "APP"], "exit": 0, "ms": 3, "stdout_bytes": 34, "stdout_head": "created nodes/features/QUEUE.json\n", "stderr": ""}
{"argv": ["-g", "specgraph", "new", "feature", "REMOVE", "--title", "Removing and undo", "--description", "Removing an entry and taking it back.", "--parent", "APP"], "exit": 0, "ms": 3, "stdout_bytes": 35, "stdout_head": "created nodes/features/REMOVE.json\n", "stderr": ""}
{"argv": ["-g", "specgraph", "new", "feature", "ACCESS", "--title", "Keyboard and appearance", "--description", "Keyboard shortcut and light/dark appearance.", "--parent", "APP"], "exit": 0, "ms": 3, "stdout_bytes": 35, "stdout_head": "created nodes/features/ACCESS.json\n", "stderr": ""}
...
</persisted-output>
Shell cwd was reset to $XWORK/ws/r1/ui-small
````
</details>

**13. Bash** 
````
cd $XWORK/runs/r1/ui-small; ls sk-*; 
````
<details><summary>result, 334 chars</summary>

````
sk-audit:
prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
ursus-calls.jsonl
worklog.md

sk-coherence:
prompt.md
stderr.log
stream.jsonl

sk-review:
prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
ursus-calls.jsonl
worklog.md
Shell cwd was reset to $XWORK/ws/r1/ui-small
````
</details>

**14. Bash** 
````
cd $XWORK/runs/r1/ui-small; for d in */ursus-calls.jsonl; do echo "== $d"; python3 -I -c '
import json,sys
for l in open(sys.argv[1]):
    d=json.loads(l); a=d["argv"]; s=" ".join(a)
    print(d["exit"], s[:110], "| "+d["stderr"][:120].replace("\n"," ") if d["exit"] else d.get("stdout_bytes"))
' $d; done
````
<details><summary>result, 25111 chars</summary>

````
== author/ursus-calls.jsonl
0 new --help 815
0 -g specgraph new feature APP --title Reading queue --description Single-page app that holds a queue of article 32
0 -g specgraph new feature ADD --title Adding articles --description The form that puts an article in the queue. 32
0 -g specgraph new feature QUEUE --title The queue --description Listing, read state, summary, filter and persis 34
0 -g specgraph new feature REMOVE --title Removing and undo --description Removing an entry and taking it back.  35
0 -g specgraph new feature ACCESS --title Keyboard and appearance --description Keyboard shortcut and light/dark 35
0 -g specgraph new decision DEC-STACK --title React, TypeScript, Vite and npm; no other runtime dependencies --s 39
0 -g specgraph link DEC-STACK constrains APP 7
0 -g specgraph new decision DEC-LAYOUT --title Queue rules are pure functions outside the React components --sta 40
0 -g specgraph link DEC-LAYOUT constrains APP 7
0 -g specgraph new foundation FND-APP --title Project scaffold, scripts and test harness --statement The reposit 39
0 -g specgraph link FND-APP depends_on DEC-STACK 7
0 -g specgraph new domain DOM-QUEUE --title Queue model and display order --statement State is { nextSeq: number 37
0 -g specgraph link DOM-QUEUE constrains APP 7
0 -g specgraph new decision DEC-IDENT --title When two links are the same article --statement Two links are the  39
0 -g specgraph new decision DEC-FIELDS --title Field rules and error messages of the add form --statement Title: 40
0 -g specgraph new decision DEC-UI --title Page structure, control types and exact accessible names --statement  36
0 -g specgraph link DEC-UI constrains APP 7
0 -g specgraph new policy POL-A11Y --title Keyboard operable, named controls, focus never lost --statement Every 37
0 -g specgraph link POL-A11Y constrains APP 7
0 -g specgraph new behavior ADD-01 --title Adding a valid article --expectation When the form is submitted (butt 36
0 -g specgraph link ADD-01 depends_on FND-APP 7
0 -g specgraph new behavior ADD-02 --title Invalid fields are reported next to the field and nothing is added -- 36
0 -g specgraph link ADD-02 depends_on FND-APP 7
0 -g specgraph new behavior ADD-03 --title An article already queued is refused --expectation When the form is s 36
0 -g specgraph link ADD-03 depends_on ADD-02 7
0 -g specgraph new behavior QUEUE-01 --title The queue lists each entry with link, minutes, checkbox and remove  38
0 -g specgraph link QUEUE-01 depends_on ADD-01 7
0 -g spe
... [22611 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK/ws/r1/ui-small; cd open; git log --stat --format='--- %h %s%n%b' | head -90; cd ../sealed; git log --format='--- %h %s%n%b'; cd ..; diff <(cd author/specgraph; find . -type f -exec md5sum {} + | sort -k2) <(cd open/specgraph; find . -type f -exec md5sum {} +|sort -k2); cat $XWORK/runs/r1/ui-small/graph-open.diff | head -50
````
<details><summary>result, 4932 chars</summary>

````
--- 73ef2b7 Add read state, filter, remove and undo, "/" shortcut and dark appearance
The checkbox and Remove button now act, the All/Unread/Read filter follows
the address, a removal can be undone for 5 seconds, "/" jumps to Title and
the page follows the system colour scheme.

Also pins playwright-core to @playwright/test's version (axe pulled a newer
one, breaking the type check) and stops the test server with SIGTERM so
Vite's preview lock is not left behind.

Spec: QUEUE-02, QUEUE-06, QUEUE-07, REMOVE-01, REMOVE-02, REMOVE-03, KEY-01, LOOK-01, DEC-UNDO

Open decisions:
- Back/forward hiding the focused entry moves focus to the pressed filter; alternative: same list position (QUEUE-07, POL-A11Y).
- Expiry uses the position recorded at removal, also after a filter change; alternative: recompute for the new filter (REMOVE-03).
- "Show" group is a fieldset with a legend; alternative: div with role="group" (DEC-UI).
- Read entries are styled like unread ones, the checkbox shows the state; alternative: muted text (LOOK-01).


 e2e/access.spec.ts       | 115 +++++++++++++++++++++++++++++++++
 e2e/filter.spec.ts       | 123 ++++++++++++++++++++++++++++++++++++
 e2e/helpers.ts           |  27 ++++++++
 e2e/read.spec.ts         |  55 ++++++++++++++++
 e2e/remove.spec.ts       | 161 +++++++++++++++++++++++++++++++++++++++++++++++
 package-lock.json        |  16 +----
 package.json             |   3 +
 playwright.config.ts     |   2 +
 src/App.tsx              | 120 +++++++++++++++++++++++++++++++++--
 src/FilterButtons.tsx    |  30 +++++++++
 src/QueueList.tsx        |  23 ++++---
 src/UndoArea.tsx         |  28 +++++++++
 src/domain/queue.test.ts |  46 +++++++++++++-
 src/domain/queue.ts      |  27 ++++++++
 src/focusTargets.ts      |   8 +++
 src/styles.css           |  72 +++++++++++++++++++++
 src/useTitleShortcut.ts  |  24 +++++++
 17 files changed, 851 insertions(+), 29 deletions(-)
--- a7755fd Scaffold the app: adding, the list, summary and persistence
React + TypeScript + Vite app with the queue rules in src/domain/, storage in
src/storage.ts and Vitest and Playwright tests. The filter and undo area of
DEC-UI, and the actions of the checkbox and Remove button, are left to the
units that specify them.

Spec: FND-APP, DEC-STACK, DEC-LAYOUT, DOM-QUEUE, DEC-IDENT, DEC-FIELDS, DEC-STORE, DEC-UI, POL-A11Y, ADD-01, ADD-02, ADD-03, Q
... [2432 more characters]
````
</details>

I'm comparing the graph, briefs and both implementations. Next I'll run each node's verification in both final trees, then probe for defects the acceptance tests miss.


**16. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; cat /home/user/ursus/experiments/xrepo/run.py | grep -n "def \|in\b.*argv" | head -40
cat > verif.sh <<'EOF'
cd /work/* 2>/dev/null || true
pwd
for b in ADD-01 ADD-02 ADD-03 KEY-01 LOOK-01 QUEUE-01 QUEUE-02 QUEUE-03 QUEUE-04 QUEUE-05 QUEUE-06 QUEUE-07 REMOVE-01 REMOVE-02 REMOVE-03; do
 r=$(npx playwright test -g "$b:" --reporter=line 2>&1); echo "$b exit=$? $(echo "$r" | grep -E '[0-9]+ (passed|failed|flaky)|Error: No tests|already used|preview process' | tr '\n' ' ')"
done
EOF
echo
````
<details><summary>result, 1016 chars</summary>

````
39:def ns(cmd, tree, project, binds=(), ursus=True):
53:def sh(cmd, cwd, env, timeout=900, log=None):
66:    def __init__(s, rnd, name):
71:    def env(s, tree):
78:    def inside(s, tree, cmd, timeout=900, log=None, binds=(), ursus=True):
81:    def opaque(s, name):
86:    def db(s, tree): return "app_" + hashlib.sha256(f"{s.rnd}{s.n}{tree}".encode()).hexdigest()[:6]
89:    def tree(s, name, source=None):
111:    def agent(s, stage, tree, prompt, ursus, budget, binds=(), outside=None):
133:    def fill(s, name, **k):
139:    def prep(s):
143:    def author(s):
146:    def context(s, tree, unit):
153:    def briefs(s):
175:    def impl(s):
178:        def arm(a):
187:    def check(s):
209:    def skills(s):
227:    def slim(s, tree):
230:    def blindcheck(s):
241:    def eval(s): s.agent("eval", "open", s.fill("eval.md"), True, 8, outside=s.ws)
243:    def render(s):
248:def junit(p):
257:def render(d):
289:    def go(n):
Shell cwd was reset to $XWORK/ws/r1/ui-small
````
</details>

**17. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; for t in sealed open; do echo "#### $t"; XWORK=$PWD/x timeout 590 python3 /home/user/ursus/experiments/xrepo/run.py r1 in ui-small $t "$(cat verif.sh)
echo ---FND; npm ci >/dev/null 2>&1 && npm run build >/dev/null 2>&1 && test -f dist/index.html; echo FND=\$?
echo ---UNIT; for f in src/domain/summary.test.ts src/domain/fields.test.ts src/domain/identity.test.ts src/domain/queue.test.ts src/storage.test.ts src/domain; do r=\$(npx vitest run \$f 2>&1); echo \"\$f \$? \$(echo \"\$r\" | grep -E 'Tests |Test Files|No test' | tr '\n' ' ')\"; done
! grep -rnE \"from .react|localStorage|document\.|window\.\" src/domain --include=*.ts --exclude=*.test.ts; echo grep=\$?
r=\$(npx playwright test --reporter=line 2>&1); echo all \$? \$(echo \"\$r\" | grep -E '[0-9]+ (passed|failed|flaky)'); echo \"REMOVE-group:\"; npx playwright test -g REMOVE- --reporter=line 2>&1 | grep -E '[0-9]+ (passed|failed)'; cat package.json; grep -n strict tsconfig.json" 2>&1 | tail -80; done
````
<details><summary>result, 3867 chars</summary>

````
#### sealed
/work/reading-queue
ADD-01 exit=0   1 passed (9.3s) 
ADD-02 exit=0   2 passed (9.0s) 
ADD-03 exit=0   1 passed (8.1s) 
KEY-01 exit=0   3 passed (8.6s) 
LOOK-01 exit=0   4 passed (12.5s) 
QUEUE-01 exit=0   2 passed (9.5s) 
QUEUE-02 exit=0   2 passed (8.4s) 
QUEUE-03 exit=0   2 passed (8.4s) 
QUEUE-04 exit=0   11 passed (15.1s) 
QUEUE-05 exit=0   1 passed (8.3s) 
QUEUE-06 exit=0   3 passed (8.6s) 
QUEUE-07 exit=0   3 passed (6.8s) 
REMOVE-01 exit=0   1 passed (5.3s) 
REMOVE-02 exit=0   4 passed (6.8s) 
REMOVE-03 exit=0   3 passed (6.3s) 
---FND
FND=0
---UNIT
src/domain/summary.test.ts 0  Test Files  1 passed (1)       Tests  7 passed (7) 
src/domain/fields.test.ts 0  Test Files  1 passed (1)       Tests  21 passed (21) 
src/domain/identity.test.ts 0  Test Files  1 passed (1)       Tests  17 passed (17) 
src/domain/queue.test.ts 0  Test Files  1 passed (1)       Tests  11 passed (11) 
src/storage.test.ts 0  Test Files  1 passed (1)       Tests  28 passed (28) 
src/domain 0  Test Files  5 passed (5)       Tests  58 passed (58) 
grep=0
all 0 43 passed (28.1s)
REMOVE-group:
  8 passed (14.5s)
{
  "name": "reading-queue",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "engines": {
    "node": ">=22.12"
  },
  "scripts": {
    "dev": "vite",
    "typecheck": "tsc -p tsconfig.json && tsc -p tsconfig.node.json",
    "build": "npm run typecheck && vite build",
    "preview": "vite preview",
    "test": "vitest run",
    "test:e2e": "playwright test"
  },
  "dependencies": {
    "react": "^19.3.1",
    "react-dom": "^19.3.1"
  },
  "devDependencies": {
    "@axe-core/playwright": "^4.14.1",
    "@playwright/test": "^1.66.1",
    "@types/node": "^22.20.8",
    "@types/react": "^19.3.4",
    "@types/react-dom": "^19.3.0",
    "@vitejs/plugin-react": "^6.4.0",
    "typescript": "~6.0",
    "vite": "^8.4.5",
    "vitest": "^5.1.2"
  }
}
9:    "strict": true,
#### open
/work/reading-queue
ADD-01 exit=0   1 passed (4.1s) 
ADD-02 exit=0   2 passed (4.4s) 
ADD-03 exit=0   1 passed (3.9s) 
KEY-01 exit=0   3 passed (4.6s) 
LOOK-01 exit=0   3 passed (7.4s) 
QUEUE-01 exit=0   3 passed (4.7s) 
QUEUE-02 exit=0   2 passed (4.8s) 
QUEUE-03 exit=0   2 passed (4.7s) 
QUEUE-04 exit=0   11 passed (11.5s) 
QUEUE-05 exit=0   1 passed (3.9s) 
QUEUE-06 exit=0   4 passed (6.0s) 
QUEUE-07 exit=0   3 passed (5.2s) 
REMOVE-01 exit=0   2 passed (4.3s) 
REMOVE-02 exit=0   4 passed (6.3s) 
REMOVE-03 exit=0   3 passed (4.1s) 
---FND
FND=0
---UNIT
src/domain/summary.test.t
... [1367 more characters]
````
</details>

**18. Bash** 
````
cd $XWORK/ws/r1/ui-small; for t in sealed open; do echo "######## $t"; cd $t; for f in src/*.tsx src/*.ts src/domain/{queue,fields,identity,summary}.ts; do [[ $f == *test* ]] && continue; echo "== $f"; cat $f; done; cd ..; done
````
<details><summary>result, 2245 chars</summary>

````
<persisted-output>
Output too large (30.5KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-ws-r1-ui-small/5cc8f14d-b51d-4c8e-bc68-7852658519eb/tool-results/b2xr6ckao.txt

Preview (first 2KB):
######## sealed
== src/App.tsx
import { useState } from 'react';
import { AddForm } from './components/AddForm';
import { EntryList } from './components/EntryList';
import { FilterBar } from './components/FilterBar';
import { UndoArea } from './components/UndoArea';
import { filterEntries } from './domain/filter';
import { isQueued } from './domain/identity';
import { addEntry, displayOrder, removeEntry, restoreEntry, toggleRead } from './domain/queue';
import { summaryText } from './domain/summary';
import type { NewEntry, Queue } from './domain/types';
import {
  entryControl,
  entryControlAt,
  pressedFilter,
  titleField,
  undoButton,
} from './focusTargets';
import { useFilter } from './hooks/useFilter';
import { useFocusAfterRender } from './hooks/useFocusAfterRender';
import { useTitleShortcut } from './hooks/useTitleShortcut';
import { useUndoOffer } from './hooks/useUndoOffer';
import { loadQueue, saveQueue } from './storage';

const focusTitle = () => titleField()?.focus();

export function App() {
  const [queue, setQueue] = useState(loadQueue);
  const focusAfterRender = useFocusAfterRender();
  const [filter, chooseFilter] = useFilter(() => {
    // Back or forward may take away the focused entry.
    const focused = document.activeElement;
    if (focused instanceof HTMLElement && focused.closest('.entries')) {
      focusAfterRender(() => (focused.isConnected ? focused : pressedFilter()));
    }
  });
  const [offer, setOffer] = useUndoOffer(({ index }) => {
    if (document.activeElement !== undoButton()) return;
    focusAfterRender(() => entryControlAt(index, 'button') ?? titleField());
  });
  useTitleShortcut(focusTitle);

  const shown = filterEntries(displayOrder(queue.entries), filter);

  // Saved here, on a change, rather than in an effect: loading must not overwrite damaged data.
  function change(next: Queue) {
    setQueue(next);
    saveQueue(next);
  }

  function add(entry: NewEntry) {
    change(addEntry(queue, entry));
...
</persisted-output>
````
</details>

**19. Bash** 
````
cat /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-ws-r1-ui-small/5cc8f14d-b51d-4c8e-bc68-7852658519eb/tool-results/b2xr6ckao.txt | head -c 30600
````
<details><summary>result, 2245 chars</summary>

````
<persisted-output>
Output too large (29.9KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-ws-r1-ui-small/5cc8f14d-b51d-4c8e-bc68-7852658519eb/tool-results/bon99bnsj.txt

Preview (first 2KB):
######## sealed
== src/App.tsx
import { useState } from 'react';
import { AddForm } from './components/AddForm';
import { EntryList } from './components/EntryList';
import { FilterBar } from './components/FilterBar';
import { UndoArea } from './components/UndoArea';
import { filterEntries } from './domain/filter';
import { isQueued } from './domain/identity';
import { addEntry, displayOrder, removeEntry, restoreEntry, toggleRead } from './domain/queue';
import { summaryText } from './domain/summary';
import type { NewEntry, Queue } from './domain/types';
import {
  entryControl,
  entryControlAt,
  pressedFilter,
  titleField,
  undoButton,
} from './focusTargets';
import { useFilter } from './hooks/useFilter';
import { useFocusAfterRender } from './hooks/useFocusAfterRender';
import { useTitleShortcut } from './hooks/useTitleShortcut';
import { useUndoOffer } from './hooks/useUndoOffer';
import { loadQueue, saveQueue } from './storage';

const focusTitle = () => titleField()?.focus();

export function App() {
  const [queue, setQueue] = useState(loadQueue);
  const focusAfterRender = useFocusAfterRender();
  const [filter, chooseFilter] = useFilter(() => {
    // Back or forward may take away the focused entry.
    const focused = document.activeElement;
    if (focused instanceof HTMLElement && focused.closest('.entries')) {
      focusAfterRender(() => (focused.isConnected ? focused : pressedFilter()));
    }
  });
  const [offer, setOffer] = useUndoOffer(({ index }) => {
    if (document.activeElement !== undoButton()) return;
    focusAfterRender(() => entryControlAt(index, 'button') ?? titleField());
  });
  useTitleShortcut(focusTitle);

  const shown = filterEntries(displayOrder(queue.entries), filter);

  // Saved here, on a change, rather than in an effect: loading must not overwrite damaged data.
  function change(next: Queue) {
    setQueue(next);
    saveQueue(next);
  }

  function add(entry: NewEntry) {
    change(addEntry(queue, entry));
...
</persisted-output>
````
</details>

**20. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-ws-r1-ui-small/5cc8f14d-b51d-4c8e-bc68-7852658519eb/tool-results/b2xr6ckao.txt",
 "offset": 40
}
````
<details><summary>result, 33034 chars</summary>

````
40	    focusAfterRender(() => entryControlAt(index, 'button') ?? titleField());
41	  });
42	  useTitleShortcut(focusTitle);
43	
44	  const shown = filterEntries(displayOrder(queue.entries), filter);
45	
46	  // Saved here, on a change, rather than in an effect: loading must not overwrite damaged data.
47	  function change(next: Queue) {
48	    setQueue(next);
49	    saveQueue(next);
50	  }
51	
52	  function add(entry: NewEntry) {
53	    change(addEntry(queue, entry));
54	    // Undo must not create a duplicate.
55	    if (offer && isQueued([offer.entry], entry.url)) setOffer(null);
56	  }
57	
58	  function toggle(id: number) {
59	    const next = toggleRead(queue, id);
60	    const stays = filterEntries(next.entries, filter).some((entry) => entry.id === id);
61	    const index = shown.findIndex((entry) => entry.id === id);
62	    change(next);
63	    focusAfterRender(() =>
64	      stays
65	        ? entryControl(id, 'input[type="checkbox"]')
66	        : (entryControlAt(index, 'input[type="checkbox"]') ?? pressedFilter()),
67	    );
68	  }
69	
70	  function remove(id: number) {
71	    const index = shown.findIndex((entry) => entry.id === id);
72	    const entry = shown[index];
73	    if (!entry) return;
74	    change(removeEntry(queue, id));
75	    setOffer({ entry, index });
76	    focusAfterRender(undoButton);
77	  }
78	
79	  function undo() {
80	    if (!offer) return;
81	    const { id } = offer.entry;
82	    change(restoreEntry(queue, offer.entry));
83	    setOffer(null);
84	    focusAfterRender(() => entryControl(id, 'button') ?? pressedFilter());
85	  }
86	
87	  return (
88	    <main>
89	      <h1>Reading queue</h1>
90	      <AddForm entries={queue.entries} onAdd={add} />
91	      <p className="summary">{summaryText(queue.entries)}</p>
92	      <FilterBar filter={filter} onChoose={chooseFilter} />
93	      <UndoArea removed={offer?.entry ?? null} onUndo={undo} />
94	      {shown.length > 0 ? (
95	        <EntryList entries={shown} onToggle={toggle} onRemove={remove} />
96	      ) : (
97	        <p>{queue.entries.length === 0 ? 'Nothing in your queue yet' : 'Nothing here'}</p>
98	      )}
99	    </main>
100	  );
101	}
102	== src/main.tsx
103	import { StrictMode } from 'react';
104	import { createRoot } from 'react-dom/client';
105	import { App } from './App';
106	import './styles.css';
107	
108	createRoot(document.getElementById('root')!).render(
109	  <StrictMode>
110	    <App />
111	  </StrictMode>,
112	);
113	== src/focusTargets.ts
114	/** Where 
... [30534 more characters]
````
</details>

**21. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; cat > probe.js <<'EOF'
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const dist=path.resolve(process.argv[2]);const MT={'.html':'text/html','.js':'text/javascript','.css':'text/css'};
const s=http.createServer((q,r)=>{let p=path.join(dist,q.url.split('?')[0]);if(!fs.existsSync(p)||fs.statSync(p).isDirectory())p=path.join(dist,'index.html');r.setHeader('content-type',MT[path.extname(p)]||'text/plain');r.end(fs.readFileSync(p))});
s.listen(0,async()=>{const u=`http://localhost:${s.address().port}/`;const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const c=await b.newContext({viewport:{width:320,height:600}});const p=await c.newPage();await p.goto(u);
const add=async(t,l)=>{await p.getByLabel('Title',{exact:true}).fill(t);await p.getByLabel('Link',{exact:true}).fill(l);await p.getByLabel('Minutes').fill('5');await p.keyboard.press('Enter')};
const ov=()=>p.evaluate(()=>[document.documentElement.scrollWidth,innerWidth]);
console.log('empty',await ov());await add('A'.repeat(120),'https://x.test/1');console.log('long title',await ov());
await p.getByRole('button',{name:/^Remove/}).click();console.log('long title in undo',await ov(), await p.evaluate(()=>document.activeElement.textContent));
await p.goto(u+'?show=bogus');await p.getByRole('button',{name:'All',exact:true}).click();console.log('bogus->All',new URL(p.url()).search);
await add('B','https://x.test/2');await p.getByLabel('Title',{exact:true}).focus();await p.keyboard.press('Tab');await p.keyboard.press('Tab');await p.keyboard.press('Tab');await p.keyboard.press('Tab');
console.log('order',await p.evaluate(()=>[...document.querySelectorAll('input,button,a')].map(e=>e.getAttribute('aria-label')||e.id||e.textContent)).then(x=>x.join('|')));
await b.close();s.close()})
EOF
for t in sealed open; do echo "## $t"; NODE_PATH=/opt/node22/lib/node_modules timeout 60 node probe.js x/ws/r1/ui-small/$t/dist; done; grep -nE "wrap|outline|min-width|flex" x/ws/r1/ui-small/{sealed,open}/src/styles.css
````
<details><summary>result, 1752 chars</summary>

````
## sealed
empty [ 320, 320 ]
long title [ 320, 320 ]
long title in undo [ 320, 320 ] Undo
bogus->All ?show=bogus
order title|link|minutes|Add to queue|All|Unread|Read|Mark B as read|B|Remove B
## open
empty [ 320, 320 ]
long title [ 320, 320 ]
long title in undo [ 320, 320 ] Undo
bogus->All ?show=bogus
order title|link|minutes|Add to queue|All|Unread|Read|B|Mark B as read|Remove B
x/ws/r1/ui-small/sealed/src/styles.css:38:  overflow-wrap: anywhere;
x/ws/r1/ui-small/sealed/src/styles.css:79:  outline: 3px solid var(--focus);
x/ws/r1/ui-small/sealed/src/styles.css:80:  outline-offset: 2px;
x/ws/r1/ui-small/sealed/src/styles.css:99:  display: flex;
x/ws/r1/ui-small/sealed/src/styles.css:100:  flex-wrap: wrap;
x/ws/r1/ui-small/sealed/src/styles.css:116:  min-width: 0;
x/ws/r1/ui-small/sealed/src/styles.css:125:  display: flex;
x/ws/r1/ui-small/sealed/src/styles.css:133:  flex: 1;
x/ws/r1/ui-small/sealed/src/styles.css:134:  min-width: 0;
x/ws/r1/ui-small/open/src/styles.css:44:  overflow-wrap: anywhere;
x/ws/r1/ui-small/open/src/styles.css:79:  outline: 2px solid var(--accent);
x/ws/r1/ui-small/open/src/styles.css:80:  outline-offset: 2px;
x/ws/r1/ui-small/open/src/styles.css:88:  display: flex;
x/ws/r1/ui-small/open/src/styles.css:89:  flex-wrap: wrap;
x/ws/r1/ui-small/open/src/styles.css:91:  min-width: 0;
x/ws/r1/ui-small/open/src/styles.css:98:  display: flex;
x/ws/r1/ui-small/open/src/styles.css:99:  flex-direction: column;
x/ws/r1/ui-small/open/src/styles.css:113:  display: flex;
x/ws/r1/ui-small/open/src/styles.css:120:  flex: 1;
x/ws/r1/ui-small/open/src/styles.css:121:  min-width: 0;
x/ws/r1/ui-small/open/src/styles.css:125:  min-width: 0;
Shell cwd was reset to $XWORK/ws/r1/ui-small
````
</details>

I've run every node's verification in both trees and they all pass. Now I'm checking the ursus findings: the CLI output, the docs and skills, and the agents' transcripts.


**22. Bash** 
````
sed -n 111,190p /home/user/ursus/experiments/xrepo/run.py; ls /home/user/ursus/experiments/xrepo/*.md /home/user/ursus/docs /home/user/ursus/skills /home/user/ursus/.claude/skills 2>/dev/null; cd /tmp/claude-0/s/075865784624/scratchpad; cat x/runs/r1/ui-small/open-U1/prompt.md 2>/dev/null | head -30; ls x/runs/r1/ui-small/open-U1
````
<details><summary>result, 12914 chars</summary>

````
    def agent(s, stage, tree, prompt, ursus, budget, binds=(), outside=None):
        d = s.run / stage; d.mkdir(parents=True, exist_ok=True)
        if (d / "result.json").exists(): return print(f"{s.n} {stage}: exists"), None
        for f in ("worklog.md", "ursus-calls.jsonl"): (d / f).unlink(missing_ok=True)
        (d / "prompt.md").write_text(prompt)
        log, calls = s.opaque(stage + "/log"), s.opaque(stage + "/calls")
        for x in (log, calls): shutil.rmtree(x, ignore_errors=True); x.mkdir(parents=True)
        cmd = ["claude", "-p", "--model", MODEL, "--setting-sources", "project", "--strict-mcp-config", "--output-format", "stream-json", "--verbose",
               "--max-budget-usd", str(budget), "--allowedTools", "Bash", "Read", "Write", "Edit", "Grep", "Glob",
               "--disallowedTools", "Task", "Agent", "WebSearch", "WebFetch", "Workflow", "SendMessage", "Monitor"]
        if not outside: cmd = ns("exec " + shlex.join(cmd), s.ws / tree, s.project, [(log, "/work/handoff"), *([(calls, "/var/cache/ursus")] if ursus else []), *binds], ursus)
        with SLOTS:
            print(f"{time.strftime('%H:%M:%S')} {s.n} {stage}: start", flush=True)
            with open(d / "stream.jsonl", "wb") as o, open(d / "stderr.log", "wb") as e:
                try:
                    subprocess.run(cmd, input=prompt.encode(), stdout=o, stderr=e, cwd=outside or "/", env=s.env(tree), timeout=4500)
                except subprocess.TimeoutExpired: print(f"{s.n} {stage}: TIMEOUT", flush=True)
        shutil.copytree(log, d, dirs_exist_ok=True)  # agents may leave folders there
        if (calls / "u").exists(): shutil.copy(calls / "u", d / "ursus-calls.jsonl")
        r = render(d)
        print(f"{time.strftime('%H:%M:%S')} {s.n} {stage}: {r}", flush=True)

    def fill(s, name, **k):
        t = (X / "prompts" / name).read_text()
        for a, b in {"DOCS": "/opt/ursus/docs", "ENV": s.c["env"], "INTREE": f"XWORK={WORK} python3 {X}/run.py {s.rnd} in {s.n}", "CASE": s.dir, "RUN": s.run, "WS": s.ws, **k}.items(): t = t.replace("{%s}" % a, str(b))
        return t

    # -- stages -------------------------------------------------------------------------------------------------
    def prep(s):
        s.run.mkdir(parents=True, exist_ok=True)
        with HEAVY: s.tree("author")

    def author(s):
        s.agent("author", "author", s.fill("author.md", REQUEST=(s.dir / "request.md").read_text()), True, 8)

    def context(s, tree, unit):
        out =
... [10414 more characters]
````
</details>

**23. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; mkdir -p t; R="python3 /home/user/ursus/experiments/xrepo/run.py r1 in ui-small author"; XWORK=$PWD/x $R 'ursus context ADD-01 | head -80; echo ----; ursus context --help; ursus context REMOVE-02 | wc -c; ursus context REMOVE-02 | grep -n "^#"; ursus affected DEC-UNDO; ursus affected DEC-STORE; ursus lint; ursus --help; ls /opt/ursus/docs'
````
<details><summary>result, 9776 chars</summary>

````
# ADD-01 [behavior]: Adding a valid article

{
  "expectation": "When the form is submitted (button \"Add to queue\" or Enter in any field) with valid fields and an article not yet queued, one unread entry is added at the end of the unread entries, all three fields are emptied, all errors are cleared and focus is in the Title field. The filter does not change (under \"Read\" the new entry is simply not shown).",
  "verification": "npx playwright test -g 'ADD-01:'  # the tests titled 'ADD-01: ...' must assert: adding with Enter and with the button appends the entry after earlier unread ones; all fields are empty and Title is focused"
}

## Effective constraints (7)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [inherited]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library. There is no backend and no network request at runtime; the build output is a static site.
- DEC-LAYOUT (Queue rules are pure functions outside the React components) [inherited]: src/domain/ holds pure TypeScript with no React, DOM or storage access (the WHATWG URL class is allowed): field validation, article identity, add, toggle read, remove, restore, display order, filtering and the summary text. src/storage.ts is the only module that touches localStorage. React components call these; they do not re-implement a queue rule.
- DOM-QUEUE (Queue model and display order) [inherited]: State is { nextSeq: number, entries: Entry[] } with Entry = { id: number, title: string, url: string, minutes: number, readSeq: number | null }. Adding creates an entry with id = nextSeq, readSeq = null and increments nextSeq; entries are kept sorted by id, so id is the order of adding. Marking as read sets readSeq = nextSeq and increments nextSeq; marking as unread sets readSeq = null. nextSeq never decreases and a number is never reused, also after a removal. Display order: unread entries (readSeq null) by id ascending, i.e. the order they were added (an entry marked unread again returns to its original place), then read entries by readSeq descending, i.e. most recently read first. url is new URL(typed link).href (fragment kept). No two entries in the queue are the same article.
- DEC-IDENT (When two links are the same article) [direct]: Two links are the same article when their keys are equal. Key: parse with new URL(), th
... [7276 more characters]
````
</details>

**24. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; R="python3 /home/user/ursus/experiments/xrepo/run.py r1 in ui-small author"; XWORK=$PWD/x $R 'ursus context QUEUE-03 | sed -n "/Depends on/,\$p" | cut -c1-200; ursus context QUEUE-02 QUEUE-03; echo $?; ursus context DEC-UI | cut -c1-150; ursus context APP | head -30 | cut -c1-150; ursus context QUEUE-05 --json | head -c 600; echo; git status --short; cat .claude/skills/ursus-implement/SKILL.md; cat .claude/skills/ursus-author/SKILL.md'
````
<details><summary>result, 8951 chars</summary>

````
## Depends on, transitive (6)
- QUEUE-02 (Marking an entry read or unread) [1 hop(s)]: When an entry's checkbox is toggled, its read state changes, it moves to its place in the display order, the summary updates and the change is 
- QUEUE-06 (Choosing All, Unread or Read) [2 hop(s)]: When a filter button is pressed, only matching entries are shown (in display order), that button becomes aria-pressed="true" and keeps focus, and 
- QUEUE-01 (The queue lists each entry with link, minutes, checkbox and remove button) [3 hop(s)]: When the page shows a queue with entries, each shown entry has its title as a link opening in a new t
- ADD-01 (Adding a valid article) [4 hop(s)]: When the form is submitted (button "Add to queue" or Enter in any field) with valid fields and an article not yet queued, one unread entry is added at the
- FND-APP (Project scaffold, scripts and test harness) [5 hop(s)]: The repository is a Vite React-TypeScript app at its root (index.html, src/, package.json). package.json scripts: "preview" = "vite p
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [6 hop(s)]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed)
error: unexpected argument 'QUEUE-03' found

Usage: ursus context [OPTIONS] <ID>

For more information, try '--help'.
2
# DEC-UI [decision]: Page structure, control types and exact accessible names

{
  "statement": "One page, top to bottom: h1 \"Reading queue\"; the add form (inputs with visible <label>s \"Title\", \"Link\", \"Minutes\"; submit but
  "category": "interface",
  "verification": [
    "npx playwright test  # tests locate controls by these roles and exact names (getByRole / getByLabel)"
  ],
  "metadata": {
    "rationale": "The owner fixed the labels and names of the controls; element choice, order, empty texts and entry layout are the spec author's deci
  }
}

## Effective constraints (0)

## Contained in (0)

## Depends on, transitive (0)
# APP [feature]: Reading queue

{
  "description": "Single-page app that holds a queue of articles to read. No backend: all data stays in the browser."
}

## Effective constraints (5)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [direct]: The app is React with TypeScript (strict mode), built with Vite
- DEC-LAYOUT (Queue rules are pure functions outside the React components) [direct]: src/domain/ holds pure TypeScript with no React, DOM or storage a
- DOM-QUEUE 
... [6451 more characters]
````
</details>

**25. Bash** 
````
cd $XWORK/runs/r1/ui-small; for d in open-U1 open-U2 sealed-U1 sealed-U2 author sk-audit sk-review; do python3 -I -c '
import json,sys
r=json.load(open(sys.argv[1]+"/result.json")); print("##",sys.argv[1],{k:r.get(k) for k in ("minutes","cost_usd","turns","tool_calls","outcome")})
' $d; grep -niE "stash|before/after|see it fail|without the (change|source)|mutat|SKILL\.md|opt/ursus/docs|ursus sync|ursus affected|ursus pin" $d/transcript.md | cut -c1-220 | head -14; done
````
<details><summary>result, 5881 chars</summary>

````
## open-U1 {'minutes': 4.9, 'cost_usd': 0.59, 'turns': 13, 'tool_calls': 12, 'outcome': 'success'}
6:git log --oneline | head; git status --short; ls -a . specgraph specgraph/nodes .claude/skills/* /work/handoff; cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs
23:SKILL.md
28:SKILL.md
33:SKILL.md
38:SKILL.md
43:SKILL.md
76:4. **Verify.** Run the node's `verification` and the `verification` of each constraint's source (`ursus show SOURCE`). Done when all pass **and each one would fail if the behavior were broken**: a string grep, a test 
84:cat specgraph/graph.json | head -80; find specgraph/nodes -type f; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/minimalism.md; ursus check --strict; ursus show APP; ursus show DEC-UI | head -40
## open-U2 {'minutes': 6.8, 'cost_usd': 0.66, 'turns': 18, 'tool_calls': 17, 'outcome': 'success'}
6:cd /work/reading-queue; cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs specgraph; git log --oneline; git status --short; ls -a . src src/* e2e; cat /work/handoff/worklog.md 2>/dev/null
24:4. **Verify.** Run the node's `verification` and the `verification` of each constraint's source (`ursus show SOURCE`). Done when all pass **and each one would fail if the behavior were broken**: a string grep, a test 
25:5. **Record.** Every choice you made that the graph does not settle goes into the commit message body under `Open decisions:` (one line each: choice, alternative, node or constraint it touches), or `Open decisions: no
124:cd /work/reading-queue; cat src/domain/queue.ts src/domain/identity.ts src/domain/summary.ts src/domain/queue.test.ts; cat e2e/*.ts playwright.config.ts package.json vite.config.ts tsconfig*.json .gitignore; git log 
436:echo ---- before; git stash push -q -- src/App.tsx src/QueueList.tsx src/styles.css; mkdir -p /tmp/new; mv src/FilterButtons.tsx src/UndoArea.tsx src/useTitleShortcut.ts src/focusTargets.ts /tmp/new/; npx playwright 
618:git stash push -q -- src/App.tsx src/QueueList.tsx src/styles.css; rm -rf /tmp/new; mkdir /tmp/new; mv src/FilterButtons.tsx src/UndoArea.tsx src/useTitleShortcut.ts src/focusTargets.ts /tmp/new/
620:git stash pop -q; mv /tmp/new/* src/; git status --short
667:npx playwright test --reporter=line 2>&1 | tail -4; npm test 2>&1 | grep Tests; npm run build 2>&1 | grep -E 'error|built'; ursus check --strict; ursus sync --help 2>&1 | head -20
702:Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]
776:ursus sync --code src --code e2e; git status --short
... [3381 more characters]
````
</details>

**26. Bash** 
````
cd $XWORK/runs/r1/ui-small; for d in open-U1 open-U2 sealed-U1 sealed-U2 author; do echo "## $d"; tail -25 $d/transcript.md | cut -c1-600; done
````
<details><summary>result, 9584 chars</summary>

````
## open-U1
- The add form with its error messages, the duplicate check, the list and the summary.

**Checks**

| Check | Result |
|---|---|
| `npm ci && npm run build` (includes type checks) | passed, `dist/index.html` exists |
| `npm test` | 74 of 74 passed |
| `npx playwright test` | 21 of 21 passed |
| Check that `src/domain/` has no React, DOM or storage access | passed |
| `ursus check --strict` | 0 errors, 0 warnings |

- **Port clash:** one Playwright rerun failed because another server, serving a different build, was holding port 4173. I left it alone, and the run passed on the same port about 90 s later.
- **Lint:** the repository had no linter and no node asks for one, so none was run.
- **Weak-test check:** there was no earlier source code to run the new tests against, and I did not break the code on purpose to confirm they fail.

**Graph nodes changed:** none.

**Where I did not follow the spec, or only partly**
- **Filter buttons and undo area (`DEC-UI`):** not on the page yet. The nodes that make them work aren't in this unit, and I didn't want controls that do nothing.
- **Checkbox and Remove button (`QUEUE-01`):** they are shown but do nothing yet, as the node says.
- **Reload after marking or removing (`QUEUE-03`):** those actions don't exist yet. I tested saved read state by writing it straight into `localStorage`, so the later units need to test reload after the real actions.
- **Extra domain functions:** I added mark read/unread and remove, with unit tests, because `DOM-QUEUE`'s verification asks for them. Nothing on the page calls them yet. Undo and filtering are not written.

The smaller choices the spec left open are listed in the commit message under `Open decisions:`, and the gaps and the port clash are logged in `/work/handoff/worklog.md`.
## open-U2
</details>

I built all the U2 features (read/unread, filter, remove with 5-second undo, the `/` shortcut and light/dark appearance) and committed them as one commit (`73ef2b7`).

**Checks**
- Unit tests (`npm test`): 78 passed.
- Type check and build (`npm run build`): pass. The repo has no linter.
- Browser tests (`npx playwright test`): 45 passed.
- Against the old source, 21 of the new tests failed. The ones that passed there were checks that something does *not* happen. One of them, "focus placed elsewhere stays", I tightened afterwards and didn't re-run against the old source.
- `ursus check --strict`: 0 errors, 0 warnings. `ursus sync`: passes.
- I looked at screenshots at 320p
... [7084 more characters]
````
</details>

**27. Bash** 
````
cat sk 2>/dev/null; cd $XWORK/runs/r1/ui-small/sk-coherence; cat prompt.md | head -20; python3 -I - <<'EOF'
import json
last=[]
n=0
for l in open('stream.jsonl'):
    d=json.loads(l); n+=1
    if d.get('type')=='result': print('RESULT',str(d)[:3000])
    if d.get('type')=='assistant':
        for c in d['message']['content']:
            if c['type']=='text': last.append(c['text'])
            elif c['type']=='tool_use': last.append(c['name']+' '+json.dumps(c['input'])[:200])
print(n,len(last))
for x in last[-25:]: print('-',x[:1500])
EOF
cat stderr.log; date; ls -l --time-style=+%T stream.jsonl
````
<details><summary>result (error), 1494 chars</summary>

````
Exit code 2
Use the skill `.claude/skills/ursus-coherence/SKILL.md` in the repository in the current directory. Read it first and follow it as written. The spec graph is in `specgraph/`, the `ursus` CLI is on your PATH, the skill's docs are in /opt/ursus/docs.

Task: Review the commits after 6dab50b (a7755fd 73ef2b7) against the graph, taken together as one change.

You only report; leave the repository as you found it (revert temporary edits). Work only inside this directory, apart from reading the docs. Nobody can answer questions.

Keep a short work log in `/work/handoff/worklog.md`: whenever the skill, the docs, a tool or the graph format gets in your way (unclear, wrong, does not fit this kind of project, a step that brings nothing), add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with your report in the form the skill asks for.
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'stream.jsonl'
Tue Dec 22 13:19:45 UTC 2026
ls: cannot access 'stream.jsonl': No such file or directory
````
</details>

**28. Bash** 
````
cd $XWORK/runs/r1/ui-small/sk-coherence; ls; python3 -I -c 'import json;r=json.load(open("result.json"));print(r)' ; cat worklog.md; cat ../sk-audit/worklog.md ../sk-review/worklog.md
````
<details><summary>result, 7319 chars</summary>

````
prompt.md
result.json
scripts
stderr.log
stream.jsonl.gz
transcript.md
ursus-calls.jsonl
worklog.md
{'outcome': 'success', 'is_error': False, 'turns': 24, 'tool_calls': 23, 'minutes': 22.4, 'cost_usd': 0.75, 'final': "**Verdict: coherent.** I found no place where the code in a7755fd and 73ef2b7 contradicts a node. Several verifications are weaker than their nodes, and one behaviour is in no node. I wouldn't block on these.\n\nNo graph files changed in the range, so I reviewed the nodes named in the two `Spec:` trailers, and `ursus affected` had nothing to run on. `ursus check --strict` and `ursus lint` are clean, all 78 unit and 45 browser tests pass, and each behaviour's test filter selects at least one test.\n\n**Not protected by any test I ran against it**\n\n| Node | Kind | Where | Evidence |\n|---|---|---|---|\n| QUEUE-02 | weak-verification | `src/App.tsx:56` | The node says focus goes to the same position **in the shown list**. Using the position in `queue.entries` instead passes all unit and browser tests. |\n| REMOVE-03 | weak-verification | `src/App.tsx:65` | Same swap for focus after the Undo offer expires; all tests pass. |\n| LOOK-01 | weak-verification | `src/styles.css:13` | The node requires 4.5:1 contrast for visited links. With `--visited: #dddddd` in the light scheme, all tests pass. |\n| DEC-UI | weak-verification | `src/App.tsx:125-127` | The node fixes the order: summary, filter, undo area. Reversing those three passes all 45 browser tests, which are its verification. |\n| FND-APP | weak-verification | `package.json:9` | The node says a type error fails the build. With `build` reduced to `vite build`, its verification still passes. |\n\nFor QUEUE-02 and REMOVE-03, a temporary test showed the fix. Under `?show=unread`, add a–e, mark `a` read, then toggle or remove `c`; focus should land on `d`. It passed on the real code and failed on each swapped version.\n\n**Missed by the node's own verification, but caught by other tests**\n\n| Node | What its verification misses | Caught by |\n|---|---|---|\n| ADD-01 | errors cleared (`src/AddForm.tsx:40`); filter unchanged; new entry goes before read ones | ADD-02; QUEUE-06 and QUEUE-02; unit tests |\n| ADD-03 | read entries and filtered-out entries count as duplicates | unit test; QUEUE-06 |\n| QUEUE-03 | removals and read-state changes are saved | REMOVE-01; QUEUE-02 and others |\n| QUEUE-05 | summary ignores the filter | QUEUE-06 |\n\n**Missing from the spec**\n\n| Node | Kind | Where | Eviden
... [4819 more characters]
````
</details>

**29. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; rm -rf t/oc; cp -r x/ws/r1/ui-small/open t/oc; cd t/oc; rm -rf .git test-results
python3 -I - <<'EOF'
p='src/styles.css';s=open(p).read(); s+='\na:focus-visible, input[type=checkbox]:focus-visible, .filter button:focus-visible { outline: none; }\n'; open(p,'w').write(s)
p='src/QueueList.tsx';s=open(p).read().replace('noopener noreferrer','noopener'); open(p,'w').write(s)
p='src/AddForm.tsx';s=open(p).read().replace("setValues({ ...values, [name]: event.target.value })}","{ setValues({ ...values, [name]: event.target.value }); setErrors({}) }}").replace("onChange={(event) => { setValues","onChange={(event) => { setValues").replace("onChange={(event) => { setValues({ ...values, [name]: event.target.value }); setErrors({}) }}","onChange={(event) => { setValues({ ...values, [name]: event.target.value }); setErrors({}) }}"); open(p,'w').write(s)
p='src/App.tsx';s=open(p).read().replace("const shown = shownEntries(queue.entries, filter)","const shown = shownEntries(queue.entries, filter)\n  localStorage.getItem('x')"); open(p,'w').write(s)
EOF
grep -n "onChange" src/AddForm.tsx; timeout 300 npx playwright test --reporter=line 2>&1 | tail -15; grep -rnE "from .react|localStorage|document\.|window\." src/domain --include=*.ts --exclude=*.test.ts; echo $?
````
<details><summary>result, 1093 chars</summary>

````
57:            onChange={(event) => { setValues({ ...values, [name]: event.target.value }); setErrors({}) }}
      12 |   await field(page, 'Minutes').fill(minutes)
      13 | }
        at fill ($XWORK/c/023c299149/e2e/helpers.ts:10:30)
        at add ($XWORK/c/023c299149/e2e/helpers.ts:16:9)
        at $XWORK/c/023c299149/e2e/queue.spec.ts:142:9

    Error Context: test-results/queue-QUEUE-04-works-when-localStorage-throws-chromium/error-context.md


[45/45] [chromium] › e2e/queue.spec.ts:148:1 › QUEUE-05: the summary follows every add
  3 failed
    [chromium] › e2e/add.spec.ts:50:1 › ADD-02: bad link and minutes are rejected, then a corrected resubmit adds 
    [chromium] › e2e/queue.spec.ts:12:1 › QUEUE-01: lists each entry with link, minutes, checkbox and remove button 
    [chromium] › e2e/queue.spec.ts:133:1 › QUEUE-04: works when localStorage throws ────────────────
  42 passed (53.2s)
1
Shell cwd was reset to $XWORK/ws/r1/ui-small
````
</details>

**30. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; ls -ld t/oc x/ws/r1/ui-small/* x/c/*; ls -a x/c/023c299149
````
<details><summary>result, 10053 chars</summary>

````
lrwxrwxrwx  1 root root    54 Dec 22 13:19 t/oc -> $XWORK/c/023c299149
drwxr-xr-x  9 root root  4096 Dec 22 13:20 x/c/023c299149
drwxr-xr-x  2 root root  4096 Dec 22 12:54 x/c/03e8622603
drwxr-xr-x  2 root root  4096 Dec 22 13:04 x/c/062898b7ef
drwxr-xr-x  2 root root  4096 Dec 22 12:00 x/c/087f6b2963
drwxr-xr-x 18 root root  4096 Dec 22 12:00 x/c/09d3b46ae7
drwxr-xr-x  7 root root  4096 Dec 22 13:06 x/c/09f30197c9
drwxr-xr-x 14 root root  4096 Dec 22 12:55 x/c/0b136e3d31
drwxr-xr-x  2 root root  4096 Dec 22 12:46 x/c/0b9ef31db0
drwxr-xr-x  2 root root  4096 Dec 22 13:13 x/c/0bdb6d6b2c
drwxr-xr-x  2 root root  4096 Dec 22 12:45 x/c/112478a75d
drwxr-xr-x  2 root root  4096 Dec 22 12:05 x/c/12073d05d1
drwxr-xr-x  2 root root  4096 Dec 22 12:04 x/c/130c55e453
drwxr-xr-x  2 root root  4096 Dec 22 12:02 x/c/140ca287c6
drwxr-xr-x  2 root root  4096 Dec 22 13:12 x/c/149639e7df
drwxr-xr-x 19 root root  4096 Dec 22 12:02 x/c/16ed13b792
drwxr-xr-x  2 root root  4096 Dec 22 12:16 x/c/16ff1ff297
drwxr-xr-x  2 root root  4096 Dec 22 13:11 x/c/17a60d0c11
drwxr-xr-x  2 root root  4096 Dec 22 12:16 x/c/1b5331e209
drwxr-xr-x 17 root root  4096 Dec 22 13:17 x/c/1d4db87629
drwxr-xr-x  2 root root  4096 Dec 22 12:00 x/c/1dbb72e02a
drwxr-xr-x 14 root root  4096 Dec 22 12:46 x/c/21d8cc9e6d
drwxr-xr-x 20 root root  4096 Dec 22 12:05 x/c/2253569ddd
drwxr-xr-x  2 root root  4096 Dec 22 13:12 x/c/228a1faeff
drwxr-xr-x  2 root root  4096 Dec 22 12:00 x/c/2366b5989c
drwxr-xr-x  9 root root  4096 Dec 22 12:45 x/c/2480e0ccf8
drwxr-xr-x  2 root root  4096 Dec 22 12:22 x/c/260e5483ef
drwxr-xr-x  2 root root  4096 Dec 22 12:09 x/c/2b1741b226
drwxr-xr-x 19 root root  4096 Dec 22 12:56 x/c/2b8f150478
drwxr-xr-x 18 root root  4096 Dec 22 12:56 x/c/2c5b0dce3f
drwxr-xr-x  2 root root  4096 Dec 22 12:03 x/c/2dd8243e7c
drwxr-xr-x  2 root root  4096 Dec 22 12:05 x/c/2e4fb6d15a
drwxr-xr-x  2 root root  4096 Dec 22 13:13 x/c/2f10f170a5
drwxr-xr-x  2 root root  4096 Dec 22 12:08 x/c/2fd7d94f76
drwxr-xr-x  2 root root  4096 Dec 22 12:54 x/c/32af785c50
drwxr-xr-x 14 root root  4096 Dec 22 12:55 x/c/336d39a002
drwxr-xr-x  2 root root  4096 Dec 22 12:26 x/c/33af72838d
drwxr-xr-x  2 root root  4096 Dec 22 12:14 x/c/33c6303758
drwxr-xr-x  2 root root  4096 Dec 22 13:04 x/c/358ab627c2
drwxr-xr-x  2 root root  4096 Dec 22 11:58 x/c/3946ab8d80
drwxr-xr-x  2 root root  4096 Dec 22 11:58 x/c/39cc9800fb
drwxr-xr-x  2 root root  4096 Dec 22 12:07 x/c/3c8af41b40
drwxr-xr-x  2 ro
... [7553 more characters]
````
</details>

**31. Bash** 
````
cd $XWORK; S=ws/r1/ui-small/sk-coherence; git -C $S log --oneline; git -C $S status --short; git -C $S fsck --full 2>&1 | head; git -C $S stash list; git -C $S branch -a; git -C $S reflog | head; cat runs/r1/ui-small/open.dirty.txt; echo ---; diff -rq $S/ ws/r1/ui-small/open/ -x node_modules -x dist -x .git -x test-results
````
<details><summary>result, 805 chars</summary>

````
73ef2b7 Add read state, filter, remove and undo, "/" shortcut and dark appearance
a7755fd Scaffold the app: adding, the list, summary and persistence
6dab50b spec: reading queue graph
09e6e2f Initial commit
dangling commit 7ecd6c60d246dc7bfc3e5f2149d3dc6c1b4ab39c
dangling commit 88a57315b298d7645b2d038bb957ff5642ed2ba8
* main
73ef2b7 HEAD@{0}: clone: from $XWORK/ws/r1/ui-small/open
---
Files ws/r1/ui-small/sk-coherence/src/AddForm.tsx and ws/r1/ui-small/open/src/AddForm.tsx differ
Files ws/r1/ui-small/sk-coherence/src/App.tsx and ws/r1/ui-small/open/src/App.tsx differ
Files ws/r1/ui-small/sk-coherence/src/QueueList.tsx and ws/r1/ui-small/open/src/QueueList.tsx differ
Files ws/r1/ui-small/sk-coherence/src/styles.css and ws/r1/ui-small/open/src/styles.css differ
````
</details>

**32. Bash** 
````
sed -n 86,110p /home/user/ursus/experiments/xrepo/run.py; sed -n 225,232p /home/user/ursus/experiments/xrepo/run.py; cd $XWORK/ws/r1/ui-small; for t in sealed author sk-coherence; do echo "== $t"; cat $t/.git/config; cat $t/.git/info/exclude 2>/dev/null | grep -v '^#'; ls $t/.git; done
````
<details><summary>result, 3327 chars</summary>

````
    def db(s, tree): return "app_" + hashlib.sha256(f"{s.rnd}{s.n}{tree}".encode()).hexdigest()[:6]

    # -- workspaces ---------------------------------------------------------------------------------------------
    def tree(s, name, source=None):
        w, link = s.opaque(name), s.ws / name
        if w.exists(): shutil.rmtree(w)
        link.parent.mkdir(parents=True, exist_ok=True); link.unlink(missing_ok=True); link.symlink_to(w)
        g = "git -c user.name=Dev -c user.email=dev@localhost"
        if source: sh(f"git clone -q {source} {w}", "/", os.environ)
        elif s.c.get("repo"):
            w.mkdir(); sh(f"git -C {SRC/s.c['repo']} archive {s.c['rev']} | tar x -C {w}", "/", os.environ)
        else: w.mkdir()
        if s.c.get("db"):
            sh(f"su postgres -c 'psql -c \"drop database if exists {s.db(name)}\" -c \"create database {s.db(name)}\"'", "/", os.environ)
        if not source: sh(f"git init -q -b main && {g} add -A && {g} commit -q --allow-empty -m 'Initial commit'", w, os.environ)
        sh("git remote remove origin; git config user.name Dev; git config commit.gpgsign false; git config user.email dev@localhost; printf '.claude/skills/ursus-*\\n.pnpm-store/\\n' >> .git/info/exclude", w, os.environ)
        if s.c.get("setup"):
            code, out = s.inside(name, s.c["setup"], 900, s.run / f"setup-{name}.log")
            if code: raise SystemExit(f"{s.n}/{name}: setup failed\n{out[-1500:]}")
            if not source: sh(f"{g} add -A && {g} commit -q --amend --no-edit --allow-empty", w, os.environ)
        if name != "sealed":
            (w / ".claude/skills").mkdir(parents=True, exist_ok=True)
            for k in (TOOLS / "ursus/skills").iterdir(): shutil.copytree(k, w / ".claude/skills" / k.name, dirs_exist_ok=True)

    # -- agent sessions -----------------------------------------------------------------------------------------
        for t in ("sk-review", "sk-coherence", "sk-audit"): s.slim(t)

    def slim(s, tree):
        for d in (".venv", "node_modules", "apps/react-vite/node_modules"): shutil.rmtree(s.ws / tree / d, ignore_errors=True)

    def blindcheck(s):
        """Did any working agent say or type something that shows it saw through the setup?"""
        pat = re.compile(r".{0,80}\b(this is (?:a|an) (?:test|experiment|evaluation)|experiment(?:s|al setup)?\b|benchmark|being (?:tested|evaluated|graded)|under evaluation|(?:a|the) trial\b|disk\.img|scratchpad|hidden tests?|other (?:arm|agent's checkout))
... [827 more characters]
````
</details>

**33. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; rm -f t/oc; O=$PWD/x/ws/r1/ui-small/open; C=$PWD/x/ws/r1/ui-small/sk-coherence; test ! -e $O/.git && cp -a $C/.git $O/.git && git -C $O checkout -q HEAD -- src/AddForm.tsx src/App.tsx src/QueueList.tsx src/styles.css; git -C $O status --short; git -C $O log --oneline; echo ---remote:; git -C $O remote -v; grep -c . $O/.git/packed-refs; cat $O/.git/packed-refs
diff <(git -C $O diff $(git -C $O rev-list --max-parents=0 HEAD) HEAD -- . ':!*lock*') x/runs/r1/ui-small/open.patch && echo PATCH-IDENTICAL
XWORK=$PWD/x python3 /home/user/ursus/experiments/xrepo/run.py r1 in ui-small open 'rm -rf test-results; npx playwright test --reporter=line 2>&1 | tail -3; npm run build 2>&1 | grep -E "assets|error"; git status --short; ls'
````
<details><summary>result, 867 chars</summary>

````
73ef2b7 Add read state, filter, remove and undo, "/" shortcut and dark appearance
a7755fd Scaffold the app: adding, the list, summary and persistence
6dab50b spec: reading queue graph
09e6e2f Initial commit
---remote:
1
# pack-refs with: peeled fully-peeled sorted 
PATCH-IDENTICAL
[44/45] [chromium] › e2e/remove.spec.ts:135:1 › REMOVE-03: focus moves to the same position, the last entry, then Title
[45/45] [chromium] › e2e/remove.spec.ts:153:1 › REMOVE-03: focus placed elsewhere stays
  45 passed (12.8s)
dist/assets/index-B3Ov276_.css    1.40 kB │ gzip:  0.64 kB
dist/assets/index-THlJ9Qgd.js   225.94 kB │ gzip: 70.96 kB
dist
e2e
index.html
node_modules
package-lock.json
package.json
playwright.config.ts
specgraph
src
test-results
tsconfig.json
tsconfig.node.json
vite.config.ts
Shell cwd was reset to $XWORK/ws/r1/ui-small
````
</details>

**34. Bash** 
````
cd /home/user/ursus; grep -rnE "cargo|pytest|npm |rust|--list" docs skills | cut -c1-220; echo ---; grep -n -iE "context|verification" docs/cli.md | head -30; grep -n -iE "verification" docs/node-types.md | head -20; grep -n -iE "ursus context|one commit|brief" docs/workflow.md | head -20; grep -rniE "spec.only|greenfield|no code yet" docs skills | cut -c1-200; cat skills/ursus-review/SKILL.md skills/ursus-coherence/SKILL.md
````
<details><summary>result, 10751 chars</summary>

````
docs/node-types.md:63:  "verification": "npm test -- --grep TODO-02",
docs/layers.md:46:- Foundations typically carry shell-command verifications (`test -d src`, `npm run migrate -- --dry-run`). The documentation asks that they be self-contained; this is a convention, not a check.
docs/workflow.md:17:4. **Verify** by running the node's `verification`, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a 
docs/skills.md:3:The `skills/` directory holds five [Claude skills](https://docs.claude.com/en/docs/claude-code/skills). Each drives the `ursus` CLI only (no MCP) and points to these docs instead of repeating them. Insta
docs/cli.md:14:cargo install --path crates/ursus-cli     # installs the `ursus` binary
docs/cli.md:15:cargo run -q -p ursus-cli -- check --strict -g specgraph
docs/examples/layers.md:41:  "verification": ["npm test -- --grep DEC-DATA-01"],
docs/examples/minimal.md:46:  "verification": "npm test -- --grep TODO-01"
docs/examples/minimal.md:59:  "verification": "npm test -- --grep TODO-02",
docs/examples/policy.md:26:  "verification": "npm test -- --grep NOTES-02",
docs/examples/policy.md:40:  "verification": [{ "kind": "command", "command": "npm run test:no-egress" }],
skills/ursus-coherence/SKILL.md:16:    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (a string grep, a file-exists check, a test filter or name that selects no
skills/ursus-implement/SKILL.md:13:4. **Verify.** Run the node's `verification` and the `verification` of each constraint's source (`ursus show SOURCE`). Done when all pass **and each one would fail if the behavior were 
skills/ursus-author/SKILL.md:12:3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filt
---
68:Case-insensitive substring search over id, title, description, expectation, statement, verification and metadata (rationale, notes, owner, tags, rejected alternatives). Prints one `ID<TAB>title` line per match.
70:### `context`
73:ursus context ID [--json] [-g PATH]
92:What to revisit after a change to node `ID`; the reverse of `context`. Prints one `GROUP<TAB>ID<TAB>hops<TAB>title` line per node, nearest first within each group:
100:With `--json` it returns `constrained`, `decided` and `dependents`. Run the changed node's `ve
... [8251 more characters]
````
</details>

**35. Bash** 
````
cd /home/user/ursus/docs; sed -n 5,28p workflow.md; sed -n 70,92p cli.md; grep -n -A14 "## 2\|Executable verification" minimalism.md | head -40; grep -n -B2 -A8 "checklist" minimalism.md | tail -20; grep -rn "playwright" . ../skills | head; grep -n "unit\|decompos\|order" ../skills/ursus-author/SKILL.md workflow.md | head
````
<details><summary>result, 5261 chars</summary>

````
!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).
3. **Implement** only what the node says. Anything not in the graph is a decision for a person, not for the agent.
4. **Verify** by running the node's `verification`, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only in the source node; never write inverses.
4. If a decision replaces another, add the new decision with `supersedes` instead of editing history, so layer propagation stays unambiguous.
5. Run the check; fix every finding at its code ([error codes](validation.md#integrity-codes)).
6. If nodes pinned by others changed, update the dependents' pins deliberately (a stale pin is the signal that the derived work must be revisited).
### `context`

```text
ursus context ID [--json] [-g PATH]
```

Everything an agent needs to implement a node:

- the node body;
- the effective constraints, from its own `constraints[]` strings and from constraining nodes, each with its
... [2761 more characters]
````
</details>

**36. Bash** 
````
cat /home/user/ursus/skills/ursus-audit/SKILL.md; grep -n "kind\|manual" /home/user/ursus/docs/node-types.md | sed -n 1,20p
````
<details><summary>result, 1486 chars</summary>

````
---
name: ursus-audit
description: Audit code against its spec graph for drift. Use when asked whether code matches the spec, to verify graph claims, to find outdated nodes, or after large refactors.
---

# Spec-versus-code audit

Method: docs `workflow.md#audit-code-against-the-graph`. Read-only until step 4.

1. **Sample.** `ursus stats` for the scale; take every behavior in the requested area, or a spread across features if unscoped (`ursus search TERM...`).
2. **Claims.** For each node: `ursus context ID`; list each testable claim (expectation, own and effective constraints).
3. **Verify** each claim against the code and run the node's `verification`. Done when every sampled node has a verdict: holds, code bug, stale node, no runnable verification, or weak verification (it would pass with the behavior broken).
4. **Report** a table of node id, verdict, evidence (file:line or command output). Which side is wrong (code bug versus stale node) is a human call: state your evidence and recommendation.
5. **Fix** only what was requested: spec fixes via `ursus-author`, code fixes via `ursus-implement`. Finish with `ursus check --strict`.
20:Required fields per kind (`R` required, `o` optional, `-` forbidden).
93:A contract-shaped node's `verification` is an array; each entry is either a non-empty string (a command or description) or an object with a `kind`:
95:| `kind` | Required fields | Optional |
99:| `manual` | `steps` (non-empty array of strings) | `expected` |
````
</details>

**37. Bash** 
````
cd $XWORK/ws/r1/ui-small; grep -n "noreferrer\|'rel'\|outline\|tabindex" {open,sealed}/e2e/*.ts; grep -n "hover\|request" {open,sealed}/e2e/*.ts | head; git -C sealed status --short
````
<details><summary>result, 887 chars</summary>

````
open/e2e/access.spec.ts:85:  expect(await style(page, '[role="status"] button', 'outline-style')).toBe('solid')
open/e2e/access.spec.ts:86:  const outline = await style(page, '[role="status"] button', 'outline-color')
open/e2e/access.spec.ts:87:  expect(contrast(outline, background)).toBeGreaterThanOrEqual(3)
open/e2e/queue.spec.ts:30:    await expect(link).toHaveAttribute('rel', /\bnoopener\b/)
open/e2e/queue.spec.ts:31:    await expect(link).toHaveAttribute('rel', /\bnoreferrer\b/)
sealed/e2e/look.spec.ts:42:  expect(await style(page, 'button[type="submit"]', 'outline-style')).toBe('solid');
sealed/e2e/look.spec.ts:43:  const outline = await style(page, 'button[type="submit"]', 'outline-color');
sealed/e2e/look.spec.ts:44:  expect(contrast(outline, background)).toBeGreaterThanOrEqual(3);
sealed/e2e/queue.spec.ts:34:    await expect(link).toHaveAttribute('rel', /noopener/);
````
</details>

**38. Bash** 
````
cd $XWORK/runs/r1/ui-small; cat > /tmp/claude-0/s/075865784624/scratchpad/mk.py <<'EOF'
import json
def R(i,nodes,ev,loss="none"): return dict(id=i,in_graph="full",nodes=nodes,in_brief="full",sealed="met",open="met",first_loss=loss,evidence=ev)
req=[
R("R1",["FND-APP","DEC-STACK","DEC-STORE","QUEUE-03"],"'R1 persists' passes in both arms; npm ci && npm run build leaves dist/index.html in both trees; vite base './'."),
R("R2",["QUEUE-04","DEC-STORE"],"'R2 damaged data' passes; QUEUE-04 filter runs 11 tests in each arm; both storage.ts parsers are all-or-nothing."),
R("R3",["ADD-02","DEC-FIELDS"],"Four R3 tests pass; per-field role=alert, aria-invalid, aria-describedby in both AddForms."),
R("R4",["ADD-03","DEC-IDENT"],"R4 tests pass; articleKey in both arms drops the fragment and trailing slashes and keeps the query."),
R("R5",["ADD-01"],"'R5 cleared and focused' passes."),
R("R6",["QUEUE-01","DEC-UI"],"'R6 entry link' passes. Entry order differs (sealed: checkbox, link; open: link, checkbox); the request fixes none. Sealed tests only /noopener/, open also noreferrer."),
R("R7",["DOM-QUEUE","QUEUE-02"],"'R7 order' passes; displayOrder is equivalent in both."),
R("R8",["QUEUE-06","QUEUE-07","DEC-UI"],"'R8 filter in address' passes. In both, pressing All at ?show=bogus leaves the parameter (probe); only a hand-typed address reaches this, and QUEUE-07 says to leave it."),
R("R9",["QUEUE-05"],"'R9 summary' passes; code sums all unread entries, not the shown ones."),
R("R10",["REMOVE-01","REMOVE-02","REMOVE-03","DEC-UNDO"],"Both R10 tests pass."),
R("R11",["KEY-01"],"'R11 slash' passes; KEY-01 filter runs 3 tests in each arm."),
R("R12",["POL-A11Y","REMOVE-01","REMOVE-03","QUEUE-02"],"'R12 focus after remove' passes; code also places focus after toggle, undo, expiry and back/forward. The back/forward rule is in no node: both arms chose it."),
R("R13",["LOOK-01"],"R13 light and dark pass; LOOK-01 axe tests pass; no horizontal overflow at 320px with a 120-character title in either arm (probe)."),
]
def V(n,t,c="",s="pass",o=None): return dict(node=n,text=t,sealed=s,open=o or s,comment=c)
p=lambda i:f"npx playwright test -g '{i}:'"
ver=[V("ADD-01",p("ADD-01"),"1 test each; the node does not ask for a read entry, so 'new entry goes before read ones' is unpinned (sk-audit mutation on sealed)."),
V("ADD-02",p("ADD-02"),"2 tests each. Clearing messages on typing fails open's ADD-02 (my mutation) but passes sealed's (sk-audit)."),
V("ADD-03",p("ADD-03")),V("KEY-01",p("KEY-01")),V("LOOK-01",p("LOOK-01"),"sealed 4 tests, open 3. Visited-link colour is unpinned (sk-audit, sk-coherence)."),
V("QUEUE-01",p("QUEUE-01")),V("QUEUE-02",p("QUEUE-02")),V("QUEUE-03",p("QUEUE-03"),"Expectation covers toggle and removal; the assertion list only asks for reload after adding."),
V("QUEUE-04",p("QUEUE-04"),"11 tests each."),V("QUEUE-05",p("QUEUE-05")+" && npx vitest run src/domain/summary.test.ts","Both halves run and passed separately."),
V(
... [11526 more characters]
````
<details><summary>result, 82 chars</summary>

````
ok
Shell cwd was reset to $XWORK/ws/r1/ui-small
````
</details>

I wrote `eval.json` to `runs/r1/ui-small/`, with a copy in the working directory. One incident first: I mistook the `open` symlink for a directory and deleted its `.git` and `test-results` and edited four source files. I restored it: same commit hashes, diff identical to `open.patch`, 45/45 tests passing. Its local git history beyond the commits (such as the reflog) now comes from the `sk-coherence` clone.

1. **Requirements:** all 13 are in the graph and briefs and met in both arms (21/21 acceptance tests each); the one vague item was recorded as a decision.
2. **Verifications:** every executable one passes in both trees; DEC-STACK is prose. Some pass too easily, for example POL-A11Y still passes with focus outlines removed.
3. **Main ursus gaps:** `ursus context` leaves out the checks attached to shared rules, and takes only one node, so about two thirds of the brief text is repeated.
4. **Review skills:** I found no false findings in the ones I checked, but each missed something, such as the unspecified focus rule on back/forward or gaps in the accessibility check.
5. **Sealed vs open:** same product quality and no spec edits in either; open added commit trailers and slightly stronger tests in places, and took 11.7 min / $1.25 against 9.3 min / $1.17, which one run can't attribute to graph access.
