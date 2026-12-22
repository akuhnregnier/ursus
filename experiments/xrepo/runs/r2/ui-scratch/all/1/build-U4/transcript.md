# 1 / build-U4


**1. Bash** 
````
cd /work/tripboard; git log --oneline; git status --short; ls -a . specgraph /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs; cat package.json CLAUDE.md README* 2>/dev/null
````
<details><summary>result (error), 9534 chars</summary>

````
Exit code 1
7413998 Add travellers, costs, exchange rates and the balance (COST-01..05)
373a54d Move entries by drag or buttons, undo, and search
6258668 Scaffold Tripboard: store, trip, entries, saving and two tabs
7336983 Add the Tripboard spec graph
3055e52 Initial commit
.:
.
..
.claude
.git
.gitignore
dist
index.html
node_modules
package-lock.json
package.json
playwright.config.ts
specgraph
src
test-results
tests
tsconfig.json
vite.config.ts
vitest.config.ts

/work/handoff:
.
..

specgraph:
.
..
graph.json
nodes
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Read all of it; every rule is binding. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on 
... [7034 more characters]
````
</details>

**2. Bash** 
````
cd /work/tripboard; ls -R src tests; cat src/*.ts* src/*/*.ts* 2>/dev/null; cat tsconfig*.json playwright.config.ts vite*.ts
````
<details><summary>result, 2212 chars</summary>

````
<persisted-output>
Output too large (47.3KB). Full output saved to: /root/.claude/projects/-work-tripboard/e0bab4d6-5168-42ff-ad64-4d5bcfeed005/tool-results/bl9wckhba.txt

Preview (start and end):
src:
balance.ts
changes.ts
costDraft.ts
dates.ts
ids.ts
main.tsx
money.ts
search.ts
store.ts
styles.css
types.ts
ui
validate.ts

src/ui:
App.tsx
Balance.tsx
CostFields.tsx
CreateTripForm.tsx
EntryForm.tsx
ExchangeRates.tsx
Travellers.tsx
TripView.tsx
UndoButton.tsx
useEntryDrag.ts
useUndoKey.ts

tests:
e2e
serve-dist.mjs
unit

tests/e2e:
cost.spec.ts
entry.spec.ts
helpers.ts
move.spec.ts
phone.spec.ts
save.spec.ts
search.spec.ts
trip.spec.ts
undo.spec.ts

tests/unit:
balance.test.ts
[… 45.4KB omitted …]
}
{
  "compilerOptions": {
    "target": "ES2020",
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "moduleResolution": "bundler",
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,
    "isolatedModules": true,
    "skipLibCheck": true,
    "noEmit": true,
    "types": ["node", "vite/client"]
  },
  "include": ["src", "tests", "vite.config.ts", "vitest.config.ts", "playwright.config.ts"]
}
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
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';

export default defineConfig({
  base: './',
  plugins: [react()],
  build: { target: 'es2020' },
});
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: { include: ['tests/unit/**/*.test.{ts,tsx}'] },
});
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/tripboard/src; cat types.ts store.ts changes.ts validate.ts ids.ts
````
<details><summary>result, 12947 chars</summary>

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
... [10447 more characters]
````
</details>

**4. Bash** 
````
cd /work/tripboard/src; cat ui/App.tsx ui/TripView.tsx ui/Travellers.tsx ui/ExchangeRates.tsx
````
<details><summary>result, 15105 chars</summary>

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
        <CreateTripForm store={store} historyLength={historyLength} />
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
import { Travellers } from './Travellers';
import { UndoButton } from './UndoButton';
import { useEntryDrag } from './useEntryDrag';

/** The one entry form of the app: adding to a day, or editing an entry. */
type OpenForm = {
  session: number;
  tripKey: string;
  draft: EntryDraft;
  error: string | null;
} & ({ dayIndex: number; entryId: null } | { dayIndex: null; entryId: string });

const emptyDraft = (): EntryDraft => ({ title: '', time: '', note: '', cost
... [12605 more characters]
````
</details>

**5. Bash** 
````
cd /work/tripboard/src; cat ui/CreateTripForm.tsx ui/UndoButton.tsx ui/useUndoKey.ts ui/useEntryDrag.ts styles.css main.tsx dates.ts
````
<details><summary>result, 9445 chars</summary>

````
import { useRef, useState, type FormEvent } from 'react';
import { createTrip } from '../changes';
import { isTripDate } from '../dates';
import type { Store } from '../store';
import { UndoButton } from './UndoButton';

export function CreateTripForm({ store, historyLength }: { store: Store; historyLength: number }) {
  const [name, setName] = useState('');
  const [firstDay, setFirstDay] = useState('');
  const [dayCount, setDayCount] = useState('');
  const [error, setError] = useState<string | null>(null);
  const dateInput = useRef<HTMLInputElement>(null);

  function submit(event: FormEvent) {
    event.preventDefault();
    const trimmed = name.trim();
    const count = Number(dayCount);
    if (!trimmed) return setError('Trip name: enter a name.');
    if (dateInput.current?.validity.badInput || !isTripDate(firstDay)) {
      return setError('First day: enter a date from 1900 to 2999.');
    }
    if (dayCount === '' || !Number.isInteger(count) || count < 1 || count > 60) {
      return setError('Number of days: enter a whole number from 1 to 60.');
    }
    setError(null);
    store.commit(createTrip(trimmed, firstDay, count));
  }

  return (
    <>
      <h1>Tripboard</h1>
      <div className="actions">
        <UndoButton store={store} historyLength={historyLength} />
      </div>
      <form onSubmit={submit} noValidate>
        <label>
          Trip name
          <input value={name} maxLength={200} onChange={(e) => setName(e.target.value)} />
        </label>
        <label>
          First day
          <input
            ref={dateInput}
            type="date"
            min="1900-01-01"
            max="2999-12-31"
            value={firstDay}
            onChange={(e) => setFirstDay(e.target.value)}
          />
        </label>
        <label>
          Number of days
          <input type="number" min={1} max={60} value={dayCount} onChange={(e) => setDayCount(e.target.value)} />
        </label>
        {error && <p role="alert">{error}</p>}
        <button type="submit">Create trip</button>
      </form>
    </>
  );
}
import type { Store } from '../store';

export function UndoButton({ store, historyLength }: { store: Store; historyLength: number }) {
  return (
    <button type="button" disabled={historyLength === 0} onClick={() => store.undo()}>
      Undo
    </button>
  );
}
import { useEffect } from 'react';
import type { Store } from '../store';

/** Input types nobody types in; every other input has the browser's own text 
... [6945 more characters]
````
</details>

**6. Bash** 
````
cd /work/tripboard; cat tests/e2e/helpers.ts tests/e2e/phone.spec.ts; sed -n 1,80p tests/e2e/cost.spec.ts; cat tests/serve-dist.mjs; ls tests/unit; ursus --help; cat .gitignore
````
<details><summary>result, 12627 chars</summary>

````
import { expect, type Locator, type Page } from '@playwright/test';

export async function createTrip(page: Page, name = 'Alps', firstDay = '2027-05-03', days = '3') {
  await page.getByLabel('Trip name').fill(name);
  await page.getByLabel('First day').fill(firstDay);
  await page.getByLabel('Number of days').fill(days);
  await page.getByRole('button', { name: 'Create trip', exact: true }).click();
  await expect(page.getByRole('heading', { level: 1, name, exact: true })).toBeVisible();
}

export async function start(page: Page, days = '3') {
  await page.goto('./');
  await createTrip(page, 'Alps', '2027-05-03', days);
}

export const day = (page: Page, n: number) => page.getByRole('region', { name: `Day ${n}`, exact: true });
export const dayRegions = (page: Page) => page.getByRole('region', { name: /^Day / });
export const button = (scope: Page | Locator, name: string) => scope.getByRole('button', { name, exact: true });
export const field = (scope: Page | Locator, name: string) => scope.getByRole('textbox', { name, exact: true });
export const time = (scope: Page | Locator) => scope.getByLabel('Time', { exact: true });
export const entries = (page: Page, n: number) => day(page, n).getByRole('listitem');
export const titles = (page: Page, n: number) => day(page, n).locator('li .title');

export async function addEntry(page: Page, n: number, what: string, at = '', note = '') {
  await button(day(page, n), 'Add entry').click();
  await field(page, 'What').fill(what);
  if (at) await time(page).fill(at);
  if (note) await field(page, 'Note').fill(note);
  await button(page, 'Save').click();
  await expect(entryForms(page)).toHaveCount(0);
}

/** The entry form, not the forms that are always on the page. */
export const entryForms = (scope: Page | Locator) => scope.locator('form:has(textarea)');

export const stored = (page: Page) => page.evaluate(() => JSON.parse(localStorage.getItem('tripboard')!));

/** Keeps this page's view stale: it never hears about other tabs' writes. */
export const deafen = (page: Page) =>
  page.addInitScript(() => window.addEventListener('storage', (e) => e.stopImmediatePropagation(), true));

export const region = (page: Page, name: string) => page.getByRole('region', { name, exact: true });

export async function addTravellers(page: Page, ...names: string[]) {
  for (const name of names) {
    await field(page, 'Traveller name').fill(name);
    await button(page, 'Add traveller').click();
    await expect(field(page, 'Travel
... [10127 more characters]
````
</details>

**7. Bash** 
````
cd /work/tripboard; ls specgraph/nodes; cat specgraph/nodes/SAVE-0[1234].json specgraph/nodes/FILE*.json specgraph/nodes/PACK*.json; ursus search import; ursus check --strict; cat tests/e2e/save.spec.ts | head -80; cat tests/e2e/search.spec.ts | head -30
````
<details><summary>result, 5055 chars</summary>

````
api_contracts
behaviors
decisions
domains
features
foundations
policies
cat: 'specgraph/nodes/SAVE-0[1234].json': No such file or directory
cat: 'specgraph/nodes/FILE*.json': No such file or directory
cat: 'specgraph/nodes/PACK*.json': No such file or directory
DEC-SCOPE	What version 1 deliberately does not do
DOM-TRIP	Trip data: days, entries, costs, travellers, rates, packing items
TRIP-01	Create a trip
FILE	Export and import
FILE-02	Import a trip after asking
FILE-03	Refuse a file that is not a trip
PHONE-01	The whole app works on a 360px touch screen
ok: 0 error(s), 0 warning(s)
import { expect, test, type Page } from '@playwright/test';
import { addEntry, button, createTrip, day, deafen, entries, field, start, stored, titles, entryForms } from './helpers';

test('SAVE-01: every change is there after a reload', async ({ page }) => {
  await start(page);
  await page.reload();
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Alps');
  await addEntry(page, 1, 'A');
  await addEntry(page, 1, 'B');
  await page.reload();
  await expect(titles(page, 1)).toHaveText(['A', 'B']);
  await button(page, 'Edit A').click();
  await field(page, 'What').fill('A2');
  await button(page, 'Save').click();
  await page.reload();
  await expect(titles(page, 1)).toHaveText(['A2', 'B']);
  await button(page, 'Remove B').click();
  await page.reload();
  await expect(titles(page, 1)).toHaveText(['A2']);
});

async function twoTabs(page: Page) {
  await start(page);
  const other = await page.context().newPage();
  await other.goto('./');
  return other;
}

test('SAVE-02: an entry added in one tab appears in the other', async ({ page }) => {
  const other = await twoTabs(page);
  await addEntry(page, 2, 'Hike');
  await expect(titles(other, 2)).toHaveText(['Hike']);
});

test('SAVE-02: creating a trip replaces the form in the other tab', async ({ context, page }) => {
  await page.goto('./');
  const other = await context.newPage();
  await other.goto('./');
  await createTrip(page);
  await expect(other.getByRole('heading', { level: 1 })).toHaveText('Alps');
  await expect(button(other, 'Create trip')).toHaveCount(0);
});

test('SAVE-02: an open form keeps what was typed and its Save wins', async ({ page }) => {
  await addEntryThenEdit(page, async (other) => {
    await button(other, 'Edit A').click();
    await field(other, 'What').fill('theirs');
    await field(other, 'Note').fill('their note');
    await button(other, 'Save').click();
    await expect
... [2555 more characters]
````
</details>

**8. Bash** 
````
cd /work/tripboard/specgraph; cat behaviors/{FILE,PACK}*.json behaviors/SAVE-0[24]*.json behaviors/TRIP-02*.json; cat api_contracts/*.json; cat graph.json | head -40; cat /opt/ursus/docs/workflow.md | sed -n '/affected/,+15p' | head -40
````
<details><summary>result, 5422 chars</summary>

````
cat: 'behaviors/FILE*.json': No such file or directory
cat: 'behaviors/PACK*.json': No such file or directory
cat: 'behaviors/SAVE-0[24]*.json': No such file or directory
cat: 'behaviors/TRIP-02*.json': No such file or directory
cat: 'api_contracts/*.json': No such file or directory
{
  "$schema": "https://ursus.invalid/schemas/graph.schema.json",
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "FND-APP",
      "path": "nodes/foundations/FND-APP.json",
      "expectedType": "foundation"
    },
    {
      "id": "DEC-STACK",
      "path": "nodes/decisions/DEC-STACK.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-STORE",
      "path": "nodes/decisions/DEC-STORE.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-SCOPE",
      "path": "nodes/decisions/DEC-SCOPE.json",
      "expectedType": "decision"
    },
    {
      "id": "POL-UI",
      "path": "nodes/policies/POL-UI.json",
      "expectedType": "policy"
    },
    {
      "id": "POL-PHONE",
      "path": "nodes/policies/POL-PHONE.json",
      "expectedType": "policy"
    },
    {
      "id": "DOM-TRIP",
      "path": "nodes/domains/DOM-TRIP.json",
      "expectedType": "domain"
    },
    {
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only in the source node; never write inverses.
4. If a decision replaces another, add the new decision with `supersedes` instead of editing history, so that only the new one still reaches other nodes through layers. Reword the superseded decision's `verification` to what still holds, so it does not contradict its successor.
5. Run the check; fix every finding at its code ([error codes](validation.md#integrity-codes)).
6. If nodes pinned by others changed, update the dependents' pins deliberately (a stale pin is the signal that the derived work must be revisited).

## Remove or rename a node

| Situation | Do |
|---|---|
1. `ursus affected ID` and `ursus show ID`. This has to come first: once
... [2922 more characters]
````
</details>

**9. Bash** 
````
cd /work/tripboard/specgraph/nodes; ls */; cat behaviors/SAVE-0[24]*.json api_contracts/*.json; cat behaviors/COST-01*.json
````
<details><summary>result, 6123 chars</summary>

````
api_contracts/:
API-FILE.json

behaviors/:
COST-01.json
COST-02.json
COST-03.json
COST-04.json
COST-05.json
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
PHONE-01.json
PRINT-01.json
SAVE-01.json
SAVE-02.json
SAVE-03.json
SAVE-04.json
SEARCH-01.json
TRIP-01.json
TRIP-02.json
UNDO-01.json
UNDO-02.json

decisions/:
DEC-SCOPE.json
DEC-STACK.json
DEC-STORE.json

domains/:
DOM-MONEY.json
DOM-TRIP.json

features/:
COST.json
ENTRY.json
FILE.json
MOVE.json
PACK.json
PHONE.json
PRINT.json
SAVE.json
SEARCH.json
TRIP.json
UNDO.json

foundations/:
FND-APP.json

policies/:
POL-PHONE.json
POL-UI.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SAVE-02",
  "type": "behavior",
  "title": "Other tabs follow changes at once",
  "expectation": "When the trip is open in two tabs and one changes it, the other shows the change without reloading.",
  "constraints": [
    "If the entry being edited, or the day of an open form, no longer exists after the change (removed, undone, trip replaced by import), the form closes without saving",
    "Otherwise an open form stays open with what was typed; its Save writes the form's fields over the entry as it is then (last save wins, Undo gets the other version back)",
    "Trip name, first day and number of days never change within a trip: a stored trip that differs in one of them is another trip, so open forms close. One equal in all three (a re-import of the same trip) counts as the same trip, and a form stays open if its day or entry is still there"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"SAVE-02:\"",
      "asserts": [
        "with two pages of one browser context, an entry added in one appears in the other",
        "creating a trip in one tab replaces the form in the other",
        "an open edit form keeps what was typed when the other tab changes its entry, and Save wins",
        "a form closes without saving when its entry is removed or the trip is gone or replaced, and stays closed"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "SAVE-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "SAVE-04",
  "type": "behavior",
  "title": "Storage problems are told, never silently ignored",
  "expectation": "If storage cannot be written or read, the app says so in an alert and does not destroy what is stored.",
  "constraints": [
    "On a
... [3623 more characters]
````
</details>

Reading the existing code and spec is done. Next I'm checking the input limits, so the trip-file reader accepts everything the app can create, and then writing the packing list and export/import.


**10. Bash** 
````
cd /work/tripboard/src; cat money.ts costDraft.ts ui/EntryForm.tsx ui/CostFields.tsx; sed -n 1,30p ../tests/unit/store.test.ts
````
<details><summary>result, 8783 chars</summary>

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
// What the cost fields of the entry form hold, and how that becomes a Cost.
import { formatAmount, parseAmount } from './money';
import type { Cost, Currency, Trip } from './types';

export interface CostDraft {
  amount: string;
  currency: Currency;
  /** null, or 
... [6283 more characters]
````
</details>

**11. Bash** 
````
cd /work/tripboard && python3 - <<'EOF'
import re
def sub(path, old, new, count=1):
    s=open(path).read()
    assert s.count(old)>=1,(path,old)
    open(path,'w').write(s.replace(old,new,count))

sub('src/validate.ts','const trip = shape({','/** Field types, 1 to 60 days and a real first day; not the other DOM-TRIP invariants. */\nexport const isTrip: Check = shape({')
sub('src/validate.ts','  trip: nullable(trip),\n  history: arrayOf(shape({ trip: nullable(trip),','  trip: nullable(isTrip),\n  history: arrayOf(shape({ trip: nullable(isTrip),')

open('src/changes.ts','a').write('''
/** Appends, unpacked, the items whose name is not on the list yet (ignoring case). */
export function addItems(key: string, items: Pick<Trip['packing'][number], 'id' | 'name'>[]) {
  return (trip: Trip | null): Trip | null => {
    if (!trip || tripKey(trip) !== key) return trip;
    const taken = new Set(trip.packing.map((item) => item.name.toLowerCase()));
    const added = items.filter(({ name }) => !taken.has(name.toLowerCase()));
    if (!added.length) return trip;
    return { ...trip, packing: [...trip.packing, ...added.map(({ id, name }) => ({ id, name, packed: false }))] };
  };
}

export function setPacked(key: string, id: string, packed: boolean) {
  return (trip: Trip | null): Trip | null => {
    if (!trip || tripKey(trip) !== key) return trip;
    if (!trip.packing.some((item) => item.id === id && item.packed !== packed)) return trip;
    return { ...trip, packing: trip.packing.map((item) => (item.id === id ? { ...item, packed } : item)) };
  };
}
''')

sub('src/ui/TripView.tsx',"import { ExchangeRates } from './ExchangeRates';\n","""import { ExchangeRates } from './ExchangeRates';
import { ExportButton } from './ExportButton';
import { ImportTrip } from './ImportTrip';
import { PackingList } from './PackingList';
""")
sub('src/ui/TripView.tsx','''        <UndoButton store={store} historyLength={historyLength} />
      </div>
''','''        <UndoButton store={store} historyLength={historyLength} />
        <ExportButton trip={trip} />
      </div>
      <ImportTrip
        store={store}
        onImported={() => {
          // also when the imported trip looks like the same one, which would keep the form open
          setForm(null);
          onQuery('');
        }}
      />
''')
sub('src/ui/TripView.tsx','      <Balance trip={trip} />\n','      <Balance trip={trip} />\n      <PackingList store={store} trip={trip} />\n')

# the import field is on the create form too
sub('src/ui/App.tsx','<CreateTripForm store={store} historyLength={historyLength} />',"<CreateTripForm store={store} historyLength={historyLength} onImported={() => setQuery('')} />")
sub('src/ui/CreateTripForm.tsx',"import type { Store } from '../store';\n","import type { Store } from '../store';\nimport { ImportTrip } from './ImportTrip';\n")
sub('src/ui/CreateTripForm.tsx','export function CreateTripForm({ store, historyLength }: { store: Store; historyLength: number }) {','''interface 
... [32085 more characters]
````
<details><summary>result, 2615 chars</summary>

````
> tripboard@1.0.0 typecheck
> tsc --noEmit


> tripboard@1.0.0 test:unit
> vitest run


 RUN  v5.1.2 /work/tripboard


 Test Files  5 passed (5)
      Tests  76 passed (76)
   Start at  16:26:30
   Duration  350ms (transform 53%, tests 24%, import 20%, worker 4%)

  ✓  122 tests/e2e/undo.spec.ts:55:1 › UNDO-01: the search text and an open form stay (1.1s)
  ✓  123 tests/e2e/undo.spec.ts:76:1 › UNDO-01: a form whose entry moves back keeps its text without taking the focus (645ms)
  ✓  119 tests/e2e/undo.spec.ts:6:1 › UNDO-01: 25 changes are undone one after the other in reverse order (4.7s)
  ✓  124 tests/e2e/undo.spec.ts:89:3 › UNDO-02: Control+z undoes one step from the body, a button or a checkbox (784ms)
  ✓  126 tests/e2e/undo.spec.ts:125:1 › UNDO-02: in a field one types in the trip does not change (740ms)
  ✓  125 tests/e2e/undo.spec.ts:89:3 › UNDO-02: Meta+z undoes one step from the body, a button or a checkbox (901ms)
  ✓  128 tests/e2e/undo.spec.ts:164:1 › UNDO-02: nothing happens when there is nothing to undo (276ms)
  ✓  127 tests/e2e/undo.spec.ts:150:1 › UNDO-02: Shift+Ctrl+Z does nothing to the trip (611ms)


  1) tests/e2e/move.spec.ts:213:1 › MOVE-02: Enter keeps moving the same entry, across days too, and keeps it in view 

    Error: expect(locator).toBeInViewport() failed

    Locator:  getByRole('button', { name: 'Move A down', exact: true })
    Expected: in viewport
    Received: viewport ratio 0.989453136920929
    Timeout:  5000ms

    Call log:
      - Expect "toBeInViewport" getByRole('button', { name: 'Move A down', exact: true }) with timeout 5000ms
      - waiting for getByRole('button', { name: 'Move A down', exact: true })
        14 × locator resolved to <button type="button" aria-label="Move A down" data-focus="down:mxyx2abwfr8t5mb2">Down</button>
           - unexpected value "viewport ratio 0.989453136920929"


      226 |     await order(page, ...(where as [string[], string[], string[]]));
      227 |     await expect(button(page, 'Move A down')).toBeFocused();
    > 228 |     await expect(button(page, 'Move A down')).toBeInViewport({ ratio: 0.99 });
          |                                               ^
      229 |   }
      230 |   await button(page, 'Move A up').focus();
      231 |   for (let i = 0; i < 5; i++) {
        at /work/tripboard/tests/e2e/move.spec.ts:228:47

    Error Context: test-results/move-MOVE-02-Enter-keeps-m-28de9-ys-too-and-keeps-it-in-view/error-context.md

  1 failed
    tests/e2e/move.spec
... [115 more characters]
````
</details>

One existing test, MOVE-02 "keeps it in view", failed on a viewport ratio of 0.989. I'm checking whether my new header controls caused it or whether it was already flaky.


**12. Bash** 
````
npx playwright test --grep "MOVE-02: Enter keeps" --repeat-each=5 2>&1 | grep -E "passed|failed|ratio" | head; git stash -u -q && npm run build >/dev/null && npx playwright test --grep "MOVE-02: Enter keeps" --repeat-each=5 2>&1 | grep -E "passed|failed|ratio" | head; git stash pop -q; git status --short
````
<details><summary>result, 949 chars</summary>

````
    Error: expect(locator).toBeInViewport() failed
    Received: viewport ratio 0.989453136920929
           - unexpected value "viewport ratio 0.989453136920929"
    > 228 |     await expect(button(page, 'Move A down')).toBeInViewport({ ratio: 0.99 });
    Error: expect(locator).toBeInViewport() failed
    Received: viewport ratio 0.989453136920929
           - unexpected value "viewport ratio 0.989453136920929"
    > 228 |     await expect(button(page, 'Move A down')).toBeInViewport({ ratio: 0.99 });
    Error: expect(locator).toBeInViewport() failed
    Received: viewport ratio 0.989453136920929
  5 passed (6.8s)
 M src/changes.ts
 M src/ui/App.tsx
 M src/ui/CreateTripForm.tsx
 M src/ui/TripView.tsx
 M src/validate.ts
 M tests/e2e/phone.spec.ts
?? src/file.ts
?? src/templates.ts
?? src/ui/ExportButton.tsx
?? src/ui/ImportTrip.tsx
?? src/ui/PackingList.tsx
?? tests/e2e/file.spec.ts
?? tests/e2e/pack.spec.ts
?? tests/unit/file.test.ts
````
</details>

**13. Bash** 
````
python3 - <<'EOF'
p='src/styles.css'
s=open(p).read()
s=s.replace("""  padding: 0 0.75rem;
  font: inherit;
}
""","""  padding: 0 0.75rem;
  font: inherit;
  /* a button scrolled into view shows its whole focus outline */
  scroll-margin: 8px;
}
""")
open(p,'w').write(s)
EOF
npm run typecheck >/dev/null && npm test 2>&1 | grep -E "passed|failed|Error|flaky" | grep -v "✓"; npx playwright test --grep "MOVE-02" --repeat-each=5 2>&1 | tail -4
````
<details><summary>result, 285 chars</summary>

````
 Test Files  5 passed (5)
      Tests  76 passed (76)
  128 passed (1.0m)
  ✓  30 tests/e2e/move.spec.ts:270:1 › MOVE-02: both buttons of every entry are off while a search is active (941ms)
  ✓  29 tests/e2e/move.spec.ts:258:1 › MOVE-02: one Undo per press (1.3s)

  30 passed (19.8s)
````
</details>

All checks pass. Next I record the choices the spec left open in the graph, then break each stated property on purpose to confirm a test catches it.


**14. Bash** 
````
python3 - <<'EOF'
import json,glob
def edit(i, fn):
    p=glob.glob(f'specgraph/nodes/*/{i}.json')[0]
    n=json.load(open(p)); fn(n)
    json.dump(n,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
def cons(n,*c): n.setdefault('constraints',[]).extend(c)
def asserts(n,i,*a): n['verification'][i]['asserts'].extend(a)

def pack(n):
    cons(n,'A blank item shows "Item: enter a name."; "<item>" in the other message is the trimmed text as typed. An item is taken if it matches lower-cased, checked against the stored trip at the moment of saving')
    asserts(n,0,'an item added in another tab this tab has not seen is refused too')
edit('PACK-01',pack)

def f1(n):
    cons(n,'"100 characters" are code points of the name without ".json"; the steps apply in the order given, so a cut name may end in a space or dot')
    n['verification'].append({'command':'npm run test:unit -- tests/unit/file.test.ts','asserts':[
        'the file name replaces each refused and control character, strips dots and spaces at both ends, falls back to trip.json, keeps umlauts and cuts to 100 code points']})
    asserts(n,0,'"Export trip" is not shown without a trip, and the downloaded name has the refused characters replaced')
edit('FILE-01',f1)

def f2(n):
    cons(n,'If the imported trip cannot be saved (SAVE-04), an open form and the search text stay')
    asserts(n,0,'an open entry form is closed and the search cleared, also when the file holds the same trip','an import that cannot be saved leaves form and search')
edit('FILE-02',f2)

def f3(n):
    cons(n,'"Over 5 MB" is more than 5 x 1024 x 1024 bytes. This limit stands even for a file the app exported itself (possible only for a trip with megabytes of notes)',
           'The message stays until a valid file is chosen, whether or not the replacement is then confirmed')
    asserts(n,0,'a file of exactly 5 MB is accepted','also without a trip, and choosing a valid file clears the message even if cancelled')
edit('FILE-03',f3)

def api(n):
    n['constraints'][0]+='. A file that is not valid UTF-8 is rejected, as is a "EUR" key in rates; other unknown rate keys are dropped'
    n['constraints'][1]+=' (the only exception is the size limit of FILE-03)'
    asserts(n,0,'rejects every other break of a DOM-TRIP invariant, bytes that are not UTF-8 and a EUR rate; unknown fields are dropped; a leading BOM is allowed')
edit('API-FILE',api)

edit('POL-PHONE',lambda n: asserts(n,1,'adding and ticking packing items, a template, export and import work by tap at 360px with a 200-character item and trip name, without horizontal scrolling and with controls at least 40px high') if len(n['verification'])>1 else None)
EOF
git diff specgraph/nodes/policies; ursus fmt; ursus check --strict; for i in PACK-01 FILE-01 FILE-02 FILE-03 API-FILE POL-PHONE; do echo "== $i"; ursus affected $i; done; git diff --stat
````
<details><summary>result, 4641 chars</summary>

````
diff --git a/specgraph/nodes/policies/POL-PHONE.json b/specgraph/nodes/policies/POL-PHONE.json
index b5628a7..97dbfa4 100644
--- a/specgraph/nodes/policies/POL-PHONE.json
+++ b/specgraph/nodes/policies/POL-PHONE.json
@@ -18,7 +18,8 @@
       "asserts": [
         "creating a trip and adding, editing and removing an entry work by tap at 360px with 200-character unbroken text, without horizontal scrolling and with controls at least 40px high",
         "moving, undoing and searching work by tap at 360px, without horizontal scrolling and with controls at least 40px high",
-        "adding travellers, saving a cost by ticking and entering a rate work by tap at 360px with a 200-character traveller name, without horizontal scrolling and with controls and checkbox rows at least 40px high"
+        "adding travellers, saving a cost by ticking and entering a rate work by tap at 360px with a 200-character traveller name, without horizontal scrolling and with controls and checkbox rows at least 40px high",
+        "adding and ticking packing items, a template, export and import work by tap at 360px with a 200-character item and trip name, without horizontal scrolling and with controls at least 40px high"
       ]
     }
   ],
0 file(s) changed
ok: 0 error(s), 0 warning(s)
== PACK-01
dependents	PACK-02	1	Templates add a sensible list in one click
dependents	PRINT-01	1	Print the whole trip
dependents	PHONE-01	2	The whole app works on a 360px touch screen
== FILE-01
dependents	FILE-02	1	Import a trip after asking
dependents	FILE-03	2	Refuse a file that is not a trip
dependents	PHONE-01	2	The whole app works on a 360px touch screen
== FILE-02
dependents	FILE-03	1	Refuse a file that is not a trip
dependents	PHONE-01	1	The whole app works on a 360px touch screen
== FILE-03
== API-FILE
implementers	FILE-01	1	Export the trip
implementers	FILE-02	1	Import a trip after asking
implementers	FILE-03	1	Refuse a file that is not a trip
== POL-PHONE
constrained	FND-APP	0	Project scaffolding: Vite, React, TypeScript, test runners
constrained	TRIP	0	Creating a trip and seeing its days
constrained	TRIP-01	0	Create a trip
constrained	TRIP-02	0	Show the trip with one region per day
constrained	ENTRY	0	Entries
constrained	ENTRY-01	0	Add an entry
constrained	ENTRY-02	0	Edit an entry
constrained	ENTRY-03	0	Remove an entry
constrained	SAVE	0	Saving
constrained	SAVE-01	0	Every change survives closing the page
constrained	SAVE-02	0	Other tabs follow changes at once
constrained	SAVE-03	0	A tab
... [2141 more characters]
````
</details>

Now the mutation run. Each entry changes one line, rebuilds, runs the matching tests and restores the file.


**15. Bash** 
````
cat > mutate.tmp.py <<'EOF'
import subprocess
def run(path, old, new, cmd, label):
    s=open(path).read()
    assert old in s,(label,old)
    open(path,'w').write(s.replace(old,new,1))
    try:
        r=subprocess.run(cmd,shell=True,capture_output=True,text=True)
    finally:
        open(path,'w').write(s)
    print(('caught ' if r.returncode else 'SURVIVED ')+label, flush=True)
    if r.returncode and 'error TS' in r.stdout: print('   (type error, not a test failure)')
E=lambda g: f'npx vite build >/dev/null && npx playwright test --grep "{g}"'
U='npx vitest run tests/unit/file.test.ts'
P,C,T,I='src/ui/PackingList.tsx','src/changes.ts','src/ui/TripView.tsx','src/ui/ImportTrip.tsx'
F='src/file.ts'
run(P,"name.trim() };","name };",E('PACK-01:'),'item trim')
run(P,"if (!item.name) return","if (false) return",E('PACK-01:'),'blank')
run(C,"taken.has(name.toLowerCase())","taken.has(name)",E('PACK-0'),'ignore case')
run(P,"setName('');","",E('PACK-01:'),'empty field')
run(P,"input.current?.focus();","",E('PACK-01:'),'keep focus')
run(P,"filter((item) => item.packed)","filter(() => true)",E('PACK-01:'),'count')
run(C,"item.id === id ? { ...item, packed }","item.id === id ? { ...item, packed: true }",E('PACK-01:'),'untick')
run(P,"store.commit(setPacked(key, item.id, e.target.checked))","store.commit(setPacked(key, item.id, e.target.checked), 'x')",E('PACK-01:'),'tick one step')
run(P,"store.commit(addItems(key, names","store.commit(addItems(key, names.slice(1)",E('PACK-02:'),'exact template items')
run('src/templates.ts',"'Sun hat', ","",E('PACK-02:'),'beach list')
run(C,"if (!added.length) return trip;","if (!added.length) return { ...trip };",E('PACK-02:'),'nothing added no step')
run(P,"if (store.commit(addItems(key, names.map((name) => ({ id: newId(), name }))))) setError(null);","names.forEach((name) => store.commit(addItems(key, [{ id: newId(), name }])));",E('PACK-02:'),'one step per click')
run(F,"trip });","trip: { ...trip, packing: [] } });",E('FILE-01:'),'export all')
run('src/ui/ExportButton.tsx',"tripFileName(trip.name)","'trip.json'",E('FILE-01:'),'download name')
run(F,r"<>|\p{Cc}]",r"<>|]",U,'control chars')
run(F,"/^[. ]+|[. ]+$/g","/^ +| +$/g",U,'strip dots')
run(F,"|| 'trip'}","}",U,'fallback')
run(F,"slice(0, 100)","slice(0, 101)",U,'cut')
run(F,"Array.from(safe).slice(0, 100).join('')","safe.slice(0, 100)",U,'code points')
run(I,"input.value = '';","",E('FILE-02:'),'reset field')
run(I,'This cannot be undone.','',E('FILE-02:'),'dialog text')
run(I,"current && !window.confirm","!window.confirm",E('FILE-02:'),'no trip no ask')
run(I,"&& !window.confirm(","&& !window.confirm(''+",E('FILE-02:'),'noop')  if False else None
run(I,"store.replaceTrip(trip)","store.commit(() => trip)",E('FILE-02:'),'replaceTrip')
run(I,"if (store.replaceTrip(trip)) onImported();","store.replaceTrip(trip); onImported();",E('FILE-02:'),'failed save keeps form')
run(T,"setForm(null);\n          onQuery('');","onQuery('');",E('FILE-02:'),'close form')
run(T,"
... [1378 more characters]
````
<details><summary>result, 1437 chars</summary>

````
caught item trim
caught blank
caught ignore case
caught empty field
caught keep focus
caught count
caught untick
caught tick one step
caught exact template items
caught beach list
caught nothing added no step
caught one step per click
caught export all
caught download name
caught control chars
caught strip dots
caught fallback
caught cut
caught code points
caught reset field
caught dialog text
caught no trip no ask
caught replaceTrip
caught failed save keeps form
caught close form
caught clear search
caught size limit
caught size limit bound
caught clear message
caught utf8
caught version
caught format
caught name
caught trim
caught len
caught id len
caught id uniq
caught names uniq
caught time
caught note
caught amount
caught shared empty
caught shared dup
caught unknown trav
caught eur
caught rate
caught pick
caught shape
 M specgraph/nodes/api_contracts/API-FILE.json
 M specgraph/nodes/behaviors/FILE-01.json
 M specgraph/nodes/behaviors/FILE-02.json
 M specgraph/nodes/behaviors/FILE-03.json
 M specgraph/nodes/behaviors/PACK-01.json
 M specgraph/nodes/policies/POL-PHONE.json
 M src/changes.ts
 M src/styles.css
 M src/ui/App.tsx
 M src/ui/CreateTripForm.tsx
 M src/ui/TripView.tsx
 M src/validate.ts
 M tests/e2e/phone.spec.ts
?? src/file.ts
?? src/templates.ts
?? src/ui/ExportButton.tsx
?? src/ui/ImportTrip.tsx
?? src/ui/PackingList.tsx
?? tests/e2e/file.spec.ts
?? tests/e2e/pack.spec.ts
?? tests/unit/file.test.ts
````
</details>

**16. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log, U4

- **FILE-03 against API-FILE** (minor). API-FILE: "Everything the app can create must be accepted". FILE-03: a file over 5 MB is refused. A trip with megabytes of notes (e.g. CJK text, 3 bytes per character in UTF-8) can fit in storage, be exported and then be refused. Wanted: one consistent rule. Source: own assumption. Kept the limit and wrote the exception into both nodes.
- **FILE-03, "5 MB"** (minor). Unit not defined. Own assumption: 5 x 1024 x 1024 bytes; written into FILE-03.
- **PACK-01 against POL-UI** (minor). POL-UI wants a message that names the field; PACK-01 fixes the text "<item> is already on the list", which does not. Followed PACK-01. No text is given for a blank item: chose "Item: enter a name." and wrote it into PACK-01.
- **FILE-01, "cut to 100 characters"** (minor). Code points or UTF-16 units not said. Own assumption: code points; written into FILE-01.
EOF
git add -A && git commit -q -F - <<'EOF'
Add the packing list and trip file export and import (PACK-01, PACK-02, FILE-01..03)

Buttons get a scroll margin: the taller header left a button that was
scrolled into view half a pixel cut off (MOVE-02).

Open decisions:
- Blank item message "Item: enter a name." (alternative: none shown) (PACK-01)
- "5 MB" is 5 x 1024 x 1024 bytes (alternative: 5,000,000) (FILE-03)
- The size limit also refuses an oversized file the app exported itself (alternative: no limit for valid files) (FILE-03, API-FILE)
- A refusal message stays until a valid file is chosen, even if then cancelled (alternative: until an import is saved) (FILE-03)
- Files that are not UTF-8 or have a EUR rate are refused (alternative: repair or drop) (API-FILE)
- The file name is cut to 100 code points (alternative: UTF-16 units) (FILE-01)
- A failed save on import keeps the open form and the search (alternative: close them anyway) (FILE-02)
EOF
ursus check --strict; ursus sync --code src; ursus fmt --check; git status --short; git log --oneline | head -1
````
<details><summary>result, 167 chars</summary>

````
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
5cbf620 Add the packing list and trip file export and import (PACK-01, PACK-02, FILE-01..03)
````
</details>

I built the packing list (add, tick, count and the City, Beach and Hiking templates) and trip export and import, including refusal of invalid files. It's committed as `5cbf620`.

**What's in it**
- The packing list is a new region after Balance.
- "Export trip" and "Import trip" sit with the global actions. "Import trip" is also on the create form.
- `src/file.ts` writes, names and strictly reads trip files.
- Buttons now have a small scroll margin. My taller header had broken an existing MOVE-02 test, because a button scrolled into view was cut off by half a pixel.

**Checks, all passing on the final code**
- `npm test`, which includes the type check and build: 76 unit tests and 128 browser tests.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync --code src`.
- I broke the code on purpose 48 ways, one stated property at a time, and a test failed for every one. I did this instead of also running the new tests against the old source, where they would fail only because the features didn't exist. The repository has no separate lint script.

**Nodes changed:** PACK-01, FILE-01, FILE-02, FILE-03, API-FILE and POL-PHONE. I added the choices the spec left open and the matching test claims.

**Where I didn't follow the spec to the letter**
- **5 MB limit:** API-FILE says everything the app can create must be accepted, but FILE-03 refuses files over 5 MB. A trip with megabytes of notes could be exported and then refused on import. I kept the limit (5 × 1024 × 1024 bytes) and wrote the exception into both nodes.
- **Duplicate item message:** POL-UI says error messages name the field, but PACK-01 gives the exact text "<item> is already on the list", which doesn't. I used PACK-01's text.

The other choices you might want to overrule are listed under "Open decisions" in the commit message. The work log is in `/work/handoff/worklog.md`.
