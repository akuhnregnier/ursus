# ui-scratch / quality-2


**1. Bash** 
````
cd /work/review; cat request.md; ls; ls start; wc -l *.patch; cat A.patch
````
<details><summary>result, 1541 chars</summary>

````
<persisted-output>
Output too large (94.7KB). Full output saved to: /root/.claude/projects/-work-review/61f4e93b-fe99-489d-84b2-b842e48368b3/tool-results/bryjc0of8.txt

Preview (first 2KB):
# Tripboard: plan a trip together at one screen

We plan our trips sitting together in front of one laptop. Spreadsheets are too fiddly. Build **Tripboard**, a web app that runs entirely in the browser: no server, no accounts, one trip at a time, everything saved in the browser right away.

Setup: React with TypeScript. `npm install`, `npm run build` puts a static site into `dist/`, `npm test` runs the tests. It must work when `dist/` is served from any folder.

**Trip.** At first there is a form with "Trip name", "First day" (a date) and "Number of days" (1 to 60) and the button "Create trip". After that, the trip name is the main heading and there is one region per day, called "Day 1", "Day 2" and so on, which also shows the date.

**Entries.** Each day has a button "Add entry" that opens a form with "What", "Time" (optional) and "Note" (optional) and a "Save" button. The entries of a day are a list, in the order in which people put them. Each has the buttons "Edit <what>" and "Remove <what>".

**Moving things.** Entries can be dragged with the mouse to any place in any day. The same works without a mouse: each entry has "Move <what> up" and "Move <what> down". At the top or bottom of a day an entry goes on into the neighbouring day. The focus stays on the button, so that one can press it several times.

...
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/review; cat B.patch
````
<details><summary>result, 2208 chars</summary>

````
<persisted-output>
Output too large (201.7KB). Full output saved to: /root/.claude/projects/-work-review/61f4e93b-fe99-489d-84b2-b842e48368b3/tool-results/bvxkzh8ud.txt

Preview (first 2KB):
diff --git a/.gitignore b/.gitignore
new file mode 100644
index 0000000..f0a232b
--- /dev/null
+++ b/.gitignore
@@ -0,0 +1,4 @@
+node_modules/
+dist/
+test-results/
+playwright-report/
diff --git a/index.html b/index.html
new file mode 100644
index 0000000..5b3af6d
--- /dev/null
+++ b/index.html
@@ -0,0 +1,13 @@
+<!doctype html>
+<html lang="en">
+  <head>
+    <meta charset="UTF-8" />
+    <meta name="viewport" content="width=device-width, initial-scale=1" />
+    <link rel="icon" href="data:," />
+    <title>Tripboard</title>
+  </head>
+  <body>
+    <div id="root"></div>
+    <script type="module" src="/src/main.tsx"></script>
+  </body>
+</html>
diff --git a/package.json b/package.json
new file mode 100644
index 0000000..6d27697
--- /dev/null
+++ b/package.json
@@ -0,0 +1,29 @@
+{
+  "name": "tripboard",
+  "private": true,
+  "version": "0.1.0",
+  "type": "module",
+  "engines": {
+    "node": ">=22"
+  },
+  "scripts": {
+    "dev": "vite",
+    "typecheck": "tsc --noEmit",
+    "build": "tsc --noEmit && vite build",
+    "test": "vitest run && playwright test"
+  },
+  "dependencies": {
+    "react": "^19.3.1",
+    "react-dom": "^19.3.1"
+  },
+  "devDependencies": {
+    "@playwright/test": "^1.63.0",
+    "@types/node": "^22.20.8",
+    "@types/react": "^19.3.4",
+    "@types/react-dom": "^19.3.0",
+    "@vitejs/plugin-react": "^6.4.0",
+    "typescript": "^7.1.2",
+    "vite": "^8.4.5",
+    "vitest": "^5.1.2"
+  }
+}
diff --git a/playwright.config.ts b/playwright.config.ts
new file mode 100644
index 0000000..298c76a
--- /dev/null
+++ b/playwright.config.ts
@@ -0,0 +1,25 @@
+import { existsSync } from 'node:fs';
+import { defineConfig } from '@playwright/test';
+
+const CHROMIUM = '/opt/pw-browsers/chromium';
+const PORT = Number(process.env.E2E_PORT ?? 4317);
+/** Never the server root: the built app has to work from any folder. */
+const FOLDER = '/some/folder/';
+const url = `http://localhost:${PORT}${FOLDER}`;
+
+export default defineConfig({
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/review; cat request.md
````
<details><summary>result, 3307 chars</summary>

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
... [807 more characters]
````
</details>

**4. Bash** 
````
cd /work/review; find start A B -type f -not -path '*/node_modules/*' -not -path '*/.git/*' -not -path '*/dist/*' | xargs wc -c
````
<details><summary>result, 2983 chars</summary>

````
   778 A/tsconfig.tsbuildinfo
   335 A/index.html
    66 A/.prettierrc.json
   514 A/playwright.config.ts
135686 A/package-lock.json
  7268 A/src/App.test.tsx
  3477 A/src/store.test.ts
  4275 A/src/store.ts
  2533 A/src/styles.css
  1441 A/src/App.tsx
   236 A/src/main.tsx
  1205 A/src/components/ImportField.tsx
  9519 A/src/components/Days.tsx
  1330 A/src/components/Travellers.tsx
  2910 A/src/components/TripView.tsx
  1823 A/src/components/ExchangeRates.tsx
  4623 A/src/components/EntryForm.tsx
   726 A/src/components/Balance.tsx
  2301 A/src/components/Packing.tsx
  1600 A/src/components/CreateTrip.tsx
   304 A/src/model/id.ts
   753 A/src/model/packing.ts
  1117 A/src/model/types.ts
  1726 A/src/model/file.test.ts
   287 A/src/model/search.ts
   736 A/src/model/dates.ts
  3237 A/src/model/money.test.ts
  3707 A/src/model/actions.test.ts
  6968 A/src/model/actions.ts
  4351 A/src/model/money.ts
  4076 A/src/model/file.ts
   217 A/src/test-setup.ts
   352 A/vite.config.ts
    67 A/.gitignore
    67 A/.prettierignore
   429 A/eslint.config.js
   559 A/tsconfig.json
105744 A/test-results/screen.png
 76073 A/test-results/phone.png
 52144 A/test-results/print.png
 98539 A/test-results/search.png
    45 A/test-results/.last-run.json
  5630 A/e2e/tripboard.spec.ts
   824 A/e2e/serve.js
  1161 A/package.json
  2117 A/README.md
   332 B/index.html
   744 B/playwright.config.ts
 54483 B/package-lock.json
  1099 B/scripts/serve.mjs
  3798 B/tests/unit/balance.test.ts
  9939 B/tests/unit/store.test.ts
  1065 B/tests/unit/packing.test.ts
  3319 B/tests/unit/file.test.ts
  4380 B/tests/unit/trip.test.ts
   886 B/tests/unit/architecture.test.ts
  8459 B/tests/e2e/rules.spec.ts
  9354 B/tests/e2e/file.spec.ts
  9945 B/tests/e2e/entry.spec.ts
  2103 B/tests/e2e/helpers.ts
 11551 B/tests/e2e/move.spec.ts
  4832 B/tests/e2e/trip.spec.ts
  3226 B/tests/e2e/sync.spec.ts
  4946 B/tests/e2e/packing.spec.ts
 18636 B/tests/e2e/cost.spec.ts
  5142 B/tests/e2e/print.spec.ts
 10170 B/tests/e2e/search.spec.ts
  7395 B/tests/e2e/undo.spec.ts
   325 B/src/main.tsx
  1975 B/src/ui/ImportTrip.tsx
  2655 B/src/ui/styles.css
  1528 B/src/ui/Travellers.tsx
 11621 B/src/ui/TripView.tsx
  1278 B/src/ui/App.tsx
  1983 B/src/ui/ExchangeRates.tsx
  4513 B/src/ui/EntryForm.tsx
   697 B/src/ui/Balance.tsx
  2753 B/src/ui/useDragAndDrop.ts
  1290 B/src/ui/CreateTripForm.tsx
   584 B/src/ui/downloadTrip.ts
  1279 B/src/ui/useUndoKey.ts
  2304 B/src/ui/Packing.tsx
   715 B/src/store/browser.ts
  
... [483 more characters]
````
</details>

**5. Bash** 
````
cd /work/review/A; cat src/store.ts src/model/types.ts src/model/actions.ts
````
<details><summary>result, 12359 chars</summary>

````
import { apply, type Action } from './model/actions';
import { readTrip } from './model/file';
import type { Trip } from './model/types';

export const STORAGE_KEY = 'tripboard';
export const BACKUP_KEY = 'tripboard.unreadable';
export const UNDO_LIMIT = 100;

interface Saved {
  trip: Trip | null;
  history: Trip[];
  /** Set while consecutive changes of one field count as a single undo step. */
  merge: string | null;
}

export interface State {
  trip: Trip | null;
  canUndo: boolean;
  problem: string | null;
}

const EMPTY: Saved = { trip: null, history: [], merge: null };

export const NOT_SAVED =
  'That change could not be saved (the browser storage is full or blocked), so it was not made.';
export const UNREADABLE =
  'The trip saved in this browser cannot be read. It is kept aside; you can start again or import a file.';

/**
 * The trip and its undo history live in localStorage. Every change reads what is stored,
 * changes that and writes it back in one go, so that a second tab never overwrites
 * what the first one has saved.
 */
export function createStore() {
  const listeners = new Set<() => void>();
  let raw: string | null = null;
  let saved = EMPTY;
  let problem: string | null = null;
  let state: State;

  function publish() {
    state = { trip: saved.trip, canUndo: saved.history.length > 0, problem };
    listeners.forEach((listener) => listener());
  }

  function read(): boolean {
    let text: string | null;
    try {
      text = localStorage.getItem(STORAGE_KEY);
    } catch {
      return false;
    }
    if (text === raw) return false;
    raw = text;
    saved = EMPTY;
    if (text === null) return true;
    try {
      const data = JSON.parse(text) as Saved;
      saved = {
        trip: data.trip === null ? null : readTrip(data.trip),
        history: data.history.map(readTrip),
        merge: data.merge,
      };
    } catch {
      problem = UNREADABLE;
      try {
        localStorage.setItem(BACKUP_KEY, text);
      } catch {
        // Nothing more can be done; the original stays until the next change.
      }
    }
    return true;
  }

  function write(next: Saved): void {
    let history = next.history;
    for (;;) {
      const text = JSON.stringify({ ...next, history });
      try {
        localStorage.setItem(STORAGE_KEY, text);
        raw = text;
        saved = { ...next, history };
        problem = null;
        break;
      } catch {
        // Full: forget the oldest undo steps before giving up.
       
... [9859 more characters]
````
</details>

**6. Bash** 
````
cd /work/review/A/src; cat model/money.ts model/file.ts model/dates.ts model/search.ts model/packing.ts model/id.ts
````
<details><summary>result, 10506 chars</summary>

````
import { CURRENCIES, type Currency, type Trip, type ForeignCurrency } from './types';

export const MAX_AMOUNT = 100_000_000_000;

export function decimals(currency: Currency): number {
  return currency === 'JPY' ? 0 : 2;
}

/** Reads "12", "12.5" or "12,50" as an amount in the smallest unit, or null. */
export function parseAmount(text: string, currency: Currency): number | null {
  const match = /^(\d+)(?:[.,](\d*))?$/.exec(text.trim());
  if (!match) return null;
  const places = decimals(currency);
  const fraction = match[2] ?? '';
  if (fraction.length > places) return null;
  const amount = Number(match[1] + fraction.padEnd(places, '0'));
  return amount <= MAX_AMOUNT ? amount : null;
}

export function formatAmount(amount: number, currency: Currency): string {
  return (amount / 10 ** decimals(currency)).toFixed(decimals(currency));
}

const RATE_PLACES = 10;

/** A positive decimal number in normal form ("0.92"), or null. */
export function parseRate(text: string): string | null {
  const match = /^(\d{0,9})(?:[.,](\d{0,10}))?$/.exec(text.trim());
  if (!match) return null;
  const whole = (match[1] ?? '').replace(/^0+(?=\d)/, '') || '0';
  const fraction = (match[2] ?? '').replace(/0+$/, '');
  if (whole === '0' && fraction === '') return null;
  return fraction ? `${whole}.${fraction}` : whole;
}

function scaledRate(rate: string): bigint {
  const [whole, fraction = ''] = rate.split('.');
  return BigInt(whole + fraction.padEnd(RATE_PLACES, '0'));
}

export function currenciesInUse(trip: Trip): ForeignCurrency[] {
  const used = new Set(trip.days.flat().map((entry) => entry.cost?.currency));
  return CURRENCIES.filter((c): c is ForeignCurrency => c !== 'EUR' && used.has(c));
}

type Fraction = [numerator: bigint, denominator: bigint];

function gcd(a: bigint, b: bigint): bigint {
  while (b) [a, b] = [b, a % b];
  return a < 0n ? -a : a;
}

function add([a, b]: Fraction, [c, d]: Fraction): Fraction {
  const numerator = a * d + c * b;
  const denominator = b * d;
  const divisor = gcd(numerator, denominator) || 1n;
  return [numerator / divisor, denominator / divisor];
}

export type Balance =
  | { missing: ForeignCurrency[] }
  | { missing: null; lines: { id: string; name: string; cents: number }[] };

/**
 * What everyone is owed (positive) or owes (negative), in euro cents. Sums are exact
 * fractions and are only rounded at the end, so that the result adds up to zero.
 */
export function balance(trip: Trip): Balance {
  const costs = trip
... [8006 more characters]
````
</details>

**7. Bash** 
````
cd /work/review/A/src; cat App.tsx main.tsx components/{TripView,Days,EntryForm}.tsx
````
<details><summary>result, 18722 chars</summary>

````
import { useEffect, useState, useSyncExternalStore } from 'react';
import { CreateTrip } from './components/CreateTrip';
import { ImportField } from './components/ImportField';
import { TripView } from './components/TripView';
import { createStore } from './store';

export function App() {
  const [store] = useState(createStore);
  const { trip, canUndo, problem } = useSyncExternalStore(
    store.subscribe,
    store.getState,
  );

  useEffect(() => {
    // Changes made in other tabs. The others cover tabs that a phone had put to sleep.
    const events = ['storage', 'focus', 'pageshow'] as const;
    events.forEach((name) => window.addEventListener(name, store.refresh));
    store.refresh();
    return () =>
      events.forEach((name) => window.removeEventListener(name, store.refresh));
  }, [store]);

  useEffect(() => {
    document.title = trip ? `${trip.name} – Tripboard` : 'Tripboard';
  }, [trip]);

  return (
    <>
      {problem && (
        <p role="alert" className="problem">
          {problem}
        </p>
      )}
      {trip ? (
        // Keyed, so that open forms and the search do not carry over to another trip.
        <TripView key={trip.id} trip={trip} canUndo={canUndo} store={store} />
      ) : (
        <main>
          <h1>Tripboard</h1>
          <CreateTrip onCreate={store.create} />
          <ImportField trip={null} onImport={store.replace} />
        </main>
      )}
    </>
  );
}
import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { App } from './App';
import './styles.css';

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
import { useEffect, useState } from 'react';
import { fileName, toFile } from '../model/file';
import { matches } from '../model/search';
import type { Trip } from '../model/types';
import type { Store } from '../store';
import { Balance } from './Balance';
import { Days } from './Days';
import { ImportField } from './ImportField';
import { Packing } from './Packing';
import { Travellers } from './Travellers';

interface Props {
  trip: Trip;
  canUndo: boolean;
  store: Store;
}

/** Fields in which Ctrl+Z belongs to the browser: it takes back the typing. */
function isTyping(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  if (target instanceof HTMLInputElement) {
    return !['button', 'checkbox', 'radio', 'file', 'submit'].includes(target.type);
  }
  return target
... [16222 more characters]
````
</details>

**8. Bash** 
````
cd /work/review/A; cat src/components/{Travellers,ExchangeRates,Balance,Packing,CreateTrip,ImportField}.tsx src/styles.css vite.config.ts playwright.config.ts package.json tsconfig.json .gitignore e2e/serve.js
````
<details><summary>result, 14990 chars</summary>

````
import { useState, type FormEvent } from 'react';
import { sameName } from '../model/packing';
import type { Trip } from '../model/types';
import type { Store } from '../store';
import { ExchangeRates } from './ExchangeRates';

export function Travellers({
  trip,
  dispatch,
}: {
  trip: Trip;
  dispatch: Store['dispatch'];
}) {
  const [name, setName] = useState('');
  const [error, setError] = useState('');

  function submit(event: FormEvent) {
    event.preventDefault();
    if (!name.trim()) return;
    if (trip.travellers.some((t) => sameName(t.name, name))) {
      return setError(`${name.trim()} is already on the trip.`);
    }
    dispatch({ type: 'addTraveller', name });
    setName('');
    setError('');
  }

  return (
    <section aria-labelledby="travellers" className="no-print">
      <h2 id="travellers">Travellers</h2>
      <ul>
        {trip.travellers.map((t) => (
          <li key={t.id}>{t.name}</li>
        ))}
      </ul>
      <form onSubmit={submit} className="row">
        <label>
          Traveller name
          <input value={name} onChange={(e) => setName(e.target.value)} />
        </label>
        <button type="submit">Add traveller</button>
      </form>
      {error && <p role="alert">{error}</p>}
      <ExchangeRates trip={trip} dispatch={dispatch} />
    </section>
  );
}
import { useRef, useState } from 'react';
import { newId } from '../model/id';
import { currenciesInUse, parseRate } from '../model/money';
import type { ForeignCurrency, Trip } from '../model/types';
import type { Store } from '../store';

interface Props {
  trip: Trip;
  dispatch: Store['dispatch'];
}

export function ExchangeRates({ trip, dispatch }: Props) {
  const currencies = currenciesInUse(trip);
  if (!currencies.length) return null;
  return (
    <div>
      <h3>Exchange rates</h3>
      {currencies.map((currency) => (
        <RateField
          key={currency}
          currency={currency}
          rate={trip.rates[currency]}
          dispatch={dispatch}
        />
      ))}
    </div>
  );
}

function RateField({
  currency,
  rate,
  dispatch,
}: {
  currency: ForeignCurrency;
  rate: string | undefined;
  dispatch: Store['dispatch'];
}) {
  // What is being typed; null while the field shows the saved rate.
  const [draft, setDraft] = useState<string | null>(null);
  // All keystrokes of one visit to the field are one step for Undo.
  const visit = useRef('');
  const text = draft ?? rate ?? '';
  const invalid = text.trim() !== '' &
... [12490 more characters]
````
</details>

**9. Bash** 
````
cd /work/review/B/src; cat store/*.ts model/*.ts
````
<details><summary>result, 2198 chars</summary>

````
<persisted-output>
Output too large (34.8KB). Full output saved to: /root/.claude/projects/-work-review/61f4e93b-fe99-489d-84b2-b842e48368b3/tool-results/bf72nu42r.txt

Preview (first 2KB):
/** The store of this tab: localStorage, kept current with what other tabs save. */
import { STORAGE_KEY } from './document';
import { createStore } from './store';
import type { Store } from './store';

export function createBrowserStore(): Store {
  // `window.localStorage` is looked up per call: where storage is blocked, the lookup throws.
  const store = createStore({
    getItem: (key) => window.localStorage.getItem(key),
    setItem: (key, value) => window.localStorage.setItem(key, value),
  });
  window.addEventListener('storage', (event) => {
    // A null key means that storage was cleared as a whole.
    if (event.key === STORAGE_KEY || event.key === null) store.reload();
  });
  return store;
}
/** The one stored document (DEC-STORE). */
import type { Trip } from '../model/trip';
import { isTrip } from '../model/validate';

export const STORAGE_KEY = 'tripboard';
export const UNREADABLE_KEY = 'tripboard.unreadable';
export const HISTORY_LIMIT = 50;
/** What is left of the history when writing the full document fails. */
export const HISTORY_FALLBACK = 20;

export interface StoredDocument {
  version: 1;
  trip: Trip | null;
  /** Previous trips, newest last. */
  history: Trip[];
}

export const emptyDocument = (): StoredDocument => ({ version: 1, trip: null, history: [] });

/** The document in the text, or null if it is not a valid one. */
export function parseDocument(text: string): StoredDocument | null {
  let value: unknown;
  try {
    value = JSON.parse(text);
  } catch {
    return null;
  }
  if (typeof value !== 'object' || value === null) return null;
  const { version, trip, history } = value as Record<string, unknown>;
  if (version !== 1) return null;
  if (trip !== null && !isTrip(trip)) return null;
  if (!Array.isArray(history) || !history.every(isTrip)) return null;
  return { version, trip, history };
}
import type { Command } from '../model/commands';
import type { Trip } from '../model/trip';
import {
  emptyDocument,
...
</persisted-output>
````
</details>

**10. Bash** 
````
cd /work/review/B/src; cat main.tsx ui/*.ts ui/*.tsx ui/styles.css
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (34KB). Full output saved to: /root/.claude/projects/-work-review/61f4e93b-fe99-489d-84b2-b842e48368b3/tool-results/bwk3ygxu0.txt

Preview (first 2KB):
import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { createBrowserStore } from './store/browser';
import { App } from './ui/App';
import './ui/styles.css';

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App store={createBrowserStore()} />
  </StrictMode>,
);
import { serialiseTrip, tripFileName } from '../model/file';
import type { Trip } from '../model/trip';

/** Saves the trip as a file, through a link to it that is never shown. */
export function downloadTrip(trip: Trip) {
  const url = URL.createObjectURL(new Blob([serialiseTrip(trip)], { type: 'application/json' }));
  const link = document.createElement('a');
  link.href = url;
  link.download = tripFileName(trip.name);
  link.click();
  // Not at once: some browsers fetch the address only after the click has returned.
  setTimeout(() => URL.revokeObjectURL(url), 60_000);
}
import { useState } from 'react';
import type { DragEvent } from 'react';
import { dropEntry } from '../model/commands';
import type { DropTarget } from '../model/commands';
import type { Store } from '../store/store';

/** The app's own drag data: files, text and links from elsewhere do not carry it. */
const DRAG_TYPE = 'application/x-tripboard-entry';

/** Beside the entry under the pointer, by the half it is over; otherwise the end of the day. */
function targetAt(event: DragEvent, day: number): DropTarget {
  // Over a text node, the element holding it is what counts.
  const target = event.target as Node;
  const element = target instanceof Element ? target : target.parentElement;
  const item = element?.closest<HTMLElement>('li[data-entry]');
  if (!item) return { day };
  const { top, height } = item.getBoundingClientRect();
  return { entryId: item.dataset.entry!, after: event.clientY >= top + height / 2 };
}

/** Moving entries with the mouse, by native HTML5 drag and drop (DEC-STACK). */
export function useDragAndDrop(tripId: string, store: Store) {
...
</persisted-output>
````
</details>

**11. Read** 
````
{
 "file_path": "/work/review/B/src/store/store.ts"
}
````
<details><summary>result, 7294 chars</summary>

````
1	import type { Command } from '../model/commands';
2	import type { Trip } from '../model/trip';
3	import {
4	  emptyDocument,
5	  HISTORY_FALLBACK,
6	  HISTORY_LIMIT,
7	  parseDocument,
8	  STORAGE_KEY,
9	  UNREADABLE_KEY,
10	} from './document';
11	import type { StoredDocument } from './document';
12	
13	export type KeyValueStorage = Pick<Storage, 'getItem' | 'setItem'>;
14	
15	export type Problem = 'unreadable' | 'unsaved' | null;
16	
17	export interface State {
18	  doc: StoredDocument;
19	  problem: Problem;
20	}
21	
22	export interface Store {
23	  getState(): State;
24	  subscribe(listener: () => void): () => void;
25	  /**
26	   * Applies a command to the trip as stored now. Returns false if the change could not be made,
27	   * so that the form that asked for it can keep what was typed.
28	   * Changes made with the same `step`, with no other change between them, are one undo step.
29	   */
30	  apply(command: Command, step?: string): boolean;
31	  /** Puts this trip in the place of any other and empties the history (an import). */
32	  replace(trip: Trip): boolean;
33	  /** Puts back the trip as it was before the newest change, if there is one. */
34	  undo(): boolean;
35	  /** Shows what is stored now, after another tab wrote. */
36	  reload(): void;
37	}
38	
39	interface Read {
40	  doc: StoredDocument;
41	  text: string | null;
42	  /** The stored text, if it is not a valid document. */
43	  unreadable: string | null;
44	}
45	
46	/** Whether two JSON values are equal, whatever the order of their keys. */
47	function sameValue(a: unknown, b: unknown): boolean {
48	  if (a === b) return true;
49	  if (typeof a !== 'object' || typeof b !== 'object' || !a || !b) return false;
50	  const keys = Object.keys(a);
51	  return (
52	    keys.length === Object.keys(b).length &&
53	    keys.every((k) => sameValue((a as Record<string, unknown>)[k], (b as Record<string, unknown>)[k]))
54	  );
55	}
56	
57	export function createStore(storage: KeyValueStorage): Store {
58	  const listeners = new Set<() => void>();
59	  /** The unreadable text that has been copied aside and reported; it may be overwritten. */
60	  let preserved: string | null = null;
61	  /** The step still open to further changes, and the text its last change wrote. */
62	  let open: { step: string; text: string } | null = null;
63	
64	  /** Throws if storage cannot be read at all. */
65	  function read(): Read {
66	    const text = storage.getItem(STORAGE_KEY);
67	    if (text === null) return
... [4794 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/work/review/B/src/model/commands.ts"
}
````
<details><summary>result, 11672 chars</summary>

````
1	/**
2	 * Pure changes to a trip. Each addresses days by index and entries by id, and returns the very
3	 * same object when there is nothing to change (the store relies on that).
4	 */
5	import { FOREIGN_CURRENCIES } from './balance';
6	import { costChanged, readCost, sameCost } from './cost';
7	import type { CostForm, CostReading } from './cost';
8	import { isDate } from './dates';
9	import { TEMPLATES } from './templates';
10	import type { TemplateName } from './templates';
11	import { MAX_DAYS, newId } from './trip';
12	import type { Entry, ForeignCurrency, Trip } from './trip';
13	
14	export type Command = (trip: Trip | null) => Trip | null;
15	
16	/** What the entry form holds. */
17	export interface EntryFields {
18	  what: string;
19	  time: string;
20	  note: string;
21	  cost: CostForm;
22	}
23	
24	export interface NewTripInput {
25	  name: string;
26	  firstDay: string;
27	  dayCount: string;
28	}
29	
30	/** Why the input of the create form is refused, or null if it is fine. */
31	export function tripInputError({ name, firstDay, dayCount }: NewTripInput): string | null {
32	  if (!name.trim()) return 'Please enter a trip name';
33	  if (!isDate(firstDay)) return 'Please enter the first day';
34	  const count = dayCount.trim();
35	  if (!/^\d+$/.test(count) || Number(count) < 1 || Number(count) > MAX_DAYS) {
36	    return `Number of days must be a whole number from 1 to ${MAX_DAYS}`;
37	  }
38	  return null;
39	}
40	
41	/** Creates the trip from accepted input, unless there already is one. */
42	export function createTrip(input: NewTripInput): Command {
43	  return (trip) =>
44	    trip ?? {
45	      id: newId(),
46	      name: input.name.trim(),
47	      firstDay: input.firstDay,
48	      days: Array.from({ length: Number(input.dayCount) }, () => []),
49	      travellers: [],
50	      rates: {},
51	      packing: [],
52	    };
53	}
54	
55	const trimmed = (fields: EntryFields): EntryFields => ({ ...fields, what: fields.what.trim() });
56	
57	/** Adds nothing if the cost is refused: see `entryCostError`. */
58	function withNewEntry(trip: Trip, day: number, fields: EntryFields, id: string): Trip {
59	  const reading = readCost(fields.cost, trip.travellers);
60	  if (!trip.days[day] || 'error' in reading) return trip;
61	  const { what, time, note } = trimmed(fields);
62	  const entry: Entry = { id, what, time, note, cost: reading.cost };
63	  return { ...trip, days: trip.days.map((list, i) => (i === day ? [...list, entry] : list)) };
64	}
65	
66	e
... [9172 more characters]
````
</details>

**13. Bash** 
````
cd /work/review/B/src/model; cat trip.ts validate.ts balance.ts cost.ts
````
<details><summary>result, 11640 chars</summary>

````
/** The trip data model (DOM-TRIP). */

export const CURRENCIES = ['EUR', 'USD', 'GBP', 'CHF', 'JPY'] as const;
export type Currency = (typeof CURRENCIES)[number];
export type ForeignCurrency = Exclude<Currency, 'EUR'>;

export const MAX_DAYS = 60;

export interface Cost {
  /** In the currency's smallest unit (cents; whole yen for JPY). */
  amountMinor: number;
  currency: Currency;
  paidBy: string;
  sharedBy: string[];
}

export interface Entry {
  id: string;
  what: string;
  /** "" or "HH:MM". */
  time: string;
  note: string;
  cost: Cost | null;
}

export interface Traveller {
  id: string;
  name: string;
}

export interface PackingItem {
  id: string;
  name: string;
  packed: boolean;
}

export interface Trip {
  id: string;
  name: string;
  /** "YYYY-MM-DD". */
  firstDay: string;
  /** 1 to 60 days; index 0 is Day 1. The order within a day is the one people gave. */
  days: Entry[][];
  travellers: Traveller[];
  rates: Partial<Record<ForeignCurrency, string>>;
  packing: PackingItem[];
}

export function newId(): string {
  // Not crypto.randomUUID: it needs a secure context (DEC-STACK).
  return Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 10);
}
import { FOREIGN_CURRENCIES, isRate } from './balance';
import { isDate } from './dates';
import { CURRENCIES, MAX_DAYS } from './trip';
import type { Trip } from './trip';

type Fields = Record<string, unknown>;

const isObject = (value: unknown): value is Fields =>
  typeof value === 'object' && value !== null && !Array.isArray(value);

const isId = (value: unknown): value is string => typeof value === 'string' && value !== '';

const isName = (value: unknown): value is string =>
  typeof value === 'string' && value !== '' && value === value.trim();

const unique = (values: string[]) => new Set(values).size === values.length;

/** Travellers and packing items: unique ids, and names unique ignoring capitals. */
function isNamedList(value: unknown, extra: (item: Fields) => boolean): value is Fields[] {
  if (!Array.isArray(value)) return false;
  if (!value.every((item) => isObject(item) && isId(item.id) && isName(item.name) && extra(item))) {
    return false;
  }
  const items = value as { id: string; name: string }[];
  return unique(items.map((i) => i.id)) && unique(items.map((i) => i.name.toLowerCase()));
}

function isCost(value: unknown, travellerIds: Set<unknown>): boolean {
  if (!isObject(value)) return false;
  const { amountMinor, currency, paidBy, sharedBy } =
... [9140 more characters]
````
</details>

**14. Bash** 
````
cd /work/review/B/src/model; cat file.ts dates.ts search.ts templates.ts
````
<details><summary>result, 4873 chars</summary>

````
/** The Tripboard file (DOM-FILE): writing, reading and naming it. */
import { FOREIGN_CURRENCIES } from './balance';
import type { Trip } from './trip';
import { isTrip } from './validate';

const FORMAT = 'tripboard';
const VERSION = 1;

export function serialiseTrip(trip: Trip): string {
  return JSON.stringify({ format: FORMAT, version: VERSION, trip }, null, 2);
}

type Fields = Record<string, unknown>;

const isObject = (value: unknown): value is Fields =>
  typeof value === 'object' && value !== null && !Array.isArray(value);

/**
 * Only the named fields of an object. Missing ones stay missing and anything that is not an
 * object stays as it is, so that validation still refuses it.
 */
function pick(value: unknown, keys: readonly string[], inner: Record<string, (v: unknown) => unknown> = {}) {
  if (!isObject(value)) return value;
  return Object.fromEntries(
    keys
      .filter((key) => Object.hasOwn(value, key))
      .map((key) => [key, inner[key] ? inner[key](value[key]) : value[key]]),
  );
}

const each = (change: (v: unknown) => unknown) => (value: unknown) =>
  Array.isArray(value) ? value.map(change) : value;

const cost = (value: unknown) => pick(value, ['amountMinor', 'currency', 'paidBy', 'sharedBy']);
const entry = (value: unknown) => pick(value, ['id', 'what', 'time', 'note', 'cost'], { cost });

/** The trip of the data model without any unknown extra fields. */
const knownFields = (trip: unknown) =>
  pick(trip, ['id', 'name', 'firstDay', 'days', 'travellers', 'rates', 'packing'], {
    days: each(each(entry)),
    travellers: each((t) => pick(t, ['id', 'name'])),
    rates: (r) => pick(r, FOREIGN_CURRENCIES),
    packing: each((i) => pick(i, ['id', 'name', 'packed'])),
  });

/** The trip in the text of a file, or null if it is not a Tripboard file. */
export function parseTripFile(text: string): Trip | null {
  let value: unknown;
  try {
    value = JSON.parse(text);
  } catch {
    return null;
  }
  if (!isObject(value) || value.format !== FORMAT || value.version !== VERSION) return null;
  const trip = knownFields(value.trip);
  return isTrip(trip) ? trip : null;
}

/** The name of the file a trip is exported to. */
export function tripFileName(name: string): string {
  const stem = name.replace(/[\\/:*?"<>|\p{Cc}]/gu, '-').replace(/^[. ]+|[. ]+$/g, '');
  return `${stem || 'trip'}.json`;
}
/** Calendar date arithmetic, done in UTC so that no time zone can skip or repeat a day. */

const WEEKDAYS = ['Sun', 'Mon', 'Tue', 'W
... [2373 more characters]
````
</details>

**15. Read** 
````
{
 "file_path": "/work/review/B/src/ui/TripView.tsx"
}
````
<details><summary>result, 12717 chars</summary>

````
1	import { useLayoutEffect, useRef, useState } from 'react';
2	import type { FocusEvent } from 'react';
3	import {
4	  addEntry,
5	  entryCostError,
6	  moveEntry,
7	  moveTarget,
8	  removeEntry,
9	  saveEntry,
10	} from '../model/commands';
11	import type { EntryFields } from '../model/commands';
12	import { costFormOf, formatCost } from '../model/cost';
13	import { addDays, formatDate } from '../model/dates';
14	import { matches } from '../model/search';
15	import { newId } from '../model/trip';
16	import type { Entry, Trip } from '../model/trip';
17	import type { Store } from '../store/store';
18	import { Balance } from './Balance';
19	import { EntryForm, WHAT_ID } from './EntryForm';
20	import { downloadTrip } from './downloadTrip';
21	import { ExchangeRates } from './ExchangeRates';
22	import { Packing } from './Packing';
23	import { Travellers } from './Travellers';
24	import { useDragAndDrop } from './useDragAndDrop';
25	import { useUndoKey } from './useUndoKey';
26	
27	/** The one open entry form. Its values live here, so that they survive changes to the list. */
28	interface OpenForm {
29	  /** The day the form was opened in. */
30	  day: number;
31	  /** null for the add form. */
32	  entryId: string | null;
33	  /** Where the edited entry was when it was last there; it may since have been moved. */
34	  seen: { day: number; index: number };
35	  initial: EntryFields;
36	  fields: EntryFields;
37	}
38	
39	const SEARCH_ID = 'search';
40	const addButton = (day: number) => `add-${day}`;
41	const editButton = (entryId: string) => `edit-${entryId}`;
42	const moveButton = (step: -1 | 1, entryId: string) => `move${step}-${entryId}`;
43	
44	/** Hides on screen only, so that print still shows everything (DEC-PRINT-DOM). */
45	const HIDDEN = 'search-hidden';
46	const classes = (...names: (string | false | undefined)[]) =>
47	  names.filter(Boolean).join(' ') || undefined;
48	
49	interface Props {
50	  trip: Trip;
51	  canUndo: boolean;
52	  store: Store;
53	}
54	
55	export function TripView({ trip, canUndo, store }: Props) {
56	  const [form, setForm] = useState<OpenForm | null>(null);
57	  const [search, setSearch] = useState('');
58	  /** Id of the control to focus once it is rendered. */
59	  const focusNext = useRef<string | null>(null);
60	  const formRef = useRef<HTMLFormElement>(null);
61	  /** Id of the form control that has the focus. */
62	  const formFocus = useRef<string | null>(null);
63	  const drag = useDragAndDrop(trip.id, store);
64	  use
... [10217 more characters]
````
</details>

**16. Bash** 
````
cd /work/review/B/src/ui; cat App.tsx EntryForm.tsx ImportTrip.tsx ExchangeRates.tsx
````
<details><summary>result, 9748 chars</summary>

````
import { useState, useSyncExternalStore } from 'react';
import type { Store } from '../store/store';
import { CreateTripForm } from './CreateTripForm';
import { ImportTrip } from './ImportTrip';
import { TripView } from './TripView';

const PROBLEMS = {
  unreadable: 'The saved trip could not be read',
  unsaved: 'This change could not be saved',
};

export function App({ store }: { store: Store }) {
  const { doc, problem } = useSyncExternalStore(store.subscribe, store.getState);
  /** Counts the imports made in this tab. */
  const [imports, setImports] = useState(0);
  return (
    <main>
      {problem && <p role="alert">{PROBLEMS[problem]}</p>}
      {doc.trip ? (
        // Keyed by trip and import, so that open forms close when the trip is replaced: an
        // imported trip may well have the id of the one it replaces.
        <TripView
          key={`${doc.trip.id} ${imports}`}
          trip={doc.trip}
          canUndo={doc.history.length > 0}
          store={store}
        />
      ) : (
        <CreateTripForm store={store} />
      )}
      {/* Outside the views, so that it stays, with its focus, when one replaces the other. */}
      <ImportTrip trip={doc.trip} store={store} onImported={() => setImports((n) => n + 1)} />
    </main>
  );
}
import { useRef, useState } from 'react';
import type { FocusEvent, FormEvent, KeyboardEvent, RefObject } from 'react';
import type { EntryFields } from '../model/commands';
import { isTicked, payerOf } from '../model/cost';
import type { CostForm } from '../model/cost';
import { CURRENCIES } from '../model/trip';
import type { Currency, Traveller } from '../model/trip';

interface Props {
  formRef: RefObject<HTMLFormElement | null>;
  fields: EntryFields;
  travellers: Traveller[];
  onChange(fields: EntryFields): void;
  /** Saves and closes, or returns why it is refused. */
  onSave(): string | null;
  onCancel(): void;
  onFocus(event: FocusEvent): void;
  onBlur(event: FocusEvent): void;
}

/** Ids of the form's controls; there is only one form at a time. */
export const WHAT_ID = 'entry-what';

export function EntryForm(props: Props) {
  const { formRef, fields, travellers, onChange, onSave, onCancel, onFocus, onBlur } = props;
  const [error, setError] = useState<string | null>(null);
  const time = useRef<HTMLInputElement>(null);

  function submit(event: FormEvent) {
    event.preventDefault();
    // A half-filled time field reports "" as its value and would be dropped without a word.
    con
... [7248 more characters]
````
</details>

**17. Bash** 
````
cd /work/review/B/src/ui; cat useDragAndDrop.ts useUndoKey.ts Travellers.tsx Packing.tsx Balance.tsx CreateTripForm.tsx styles.css
````
<details><summary>result, 12501 chars</summary>

````
import { useState } from 'react';
import type { DragEvent } from 'react';
import { dropEntry } from '../model/commands';
import type { DropTarget } from '../model/commands';
import type { Store } from '../store/store';

/** The app's own drag data: files, text and links from elsewhere do not carry it. */
const DRAG_TYPE = 'application/x-tripboard-entry';

/** Beside the entry under the pointer, by the half it is over; otherwise the end of the day. */
function targetAt(event: DragEvent, day: number): DropTarget {
  // Over a text node, the element holding it is what counts.
  const target = event.target as Node;
  const element = target instanceof Element ? target : target.parentElement;
  const item = element?.closest<HTMLElement>('li[data-entry]');
  if (!item) return { day };
  const { top, height } = item.getBoundingClientRect();
  return { entryId: item.dataset.entry!, after: event.clientY >= top + height / 2 };
}

/** Moving entries with the mouse, by native HTML5 drag and drop (DEC-STACK). */
export function useDragAndDrop(tripId: string, store: Store) {
  const [mark, setMark] = useState<DropTarget | null>(null);

  const accepts = (event: DragEvent) => event.dataTransfer.types.includes(DRAG_TYPE);

  return {
    /** Props of an entry's list item. */
    entry(entryId: string, draggable: boolean) {
      const marked = mark && 'entryId' in mark && mark.entryId === entryId ? mark : null;
      return {
        'data-entry': entryId,
        draggable,
        className: marked ? (marked.after ? 'drop-after' : 'drop-before') : undefined,
        onDragStart(event: DragEvent) {
          // Not for a drag of selected text or the like from inside the item.
          if (event.target !== event.currentTarget) return;
          event.dataTransfer.setData(DRAG_TYPE, entryId);
          event.dataTransfer.effectAllowed = 'move';
        },
        onDragEnd: () => setMark(null),
      };
    },

    /** Props of a day region. */
    day(day: number) {
      return {
        className: mark && 'day' in mark && mark.day === day ? 'drop-end' : undefined,
        onDragOver(event: DragEvent) {
          if (!accepts(event)) return;
          event.preventDefault();
          event.dataTransfer.dropEffect = 'move';
          setMark(targetAt(event, day));
        },
        onDragLeave(event: DragEvent) {
          if (!event.currentTarget.contains(event.relatedTarget as Node | null)) setMark(null);
        },
        onDrop(event: DragEvent) {
          if (!ac
... [10001 more characters]
````
</details>

**18. Bash** 
````
cd /work/review/B; cat package.json vite.config.ts vitest.config.ts tsconfig.json playwright.config.ts scripts/serve.mjs .gitignore; ls -a . ../A; cat ../A/README.md
````
<details><summary>result, 5893 chars</summary>

````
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
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';

export default defineConfig({
  // Relative asset URLs, so that dist/ works from any folder at any depth.
  base: './',
  plugins: [react()],
});
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: { include: ['tests/unit/**/*.test.ts'] },
});
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2022", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "moduleResolution": "bundler",
    "jsx": "react-jsx",
    "strict": true,
    "noEmit": true,
    "skipLibCheck": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,
    "verbatimModuleSyntax": true,
    "types": ["node", "vite/client"]
  },
  "include": ["src", "tests", "vite.config.ts", "vitest.config.ts", "playwright.config.ts"]
}
import { existsSync } from 'node:fs';
import { defineConfig } from '@playwright/test';

const CHROMIUM = '/opt/pw-browsers/chromium';
const PORT = Number(process.env.E2E_PORT ?? 4317);
/** Never the server root: the built app has to work from any folder. */
const FOLDER = '/some/folder/';
const url = `http://localhost:${PORT}${FOLDER}`;

export default defineConfig({
  testDir: 'tests/e2e',
  testMatch: '**/*.spec.ts',
  forbidOnly: !!process.env.CI,
  reporter: 'list',
  use: {
    baseURL: url,
    locale: 'en-US',
    launchOptions: existsSync(CHROMIUM) ? { executablePath: CHROMIUM } : {},
  },
  webServer: {
    command: `npm run build && node scripts/serve.mjs ${PORT} ${FOLDER}`,
    url,
    reuseExistingServer: false,
  },
});
// Serves dist/ under one sub-folder and nothing anywhere else, for the browser tests.
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join, normalize, sep } from 'node:path';
import { fileURLToPa
... [3393 more characters]
````
</details>

**19. Bash** 
````
cd /work/review/A; cat src/App.test.tsx src/store.test.ts e2e/tripboard.spec.ts; cat src/model/money.test.ts | head -50; grep -hE "^\s*(it|test)\(" src/model/*.test.ts
````
<details><summary>result, 18881 chars</summary>

````
import { act, fireEvent, render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi } from 'vitest';
import { App } from './App';
import { apply, createTrip } from './model/actions';
import { toFile } from './model/file';
import { createStore } from './store';

const user = userEvent.setup();
const button = (name: string) => screen.getByRole('button', { name });
const region = (name: string) => screen.getByRole('region', { name });
const click = (name: string) => user.click(button(name));
const type = (label: string, text: string) =>
  user.type(screen.getByLabelText(label, { exact: true }), text);

async function start(days = '2') {
  render(<App />);
  await type('Trip name', 'Rome');
  fireEvent.change(screen.getByLabelText('First day'), {
    target: { value: '2027-05-01' },
  });
  await type('Number of days', days);
  await click('Create trip');
}

async function addEntry(day: number, what: string, fill?: () => Promise<void>) {
  await user.click(
    within(region(`Day ${day}`)).getByRole('button', { name: 'Add entry' }),
  );
  await type('What', what);
  await fill?.();
  await click('Save');
}

async function addTraveller(name: string) {
  await type('Traveller name', name);
  await click('Add traveller');
}

const titles = (day: number) =>
  within(region(`Day ${day}`))
    .queryAllByRole('listitem')
    .map((li) => li.querySelector('strong')!.textContent);

describe('Tripboard', () => {
  it('creates a trip with its days and dates', async () => {
    await start();
    expect(screen.getByRole('heading', { level: 1 })).toHaveTextContent('Rome');
    expect(region('Day 2')).toHaveTextContent('Sun, 2 May 2027');
    expect(button('Undo')).toBeDisabled();
  });

  it('refuses more than 60 days', async () => {
    await start('61');
    expect(screen.getByRole('alert')).toHaveTextContent('1 to 60');
  });

  it('adds, edits and removes entries', async () => {
    await start();
    await addEntry(1, 'Forum', () => type('Note', 'bring water'));
    expect(region('Day 1')).toHaveTextContent('bring water');
    await click('Edit Forum');
    await type('What', ' Romanum');
    await click('Save');
    expect(button('Edit Forum Romanum')).toHaveFocus();
    await click('Remove Forum Romanum');
    expect(titles(1)).toEqual([]);
  });

  it('moves entries with the buttons and keeps the focus', async () => {
    await start('3');
    await addEntry(1, 'A');
    await add
... [16381 more characters]
````
</details>

**20. Bash** 
````
cd /work/review/B/tests; grep -hcE "^\s*(it|test)(\.each.*)?\(" */*; grep -E "^\s*(it|test)(\.each.*)?\(" */* | cut -c1-170; cat unit/architecture.test.ts; sed -n 1,80p e2e/move.spec.ts
````
<details><summary>result, 20029 chars</summary>

````
26
14
11
0
14
9
4
5
11
5
6
12
2
9
4
1
18
4
e2e/cost.spec.ts:test('COST-01: travellers are listed in the order added and survive reload', async ({ page }) => {
e2e/cost.spec.ts:test('COST-01: a blank name and a name already there are refused', async ({ page }) => {
e2e/cost.spec.ts:test('COST-01: a name taken meanwhile is refused', async ({ page }) => {
e2e/cost.spec.ts:test('COST-01: Undo removes the last one', async ({ page }) => {
e2e/cost.spec.ts:test('COST-02: the form offers the cost controls with their defaults', async ({ page }) => {
e2e/cost.spec.ts:test('COST-02: a cost is shown with two decimals, none for JPY, and comma or point', async ({ page }) => {
e2e/cost.spec.ts:test('COST-02: bad amounts are refused', async ({ page }) => {
e2e/cost.spec.ts:test('COST-02: a cost without travellers or with nobody ticked is refused', async ({ page }) => {
e2e/cost.spec.ts:test('COST-02: an entry is saved without a cost, and clearing the cost removes it', async ({ page }) => {
e2e/cost.spec.ts:test('COST-02: editing shows the stored cost, and a later traveller is unticked', async ({ page }) => {
e2e/cost.spec.ts:test('COST-02: changing only the note keeps the cost', async ({ page }) => {
e2e/cost.spec.ts:test('COST-02: without a cost everyone is ticked unless unticked, also who appears later', async ({ page }) => {
e2e/cost.spec.ts:test('COST-02: the cost fields are saved as one, and only when changed', async ({ page }) => {
e2e/cost.spec.ts:test('COST-02: untouched empty cost leaves a cost added elsewhere', async ({ page }) => {
e2e/cost.spec.ts:test('COST-02: a chosen payer who no longer exists is refused', async ({ page }) => {
e2e/cost.spec.ts:test('COST-02: a payer removed without this tab having heard of it is refused', async ({ page }) => {
e2e/cost.spec.ts:test('COST-03: a field per currency in use, in a fixed order', async ({ page }) => {
e2e/cost.spec.ts:test('COST-03: the balance follows while typing; comma and point; kept exactly; reload', async ({ page }) => {
e2e/cost.spec.ts:test('COST-03: empty, 0 or other text leaves the currency without a rate', async ({ page }) => {
e2e/cost.spec.ts:test('COST-03: one visit to the field is one undo step', async ({ page }) => {
e2e/cost.spec.ts:test('COST-03: a change in another tab starts a new step, also one undone there', async ({ page, context }) => {
e2e/cost.spec.ts:test('COST-03: the window losing the focus does not end the visit', async ({ page }) => {
e2e/cost.spec.ts:test('COST-04: shows what each 
... [17529 more characters]
````
</details>

Both implementations and their tests are read; I'm writing the verdict now.


**21. Bash** 
````
cd /work/review && cat > result.json <<'EOF'
{
 "ranking": ["B", "A"],
 "scores": {
  "A": {"correctness": 7, "fit": 8, "clarity": 8, "tests": 7, "overall": 7},
  "B": {"correctness": 8, "fit": 8, "clarity": 7, "tests": 9, "overall": 8}
 },
 "findings": [
  {"alternative":"A","severity":"minor","what":"A half-filled time field reports an empty value and the form is noValidate with no badInput check, so the typed time is silently dropped on Save. When editing, clearing one segment removes the stored time without a word.","where":"A/src/components/EntryForm.tsx:66"},
  {"alternative":"A","severity":"minor","what":"Saving an added or edited entry that does not match an active search hides it at once, with no feedback. The focus restore then targets a hidden or missing button.","where":"A/src/components/Days.tsx:135"},
  {"alternative":"A","severity":"minor","what":"Removing an entry sets no focus target, so keyboard focus falls to the page body.","where":"A/src/components/Days.tsx:258"},
  {"alternative":"A","severity":"minor","what":"Store actions address a day index or entry id but not the trip. A tab that has not yet seen an import made elsewhere would add its entry or item to the new trip.","where":"A/src/store.ts:dispatch"},
  {"alternative":"A","severity":"minor","what":"An open form whose entry moves to another day (by Undo or another tab) is remounted, and autoFocus pulls the focus to What.","where":"A/src/components/EntryForm.tsx:100"},
  {"alternative":"A","severity":"minor","what":"Leaving the window while in a rate field drops the typed draft and, on return, starts a new undo step. Looking up a rate in another window does this.","where":"A/src/components/ExchangeRates.tsx:57"},
  {"alternative":"A","severity":"minor","what":"npm test runs only the Vitest unit and component tests. Drag, print, two-tab and phone behaviour are checked only by the separate test:e2e script, which has a handful of tests.","where":"A/package.json:13"},
  {"alternative":"B","severity":"minor","what":"Only one entry form exists. Pressing Edit or Add entry elsewhere silently discards what was typed in the open form.","where":"B/src/ui/TripView.tsx:94"},
  {"alternative":"B","severity":"minor","what":"When a write fails, history is cut only to the newest 20 and then the change is refused, even if the trip would fit with fewer undo steps. A large trip can become unsaveable.","where":"B/src/store/store.ts:83"},
  {"alternative":"B","severity":"minor","what":"An imported trip keeps the file's id. Another tab with an open form on the same id is not reset, and its pending save applies to the imported trip.","where":"B/src/ui/App.tsx:20"},
  {"alternative":"B","severity":"minor","what":"The leftover cents of every split go to the first sharers in traveller order, so the same people are favoured or charged again across many costs.","where":"B/src/model/balance.ts:65"},
  {"alternative":"B","severity":"minor","what":"TripView is one large component holding the form state, 
... [989 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I ranked B ahead of A in `/work/review/result.json`, with overall scores of 8 and 7, and marked it as a close call. B handles more corner cases, such as half-typed times and focus after removing an entry, and has far broader tests, while A is leaner, easier to read and copes better when browser storage is full. I found no major defect in either, but this comes from reading the code and tests only, since I didn't run the apps or their tests.
