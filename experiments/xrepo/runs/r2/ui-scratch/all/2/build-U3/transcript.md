# 2 / build-U3


**1. Bash** 
````
cd /work/tripboard; git log --oneline; git status; cat .claude/skills/ursus-implement/SKILL.md; ls . src src/* tests tests/* specgraph /work/handoff; cat package.json CLAUDE.md /work/handoff/worklog.md 2>/dev/null
````
<details><summary>result (error), 4996 chars</summary>

````
Exit code 1
e9eea75 Add moving entries (buttons and mouse drag) and Undo
920a407 Add scaffolding, trip creation, entries, saving and two-tab safety
43c0827 Add the Tripboard spec graph
3055e52 Initial commit
On branch main
nothing to commit, working tree clean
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
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore.

    A weak verification is replaced in the same change, never extended. A test you add for a st
... [2496 more characters]
````
</details>

**2. Bash** 
````
cd /work/tripboard; cat src/model/*.ts src/store/*.ts
````
<details><summary>result, 18081 chars</summary>

````
/**
 * Pure changes to a trip. Each addresses days by index and entries by id, and returns the very
 * same object when there is nothing to change (the store relies on that).
 */
import { isDate } from './dates';
import { MAX_DAYS, newId } from './trip';
import type { Entry, Trip } from './trip';

export type Command = (trip: Trip | null) => Trip | null;

/** What the entry form holds. */
export interface EntryFields {
  what: string;
  time: string;
  note: string;
}

export interface NewTripInput {
  name: string;
  firstDay: string;
  dayCount: string;
}

/** Why the input of the create form is refused, or null if it is fine. */
export function tripInputError({ name, firstDay, dayCount }: NewTripInput): string | null {
  if (!name.trim()) return 'Please enter a trip name';
  if (!isDate(firstDay)) return 'Please enter the first day';
  const count = dayCount.trim();
  if (!/^\d+$/.test(count) || Number(count) < 1 || Number(count) > MAX_DAYS) {
    return `Number of days must be a whole number from 1 to ${MAX_DAYS}`;
  }
  return null;
}

/** Creates the trip from accepted input, unless there already is one. */
export function createTrip(input: NewTripInput): Command {
  return (trip) =>
    trip ?? {
      id: newId(),
      name: input.name.trim(),
      firstDay: input.firstDay,
      days: Array.from({ length: Number(input.dayCount) }, () => []),
      travellers: [],
      rates: {},
      packing: [],
    };
}

const trimmed = (fields: EntryFields): EntryFields => ({ ...fields, what: fields.what.trim() });

function withNewEntry(trip: Trip, day: number, fields: EntryFields): Trip {
  if (!trip.days[day]) return trip;
  const { what, time, note } = trimmed(fields);
  const entry: Entry = { id: newId(), what, time, note, cost: null };
  return { ...trip, days: trip.days.map((list, i) => (i === day ? [...list, entry] : list)) };
}

export function addEntry(tripId: string, day: number, fields: EntryFields): Command {
  return (trip) => (trip?.id === tripId ? withNewEntry(trip, day, fields) : trip);
}

/**
 * Saves an edit (DEC-FORMS): only the fields that differ between `initial` (what the form was
 * opened with) and `fields` are applied to the entry as it is now. If the entry is gone, the
 * form's contents are added at the end of `day`.
 */
export function saveEntry(
  tripId: string,
  day: number,
  entryId: string,
  initial: EntryFields,
  fields: EntryFields,
): Command {
  return (trip) => {
    if (trip?.id !== tripId) return trip;
    const 
... [15581 more characters]
````
</details>

**3. Bash** 
````
cd /work/tripboard; cat src/ui/*.ts* src/ui/styles.css src/main.tsx
````
<details><summary>result, 18597 chars</summary>

````
import { useSyncExternalStore } from 'react';
import type { Store } from '../store/store';
import { CreateTripForm } from './CreateTripForm';
import { TripView } from './TripView';

const PROBLEMS = {
  unreadable: 'The saved trip could not be read',
  unsaved: 'This change could not be saved',
};

export function App({ store }: { store: Store }) {
  const { doc, problem } = useSyncExternalStore(store.subscribe, store.getState);
  return (
    <main>
      {problem && <p role="alert">{PROBLEMS[problem]}</p>}
      {doc.trip ? (
        // Keyed by trip, so that open forms close when the trip is replaced.
        <TripView
          key={doc.trip.id}
          trip={doc.trip}
          canUndo={doc.history.length > 0}
          store={store}
        />
      ) : (
        <CreateTripForm store={store} />
      )}
    </main>
  );
}
import { useState } from 'react';
import type { FormEvent } from 'react';
import { createTrip, tripInputError } from '../model/commands';
import type { Store } from '../store/store';

export function CreateTripForm({ store }: { store: Store }) {
  const [error, setError] = useState<string | null>(null);

  // The fields are uncontrolled, so that refused input stays exactly as typed.
  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const data = new FormData(event.currentTarget);
    const input = {
      name: String(data.get('name')),
      firstDay: String(data.get('firstDay')),
      dayCount: String(data.get('dayCount')),
    };
    const problem = tripInputError(input);
    setError(problem);
    if (!problem) store.apply(createTrip(input));
  }

  return (
    <form noValidate onSubmit={submit}>
      {error && <p role="alert">{error}</p>}
      <label>
        Trip name
        <input name="name" type="text" autoComplete="off" />
      </label>
      <label>
        First day
        <input name="firstDay" type="date" />
      </label>
      <label>
        Number of days
        <input name="dayCount" type="number" min="1" max="60" step="1" />
      </label>
      <button type="submit">Create trip</button>
    </form>
  );
}
import { useRef, useState } from 'react';
import type { FocusEvent, FormEvent, KeyboardEvent, RefObject } from 'react';
import type { EntryFields } from '../model/commands';

interface Props {
  formRef: RefObject<HTMLFormElement | null>;
  fields: EntryFields;
  onChange(fields: EntryFields): void;
  onSave(): void;
  onCancel(): void;
  onFocus(event: FocusEvent)
... [16097 more characters]
````
</details>

**4. Bash** 
````
cd /work/tripboard; cat tests/e2e/helpers.ts tests/e2e/rules.spec.ts tests/e2e/undo.spec.ts playwright.config.ts; cat tests/unit/architecture.test.ts; head -60 tests/unit/store.test.ts
````
<details><summary>result, 18081 chars</summary>

````
import { expect } from '@playwright/test';
import type { Page } from '@playwright/test';

export async function createTrip(page: Page, name = 'Rome', firstDay = '2026-05-04', days = '3') {
  await page.goto('./');
  await page.getByLabel('Trip name').fill(name);
  await page.getByLabel('First day').fill(firstDay);
  await page.getByLabel('Number of days').fill(days);
  await page.getByRole('button', { name: 'Create trip', exact: true }).click();
  await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
}

export const day = (page: Page, n: number) => page.getByRole('region', { name: `Day ${n}`, exact: true });

export const button = (page: Page, name: string) => page.getByRole('button', { name, exact: true });

export async function addEntry(page: Page, n: number, what: string, time = '', note = '') {
  await day(page, n).getByRole('button', { name: 'Add entry', exact: true }).click();
  await page.getByLabel('What').fill(what);
  await page.getByLabel('Time').fill(time);
  await page.getByLabel('Note').fill(note);
  await button(page, 'Save').click();
}

export const stored = (page: Page) =>
  page.evaluate(() => JSON.parse(localStorage.getItem('tripboard') ?? 'null'));

/** Changes the stored document behind the app's back: the writing tab gets no storage event. */
export const changeStored = (page: Page, change: string) =>
  page.evaluate((body) => {
    const doc = JSON.parse(localStorage.getItem('tripboard')!);
    new Function('doc', body)(doc);
    localStorage.setItem('tripboard', JSON.stringify(doc));
  }, change);
import { expect, test } from '@playwright/test';
import type { Locator, Page } from '@playwright/test';
import { addEntry, button, createTrip, day } from './helpers';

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
  for (const url of requests.filter((u) => !u.starts
... [15581 more characters]
````
</details>

**5. Bash** 
````
cd /work/tripboard; cat specgraph/graph.json; ls specgraph/nodes; ursus --help; ls /opt/ursus/docs; cat .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 10601 chars</summary>

````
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
    },
    {
      "id": "DOM-TRIP",
      "path": "nodes/domains/DOM-TRIP.json"
    },
    {
      "id": "DOM-MONEY",
      "path": "nodes/domains/DOM-MONEY.json"
    },
    {
      "id": "TRIP",
      "path": "nodes/features/TRIP.json"
    },
    {
      "id": "TRIP-01",
      "path": "nodes/behaviors/TRIP-01.json"
    },
    {
      "id": "TRIP-02",
      "path": "nodes/behaviors/TRIP-02.json"
    },
    {
      "id": "SYNC-01",
      "path": "nodes/behaviors/SYNC-01.json"
    },
    {
      "id": "ENTRY",
      "path": "nodes/features/ENTRY.json"
    },
    {
      "id": "DEC-FORMS",
      "path": "nodes/decisions/DEC-FORMS.json"
    },
    {
      "id": "ENTRY-01",
      "path": "nodes/behaviors/ENTRY-01.json"
    },
    {
      "id": "ENTRY-02",
      "path": "nodes/behaviors/ENTRY-02.json"
    },
    {
      "id": "ENTRY-03",
      "path": "nodes/behaviors/ENTRY-03.json"
    },
    {
      "id": "MOVE",
      "path": "nodes/features/MOVE.json"
    },
    {
      "id": "MOVE-01",
      "path": "nodes/behaviors/MOVE-01.json"
    },
    {
      "id": "MOVE-02",
      "path": "nodes/behaviors/MOVE-02.json"
    },
    {
      "id": "UNDO",
      "path": "nodes/features/UNDO.json"
    },
    {
      "id": "DEC-UNDO",
      "path": "nodes/decisions/DEC-UNDO.json"
    },
    {
      "id": "UNDO-01",
      "path": "nodes/behaviors/UNDO-01.json"
    },
    {
      "id": "UNDO-02",
      "path": "nodes/behaviors/UNDO-02.json"
    },
    {
      "id": "COST",
      "path": "nodes/features/COST.json"
    },
    {
      "id": "COST-01",
      "path": "nodes/behaviors/COST-01.json"
    },
    {
      "id": "COST-02",
      "path": "nodes/behaviors/COST-02.json"
    },
    {
      "id": "COST-03",
      "path": "nodes/behaviors/COST-03.json"
    },
    {
      "id": "COST-04",

... [8101 more characters]
````
</details>

**6. Bash** 
````
cd /work/tripboard/specgraph/nodes; cat behaviors/{ENTRY-01,ENTRY-02,MOVE-01,PACK-01,FILE-02,SEARCH-01}.json behaviors/UNDO-0*.json; cat /opt/ursus/docs/constraints.md /opt/ursus/docs/workflow.md; cat ../../scripts/*
````
<details><summary>result, 23866 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ENTRY-01",
  "type": "behavior",
  "title": "Add an entry",
  "expectation": "Each day has a button \"Add entry\" that opens a form with \"What\", \"Time\" (optional) and \"Note\" (optional, multi-line) and a \"Save\" button; saving appends the entry to the end of that day's list.",
  "verification": [
    {
      "command": "npx playwright test -g \"ENTRY-01:\"",
      "asserts": [
        "the entry is the last list item of that day only, showing what, time and note",
        "two entries keep the order in which they were added even if their times say otherwise",
        "a blank What is refused with `Please enter what`",
        "an entry without time and note works",
        "entries survive a reload",
        "a half-filled time is refused with `Please enter a complete time`",
        "when the change cannot be written, the form stays open with what was typed"
      ]
    }
  ],
  "constraints": [
    "Each day's entries are a list (<ul>/<li>); \"Time\" is a time input.",
    "A half-filled Time field is refused with `Please enter a complete time`, instead of saving the entry without a time."
  ],
  "links": {
    "depends_on": [
      "TRIP-02"
    ],
    "implements": [
      "DOM-TRIP"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ENTRY-02",
  "type": "behavior",
  "title": "Edit an entry",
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
  ],
  "links": {
    "depends_on": [
      "ENTRY-01"
    ],
    "implements": [
      "DOM-TRIP"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MOVE-01",
  "type": "behavior",
  "title": "Move an entry with the up and down buttons",
  "expectation": "Each entry has buttons \"Move <what> up\" and \"Move <what> down\" that move it one place; at the top of a day, up moves it to the end of the previous day, and at the bottom, down moves it to the start of the next day.",
  "verification": [

... [21366 more characters]
````
</details>

Design is settled. Writing the model and store changes first.


**7. Bash** 
````
cd /work/tripboard
cat > src/model/cost.ts <<'EOF'
/** The cost of an entry: as typed into the entry form, and as stored (DOM-TRIP). */
import type { Cost, Currency, Traveller, Trip } from './trip';

/** What the cost controls of the entry form hold. They count as one field (DEC-FORMS). */
export interface CostForm {
  text: string;
  currency: Currency;
  /** null while the person has not chosen: then the first traveller paid. */
  paidBy: string | null;
  /** The boxes that are not as `tickByDefault` says, by traveller id. */
  ticks: Record<string, boolean>;
  /** True for an entry without a cost, so that also a traveller who appears later is ticked. */
  tickByDefault: boolean;
}

export function costFormOf(cost: Cost | null): CostForm {
  if (!cost) return { text: '', currency: 'EUR', paidBy: null, ticks: {}, tickByDefault: true };
  return {
    text: amountText(cost.amountMinor, cost.currency),
    currency: cost.currency,
    paidBy: cost.paidBy,
    ticks: Object.fromEntries(cost.sharedBy.map((id) => [id, true])),
    tickByDefault: false,
  };
}

export const isTicked = (form: CostForm, travellerId: string) =>
  form.ticks[travellerId] ?? form.tickByDefault;

export const payerOf = (form: CostForm, travellers: Traveller[]) =>
  form.paidBy ?? travellers[0]?.id ?? '';

/** "12.50", or "1200" for yen, which have no smaller unit. */
export function amountText(amountMinor: number, currency: Currency): string {
  if (currency === 'JPY') return String(amountMinor);
  return `${Math.floor(amountMinor / 100)}.${String(amountMinor % 100).padStart(2, '0')}`;
}

/** The amount in the currency's smallest unit, or null if the text is not a cost. */
export function parseAmount(text: string, currency: Currency): number | null {
  const match = /^(\d{1,9})(?:[.,](\d{1,2}))?$/.exec(text.trim());
  if (!match) return null;
  const [, whole, fraction] = match;
  if (currency === 'JPY' && fraction !== undefined) return null;
  const amount =
    currency === 'JPY' ? Number(whole) : Number(whole) * 100 + Number((fraction ?? '').padEnd(2, '0'));
  return amount > 0 ? amount : null;
}

export type CostReading = { cost: Cost | null } | { error: string };

/** The cost the form asks for with these travellers, or why it is refused. */
export function readCost(form: CostForm, travellers: Traveller[]): CostReading {
  if (!form.text.trim()) return { cost: null };
  const amountMinor = parseAmount(form.text, form.currency);
  if (amountMinor === null) return { error: 'Enter a cost such as 12.50' };
  if (travellers.length === 0) return { error: 'Add a traveller first' };
  const paidBy = payerOf(form, travellers);
  if (!travellers.some((t) => t.id === paidBy)) return { error: 'Choose who paid' };
  const sharedBy = travellers.filter((t) => isTicked(form, t.id)).map((t) => t.id);
  if (sharedBy.length === 0) return { error: 'Tick at least one person' };
  return { cost: { amountMinor, currency: form.currency, paidBy, sharedBy } };
}

/** Whether the person changed 
... [29815 more characters]
````
<details><summary>result, 1020 chars</summary>

````
> tripboard@0.1.0 build
> tsc --noEmit && vite build

vite v8.4.5 building client environment for production...
transforming...
✓ 33 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.43 kB │ gzip:  0.27 kB
dist/assets/index-DEGTYVK8.css    1.19 kB │ gzip:  0.60 kB
dist/assets/index-ROoLled8.js   238.14 kB │ gzip: 75.03 kB

✓ built in 109ms

- 9999999999899999900n
+ 9999999999899900000n

 ❯ tests/unit/balance.test.ts:51:78
     49|   it('converts exactly where floating point cannot', () => {
     50|     // 99999999999 * 999999.99999999 has far more digits than a double…
     51|     expect(toCents(cost(99_999_999_999, 'JPY'), { JPY: '999999.9999999…
       |                                                                              ^
     52|   });
     53|

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯


 Test Files  1 failed | 3 passed (4)
      Tests  1 failed | 73 passed (74)
   Start at  18:00:42
   Duration  384ms (transform 51%, tests 27%, import 20%, worker 2%)
````
</details>

The one failure is an arithmetic slip in my test's expected value: 9999999999900 × 999999.99999999 is …899900000, which is what the code returns. I'll fix the test, then write the browser tests.


**8. Bash** 
````
cd /work/tripboard
sed -i 's/9999999999899999900n/9999999999899900000n/' tests/unit/balance.test.ts
cat > tests/e2e/cost.spec.ts <<'EOF'
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';
import { addEntry, addTraveller, button, changeStored, createTrip, day, stored } from './helpers';

test.beforeEach(async ({ page }) => createTrip(page));

const travellers = (page: Page) => page.getByRole('region', { name: 'Travellers', exact: true });
const names = (page: Page) => travellers(page).getByRole('listitem');
const nameField = (page: Page) => page.getByLabel('Traveller name');
const rates = (page: Page) => page.getByRole('region', { name: 'Exchange rates', exact: true });
const rateField = (page: Page, code: string) => page.getByLabel(`${code} in EUR`, { exact: true });
const balance = (page: Page) => page.getByRole('region', { name: 'Balance', exact: true });
const lines = (page: Page) => balance(page).getByRole('listitem');

const costField = (page: Page) => page.getByLabel('Cost', { exact: true });
const currency = (page: Page) => page.getByLabel('Currency', { exact: true });
const paidBy = (page: Page) => page.getByLabel('Paid by', { exact: true });
const share = (page: Page, name: string) =>
  page.getByRole('group', { name: 'Shared by' }).getByRole('checkbox', { name, exact: true });
const costs = (page: Page) => page.locator('.cost');
const alert = (page: Page) => page.getByRole('alert');

async function openAdd(page: Page, what = 'Dinner') {
  await day(page, 1).getByRole('button', { name: 'Add entry' }).click();
  await page.getByLabel('What').fill(what);
}

async function addCost(page: Page, what: string, amount: string, code = 'EUR') {
  await openAdd(page, what);
  await costField(page).fill(amount);
  await currency(page).selectOption(code);
  await button(page, 'Save').click();
  await expect(button(page, `Edit ${what}`)).toBeVisible();
}

async function add(page: Page, ...people: string[]) {
  for (const name of people) await addTraveller(page, name);
}

const storedCost = async (page: Page) => (await stored(page)).trip.days[0][0].cost;

test('COST-01: travellers are listed in the order added and survive reload', async ({ page }) => {
  await nameField(page).fill('  Zed ');
  await button(page, 'Add traveller').click();
  await expect(nameField(page)).toHaveValue('');
  await nameField(page).fill('Ann');
  await nameField(page).press('Enter');
  await expect(nameField(page)).toHaveValue('');
  await expect(names(page)).toHaveText(['Zed', 'Ann']);
  await page.reload();
  await expect(names(page)).toHaveText(['Zed', 'Ann']);
});

test('COST-01: a blank name and a name already there are refused', async ({ page }) => {
  await add(page, 'Ann');
  const before = await stored(page);
  await nameField(page).fill('   ');
  await nameField(page).press('Enter');
  await expect(travellers(page).getByRole('alert')).toHaveText('Please enter a traveller name');
  await nameField(page).fill(' ann ');
  aw
... [18234 more characters]
````
<details><summary>result, 3319 chars</summary>

````
    Locator:  getByRole('region')
    Expected: 60
    Received: 63
    Timeout:  5000ms

    Call log:
      - Expect "toHaveCount" getByRole('region') with timeout 5000ms
      - waiting for getByRole('region')
        14 × locator resolved to 63 elements
           - unexpected value "63"


      49 |   test(`TRIP-01: ${days} days are accepted`, async ({ page }) => {
      50 |     await createTrip(page, 'Rome', '2026-05-04', String(days));
    > 51 |     await expect(page.getByRole('region')).toHaveCount(days);
         |                                            ^
      52 |   });
      53 | }
      54 |
        at /work/tripboard/tests/e2e/trip.spec.ts:51:44

    Error Context: test-results/trip-TRIP-01-60-days-are-accepted/error-context.md

  8) tests/e2e/trip.spec.ts:72:1 › TRIP-02: one region per day with its date ───────────────────────

    Error: expect(locator).toHaveCount(expected) failed

    Locator:  getByRole('region')
    Expected: 3
    Received: 6
    Timeout:  5000ms

    Call log:
      - Expect "toHaveCount" getByRole('region') with timeout 5000ms
      - waiting for getByRole('region')
        14 × locator resolved to 6 elements
           - unexpected value "6"


      72 | test('TRIP-02: one region per day with its date', async ({ page }) => {
      73 |   await createTrip(page, 'New year', '2026-12-31', '3');
    > 74 |   await expect(page.getByRole('region')).toHaveCount(3);
         |                                          ^
      75 |   const dates = [
      76 |     ['2026-12-31', 'Thu 31 Dec 2026'],
      77 |     ['2027-01-01', 'Fri 1 Jan 2027'],
        at /work/tripboard/tests/e2e/trip.spec.ts:74:42

    Error Context: test-results/trip-TRIP-02-one-region-per-day-with-its-date/error-context.md

  8 failed
    tests/e2e/entry.spec.ts:6:1 › ENTRY-01: a saved entry is the last item of its day only ─────────
    tests/e2e/entry.spec.ts:99:1 › ENTRY-02: Cancel and Escape change nothing and return the focus ─
    tests/e2e/entry.spec.ts:174:1 › ENTRY-02: only one form is open at a time ──────────────────────
    tests/e2e/entry.spec.ts:192:1 › ENTRY-02: a form closes when the trip is replaced or gone ──────
    tests/e2e/trip.spec.ts:4:1 › TRIP-01: the first visit shows only the form, and submitting it creates the trip 
    tests/e2e/trip.spec.ts:49:3 › TRIP-01: 1 days are accepted ─────────────────────────────────────
    tests/e2e/trip.spec.ts:49:3 › TRIP-01: 60 days are accepted ────────────────────────────────────
    t
... [819 more characters]
````
</details>

The new regions and controls break some existing tests that counted every region. Looking at all the failures before changing any of them.


**9. Bash** 
````
cd /work/tripboard; npx playwright test tests/e2e/entry.spec.ts tests/e2e/trip.spec.ts 2>&1 | grep -v '^ *✓' | grep -B3 -A22 '^  [0-9]) ' | head -90; sed -n 1,30p tests/e2e/entry.spec.ts; sed -n 95,215p tests/e2e/entry.spec.ts; sed -n 1,48p tests/e2e/trip.spec.ts
````
<details><summary>result, 12120 chars</summary>

````
  ✘  25 tests/e2e/entry.spec.ts:192:1 › ENTRY-02: a form closes when the trip is replaced or gone (5.3s)


  1) tests/e2e/entry.spec.ts:6:1 › ENTRY-01: a saved entry is the last item of its day only ────────

    Error: expect(locator).toHaveCount(expected) failed

    Locator:  locator('form')
    Expected: 0
    Received: 1
    Timeout:  5000ms

    Call log:
      - Expect "toHaveCount" locator('form') with timeout 5000ms
      - waiting for locator('form')
        14 × locator resolved to 1 element
           - unexpected value "1"


      16 |   await expect(day(page, 1).getByRole('listitem')).toHaveCount(0);
      17 |   await expect(day(page, 3).getByRole('listitem')).toHaveCount(0);
    > 18 |   await expect(page.locator('form')).toHaveCount(0);
         |                                      ^
      19 |   await expect(day(page, 2).getByRole('button', { name: 'Add entry' })).toBeFocused();
      20 | });
      21 |
--

    Error Context: test-results/entry-ENTRY-01-a-saved-ent-e7c27-e-last-item-of-its-day-only/error-context.md

  2) tests/e2e/entry.spec.ts:99:1 › ENTRY-02: Cancel and Escape change nothing and return the focus 

    Error: expect(locator).toHaveCount(expected) failed

    Locator:  locator('form')
    Expected: 0
    Received: 1
    Timeout:  5000ms

    Call log:
      - Expect "toHaveCount" locator('form') with timeout 5000ms
      - waiting for locator('form')
        14 × locator resolved to 1 element
           - unexpected value "1"


      105 |     await page.getByLabel('What').fill('changed');
      106 |     await leave();
    > 107 |     await expect(page.locator('form')).toHaveCount(0);
          |                                        ^
      108 |     await expect(button(page, 'Edit A')).toBeFocused();
      109 |   }
      110 |   const add = day(page, 2).getByRole('button', { name: 'Add entry' });
--

    Error Context: test-results/entry-ENTRY-02-Cancel-and--0dc84-othing-and-return-the-focus/error-context.md

  3) tests/e2e/entry.spec.ts:174:1 › ENTRY-02: only one form is open at a time ─────────────────────

    Error: expect(locator).toHaveCount(expected) failed

    Locator:  locator('form')
    Expected: 1
    Received: 2
    Timeout:  5000ms

    Call log:
      - Expect "toHaveCount" locator('form') with timeout 5000ms
      - waiting for locator('form')
        14 × locator resolved to 2 elements
           - unexpected value "2"


      182 |
      183 |   await button(page, 'Edit A').click();
    > 184 | 
... [9620 more characters]
````
</details>

**10. Bash** 
````
cd /work/tripboard
python3 - <<'EOF'
f='tests/e2e/helpers.ts'
s=open(f).read()
s=s.replace("""export async function addEntry(""","""/** The open entry form; the trip view has other forms too. */
export const entryForm = (page: Page) => page.locator('form').filter({ has: page.getByLabel('What') });

export const dayRegions = (page: Page) => page.getByRole('region', { name: /^Day \\d+$/ });

export async function addEntry(""")
open(f,'w').write(s)
f='tests/e2e/entry.spec.ts'
s=open(f).read()
s=s.replace("page.locator('form')","entryForm(page)").replace("createTrip, day, stored }","createTrip, day, entryForm, stored }")
open(f,'w').write(s)
f='tests/e2e/trip.spec.ts'
s=open(f).read()
a="""  await expect(page.locator('form')).toHaveCount(0);
  await expect(button(page, 'Create trip')).toHaveCount(0);"""
assert a in s
s=s.replace(a,"""  await expect(page.getByLabel('Trip name')).toHaveCount(0);
  await expect(button(page, 'Create trip')).toHaveCount(0);""")
s=s.replace("expect(page.getByRole('region')).toHaveCount(days)","expect(dayRegions(page)).toHaveCount(days)")
s=s.replace("expect(page.getByRole('region')).toHaveCount(3)","expect(dayRegions(page)).toHaveCount(3)")
s=s.replace("button, createTrip, day, stored }","button, createTrip, day, dayRegions, stored }")
open(f,'w').write(s)
EOF
grep -n "region\|locator('form\|locator('section\|listitem')" tests/e2e/*.spec.ts | grep -v "cost.spec\|day(page" ; npm run typecheck | tail -3; npx playwright test 2>&1 | grep -v '✓' | tail -40
````
<details><summary>result, 1180 chars</summary>

````
tests/e2e/rules.spec.ts:47:    await expect(page.getByRole('region', { name, ...exact })).toBeVisible();
tests/e2e/rules.spec.ts:149:    await expect(page.getByRole('region', { name: 'Balance' }).getByRole('listitem')).toContainText(word);
tests/e2e/sync.spec.ts:11:  await expect(day(other, 1).getByRole('listitem')).toContainText(['from A']);
tests/e2e/sync.spec.ts:18:    await expect(day(tab, 1).getByRole('listitem')).toContainText(all);
tests/e2e/sync.spec.ts:20:    await expect(day(tab, 1).getByRole('listitem')).toContainText(all);
tests/e2e/sync.spec.ts:21:    await expect(day(tab, 1).getByRole('listitem')).toHaveCount(3);
tests/e2e/trip.spec.ts:12:  await expect(page.getByRole('region')).toHaveCount(0);
tests/e2e/trip.spec.ts:72:test('TRIP-02: one region per day with its date', async ({ page }) => {
tests/e2e/trip.spec.ts:82:    const region = page.getByRole('region').nth(index);
tests/e2e/trip.spec.ts:83:    await expect(region).toHaveAccessibleName(`Day ${index + 1}`);
tests/e2e/trip.spec.ts:97:      await expect(page.locator('section > time')).toHaveText([
> tripboard@0.1.0 typecheck
> tsc --noEmit


Running 90 tests using 2 workers


  90 passed (35.6s)
````
</details>

All 90 browser tests pass. Now the graph: recording the choices the spec didn't settle, and the COST-03 / POL-UI conflict.


**11. Bash** 
````
cd /work/tripboard
python3 - <<'EOF'
import json, collections
def load(i):
    p=f'specgraph/nodes/behaviors/{i}.json'
    return p, json.load(open(p), object_pairs_hook=collections.OrderedDict)
def save(p,d): open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')

p,d=load('COST-01')
d.setdefault('constraints',[]).extend([
 "A blank name is refused with `Please enter a traveller name`.",
])
v=d['verification'][0]['asserts']
v[v.index('a blank name is refused')]="a blank name is refused with `Please enter a traveller name`"
v.append("a name that another tab added meanwhile is refused too")
save(p,d)

p,d=load('COST-02')
d['constraints'].extend([
 "If the chosen payer is gone, Paid by shows nobody and Save says `Choose who paid`. A traveller who is gone is no longer among the sharers.",
 "Cost counts as changed only if its text, Currency, the payer or a tick differ from what the form was opened with; with no cost text then and now it is unchanged. An unchanged cost of a stored entry is neither checked nor written.",
 "The sharers are shown, and stored when saved, in the order of the Travellers list.",
])
d['verification'][0]['asserts'].extend([
 "the controls have the stated options and defaults, and Cost is a text input with inputmode=decimal",
 "up to 9 digits are accepted; thousands separators are refused",
 "an entry without a cost has every traveller ticked unless unticked in the form, also one added while it is open",
 "an unchanged cost leaves what another tab stored, also after touching ticks with no cost text; changing one cost control writes all of them",
 "a chosen payer removed meanwhile, also without this tab having heard of it, is refused with `Choose who paid` and nothing is saved",
])
save(p,d)

p,d=load('COST-03')
d['constraints'].extend([
 "Valid text is, after trimming and reading ',' as '.', a rate as DOM-TRIP defines it with digits on both sides of any point: `1.`, `.5`, more than 8 decimals and more than 1000000 are invalid.",
 "An invalid rate is not a refused input in the sense of POL-UI: it does remove the stored rate.",
 "A visit that leaves the trip as it found it leaves no undo step. The window losing and regaining the focus does not end the visit.",
])
d['verification'][0]['asserts'].extend([
 "the fields are in the order USD, GBP, CHF, JPY; with none it says `No exchange rates needed`",
 "invalid non-empty text shows `Enter a number above 0` and stays while focused; afterwards the stored rate is shown",
 "a change in another tab, also one undone there, starts a new undo step",
 "the window losing the focus does not end the visit",
])
d['verification'].append(collections.OrderedDict(command="npx vitest run tests/unit/store.test.ts", asserts=[
 "the stores of one step are undone together",
 "another change in between, from this or another tab, starts a new step",
 "a step that ends where it began leaves no history entry",
]))
d['verification'].append(collections.OrderedDict(command="npx vitest run tests/unit/
... [1304 more characters]
````
<details><summary>result, 1382 chars</summary>

````
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
== COST-01
dependents	COST-02	1	Give an entry a cost
dependents	COST-03	2	Enter exchange rates
dependents	COST-04	3	Show the balance
dependents	PRINT-01	4	Print the trip
== COST-02
dependents	COST-03	1	Enter exchange rates
dependents	COST-04	2	Show the balance
dependents	PRINT-01	3	Print the trip
== COST-03
dependents	COST-04	1	Show the balance
dependents	PRINT-01	2	Print the trip
 specgraph/nodes/behaviors/COST-01.json | 10 +++--
 specgraph/nodes/behaviors/COST-02.json | 12 ++++-
 specgraph/nodes/behaviors/COST-03.json | 25 ++++++++++-
 src/model/commands.ts                  | 80 +++++++++++++++++++++++++++++++---
 src/model/validate.ts                  | 14 ++----
 src/store/store.ts                     | 50 +++++++++++++++++----
 src/ui/EntryForm.tsx                   | 64 +++++++++++++++++++++++++--
 src/ui/TripView.tsx                    | 29 ++++++++++--
 src/ui/styles.css                      | 30 ++++++++++++-
 tests/e2e/entry.spec.ts                | 14 +++---
 tests/e2e/helpers.ts                   | 11 +++++
 tests/e2e/rules.spec.ts                | 37 ++++++++++++++--
 tests/e2e/trip.spec.ts                 |  8 ++--
 tests/e2e/undo.spec.ts                 |  2 +-
 tests/unit/store.test.ts               | 67 +++++++++++++++++++++++++++-
 15 files changed, 396 insertions(+), 57 deletions(-)
````
</details>

**12. Bash** 
````
cd /work/tripboard
git stash push -q -- src && git status --short src; npx playwright test tests/e2e/cost.spec.ts tests/e2e/rules.spec.ts --timeout 4000 --workers 4 2>&1 | grep -E 'passed|failed|flaky|✓'; git stash pop -q; git status --short src
cat > .mutate.py <<'EOF'
import subprocess, sys
M = [
 # file, old, new, test command
 ('src/model/commands.ts', "travellers: [...trip.travellers, { id, name: name.trim() }]", "travellers: [{ id, name: name.trim() }, ...trip.travellers]", 'e', 'COST-01:'),
 ('src/model/commands.ts', "if (!wanted) return", "if (!name) return", 'e', 'COST-01:'),
 ('src/model/commands.ts', "t.name.toLowerCase() === wanted.toLowerCase()", "t.name === wanted", 'e', 'COST-01:'),
 ('src/ui/Travellers.tsx', "else if (now) setError(travellerError(now, name));", "", 'e', 'COST-01:'),
 ('src/ui/Travellers.tsx', "setName('');\n", "{}\n", 'e', 'COST-01:'),
 ('src/model/cost.ts', "if (currency === 'JPY') return String(amountMinor);", "", 'e', 'COST-02:'),
 ('src/model/cost.ts', "[.,]", "[.]", 'e', 'COST-02:'),
 ('src/model/cost.ts', "\\d{1,9}", "\\d{1,10}", 'e', 'COST-02:'),
 ('src/model/cost.ts', "return amount > 0 ? amount : null;", "return amount;", 'e', 'COST-02:'),
 ('src/model/cost.ts', "if (currency === 'JPY' && fraction !== undefined) return null;", "", 'e', 'COST-02:'),
 ('src/model/cost.ts', "if (travellers.length === 0) return", "if (travellers.length < 0) return", 'e', 'COST-02:'),
 ('src/model/cost.ts', "if (sharedBy.length === 0) return", "if (sharedBy.length < 0) return", 'e', 'COST-02:'),
 ('src/model/cost.ts', "if (!travellers.some((t) => t.id === paidBy)) return { error: 'Choose who paid' };", "", 'e', 'COST-02:'),
 ('src/model/cost.ts', "ticks: {}, tickByDefault: true", "ticks: {}, tickByDefault: false", 'e', 'COST-02:'),
 ('src/model/cost.ts', "tickByDefault: false,\n  };", "tickByDefault: true,\n  };", 'e', 'COST-02:'),
 ('src/model/cost.ts', "if (!before && !after) return false;", "", 'e', 'COST-02:'),
 ('src/model/commands.ts', "if (current && !costChanged(initial.cost, fields.cost, trip.travellers)) {", "if (current && !current) {", 'e', 'COST-02:'),
 ('src/ui/TripView.tsx', "if (late) return late;", "", 'e', 'COST-02:'),
 ('src/ui/EntryForm.tsx', 'inputMode="decimal"', 'inputMode="text"', 'e', 'COST-02:'),
 ('src/model/balance.ts', "return FOREIGN_CURRENCIES.filter((c) => used.has(c));", "return FOREIGN_CURRENCIES.filter((c) => used.has(c)).reverse();", 'e', 'COST-0[34]:'),
 ('src/ui/ExchangeRates.tsx', "store.apply(setRate(trip.id, currency, parseRate(text)), step.current);", "if (parseRate(text)) store.apply(setRate(trip.id, currency, parseRate(text)), step.current);", 'e', 'COST-03:'),
 ('src/ui/ExchangeRates.tsx', "parseRate(text)), step.current);", "parseRate(text)));", 'e', 'COST-03:'),
 ('src/ui/ExchangeRates.tsx', "if (document.activeElement === event.target) return;", "", 'e', 'COST-03:'),
 ('src/ui/ExchangeRates.tsx', "step.current = null;\n", "\n", 'e', 'COST-03:'),
 ('src/ui/ExchangeRates.tsx', "val
... [2176 more characters]
````
<details><summary>result, 3554 chars</summary>

````
?? src/model/balance.ts
?? src/model/cost.ts
?? src/ui/Balance.tsx
?? src/ui/ExchangeRates.tsx
?? src/ui/Travellers.tsx
 M src/model/commands.ts
 M src/model/validate.ts
 M src/store/store.ts
 M src/ui/EntryForm.tsx
 M src/ui/TripView.tsx
 M src/ui/styles.css
?? src/model/balance.ts
?? src/model/cost.ts
?? src/ui/Balance.tsx
?? src/ui/ExchangeRates.tsx
?? src/ui/Travellers.tsx
caught  src/model/commands.ts 'travellers: [...trip.travellers, { id, name: name.trim() }]'
caught  src/model/commands.ts 'if (!wanted) return'
caught  src/model/commands.ts 't.name.toLowerCase() === wanted.toLowerCase()'
caught  src/ui/Travellers.tsx 'else if (now) setError(travellerError(now, name));'
caught  src/ui/Travellers.tsx "setName('');\n"
caught  src/model/cost.ts "if (currency === 'JPY') return String(amountMinor);"
caught  src/model/cost.ts '[.,]'
caught  src/model/cost.ts '\\d{1,9}'
caught  src/model/cost.ts 'return amount > 0 ? amount : null;'
caught  src/model/cost.ts "if (currency === 'JPY' && fraction !== undefined) return nul"
caught  src/model/cost.ts 'if (travellers.length === 0) return'
caught  src/model/cost.ts 'if (sharedBy.length === 0) return'
caught  src/model/cost.ts 'if (!travellers.some((t) => t.id === paidBy)) return { error'
caught  src/model/cost.ts 'ticks: {}, tickByDefault: true'
caught  src/model/cost.ts 'tickByDefault: false,\n  };'
caught  src/model/cost.ts 'if (!before && !after) return false;'
caught  src/model/commands.ts 'if (current && !costChanged(initial.cost, fields.cost, trip.'
caught  src/ui/TripView.tsx 'if (late) return late;'
caught  src/ui/EntryForm.tsx 'inputMode="decimal"'
caught  src/model/balance.ts 'return FOREIGN_CURRENCIES.filter((c) => used.has(c));'
caught  src/ui/ExchangeRates.tsx 'store.apply(setRate(trip.id, currency, parseRate(text)), ste'
caught  src/ui/ExchangeRates.tsx 'parseRate(text)), step.current);'
caught  src/ui/ExchangeRates.tsx 'if (document.activeElement === event.target) return;'
caught  src/ui/ExchangeRates.tsx 'step.current = null;\n'
caught  src/ui/ExchangeRates.tsx "value={typed ?? trip.rates[currency] ?? ''}"
caught  src/store/store.ts 'open !== null && open.step === step && open.text === found.t'
caught  src/store/store.ts '      open = null;\n      setState'
caught  src/store/store.ts 'const undone = sameValue(trip, doc.history.at(-1));'
caught  src/model/balance.ts '(product + SCALE / 2n) / SCALE'
caught  src/model/balance.ts "cost.currency === 'JPY' ? 100n : 1n"
caught  src/model/balance.ts '(BigIn
... [1054 more characters]
````
</details>

**13. Bash** 
````
cd /work/tripboard
python3 - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,a; open(f,'w').write(s.replace(a,b,1))
sub('src/ui/styles.css', """fieldset {
  /* A fieldset is by default as wide as its longest word. */
  min-width: 0;
  margin: 0;
}

""", "")
sub('tests/e2e/rules.spec.ts', "    await addTraveller(page, word);\n", "    await addTraveller(page, word);\n    // A short name too: a long one is tall enough by wrapping alone.\n    await addTraveller(page, 'Bo');\n")
s=open('.mutate.py').read()
i=s.index('M = [')+len('M = [\n'); j=s.index(']\nfor f, old')
s=s[:i]+""" ('src/ui/styles.css', "align-items: center;\\n  min-height: 44px;", "align-items: center;", 'e', 'POL-PHONE:'),
"""+s[j:]
open('.mutate.py','w').write(s)
EOF
python3 .mutate.py; rm .mutate.py
echo "--- base source, new tests"
git stash push -q -u -- src && npx playwright test tests/e2e/cost.spec.ts tests/e2e/rules.spec.ts --timeout 4000 --workers 4 2>&1 | grep -E '^  [0-9]+ (passed|failed|flaky)|✓'; npx vitest run tests/unit/store.test.ts 2>&1 | grep -E 'Tests|Error' | head; git stash pop -q; git status --short
````
<details><summary>result, 822 chars</summary>

````
caught  src/ui/styles.css 'align-items: center;\n  min-height: 44px;'
--- base source, new tests
Error: Cannot find module '../../src/model/cost' imported from /work/tripboard/tests/unit/store.test.ts
      Tests  no tests
 M specgraph/nodes/behaviors/COST-01.json
 M specgraph/nodes/behaviors/COST-02.json
 M specgraph/nodes/behaviors/COST-03.json
 M src/model/commands.ts
 M src/model/validate.ts
 M src/store/store.ts
 M src/ui/EntryForm.tsx
 M src/ui/TripView.tsx
 M src/ui/styles.css
 M tests/e2e/entry.spec.ts
 M tests/e2e/helpers.ts
 M tests/e2e/rules.spec.ts
 M tests/e2e/trip.spec.ts
 M tests/e2e/undo.spec.ts
 M tests/unit/store.test.ts
?? src/model/balance.ts
?? src/model/cost.ts
?? src/ui/Balance.tsx
?? src/ui/ExchangeRates.tsx
?? src/ui/Travellers.tsx
?? tests/e2e/cost.spec.ts
?? tests/unit/balance.test.ts
````
</details>

The browser run at base never started: the build type-checks the new tests, which import modules that don't exist there. I'll skip the type check for that one run.


**14. Bash** 
````
cd /work/tripboard
git stash push -q -u -- src && cp package.json .pkg.bak && sed -i 's/"build": "tsc --noEmit \&\& vite build"/"build": "vite build"/' package.json
npx playwright test tests/e2e/cost.spec.ts tests/e2e/rules.spec.ts --timeout 4000 --workers 4 2>&1 | grep -E '^  [0-9]+ (passed|failed|flaky)|✓'
mv .pkg.bak package.json; git stash pop -q
git status --short package.json; rm -rf test-results/.last-run.json
npm test 2>&1 | grep -E 'Test Files|Tests |passed|failed|flaky'; npm run build 2>&1 | grep -E 'error|built'; ursus check --strict; ursus fmt --check; echo $?; git status --short
````
<details><summary>result, 1063 chars</summary>

````
  ✓   2 tests/e2e/rules.spec.ts:5:1 › FND-APP: the app is served from a sub-folder and refers to its assets relatively (338ms)
  ✓   7 tests/e2e/rules.spec.ts:85:1 › POL-UI: a trip is created and an entry added with the keyboard alone (748ms)
  29 failed
  2 passed (2.0m)
 Test Files  4 passed (4)
      Tests  74 passed (74)
    Error: expect(locator).toContainText(expected) failed
  1 failed
  90 passed (49.4s)
✓ built in 128ms
ok: 0 error(s), 0 warning(s)
0
 M specgraph/nodes/behaviors/COST-01.json
 M specgraph/nodes/behaviors/COST-02.json
 M specgraph/nodes/behaviors/COST-03.json
 M src/model/commands.ts
 M src/model/validate.ts
 M src/store/store.ts
 M src/ui/EntryForm.tsx
 M src/ui/TripView.tsx
 M src/ui/styles.css
 M tests/e2e/entry.spec.ts
 M tests/e2e/helpers.ts
 M tests/e2e/rules.spec.ts
 M tests/e2e/trip.spec.ts
 M tests/e2e/undo.spec.ts
 M tests/unit/store.test.ts
?? src/model/balance.ts
?? src/model/cost.ts
?? src/ui/Balance.tsx
?? src/ui/ExchangeRates.tsx
?? src/ui/Travellers.tsx
?? tests/e2e/cost.spec.ts
?? tests/unit/balance.test.ts
````
</details>

At base the new tests fail as expected (29 failed; the 2 that pass cover unchanged behaviour). The full run now has one failure, so I'm looking at it.


**15. Bash** 
````
cd /work/tripboard; npx playwright test 2>&1 | grep -v '✓' | grep -A30 -E '^  1\) |passed|failed' | head -50
````
<details><summary>result, 1659 chars</summary>

````
  1) tests/e2e/rules.spec.ts:126:3 › on a phone › POL-PHONE: nothing scrolls sideways and controls are at least 44 px high 

    Error: expect(locator).toContainText(expected) failed

    Locator: getByRole('region', { name: 'Balance' }).getByRole('listitem')
    Expected substring: "wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww"
    Error: strict mode violation: getByRole('region', { name: 'Balance' }).getByRole('listitem') resolved to 2 elements:
        1) <li>wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww…</li> aka getByText('wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww: +61728394500000.')
        2) <li>Bo: -61728394500000.00 EUR</li> aka getByText('Bo: -61728394500000.00 EUR')

    Call log:
      - Expect "toContainText" getByRole('region', { name: 'Balance' }).getByRole('listitem') with timeout 5000ms
      - waiting for getByRole('region', { name: 'Balance' }).getByRole('listitem')


      149 |     await tallEnough(page);
      150 |     await page.getByLabel('USD in EUR').fill('1000000');
    > 151 |     await expect(page.getByRole('region', { name: 'Balance' }).getByRole('listitem')).toContainText(word);
          |                                                                                       ^
      152 |     await fits(page);
      153 |   });
      154 | });
        at /work/tripboard/tests/e2e/rules.spec.ts:151:87

    Error Context: test-results/rules-on-a-phone-POL-PHONE-5794a-ols-are-at-least-44-px-high/error-context.md

  1 failed
    tests/e2e/rules.spec.ts:126:3 › on a phone › POL-PHONE: nothing scrolls sideways and controls are at least 44 px high 
  90 passed (50.4s)
````
</details>

That one is my own test edit: with the second traveller there are now two balance lines. I'll point the assertion at the first, then commit.


**16. Bash** 
````
cd /work/tripboard
sed -i "s/getByRole('listitem')).toContainText(word);\n    await fits/X/; s/\(name: 'Balance' }).getByRole('listitem')\)).toContainText(word);/\1.first()).toContainText(word);/" tests/e2e/rules.spec.ts
npm run typecheck 2>&1 | grep error; npm test 2>&1 | grep -E 'Test Files|Tests |passed|failed|flaky'; ursus check --strict; ursus fmt --check && echo fmt-ok
cat > /work/handoff/worklog.md <<'EOF'
# Work log: U3 (COST-01..04)

- COST-03 vs POL-UI (hard): POL-UI says refused input "keeps what was typed ... and changes nothing"; COST-03 says invalid rate text removes the stored rate (and after blur the field shows the stored rate). Wanted: one rule. Followed COST-03 (more specific) and said so in COST-03's constraints. minor
- COST-01: no message given for a blank traveller name. Own assumption `Please enter a traveller name`, written into COST-01. minor
- COST-02: "if the chosen payer no longer exists at Save, refuse" gives no message and does not say what Paid by shows meanwhile. Own assumption (`Choose who paid`, select shows nobody), written into COST-02. minor
- COST-02 / DEC-FORMS: not said when the combined cost field counts as "changed" (e.g. ticks touched with no cost text). Own assumption, written into COST-02. minor
- COST-03: "valid" not defined for `1.`, `.5`, more than 8 decimals. Took DOM-TRIP's format with ',' read as '.', written into COST-03. minor
- COST-03: nothing on a visit that ends at the previous rate, or on the window losing focus. Own assumption (no undo step; same visit), written into COST-03. minor
- Existing tests (entry.spec.ts, trip.spec.ts) counted all `form` elements and all regions, so the new Travellers form and regions broke 8 of them. Narrowed the locators to the entry form and the Day regions. minor
- ursus-implement step 4 (run new tests on the base source): `npm run build` type-checks the tests too, so with base source the webServer never starts and the run prints no results. Built with plain `vite build` for that one run. minor
EOF
git add -A && git status --short && git commit -q -F - <<'EOF'
Add travellers, entry costs, exchange rates and the balance

Existing tests that counted every form and region are narrowed to the
entry form and the day regions.

Open decisions:
- A blank traveller name says `Please enter a traveller name`; alternative: ignore it silently (COST-01)
- A vanished payer shows as nobody and Save says `Choose who paid`; alternative: fall back to the first traveller (COST-02)
- Cost is unchanged when there was and is no cost text, whatever else was touched, and an unchanged cost is not re-checked (COST-02)
- Sharers are shown and stored in the order of the Travellers list (COST-02)
- `1.`, `.5`, over 8 decimals and over 1000000 are invalid rates (COST-03)
- An invalid rate removes the stored one although POL-UI says refused input changes nothing (COST-03)
- A visit ending at the previous rate leaves no undo step; switching windows does not end a visit (COST-03)

Co-Authore
... [122 more characters]
````
<details><summary>result, 884 chars</summary>

````
 Test Files  4 passed (4)
      Tests  74 passed (74)
  91 passed (47.8s)
ok: 0 error(s), 0 warning(s)
fmt-ok
M  specgraph/nodes/behaviors/COST-01.json
M  specgraph/nodes/behaviors/COST-02.json
M  specgraph/nodes/behaviors/COST-03.json
A  src/model/balance.ts
M  src/model/commands.ts
A  src/model/cost.ts
M  src/model/validate.ts
M  src/store/store.ts
A  src/ui/Balance.tsx
M  src/ui/EntryForm.tsx
A  src/ui/ExchangeRates.tsx
A  src/ui/Travellers.tsx
M  src/ui/TripView.tsx
M  src/ui/styles.css
A  tests/e2e/cost.spec.ts
M  tests/e2e/entry.spec.ts
M  tests/e2e/helpers.ts
M  tests/e2e/rules.spec.ts
M  tests/e2e/trip.spec.ts
M  tests/e2e/undo.spec.ts
A  tests/unit/balance.test.ts
M  tests/unit/store.test.ts
ok: 0 of 1 change(s) break the spec/code rule
338bde2 Add travellers, entry costs, exchange rates and the balance
e9eea75 Add moving entries (buttons and mouse drag) and Undo
````
</details>

U3 is built and committed as one commit (`338bde2`): you can now add travellers, give entries a cost, enter exchange rates and see the balance.

**What's in it**
- **Travellers (COST-01):** a new region that lists people in the order added and refuses blank or duplicate names.
- **Costs (COST-02):** the entry form has Cost, Currency, Paid by and Shared by, and a saved cost shows under its entry.
- **Exchange rates (COST-03):** one field per non-euro currency in use. The balance updates as you type, and one visit to a field is one Undo step.
- **Balance (COST-04):** computed in whole cents with integer arithmetic (`src/model/balance.ts`).

The three new regions sit below the days; the spec didn't say where to put them.

**Checks**
- `npm test`: 74 unit tests and 91 browser tests pass.
- Type check and build pass. The repo has no separate linter.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync --code src` are all ok.
- **New tests on the old source:** 29 of the 31 cost and rules browser tests failed. The other 2 cover behaviour that didn't change. This run needed a build without the type check, and the store unit tests couldn't load there because of a missing import.
- **Breaking the code on purpose:** I broke 37 things one at a time, and tests caught 35. One miss was a gap in the phone-size test, which I fixed and re-checked. The other was a CSS rule that did nothing, which I removed.

I also narrowed some locators in the existing `entry.spec.ts` and `trip.spec.ts`. They counted every form and region on the page, so the new ones broke 8 tests.

**Nodes changed:** COST-01, COST-02 and COST-03, to record choices the spec didn't settle. These are listed under `Open decisions:` in the commit so you can overrule them. The main ones:
- A blank name says `Please enter a traveller name`.
- If the chosen payer no longer exists, Paid by shows nobody and Save says `Choose who paid`.
- Rates like `1.` or `.5` count as invalid.
- A visit to a rate field that ends at the old value leaves no Undo step.

**Where I didn't follow the spec:** POL-UI says refused input changes nothing, but COST-03 says an invalid rate removes the stored one. I followed COST-03, as the more specific rule, and noted the exception in that node.

The work log is in `/work/handoff/worklog.md`.
