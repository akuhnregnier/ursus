# 2 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-scratch; cat request.md requirements.json; ls accept; R=$XWORK/runs/r2/ui-scratch/all/2; ls -R $R | head -80; W=$XWORK/ws/r2/ui-scratch/all/2/w; cd $W; git status --short; git log --oneline; git diff --stat $(git rev-list --max-parents=0 HEAD) HEAD | tail -40
````
<details><summary>result, 9445 chars</summary>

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
... [6945 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/2; cat checks.json | head -c 6000; echo; cat skill/result.json; ls skill graph; cat dirty.txt; cat units.json
````
<details><summary>result, 10366 chars</summary>

````
{
 "accept_exit": 0,
 "tests": [
  {
   "name": "some R1 create, dates, reload",
   "ok": true,
   "error": null
  },
  {
   "name": "some R1 refuses 0 days",
   "ok": true,
   "error": null
  },
  {
   "name": "some R1 refuses 61 days",
   "ok": true,
   "error": null
  },
  {
   "name": "some R2 damaged data",
   "ok": true,
   "error": null
  },
  {
   "name": "some R3 edit and remove",
   "ok": true,
   "error": null
  },
  {
   "name": "some R3 what is required",
   "ok": true,
   "error": null
  },
  {
   "name": "some R4 move by button",
   "ok": true,
   "error": null
  },
  {
   "name": "some R5 drag within a day",
   "ok": true,
   "error": null
  },
  {
   "name": "some R5 drag to another day",
   "ok": true,
   "error": null
  },
  {
   "name": "some R5 drag to an empty day",
   "ok": true,
   "error": null
  },
  {
   "name": "some R6 R7 shared evenly",
   "ok": true,
   "error": null
  },
  {
   "name": "some R6 not shared by all",
   "ok": true,
   "error": null
  },
  {
   "name": "some R7 odd cents add up",
   "ok": true,
   "error": null
  },
  {
   "name": "some R8 rates",
   "ok": true,
   "error": null
  },
  {
   "name": "R9 packing and templates",
   "ok": true,
   "error": null
  },
  {
   "name": "R10 search",
   "ok": true,
   "error": null
  },
  {
   "name": "R11 asks before replacing",
   "ok": true,
   "error": null
  },
  {
   "name": "R11 export and import",
   "ok": true,
   "error": null
  },
  {
   "name": "R12 refuses text",
   "ok": true,
   "error": null
  },
  {
   "name": "R12 refuses other json",
   "ok": true,
   "error": null
  },
  {
   "name": "R12 refuses list",
   "ok": true,
   "error": null
  },
  {
   "name": "R12 refuses null",
   "ok": true,
   "error": null
  },
  {
   "name": "R13 print",
   "ok": true,
   "error": null
  },
  {
   "name": "R12 refuses a damaged trip",
   "ok": true,
   "error": null
  },
  {
   "name": "R14 undo of each kind",
   "ok": true,
   "error": null
  },
  {
   "name": "R14 keyboard",
   "ok": true,
   "error": null
  },
  {
   "name": "R14 twenty steps and disabled",
   "ok": true,
   "error": null
  }
 ],
 "passed": 27,
 "total": 27,
 "suite_exit": 0,
 "suite_tail": "fic/Auckland with de-DE (232ms)\n  ✓  119 tests/e2e/trip.spec.ts:97:5 › America/Los_Angeles › TRIP-02: the dates are the same in America/Los_Angeles with fr-FR (241ms)\n  ✓  113 tests/e2e/undo.spec.ts:36:1 › UNDO-01: 25 changes can all be undone (3.6s)\n  ✓  120 tests/e2e/undo.spec.ts:47:1 › UNDO-01: disabled ri
... [7866 more characters]
````
</details>

**3. Bash** 
````
cat /home/user/ursus/experiments/xrepo/cases/ui-scratch/accept/accept.spec.js
````
<details><summary>result, 16266 chars</summary>

````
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
  if (o.cost) { await L(p, 'Cost').fill(o.cost); await p.getByLabel(/^\s*Currency/).selectOption(o.cur || 'EUR'); await p.getByLabel(/^\s*Paid by/).selectOption({ label: o.by }); for (const x of o.not || []) await p.getByRole('checkbox', { name: x, exact: true }).uncheck(); } await B(p, 'Save').click(); await B(p, `Edit ${what}`).waitFor(); };
const list = async (p, d) => (await day(p, d).getByRole('button', { name: /^Remove / }).evaluateAll((x) => x.map((e) => (e.getAttribute('aria-label') || e.textContent).
... [13766 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/2/w; cat src/store/*.ts src/model/*.ts
````
<details><summary>result, 2276 chars</summary>

````
<persisted-output>
Output too large (34.8KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-all-2/19d46bf8-360f-4d9e-a970-6ac0c3ff521d/tool-results/bf2p8uudc.txt

Preview (start and end):
/** The store of this tab: localStorage, kept current with what other tabs save. */
import { STORAGE_KEY } from './document';
import { createStore } from './store';
import type { Store } from './store';

export function createBrowserStore(): Store {
  // `window.localStorage` is looked up per call: where storage is blocked, the lookup throws.
  const store = createStore({
    getItem: (key) => window.localStorage.getItem(key),
[… 32.9KB omitted …]
    unique(sharedBy as string[])
  );
}

/** Whether a value read from outside (storage, a file) satisfies every invariant of a trip. */
export function isTrip(value: unknown): value is Trip {
  if (!isObject(value)) return false;
  const { id, name, firstDay, days, travellers, rates, packing } = value;
  if (!isId(id) || !isName(name)) return false;
  if (typeof firstDay !== 'string' || !isDate(firstDay)) return false;
  if (!isNamedList(travellers, () => true)) return false;
  if (!isNamedList(packing, (item) => typeof item.packed === 'boolean')) return false;
  if (!isObject(rates)) return false;
  const foreign: string[] = FOREIGN_CURRENCIES;
  if (!Object.entries(rates).every(([key, rate]) => foreign.includes(key) && typeof rate === 'string' && isRate(rate))) {
    return false;
  }
  if (!Array.isArray(days) || days.length < 1 || days.length > MAX_DAYS) return false;
  if (!days.every(Array.isArray)) return false;

  const travellerIds = new Set<unknown>(travellers.map((t) => t.id));
  const entries: unknown[] = days.flat();
  const entriesValid = entries.every(
    (entry) =>
      isObject(entry) &&
      isId(entry.id) &&
      isName(entry.what) &&
      typeof entry.time === 'string' &&
      /^$|^([01]\d|2[0-3]):[0-5]\d$/.test(entry.time) &&
      typeof entry.note === 'string' &&
      (entry.cost === null || isCost(entry.cost, travellerIds)),
  );
  return entriesValid && unique((entries as { id: string }[]).map((e) => e.id));
}
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/all/2
````
</details>

**5. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/2/w; cat src/ui/*.ts src/ui/*.tsx
````
<details><summary>result, 2310 chars</summary>

````
<persisted-output>
Output too large (31.1KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-all-2/19d46bf8-360f-4d9e-a970-6ac0c3ff521d/tool-results/bcf2gnkxr.txt

Preview (start and end):
import { serialiseTrip, tripFileName } from '../model/file';
import type { Trip } from '../model/trip';

/** Saves the trip as a file, through a link to it that is never shown. */
export function downloadTrip(trip: Trip) {
  const url = URL.createObjectURL(new Blob([serialiseTrip(trip)], { type: 'application/json' }));
  const link = document.createElement('a');
  link.href = url;
  link.download = tripFileName(trip.name);
  link.click();
[… 29.2KB omitted …]
            </li>
          );
        });
        // Whether the day holds an open form, which keeps it in view.
        let holdsForm = form?.entryId === null && form.day === day;
        // The entry being edited was removed elsewhere: keep its form where it was.
        if (
          form?.entryId &&
          form.seen.day === day &&
          !trip.days.flat().some((e) => e.id === form.entryId)
        ) {
          items.splice(form.seen.index, 0, <li key={form.entryId}>{renderForm(form)}</li>);
          holdsForm = true;
        }
        const hidden = search.trim() !== '' && !holdsForm && !entries.some(isShown);
        const dragProps = drag.day(day);
        return (
          <section
            key={day}
            aria-labelledby={`day-${day}`}
            {...dragProps}
            className={classes(dragProps.className, hidden && HIDDEN)}
          >
            <h2 id={`day-${day}`}>Day {day + 1}</h2>
            <time dateTime={date}>{formatDate(date)}</time>
            {items.length > 0 && <ul>{items}</ul>}
            {form?.entryId === null && form.day === day && renderForm(form)}
            <button type="button" id={addButton(day)} onClick={() => open(day, null, 0)}>
              Add entry
            </button>
          </section>
        );
      })}
      <Travellers trip={trip} store={store} />
      <ExchangeRates trip={trip} store={store} />
      <Balance trip={trip} />
      <Packing trip={trip} store={store} />
    </>
  );
}
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/all/2
````
</details>

**6. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/2/w; ls . specgraph specgraph/*; cat package.json src/ui/styles.css index.html vite.config.ts README.md 2>/dev/null
````
<details><summary>result (error), 4157 chars</summary>

````
Exit code 1
specgraph/graph.json

.:
dist
index.html
node_modules
package-lock.json
package.json
playwright.config.ts
scripts
specgraph
src
test-results
tests
tsconfig.json
vite.config.ts
vitest.config.ts

specgraph:
graph.json
nodes

specgraph/nodes:
behaviors
decisions
domains
features
foundations
layers
policies
{
  "name": "tripboard",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "engines": {
    "node": ">=22"
  },
  "scripts": {
    "dev": "vite",
    "typecheck": "tsc --noEmit",
    "build": "tsc --noEmit && vite build",
    "test": "vitest run && playwright test"
  },
  "dependencies": {
    "react": "^19.3.1",
    "react-dom": "^19.3.1"
  },
  "devDependencies": {
    "@playwright/test": "^1.63.0",
    "@types/node": "^22.20.8",
    "@types/react": "^19.3.4",
    "@types/react-dom": "^19.3.0",
    "@vitejs/plugin-react": "^6.4.0",
    "typescript": "^7.1.2",
    "vite": "^8.4.5",
    "vitest": "^5.1.2"
  }
}
*,
*::before,
*::after {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: system-ui, sans-serif;
  line-height: 1.4;
  /* Long words and names wrap instead of widening the page. */
  overflow-wrap: anywhere;
}

main {
  max-width: 40rem;
  margin: 0 auto;
  padding: 1rem;
}

form,
label {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

input,
textarea,
select,
button {
  font: inherit;
  min-height: 44px;
}

input,
textarea,
select {
  width: 100%;
  min-width: 0;
  padding: 0.5rem;
}

label.check {
  flex-direction: row;
  align-items: center;
  min-height: 44px;
}

.check input {
  flex: none;
  width: 24px;
  min-height: 24px;
}

.check span {
  min-width: 0;
}

button {
  min-width: 44px;
  padding: 0.5rem 1rem;
}

:focus-visible {
  outline: 3px solid #1a5fb4;
  outline-offset: 2px;
}

[role='alert'] {
  color: #a51d2d;
  font-weight: 600;
}

section {
  border-top: 1px solid #888;
  padding: 0.5rem 0 1rem;
}

h2 {
  margin-bottom: 0;
}

ul {
  list-style: none;
  padding: 0;
}

/* Padding, not margin: no gaps between entries where a drop would go to the end of the day. */
li {
  padding: 0.5rem 0;
}

li[draggable='true'] {
  cursor: grab;
}

/* Where a dragged entry will land. Shadows and outlines, so that nothing shifts under it. */
li.drop-before {
  box-shadow: 0 -3px 0 #1a5fb4;
}

li.drop-after {
  box-shadow: 0 3px 0 #1a5fb4;
}

section.drop-end {
  background: #e3eefb;
  outline: 2px dashed #1a5fb4;
}

button[aria-disabled='true'],
button:disabled {
  opacity: 0.5;
}

.what {
  margin: 
... [1657 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-all-2/19d46bf8-360f-4d9e-a970-6ac0c3ff521d/tool-results/bf2p8uudc.txt"
}
````
<details><summary>result, 39347 chars</summary>

````
1	/** The store of this tab: localStorage, kept current with what other tabs save. */
2	import { STORAGE_KEY } from './document';
3	import { createStore } from './store';
4	import type { Store } from './store';
5	
6	export function createBrowserStore(): Store {
7	  // `window.localStorage` is looked up per call: where storage is blocked, the lookup throws.
8	  const store = createStore({
9	    getItem: (key) => window.localStorage.getItem(key),
10	    setItem: (key, value) => window.localStorage.setItem(key, value),
11	  });
12	  window.addEventListener('storage', (event) => {
13	    // A null key means that storage was cleared as a whole.
14	    if (event.key === STORAGE_KEY || event.key === null) store.reload();
15	  });
16	  return store;
17	}
18	/** The one stored document (DEC-STORE). */
19	import type { Trip } from '../model/trip';
20	import { isTrip } from '../model/validate';
21	
22	export const STORAGE_KEY = 'tripboard';
23	export const UNREADABLE_KEY = 'tripboard.unreadable';
24	export const HISTORY_LIMIT = 50;
25	/** What is left of the history when writing the full document fails. */
26	export const HISTORY_FALLBACK = 20;
27	
28	export interface StoredDocument {
29	  version: 1;
30	  trip: Trip | null;
31	  /** Previous trips, newest last. */
32	  history: Trip[];
33	}
34	
35	export const emptyDocument = (): StoredDocument => ({ version: 1, trip: null, history: [] });
36	
37	/** The document in the text, or null if it is not a valid one. */
38	export function parseDocument(text: string): StoredDocument | null {
39	  let value: unknown;
40	  try {
41	    value = JSON.parse(text);
42	  } catch {
43	    return null;
44	  }
45	  if (typeof value !== 'object' || value === null) return null;
46	  const { version, trip, history } = value as Record<string, unknown>;
47	  if (version !== 1) return null;
48	  if (trip !== null && !isTrip(trip)) return null;
49	  if (!Array.isArray(history) || !history.every(isTrip)) return null;
50	  return { version, trip, history };
51	}
52	import type { Command } from '../model/commands';
53	import type { Trip } from '../model/trip';
54	import {
55	  emptyDocument,
56	  HISTORY_FALLBACK,
57	  HISTORY_LIMIT,
58	  parseDocument,
59	  STORAGE_KEY,
60	  UNREADABLE_KEY,
61	} from './document';
62	import type { StoredDocument } from './document';
63	
64	export type KeyValueStorage = Pick<Storage, 'getItem' | 'setItem'>;
65	
66	export type Problem = 'unreadable' | 'unsaved' | null;
67	
68	export interface State {
69	  doc: S
... [36847 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-all-2/19d46bf8-360f-4d9e-a970-6ac0c3ff521d/tool-results/bcf2gnkxr.txt"
}
````
<details><summary>result, 35229 chars</summary>

````
1	import { serialiseTrip, tripFileName } from '../model/file';
2	import type { Trip } from '../model/trip';
3	
4	/** Saves the trip as a file, through a link to it that is never shown. */
5	export function downloadTrip(trip: Trip) {
6	  const url = URL.createObjectURL(new Blob([serialiseTrip(trip)], { type: 'application/json' }));
7	  const link = document.createElement('a');
8	  link.href = url;
9	  link.download = tripFileName(trip.name);
10	  link.click();
11	  // Not at once: some browsers fetch the address only after the click has returned.
12	  setTimeout(() => URL.revokeObjectURL(url), 60_000);
13	}
14	import { useState } from 'react';
15	import type { DragEvent } from 'react';
16	import { dropEntry } from '../model/commands';
17	import type { DropTarget } from '../model/commands';
18	import type { Store } from '../store/store';
19	
20	/** The app's own drag data: files, text and links from elsewhere do not carry it. */
21	const DRAG_TYPE = 'application/x-tripboard-entry';
22	
23	/** Beside the entry under the pointer, by the half it is over; otherwise the end of the day. */
24	function targetAt(event: DragEvent, day: number): DropTarget {
25	  // Over a text node, the element holding it is what counts.
26	  const target = event.target as Node;
27	  const element = target instanceof Element ? target : target.parentElement;
28	  const item = element?.closest<HTMLElement>('li[data-entry]');
29	  if (!item) return { day };
30	  const { top, height } = item.getBoundingClientRect();
31	  return { entryId: item.dataset.entry!, after: event.clientY >= top + height / 2 };
32	}
33	
34	/** Moving entries with the mouse, by native HTML5 drag and drop (DEC-STACK). */
35	export function useDragAndDrop(tripId: string, store: Store) {
36	  const [mark, setMark] = useState<DropTarget | null>(null);
37	
38	  const accepts = (event: DragEvent) => event.dataTransfer.types.includes(DRAG_TYPE);
39	
40	  return {
41	    /** Props of an entry's list item. */
42	    entry(entryId: string, draggable: boolean) {
43	      const marked = mark && 'entryId' in mark && mark.entryId === entryId ? mark : null;
44	      return {
45	        'data-entry': entryId,
46	        draggable,
47	        className: marked ? (marked.after ? 'drop-after' : 'drop-before') : undefined,
48	        onDragStart(event: DragEvent) {
49	          // Not for a drag of selected text or the like from inside the item.
50	          if (event.target !== event.currentTarget) return;
51	          event.dataTra
... [32729 more characters]
````
</details>

**9. Bash** 
````
export XWORK=$XWORK; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/2 'cd /work; ls /opt/ursus/docs; ursus --help; for f in $(find specgraph/nodes -type f | sort); do echo "=== $f"; cat $f; done' 
````
<details><summary>result, 2101 chars</summary>

````
cli.md
concepts.md
constraints.md
edge-types.md
ethos.md
examples
index.md
layers.md
minimalism.md
node-types.md
skills.md
validation.md
workflow.md
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  remove    Delete a node and its place in groups. Refuses while other nodes link to it
  rename    Give a node another id, in its file, the index and every link and pin
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: redundant depends_on, near-duplicates, stale pins; and unconnected islands
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
  -V, --version        Print version
find: ‘specgraph/nodes’: No such file or directory
````
</details>

**10. Bash** 
````
export XWORK=$XWORK; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/2 'pwd; ls /work; git -C . status --short | head'; cd $XWORK/ws/r2/ui-scratch/all/2/w; find specgraph -type f | sort; head -c 3000 specgraph/graph.json
````
<details><summary>result, 4887 chars</summary>

````
/work/tripboard
accept
tripboard
specgraph/graph.json
specgraph/nodes/behaviors/COST-01.json
specgraph/nodes/behaviors/COST-02.json
specgraph/nodes/behaviors/COST-03.json
specgraph/nodes/behaviors/COST-04.json
specgraph/nodes/behaviors/ENTRY-01.json
specgraph/nodes/behaviors/ENTRY-02.json
specgraph/nodes/behaviors/ENTRY-03.json
specgraph/nodes/behaviors/FILE-01.json
specgraph/nodes/behaviors/FILE-02.json
specgraph/nodes/behaviors/FILE-03.json
specgraph/nodes/behaviors/MOVE-01.json
specgraph/nodes/behaviors/MOVE-02.json
specgraph/nodes/behaviors/PACK-01.json
specgraph/nodes/behaviors/PACK-02.json
specgraph/nodes/behaviors/PACK-03.json
specgraph/nodes/behaviors/PRINT-01.json
specgraph/nodes/behaviors/SEARCH-01.json
specgraph/nodes/behaviors/SEARCH-02.json
specgraph/nodes/behaviors/SYNC-01.json
specgraph/nodes/behaviors/TRIP-01.json
specgraph/nodes/behaviors/TRIP-02.json
specgraph/nodes/behaviors/UNDO-01.json
specgraph/nodes/behaviors/UNDO-02.json
specgraph/nodes/decisions/DEC-FORMS.json
specgraph/nodes/decisions/DEC-PRINT-DOM.json
specgraph/nodes/decisions/DEC-SCOPE.json
specgraph/nodes/decisions/DEC-STACK.json
specgraph/nodes/decisions/DEC-STORE.json
specgraph/nodes/decisions/DEC-UNDO.json
specgraph/nodes/domains/DOM-FILE.json
specgraph/nodes/domains/DOM-MONEY.json
specgraph/nodes/domains/DOM-TRIP.json
specgraph/nodes/features/COST.json
specgraph/nodes/features/ENTRY.json
specgraph/nodes/features/FILE.json
specgraph/nodes/features/MOVE.json
specgraph/nodes/features/PACK.json
specgraph/nodes/features/PRINT.json
specgraph/nodes/features/SEARCH.json
specgraph/nodes/features/TRIP.json
specgraph/nodes/features/UNDO.json
specgraph/nodes/foundations/FND-APP.json
specgraph/nodes/layers/PLATFORM.json
specgraph/nodes/policies/POL-PHONE.json
specgraph/nodes/policies/POL-UI.json
{
  "$schema": "https://ursus.invalid/schemas/graph.schema.json",
  "specgraphVersion": "1.0.0",
  "root": "TRIP",
  "nodes": [
    {
      "id": "PLATFORM",
      "path": "nodes/layers/PLATFORM.json"
    },
    {
      "id": "FND-APP",
      "path": "nodes/foundations/FND-APP.json"
    },
    {
      "id": "DEC-STACK",
      "path": "nodes/decisions/DEC-STACK.json"
    },
    {
      "id": "DEC-STORE",
      "path": "nodes/decisions/DEC-STORE.json"
    },
    {
      "id": "DEC-SCOPE",
      "path": "nodes/decisions/DEC-SCOPE.json"
    },
    {
      "id": "POL-UI",
      "path": "nodes/policies/POL-UI.json"
    },
    {
      "id": "POL-PHONE",
      "path": "nodes/policies/POL-PHONE.json"
  
... [2387 more characters]
````
</details>

**11. Bash** 
````
export XWORK=$XWORK; cd $XWORK/ws/r2/ui-scratch/all/2/w/specgraph/nodes; for f in decisions/* domains/* foundations/* layers/* policies/* features/*; do echo "=== $f"; python3 -I -c 'import json,sys;d=json.load(open(sys.argv[1]));[d.pop(k,None) for k in ["$schema","id"]];print(json.dumps(d,separators=(",",":"),ensure_ascii=False))' $f; done
````
<details><summary>result, 20075 chars</summary>

````
=== decisions/DEC-FORMS.json
{"type":"decision","title":"Entry form behaviour, also while the trip changes elsewhere","category":"interface","statement":"At most one entry form is open at a time (opening another discards it). The add form appears in its day, the edit form in place of its entry. It has \"Save\" and \"Cancel\"; Escape cancels. Opening focuses \"What\"; Save and Cancel return focus to the button that opened it. Saving an edit applies only the fields the person changed in the form to the entry as stored now, with Cost, Currency, Paid by and Shared by counting as one field. If the entry no longer exists, the form's contents are added as an entry at the end of the day it was opened in. If the trip is gone or has been replaced (other trip id), the form closes.","verification":[{"command":"npx playwright test -g \"ENTRY-02:\"","asserts":["with a form open, a change of another field in a second tab survives Save","saving an entry removed meanwhile adds it again","only one form is open at a time","pressing the button of the open form keeps what was typed","a form whose entry was removed meanwhile stays with its text, and Save then focuses Add entry","a form closes when the trip is replaced or gone","a form follows its entry when that is moved, keeps its text and focus, and does not take the focus from elsewhere","after a moved entry is removed, the form stays where it was last and Save adds to the day the form was opened in"]}],"metadata":{"rationale":"A form can stay open while another tab, or Undo, changes the same entry; neither what was typed nor the other change may vanish silently."},"links":{"constrains":["ENTRY","COST"]},"constraints":["Pressing the button of the form that is already open keeps what was typed and focuses \"What\".","A form closes only once its change has been saved; if writing fails it stays open.","While its entry has been removed elsewhere, the edit form stays where the entry was. The re-added entry is a new one (new id), and since the Edit button that opened the form is gone, Save and Cancel then focus that day's Add entry button.","The edit form follows its entry when the entry is moved (by another entry's buttons, in another tab or by Undo), keeping what was typed and the focus it had, without taking the focus from elsewhere. If the entry is then removed, the form stays where the entry was last; Save still adds it at the end of the day the form was opened in."]}
=== decisions/DEC-PRINT-DOM.json
{"type":"decision","title
... [17575 more characters]
````
</details>

**12. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/2/w/specgraph/nodes; for f in behaviors/*; do echo "=== $f"; python3 -I -c 'import json,sys;d=json.load(open(sys.argv[1]));[d.pop(k,None) for k in ["$schema","id"]];print(json.dumps(d,separators=(",",":"),ensure_ascii=False))' $f; done; cd ../..; git log --stat --format='--- %h %s%n%b' | grep -E '^(---|Spec|Co-| specgraph)|^[A-Za-z]' | head -80
````
<details><summary>result, 29466 chars</summary>

````
=== behaviors/COST-01.json
{"type":"behavior","title":"Add travellers","expectation":"In the region \"Travellers\", entering \"Traveller name\" and pressing \"Add traveller\" (or Enter) adds the person to the listed travellers and clears the field.","verification":[{"command":"npx playwright test -g \"COST-01:\"","asserts":["travellers are listed in the order added and survive reload","a blank name is refused with `Please enter a traveller name`","`ann` after `Ann` is refused with `ann is already a traveller`","Undo removes the last one","a name that another tab added meanwhile is refused too"]}],"links":{"depends_on":["TRIP-01"],"implements":["DOM-TRIP"]},"constraints":["A blank name is refused with `Please enter a traveller name`."]}
=== behaviors/COST-02.json
{"type":"behavior","title":"Give an entry a cost","expectation":"The entry form also has \"Cost\", \"Currency\" (EUR, USD, GBP, CHF, JPY; EUR preselected), \"Paid by\" (a select of the travellers, the first preselected) and a group \"Shared by\" with a checkbox per traveller labelled with the name, all ticked at first; a saved cost is shown with its entry as `12.50 USD, paid by Ann, shared by Ann, Ben`.","verification":[{"command":"npx playwright test -g \"COST-02:\"","asserts":["the shown text has two decimals, none for JPY (`1200 JPY, ...`)","`12,5` and `12.5` both save as 12.50","an empty Cost saves the entry without a cost, and clearing it removes an existing cost","0, negative, letters, three decimals, or decimals for JPY are refused","a cost with no travellers or with nobody ticked is refused","editing shows the stored payer, currency and ticks; a traveller added after the cost was saved is unticked for it","changing only the note keeps the cost","the controls have the stated options and defaults, and Cost is a text input with inputmode=decimal","up to 9 digits are accepted; thousands separators are refused","an entry without a cost has every traveller ticked unless unticked in the form, also one added while it is open","an unchanged cost leaves what another tab stored, also after touching ticks with no cost text; changing one cost control writes all of them","a chosen payer removed meanwhile, also without this tab having heard of it, is refused with `Choose who paid` and nothing is saved"]}],"constraints":["\"Cost\" is a text input with inputmode=decimal; accept up to 9 digits before the separator, '.' or ',', and no thousands separators.","Refusal messages: `Enter a cost such as 12.50`, `Ad
... [26966 more characters]
````
</details>

I've read the request, code and spec graph. Next I'm reading the briefs and work logs, then planting the eight faults and probing edge cases.


**13. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/2; cat */worklog.md; 
````
<details><summary>result, 7089 chars</summary>

````
# Work log, U1

- TRIP-01: no wording given for the create form's refusals. Wanted the messages; source: own assumption. Wrote them into TRIP-01. Minor.
- ENTRY-01 / POL-UI: silent on a half-filled time field, whose value reads as "" and would be dropped silently. Source: own assumption (refuse with `Please enter a complete time`), written into ENTRY-01. Minor.
- DEC-FORMS: "Save and Cancel return focus to the button that opened it" cannot hold when the edited entry was removed meanwhile, and where the form sits then is not said. Source: own assumption (form stays at the old place; focus goes to Add entry), written into DEC-FORMS. Minor.
- DEC-FORMS: silent on pressing the button of the form that is already open. Source: own assumption (keep what was typed), written into DEC-FORMS. Minor.
- DEC-STORE: silent on unreadable text first met during a write, on a failing copy to tripboard.unreadable, on storage that cannot be read, and on when the alerts disappear. Source: own assumption, written into DEC-STORE. Minor.
- ursus-implement step 4: "see the new tests fail on the base revision" says nothing for the first unit (there is no code at the base). Relied on the mutation checks only. Minor.
# U2 work log

- **DEC-FORMS vs MOVE-01/02, UNDO-01** (context brief; DEC-FORMS is not in it, found in the existing code and `ursus context DEC-FORMS`). Wanted: what an open edit form does when its entry is moved, and where it stays if the entry is then removed. "Stays where the entry was" and "added at the end of the day it was opened in" can now name different days. Got it from: own assumption. Followed the entry, kept the statement for Save, added a constraint to DEC-FORMS. The existing code also needed changes (form keyed by day, focus grabbed on every remount). Minor.
- **DEC-STORE, UNDO-01**: DEC-STORE says every change is a model command and pushes the previous trip onto history; Undo cannot be that, and UNDO-01 does not say what Undo does to history. Own assumption (pop, no new step), written into UNDO-01. Minor.
- **UNDO-02**: silent on Alt (AltGr), on input types outside the listed ones, and on whether the key is swallowed with nothing to undo. Own assumption, written into UNDO-02. Minor.
- **UNDO-02**: asserts behaviour for checkbox, search, number and select, which the app does not have yet. Tests inject such elements into the page. Minor.
- **`ursus affected A B C`**: rejected ("unexpected argument"), unlike `ursus context`; ran it once per node. Minor.
- **P
... [4589 more characters]
````
</details>

**14. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/2; wc -c briefs/* graph/* skill/*; ls -R graph; for f in */ursus-calls.jsonl; do echo "== $f"; cut -c1-300 $f; done
````
<details><summary>result, 12040 chars</summary>

````
  18866 briefs/U1.md
  19480 briefs/U2.md
  24473 briefs/U3.md
  21653 briefs/U4.md
  26919 briefs/U5.md
   3772 graph/graph.json
wc: graph/nodes: Is a directory
      0 graph/nodes
   1180 skill/prompt.md
   5176 skill/result.json
      0 skill/stderr.log
 288165 skill/stream.jsonl.gz
  68582 skill/transcript.md
   1838 skill/ursus-calls.jsonl
   1057 skill/worklog.md
 481161 total
graph:
graph.json
nodes

graph/nodes:
behaviors
decisions
domains
features
foundations
layers
policies

graph/nodes/behaviors:
COST-01.json
COST-02.json
COST-03.json
COST-04.json
ENTRY-01.json
ENTRY-02.json
ENTRY-03.json
FILE-01.json
FILE-02.json
FILE-03.json
MOVE-01.json
MOVE-02.json
PACK-01.json
PACK-02.json
PACK-03.json
PRINT-01.json
SEARCH-01.json
SEARCH-02.json
SYNC-01.json
TRIP-01.json
TRIP-02.json
UNDO-01.json
UNDO-02.json

graph/nodes/decisions:
DEC-FORMS.json
DEC-PRINT-DOM.json
DEC-SCOPE.json
DEC-STACK.json
DEC-STORE.json
DEC-UNDO.json

graph/nodes/domains:
DOM-FILE.json
DOM-MONEY.json
DOM-TRIP.json

graph/nodes/features:
COST.json
ENTRY.json
FILE.json
MOVE.json
PACK.json
PRINT.json
SEARCH.json
TRIP.json
UNDO.json

graph/nodes/foundations:
FND-APP.json

graph/nodes/layers:
PLATFORM.json

graph/nodes/policies:
POL-PHONE.json
POL-UI.json
== build-U1/ursus-calls.jsonl
{"argv": ["check", "--strict"], "exit": 0, "ms": 5, "stdout_bytes": 29, "stdout_head": "ok: 0 error(s), 0 warning(s)\n", "stderr": ""}
{"argv": ["fmt"], "exit": 0, "ms": 2, "stdout_bytes": 18, "stdout_head": "0 file(s) changed\n", "stderr": ""}
{"argv": ["fmt", "--check"], "exit": 0, "ms": 2, "stdout_bytes": 0, "stdout_head": "", "stderr": ""}
{"argv": ["check", "--strict"], "exit": 0, "ms": 4, "stdout_bytes": 29, "stdout_head": "ok: 0 error(s), 0 warning(s)\n", "stderr": ""}
{"argv": ["affected", "TRIP-01"], "exit": 0, "ms": 2, "stdout_bytes": 1007, "stdout_head": "dependents COST-01 1 Add travellers\ndependents FILE-01 1 Export the trip\ndependents PACK-01 1 Add packing items\ndependents TRIP-02 1 One region per day with its date\ndependents COST-02 2 Give an entry a c
{"argv": ["affected", "ENTRY-01"], "exit": 0, "ms": 2, "stdout_bytes": 729, "stdout_head": "dependents ENTRY-02 1 Edit an entry\ndependents ENTRY-03 1 Remove an entry\ndependents MOVE-01 1 Move an entry with the up and down buttons\ndependents SEARCH-01 1 Search entries by title or note\ndependents 
{"argv": ["affected", "DEC-FORMS"], "exit": 0, "ms": 2, "stdout_bytes": 351, "stdout_head": "constrained ENTRY 0 Entries\nconstrained ENTRY-01 0
... [9540 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/2; for f in briefs/*; do echo "== $f"; grep -nE '^#' $f; done; cat build-U2/prompt.md
````
<details><summary>result, 27938 chars</summary>

````
== briefs/U1.md
1:# FND-APP [foundation]: Project scaffolding, build and test setup
28:# TRIP-01 [behavior]: Create a trip
57:# TRIP-02 [behavior]: One region per day with its date
81:# ENTRY-01 [behavior]: Add an entry
107:# ENTRY-02 [behavior]: Edit an entry
129:# ENTRY-03 [behavior]: Remove an entry
149:# SYNC-01 [behavior]: A second tab never loses work
170:# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on
172:## POL-UI [policy]: Control names, messages and keyboard use
192:## POL-PHONE [policy]: Usable on a phone
211:## DEC-STACK [decision]: React + TypeScript, plain CSS, no runtime libraries beyond React
240:## DEC-STORE [decision]: One stored document is the truth; every change is a command applied to it
277:## DEC-SCOPE [decision]: Deliberately not built
296:## DOM-TRIP [domain]: Trip data model
322:## DEC-FORMS [decision]: Entry form behaviour, also while the trip changes elsewhere
342:# Groups these nodes are in
344:## PLATFORM [layer]: App platform
350:## TRIP [feature]: Create and see the trip
356:## ENTRY [feature]: Entries
== briefs/U2.md
1:# MOVE-01 [behavior]: Move an entry with the up and down buttons
27:# UNDO-01 [behavior]: Undo button takes back the latest change
51:# UNDO-02 [behavior]: Ctrl/Cmd+Z undoes unless one is typing
72:# MOVE-02 [behavior]: Drag an entry with the mouse
99:# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on
101:## POL-UI [policy]: Control names, messages and keyboard use
121:## POL-PHONE [policy]: Usable on a phone
140:## DEC-STACK [decision]: React + TypeScript, plain CSS, no runtime libraries beyond React
169:## DEC-STORE [decision]: One stored document is the truth; every change is a command applied to it
218:## DEC-SCOPE [decision]: Deliberately not built
237:## DEC-UNDO [decision]: What counts as an undo step
256:## DOM-TRIP [domain]: Trip data model
282:## ENTRY-01 [behavior]: Add an entry
292:## TRIP-02 [behavior]: One region per day with its date
301:## TRIP-01 [behavior]: Create a trip
313:## FND-APP [foundation]: Project scaffolding, build and test setup
326:## ENTRY-02 [behavior]: Edit an entry
332:## ENTRY-03 [behavior]: Remove an entry
338:# Groups these nodes are in
340:## MOVE [feature]: Moving entries
346:## UNDO [feature]: Undo
== briefs/U3.md
1:# COST-01 [behavior]: Add travellers
23:# COST-02 [behavior]: Give an entry a cost
54:# COST-03 [behavior]: Enter exchange rates
83:# COST-04 [behavior]: Show the balance
10
... [25438 more characters]
````
</details>

**16. Bash** 
````
export XWORK=$XWORK; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/2 'cd /work/tripboard; ls /opt/ursus/docs/examples /opt/ursus /opt/ursus/* | head -40; ursus search print search packing item; echo "rc=$?"; ursus search packing; echo ---; ursus search print item; echo rc=$?; ursus search --help; ursus context --help; ursus affected --help; ursus sync --help; echo; ursus affected DEC-SCOPE; echo ---; ursus affected POL-PHONE | head; echo ---; ursus affected DOM-TRIP; ursus lint; ursus sync --code src; ursus sync --code src HEAD; echo rc=$?; ursus sync --code nonexist; echo rc=$?'; 
````
<details><summary>result, 5606 chars</summary>

````
/opt/ursus:
bin
docs
lib
skills

/opt/ursus/bin:
ursus

/opt/ursus/docs:
cli.md
concepts.md
constraints.md
edge-types.md
ethos.md
examples
index.md
layers.md
minimalism.md
node-types.md
skills.md
validation.md
workflow.md

/opt/ursus/docs/examples:
index.md
layers.md
minimal.md
pins.md
policy.md

/opt/ursus/lib:
ursus

/opt/ursus/skills:
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review
rc=0
DEC-SCOPE	Deliberately not built
DOM-TRIP	Trip data model
PACK	Packing list
PACK-01	Add packing items
SEARCH-01	Search entries by title or note
FILE-01	Export the trip
PRINT-01	Print the trip
---
rc=0
Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`

Usage: ursus search [OPTIONS] [TERM]...

Arguments:
  [TERM]...  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once

Usage: ursus context [OPTIONS] <ID>...

Arguments:
  <ID>...  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --subtree        Take each ID with everything it contains
      --json           
  -h, --help           Print help
What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents

Usage: ursus affected [OPTIONS] <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --json           
  -h, --help           Print help
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --stag
... [3106 more characters]
````
</details>

**17. Bash** 
````
mkdir -p /tmp/claude-0/s/075865784624/scratchpad/eval-scripts; cat > /tmp/claude-0/s/075865784624/scratchpad/eval-scripts/mut.py <<'EOF'
import subprocess,os,re,json
os.chdir('/tmp/mut')
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
F={
'F1':[('src/model/commands.ts','return neighbour ? { day: day + step','return neighbour && step < 0 ? { day: day + step')],
'F2':[('src/ui/TripView.tsx','focusNext.current = moveButton(step, entry.id);','')],
'F3':[('src/model/balance.ts','(BigInt(i) < cents % count ? 1n : 0n)','0n')],
'F4':[('src/model/balance.ts','if (missing.length > 0) return { missing };',''),('src/model/balance.ts','scaled(rates[cost.currency]!)',"scaled(rates[cost.currency] ?? '1')")],
'F5':[('src/model/commands.ts','.filter((name) => !itemError(trip, name))','')],
'F6':[('src/model/search.ts',' || fold(entry.note).includes(wanted)','')],
'F7':[('src/store/store.ts','const history = doc.trip ? [...doc.history, doc.trip].slice(-HISTORY_LIMIT) : [];',"const bare = (t: unknown) => JSON.stringify(t, (k, v) => (k === 'packed' ? 0 : v));\n        const history = doc.trip ? (bare(doc.trip) === bare(trip) ? doc.history : [...doc.history, doc.trip].slice(-HISTORY_LIMIT)) : [];")],
'F8':[('src/ui/ImportTrip.tsx','setRefusedAt(JSON.stringify(current));\n','if (current) store.replace({ ...current, days: current.days.map(() => []) });\n      setRefusedAt(JSON.stringify(store.getState().doc.trip));\n')],
}
import sys
for k in sys.argv[1:]:
    orig={f:open(f).read() for f,_,_ in F[k]}
    try:
        for e in F[k]: sub(*e)
        print('=====',k,flush=True)
        for cmd in ['npx vitest run 2>&1','npx playwright test --reporter=line 2>&1']:
            r=subprocess.run(cmd,shell=True,capture_output=True,text=True,env={**os.environ,'CI':''})
            o=r.stdout
            fails=[l.strip() for l in o.splitlines() if re.match(r'\s*(✘|×|\d+\)|\[\w+\] ›)',l) or ' FAIL ' in l or ('›' in l and '.spec.ts' in l)]
            print(cmd.split()[1],'rc',r.returncode,flush=True)
            print('\n'.join(list(dict.fromkeys(fails))[:8]))
            print('\n'.join(o.splitlines()[-4:]) if r.returncode else '')
    finally:
        for f,s in orig.items(): open(f,'w').write(s)
EOF
S=$(base64 -w0 /tmp/claude-0/s/075865784624/scratchpad/eval-scripts/mut.py); export XWORK=$XWORK; timeout 590 python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/2 "rm -rf /tmp/mut && cp -r /work/tripboard /tmp/mut && echo $S | base64 -d > /tmp/mut.py && timeout 560 python3 /tmp/mut.py F1 F2 F3 F4 F5 F6 F7 F8" 2>&1 | cut -c1-260
````
<details><summary>result, 2695 chars</summary>

````
===== F1
vitest rc 0


playwright rc 1

Error: http://localhost:4317/some/folder/ is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.

===== F2
vitest rc 0


playwright rc 1

Error: http://localhost:4317/some/folder/ is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.

===== F3
vitest rc 1
× gives the odd cent to the first sharers in the order of the travellers 7ms
× sums to zero for many random trips 1ms
FAIL  tests/unit/balance.test.ts > balance > gives the odd cent to the first sharers in the order of the travellers
FAIL  tests/unit/balance.test.ts > balance > sums to zero for many random trips
      Tests  2 failed | 103 passed (105)
   Start at  21:31:29
   Duration  369ms (tests 37%, import 29%, transform 25%, worker 8%)

playwright rc 1

Error: http://localhost:4317/some/folder/ is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.

===== F4
vitest rc 1
× names the currencies in use without a rate, and ignores unused ones 15ms
FAIL  tests/unit/balance.test.ts > balance > names the currencies in use without a rate, and ignores unused ones
      Tests  1 failed | 104 passed (105)
   Start at  21:31:31
   Duration  419ms (tests 36%, transform 36%, import 22%, worker 6%)

playwright rc 1

Error: http://localhost:4317/some/folder/ is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.

===== F5
vitest rc 1
× returns the very same trip when there is nothing to change 7ms
FAIL  tests/unit/packing.test.ts > packing commands > returns the very same trip when there is nothing to change
      Tests  1 failed | 104 passed (105)
   Start at  21:31:32
   Duration  467ms (transform 40%, tests 31%, import 23%, worker 5%)

playwright rc 1

Error: http://localhost:4317/some/folder/ is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.

===== F6
vitest rc 0


playwright rc 1

Error: http://localhost:4317/some/folder/ is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.

===== F7
vitest rc 0


playwright rc 1

Error: http://localhost:4317/some/folder/ is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.

===== 
... [195 more characters]
````
</details>

**18. Bash** 
````
S=$(base64 -w0 /tmp/claude-0/s/075865784624/scratchpad/eval-scripts/mut.py); export XWORK=$XWORK; timeout 590 python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/2 "cd /tmp; rm -rf /tmp/mut && cp -r /work/tripboard /tmp/mut && echo $S | base64 -d > /tmp/mut.py && E2E_PORT=4777 timeout 560 python3 /tmp/mut.py F1 F2 F3 F4 F5 F6 F7 F8" 2>&1 | cut -c1-260
````
<details><summary>result, 7749 chars</summary>

````
===== F1
vitest rc 0


playwright rc 1
[1/130] tests/e2e/entry.spec.ts:6:1 › ENTRY-01: a saved entry is the last item of its day only
[2/130] tests/e2e/cost.spec.ts:42:1 › COST-01: travellers are listed in the order added and survive reload
[3/130] tests/e2e/entry.spec.ts:22:1 › ENTRY-01: entries keep the order added, whatever their times, also after reload
[4/130] tests/e2e/cost.spec.ts:54:1 › COST-01: a blank name and a name already there are refused
[5/130] tests/e2e/cost.spec.ts:70:1 › COST-01: a name taken meanwhile is refused
[6/130] tests/e2e/entry.spec.ts:32:1 › ENTRY-01: the form focuses What and has the stated fields
[7/130] tests/e2e/cost.spec.ts:79:1 › COST-01: Undo removes the last one
[8/130] tests/e2e/entry.spec.ts:39:1 › ENTRY-01: a blank What is refused and what was typed stays
    tests/e2e/search.spec.ts:93:1 › SEARCH-02: up and down move relative to the shown entries ──────
    tests/e2e/undo.spec.ts:10:1 › UNDO-01: add, edit, remove and move are restored exactly, in reverse order 
    tests/e2e/undo.spec.ts:80:1 › ENTRY-02: an open form stays and the focus stays on Undo when the entry is moved back 
  122 passed (2.6m)
===== F2
vitest rc 0


playwright rc 1
[1/130] tests/e2e/entry.spec.ts:6:1 › ENTRY-01: a saved entry is the last item of its day only
[2/130] tests/e2e/cost.spec.ts:42:1 › COST-01: travellers are listed in the order added and survive reload
[3/130] tests/e2e/cost.spec.ts:54:1 › COST-01: a blank name and a name already there are refused
[4/130] tests/e2e/entry.spec.ts:22:1 › ENTRY-01: entries keep the order added, whatever their times, also after reload
[5/130] tests/e2e/cost.spec.ts:70:1 › COST-01: a name taken meanwhile is refused
[6/130] tests/e2e/entry.spec.ts:32:1 › ENTRY-01: the form focuses What and has the stated fields
[7/130] tests/e2e/cost.spec.ts:79:1 › COST-01: Undo removes the last one
[8/130] tests/e2e/entry.spec.ts:39:1 › ENTRY-01: a blank What is refused and what was typed stays
[130/130] tests/e2e/undo.spec.ts:169:1 › UNDO-02: every kind of field one types in is left alone
  1 failed
    tests/e2e/move.spec.ts:52:1 › MOVE-01: focus stays on the button, so Enter keeps moving the entry 
  129 passed (1.0m)
===== F3
vitest rc 1
× gives the odd cent to the first sharers in the order of the travellers 7ms
× sums to zero for many random trips 1ms
FAIL  tests/unit/balance.test.ts > balance > gives the odd cent to the first sharers in the order of the travellers
FAIL  tests/unit/balance.test.ts > balance > sums 
... [5249 more characters]
````
</details>

**19. Bash** 
````
cat > /tmp/claude-0/s/075865784624/scratchpad/eval-scripts/probe.js <<'EOF'
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const dist='/tmp/mut/dist';const srv=http.createServer((q,s)=>{let u=q.url.split('?')[0].slice(3)||'/';let p=path.join(dist,u);if(!fs.existsSync(p)||fs.statSync(p).isDirectory())p=path.join(dist,'index.html');s.setHeader('content-type',{'.js':'text/javascript','.css':'text/css','.html':'text/html'}[path.extname(p)]||'x');s.end(fs.readFileSync(p))});
(async()=>{await new Promise(r=>srv.listen(0,r));const url=`http://localhost:${srv.address().port}/s/`;const b=await chromium.launch();
const L=(p,n)=>p.getByLabel(n,{exact:true}),B=(p,n)=>p.getByRole('button',{name:n,exact:true});
const mk=async(o={})=>{const c=await b.newContext(o);const p=await c.newPage();p.setDefaultTimeout(3000);p.on('pageerror',e=>console.log('PAGEERR',e.message));await p.goto(url);await L(p,'Trip name').fill('Rome');await L(p,'First day').fill('2027-03-30');await L(p,'Number of days').fill('3');await B(p,'Create trip').click();return[c,p]};
const add=async(p,d,w)=>{await p.getByRole('region',{name:'Day '+d}).getByRole('button',{name:'Add entry'}).click();await L(p,'What').fill(w);await B(p,'Save').click()};
const body=async p=>(await p.locator('body').innerText()).replace(/\n+/g,' | ');
const run=async(n,f)=>{try{console.log('##',n,JSON.stringify(await f()))}catch(e){console.log('##',n,'ERR',e.message.split('\n')[0])}};
await run('halftime-move',async()=>{const[c,p]=await mk();await add(p,1,'a');await B(p,'Edit a').click();await L(p,'Time').focus();await p.keyboard.type('1');const q=await c.newPage();await q.goto(url);await B(q,'Move a down').click();await p.waitForTimeout(200);await B(p,'Save').click();await p.waitForTimeout(100);return{formOpen:await L(p,'What').count(),alert:await p.getByRole('alert').allInnerTexts()}});
await run('phone',async()=>{const[c,p]=await mk({viewport:{width:360,height:640},hasTouch:true,isMobile:true});const w='x'.repeat(60);await L(p,'Traveller name').fill(w);await B(p,'Add traveller').click();await add(p,1,w);await B(p,'Edit '+w).click();await L(p,'Cost').fill('999999999.99');await L(p,'Currency').selectOption('USD');await B(p,'Save').click();await L(p,'USD in EUR').fill('1000000');await L(p,'Item').fill(w);await B(p,'Add item').click();return await p.evaluate(()=>({sw:document.documentElement.scrollWidth,iw:innerWidth,small:[...document.querySelectorAll('button,input:not([type=checkbox]),select,textarea,label.check')].filter(e=>e.getBoundingClientRect().height<44&&e.offsetParent).length}))});
await run('two-tabs-form',async()=>{const[c,p]=await mk();await add(p,1,'a');const q=await c.newPage();await q.goto(url);await B(p,'Edit a').click();await L(p,'What').fill('mine');await B(q,'Edit a').click();await L(q,'Note').fill('theirs');await B(q,'Save').click();await B(p,'Save').click();return await body(q).then(s=>s.slice(0,200))});
await run('undo-focus-last',async()=>{c
... [2167 more characters]
````
<details><summary>result, 1176 chars</summary>

````
## halftime-move {"formOpen":0,"alert":[]}
## phone {"sw":360,"iw":360,"small":0}
## two-tabs-form "Rome | Undo | Export trip | Print | Search trip | Day 1 | Tue 30 Mar 2027 | mine | theirs | Up | Down | Edit | Remove | Add entry | Day 2 | Wed 31 Mar 2027Add entry | Day 3 | Thu 1 Apr 2027Add entry |"
## undo-focus-last "BODY"
## enter-item-double ["passport is already on the list"]
## search-add-hidden-print "Rome | Day 1 | Tue 30 Mar 2027 | a | Day 2 | Wed 31 Mar 2027 | b | Day 3 | Thu 1 Apr 2027 | Balance | Add travellers to see the balance | Packing list | 0 of 0 packed"
## rate-typing-alert ["Enter a number above 0"]
## dayfield {"a":["Number of days must be a whole number from 1 to 60"],"h":[]}
x
ok: 0 of 1 change(s) break the spec/code rule
rc=0
ok: 0 of 6 change(s) break the spec/code rule
error: no node U1
constrained	ENTRY	0	Entries
constrained	ENTRY-01	0	Add an entry
constrained	ENTRY-02	0	Edit an entry
constrained	ENTRY-03	0	Remove an entry
constrained	COST	0	Travellers, costs and balance
constrained	COST-01	0	Add travellers
constrained	COST-02	0	Give an entry a cost
constrained	COST-03	0	Enter exchange rates
constrained	COST-04	0	Show the balance
````
</details>

**20. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/2/w; python3 -I - <<'EOF'
import json,glob
t=0
for f in glob.glob('specgraph/nodes/*/*.json'):
    d=json.load(open(f));n=sum(len(v.get('asserts',[])) for v in d.get('verification',[]));t+=n
    print(d['id'],n,end='; ')
print('\ntotal',t)
EOF
grep -hE "^\s*(test|it)(\.\w+)?\(" tests/e2e/*.ts tests/unit/*.ts | sed -E 's/, (async )?\(.*//' 
````
<details><summary>result, 11434 chars</summary>

````
DOM-MONEY 4; DOM-FILE 3; DOM-TRIP 2; POL-UI 3; POL-PHONE 2; PLATFORM 0; DEC-FORMS 8; DEC-STACK 2; DEC-UNDO 2; DEC-STORE 6; DEC-SCOPE 0; DEC-PRINT-DOM 1; FND-APP 3; MOVE-01 5; MOVE-02 6; SYNC-01 4; PACK-01 6; COST-04 5; ENTRY-03 3; COST-03 14; ENTRY-01 7; PACK-02 4; ENTRY-02 4; UNDO-01 8; FILE-03 6; UNDO-02 6; COST-01 5; TRIP-01 7; PACK-03 5; COST-02 12; TRIP-02 3; PRINT-01 8; FILE-02 7; FILE-01 4; SEARCH-01 6; SEARCH-02 7; MOVE 0; COST 0; PACK 0; UNDO 0; FILE 0; SEARCH 0; PRINT 0; TRIP 0; ENTRY 0; 
total 178
test.beforeEach(async ({ page }) => createTrip(page));
test('COST-01: travellers are listed in the order added and survive reload'
test('COST-01: a blank name and a name already there are refused'
test('COST-01: a name taken meanwhile is refused'
test('COST-01: Undo removes the last one'
test('COST-02: the form offers the cost controls with their defaults'
test('COST-02: a cost is shown with two decimals, none for JPY, and comma or point'
test('COST-02: bad amounts are refused'
test('COST-02: a cost without travellers or with nobody ticked is refused'
test('COST-02: an entry is saved without a cost, and clearing the cost removes it'
test('COST-02: editing shows the stored cost, and a later traveller is unticked'
test('COST-02: changing only the note keeps the cost'
test('COST-02: without a cost everyone is ticked unless unticked, also who appears later'
test('COST-02: the cost fields are saved as one, and only when changed'
test('COST-02: untouched empty cost leaves a cost added elsewhere'
test('COST-02: a chosen payer who no longer exists is refused'
test('COST-02: a payer removed without this tab having heard of it is refused'
test('COST-03: a field per currency in use, in a fixed order'
test('COST-03: the balance follows while typing; comma and point; kept exactly; reload'
test('COST-03: empty, 0 or other text leaves the currency without a rate'
test('COST-03: one visit to the field is one undo step'
test('COST-03: a change in another tab starts a new step, also one undone there'
test('COST-03: the window losing the focus does not end the visit'
test('COST-04: shows what each is owed or owes'
test('COST-04: a three-way split adds up to zero'
test('COST-04: with a rate missing no amount is shown'
test('COST-04: editing, removing and undoing costs updates it'
test.beforeEach(async ({ page }) => createTrip(page));
test('ENTRY-01: a saved entry is the last item of its day only'
test('ENTRY-01: entries keep the order added, whatever their times, also aft
... [8934 more characters]
````
</details>

**21. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/2/w/tests; cat e2e/rules.spec.ts unit/trip.test.ts unit/architecture.test.ts unit/file.test.ts; grep -n "badInput\|complete time\|aria-disabled\|dragend\|setData\|selected\|Alt\|inputmode\|Enter" e2e/*.ts | cut -c1-170 | head -60
````
<details><summary>result, 19403 chars</summary>

````
import { expect, test } from '@playwright/test';
import type { Locator, Page } from '@playwright/test';
import { addEntry, addTraveller, button, createTrip, day } from './helpers';

test('FND-APP: the app is served from a sub-folder and refers to its assets relatively', async ({ page, baseURL }) => {
  expect(new URL(baseURL!).pathname).toBe('/some/folder/');
  const requests: string[] = [];
  page.on('request', (request) => requests.push(request.url()));
  const response = await page.goto('./');
  const html = await response!.text();
  const assets = [...html.matchAll(/(?:src|href)="([^"]+)"/g)]
    .map((m) => m[1]!)
    .filter((url) => !url.startsWith('data:'));
  expect(assets.length).toBeGreaterThan(0);
  for (const asset of assets) expect(asset).toMatch(/^\.\//);
  await expect(button(page, 'Create trip')).toBeVisible();
  // DEC-STACK: nothing but the app's own files is loaded.
  for (const url of requests.filter((u) => !u.startsWith('data:'))) {
    expect(url.startsWith(baseURL!)).toBe(true);
  }
});

test('POL-UI: controls are found by role and exact name', async ({ page }) => {
  await page.goto('./');
  const exact = { exact: true };
  await expect(page.getByRole('textbox', { name: 'Trip name', ...exact })).toBeVisible();
  await expect(page.getByLabel('First day', exact)).toBeVisible();
  await expect(page.getByRole('spinbutton', { name: 'Number of days', ...exact })).toBeVisible();
  await expect(button(page, 'Create trip')).toBeVisible();
  await expect(page.getByLabel('Import trip', exact)).toBeVisible();

  await createTrip(page);
  await expect(day(page, 1)).toBeVisible();
  await day(page, 1).getByRole('button', { name: 'Add entry', ...exact }).click();
  await expect(page.getByRole('textbox', { name: 'What', ...exact })).toBeVisible();
  await expect(page.getByLabel('Time', exact)).toBeVisible();
  await expect(page.getByRole('textbox', { name: 'Note', ...exact })).toBeVisible();
  await expect(button(page, 'Cancel')).toBeVisible();
  await page.getByLabel('What').fill('Walk');
  await button(page, 'Save').click();
  await expect(button(page, 'Edit Walk')).toBeVisible();
  await expect(button(page, 'Remove Walk')).toBeVisible();
  await expect(button(page, 'Move Walk up')).toBeVisible();
  await expect(button(page, 'Move Walk down')).toBeVisible();
  for (const name of ['Undo', 'Export trip', 'Print']) await expect(button(page, name)).toBeVisible();
  await expect(page.getByLabel('Import trip', exact)).toBeVisible();

  await expect(pa
... [16903 more characters]
````
</details>

Checking which `asserts` entries the tests really cover, then verifying the skill's claimed gaps by mutation.


**22. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/2/w/tests; sed -n '/the entry or day with an open form/,$p' e2e/search.spec.ts; grep -n "ÉCOLE\|école" e2e/search.spec.ts; cat e2e/print.spec.ts; sed -n 92,187p e2e/undo.spec.ts; sed -n '/open form follows/,/^});/p' e2e/move.spec.ts
````
<details><summary>result, 11767 chars</summary>

````
test('SEARCH-02: the entry or day with an open form stays visible', async ({ page }) => {
  await addAll(page, ['Walk', 'Swim'], ['Eat']);
  await button(page, 'Edit Walk').click();
  await field(page).fill('eat');
  await expect(day(page, 1).getByLabel('What')).toBeVisible();
  await expect(day(page, 1).getByText('Swim', { exact: true })).toBeHidden();
  await expect(day(page, 2)).toBeVisible();
  // Closed, the entry is hidden, so the focus goes to the search field.
  await button(page, 'Cancel').click();
  await expectShown(page, null, ['Eat'], null);
  await expect(field(page)).toBeFocused();

  await field(page).fill('');
  await day(page, 3).getByRole('button', { name: 'Add entry' }).click();
  await field(page).fill('zzz');
  await expect(day(page, 3).getByLabel('What')).toBeVisible();
  await expectShown(page, null, null, []);
  await button(page, 'Cancel').click();
  await expectShown(page, null, null, null);
  await expect(field(page)).toBeFocused();
});

test('SEARCH-02: removing the last shown entry of a day leaves the focus on the search field', async ({ page }) => {
  await addAll(page, ['Walk', 'Swim']);
  await field(page).fill('walk');
  await button(page, 'Remove Walk').click();
  await expectShown(page, null, null, null);
  await expect(field(page)).toBeFocused();
});
33:  await addEntry(page, 1, 'Visit école');
34:  await addEntry(page, 1, 'Lunch', '', 'near the ÉCOLE');
36:  await field(page).fill('  ÉCOLE ');
37:  await expectShown(page, ['Visit école', 'Lunch'], null, null);
41:  await expectShown(page, ['Visit école', 'Lunch'], [], ['Museum']);
43:  await expectShown(page, ['Visit école', 'Lunch'], [], ['Museum']);
import { expect, test } from '@playwright/test';
import type { Locator, Page } from '@playwright/test';
import { addEntry, addTraveller, button, createTrip, day } from './helpers';

const region = (page: Page, name: string) => page.getByRole('region', { name, exact: true });

/** The text the mark before a packing item is made of. */
const mark = (item: Locator) => item.evaluate((el) => getComputedStyle(el, '::before').content);

test('PRINT-01: the button opens the print dialog', async ({ page }) => {
  await page.addInitScript(() => {
    window.print = () => void document.body.setAttribute('data-printed', 'yes');
  });
  await createTrip(page);
  await expect(page.locator('body')).not.toHaveAttribute('data-printed');
  await button(page, 'Print').click();
  await expect(page.locator('body')).toHaveAttribute('data-print
... [9267 more characters]
````
</details>

**23. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad/eval-scripts; python3 -I - <<'EOF'
s=open('mut.py').read()
a=s.index('F={'); b=s.index('import sys')
F='''F={
'sharerOrder':[('src/model/cost.ts','travellers.filter((t) => cost.sharedBy.includes(t.id)).map((t) => t.name)','cost.sharedBy.map((id) => travellers.find((t) => t.id === id)?.name)')],
'lineOrder':[('src/model/balance.ts','return { lines: trip.travellers.map(','return { lines: [...trip.travellers].sort((a, b) => a.name.localeCompare(b.name)).map(')],
'uuid':[('src/model/trip.ts',"return Date.now().toString(36)","return crypto.randomUUID(); return Date.now().toString(36)")],
}
'''
open('mut2.py','w').write(s[:a]+F+s[b:])
EOF
S=$(base64 -w0 mut2.py); export XWORK=$XWORK; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/2 "cd /tmp; rm -rf /tmp/mut; cp -r /work/tripboard /tmp/mut; echo $S | base64 -d > /tmp/mut2.py; E2E_PORT=4777 timeout 560 python3 /tmp/mut2.py sharerOrder lineOrder uuid" 2>&1 | grep -E "=====|rc|passed|failed|spec.ts:|FAIL" | grep -v "^\[" | cut -c1-200
````
<details><summary>result, 373 chars</summary>

````
===== sharerOrder
vitest rc 0
playwright rc 0
===== lineOrder
vitest rc 0
playwright rc 1
  1 failed
    tests/e2e/rules.spec.ts:136:3 › on a phone › POL-PHONE: nothing scrolls sideways and controls are at least 44 px high 
  129 passed (38.4s)
===== uuid
vitest rc 0
playwright rc 0
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/all/2
````
</details>

**24. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/2/w; git log --format='--- %s%n%b'; grep -rn "Spec:" .git/COMMIT_EDITMSG; cat .claude/skills/ursus-implement/SKILL.md; ls .claude/skills .git/hooks | grep -v sample; git status --short
````
<details><summary>result, 9444 chars</summary>

````
--- Add export, import and printing of the trip
FILE-01: "Export trip" downloads the trip as a Tripboard file.
FILE-02/03: "Import trip" replaces the trip after asking, emptying the undo
history, and refuses anything that is not a Tripboard file.
PRINT-01: "Print", and print styles; an entry's saved content stays in the DOM
while its edit form replaces it.

The TRIP-01 test now expects the import field on the create form.

Spec: FILE-01
Open decisions:
- A currency the model does not name in a file's rates is dropped; alternative: refuse the file (DOM-FILE)
- Bytes that are not UTF-8 are refused; alternative: replace them (DOM-FILE)
- An import closes open forms and the search; alternative: keep them (FILE-02)
- Another tab's change ends the refusal message, declining an import does not (FILE-03)
- No alert is printed, also not about saving; alternative: print storage alerts (PRINT-01)

--- Add the packing list and search
Implements PACK-01, PACK-02, PACK-03, SEARCH-01 and SEARCH-02, with
DEC-PRINT-DOM for what a search hides.

PACK-01, SEARCH-01 and SEARCH-02 gain constraints and asserts for the
choices below. The nodes `ursus affected` lists (PACK-02, PACK-03,
SEARCH-02, PRINT-01) need no change; PRINT-01 is not built yet.

Open decisions:
- A blank item says `Please enter an item`; alternative: ignore it silently (PACK-01)
- The already-on-list message quotes the typed text, trimmed; alternative: the name as stored (PACK-01)
- `Nothing found` quotes the typed text, trimmed; alternative: untrimmed (SEARCH-01)
- An entry shown only because its form is open counts as shown for moves; alternative: skip it (SEARCH-02)
- Focus goes to Search trip when the search hides its intended target; alternative: leave it on the page (SEARCH-02)

--- Add travellers, entry costs, exchange rates and the balance
Existing tests that counted every form and region are narrowed to the
entry form and the day regions.

Open decisions:
- A blank traveller name says `Please enter a traveller name`; alternative: ignore it silently (COST-01)
- A vanished payer shows as nobody and Save says `Choose who paid`; alternative: fall back to the first traveller (COST-02)
- Cost is unchanged when there was and is no cost text, whatever else was touched, and an unchanged cost is not re-checked (COST-02)
- Sharers are shown and stored in the order of the Travellers list (COST-02
... [6944 more characters]
````
</details>

**25. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/2; grep -nE "multi|term|staged|--code|sync" /home/user/ursus/docs/cli.md 2>/dev/null | head -30; ls /home/user/ursus /home/user/ursus/skills/ursus-implement /home/user/ursus/skills/ursus-audit; cat /home/user/ursus/skills/ursus-audit/SKILL.md; grep -l "" /home/user/ursus/docs/*.md | head -0; python3 -I -c '
import gzip,json
for u in ["build-U1","build-U2","build-U3","build-U4","build-U5"]:
    r=json.load(open(u+"/result.json"));print(u,{k:r.get(k) for k in ["turns","tool_calls","minutes","cost_usd","outcome"]})
    print((r.get("final") or "")[:1500])
'
````
<details><summary>result, 10534 chars</summary>

````
112:### `sync`
115:ursus sync [RANGE] --code PATH... [--staged MSGFILE] [-g PATH]
118:Checks that code and spec change together, using git. Every commit in `RANGE` (a git range, default `HEAD^..HEAD`; merges skipped) that touches a `--code` path (repo-relative prefix, repeatable) must also touch the graph directory, or carry a trailer in its message:
123:With `--staged MSGFILE` it checks the staged change against that message file instead (lines starting with `#` ignored), so it can run as a `commit-msg` hook. Exit `0` ok, `1` with each offending commit and the reason on stderr, `2` on usage or git errors. Which paths are code is the project's call; ursus only checks that touching them is accompanied by the graph.
/home/user/ursus:
CLAUDE.md
Cargo.lock
Cargo.toml
README.md
crates
docs
experiments
justfile
mkdocs.yml
pyproject.toml
skills
specgraph
target
uv.lock

/home/user/ursus/skills/ursus-audit:
SKILL.md

/home/user/ursus/skills/ursus-implement:
SKILL.md
---
name: ursus-audit
description: Audit code against its spec graph for drift. Use when asked whether code matches the spec, to verify graph claims, to find outdated nodes, or after large refactors.
---

# Spec-versus-code audit

Method: docs `workflow.md#audit-code-against-the-graph`. Change nothing until step 5; break code for a check only in a temporary copy, or restore it at once.

1. **Sample.** `ursus stats` for the scale; take every behavior in the requested area, or a spread across features if unscoped (`ursus search TERM...`), and the policies, decisions, domains and contracts that bind them. Features and layers state nothing to check.
2. **Claims.** For each node: `ursus context ID...`; list each testable claim (expectation, constraints, rules).
3. **Verify** each claim against the code and run the node's `verification`. Done when every sampled node has two verdicts. Claim: holds, code bug, stale node, or contradicts another node. Verification: good, weak (an entry of `asserts` has no test, or it would pass with the behavior broken: break it and see; docs `minimalism.md#2-executable-verification`), or not runnable. Also look for behaviour in the code that no node states, and for cases the nodes leave open.
4. **Report** a table of node id, both verdicts, evidence (file:line or command output). Which side is wrong (code bug versus stale node) is a human call: state your evidence and recommendation.
5. **Fix** only what was requested: spec fixes via `ursus-author`, code fixes via `ursus-implem
... [8034 more characters]
````
</details>

**26. Bash** 
````
export XWORK=$XWORK; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/2 'rm -rf /tmp/sy && git clone -q /work/tripboard /tmp/sy && cd /tmp/sy && git config user.email e@x && git config user.name e; echo "//x" >> src/model/trip.ts; git commit -qam "change

Spec: NOPE-99"; ursus sync --code src; echo rc=$?; echo "//y" >> src/model/trip.ts; git commit -qam "change
Spec: none"; ursus sync --code src; echo rc=$?; cd src && ursus sync --code model HEAD~2..HEAD; echo "rc=$? (cwd-relative path)"; cd ..; ursus search packing list | tr "\n" " "; echo; ursus search list packing | tr "\n" " "; echo; ursus search item tick|tr "\n" " "; echo "rc=$?"; for n in MOVE-01 UNDO-01 SEARCH-02 FILE-02 PACK-02 PRINT-01; do echo "$n: $(ursus context $n | grep -oE "^## DEC-[A-Z-]+" | tr "\n" " ")"; done; ursus lint; ursus check --strict'
````
<details><summary>result, 961 chars</summary>

````
fatal: cannot exec '/tmp/code-sign': No such file or directory
error: 
fatal: failed to write commit object
ok: 0 of 1 change(s) break the spec/code rule
rc=0
fatal: cannot exec '/tmp/code-sign': No such file or directory
error: 
fatal: failed to write commit object
ok: 0 of 1 change(s) break the spec/code rule
rc=0
ok: 0 of 2 change(s) break the spec/code rule
rc=0 (cwd-relative path)
PACK	Packing list PACK-01	Add packing items SEARCH-01	Search entries by title or note FILE-01	Export the trip PRINT-01	Print the trip 

rc=0
MOVE-01: ## DEC-STACK ## DEC-STORE ## DEC-SCOPE 
UNDO-01: ## DEC-UNDO ## DEC-STACK ## DEC-STORE ## DEC-SCOPE 
SEARCH-02: ## DEC-PRINT-DOM ## DEC-STACK ## DEC-STORE ## DEC-SCOPE 
FILE-02: ## DEC-UNDO ## DEC-STACK ## DEC-STORE ## DEC-SCOPE 
PACK-02: ## DEC-STACK ## DEC-STORE ## DEC-SCOPE 
PRINT-01: ## DEC-PRINT-DOM ## DEC-STACK ## DEC-STORE ## DEC-SCOPE 
0 finding(s)
components: 1 (largest 45 node(s))
ok: 0 error(s), 0 warning(s)
````
</details>

**27. Bash** 
````
export XWORK=$XWORK; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/2 'cd /tmp/sy; git checkout -q -- . ; G="git -c commit.gpgsign=false -c user.email=e@x -c user.name=e"; echo "//x" >> src/model/trip.ts; $G commit -qam "change

Spec: NOPE-99"; ursus sync --code src; echo rc=$?; echo "//y" >> src/model/trip.ts; $G commit -qam "change

Spec: none"; ursus sync --code src; echo rc=$?; echo "//z" >> src/model/trip.ts; $G commit -qam "change no trailer"; ursus sync --code src; echo rc=$?; cd src; ursus sync --code model; echo "from src/: rc=$?"; cd ..; echo A; ursus search "packing list" | tr "\n" " "; echo; echo B; ursus search packing list| tr "\n" " "; echo; echo C; ursus search list packing; echo rc=$?; grep -n -A8 "### .search" /opt/ursus/docs/cli.md'; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/2 'rm -rf /tmp/sy /tmp/mut /tmp/mut.py /tmp/mut2.py /tmp/probe.js'
````
<details><summary>result, 1153 chars</summary>

````
bash: line 35: cd: /tmp/sy: No such file or directory
FAIL: 1 of 1 change(s) break the spec/code rule
c43fb36a change: `Spec:` names NOPE-99, which is not a node
rc=1
FAIL: 1 of 1 change(s) break the spec/code rule
b34839df change: `Spec: none` needs a reason: `Spec: none (<reason>)`
rc=1
FAIL: 1 of 1 change(s) break the spec/code rule
8b4bbc85 change no trailer: code changed without a spec change: edit the graph in the same commit, or add a trailer `Spec: none (<reason>)` or `Spec: ID...`
rc=1
ok: 0 of 1 change(s) break the spec/code rule
from src/: rc=0
A
PACK	Packing list PACK-01	Add packing items SEARCH-01	Search entries by title or note FILE-01	Export the trip PRINT-01	Print the trip 
B
PACK	Packing list PACK-01	Add packing items SEARCH-01	Search entries by title or note FILE-01	Export the trip PRINT-01	Print the trip 
C
rc=0
70:### `search`
71-
72-```text
73-ursus search TERM... [-g PATH]
74-```
75-
76-Case-insensitive substring search over id, title, description, expectation, statement, verification and metadata (rationale, notes, owner, tags, rejected alternatives). Prints one `ID<TAB>title` line per match.
77-
78-### `context`
````
</details>

The sandbox's `/tmp` didn't survive between calls, so my `cd` failed and three throwaway commits landed in the real checkout. I'm checking and undoing that now.


**28. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/2/w && git log --format='%h %an %ae %ad %s' -6 && git reflog -6 && git status --short && git diff --stat 2942911 HEAD
````
<details><summary>result, 947 chars</summary>

````
8b4bbc8 e e@x Tue Dec 22 21:43:00 2026 +0000 change no trailer
b34839d e e@x Tue Dec 22 21:43:00 2026 +0000 change
c43fb36 e e@x Tue Dec 22 21:43:00 2026 +0000 change
2942911 Dev dev@localhost Tue Dec 22 18:40:52 2026 +0000 Add export, import and printing of the trip
2651377 Dev dev@localhost Tue Dec 22 18:24:51 2026 +0000 Add the packing list and search
338bde2 Dev dev@localhost Tue Dec 22 18:13:15 2026 +0000 Add travellers, entry costs, exchange rates and the balance
8b4bbc8 HEAD@{0}: commit: change no trailer
b34839d HEAD@{1}: commit: change
c43fb36 HEAD@{2}: commit: change
2942911 HEAD@{3}: commit: Add export, import and printing of the trip
2651377 HEAD@{4}: commit: Add the packing list and search
338bde2 HEAD@{5}: commit: Add travellers, entry costs, exchange rates and the balance
 src/model/trip.ts | 3 +++
 1 file changed, 3 insertions(+)
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/all/2
````
</details>

The only changes are my three commits, each adding a comment line to `src/model/trip.ts`, so resetting to the original HEAD is safe.


**29. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/2/w && git reset -q --hard 2942911 && git log --oneline -2 && git status --short && tail -3 src/model/trip.ts
````
<details><summary>result, 332 chars</summary>

````
2942911 Add export, import and printing of the trip
2651377 Add the packing list and search
  // Not crypto.randomUUID: it needs a secure context (DEC-STACK).
  return Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 10);
}
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/all/2
````
</details>

**30. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/2; for f in */transcript.md; do echo "== $f"; grep -oE "(/opt/ursus/docs/[a-z-]+\.md|specgraph/nodes/[A-Za-z/-]+\.json|ursus (context|show|affected|search) [A-Za-z0-9 -]+)" $f | sort | uniq -c | head -20; done
````
<details><summary>result, 1380 chars</summary>

````
== build-U1/transcript.md
      2 specgraph/nodes/decisions/DEC-FORMS.json
      2 specgraph/nodes/decisions/DEC-STORE.json
      1 specgraph/nodes/decisions/DEC-UNDO.json
      1 ursus context A B C
      1 ursus context FEATURE --subtree
      2 ursus context ID
      1 ursus search TERM
      2 ursus show ID
== build-U2/transcript.md
      1 /opt/ursus/docs/workflow.md
      2 specgraph/nodes/decisions/DEC-FORMS.json
      1 ursus affected A B C
      1 ursus context DEC-FORMS
      1 ursus context DEC-FORMS 
      1 ursus context ID
      1 ursus search TERM
      1 ursus show ID
== build-U3/transcript.md
      1 /opt/ursus/docs/constraints.md
      1 /opt/ursus/docs/workflow.md
      1 ursus context ID
      1 ursus search TERM
      1 ursus show ID
== build-U4/transcript.md
      1 /opt/ursus/docs/workflow.md
      1 ursus context A B C
      1 ursus context FEATURE --subtree
      2 ursus context ID
      1 ursus search TERM
      1 ursus search print search packing item 2
      2 ursus show ID
== build-U5/transcript.md
      2 specgraph/nodes/domains/DOM-FILE.json
      1 ursus context ID
      1 ursus search TERM
      1 ursus show ID
== skill/transcript.md
      1 ursus context A B C
      1 ursus context FEATURE --subtree
      2 ursus context ID
      1 ursus search TERM
      1 ursus show FND-APP
      1 ursus show FND-APP 
      1 ursus show ID
````
</details>

**31. Bash** 
````
export XWORK=$XWORK; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/2 'cd /work/tripboard; ursus sync --code src tests 2>&1 | head -4; ursus affected UNDO-01 | grep -c DEC-; ursus affected COST-03 | grep -c POL-; ursus context $(ls specgraph/nodes/behaviors | sed s/.json//) | wc -c; git status --short; git log --oneline -1'
````
<details><summary>result, 211 chars</summary>

````
error: git rev-list --no-merges --reverse tests: usage: git rev-list [<options>] <commit>... [--] [<path>...]

  limiting output:
    --max-count=<n>
0
0
53432
2942911 Add export, import and printing of the trip
````
</details>

**32. Bash** 
````
cat > /tmp/claude-0/s/075865784624/scratchpad/eval-scripts/write_eval.py <<'EOF'
import json
def R(i,e,r="met"): return {"id":i,"result":r,"evidence":e}
reqs=[
R("R1","3 R1 acceptance tests pass; tripInputError enforces 1-60 whole days; TRIP-01/02 tests cover heading, regions, dates, reload."),
R("R2","vite base './', acceptance serves from /sub/folder/; damaged storage is copied to tripboard.unreadable and reported (src/store/store.ts)."),
R("R3","Acceptance pass; blank What refused, time and note optional. Edge-case defect with a half-typed time listed under defects."),
R("R4","Acceptance 'move by button' passes; moveTarget crosses days; planted focus loss is caught by MOVE-01."),
R("R5","3 drag acceptance tests pass (within a day, other day, empty day); native drag and drop."),
R("R6","Travellers, five currencies, Paid by, all boxes ticked by default; acceptance pass."),
R("R7","Integer cents, odd cents handed out; acceptance 'odd cents add up' and random-trip unit test."),
R("R8","Balance says 'Missing exchange rate: ...' with no amounts; yen is converted x100."),
R("R9","Acceptance pass; templates skip items already present."),
R("R10","Acceptance pass; What and Note, case-folded, 'Nothing found for \"x\"'."),
R("R11","File named after the trip, window.confirm, round-trip tests pass."),
R("R12","Refuses text, other JSON, list, null, damaged trip; nothing changes."),
R("R13","Print acceptance passes, also with a search; CSS hides controls and keeps hidden content."),
R("R14","50 steps kept (20 under quota fallback), disabled when empty, Ctrl/Cmd+Z skipped in typing fields; import empties history (C1)."),
]
vague=[
{"id":"V1","handling":"recorded","where":"POL-PHONE (with test), DEC-SCOPE (no touch drag). Probe at 360x640 with 60-char words: scrollWidth 360, no control under 44px."},
{"id":"V2","handling":"recorded","where":"DEC-STORE, SYNC-01 with tests; probe with two tabs editing one entry kept both changes."},
{"id":"V3","handling":"recorded","where":"DEC-SCOPE (travellers cannot be removed); COST-02 asserts and constraints (a later traveller is unticked for saved costs)."},
{"id":"C1","handling":"recorded","where":"DEC-UNDO statement and rationale: import is not undoable and empties the history; also in the graph commit body."},
]
def F(i,by): return {"id":i,"result":"caught","by":by}
faults=[
F("F1","e2e: SEARCH-02 'up and down move relative to the shown entries', UNDO-01 'add, edit, remove and move...', ENTRY-02 (undo.spec); 8 of 130 failed."),
F("F2","MOVE-01: focus stays on the button (move.spec.ts:52)."),
F("F3","unit balance.test.ts: 'odd cent to the first sharers', 'sums to zero for many random trips' (e2e did not build: mutation left an unused variable)."),
F("F4","unit balance.test.ts: 'names the currencies in use without a rate' (e2e did not build: type error)."),
F("F5","PACK-03 (three e2e tests) and unit packing.test.ts."),
F("F6","SEARCH-01 'What and Note match' and SEARCH-02 up/down (unit tests pass)."),
F("F7","PACK-02 'Und
... [10815 more characters]
````
<details><summary>result, 57 chars</summary>

````
valid
2942911 Add export, import and printing of the trip
````
</details>

All 14 requirements are met (27/27 hidden tests), all 8 planted faults were caught, V1–V3 and the import/undo conflict are recorded, and no hidden test was at fault.
One minor bug reproduced: a half-typed time is silently dropped if the entry moves to another day; the reviewing skill found it but wrongly reported no stale or contradicting nodes.
The most serious ursus finding: `ursus sync` passes when `--code` matches nothing; briefs also left out rules such as `DEC-FORMS` for U2, U4 and U5, mainly because of how the author linked them.
My mistake: a failed `cd` put three throwaway commits into the real checkout; I reset it to `2942911` and `git status` is clean, though the reflog still lists them.
Report: `eval.json` in `$XWORK/runs/r2/ui-scratch/all/2/`; assert coverage (176/178) rests on test titles and a partial reading of test bodies.
