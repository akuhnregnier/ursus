# ui-scratch / quality-1


**1. Bash** 
````
cd /work/review; cat request.md; ls; cat A.patch; echo ------; cat B.patch
````
<details><summary>result, 1542 chars</summary>

````
<persisted-output>
Output too large (268.1KB). Full output saved to: /root/.claude/projects/-work-review/a460ed0f-3a7d-45c5-8e25-1419da1a6183/tool-results/bnyrrl15y.txt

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
cd /work/review; cat request.md; ls . start A B; wc -l *.patch; grep '^diff' A.patch B.patch
````
<details><summary>result, 8619 chars</summary>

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
... [6119 more characters]
````
</details>

**3. Bash** 
````
cd /work/review/A/src; cat types.ts store.ts changes.ts validate.ts file.ts 
````
<details><summary>result, 17508 chars</summary>

````
export type Currency = 'EUR' | 'USD' | 'GBP' | 'CHF' | 'JPY';

export interface Cost {
  amount: number;
  currency: Currency;
  paidBy: string;
  sharedBy: string[];
}

export interface Entry {
  id: string;
  title: string;
  time: string;
  note: string;
  cost: Cost | null;
}

export interface Trip {
  name: string;
  firstDay: string;
  days: Entry[][];
  travellers: { id: string; name: string }[];
  rates: Partial<Record<Exclude<Currency, 'EUR'>, number>>;
  packing: { id: string; name: string; packed: boolean }[];
}
// The only code that reads or writes storage (DEC-STORE).
import type { Trip } from './types';
import { isStoredDocument } from './validate';

export const STORAGE_KEY = 'tripboard';
export const UNREADABLE_KEY = 'tripboard.unreadable';
const HISTORY_LIMIT = 50;

interface Step {
  trip: Trip | null;
  group: string | null;
}

interface Doc {
  version: 1;
  trip: Trip | null;
  history: Step[];
}

/** unavailable: storage cannot be read. uncopyable: unreadable value that could not be kept aside. */
export type ReadProblem = 'unavailable' | 'unreadable' | 'uncopyable';

export interface Snapshot {
  trip: Trip | null;
  historyLength: number;
  readProblem: ReadProblem | null;
  saveFailed: boolean;
}

export type StorageLike = Pick<Storage, 'getItem' | 'setItem'>;

const emptyDoc = (): Doc => ({ version: 1, trip: null, history: [] });

function isQuotaError(error: unknown): boolean {
  const name = (error as { name?: unknown } | null)?.name;
  return name === 'QuotaExceededError' || name === 'NS_ERROR_DOM_QUOTA_REACHED';
}

function equal(a: unknown, b: unknown): boolean {
  if (a === b) return true;
  if (typeof a !== 'object' || typeof b !== 'object' || a === null || b === null) return false;
  const keys = Object.keys(a);
  return (
    keys.length === Object.keys(b).length &&
    keys.every((key) => key in b && equal((a as never)[key], (b as never)[key]))
  );
}

/** `storage` is a getter because merely accessing window.localStorage may throw. */
export function createStore(storage: () => StorageLike, events?: EventTarget) {
  const listeners = new Set<() => void>();
  let saveFailed = false;

  function read(): { doc: Doc; problem: ReadProblem | null } {
    let raw: string | null;
    try {
      raw = storage().getItem(STORAGE_KEY);
    } catch {
      return { doc: emptyDoc(), problem: 'unavailable' };
    }
    if (raw === null) return { doc: emptyDoc(), problem: null };
    try {
      const parsed: unknown = JSON.parse(raw);
... [15008 more characters]
````
</details>

**4. Bash** 
````
cd /work/review/A/src; cat money.ts balance.ts costDraft.ts search.ts templates.ts dates.ts ids.ts main.tsx
````
<details><summary>result, 8620 chars</summary>

````
// Parsing and showing amounts and rates. Numbers are read from the digits, never through floating point.
import type { Currency } from './types';

export type ForeignCurrency = Exclude<Currency, 'EUR'>;

export const FOREIGN_CURRENCIES: readonly ForeignCurrency[] = ['USD', 'GBP', 'CHF', 'JPY'];
export const CURRENCIES: readonly Currency[] = ['EUR', ...FOREIGN_CURRENCIES];

/** Digits after the point in an amount. */
const decimals = (currency: Currency): number => (currency === 'JPY' ? 0 : 2);

/** A plain decimal with comma or point, times 10^places; null if it is not one or has more decimals. */
function parseScaled(text: string, places: number): number | null {
  const match = /^(\d*)(?:[.,](\d*))?$/.exec(text.trim());
  if (!match) return null;
  const [, whole, fraction = ''] = match;
  if (!(whole || fraction) || fraction.length > places) return null;
  return Number(whole + fraction.padEnd(places, '0'));
}

const inRange = (value: number | null, max: number): number | null =>
  value !== null && value > 0 && value <= max ? value : null;

/** Minor units (cents, whole yen), or null if not a valid amount. */
export function parseAmount(text: string, currency: Currency): number | null {
  return inRange(parseScaled(text, decimals(currency)), 10_000_000 * 10 ** decimals(currency));
}

/** Euros per unit times 1000000, or null if not a valid rate. */
export function parseRate(text: string): number | null {
  return inRange(parseScaled(text, 6), 100_000_000_000);
}

function fixed(minor: bigint, places: number): string {
  const digits = minor.toString().padStart(places + 1, '0');
  return places ? `${digits.slice(0, -places)}.${digits.slice(-places)}` : digits;
}

/** "45.00", for JPY "3000" */
export function formatAmount(amount: number, currency: Currency): string {
  return fixed(BigInt(amount), decimals(currency));
}

/** "0.92", "160": no trailing zeros */
export function formatRate(rate: number): string {
  return fixed(BigInt(rate), 6).replace(/\.?0+$/, '');
}

/** "+12.50 EUR", "-12.50 EUR" or "0.00 EUR" */
export function formatBalance(cents: bigint): string {
  const sign = cents > 0n ? '+' : cents < 0n ? '-' : '';
  return `${sign}${fixed(cents < 0n ? -cents : cents, 2)} EUR`;
}
// DOM-MONEY: whole euro cents in BigInt, so that the balances always add up to zero.
import { FOREIGN_CURRENCIES, type ForeignCurrency } from './money';
import type { Cost, Trip } from './types';

const costs = (trip: Trip): Cost[] => trip.days.flat().flatMap((entry)
... [6120 more characters]
````
</details>

**5. Bash** 
````
cd /work/review/A/src/ui; cat App.tsx TripView.tsx useEntryDrag.ts useUndoKey.ts UndoButton.tsx EntryForm.tsx
````
<details><summary>result, 18172 chars</summary>

````
import { useState, useSyncExternalStore } from 'react';
import type { ReadProblem, Store } from '../store';
import { CreateTripForm } from './CreateTripForm';
import { TripView } from './TripView';
import { useUndoKey } from './useUndoKey';

const READ_PROBLEMS: Record<ReadProblem, string> = {
  unavailable: 'Storage is not available in this browser: nothing can be read or saved.',
  unreadable: 'The saved trip could not be read. A copy of it was kept in the browser.',
  uncopyable: 'The saved trip could not be read. It is left as it is, and nothing will be saved.',
};

export function App({ store }: { store: Store }) {
  const { trip, historyLength, readProblem, saveFailed } = useSyncExternalStore(store.subscribe, store.getSnapshot);
  // here, not in TripView: the search text stays when Undo takes the trip away
  const [query, setQuery] = useState('');
  useUndoKey(store);
  return (
    <main>
      {(readProblem || saveFailed) && (
        <div className="problems">
          {readProblem && <p role="alert">{READ_PROBLEMS[readProblem]}</p>}
          {saveFailed && <p role="alert">Could not save. The last change was not stored.</p>}
        </div>
      )}
      {trip ? (
        <TripView store={store} trip={trip} historyLength={historyLength} query={query} onQuery={setQuery} />
      ) : (
        <CreateTripForm store={store} historyLength={historyLength} onImported={() => setQuery('')} />
      )}
    </main>
  );
}
import { useLayoutEffect, useRef, useState } from 'react';
import { addEntry, editEntry, knowsTravellers, removeEntry, stepEntry, tripKey } from '../changes';
import { costDraft, readCost } from '../costDraft';
import { addDays, formatDate } from '../dates';
import { newId } from '../ids';
import { formatAmount } from '../money';
import { isSearching, matches } from '../search';
import type { Store } from '../store';
import type { Cost, Entry, Trip } from '../types';
import { Balance } from './Balance';
import { EntryForm, type EntryDraft } from './EntryForm';
import { ExchangeRates } from './ExchangeRates';
import { ExportButton } from './ExportButton';
import { ImportTrip } from './ImportTrip';
import { PackingList } from './PackingList';
import { Travellers } from './Travellers';
import { UndoButton } from './UndoButton';
import { useEntryDrag } from './useEntryDrag';

/** The one entry form of the app: adding to a day, or editing an entry. */
type OpenForm = {
  session: number;
  tripKey: string;
  draft: EntryDraft;
  error: strin
... [15672 more characters]
````
</details>

**6. Bash** 
````
cd /work/review/A/src; cat ui/{Balance,CostFields,CreateTripForm,ExchangeRates,ExportButton,ImportTrip,PackingList,Travellers}.tsx styles.css ../index.html ../vite.config.ts ../package.json
````
<details><summary>result, 16271 chars</summary>

````
import { balances, missingRates } from '../balance';
import { formatBalance } from '../money';
import type { Trip } from '../types';

export function Balance({ trip }: { trip: Trip }) {
  const cents = balances(trip);
  return (
    <section aria-labelledby="balance">
      <h2 id="balance">Balance</h2>
      {!trip.travellers.length ? (
        <p>No travellers yet</p>
      ) : !cents ? (
        <p>Balance needs the exchange rate for {missingRates(trip).join(', ')}</p>
      ) : (
        <ul>
          {trip.travellers.map((traveller, i) => (
            <li key={traveller.id}>
              {traveller.name}: {formatBalance(cents[i])}
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}
import { isTicked, payer, type CostDraft } from '../costDraft';
import { CURRENCIES } from '../money';
import type { Currency, Trip } from '../types';

interface Props {
  draft: CostDraft;
  travellers: Trip['travellers'];
  onChange: (draft: CostDraft) => void;
}

export function CostFields({ draft, travellers, onChange }: Props) {
  return (
    <>
      <label>
        Cost
        <input inputMode="decimal" value={draft.amount} onChange={(e) => onChange({ ...draft, amount: e.target.value })} />
      </label>
      <label>
        Currency
        <select value={draft.currency} onChange={(e) => onChange({ ...draft, currency: e.target.value as Currency })}>
          {CURRENCIES.map((currency) => (
            <option key={currency}>{currency}</option>
          ))}
        </select>
      </label>
      <label>
        Paid by
        <select value={payer(draft, travellers)} onChange={(e) => onChange({ ...draft, paidBy: e.target.value })}>
          {travellers.map(({ id, name }) => (
            <option key={id} value={id}>
              {name}
            </option>
          ))}
        </select>
      </label>
      <fieldset>
        <legend>Shared by</legend>
        {travellers.map(({ id, name }) => (
          <label key={id} className="check">
            <input
              type="checkbox"
              checked={isTicked(draft, id)}
              onChange={(e) => onChange({ ...draft, ticks: new Map(draft.ticks).set(id, e.target.checked) })}
            />
            <span>{name}</span>
          </label>
        ))}
      </fieldset>
    </>
  );
}
import { useRef, useState, type FormEvent } from 'react';
import { createTrip } from '../changes';
import { isTripDate } from '../dates';
import type { Store } from '../store';
import {
... [13771 more characters]
````
</details>

**7. Bash** 
````
cd /work/review/B/src; cat model.ts store.ts file.ts money.ts templates.ts main.tsx App.tsx
````
<details><summary>result, 21732 chars</summary>

````
export const CURRENCIES = ['EUR', 'USD', 'GBP', 'CHF', 'JPY'] as const;
export type Currency = (typeof CURRENCIES)[number];
export const MAX_DAYS = 60;
/** Largest amount of a single cost, in hundredths. */
export const MAX_AMOUNT = 100_000_000_000;
export const MIN_RATE = 0.000001;
export const MAX_RATE = 1_000_000;

export interface Cost {
  /** In hundredths of the currency, so that money is never a fraction. */
  amount: number;
  currency: Currency;
  paidBy: string;
  sharedBy: string[];
}
export interface Entry {
  id: string;
  what: string;
  time: string;
  note: string;
  cost: Cost | null;
}
export interface Traveller {
  id: string;
  name: string;
}
export interface Item {
  id: string;
  name: string;
  packed: boolean;
}
export interface Trip {
  id: string;
  name: string;
  firstDay: string;
  days: Entry[][];
  travellers: Traveller[];
  /** Worth of one unit in euros. */
  rates: Partial<Record<Currency, number>>;
  packing: Item[];
}

/** Not crypto.randomUUID: that is missing when served over plain http. */
export const newId = (): string => Date.now().toString(36) + Math.random().toString(36).slice(2, 10);

export const sameText = (a: string, b: string): boolean =>
  a.trim().toLocaleLowerCase() === b.trim().toLocaleLowerCase();

export function createTrip(name: string, firstDay: string, numberOfDays: number): Trip {
  return {
    id: newId(),
    name: name.trim(),
    firstDay,
    days: Array.from({ length: numberOfDays }, () => []),
    travellers: [],
    rates: {},
    packing: [],
  };
}

export function findEntry(trip: Trip, id: string): { day: number; index: number; entry: Entry } | null {
  for (const [day, entries] of trip.days.entries()) {
    const index = entries.findIndex((e) => e.id === id);
    const entry = entries[index];
    if (entry) return { day, index, entry };
  }
  return null;
}

/** Whether everyone named in a cost (still) travels along. */
export function knowsPeople(trip: Trip, cost: Cost | null): boolean {
  return !cost || [cost.paidBy, ...cost.sharedBy].every((id) => trip.travellers.some((t) => t.id === id));
}

export function addEntry(trip: Trip, day: number, entry: Entry): Trip {
  return { ...trip, days: trip.days.map((list, d) => (d === day ? [...list, entry] : list)) };
}

/**
 * Saves an edited entry. Only what the form changed compared with `base` is
 * written, so changes made meanwhile elsewhere survive. An entry that has been
 * removed meanwhile is added again.
 */
export function saveEnt
... [19232 more characters]
````
</details>

**8. Bash** 
````
cd /work/review/B/src/components; cat Board.tsx Day.tsx EntryForm.tsx
````
<details><summary>result, 14244 chars</summary>

````
import { useRef, useState } from 'react';
import { flushSync } from 'react-dom';
import { findEntry, matches, stepEntry, type Trip } from '../model';
import type { Store } from '../store';
import { Day } from './Day';
import type { Editing } from './EntryForm';
import { Money } from './Money';
import { Packing } from './Packing';

export function Board({ store, trip }: { store: Store; trip: Trip }) {
  const [search, setSearch] = useState('');
  const [editing, setEditing] = useState<Editing | null>(null);
  const root = useRef<HTMLDivElement>(null);
  const searching = search.trim() !== '';
  const found = !searching || trip.days.some((list) => list.some((e) => matches(e, search)));

  const focus = (key: string) => root.current?.querySelector<HTMLElement>(`[data-focus="${key}"]`)?.focus();

  function step(id: string, direction: -1 | 1) {
    // Render at once: the button may be a new element afterwards and needs focus again.
    flushSync(() => {
      store.change((t) =>
        t ? stepEntry(t, id, direction, (e) => !searching || matches(e, search)) : t,
      );
    });
    focus(`${direction === -1 ? 'up' : 'down'}-${id}`);
  }

  function closeForm() {
    if (!editing) return;
    const key = editing.base ? `edit-${editing.base.id}` : `add-${editing.day}`;
    flushSync(() => setEditing(null));
    focus(key);
  }

  // Where the open form belongs now; the entry may have moved or gone meanwhile.
  const current = editing?.base ? findEntry(trip, editing.base.id) : null;
  const formDay = current?.day ?? (editing ? Math.min(editing.day, trip.days.length - 1) : -1);
  const removed = Boolean(editing?.base && !current);

  return (
    <div ref={root}>
      <div className="search no-print">
        <label>
          Search trip
          <input type="search" value={search} onChange={(e) => setSearch(e.target.value)} />
        </label>
        <p role="status">{found ? '' : `Nothing found for "${search}"`}</p>
      </div>
      <div className="days">
        {trip.days.map((entries, day) => (
          <Day
            key={day}
            store={store}
            trip={trip}
            day={day}
            entries={entries}
            search={search}
            editing={day === formDay ? editing : null}
            removed={removed}
            setEditing={setEditing}
            closeForm={closeForm}
            step={step}
          />
        ))}
      </div>
      <div className="extras">
        <Money store={store} trip={trip} />
      
... [11744 more characters]
````
</details>

**9. Bash** 
````
cd /work/review/B; cat src/components/{CreateTrip,Money,Packing,TripFiles}.tsx src/styles.css index.html vite.config.ts package.json README.md
````
<details><summary>result, 16200 chars</summary>

````
import { useState, type SubmitEvent } from 'react';
import { isDate } from '../file';
import { createTrip, MAX_DAYS } from '../model';
import type { Store } from '../store';

export function CreateTrip({ store }: { store: Store }) {
  const [name, setName] = useState('');
  const [firstDay, setFirstDay] = useState('');
  const [days, setDays] = useState('');
  const [error, setError] = useState('');

  function submit(event: SubmitEvent) {
    event.preventDefault();
    const count = Number(days);
    if (!name.trim()) setError('Give the trip a name.');
    else if (!isDate(firstDay)) setError('Choose the first day.');
    else if (!Number.isInteger(count) || count < 1 || count > MAX_DAYS) {
      setError(`The number of days must be from 1 to ${MAX_DAYS}.`);
    } else {
      // If another tab created a trip meanwhile, that one stays.
      store.change((current) => current ?? createTrip(name, firstDay, count));
    }
  }

  return (
    <form className="card create" onSubmit={submit} noValidate>
      <label>
        Trip name
        <input value={name} maxLength={100} onChange={(e) => setName(e.target.value)} />
      </label>
      <label>
        First day
        <input type="date" value={firstDay} onChange={(e) => setFirstDay(e.target.value)} />
      </label>
      <label>
        Number of days
        <input type="number" min={1} max={MAX_DAYS} value={days} onChange={(e) => setDays(e.target.value)} />
      </label>
      {error && (
        <p role="alert" className="error">
          {error}
        </p>
      )}
      <button type="submit">Create trip</button>
    </form>
  );
}
import { useState, type SubmitEvent } from 'react';
import { addTraveller, isInCosts, removeTraveller, sameText, setRate, type Currency, type Trip } from '../model';
import { balance, currenciesInUse, formatBalance, parseRate } from '../money';
import type { Store } from '../store';

export function Money({ store, trip }: { store: Store; trip: Trip }) {
  const [name, setName] = useState('');
  const [error, setError] = useState('');
  const currencies = currenciesInUse(trip);
  const result = balance(trip);

  function add(event: SubmitEvent) {
    event.preventDefault();
    if (!name.trim()) return;
    if (trip.travellers.some((t) => sameText(t.name, name))) {
      return setError(`${name.trim()} is already on the list.`);
    }
    store.change((t) => t && addTraveller(t, name));
    setName('');
    setError('');
  }

  return (
    <>
      <section classNam
... [13700 more characters]
````
</details>

**10. Bash** 
````
cd /work/review; cat A/playwright.config.ts B/playwright.config.ts A/vitest.config.ts; wc -l A/tests/*/* B/tests/* B/e2e/*; cat B/tests/app.test.tsx; sed -n 1,80p B/tests/store.test.ts
````
<details><summary>result, 11064 chars</summary>

````
import { existsSync } from 'node:fs';
import { defineConfig } from '@playwright/test';

const chromium = '/opt/pw-browsers/chromium';
const port = Number(process.env.E2E_PORT ?? 4317);
// Never the server root: every test also proves that the site works from any folder.
const url = `http://localhost:${port}/some/folder/`;

export default defineConfig({
  testDir: 'tests/e2e',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  use: {
    baseURL: url,
    launchOptions: existsSync(chromium) ? { executablePath: chromium } : {},
  },
  webServer: {
    command: `node tests/serve-dist.mjs ${port}`,
    url,
    reuseExistingServer: false,
  },
});
import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: 'e2e',
  use: {
    baseURL: 'http://127.0.0.1:4173/dist/',
    launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
  },
  // Serves the project root, so the built app runs from a sub-folder.
  webServer: { command: 'node e2e/serve.js', url: 'http://127.0.0.1:4173/dist/index.html' },
});
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: { include: ['tests/unit/**/*.test.{ts,tsx}'] },
});
   394 A/tests/e2e/cost.spec.ts
   141 A/tests/e2e/entry.spec.ts
   253 A/tests/e2e/file.spec.ts
    70 A/tests/e2e/helpers.ts
   281 A/tests/e2e/move.spec.ts
   159 A/tests/e2e/pack.spec.ts
   193 A/tests/e2e/phone.spec.ts
   136 A/tests/e2e/print.spec.ts
   228 A/tests/e2e/save.spec.ts
    89 A/tests/e2e/search.spec.ts
   113 A/tests/e2e/trip.spec.ts
   173 A/tests/e2e/undo.spec.ts
    77 A/tests/unit/balance.test.ts
    14 A/tests/unit/dates.test.ts
   149 A/tests/unit/file.test.ts
    36 A/tests/unit/move.test.ts
   200 A/tests/unit/store.test.ts
   132 B/tests/app.test.tsx
   140 B/tests/model.test.ts
    82 B/tests/store.test.ts
    18 B/e2e/serve.js
   119 B/e2e/tripboard.spec.ts
  3197 total
import { act, cleanup, fireEvent, render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { App } from '../src/App';

const button = (name: string) => screen.getByRole('button', { name });
const day = (n: number) => within(screen.getByRole('region', { name: `Day ${n}` }));
const titles = (n: number) => day(n).queryAllByRole('listitem').map((li) => li.querySelector('strong')?.textContent);

async function setup() {
  const user = userEvent.setup();
  render(<App />);
... [8564 more characters]
````
</details>

**11. Bash** 
````
cd /work/review; cat B/tests/model.test.ts B/e2e/tripboard.spec.ts; cat A/tests/unit/store.test.ts; cat A/tests/e2e/{move,save,print,phone,helpers}*.ts
````
<details><summary>result, 2198 chars</summary>

````
<persisted-output>
Output too large (57.5KB). Full output saved to: /root/.claude/projects/-work-review/a460ed0f-3a7d-45c5-8e25-1419da1a6183/tool-results/b1m0wtuom.txt

Preview (first 2KB):
import { describe, expect, it } from 'vitest';
import { exportText, fileName, importText } from '../src/file';
import {
  addEntry,
  addItems,
  addTraveller,
  createTrip,
  findEntry,
  matches,
  placeEntry,
  saveEntry,
  setRate,
  stepEntry,
  type Cost,
  type Entry,
  type Trip,
} from '../src/model';
import { balance, parseAmount, parseRate } from '../src/money';
import { TEMPLATES } from '../src/templates';

const entry = (id: string, cost: Cost | null = null): Entry => ({ id, what: id, time: '', note: '', cost });
const layout = (trip: Trip) => trip.days.map((d) => d.map((e) => e.id).join('')).join('|');
const sample = () => ['a', 'b', 'c'].reduce((t, id) => addEntry(t, 0, entry(id)), createTrip('T', '2026-05-01', 3));

describe('moving', () => {
  it('steps within a day and into the neighbouring days', () => {
    let trip = sample();
    expect(layout((trip = stepEntry(trip, 'b', 1)))).toBe('acb||');
    expect(layout((trip = stepEntry(trip, 'b', 1)))).toBe('ac|b|');
    expect(layout((trip = stepEntry(trip, 'b', -1)))).toBe('acb||');
    expect(layout(stepEntry(trip, 'a', -1))).toBe('acb||');
    expect(stepEntry(trip, 'a', -1)).toBe(trip);
  });

  it('enters the next day at its top', () => {
    const trip = addEntry(sample(), 1, entry('x'));
    expect(layout(stepEntry(trip, 'c', 1))).toBe('ab|cx|');
  });

  it('steps over entries hidden by a search', () => {
    const visible = (e: Entry) => e.id !== 'b';
    expect(layout(stepEntry(sample(), 'c', -1, visible))).toBe('cab||');
    expect(layout(stepEntry(sample(), 'a', 1, visible))).toBe('bca||');
  });

  it('places anywhere', () => {
    expect(layout(placeEntry(sample(), 'c', 0, 'a'))).toBe('cab||');
    expect(layout(placeEntry(sample(), 'a', 2, null))).toBe('bc||a');
    const trip = sample();
    expect(placeEntry(trip, 'b', 0, 'c')).toBe(trip);
  });
});

describe('editing and searching', () => {
  it('keeps fields changed elsewhere and brings back a removed entry', () => {
...
</persisted-output>
````
</details>

**12. Bash** 
````
cd /work/review; grep -nE "test\(|dragTo|emulateMedia|setViewport|viewport" B/e2e/tripboard.spec.ts; grep -nE "searching|search" A/tests/e2e/move.spec.ts | head; grep -n "tab\|both\|second" A/tests/e2e/save.spec.ts | head -20
````
<details><summary>result, 1926 chars</summary>

````
31:test('drags entries within and between days', async ({ page }) => {
36:  await item('C').dragTo(item('A'), { targetPosition: { x: 20, y: 5 } });
38:  await item('C').dragTo(day(page, 2));
40:  await item('A').dragTo(item('C'), { targetPosition: { x: 20, y: 5 } });
46:test('moves with the keyboard and keeps focus', async ({ page }) => {
59:test('two tabs do not lose each other’s changes', async ({ page, context }) => {
69:test('exports and imports', async ({ page }) => {
84:test('prints everything without controls, even while searching', async ({ page }) => {
92:  await page.emulateMedia({ media: 'print' });
100:test('fits a phone', async ({ page }) => {
101:  await page.setViewportSize({ width: 320, height: 640 });
111:test('desktop picture', async ({ page }) => {
112:  await page.setViewportSize({ width: 1280, height: 800 });
166:test('MOVE-01: no dragging while a search is active', async ({ page }) => {
168:  await page.getByRole('searchbox', { name: 'Search trip', exact: true }).fill('a');
172:  await page.getByRole('searchbox', { name: 'Search trip', exact: true }).fill('  ');
270:test('MOVE-02: both buttons of every entry are off while a search is active', async ({ page }) => {
272:  await page.getByRole('searchbox', { name: 'Search trip', exact: true }).fill('b');
29:test('SAVE-02: an entry added in one tab appears in the other', async ({ page }) => {
35:test('SAVE-02: creating a trip replaces the form in the other tab', async ({ context, page }) => {
73:/** What an import or undo in another tab writes. */
97:test('SAVE-03: alternating changes in two tabs are all kept', async ({ context, page }) => {
116:  test(`SAVE-03: Save of a form opened earlier in a ${kind} tab keeps other entries`, async ({ context, page }) => {
131:  test(`SAVE-03: Save in a ${kind} tab does not bring back a removed entry`, async ({ context, page }) => {
141:    // a following tab has closed the form by itself
````
</details>

I've read both implementations' source and checked their test coverage; now writing `result.json`.


**13. Bash** 
````
cd /work/review; cat > result.json <<'EOF'
{
 "ranking": ["A", "B"],
 "scores": {
  "A": {"correctness": 8, "fit": 7, "clarity": 7, "tests": 9, "overall": 8},
  "B": {"correctness": 7, "fit": 8, "clarity": 8, "tests": 6, "overall": 7}
 },
 "findings": [
  {"alternative":"A","severity":"minor","what":"Saving an edit writes all four fields from the form draft. If another tab changed the same entry while the form was open (for example its note), saving a title change here silently reverts it.","where":"A/src/changes.ts:editEntry; A/src/ui/TripView.tsx:save"},
  {"alternative":"A","severity":"minor","what":"While a search is active, Move up/down are aria-disabled and dragging is off. The request asks for moving without such an exception, and nothing on screen explains why the controls stopped working.","where":"A/src/ui/TripView.tsx:moveButton and drag.source(entry.id, !searching && ...)"},
  {"alternative":"A","severity":"minor","what":"If the edited entry is removed in another tab, the form is closed during render and the typed draft is lost without a message.","where":"A/src/ui/TripView.tsx:stale / setForm(null)"},
  {"alternative":"A","severity":"minor","what":"Travellers and packing items cannot be removed and there is no way to start a new trip. A typo can only be taken back through Undo. The request does not ask for these, but users will miss them.","where":"A/src/ui/Travellers.tsx; A/src/ui/PackingList.tsx"},
  {"alternative":"A","severity":"minor","what":"More machinery to maintain: two separate trip validators (shallow for storage, strict for files), tripKey guards threaded through every change because the trip has no id, and one large TripView holding form, focus, search, drag marks and rendering.","where":"A/src/validate.ts; A/src/file.ts:holds; A/src/changes.ts:tripKey; A/src/ui/TripView.tsx"},
  {"alternative":"A","severity":"minor","what":"npm test builds and runs the whole Playwright suite, so it fails after a plain npm install on a machine without a Playwright browser.","where":"A/package.json:scripts.test; A/playwright.config.ts"},
  {"alternative":"B","severity":"minor","what":"If stored data is unreadable and the backup copy cannot be written (quota), the state becomes empty and the next change may overwrite the only copy of the original, despite the comment saying this never happens.","where":"B/src/store.ts:read() catch block and write()"},
  {"alternative":"B","severity":"minor","what":"An incomplete time (for example only the hour typed) gives an empty value and is saved as no time, with no message.","where":"B/src/components/EntryForm.tsx:submit"},
  {"alternative":"B","severity":"minor","what":"An invalid exchange rate only sets aria-invalid, which has no style and no message. The stored rate is removed and the user sees only that the balance wants a rate.","where":"B/src/components/Money.tsx:Rate; B/src/styles.css"},
  {"alternative":"B","severity":"minor","what":"Board is keyed by trip id, so importing a file of the curren
... [1616 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I ranked A first and B second, and marked it a close call; details and file references are in `result.json`. A handles failures and bad input more carefully and is much better tested, while B is smaller, easier to read and better at keeping concurrent edits and moving during search. I judged this by reading the code and checking parts of the tests, without running either one.
