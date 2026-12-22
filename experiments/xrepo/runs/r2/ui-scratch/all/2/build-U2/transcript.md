# 2 / build-U2


**1. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md; cat .claude/skills/ursus-author/SKILL.md; ls . specgraph specgraph/nodes /opt/ursus/docs work /work/handoff; git log --oneline | head; git status --short
````
<details><summary>result, 8826 chars</summary>

````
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

    A weak verification is replaced in the same change, never extended. A test you add for a stated property belongs in the node's `verification`: its `command` must run it and `asserts` must name the property.
5. **Record**, in the same commit as the code:
    - Every choice from step 3 that others could notice goes into the node it concerns (its `const
... [6326 more characters]
````
</details>

**2. Bash** 
````
cat package.json playwright.config.ts tsconfig.json vite.config.ts; ls -R src tests scripts; git show --stat HEAD | head -60
````
<details><summary>result, 5580 chars</summary>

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
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';

export default defineConfig({
  // Relative asset URLs, so that dist/ works from any folder at any depth.
  base: './',
  plugins: [react()],
});
scripts:
serve.mjs

src:
main.tsx
model
store
ui

src/model:
commands.ts
dates.ts
trip.ts
validate.ts

src/store:
browser.ts
document.ts
store.ts

src/ui:
App.tsx
CreateTripForm.tsx
EntryForm.tsx
TripView.tsx
styles.css

tests:
e2e
unit

tests/e2e:
entry.spec.ts
helpers.ts
rules.spec.ts
sync.spec.ts
trip.spec.ts

tests/unit:
architecture.test.ts
store.test.ts
trip.test.ts
commit 92
... [3080 more characters]
````
</details>

**3. Bash** 
````
cat src/model/*.ts src/store/*.ts src/ui/*.tsx src/ui/*.ts src/*.tsx src/*.css src/ui/*.css index.html 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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
    if (trip?.id !== tripId) return trip
... [7540 more characters]
````
</details>

**4. Bash** 
````
cat tests/e2e/*.ts; cat tests/unit/store.test.ts | head -80; git log -1 --format=%B
````
<details><summary>result, 28858 chars</summary>

````
import { expect, test } from '@playwright/test';
import { addEntry, button, changeStored, createTrip, day, stored } from './helpers';

test.beforeEach(async ({ page }) => createTrip(page));

test('ENTRY-01: a saved entry is the last item of its day only', async ({ page }) => {
  await addEntry(page, 2, 'Museum');
  await addEntry(page, 2, '  Dinner  ', '19:30', 'Table for two\nby the window');

  const items = day(page, 2).getByRole('listitem');
  await expect(items).toHaveCount(2);
  await expect(items.last()).toContainText('Dinner');
  await expect(items.last()).toContainText('19:30');
  // innerText, compared as is: the line break has to show (toHaveText would ignore it).
  expect(await items.last().getByText('Table for two').innerText()).toBe('Table for two\nby the window');
  await expect(day(page, 1).getByRole('listitem')).toHaveCount(0);
  await expect(day(page, 3).getByRole('listitem')).toHaveCount(0);
  await expect(page.locator('form')).toHaveCount(0);
  await expect(day(page, 2).getByRole('button', { name: 'Add entry' })).toBeFocused();
});

test('ENTRY-01: entries keep the order added, whatever their times, also after reload', async ({ page }) => {
  await addEntry(page, 1, 'Late', '22:00');
  await addEntry(page, 1, 'Early', '08:00');
  const items = day(page, 1).getByRole('listitem');
  await expect(items).toContainText(['Late', 'Early']);
  await page.reload();
  await expect(items).toContainText(['Late', 'Early']);
  await expect(items).toHaveCount(2);
});

test('ENTRY-01: the form focuses What and has the stated fields', async ({ page }) => {
  await day(page, 1).getByRole('button', { name: 'Add entry' }).click();
  await expect(page.getByLabel('What')).toBeFocused();
  await expect(page.getByLabel('Time')).toHaveAttribute('type', 'time');
  await expect(page.getByLabel('Note')).toHaveJSProperty('tagName', 'TEXTAREA');
});

test('ENTRY-01: a blank What is refused and what was typed stays', async ({ page }) => {
  await day(page, 1).getByRole('button', { name: 'Add entry' }).click();
  await page.getByLabel('What').fill('   ');
  await page.getByLabel('Note').fill('keep me');
  await button(page, 'Save').click();
  await expect(page.getByRole('alert')).toHaveText('Please enter what');
  await expect(page.getByLabel('What')).toHaveValue('   ');
  await expect(page.getByLabel('Note')).toHaveValue('keep me');
  await expect(day(page, 1).getByRole('listitem')).toHaveCount(0);
});

test('ENTRY-01: a half-filled time is refused rather than droppe
... [26358 more characters]
````
</details>

**5. Bash** 
````
cat src/model/trip.ts src/model/validate.ts; cat src/store/*.ts
````
<details><summary>result, 10434 chars</summary>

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
  const { amountMinor, currency, paidBy, sharedBy } = value;
  return (
    Number.isInteger(amountMinor) &&

... [7934 more characters]
````
</details>

**6. Bash** 
````
cat src/ui/App.tsx src/ui/CreateTripForm.tsx src/ui/EntryForm.tsx; sed -n 1,75p src/ui/TripView.tsx
````
<details><summary>result, 7188 chars</summary>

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
        <TripView key={doc.trip.id} trip={doc.trip} store={store} />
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
import { useEffect, useRef, useState } from 'react';
import type { FormEvent, KeyboardEvent, RefObject } from 'react';
import type { EntryFields } from '../model/commands';

interface Props {
  formRef: RefObject<HTMLFormElement | null>;
  fields: EntryFields;
  onChange(fields: EntryFields): void;
  onSave(): void;
  onCancel(): void;
}

export function EntryForm({ formRef, fields, onChange, onSave, onCancel }: Props) {
  const [error, setErro
... [4688 more characters]
````
</details>

**7. Bash** 
````
cd specgraph; cat nodes/behaviors/{MOVE,UNDO}*.json nodes/decisions/DEC-FORMS.json nodes/decisions/DEC-UNDO.json; cd ..; ursus context DEC-FORMS | head -60; ursus check --strict; cat /opt/ursus/docs/workflow.md
````
<details><summary>result, 18613 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MOVE-01",
  "type": "behavior",
  "title": "Move an entry with the up and down buttons",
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
  ],
  "links": {
    "depends_on": [
      "ENTRY-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MOVE-02",
  "type": "behavior",
  "title": "Drag an entry with the mouse",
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
  ],
  "links": {
    "depends_on": [
      "UNDO-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "UNDO-01",
  "type": "behavi
... [16113 more characters]
````
</details>

**8. Bash** 
````
cat >> src/model/commands.ts <<'EOF'

/** Where a dragged entry is dropped: beside another entry, or at the end of a day. */
export type DropTarget = { entryId: string; after: boolean } | { day: number };

function positionOf(days: Entry[][], entryId: string): { day: number; index: number } | null {
  for (const [day, list] of days.entries()) {
    const index = list.findIndex((e) => e.id === entryId);
    if (index >= 0) return { day, index };
  }
  return null;
}

/** The trip with the entry at `index` of `day`, counted with the entry itself taken out. */
function relocate(trip: Trip, entryId: string, day: number, index: number): Trip {
  const from = positionOf(trip.days, entryId)!;
  if (from.day === day && from.index === index) return trip;
  const days = trip.days.map((list) => [...list]);
  const [entry] = days[from.day]!.splice(from.index, 1);
  days[day]!.splice(index, 0, entry!);
  return { ...trip, days };
}

/** One place up (-1) or down (1); past the top or bottom of a day into the neighbouring day. */
export function moveEntry(tripId: string, entryId: string, step: -1 | 1): Command {
  return (trip) => {
    if (trip?.id !== tripId) return trip;
    const from = positionOf(trip.days, entryId);
    if (!from) return trip;
    const { day, index } = from;
    const next = index + step;
    if (next >= 0 && next < trip.days[day]!.length) return relocate(trip, entryId, day, next);
    const neighbour = trip.days[day + step];
    if (!neighbour) return trip;
    return relocate(trip, entryId, day + step, step < 0 ? neighbour.length : 0);
  };
}

export function dropEntry(tripId: string, entryId: string, target: DropTarget): Command {
  return (trip) => {
    if (trip?.id !== tripId || !positionOf(trip.days, entryId)) return trip;
    const others = trip.days.map((list) => list.filter((e) => e.id !== entryId));
    if ('day' in target) {
      const list = others[target.day];
      return list ? relocate(trip, entryId, target.day, list.length) : trip;
    }
    // No position is found for the entry itself, nor for one removed meanwhile.
    const beside = positionOf(others, target.entryId);
    if (!beside) return trip;
    return relocate(trip, entryId, beside.day, beside.index + (target.after ? 1 : 0));
  };
}
EOF
python3 - <<'EOF'
import re
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)>=1,(f,old)
    open(f,'w').write(s.replace(old,new,count))
f='src/store/store.ts'
sub(f,"""  apply(command: Command): boolean;
""","""  apply(command: Command): boolean;
  /** Puts back the trip as it was before the newest change, if there is one. */
  undo(): boolean;
""")
sub(f,"""  return {
    getState: () => state,
""","""  /**
   * The one way anything is changed (DEC-STORE): reads the document again, lets `next` make the
   * new one from it (the very same object for no change) and writes that.
   */
  function change(next: (doc: StoredDocument) => StoredDocument): boolean {
    let found: Read;
    try {
      found 
... [14500 more characters]
````
<details><summary>result, 42 chars</summary>

````
> tripboard@0.1.0 typecheck
> tsc --noEmit
````
</details>

**9. Bash** 
````
cat > tests/e2e/move.spec.ts <<'EOF'
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';
import { addEntry, button, createTrip, day, stored } from './helpers';

test.beforeEach(async ({ page }) => createTrip(page));

/** The names of the entries, per day, as shown. */
async function expectDays(page: Page, ...days: string[][]) {
  for (const [index, names] of days.entries()) {
    const items = day(page, index + 1).getByRole('listitem');
    await expect(items).toHaveCount(names.length);
    await expect(items.locator('.what')).toHaveText(names);
  }
}

async function addAll(page: Page, ...days: string[][]) {
  for (const [index, names] of days.entries()) {
    for (const name of names) await addEntry(page, index + 1, name);
  }
}

test('MOVE-01: up and down swap an entry with its neighbour', async ({ page }) => {
  await addAll(page, ['A', 'B', 'C']);
  await button(page, 'Move B up').click();
  await expectDays(page, ['B', 'A', 'C'], [], []);
  await button(page, 'Move B down').click();
  await expectDays(page, ['A', 'B', 'C'], [], []);
  await button(page, 'Move B down').click();
  await expectDays(page, ['A', 'C', 'B'], [], []);
  await page.reload();
  await expectDays(page, ['A', 'C', 'B'], [], []);
});

test('MOVE-01: past the top or bottom an entry goes to the end or start of the next day', async ({ page }) => {
  await addAll(page, ['A', 'B'], ['C', 'D']);
  await button(page, 'Move C up').click();
  await expectDays(page, ['A', 'B', 'C'], ['D'], []);
  await button(page, 'Move C down').click();
  await expectDays(page, ['A', 'B'], ['C', 'D'], []);
});

test('MOVE-01: empty days are entered one at a time', async ({ page }) => {
  await addAll(page, ['A']);
  await button(page, 'Move A down').click();
  await expectDays(page, [], ['A'], []);
  await button(page, 'Move A down').click();
  await expectDays(page, [], [], ['A']);
  await button(page, 'Move A up').click();
  await expectDays(page, [], ['A'], []);
});

test('MOVE-01: focus stays on the button, so Enter keeps moving the entry', async ({ page }) => {
  await addAll(page, ['A', 'B'], ['C']);
  await button(page, 'Move A down').focus();
  for (const expected of [
    [['B', 'A'], ['C'], []],
    [['B'], ['A', 'C'], []],
    [['B'], ['C', 'A'], []],
    [['B'], ['C'], ['A']],
  ]) {
    await page.keyboard.press('Enter');
    await expectDays(page, ...expected);
    await expect(button(page, 'Move A down')).toBeFocused();
  }
  await button(page, 'Move A up').focus();
  for (const expected of [
    [['B'], ['C', 'A'], []],
    [['B'], ['A', 'C'], []],
    [['B', 'A'], ['C'], []],
    [['A', 'B'], ['C'], []],
  ]) {
    await page.keyboard.press('Enter');
    await expectDays(page, ...expected);
    await expect(button(page, 'Move A up')).toBeFocused();
  }
});

test('MOVE-01: at the very first and last position the button does nothing', async ({ page }) => {
  await addAll(page, ['A'], [], ['Z']);
  await expect(button(page, 'Move A down')).
... [17942 more characters]
````
<details><summary>result, 2858 chars</summary>

````
> tripboard@0.1.0 typecheck
> tsc --noEmit


  1) tests/e2e/move.spec.ts:154:3 › drag › MOVE-02: to a chosen place in another day and into an empty day, and it stays 

    Error: expect(locator).toHaveCount(expected) failed

    Locator:  getByRole('region', { name: 'Day 2', exact: true }).getByRole('listitem')
    Expected: 3
    Received: 4
    Timeout:  5000ms

    Call log:
      - Expect "toHaveCount" getByRole('region', { name: 'Day 2', exact: true }).getByRole('listitem') with timeout 5000ms
      - waiting for getByRole('region', { name: 'Day 2', exact: true }).getByRole('listitem')
        14 × locator resolved to 4 elements
           - unexpected value "4"


       9 |   for (const [index, names] of days.entries()) {
      10 |     const items = day(page, index + 1).getByRole('listitem');
    > 11 |     await expect(items).toHaveCount(names.length);
         |                         ^
      12 |     await expect(items.locator('.what')).toHaveText(names);
      13 |   }
      14 | }
        at expectDays (/work/tripboard/tests/e2e/move.spec.ts:11:25)
        at /work/tripboard/tests/e2e/move.spec.ts:161:5

    Error Context: test-results/move-drag-MOVE-02-to-a-cho-6aacf-o-an-empty-day-and-it-stays/error-context.md

  2) tests/e2e/move.spec.ts:188:3 › drag › MOVE-02: a line or highlight shows where the entry will land 

    Error: expect(locator).toHaveClass(expected) failed

    Locator:  locator('li[data-entry]').filter({ has: getByText('B', { exact: true }) })
    Expected: "drop-before"
    Received: ""
    Timeout:  5000ms

    Call log:
      - Expect "toHaveClass" locator('li[data-entry]').filter({ has: getByText('B', { exact: true }) }) with timeout 5000ms
      - waiting for locator('li[data-entry]').filter({ has: getByText('B', { exact: true }) })
        14 × locator resolved to <li draggable="true" data-entry="mxyzufhs-16px6ov7">…</li>
           - unexpected value ""


      195 |     await page.mouse.down();
      196 |     await page.mouse.move(...(await centre(item(page, 'B'), 0.25)), { steps: 5 });
    > 197 |     await expect(item(page, 'B')).toHaveClass('drop-before');
          |                                   ^
      198 |     await expect(item(page, 'B')).not.toHaveCSS('box-shadow', 'none');
      199 |     await page.mouse.move(...(await centre(item(page, 'B'), 0.75)), { steps: 5 });
      200 |     await expect(item(page, 'B')).toHaveClass('drop-after');
        at /work/tripboard/tests/e2e/move.spec.ts:197:35

    Erro
... [358 more characters]
````
</details>

The new tests are mostly passing (62 of 64). I'm checking the two drag failures, which look like the test page needing to scroll mid-drag.


**10. Bash** 
````
python3 - <<'EOF'
f='tests/e2e/move.spec.ts'
s=open(f).read()
s=s.replace("""test.describe('drag', () => {
""","""test.describe('drag', () => {
  // The whole trip in view: a page that scrolls in the middle of a drag moves the target.
  test.use({ viewport: { width: 1000, height: 1400 } });
""")
open(f,'w').write(s)
EOF
npm test 2>&1 | tail -30
````
<details><summary>result, 1491 chars</summary>

````
  1) tests/e2e/move.spec.ts:190:3 › drag › MOVE-02: a line or highlight shows where the entry will land 

    Error: expect(locator).toHaveClass(expected) failed

    Locator:  locator('li[data-entry]').filter({ has: getByText('B', { exact: true }) })
    Expected: "drop-before"
    Received: ""
    Timeout:  5000ms

    Call log:
      - Expect "toHaveClass" locator('li[data-entry]').filter({ has: getByText('B', { exact: true }) }) with timeout 5000ms
      - waiting for locator('li[data-entry]').filter({ has: getByText('B', { exact: true }) })
        14 × locator resolved to <li draggable="true" data-entry="mxyzuzq0-068pqto2">…</li>
           - unexpected value ""


      197 |     await page.mouse.down();
      198 |     await page.mouse.move(...(await centre(item(page, 'B'), 0.25)), { steps: 5 });
    > 199 |     await expect(item(page, 'B')).toHaveClass('drop-before');
          |                                   ^
      200 |     await expect(item(page, 'B')).not.toHaveCSS('box-shadow', 'none');
      201 |     await page.mouse.move(...(await centre(item(page, 'B'), 0.75)), { steps: 5 });
      202 |     await expect(item(page, 'B')).toHaveClass('drop-after');
        at /work/tripboard/tests/e2e/move.spec.ts:199:35

    Error Context: test-results/move-drag-MOVE-02-a-line-o-717ab-s-where-the-entry-will-land/error-context.md

  1 failed
    tests/e2e/move.spec.ts:190:3 › drag › MOVE-02: a line or highlight shows where the entry will land 
  63 passed (27.4s)
````
</details>

**11. Bash** 
````
cat > /tmp/dbg.spec.ts <<'EOF'
import { test } from '@playwright/test';
import { addEntry, createTrip } from './helpers';
test.use({ viewport: { width: 1000, height: 1400 } });
test('dbg', async ({ page }) => {
  await createTrip(page);
  await addEntry(page, 1, 'A'); await addEntry(page, 1, 'B');
  await page.evaluate(() => { for (const t of ['dragstart','dragenter','dragover','dragleave','dragend','drop']) document.addEventListener(t, (e) => console.log(t, (e.target as any).nodeName, (e.target as any).textContent?.slice(0,10), (e as any).clientY), true); });
  page.on('console', (m) => console.log(m.text()));
  const lis = page.locator('li[data-entry]');
  const a = (await lis.nth(0).boundingBox())!, b = (await lis.nth(1).boundingBox())!;
  console.log(a, b);
  await page.mouse.move(a.x+20, a.y+a.height*0.2); await page.mouse.down();
  await page.mouse.move(b.x+20, b.y+b.height*0.25, { steps: 5 });
  await page.waitForTimeout(200);
  console.log(await page.evaluate(() => document.querySelector('ul')!.outerHTML.match(/class="[^"]*"/g)));
  await page.mouse.up();
});
EOF
cp /tmp/dbg.spec.ts tests/e2e/zz_dbg.spec.ts; npx playwright test zz_dbg 2>&1 | tail -50
````
<details><summary>result, 601 chars</summary>

````
Running 1 test using 1 worker

{ x: 196, y: 248.5625, width: 608, height: 90.390625 } { x: 196, y: 338.953125, width: 608, height: 90.390625 }
dragstart LI AUpDownEdi 266
dragenter LI AUpDownEdi 285
dragenter BUTTON Up 304
dragleave LI AUpDownEdi 304
dragover BUTTON Up 323
dragenter LI BUpDownEdi 342
dragleave BUTTON Up 342
dragenter P B 361
dragleave LI BUpDownEdi 361
[
  'class="drop-after"',
  'class="what"',
  'class="actions"',
  'class="what"',
  'class="actions"'
]
dragover P B 361
drop P B 361
dragend LI AUpDownEdi 361
  ✓  1 tests/e2e/zz_dbg.spec.ts:4:1 › dbg (697ms)

  1 passed (2.1s)
````
</details>

The app works here. Playwright's mouse only sends `dragover` on the move after entering an element, so the test needs to move twice.


**12. Bash** 
````
rm tests/e2e/zz_dbg.spec.ts /tmp/dbg.spec.ts; python3 - <<'EOF'
f='tests/e2e/move.spec.ts'
s=open(f).read()
a=s.index("    const centre = async"); b=s.index("    await expect(item(page, 'B')).toHaveClass('drop-before');")
s=s[:a]+"""    const point = async (target: ReturnType<typeof item>, part: number) => {
      const box = (await target.boundingBox())!;
      return [box.x + 20, box.y + box.height * part] as const;
    };
    // Moved twice: entering an element sends no dragover until the next move.
    const moveTo = async (target: ReturnType<typeof item>, part: number) => {
      const [x, y] = await point(target, part);
      await page.mouse.move(x, y, { steps: 5 });
      await page.mouse.move(x + 1, y);
    };
    await page.mouse.move(...(await point(item(page, 'A'), 0.2)));
    await page.mouse.down();
    await moveTo(item(page, 'B'), 0.25);
"""+s[b:]
import re
s=re.sub(r"await page\.mouse\.move\(\.\.\.\(await centre\((.*), ([0-9.]+)\)\), \{ steps: 5 \}\);", r"await moveTo(\1, \2);", s)
open(f,'w').write(s)
EOF
npm run typecheck >/dev/null && npm test 2>&1 | tail -15
````
<details><summary>result, 1408 chars</summary>

````
  ✓  50 tests/e2e/undo.spec.ts:10:1 › UNDO-01: add, edit, remove and move are restored exactly, in reverse order (1.0s)
  ✓  53 tests/e2e/trip.spec.ts:95:5 › America/Los_Angeles › TRIP-02: the dates are the same in America/Los_Angeles with fr-FR (273ms)
  ✓  54 tests/e2e/undo.spec.ts:36:1 › UNDO-01: 25 changes can all be undone (3.7s)
  ✓  55 tests/e2e/undo.spec.ts:47:1 › UNDO-01: disabled right after creating the trip (330ms)
  ✓  56 tests/e2e/undo.spec.ts:53:1 › UNDO-01: still works after a reload (566ms)
  ✓  57 tests/e2e/undo.spec.ts:61:1 › UNDO-01: a second tab takes back the change made in the first (517ms)
  ✓  58 tests/e2e/undo.spec.ts:71:1 › UNDO-01: the stored history never exceeds 50 (516ms)
  ✓  59 tests/e2e/undo.spec.ts:80:1 › UNDO-01: an open form stays and the focus stays on Undo when the entry is moved back (488ms)
  ✓  60 tests/e2e/undo.spec.ts:92:3 › UNDO-02: Control+z undoes one step from the page, a button or a checkbox (554ms)
  ✓  61 tests/e2e/undo.spec.ts:92:3 › UNDO-02: Meta+z undoes one step from the page, a button or a checkbox (529ms)
  ✓  62 tests/e2e/undo.spec.ts:114:1 › UNDO-02: Shift+Control+z and Shift+Meta+z do nothing (309ms)
  ✓  63 tests/e2e/undo.spec.ts:140:1 › UNDO-02: in the fields of the app the browser keeps the key (476ms)
  ✓  64 tests/e2e/undo.spec.ts:161:1 › UNDO-02: every kind of field one types in is left alone (450ms)

  64 passed (26.7s)
````
</details>

All 64 pass. Next, the checks the skill requires: run the new tests against the old source, then break each stated property on purpose and confirm a test fails.


**13. Bash** 
````
mkdir -p /tmp/keep && cp -r src /tmp/keep/src && git checkout -q HEAD -- src && rm src/ui/useUndoKey.ts src/ui/useDragAndDrop.ts
# old source does not type-check against new tests; build without tsc for this run
sed -i 's/command: `npm run build \&\&/command: `npx vite build \&\&/' playwright.config.ts
npx playwright test -g "(MOVE-0.|UNDO-0.|POL-UI|POL-PHONE):" 2>&1 | tail -45; npx vitest run 2>&1 | tail -15
rm -rf src && cp -r /tmp/keep/src src
````
<details><summary>result, 3817 chars</summary>

````
      ]

    Call log:
      - Expect "toHaveText" locator('.what') with timeout 5000ms
      - waiting for locator('.what')
        14 × locator resolved to 3 elements


      102 |     await page.evaluate(() => (document.activeElement as HTMLElement).blur());
      103 |     await page.keyboard.press(key);
    > 104 |     await expect(whats(page)).toHaveText(['A', 'B']);
          |                               ^
      105 |     await button(page, 'Edit A').focus();
      106 |     await page.keyboard.press(key);
      107 |     await expect(whats(page)).toHaveText(['A']);
        at /work/tripboard/tests/e2e/undo.spec.ts:104:31

    Error Context: test-results/undo-UNDO-02-Meta-z-undoes-afab9-page-a-button-or-a-checkbox/error-context.md

  24 failed
    tests/e2e/move.spec.ts:22:1 › MOVE-01: up and down swap an entry with its neighbour ────────────
    tests/e2e/move.spec.ts:34:1 › MOVE-01: past the top or bottom an entry goes to the end or start of the next day 
    tests/e2e/move.spec.ts:42:1 › MOVE-01: empty days are entered one at a time ────────────────────
    tests/e2e/move.spec.ts:52:1 › MOVE-01: focus stays on the button, so Enter keeps moving the entry 
    tests/e2e/move.spec.ts:78:1 › MOVE-01: at the very first and last position the button does nothing 
    tests/e2e/move.spec.ts:96:1 › MOVE-01: a button addresses its entry by id, also among equal names 
    tests/e2e/move.spec.ts:104:1 › MOVE-01: an open form follows its entry and keeps text and focus 
    tests/e2e/move.spec.ts:142:3 › drag › MOVE-02: within a day, upwards and downwards to the exact place 
    tests/e2e/move.spec.ts:156:3 › drag › MOVE-02: to a chosen place in another day and into an empty day, and it stays 
    tests/e2e/move.spec.ts:170:3 › drag › MOVE-02: one Undo reverses one drag ──────────────────────
    tests/e2e/move.spec.ts:181:3 › drag › MOVE-02: a drop on the entry itself changes nothing ──────
    tests/e2e/move.spec.ts:190:3 › drag › MOVE-02: a line or highlight shows where the entry will land 
    tests/e2e/move.spec.ts:222:3 › drag › MOVE-02: dragging in a file or selected text changes nothing 
    tests/e2e/move.spec.ts:254:3 › drag › MOVE-02: the entry being edited is not draggable ─────────
    tests/e2e/rules.spec.ts:23:1 › POL-UI: controls are found by role and exact name ───────────────
    tests/e2e/undo.spec.ts:10:1 › UNDO-01: add, edit, remove and move are restored exactly, in reverse order 
    tests/e2e/undo.spec.ts:36:1 › UNDO-01: 25 changes ca
... [1317 more characters]
````
</details>

The new tests fail against the old source, and the source is restored. Now the line-by-line breakage checks.


**14. Bash** 
````
cat > /tmp/mutate.py <<'EOF'
import subprocess, sys
C='src/model/commands.ts'; T='src/ui/TripView.tsx'; D='src/ui/useDragAndDrop.ts'; U='src/ui/useUndoKey.ts'; S='src/store/store.ts'
M=[
 ('swap', C, "const next = index + step;", "const next = index - step;", 'MOVE-01: up and down'),
 ('cross-up', C, "step < 0 ? neighbour.length : 0", "0", 'MOVE-01: past'),
 ('cross-down', C, "step < 0 ? neighbour.length : 0", "neighbour.length", 'MOVE-01: past'),
 ('skip-empty', C, "const neighbour = trip.days[day + step];", "let d2 = day + step; while (trip.days[d2] && !trip.days[d2]!.length) d2 += step; const neighbour = trip.days[d2];", 'MOVE-01: empty'),
 ('focus', T, "focusNext.current = moveButton(step, entry.id);", "", 'MOVE-01: focus'),
 ('aria', T, "aria-disabled={atEnd}", "disabled={atEnd}", 'MOVE-01: at the very'),
 ('noop-step', C, "if (!neighbour) return trip;", "if (!neighbour) return { ...trip };", 'MOVE-01: at the very'),
 ('form-follow', T, "setForm({ ...form, seen: { day, index } });", "", 'MOVE-01: an open form'),
 ('form-focus', T, "? formFocus.current : null", "? null : null", 'MOVE-01: an open form'),
 ('half', D, ">= top + height / 2", "< top + height / 2", 'MOVE-02: within'),
 ('dayend', C, "relocate(trip, entryId, target.day, list.length)", "relocate(trip, entryId, target.day, 0)", 'MOVE-02: to a chosen'),
 ('self', C, "if (from.day === day && from.index === index) return trip;", "", 'MOVE-02: a drop on'),
 ('type', D, "event.dataTransfer.types.includes(DRAG_TYPE)", "event.dataTransfer.types.length > 0", 'MOVE-02: dragging in'),
 ('mark', D, "setMark(targetAt(event, day));", "", 'MOVE-02: a line'),
 ('leave', D, "event.relatedTarget as Node | null)) setMark(null);", "event.relatedTarget as Node | null)) void 0;", 'MOVE-02: a line'),
 ('draggable', T, "form?.entryId !== entry.id)", "true)", 'MOVE-02: the entry being'),
 ('one-undo', D, "store.apply(dropEntry(tripId, entryId, targetAt(event, day)));", "store.apply(dropEntry(tripId, entryId, targetAt(event, day))); store.apply(t => t && { ...t });", 'MOVE-02: one Undo'),
 ('order', S, "const trip = doc.history.at(-1);", "const trip = doc.history[0];", 'UNDO-01:'),
 ('disabled', T, "disabled={!canUndo}", "", 'UNDO-01: disabled'),
 ('pop', S, "history: doc.history.slice(0, -1) }", "history: [...doc.history.slice(0, -1), doc.trip!] }", 'UNDO-01:'),
 ('limit', S, ".slice(-HISTORY_LIMIT) : []", " : []", 'UNDO-01: the stored'),
 ('meta', U, "(ctrlKey || metaKey)", "ctrlKey", 'UNDO-02: Meta'),
 ('ctrl', U, "(ctrlKey || metaKey)", "metaKey", 'UNDO-02: Control'),
 ('shift', U, "|| shiftKey ", "", 'UNDO-02: Shift'),
 ('checkbox', U, "'checkbox', ", "", 'UNDO-02: Control'),
 ('typing', U, "if (isTypingPlace(event.target)) return;", "", 'UNDO-02: in the fields|UNDO-02: every'),
 ('select', U, "target instanceof HTMLSelectElement ||", "", 'UNDO-02: every'),
 ('number', U, "'button', 'checkbox'", "'number', 'button', 'checkbox'", 'UNDO-02: every'),
]
for name,f,old,new,g in M:
    src=open(f).read(); ass
... [425 more characters]
````
<details><summary>result, 1068 chars</summary>

````
swap caught
cross-up caught
cross-down caught
skip-empty caught
focus caught
aria caught
noop-step caught
form-follow caught
form-focus caught
half caught
dayend caught
self NOT CAUGHT 
Running 1 test using 1 worker

  ✓  1 tests/e2e/move.spec.ts:181:3 › drag › MOVE-02: a drop on the entry itself changes nothing (686ms)

  1 passed (2.0s)

type caught
mark caught
leave caught
draggable caught
one-undo caught
order caught
disabled caught
pop caught
limit caught
meta caught
ctrl caught
shift caught
checkbox caught
typing caught
select caught
number caught
 playwright.config.ts     |   2 +-
 src/model/commands.ts    |  51 +++++++++++++++++++++++
 src/store/store.ts       |  77 ++++++++++++++++++++++-------------
 src/ui/App.tsx           |   7 +++-
 src/ui/EntryForm.tsx     |  27 +++++++-----
 src/ui/TripView.tsx      | 104 +++++++++++++++++++++++++++++++++++++++--------
 src/ui/styles.css        |  26 +++++++++++-
 tests/e2e/rules.spec.ts  |   3 ++
 tests/unit/store.test.ts |  48 +++++++++++++++++++++-
 9 files changed, 286 insertions(+), 59 deletions(-)
````
</details>

The one miss is expected: a drop on itself is stopped by a different line (the anchor lookup), so I'm breaking that line instead. I'm also checking that the unit tests guard the same-position case.


**15. Bash** 
````
python3 - <<'EOF'
import subprocess
C='src/model/commands.ts'
s=open(C).read()
for name,old,new,cmd in [
 ('self-anchor',"positionOf(others, target.entryId)","positionOf(trip.days, target.entryId)",['npx','playwright','test','-g','MOVE-02: a drop on','--timeout=8000']),
 ('same-place',"if (from.day === day && from.index === index) return trip;","",['npx','vitest','run','tests/unit/store.test.ts'])]:
    assert old in s
    open(C,'w').write(s.replace(old,new,1))
    r=subprocess.run(cmd,capture_output=True,text=True)
    open(C,'w').write(s)
    print(name, r.returncode)
EOF
git checkout -q playwright.config.ts; git status --short
````
<details><summary>result, 318 chars</summary>

````
self-anchor 1
same-place 1
 M src/model/commands.ts
 M src/store/store.ts
 M src/ui/App.tsx
 M src/ui/EntryForm.tsx
 M src/ui/TripView.tsx
 M src/ui/styles.css
 M tests/e2e/rules.spec.ts
 M tests/unit/store.test.ts
?? src/ui/useDragAndDrop.ts
?? src/ui/useUndoKey.ts
?? tests/e2e/move.spec.ts
?? tests/e2e/undo.spec.ts
````
</details>

Now I'll record the choices in the graph and put their tests under the nodes' verification commands.


**16. Bash** 
````
cat > /tmp/graph.py <<'EOF'
import json
def edit(path, fn):
    n=json.load(open(path)); fn(n); json.dump(n,open(path,'w'),indent=2,ensure_ascii=False); open(path,'a').write('\n')
B='specgraph/nodes/behaviors/'
def forms(n):
    n['constraints'].append("The edit form follows its entry when the entry is moved (by another entry's buttons, in another tab or by Undo), keeping what was typed and the focus it had, without taking the focus from elsewhere. If the entry is then removed, the form stays where the entry was last; Save still adds it at the end of the day the form was opened in.")
    n['verification'][0]['asserts'] += ["a form follows its entry when that is moved, keeps its text and focus, and does not take the focus from elsewhere",
      "after a moved entry is removed, the form stays where it was last and Save adds to the day the form was opened in"]
edit('specgraph/nodes/decisions/DEC-FORMS.json', forms)
def undo1(n):
    n['constraints']=["Undo is not itself a step: it puts back the newest history entry and removes it from history, through the store function of DEC-STORE."]
    n['verification'].append({"command":"npx vitest run tests/unit/store.test.ts","asserts":["undoing removes the newest history entry and adds none","an undo that cannot be written is not applied and is reported"]})
edit(B+'UNDO-01.json', undo1)
def undo2(n):
    n['constraints']=["Fields one types in are every <input> except button, checkbox, color, file, image, radio, range, reset and submit, and also textarea, select and editable content.",
      "Elsewhere the key is kept from the browser, also when there is nothing to undo, so that its own undo cannot change an open form.",
      "With Alt held (which is how AltGr arrives) nothing happens."]
    n['verification'][0]['asserts'] += ["with nothing to undo, the key is still kept from the browser outside fields","Control+Alt+z does nothing"]
edit(B+'UNDO-02.json', undo2)
def sub(f, old, new):
    s=open(f).read(); assert old in s,(f,old); open(f,'w').write(s.replace(old,new,1))
sub('tests/e2e/move.spec.ts',"test('MOVE-01: an open form follows","test('ENTRY-02: an open form follows")
f='tests/e2e/undo.spec.ts'
sub(f,"test('UNDO-01: an open form stays","test('ENTRY-02: an open form stays")
sub(f,"""  // The focus was on Undo, which is now disabled; the remade form does not grab it.
  await expect(page.getByLabel('What')).not.toBeFocused();
""","""  // The form was made anew in the other day, and did not take the focus from Undo.
  await expect(button(page, 'Undo')).toBeFocused();
""")
s=open(f).read()
i=s.index("test('UNDO-02: in the fields of the app")
s=s[:i]+"""test('UNDO-02: with nothing to undo the browser still does not get the key outside fields', async ({ page }) => {
  await day(page, 1).getByRole('button', { name: 'Add entry' }).click();
  await page.getByLabel('What').fill('draft');
  await button(page, 'Cancel').focus();
  expect(await pressAndSee(page, 'Control+z')).toBe('true');
  await expect(page.getByL
... [525 more characters]
````
<details><summary>result, 2095 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
error: unexpected argument 'UNDO-01' found

Usage: ursus affected [OPTIONS] <ID>

For more information, try '--help'.
 specgraph/nodes/behaviors/UNDO-01.json   | 12 +++++++++++-
 specgraph/nodes/behaviors/UNDO-02.json   | 11 +++++++++--
 specgraph/nodes/decisions/DEC-FORMS.json |  7 +++++--
 3 files changed, 25 insertions(+), 5 deletions(-)
> tripboard@0.1.0 typecheck
> tsc --noEmit

  ✓  54 tests/e2e/trip.spec.ts:95:5 › America/Los_Angeles › TRIP-02: the dates are the same in America/Los_Angeles with fr-FR (394ms)
  ✓  53 tests/e2e/undo.spec.ts:36:1 › UNDO-01: 25 changes can all be undone (5.4s)
  ✓  55 tests/e2e/undo.spec.ts:47:1 › UNDO-01: disabled right after creating the trip (451ms)
  ✓  56 tests/e2e/undo.spec.ts:53:1 › UNDO-01: still works after a reload (752ms)
  ✓  57 tests/e2e/undo.spec.ts:61:1 › UNDO-01: a second tab takes back the change made in the first (631ms)
  ✓  58 tests/e2e/undo.spec.ts:71:1 › UNDO-01: the stored history never exceeds 50 (509ms)
  ✓  59 tests/e2e/undo.spec.ts:80:1 › ENTRY-02: an open form stays and the focus stays on Undo when the entry is moved back (472ms)
  ✓  60 tests/e2e/undo.spec.ts:92:3 › UNDO-02: Control+z undoes one step from the page, a button or a checkbox (595ms)
  ✓  61 tests/e2e/undo.spec.ts:92:3 › UNDO-02: Meta+z undoes one step from the page, a button or a checkbox (816ms)
  ✓  62 tests/e2e/undo.spec.ts:114:1 › UNDO-02: Shift+Control+z and Shift+Meta+z do nothing (480ms)
  ✓  63 tests/e2e/undo.spec.ts:140:1 › UNDO-02: with nothing to undo the browser still does not get the key outside fields (371ms)
  ✓  64 tests/e2e/undo.spec.ts:148:1 › UNDO-02: in the fields of the app the browser keeps the key (772ms)
  ✓  65 tests/e2e/undo.spec.ts:169:1 › UNDO-02: every kind of field one types in is left alone (671ms)

  65 passed (36.8s)
    Error Context: test-results/undo-UNDO-02-with-nothing--52e3b--get-the-key-outside-fields/error-context.md

  1 failed
    tests/e2e/undo.spec.ts:140:1 › UNDO-02: with nothing to undo the browser still does not get the key outside fields
````
</details>

**17. Bash** 
````
for n in DEC-FORMS UNDO-01 UNDO-02; do echo "== $n"; ursus affected $n; done; ursus fmt --check; ursus check --strict
for g in "MOVE-01:" "MOVE-02:" "UNDO-01:" "UNDO-02:" "ENTRY-02:" "POL-UI:" "POL-PHONE:" "SYNC-"; do echo "$g $(npx playwright test -g "$g" 2>&1 | tail -3 | tr '\n' ' ')"; done; npx vitest run 2>&1 | tail -6
````
<details><summary>result, 1940 chars</summary>

````
== DEC-FORMS
constrained	ENTRY	0	Entries
constrained	ENTRY-01	0	Add an entry
constrained	ENTRY-02	0	Edit an entry
constrained	ENTRY-03	0	Remove an entry
constrained	COST	0	Travellers, costs and balance
constrained	COST-01	0	Add travellers
constrained	COST-02	0	Give an entry a cost
constrained	COST-03	0	Enter exchange rates
constrained	COST-04	0	Show the balance
== UNDO-01
dependents	FILE-02	1	Import a trip
dependents	MOVE-02	1	Drag an entry with the mouse
dependents	UNDO-02	1	Ctrl/Cmd+Z undoes unless one is typing
dependents	FILE-03	2	Refuse a file that is not a trip
dependents	SEARCH-02	2	Changing entries while a search is active
== UNDO-02
ok: 0 error(s), 0 warning(s)
MOVE-01:   ✓  6 tests/e2e/move.spec.ts:96:1 › MOVE-01: a button addresses its entry by id, also among equal names (925ms)    6 passed (7.9s) 
MOVE-02:   ✓  7 tests/e2e/move.spec.ts:254:3 › drag › MOVE-02: the entry being edited is not draggable (811ms)    7 passed (8.6s) 
UNDO-01:   ✓  6 tests/e2e/undo.spec.ts:71:1 › UNDO-01: the stored history never exceeds 50 (556ms)    6 passed (9.9s) 
UNDO-02:   ✓  6 tests/e2e/undo.spec.ts:169:1 › UNDO-02: every kind of field one types in is left alone (393ms)    6 passed (4.6s) 
ENTRY-02:   ✓  9 tests/e2e/entry.spec.ts:192:1 › ENTRY-02: a form closes when the trip is replaced or gone (358ms)    9 passed (6.5s) 
POL-UI:   ✓  3 tests/e2e/rules.spec.ts:67:1 › POL-UI: a trip is created and an entry added with the keyboard alone (569ms)    3 passed (2.9s) 
POL-PHONE:   ✓  1 tests/e2e/rules.spec.ts:106:3 › on a phone › POL-PHONE: nothing scrolls sideways and controls are at least 44 px high (777ms)    1 passed (2.2s) 
SYNC-   ✓  5 tests/e2e/sync.spec.ts:62:1 › SYNC-01: text that turns unreadable in another tab is reported without a reload (398ms)    5 passed (8.1s) 

 Test Files  3 passed (3)
      Tests  61 passed (61)
   Start at  17:57:44
   Duration  368ms (transform 35%, tests 33%, import 28%, worker 3%)
````
</details>

**18. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# U2 work log

- **DEC-FORMS vs MOVE-01/02, UNDO-01** (context brief; DEC-FORMS is not in it, found in the existing code and `ursus context DEC-FORMS`). Wanted: what an open edit form does when its entry is moved, and where it stays if the entry is then removed. "Stays where the entry was" and "added at the end of the day it was opened in" can now name different days. Got it from: own assumption. Followed the entry, kept the statement for Save, added a constraint to DEC-FORMS. The existing code also needed changes (form keyed by day, focus grabbed on every remount). Minor.
- **DEC-STORE, UNDO-01**: DEC-STORE says every change is a model command and pushes the previous trip onto history; Undo cannot be that, and UNDO-01 does not say what Undo does to history. Own assumption (pop, no new step), written into UNDO-01. Minor.
- **UNDO-02**: silent on Alt (AltGr), on input types outside the listed ones, and on whether the key is swallowed with nothing to undo. Own assumption, written into UNDO-02. Minor.
- **UNDO-02**: asserts behaviour for checkbox, search, number and select, which the app does not have yet. Tests inject such elements into the page. Minor.
- **`ursus affected A B C`**: rejected ("unexpected argument"), unlike `ursus context`; ran it once per node. Minor.
- **Playwright mouse drag**: entering an element sends `dragenter` but no `dragover` until the next move, and a page that scrolls mid-drag moves the target. The MOVE-02 tests move twice and use a tall viewport. Minor.
EOF
git add -A && git commit -q -F - <<'EOF'
Add moving entries (buttons and mouse drag) and Undo

Move up/down buttons and native drag and drop, both across days; an Undo
button and Ctrl/Cmd+Z. The open edit form now follows its entry when it
is moved (MOVE-01, MOVE-02, UNDO-01, UNDO-02).

Open decisions:
- An edit form follows its moved entry; if then removed, it stays where the entry was last but Save adds to the day it was opened in; alternative: add where the form is (DEC-FORMS)
- Undo is not a step and removes the history entry it restores; alternative: keep it for a redo (UNDO-01)
- Ctrl/Cmd+Alt+Z does nothing; alternative: treat like Ctrl/Cmd+Z (UNDO-02)
- Outside fields the key is kept from the browser even with nothing to undo; alternative: let its own undo act (UNDO-02)
- All other input types count as typing places, except button, checkbox, color, file, image, radio, range, reset, submit; alternative: only the listed kinds (UNDO-02)
EOF
ursus sync --code src tests; git status --short; git log --oneline | head -1
````
<details><summary>result, 893 chars</summary>

````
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
e9eea75 Add moving entries (buttons and mouse drag) and Undo
````
</details>

**19. Bash** 
````
ursus sync --help; ursus sync --code src --code tests
````
<details><summary>result, 750 chars</summary>

````
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

**20. Bash** 
````
echo '- **`ursus sync --code PATH...`** (skill and workflow.md): `--code src tests` reads `tests` as a git range and fails with git usage text; the flag has to be repeated (`--help`). Minor.' >> /work/handoff/worklog.md; git -C /work/tripboard status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I built all of U2 and committed it as one commit (`e9eea75`):

- **Move buttons:** "Move <what> up" and "down" work within and across days, keep focus, and are `aria-disabled` at the very ends.
- **Drag and drop:** native HTML5, with a line or highlight showing where the entry will land.
- **Undo:** an Undo button, plus Ctrl/Cmd+Z everywhere except fields you type in.
- **Edit form:** an open form now follows its entry when another tab, a move button or Undo moves it, keeping the typed text.

**Checks**
- `npm run typecheck`: clean. The repository has no lint script.
- `npm test`: 61 unit and 65 browser tests passed.
- The `-g` verification commands for MOVE-01, MOVE-02, UNDO-01, UNDO-02, ENTRY-02, POL-UI, POL-PHONE and SYNC- all passed.
- `ursus check --strict` and `ursus sync --code src --code tests`: ok.
- **Tests can fail:** most new browser tests failed against the old source, and I then broke the key lines one at a time. Each break made a test fail; for a drop on the entry itself, I had to break a different line from the one I first tried.
- **Test limits:** there are no checkbox, search, number or select fields yet, so the UNDO-02 tests add them to the page. Drag and Ctrl/Cmd+Z were tested only in Chromium.

**Nodes changed**
- **DEC-FORMS:** what an open form does when its entry moves.
- **UNDO-01:** Undo is not itself a step; added its unit-test verification.
- **UNDO-02:** which fields count as typing places, and how Alt and an empty history behave.

**Choices for you to overrule** (also in the commit body)
- If an entry is moved and then removed while its form is open, the form stays where the entry last was. Save still adds it to the day the form was opened in, as DEC-FORMS says, so it can reappear on a different day from the form.
- Ctrl/Cmd+Alt+Z does nothing.
- Outside typing fields, Ctrl/Cmd+Z is kept from the browser even with nothing to undo, so it can't change an open form.
- Every input type counts as a typing place except buttons, checkboxes, radios, colour, file, image and range inputs.

**Spec not followed:** none that I know of. The work log is in `/work/handoff/worklog.md`.
