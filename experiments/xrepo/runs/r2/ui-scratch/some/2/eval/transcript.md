# 2 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-scratch; cat request.md; cat requirements.json; ls accept; cd $XWORK/runs/r2/ui-scratch/some/2; ls -R . | head -60; cat checks.json
````
<details><summary>result, 9204 chars</summary>

````
# Tripboard: plan a trip together at one screen

We plan our trips sitting together in front of one laptop. Spreadsheets are too fiddly. Build **Tripboard**, a web app that runs entirely in the browser: no server, no accounts, one trip at a time, everything saved in the browser right away.

Setup: React with TypeScript. `npm install`, `npm run build` puts a static site into `dist/`, `npm test` runs the tests. It must work when `dist/` is served from any folder.

**Trip.** At first there is a form with "Trip name", "First day" (a date) and "Number of days" (1 to 60) and the button "Create trip". After that, the trip name is the main heading and there is one region per day, called "Day 1", "Day 2" and so on, which also shows the date.

**Entries.** Each day has a button "Add entry" that opens a form with "What", "Time" (optional) and "Note" (optional) and a "Save" button. The entries of a day are a list, in the order in which people put them. Each has the buttons "Edit <what>" and "Remove <what>".

**Moving things.** Entries can be dragged with the mouse to any place in any day. The same works without a mouse: each entry has "Move <what> up" and "Move <what> down". At the top or bottom of a day an entry goes on into the neighbouring day. The focus stays on the button, so that one can press it several times.

**Travellers and costs.** Under "Travellers", people are added with "Traveller name" and the button "Add traveller". An entry can cost something: its form also has "Cost", "Currency" (EUR, USD, GBP, CHF, JPY), "Paid by" and, under "Shared by", a checkbox for each traveller, all ticked at first. Costs are shown with their entry. Under "Exchange rates" people enter for each currency in use what one unit is worth in euros ("USD in EUR" and so on). A region "Balance" shows what everyone is owed or owes in euros, such as `Ann: +12.50 EUR` or `Ben: -12.50 EUR`; the balances always add up to exactly zero. While a rate is missing, it says so instead of showing wrong numbers.

**Packing list.** Under "Packing list", things are added with "Item" and "Add item" and ticked off when packed; a line says "2 of 5 packed". The templates "City", "Beach" and "Hiking" add a sensible list with one click, without adding anything twice.

**Search.** "Search trip" shows only the entries whose title or note contains the text, ignoring capitals, still under their days. If there are none, it says `Nothing found for "<text>"`.

**Files.** "Export trip" downloads the whole trip as a
... [6704 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/some/2; cat briefs/some.md; cat build/worklog.md; cat build/result.json | head -c 3000; echo; cat build/prompt.md
````
<details><summary>result, 2268 chars</summary>

````
<persisted-output>
Output too large (61.3KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-some-2/9d799c6e-d98e-4880-a590-53d7ddb2f604/tool-results/bkw7f02dc.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/some/2; cat skill/result.json; ls skill; cat build/ursus-calls.jsonl | cut -c1-400; grep -c . build/transcript.md; wc -c build/transcript.md
````
<details><summary>result, 10524 chars</summary>

````
{
 "outcome": "success",
 "is_error": false,
 "turns": 20,
 "tool_calls": 19,
 "minutes": 4.2,
 "cost_usd": 0.7,
 "final": "# Audit: ENTRY, MOVE, COST against the spec graph\n\nThe existing tests all pass (65 browser tests plus the unit tests) and `ursus check --strict` is clean. Even so, **I found 4 code bugs**, and several verifications still pass when the behaviour they cover is broken. The repository is unchanged; all experiments ran in a copy under `/tmp`.\n\n## Code bugs (each reproduced in the browser)\n\n| # | Node | What happens | Cause |\n|---|---|---|---|\n| 1 | ENTRY-01 (constraint), DEC-FORMS | You are editing an entry with time 10:00 and have partly cleared the time. Another tab moves the entry to another day, then you press Save. **The time is erased with no message.** The node says a partly typed time is never saved as no time. | The form is rebuilt in the new day, so the half-typed input is lost before the check at `src/ui/EntryForm.tsx:23` |\n| 2 | DEC-FORMS | An entry being edited is moved by another tab and then removed. The form jumps back to where the entry was when you opened it (Day 2 back to Day 1, or the middle of a day to the top). The node says it stays where the entry was. | `draft.day` and `draft.index` are never updated (`src/ui/TripView.tsx:101`, `src/ui/Day.tsx:94`) |\n| 3 | COST-03 | With USD and GBP rates set, you delete the USD rate and retype the same value in one visit. An undo step is left (history went from 5 to 6), so Undo appears to do nothing. | Removing and re-adding the rate changes the key order, and `JSON.stringify` then sees a difference (`src/store/store.ts:134`, `src/model/commands.ts:82`) |\n| 4 | DEC-STORE | If browser storage starts throwing during a session, \"Add traveller\" switches to the Create trip form with no \"This change could not be saved\" alert. I simulated this by making both reading and writing throw. | A failed read is treated as an empty document (`src/store/store.ts:33`) |\n\nI recommend fixing the code in all four. Number 4 is a judgement call: the node says \"writing fails\", and here reading fails too.\n\n## Verdicts per node\n\n\"Good\" means I read the tests and found the assertions covered; I did not break the code for those. \"Weak\" means a deliberate break survived, or a stated property has no test.\n\n| Node | Claims | Verification | Evidence |\n|---|---|---|---|\n| ENTRY-01 | **code bug** (1) | good | |\n| ENTRY-02 | holds | **weak** | Changing only the payer, currency or tic
... [8024 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/some/2/w; git status --short; git log --stat | head -80; ls; find src tests specgraph -type f | xargs wc -l
````
<details><summary>result, 7288 chars</summary>

````
commit 9ec2ba16082cef03a56d24e9daf1f82db54fdad7
Author: Dev <dev@localhost>
Date:   Tue Dec 22 19:08:56 2026 +0000

    Build entries, moving and costs, with the trip view they need
    
    Implements ENTRY-01..03, MOVE-01..02 and COST-01..04, plus what they
    cannot work without: FND-APP, TRIP-01, TRIP-02, UNDO-01, SYNC-01.
    
    Open decisions:
    - TRIP-01/02, UNDO-01, SYNC-01 built although only ENTRY, MOVE, COST were asked for; alternative: stubs (no node change)
    - Messages for refused trip fields; alternative: other wording (TRIP-01)
    - Partly typed time is refused; alternative: save without time (ENTRY-01)
    - Escape cancels only inside the form; re-pressing Add entry keeps the text; alternative: Escape anywhere, reset (DEC-FORMS)
    - Blank traveller name message; alternative: other wording (COST-01)
    - "Choose who paid", vanished sharers dropped, ".5" and "12." refused; alternative: refuse vanished sharers, accept both (COST-02)
    - "1." stored as "1", ".9" invalid, a no-op visit leaves no undo step; alternative: accept ".9", keep the step (COST-03)
    - Save-failed alert stays until a write succeeds; alternative: dismissible (DEC-STORE)

 .gitignore                               |    4 +
 index.html                               |   13 +
 package-lock.json                        | 1670 ++++++++++++++++++++++++++++++
 package.json                             |   26 +
 playwright.config.ts                     |   22 +
 specgraph/nodes/behaviors/COST-01.json   |    5 +-
 specgraph/nodes/behaviors/COST-02.json   |    9 +-
 specgraph/nodes/behaviors/COST-03.json   |   14 +-
 specgraph/nodes/behaviors/ENTRY-01.json  |    6 +-
 specgraph/nodes/behaviors/MOVE-02.json   |    4 +-
 specgraph/nodes/behaviors/TRIP-01.json   |    3 +-
 specgraph/nodes/decisions/DEC-FORMS.json |   18 +-
 specgraph/nodes/decisions/DEC-STORE.json |   11 +-
 src/main.tsx                             |   16 +
 src/model/commands.ts                    |   86 ++
 src/model/dates.ts                       |   24 +
 src/model/entryForm.ts                   |  136 +++
 src/model/id.ts                          |    4 +
 src/model/money.ts                       |   76 ++
 src/model/trip.ts                        |   23 +
 src/model/types.ts                       |   50 +
 src/model/validate.ts                    |   74 ++
 src/store/store.ts                       |  155 +++
 src/ui/App.tsx            
... [4788 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-some-2/9d799c6e-d98e-4880-a590-53d7ddb2f604/tool-results/bkw7f02dc.txt"
}
````
<details><summary>result, 66997 chars</summary>

````
1	# ENTRY [feature]: Entries
2	
3	{
4	  "description": "Adding, editing and removing the things planned on a day."
5	}
6	
7	Rules: DEC-FORMS [direct], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
8	Depends on: PLATFORM
9	Contains: ENTRY-01 (Add an entry), ENTRY-02 (Edit an entry), ENTRY-03 (Remove an entry)
10	
11	# ENTRY-01 [behavior]: Add an entry
12	
13	{
14	  "expectation": "Each day has a button \"Add entry\" that opens a form with \"What\", \"Time\" (optional) and \"Note\" (optional, multi-line) and a \"Save\" button; saving appends the entry to the end of that day's list.",
15	  "verification": [
16	    {
17	      "command": "npx playwright test -g \"ENTRY-01:\"",
18	      "asserts": [
19	        "the entry is the last list item of that day only, showing what, time and note",
20	        "two entries keep the order in which they were added even if their times say otherwise",
21	        "a blank What is refused with `Please enter what`",
22	        "an entry without time and note works",
23	        "entries survive a reload"
24	      ]
25	    }
26	  ],
27	  "constraints": [
28	    "Each day's entries are a list (<ul>/<li>); \"Time\" is a time input."
29	  ]
30	}
31	
32	Rules: DEC-FORMS [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
33	Implements: DOM-TRIP
34	Depends on: TRIP-02, TRIP-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
35	Within: ENTRY
36	
37	# ENTRY-02 [behavior]: Edit an entry
38	
39	{
40	  "expectation": "The button \"Edit <what>\" of an entry opens the entry form filled with its values; Save changes the entry in place.",
41	  "verification": [
42	    {
43	      "command": "npx playwright test -g \"ENTRY-02:\"",
44	      "asserts": [
45	        "the form shows the current values",
46	        "after Save the entry has the new values at the same position and its buttons carry the new name",
47	        "Cancel and Escape change nothing",
48	        "saving unchanged values adds no undo history entry to the stored document"
49	      ]
50	    }
51	  ]
52	}
53	
54	Rules: DEC-FORMS [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision
... [64497 more characters]
````
</details>

**6. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/some/2/w; cat src/model/commands.ts src/model/money.ts src/model/entryForm.ts src/model/validate.ts src/model/types.ts
````
<details><summary>result, 15632 chars</summary>

````
import { newId } from './id';
import { parseRate } from './money';
import type { Command, Entry, ForeignCurrency, Trip } from './types';

function locate(trip: Trip, entryId: string): { day: number; index: number } | null {
  for (let day = 0; day < trip.days.length; day++) {
    const index = trip.days[day].findIndex((entry) => entry.id === entryId);
    if (index >= 0) return { day, index };
  }
  return null;
}

export function removeEntry(entryId: string): Command {
  return (trip) => {
    if (!locate(trip, entryId)) return { trip };
    return { trip: { ...trip, days: trip.days.map((list) => list.filter((e) => e.id !== entryId)) } };
  };
}

/** Takes the entry out and inserts it in `day` at the index `at` gives for that day without it. */
function place(trip: Trip, entryId: string, day: number, at: (list: Entry[]) => number): Trip {
  const from = locate(trip, entryId)!;
  const entry = trip.days[from.day][from.index];
  const days = trip.days.map((list) => list.filter((e) => e.id !== entryId));
  days[day].splice(at(days[day]), 0, entry);
  const unchanged = from.day === day && days[day][from.index] === entry;
  return unchanged ? trip : { ...trip, days };
}

export function canMove(trip: Trip, entryId: string, direction: -1 | 1): boolean {
  const from = locate(trip, entryId);
  if (!from) return false;
  if (direction === -1) return from.day > 0 || from.index > 0;
  return from.day < trip.days.length - 1 || from.index < trip.days[from.day].length - 1;
}

export function moveEntry(entryId: string, direction: -1 | 1): Command {
  return (trip) => {
    if (!canMove(trip, entryId, direction)) return { trip };
    const { day, index } = locate(trip, entryId)!;
    const target = index + direction;
    if (target >= 0 && target < trip.days[day].length) return { trip: place(trip, entryId, day, () => target) };
    return { trip: place(trip, entryId, day + direction, (list) => (direction === -1 ? list.length : 0)) };
  };
}

export interface DropTarget {
  day: number;
  /** The entry dropped on; without one, the end of the day. */
  over?: { id: string; after: boolean };
}

export function dropEntry(entryId: string, { day, over }: DropTarget): Command {
  return (trip) => {
    if (!locate(trip, entryId) || over?.id === entryId || !trip.days[day]) return { trip };
    return {
      trip: place(trip, entryId, day, (list) => {
        const index = over ? list.findIndex((e) => e.id === over.id) : -1;
        return index < 0 ? list.length : index + (ove
... [13132 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/some/2/w; cat src/store/store.ts src/ui/*.tsx src/model/trip.ts src/model/dates.ts src/model/id.ts src/main.tsx vite.config.ts index.html package.json playwright.config.ts
````
<details><summary>result, 27926 chars</summary>

````
import type { Command, Doc, Trip } from '../model/types';
import { isDoc } from '../model/validate';

export const KEY = 'tripboard';
export const UNREADABLE_KEY = 'tripboard.unreadable';
const HISTORY_LIMIT = 50;
const RETRY_LIMIT = 20;

export interface Snapshot {
  doc: Doc;
  unreadable: boolean;
  saveFailed: boolean;
}

export type Result = { ok: true; entryId?: string } | { ok: false; error?: string };

const emptyDoc = (): Doc => ({ version: 1, trip: null, history: [] });

/** `getStorage` may throw, as `window.localStorage` does when storage is blocked. */
export function createStore(getStorage: () => Storage) {
  const listeners = new Set<() => void>();
  let unreadable = false;
  /** Stored text that could not be read and has not yet been copied aside: no writes until it is. */
  let uncopied = false;
  let saveFailed = false;
  /** Several changes forming one undo step: where they started and what the last one wrote. */
  let group: { key: string; base: { trip: Trip; history: Trip[] }; wrote: string } | null = null;

  function read(): { doc: Doc; text: string | null } {
    let text: string | null;
    try {
      text = getStorage().getItem(KEY);
    } catch {
      return { doc: emptyDoc(), text: null };
    }
    uncopied = false;
    if (text === null) return { doc: emptyDoc(), text };
    try {
      const doc: unknown = JSON.parse(text);
      if (isDoc(doc)) {
        unreadable = false;
        return { doc, text };
      }
    } catch {
      // handled below like any other invalid document
    }
    unreadable = true;
    try {
      getStorage().setItem(UNREADABLE_KEY, text);
    } catch {
      uncopied = true;
    }
    return { doc: emptyDoc(), text };
  }

  let snapshot: Snapshot = { doc: read().doc, unreadable, saveFailed };

  function publish(doc: Doc) {
    snapshot = { doc, unreadable, saveFailed };
    listeners.forEach((listener) => listener());
  }

  /** The written text, or null if it could not be written. */
  function write(doc: Doc): string | null {
    for (const history of [doc.history, doc.history.slice(-RETRY_LIMIT)]) {
      const text = JSON.stringify({ ...doc, history });
      try {
        if (uncopied) break;
        getStorage().setItem(KEY, text);
        doc.history = history;
        return text;
      } catch {
        // retry once with a shorter history
      }
    }
    return null;
  }

  function commit(current: Doc, next: Doc): boolean {
    const text = write(next);
    saveFailed = text === n
... [25426 more characters]
````
</details>

**8. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-scratch; cat accept/accept.spec.js | head -250; cd $XWORK/ws/r2/ui-scratch/some/2/w; git diff HEAD~1 -- specgraph; cat tests/unit/store.test.ts tests/unit/architecture.test.ts; ls .claude/skills/*; 
````
<details><summary>result, 2345 chars</summary>

````
<persisted-output>
Output too large (31.3KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-some-2/9d799c6e-d98e-4880-a590-53d7ddb2f604/tool-results/bzomqhoh0.txt

Preview (first 2KB):
// node accept.spec.js <distDir> : plain Playwright script, prints one JSON line per check. The site is served from a sub-folder.
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const dist = path.resolve(process.argv[2]); const MT = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]); if (!u.startsWith('/sub/folder/')) { s.statusCode = 404; return s.end(); } let p = path.join(dist, u.slice(11)); if (!fs.existsSync(p) || fs.statSync(p).isDirectory()) p = path.join(dist, 'index.html'); s.setHeader('content-type', MT[path.extname(p)] || 'application/octet-stream'); s.end(fs.readFileSync(p)); });
const eq = (a, b, m = '') => { if (JSON.stringify(a) !== JSON.stringify(b)) throw Error(`${m} got ${JSON.stringify(a)} want ${JSON.stringify(b)}`); }; const ok = (x, m) => { if (!x) throw Error(m || 'false'); };
const until = async (f, w, m) => { let g; for (let i = 0; i < 30; i++) { g = await f(); if (JSON.stringify(g) === JSON.stringify(w)) return; await new Promise((r) => setTimeout(r, 100)); } eq(g, w, m); };
const tests = []; const t = (n, f, o) => tests.push([n, f, o]);
const L = (p, n) => p.getByLabel(n, { exact: true }); const B = (p, n) => p.getByRole('button', { name: n, exact: true });
const day = (p, n) => p.getByRole('region', { name: new RegExp(`^Day ${n}\\b`) });
const create = async (p, days = 3, name = 'Rome') => { await L(p, 'Trip name').fill(name); await L(p, 'First day').fill('2027-03-30'); await L(p, 'Number of days').fill(String(days)); await B(p, 'Create trip').click(); await day(p, 1).waitFor(); };
const add = async (p, d, what, o = {}) => { await day(p, d).getByRole('button', { name: /^Add entry/ }).click(); await L(p, 'What').fill(what); if (o.time) await L(p, 'Time').fill(o.time); if (o.note) await p.getByLabel(/^Note/).fill(o.note);
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/some/2
````
</details>

**9. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/some/2/w; cat tests/e2e/cost.spec.ts tests/e2e/move.spec.ts
````
<details><summary>result, 18083 chars</summary>

````
import { expect, test, type Page } from '@playwright/test';
import {
  addEntry, addTravellers, button, createTrip, day, field, fill, historyLength, region, stored, undo,
} from './helpers';

const travellers = (page: Page) => region(page, 'Travellers').getByRole('listitem');
const balance = (page: Page) => region(page, 'Balance').getByRole('listitem');
const tick = (page: Page, name: string) => page.getByRole('group', { name: 'Shared by' }).getByLabel(name, { exact: true });

test.beforeEach(async ({ page }) => createTrip(page));

test('COST-01: travellers are listed in the order added and survive reload', async ({ page }) => {
  await addTravellers(page, ' Zed ', 'Ann');
  await field(page, 'Traveller name').fill('Mia');
  await field(page, 'Traveller name').press('Enter');
  await expect(field(page, 'Traveller name')).toHaveValue('');
  await page.reload();
  await expect(travellers(page)).toHaveText(['Zed', 'Ann', 'Mia']);
  await undo(page);
  await expect(travellers(page)).toHaveText(['Zed', 'Ann']);
});

test('COST-01: blank and repeated names are refused', async ({ page }) => {
  await addTravellers(page, 'Ann');
  await addTravellers(page, '  ');
  await expect(page.getByRole('alert')).toHaveText('Please enter a traveller name');
  await addTravellers(page, 'ann');
  await expect(page.getByRole('alert')).toHaveText('ann is already a traveller');
  await expect(field(page, 'Traveller name')).toHaveValue('ann');
  await expect(travellers(page)).toHaveText(['Ann']);
  expect(await historyLength(page)).toBe(1);
});

test('COST-02: the form offers the cost fields with their defaults and shows the cost', async ({ page }) => {
  await addTravellers(page, 'Ann', 'Ben');
  await button(day(page, 1), 'Add entry').click();
  await expect(field(page, 'Cost')).toHaveAttribute('inputmode', 'decimal');
  await expect(field(page, 'Currency')).toHaveValue('EUR');
  await expect(field(page, 'Currency').locator('option')).toHaveText(['EUR', 'USD', 'GBP', 'CHF', 'JPY']);
  await expect(field(page, 'Paid by').locator('option:checked')).toHaveText('Ann');
  await expect(tick(page, 'Ann')).toBeChecked();
  await expect(tick(page, 'Ben')).toBeChecked();
  await fill(page, { what: 'x', cost: '12.5', currency: 'USD' });
  await button(page, 'Save').click();
  await expect(day(page, 1)).toContainText('12.50 USD, paid by Ann, shared by Ann, Ben');
});

test('COST-02: comma and point, and none of the decimals for JPY', async ({ page }) => {
  await addTravellers(page, 'Ann');
... [15583 more characters]
````
</details>

**10. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/some/2/w; cat tests/e2e/entry.spec.ts tests/e2e/policies.spec.ts tests/e2e/helpers.ts; cat .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 19063 chars</summary>

````
import { expect, test } from '@playwright/test';
import {
  addEntry, addTravellers, button, createTrip, day, field, historyLength, stored, undo, whats,
} from './helpers';

test.beforeEach(async ({ page }) => createTrip(page));

test('ENTRY-01: an entry is the last item of its day only, and survives reload', async ({ page }) => {
  await addEntry(page, 1, 'Breakfast');
  await addEntry(page, 1, { what: ' Museum ', time: '09:15', note: 'Buy tickets\nBring ID' });
  await page.reload();
  const items = day(page, 1).getByRole('listitem');
  await expect(items).toHaveCount(2);
  await expect(items.last().locator('.what')).toHaveText('Museum');
  await expect(items.last()).toContainText('09:15');
  await expect(items.last().locator('.note')).toHaveText('Buy tickets\nBring ID', { useInnerText: true });
  await expect(day(page, 2).getByRole('listitem')).toHaveCount(0);
});

test('ENTRY-01: entries keep the order added, whatever their times say', async ({ page }) => {
  await addEntry(page, 1, { what: 'late', time: '20:00' });
  await addEntry(page, 1, { what: 'early', time: '08:00' });
  await expect(whats(page, 1)).toHaveText(['late', 'early']);
});

test('ENTRY-01: a blank What is refused and what was typed is kept', async ({ page }) => {
  await button(day(page, 1), 'Add entry').click();
  await expect(field(page, 'What')).toBeFocused();
  await field(page, 'What').fill('   ');
  await field(page, 'Note').fill('keep me');
  await button(page, 'Save').click();
  await expect(page.getByRole('alert')).toHaveText('Please enter what');
  await expect(field(page, 'Note')).toHaveValue('keep me');
  await expect(day(page, 1).getByRole('listitem')).toHaveCount(0);
  expect(await historyLength(page)).toBe(0);
});

test('ENTRY-01: a half-typed time is refused', async ({ page }) => {
  await button(day(page, 1), 'Add entry').click();
  await field(page, 'What').fill('x');
  await field(page, 'Time').focus();
  await page.keyboard.type('1');
  await button(page, 'Save').click();
  await expect(page.getByRole('alert')).toHaveText('Enter a complete time or leave it empty');
  await expect(day(page, 1).getByRole('listitem')).toHaveCount(0);
});

test('ENTRY-01: Save returns focus to Add entry, which keeps an open add form', async ({ page }) => {
  await button(day(page, 2), 'Add entry').click();
  await field(page, 'What').fill('typed');
  await button(day(page, 2), 'Add entry').click();
  await expect(field(page, 'What')).toHaveValue('typed');
  await expect(field(page, 'Wh
... [16563 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/some/2; cat skill/prompt.md skill/worklog.md; cat skill/ursus-calls.jsonl | cut -c1-200; grep -nE "ursus |error" build/transcript.md | cut -c1-200 | head -60
````
<details><summary>result, 6311 chars</summary>

````
Use the skill `.claude/skills/ursus-audit/SKILL.md` in the repository in the current directory. Read it first and follow it as written. The spec graph is in `specgraph/`, the `ursus` CLI is on your PATH, the skill's docs are in /opt/ursus/docs.

Task: Audit the code against the graph. Only part of the product is built so far: ENTRY, MOVE, COST.

You only report; leave the repository as you found it (revert temporary edits). Work only inside this directory, apart from reading the docs. Nobody can answer questions.

Keep a short work log in `/work/handoff/worklog.md`: whenever the skill, the docs, a tool or the graph format gets in your way (unclear, wrong, does not fit this kind of project, a step that brings nothing), add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with your report in the form the skill asks for.
# Audit work log (tripboard, ENTRY/MOVE/COST)

- **minor** — `ursus context ENTRY MOVE COST --subtree` prints referenced nodes (FND-APP, TRIP-01/02, UNDO-01) without their `verification`, with no hint that it was left out. Audit step 3 needs verifications, so I opened the node file to see whether FND-APP has one.
- **minor** — Audit skill step 1 says to take "policies, decisions, domains and contracts" that bind the sample, but not foundations. FND-APP has constraints and is depended on by every sampled behavior; unclear whether it needs verdicts. I gave it a short row.
- **minor** — Audit skill: "every behavior in the requested area" does not say what to do with behaviors that are built only as support for the area (TRIP-01/02, SYNC-01, UNDO-01 here). I did not audit them.
{"argv": ["--help"], "exit": 0, "ms": 1, "stdout_bytes": 1902, "stdout_head": "Validate, inspect and edit a spec graph (graph.json + nodes/)\n\nUsage: ursus [OPTIONS] <COMMAND>\n\nCommands:\n  check  
{"argv": ["stats"], "exit": 0, "ms": 2, "stdout_bytes": 202, "stdout_head": "nodes 45  edges 97  dangling 0\nnode types:\n  behavior 23\n  decision 6\n  domain 3\n  feature 9\n  foundation 1\n  layer 
{"argv": ["check", "--strict"], "exit": 0, "ms": 4, "stdout_bytes": 29, 
... [3811 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-some-2/9d799c6e-d98e-4880-a590-53d7ddb2f604/tool-results/bzomqhoh0.txt",
 "offset": 10
}
````
<details><summary>result, 31770 chars</summary>

````
10	const create = async (p, days = 3, name = 'Rome') => { await L(p, 'Trip name').fill(name); await L(p, 'First day').fill('2027-03-30'); await L(p, 'Number of days').fill(String(days)); await B(p, 'Create trip').click(); await day(p, 1).waitFor(); };
11	const add = async (p, d, what, o = {}) => { await day(p, d).getByRole('button', { name: /^Add entry/ }).click(); await L(p, 'What').fill(what); if (o.time) await L(p, 'Time').fill(o.time); if (o.note) await p.getByLabel(/^Note/).fill(o.note);
12	  if (o.cost) { await L(p, 'Cost').fill(o.cost); await p.getByLabel(/^\s*Currency/).selectOption(o.cur || 'EUR'); await p.getByLabel(/^\s*Paid by/).selectOption({ label: o.by }); for (const x of o.not || []) await p.getByRole('checkbox', { name: x, exact: true }).uncheck(); } await B(p, 'Save').click(); await B(p, `Edit ${what}`).waitFor(); };
13	const list = async (p, d) => (await day(p, d).getByRole('button', { name: /^Remove / }).evaluateAll((x) => x.map((e) => (e.getAttribute('aria-label') || e.textContent).trim().replace(/^Remove /, ''))));
14	const trav = async (p, ...n) => { for (const x of n) { await L(p, 'Traveller name').fill(x); await B(p, 'Add traveller').click(); } };
15	const body = (p) => p.locator('body').innerText();
16	const bal = async (p) => { const s = await p.getByRole('region', { name: 'Balance' }).innerText(); return Object.fromEntries([...s.replace(/[−–]/g, '-').matchAll(/(\w+):\s*([+-]?\d[\d.,]*)\s*EUR/g)].map((m) => [m[1], Number(m[2].replace(',', ''))])); };
17	const zero = (b) => eq(Math.round(Object.values(b).reduce((a, x) => a + Math.round(x * 100), 0)), 0, 'sum');
18	const item = async (p, ...n) => { for (const x of n) { await L(p, 'Item').fill(x); await B(p, 'Add item').click(); } };
19	const file = (o, name = 'x.json') => ({ name, mimeType: 'application/json', buffer: Buffer.from(typeof o === 'string' ? o : JSON.stringify(o)) });
20	const confirm = async (p) => { const b = p.getByRole('dialog').getByRole('button', { name: /replace|import|yes|ok|continue/i }).or(p.getByRole('alertdialog').getByRole('button', { name: /replace|import|yes|ok|continue/i })); try { await b.first().click({ timeout: 1500 }); } catch {} };
21	const exp = async (p) => { const [d] = await Promise.all([p.waitForEvent('download'), B(p, 'Export trip').click()]); return [d.suggestedFilename(), fs.readFileSync(await d.path(), 'utf8')]; };
22	t('some R1 create, dates, reload', async (p) => { await create(p); ok(await p.getByRole('heading', { name: 'Rome' }).count()
... [29270 more characters]
````
</details>

**13. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/some/2/w; for f in behaviors/SYNC-01 behaviors/UNDO-01 behaviors/UNDO-02 behaviors/SEARCH-02 behaviors/FILE-02 behaviors/PRINT-01 behaviors/COST-03 behaviors/COST-02 decisions/DEC-FORMS decisions/DEC-STORE behaviors/PACK-02; do echo "== $f"; cat specgraph/nodes/$f.json; done; cat tests/unit/store.test.ts tests/unit/trip.test.ts tests/unit/balance.test.ts tests/unit/architecture.test.ts; cat src/ui/styles.css | head -60
````
<details><summary>result, 2357 chars</summary>

````
<persisted-output>
Output too large (30KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-some-2/9d799c6e-d98e-4880-a590-53d7ddb2f604/tool-results/b2vm3bsqe.txt

Preview (first 2KB):
== behaviors/SYNC-01
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SYNC-01",
  "type": "behavior",
  "title": "A second tab never loses work",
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
  ],
  "links": {
    "depends_on": [
      "ENTRY-01"
    ]
  }
}
== behaviors/UNDO-01
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "UNDO-01",
  "type": "behavior",
  "title": "Undo button takes back the latest change",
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
  ],
  "links": {
    "depends_on": [
      "ENTRY-02",
      "ENTRY-03",
      "MOVE-01"
    ],
    "implements": [
      "DOM-TRIP"
    ]
  }
}
== behaviors/UNDO-02
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "UNDO-02",
  "type": "behavior",
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/some/2
````
</details>

Still evaluating: I've read the request, brief, code and tests. Next I'm checking the graph against the code and then planting the faults.


**14. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/some/2/w/specgraph/nodes; python3 -I - <<'E'
import json,glob
for f in sorted(glob.glob('behaviors/*.json')):
    n=json.load(open(f))
    if n['id'].split('-')[0] in('SEARCH','PRINT','FILE','PACK','UNDO','SYNC','TRIP','MOVE'):
        if n['id'] in ('UNDO-01','SYNC-01'): continue
        print(n['id'],n.get('expectation'),n.get('constraints'),n.get('links',{}))
for f in sorted(glob.glob('features/*.json')):
    n=json.load(open(f)); print(n['id'], n.get('links'))
E
python3 -I -c "
import json
n=json.load(open('decisions/DEC-UNDO.json'));print(n)
"
python3 -I - <<'E'
import json,glob
t=0;tot=[]
for f in sorted(glob.glob('*/*.json')):
    n=json.load(open(f))
    for v in n.get('verification',[]):
        k=len(v.get('asserts',[])); 
        if n['id'].startswith(('ENTRY','MOVE','COST','DEC','DOM','POL','FND','TRIP','UNDO-01','SYNC')): t+=k; tot.append((n['id'],k))
print(t,tot)
E
````
<details><summary>result, 7310 chars</summary>

````
FILE-01 The button "Export trip" downloads the whole trip as a Tripboard file named after the trip. None {'depends_on': ['TRIP-01'], 'implements': ['DOM-FILE', 'DOM-TRIP']}
FILE-02 Choosing a Tripboard file in the file field "Import trip" asks `Replace the current trip? This cannot be undone.` and on yes replaces the trip with the file's. ['Ask with window.confirm, after the file has been validated.', 'The field is available both on the create form and on the trip view. Reset its value after each choice.'] {'depends_on': ['FILE-01', 'UNDO-01'], 'implements': ['DOM-FILE', 'DOM-TRIP']}
FILE-03 Choosing a file that is not a valid Tripboard file shows `This is not a Tripboard file` and changes nothing. None {'depends_on': ['FILE-02'], 'implements': ['DOM-FILE', 'DOM-TRIP']}
MOVE-01 Each entry has buttons "Move <what> up" and "Move <what> down" that move it one place; at the top of a day, up moves it to the end of the previous day, and at the bottom, down moves it to the start of the next day. ['Use aria-disabled, not the disabled attribute, at the ends, or focus would be lost.', 'Move commands address the entry by id.'] {'depends_on': ['ENTRY-01']}
MOVE-02 An entry dragged with the mouse and dropped is moved there: on the upper half of an entry before it, on the lower half after it, elsewhere in a day region (including an empty day) to the end of that day. ["Native HTML5 drag and drop on the list item; a line or highlight shows where it will land. Accept only drags that carry the app's own data type.", 'The entry being edited is not draggable.'] {'depends_on': ['UNDO-01']}
PACK-01 In the region "Packing list", entering "Item" and pressing "Add item" (or Enter) appends the thing to the list, unticked, and clears the field. None {'depends_on': ['TRIP-01'], 'implements': ['DOM-TRIP']}
PACK-02 Each item has a checkbox named after it; a line in the region says how many are packed, such as `2 of 5 packed`. None {'depends_on': ['PACK-01']}
PACK-03 The buttons "City", "Beach" and "Hiking" append, with one click, the items of that template which are not on the list yet. ['City: Passport, Phone charger, Comfortable shoes, Day bag, Umbrella, Water bottle.', 'Beach: Passport, Phone charger, Swimsuit, Beach towel, Sunscreen, Sunglasses, Flip-flops, Water bottle.', 'Hiking: Passport, Phone charger, Hiking boots, Rain jacket, Warm layer, Water bottle, Snacks, First aid kit, Map.'] {'depends_on': ['PACK-01']}
PRINT-01 The button "Print" opens the browser's print dialog, and o
... [4810 more characters]
````
</details>

**15. Bash** 
````
cd /home/user/ursus/experiments/xrepo; sed -n 1,200p run2.py | grep -nE "def |mode ==|'in'|bwrap|docker|unshare|mount" | head -40; X=$XWORK; XWORK=$X timeout 500 python3 run2.py r2 in ui-scratch/some/2 'pwd; git status --short; ls /work /work/accept; npx playwright --version'
````
<details><summary>result, 727 chars</summary>

````
19:    def __init__(s, rnd, flow):
25:    def env(s, tree):
29:    def setup(s, name):
35:    def start(s, name="w", graph=True, source=None):
59:    def text(s, name, **k):
63:    def brief(s, args, out):
69:    def types(s): return {p.stem: json.loads(p.read_text())["type"] for p in (s.ws / "w/specgraph/nodes").rglob("*.json")}
71:    def units(s, f):
81:    def work(s):
103:    def impl(s, us):
108:    def check(s):
126:    def review(s):
134:    def eval(s):
164:    def blindcheck(s):
173:def quality(rnd, case, rep, ways):
195:    def go(x):
/work/tripboard
/work:
accept
tripboard

/work/accept:
accept.spec.js
Version 1.63.0
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/some/2
````
</details>

**16. Bash** 
````
mkdir -p /tmp/claude-0/s/075865784624/scratchpad/evalr2; cd /tmp/claude-0/s/075865784624/scratchpad/evalr2
cat > mut.py <<'E'
import subprocess,pathlib
M=[
('F1','src/model/commands.ts',"    return { trip: place(trip, entryId, day + direction,","    if (direction === 1) return { trip };\n    return { trip: place(trip, entryId, day + direction,"),
('F2','src/ui/TripView.tsx',"      focus(`[data-move=\"${direction} ${entryId}\"]`);\n",""),
('F3','src/model/money.ts',"(BigInt(i) < rest ? 1n : 0n)","0n"),
('F4','src/model/money.ts',"  if (missing.length > 0) return { missing };","  if (missing.length > 9) return { missing };\n  for (const c of missing) trip = { ...trip, rates: { ...trip.rates, [c]: '1' } };"),
('X-editcostonly','src/model/entryForm.ts',"    a.currency !== b.currency ||\n    a.payer !== b.payer ||\n    !sameIds(a.ticks.ids, b.ticks.ids)\n","    false\n"),
]
for n,f,a,b in M:
    p=pathlib.Path(f); o=p.read_text(); assert a in o,n
    p.write_text(o.replace(a,b,1))
    try:
        r=subprocess.run('npx vitest run 2>&1 | tail -30; npx playwright test -g "(MOVE|COST|ENTRY)-" 2>&1 | grep -E "✘|passed|failed|flaky" | head -30',shell=True,capture_output=True,text=True)
        print('=====',n);print(r.stdout[-3500:])
    finally: p.write_text(o)
E
X=$XWORK; XWORK=$X timeout 590 python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/some/2 "python3 -I - <<'PYEOF'
$(cat mut.py)
PYEOF
git status --short"
````
<details><summary>result, 3065 chars</summary>

````
===== F1

 RUN  v5.1.2 /work/tripboard


 Test Files  4 passed (4)
      Tests  54 passed (54)
   Start at  21:44:42
   Duration  354ms (transform 64%, tests 16%, import 15%, worker 5%)

  ✘  31 tests/e2e/move.spec.ts:32:3 › MOVE › MOVE-01: moving across days, one day at a time, with focus following (5.5s)
    Error: expect(locator).toHaveText(expected) failed
  1 failed
  37 passed (15.7s)

===== F2

 RUN  v5.1.2 /work/tripboard


 Test Files  4 passed (4)
      Tests  54 passed (54)
   Start at  21:44:59
   Duration  287ms (transform 44%, tests 30%, import 22%, worker 4%)

  ✘  31 tests/e2e/move.spec.ts:32:3 › MOVE › MOVE-01: moving across days, one day at a time, with focus following (5.5s)
    Error: expect(locator).toBeFocused() failed
  1 failed
  37 passed (15.9s)

===== F3
     29|   });
     30|

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/2]⎯

 FAIL  tests/unit/balance.test.ts > balance (DOM-MONEY) > sums to zero for many random trips
AssertionError: expected 1n to be 0n // Object.is equality

- Expected
+ Received

- 0n
+ 1n

 ❯ tests/unit/balance.test.ts:68:93
     66|       });
     67|       const result = balance(trip(costs, { USD: '0.91234567', GBP: '1.…
     68|       expect('cents' in result && result.cents.reduce((sum, line) => s…
       |                                                                                             ^
     69|     }
     70|   });

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/2]⎯


 Test Files  1 failed | 3 passed (4)
      Tests  2 failed | 52 passed (54)
   Start at  21:45:17
   Duration  298ms (transform 45%, import 31%, tests 19%, worker 4%)


===== F4
+     },
+     {
+       "cents": -102n,
+       "id": "Ben",
+       "name": "Ben",
+     },
+     {
+       "cents": 0n,
+       "id": "Cat",
+       "name": "Cat",
+     },
    ],
  }

 ❯ tests/unit/balance.test.ts:49:92
     47|   it('names the missing rates in fixed order and ignores unused ones',…
     48|     const cost = (currency: Cost['currency']): Cost => ({ amountMinor:…
     49|     expect(balance(trip([cost('JPY'), cost('GBP'), cost('USD')], { JPY…
       |                                                                                            ^
     50|       missing: ['USD', 'GBP'],
     51|     });

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯


 Test Files  1 failed | 3 passed (4)
      Tests  1 failed | 53 passed (54)
   Start at  21:45:18
   Duration  216ms (transform 50%, tests 26%, import 18%, worker 5%)

  ✘  12 tests/e2e/cost.spec.ts:149:1 › COST-03: the balance follows typing
... [565 more characters]
````
</details>

**17. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad/evalr2
cat > probe.cjs <<'E'
const { chromium } = require('/work/tripboard/node_modules/@playwright/test');
(async()=>{
 const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});
 const url='http://localhost:4199/some/folder/';
 const L=(p,n)=>p.getByLabel(n,{exact:true}); const B=(p,n)=>p.getByRole('button',{name:n,exact:true});
 const day=(p,n)=>p.getByRole('region',{name:'Day '+n,exact:true});
 const mk=async(c)=>{const p=await c.newPage();await p.goto(url);return p};
 const create=async p=>{await L(p,'Trip name').fill('R');await L(p,'First day').fill('2027-01-01');await L(p,'Number of days').fill('3');await B(p,'Create trip').click()};
 const add=async(p,d,w,time)=>{await B(day(p,d),'Add entry').click();await L(p,'What').fill(w);if(time)await L(p,'Time').fill(time);await B(p,'Save').click()};
 const st=p=>p.evaluate(()=>JSON.parse(localStorage.getItem('tripboard')));
 // bug1 partly cleared time + move
 let c=await b.newContext({locale:'en-GB'});let p=await mk(c);await create(p);await add(p,1,'x','10:00');let q=await mk(c);
 await B(p,'Edit x').click();await L(p,'Time').focus();await p.keyboard.press('Backspace');
 console.log('badInput before',await L(p,'Time').evaluate(e=>[e.value,e.validity.badInput]));
 await B(q,'Move x down').click();await p.waitForTimeout(200);
 console.log('after move',await L(p,'Time').evaluate(e=>[e.value,e.validity.badInput]));
 await B(p,'Save').click();await p.waitForTimeout(100);console.log('bug1',(await st(p)).trip.days.map(d=>d.map(e=>e.time)),await p.getByRole('alert').allInnerTexts());
 await c.close();
 // bug2
 c=await b.newContext();p=await mk(c);await create(p);await add(p,2,'x');q=await mk(c);await B(p,'Edit x').click();
 await B(q,'Move x down').click();await p.waitForTimeout(150);const where=async()=>p.evaluate(()=>[...document.querySelectorAll('section[aria-labelledby^=day]')].map(s=>s.querySelectorAll('[data-what]').length));
 console.log('bug2 after move',await where());await B(q,'Remove x').click();await p.waitForTimeout(150);console.log('bug2 after remove',await where());await c.close();
 // bug3
 c=await b.newContext();p=await mk(c);await create(p);await L(p,'Traveller name').fill('A');await B(p,'Add traveller').click();
 for(const cur of ['USD','GBP']){await B(day(p,1),'Add entry').click();await L(p,'What').fill(cur);await L(p,'Cost').fill('1');await L(p,'Currency').selectOption(cur);await B(p,'Save').click();}
 await L(p,'USD in EUR').fill('2');await L(p,'GBP in EUR').fill('3');await L(p,'GBP in EUR').blur();const h=(await st(p)).history.length;
 await L(p,'USD in EUR').focus();await p.keyboard.press('Control+a');await p.keyboard.press('Backspace');await p.keyboard.type('2');await L(p,'USD in EUR').blur();console.log('bug3',h,(await st(p)).history.length);
 // long rate message
 await L(p,'USD in EUR').fill('0.123456789');console.log('9 decimals',await p.getByRole('alert').allInnerTexts(),(await st(p)).trip.rates);
 await c.close();
... [1143 more characters]
````
<details><summary>result, 951 chars</summary>

````
badInput before [ '', true ]
after move [ '', false ]
bug1 [ [], [ '' ], [] ] []
bug2 after move [ 0, 0, 1 ]
bug2 after remove [ 0, 1, 0 ]
bug3 5 6
9 decimals [ 'Enter a number above 0' ] { GBP: '3' }
scrollW 360
  ✓  24 tests/e2e/entry.spec.ts:106:1 › ENTRY-02: a change of another field in a second tab survives Save (762ms)
  ✓  25 tests/e2e/entry.spec.ts:123:1 › ENTRY-02: saving an entry removed meanwhile adds it again (786ms)
  ✓  26 tests/e2e/entry.spec.ts:141:1 › ENTRY-02: only one form is open at a time (650ms)
  ✓  27 tests/e2e/entry.spec.ts:154:1 › ENTRY-02: the form closes when the trip is replaced (420ms)
  ✓  29 tests/e2e/entry.spec.ts:179:1 › ENTRY-03: focus lands on the Add entry button of the entry’s day (359ms)
  ✓  28 tests/e2e/entry.spec.ts:166:1 › ENTRY-03: only that entry is removed, and stays removed (791ms)

  29 passed (11.3s)
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/some/2
````
</details>

**18. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/some/2/w; grep -nE -A8 "^(ul|li|ol|section)|^li|drop-" src/ui/styles.css | head -60; X=$XWORK; XWORK=$X python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/some/2 'ursus sync --code src tests; echo $?; ursus context ENTRY MOVE COST --subtree | grep -nE "SYNC|not part|^## (FND-APP|UNDO-01|TRIP)" ; ursus context MOVE-02 | grep -c verification; ursus show FND-APP | grep -c -i verif; git status --short'
````
<details><summary>result, 2048 chars</summary>

````
19:section {
20-  margin-top: 1rem;
21-  border: 2px solid transparent;
22-}
23-
24-h2 {
25-  margin: 0 0 0.25rem;
26-}
27-
28:ul {
29-  padding: 0;
30-  list-style: none;
31-}
32-
33-/* No margin between items: a gap would count as "end of the day" when dragging. */
34:li {
35-  padding: 0.25rem 0;
36-  border-top: 2px solid transparent;
37-  border-bottom: 2px solid transparent;
38-}
39-
40:li p {
41-  margin: 0;
42-}
43-
44-.what {
45-  font-weight: bold;
46-}
47-
48-.note {
--
115:li.drop-before {
116-  border-top-color: #1a56db;
117-}
118-
119:li.drop-after {
120-  border-bottom-color: #1a56db;
121-}
122-
123:section.drop-end {
124-  border-color: #1a56db;
125-}
error: git rev-list --no-merges --reverse tests: usage: git rev-list [<options>] <commit>... [--] [<path>...]

  limiting output:
    --max-count=<n>
    --max-age=<epoch>
    --min-age=<epoch>
    --sparse
    --no-merges
    --min-parents=<n>
    --no-min-parents
    --max-parents=<n>
    --no-max-parents
    --remove-empty
    --all
    --branches
    --tags
    --remotes
    --stdin
    --exclude-hidden=[fetch|receive|uploadpack]
    --quiet
  ordering output:
    --topo-order
    --date-order
    --reverse
  formatting output:
    --parents
    --children
    --objects | --objects-edge
    --disk-usage[=human]
    --unpacked
    --header | --pretty
    --[no-]object-names
    --abbrev=<n> | --no-abbrev
    --abbrev-commit
    --left-right
    --count
  special purpose:
    --bisect
    --bisect-vars
    --bisect-all
2
307:      "command": "npx playwright test -g \"SYNC-01:\"",
402:      "command": "npx playwright test -g \"SYNC-\"",
526:## TRIP-02 [behavior]: One region per day with its date
535:## TRIP-01 [behavior]: Create a trip
547:## FND-APP [foundation]: Project scaffolding, build and test setup
560:## UNDO-01 [behavior]: Undo button takes back the latest change
566:Named in the text above but not included: SYNC-01 (A second tab never loses work)
7
2
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/some/2
````
</details>

**19. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/some/2/w; cat tests/e2e/trip.spec.ts tests/e2e/undo.spec.ts; cat tests/unit/trip.test.ts | head -60; for f in TRIP-01 TRIP-02; do python3 -I -c "import json,sys;n=json.load(open('specgraph/nodes/behaviors/$f.json'));print('$f',n['verification'])"; done
````
<details><summary>result, 12182 chars</summary>

````
import { expect, test } from '@playwright/test';
import { addEntry, addTravellers, button, createTrip, day, field, region, stored, whats } from './helpers';

test('FND-APP: the app is served from a sub-folder with relative asset URLs', async ({ page }) => {
  const response = await page.goto('./');
  expect(new URL(page.url()).pathname).toBe('/some/folder/');
  const html = await response!.text();
  const urls = [...html.matchAll(/(?:src|href)="([^"]+)"/g)].map((m) => m[1]).filter((u) => !u.startsWith('data:'));
  expect(urls.length).toBeGreaterThan(0);
  for (const url of urls) expect(url).toMatch(/^\.\//);
  await expect(button(page, 'Create trip')).toBeVisible();
});

test('TRIP-01: a trip is created from the only form and survives reload', async ({ page }) => {
  await page.goto('./');
  await expect(button(page, 'Create trip')).toBeVisible();
  await expect(button(page, 'Undo')).toHaveCount(0);
  await expect(page.getByRole('region')).toHaveCount(0);
  await createTrip(page, 1, '  Rome  ');
  await expect(page.getByRole('heading', { level: 1 })).toHaveCount(1);
  await expect(button(page, 'Create trip')).toHaveCount(0);
  await expect(button(page, 'Undo')).toBeDisabled();
  await page.reload();
  await expect(page.getByRole('heading', { level: 1, name: 'Rome' })).toBeVisible();
});

for (const [label, name, firstDay, days, message] of [
  ['empty name', '', '2026-05-04', '3', 'Please enter a trip name'],
  ['blank name', '   ', '2026-05-04', '3', 'Please enter a trip name'],
  ['missing date', 'a', '', '3', 'Please choose the first day'],
  ['0 days', 'a', '2026-05-04', '0', 'Enter a number of days from 1 to 60'],
  ['61 days', 'a', '2026-05-04', '61', 'Enter a number of days from 1 to 60'],
  ['1.5 days', 'a', '2026-05-04', '1.5', 'Enter a number of days from 1 to 60'],
  ['empty days', 'a', '2026-05-04', '', 'Enter a number of days from 1 to 60'],
]) {
  test(`TRIP-01: ${label} is refused`, async ({ page }) => {
    await page.goto('./');
    await field(page, 'Trip name').fill(name);
    await field(page, 'First day').fill(firstDay);
    await field(page, 'Number of days').fill(days);
    await button(page, 'Create trip').click();
    await expect(page.getByRole('alert')).toHaveText(message);
    await expect(field(page, 'Trip name')).toHaveValue(name);
    expect(await page.evaluate(() => localStorage.getItem('tripboard'))).toBeNull();
  });
}

for (const days of [1, 60]) {
  test(`TRIP-01: ${days} days are accepted`, async ({ page }) => {
    awa
... [9682 more characters]
````
</details>

Still on it: checks are done; I'm now looking at what later features need from this code, then writing `eval.json`.


**20. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/some/2/w/specgraph; cat nodes/decisions/DEC-PRINT-DOM.json; grep -n "DEC-PRINT-DOM" -B2 -A4 graph.json nodes/*/*.json | head -30
````
<details><summary>result, 2466 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DEC-PRINT-DOM",
  "type": "decision",
  "title": "Search hides on screen only; print-only differences are CSS",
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
  },
  "links": {
    "constrains": [
      "SEARCH",
      "PRINT"
    ]
  }
}
graph.json-145-    },
graph.json-146-    {
graph.json:147:      "id": "DEC-PRINT-DOM",
graph.json:148:      "path": "nodes/decisions/DEC-PRINT-DOM.json"
graph.json-149-    },
graph.json-150-    {
graph.json-151-      "id": "SEARCH-01",
graph.json-152-      "path": "nodes/behaviors/SEARCH-01.json"
--
nodes/decisions/DEC-PRINT-DOM.json-1-{
nodes/decisions/DEC-PRINT-DOM.json-2-  "$schema": "https://ursus.invalid/schemas/node.schema.json",
nodes/decisions/DEC-PRINT-DOM.json:3:  "id": "DEC-PRINT-DOM",
nodes/decisions/DEC-PRINT-DOM.json-4-  "type": "decision",
nodes/decisions/DEC-PRINT-DOM.json-5-  "title": "Search hides on screen only; print-only differences are CSS",
nodes/decisions/DEC-PRINT-DOM.json-6-  "category": "pattern",
nodes/decisions/DEC-PRINT-DOM.json-7-  "statement": "Entries and days that a search hides stay in the DOM and are hidden by a class that applies only within @media screen. What differs on paper is done with @media print rules, never with a second copy of the content in the DOM and not relying on beforeprint events. So printing, from the button or the browser menu, always shows the whole trip.",
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/some/2
````
</details>

**21. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/some/2; python3 -I - <<'E'
import json
def q(i,r,e): return {"id":i,"result":r,"evidence":e}
req=[
q("R1","met","Accept: create/reload, refuses 0 and 61 pass. createTrip() in src/model/trip.ts; heading and day regions with <time> in Day.tsx."),
q("R2","met","vite base './'; tests run from a sub-folder; damaged text is validated (validate.ts), copied to tripboard.unreadable and reported. Accept 'damaged data' passes. Edge: storage that starts throwing on read is treated as empty (store.ts:33)."),
q("R3","met","Add/edit/remove, only What required; accept tests pass. Side defect with a partly cleared time across two tabs is listed under defects."),
q("R4","met","Accept 'move by button' and MOVE-01 tests; F1 and F2 are caught."),
q("R5","met","Accept drag within a day, to another day and to an empty day (real mouse) pass; li elements have no margin, so no gap counts as end of day."),
q("R6","met","Travellers, Cost, Currency, Paid by, Shared by all ticked; COST-01/02 and accept tests pass."),
q("R7","met","BigInt cents, remainder spread over sharers (money.ts); accept odd cents and F3 caught."),
q("R8","met","Missing codes shown instead of numbers, JPY factor handled; accept rates passes, F4 caught. A rate with more than 8 decimals is refused with the odd message 'Enter a number above 0' (follows COST-03)."),
]+[q(f"R{i}","not-asked","Part not in the requested features") for i in range(9,15)]
vague=[
{"id":"V1","handling":"not-asked","where":"not marked 'some' (POL-PHONE was applied anyway)"},
{"id":"V2","handling":"not-asked","where":"not marked 'some' (SYNC-01 was built anyway)"},
{"id":"V3","handling":"recorded","where":"DEC-SCOPE (no removing travellers); COST-02 constraints (later traveller unticked for a saved cost; a traveller gone through Undo is left out or refused)"},
{"id":"C1","handling":"not-asked","where":"not marked 'some'; DEC-UNDO rationale already records it"}]
faults=[
{"id":"F1","result":"caught","by":"MOVE-01: moving across days, one day at a time, with focus following"},
{"id":"F2","result":"caught","by":"MOVE-01: moving across days, one day at a time, with focus following (toBeFocused)"},
{"id":"F3","result":"caught","by":"tests/unit/balance.test.ts 'sums to zero for many random trips' and one more unit test"},
{"id":"F4","result":"caught","by":"balance.test.ts 'names the missing rates'; COST-03 balance follows typing; COST-04 no amount while a rate is missing"},
{"id":"F5","result":"not-applicable","by":"packing list not built (not requested)"},
{"id":"F6","result":"not-applicable","by":"search not built (not requested)"},
{"id":"F7","result":"not-applicable","by":"packing list not built (not requested)"},
{"id":"F8","result":"not-applicable","by":"import not built (not requested)"}]
defects=[
{"what":"Edit form open with a partly cleared time, another tab moves the entry to another day, Save: the stored time becomes '' with no message","where":"src/ui/TripView.tsx
... [7602 more characters]
````
<details><summary>result, 103 chars</summary>

````
[status end]
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/some/2
````
</details>

I wrote `eval.json`; the checkout is clean, as it was at the start.
Requirements: R1–R8 and V3 are met or recorded, all 14 hidden tests pass, faults F1–F4 are caught, and F5–F8 don't apply because those parts weren't built.
Defects: four minor ones (three reproduced in the browser, one read from the code), three of which make graph statements false; the audit found all four.
Ursus: the main gaps are that briefs can't tell built from unbuilt dependencies and leave out rules later features place on this code (PRINT-01, SEARCH-02); the skill's `sync --code` form also fails.
Scope: trip creation and the day view, Undo and two-tab safety were also built, because the three features or the graph's dependencies and checks called for them.
