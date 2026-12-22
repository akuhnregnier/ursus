# 2 / build-U4


**1. Bash** 
````
cd /work/tripboard; cat .claude/skills/ursus-implement/SKILL.md; git log --oneline; git status --short; ls -a . handoff ../handoff src src/* tests/*; cat package.json
````
<details><summary>result, 5162 chars</summary>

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
... [2662 more characters]
````
</details>

**2. Bash** 
````
cd /work/tripboard/src; cat ui/App.tsx ui/TripView.tsx ui/EntryForm.tsx ui/Travellers.tsx ui/useDragAndDrop.ts ui/useUndoKey.ts
````
<details><summary>result, 19932 chars</summary>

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
import { useLayoutEffect, useRef, useState } from 'react';
import type { FocusEvent } from 'react';
import { addEntry, entryCostError, moveEntry, removeEntry, saveEntry } from '../model/commands';
import type { EntryFields } from '../model/commands';
import { costFormOf, formatCost } from '../model/cost';
import { addDays, formatDate } from '../model/dates';
import type { Entry, Trip } from '../model/trip';
import type { Store } from '../store/store';
import { Balance } from './Balance';
import { EntryForm, WHAT_ID } from './EntryForm';
import { ExchangeRates } from './ExchangeRates';
import { Travellers } from './Travellers';
import { useDragAndDrop } from './useDragAndDrop';
import { useUndoKey } from './useUndoKey';

/** The one open entry form. Its values live here, so that they survive changes to the list. */
interface OpenForm {
  /** The day the form was opened in. */
  day: number;
  /** null for the add form. */
  entryId: string | null;
  /** Where the edited entry was when it was last there; it may since have been moved. */
  seen: { day: number; index: number };
  initial: EntryFields;
  fields: EntryFields;
}

const addButton = (day: number) => `add-${day}`;
const editButton = (entryId: string) => `edit-${entryId}`;
const moveButton = (step: -1 | 1, entryId: string) => `move${step}-${entryId}`;

interface Props {
  trip: Trip;
  canUndo: boolean;
  store: Store;
}

export function TripView({ trip, canUndo, store }: Props) {
  const [form, setForm] = useState<OpenForm | null>(null);
  /** Id of the control to focus once it is rendered. */
  const focusNext = useRef<string | null>(null);
  const formRef = useRef<HTMLFo
... [17432 more characters]
````
</details>

**3. Bash** 
````
cd /work/tripboard/src; cat model/commands.ts model/trip.ts store/store.ts ui/styles.css ui/ExchangeRates.tsx
````
<details><summary>result, 19561 chars</summary>

````
/**
 * Pure changes to a trip. Each addresses days by index and entries by id, and returns the very
 * same object when there is nothing to change (the store relies on that).
 */
import { FOREIGN_CURRENCIES } from './balance';
import { costChanged, readCost, sameCost } from './cost';
import type { CostForm, CostReading } from './cost';
import { isDate } from './dates';
import { MAX_DAYS, newId } from './trip';
import type { Entry, ForeignCurrency, Trip } from './trip';

export type Command = (trip: Trip | null) => Trip | null;

/** What the entry form holds. */
export interface EntryFields {
  what: string;
  time: string;
  note: string;
  cost: CostForm;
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

/** Adds nothing if the cost is refused: see `entryCostError`. */
function withNewEntry(trip: Trip, day: number, fields: EntryFields): Trip {
  const reading = readCost(fields.cost, trip.travellers);
  if (!trip.days[day] || 'error' in reading) return trip;
  const { what, time, note } = trimmed(fields);
  const entry: Entry = { id: newId(), what, time, note, cost: reading.cost };
  return { ...trip, days: trip.days.map((list, i) => (i === day ? [...list, entry] : list)) };
}

export function addEntry(tripId: string, day: number, fields: EntryFields): Command {
  return (trip) => (trip?.id === tripId ? withNewEntry(trip, day, fields) : trip);
}

const findEntry = (trip: Trip, entryId: string | null) =>
  trip.days.flat().find((e) => e.id === entryId);

/*
... [17061 more characters]
````
</details>

**4. Bash** 
````
cd /work/tripboard/tests; cat e2e/helpers.ts e2e/rules.spec.ts e2e/move.spec.ts; head -60 unit/store.test.ts; cat unit/architecture.test.ts; cat ../playwright.config.ts
````
<details><summary>result, 24769 chars</summary>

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

/** The open entry form; the trip view has other forms too. */
export const entryForm = (page: Page) => page.locator('form').filter({ has: page.getByLabel('What') });

export const dayRegions = (page: Page) => page.getByRole('region', { name: /^Day \d+$/ });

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

export async function addTraveller(page: Page, name: string) {
  await page.getByLabel('Traveller name').fill(name);
  await button(page, 'Add traveller').click();
  await expect(page.getByRole('region', { name: 'Travellers' }).getByText(name, { exact: true })).toBeVisible();
}
import { expect, test } from '@playwright/test';
import type { Locator, Page } from '@playwright/test';
import { addEntry, addTraveller, button, createTrip, day } from './helpers';

test('FND-APP: the app is served from a sub-folder and refers to its assets relatively', async ({ page, baseURL }) => {
  expect(new URL(baseURL!).pathname).toBe('/some/folder/');
  const requests: string[] = [];
  
... [22269 more characters]
````
</details>

**5. Bash** 
````
cd /work/tripboard; ls specgraph specgraph/nodes; for n in PACK PACK-01 SEARCH-02 SEARCH-01; do cat specgraph/nodes/$n*; done; cat /opt/ursus/docs/workflow.md; ls /opt/ursus/docs; cat .claude/skills/ursus-author/SKILL.md; git log -1 --format=%B; cat src/ui/CreateTripForm.tsx src/ui/Balance.tsx src/model/balance.ts | head -150; cat src/store/document.ts src/model/validate.ts
````
<details><summary>result, 24528 chars</summary>

````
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
cat: 'specgraph/nodes/PACK*': No such file or directory
cat: 'specgraph/nodes/PACK-01*': No such file or directory
cat: 'specgraph/nodes/SEARCH-02*': No such file or directory
cat: 'specgraph/nodes/SEARCH-01*': No such file or directory
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on eve
... [22028 more characters]
````
</details>

**6. Bash** 
````
cd /work/tripboard; ursus search print search packing item 2>&1 | head -30; cat specgraph/nodes/behaviors/{PACK,SEARCH,PRINT}*.json; ursus check --strict; cat scripts/serve.mjs | head -5; cat .gitignore; ls /work/handoff
````
<details><summary>result, 6774 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "PACK-01",
  "type": "behavior",
  "title": "Add packing items",
  "expectation": "In the region \"Packing list\", entering \"Item\" and pressing \"Add item\" (or Enter) appends the thing to the list, unticked, and clears the field.",
  "verification": [
    {
      "command": "npx playwright test -g \"PACK-01:\"",
      "asserts": [
        "items keep the order added and survive reload",
        "a blank item is refused",
        "an item already on the list, ignoring capitals and outer spaces, is refused with `<item> is already on the list`",
        "Undo removes it"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "TRIP-01"
    ],
    "implements": [
      "DOM-TRIP"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "PACK-02",
  "type": "behavior",
  "title": "Tick items off",
  "expectation": "Each item has a checkbox named after it; a line in the region says how many are packed, such as `2 of 5 packed`.",
  "verification": [
    {
      "command": "npx playwright test -g \"PACK-02:\"",
      "asserts": [
        "ticking and unticking change the count",
        "with no items it says `0 of 0 packed`",
        "ticks survive reload",
        "Undo reverses one tick"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "PACK-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "PACK-03",
  "type": "behavior",
  "title": "Add a template list",
  "expectation": "The buttons \"City\", \"Beach\" and \"Hiking\" append, with one click, the items of that template which are not on the list yet.",
  "verification": [
    {
      "command": "npx playwright test -g \"PACK-03:\"",
      "asserts": [
        "each template adds exactly its items, in order",
        "an item already there (ignoring capitals) is not added again and keeps its tick",
        "clicking a template twice changes nothing the second time and adds no undo step",
        "City then Beach lists Passport once",
        "one Undo removes everything one click added"
      ]
    }
  ],
  "constraints": [
    "City: Passport, Phone charger, Comfortable shoes, Day bag, Umbrella, Water bottle.",
    "Beach: Passport, Phone charger, Swimsuit, Beach towel, Sunscreen, Sunglasses, Flip-flops, Water bottle.",
    "Hiking: Passport, Phone charger, Hiking boots, Rain jacket, Warm layer, Water bottle, Snacks, First aid kit, Map."
  ],
  "links": {
    
... [4274 more characters]
````
</details>

**7. Bash** 
````
cd /work/tripboard; cat > src/model/templates.ts <<'EOF'
/** The ready-made packing lists (PACK-03). */
export const TEMPLATES = {
  City: ['Passport', 'Phone charger', 'Comfortable shoes', 'Day bag', 'Umbrella', 'Water bottle'],
  Beach: [
    'Passport',
    'Phone charger',
    'Swimsuit',
    'Beach towel',
    'Sunscreen',
    'Sunglasses',
    'Flip-flops',
    'Water bottle',
  ],
  Hiking: [
    'Passport',
    'Phone charger',
    'Hiking boots',
    'Rain jacket',
    'Warm layer',
    'Water bottle',
    'Snacks',
    'First aid kit',
    'Map',
  ],
} as const;

export type TemplateName = keyof typeof TEMPLATES;
EOF
cat > src/model/search.ts <<'EOF'
/** Which entries a search shows (SEARCH-01). */
import type { Entry } from './trip';

// A Greek sigma lowercases differently at the end of a word.
const fold = (text: string) => text.toLowerCase().replaceAll('ς', 'σ');

/** Whether What or Note contains the text, ignoring capitals; blank text matches everything. */
export function matches(entry: Pick<Entry, 'what' | 'note'>, search: string): boolean {
  const wanted = fold(search.trim());
  return fold(entry.what).includes(wanted) || fold(entry.note).includes(wanted);
}
EOF
python3 - <<'EOF'
def sub(f, a, b, n=1):
    s=open(f).read(); assert s.count(a)==n,(f,a,s.count(a)); open(f,'w').write(s.replace(a,b))
f='src/model/commands.ts'
sub(f,"import { isDate } from './dates';\n","import { isDate } from './dates';\nimport { TEMPLATES } from './templates';\nimport type { TemplateName } from './templates';\n")
sub(f,"""function withNewEntry(trip: Trip, day: number, fields: EntryFields): Trip {""","""function withNewEntry(trip: Trip, day: number, fields: EntryFields, id: string): Trip {""")
sub(f,"const entry: Entry = { id: newId(), what,","const entry: Entry = { id, what,")
sub(f,"""export function addEntry(tripId: string, day: number, fields: EntryFields): Command {
  return (trip) => (trip?.id === tripId ? withNewEntry(trip, day, fields) : trip);
}""","""export function addEntry(
  tripId: string,
  day: number,
  fields: EntryFields,
  id = newId(),
): Command {
  return (trip) => (trip?.id === tripId ? withNewEntry(trip, day, fields, id) : trip);
}""")
sub(f,""" * form's contents are added at the end of `day`.
 */""",""" * form's contents are added at the end of `day`, as the entry `addedId`.
 */""")
sub(f,"""  fields: EntryFields,
): Command {
  return (trip) => {
    if (trip?.id !== tripId) return trip;
    const current""","""  fields: EntryFields,
  addedId = newId(),
): Command {
  return (trip) => {
    if (trip?.id !== tripId) return trip;
    const current""")
sub(f,"if (!current) return withNewEntry(trip, day, fields);","if (!current) return withNewEntry(trip, day, fields, addedId);")

s=open(f).read()
i=s.index('/** One place up (-1) or down (1); past')
j=s.index('export function dropEntry')
s=s[:i]+"""/**
 * Where a move button takes an entry: up (-1) before the previous shown entry of its day, down (1)
 * after the next one; w
... [28617 more characters]
````
<details><summary>result, 2496 chars</summary>

````
> tripboard@0.1.0 typecheck
> tsc --noEmit

    Locator: locator('section[aria-labelledby^="day-"]').first().locator('.what:visible')
    Timeout: 5000ms
    - Expected  - 1
    + Received  + 1

      Array [
        "Visit école",
    -   "Lunch",
    +   "Lunch12:34",
      ]

    Call log:
      - Expect "toHaveText" locator('section[aria-labelledby^="day-"]').first().locator('.what:visible') with timeout 5000ms
      - waiting for locator('section[aria-labelledby^="day-"]').first().locator('.what:visible')
        14 × locator resolved to 2 elements


      15 |     } else {
      16 |       await expect(region).toBeVisible();
    > 17 |       await expect(region.locator('.what:visible')).toHaveText(names);
         |                                                     ^
      18 |     }
      19 |   }
      20 | }
        at expectShown (/work/tripboard/tests/e2e/search.spec.ts:17:53)
        at /work/tripboard/tests/e2e/search.spec.ts:37:3

    Error Context: test-results/search-SEARCH-01-What-and--4dd1a-apitalisation-and-only-they/error-context.md

  2) tests/e2e/search.spec.ts:142:1 › SEARCH-02: saving an entry that does not match empties the search 

    Error: expect(locator).toBeFocused() failed

    Locator:  getByRole('button', { name: 'Edit Swim', exact: true })
    Expected: focused
    Received: inactive
    Timeout:  5000ms

    Call log:
      - Expect "toBeFocused" getByRole('button', { name: 'Edit Swim', exact: true }) with timeout 5000ms
      - waiting for getByRole('button', { name: 'Edit Swim', exact: true })
        14 × locator resolved to <button type="button" aria-label="Edit Swim" id="edit-mxz0yfo5-2jczwd0a">Edit</button>
           - unexpected value "inactive"


      151 |   await expect(field(page)).toHaveValue('');
      152 |   await expectShown(page, ['Walk', 'Walk back', 'Swim'], [], []);
    > 153 |   await expect(button(page, 'Edit Swim')).toBeFocused();
          |                                           ^
      154 |
      155 |   // Edited, matching, then not.
      156 |   await field(page).fill('walk');
        at /work/tripboard/tests/e2e/search.spec.ts:153:43

    Error Context: test-results/search-SEARCH-02-saving-an-9ea42-ot-match-empties-the-search/error-context.md

  2 failed
    tests/e2e/search.spec.ts:32:1 › SEARCH-01: What and Note match in any capitalisation, and only they 
    tests/e2e/search.spec.ts:142:1 › SEARCH-02: saving an entry that does not match empties the search 
  110 passed (54.6s)
````
</details>

Both new browser tests that failed had wrong expectations (the entry title includes its time, and focus after adding goes to "Add entry"). I'm fixing the tests and rerunning.


**8. Bash** 
````
cd /work/tripboard; python3 - <<'EOF'
def sub(f, a, b, n=1):
    s=open(f).read(); assert s.count(a)==n,(f,a,s.count(a)); open(f,'w').write(s.replace(a,b))
f='tests/e2e/search.spec.ts'
sub(f,"'12:34', 'near the ÉCOLE'","'', 'near the ÉCOLE'")
sub(f,"""  await addTraveller(page, 'Zed');
  await button(page, 'Edit Museum').click();""","""  await addTraveller(page, 'Zed');
  await button(page, 'Edit Museum').click();
  await page.getByLabel('Time').fill('12:34');""")
sub(f,"await expect(button(page, 'Edit Swim')).toBeFocused();","await expect(day(page, 1).getByRole('button', { name: 'Add entry' })).toBeFocused();")
EOF
npm run typecheck >/dev/null && npm test 2>&1 | tail -30
````
<details><summary>result, 2984 chars</summary>

````
  ✓   85 tests/e2e/sync.spec.ts:25:1 › SYNC-01: a tab that missed the storage event keeps the stored entry (538ms)
  ✓   86 tests/e2e/trip.spec.ts:33:3 › TRIP-01: a missing date is refused with a message (371ms)
  ✓   88 tests/e2e/trip.spec.ts:33:3 › TRIP-01: 0 days is refused with a message (396ms)
  ✓   87 tests/e2e/sync.spec.ts:37:1 › SYNC-01: the stored document has the stated shape and at most 50 history entries (549ms)
  ✓   89 tests/e2e/trip.spec.ts:33:3 › TRIP-01: 61 days is refused with a message (379ms)
  ✓   90 tests/e2e/sync.spec.ts:48:1 › SYNC-01: unreadable stored text is preserved and reported before anything is written (668ms)
  ✓   91 tests/e2e/trip.spec.ts:33:3 › TRIP-01: 1.5 days is refused with a message (488ms)
  ✓   93 tests/e2e/trip.spec.ts:33:3 › TRIP-01: empty days is refused with a message (393ms)
  ✓   92 tests/e2e/sync.spec.ts:62:1 › SYNC-01: text that turns unreadable in another tab is reported without a reload (630ms)
  ✓   94 tests/e2e/trip.spec.ts:49:3 › TRIP-01: 1 days are accepted (415ms)
  ✓   96 tests/e2e/trip.spec.ts:49:3 › TRIP-01: 60 days are accepted (353ms)
  ✓   97 tests/e2e/trip.spec.ts:55:1 › TRIP-01: a trip stored meanwhile is not replaced (460ms)
  ✓   95 tests/e2e/undo.spec.ts:10:1 › UNDO-01: add, edit, remove and move are restored exactly, in reverse order (1.2s)
  ✓   98 tests/e2e/trip.spec.ts:72:1 › TRIP-02: one region per day with its date (358ms)
  ✓  100 tests/e2e/trip.spec.ts:95:5 › Pacific/Auckland › TRIP-02: the dates are the same in Pacific/Auckland with de-DE (341ms)
  ✓  101 tests/e2e/trip.spec.ts:95:5 › America/Los_Angeles › TRIP-02: the dates are the same in America/Los_Angeles with fr-FR (312ms)
  ✓   99 tests/e2e/undo.spec.ts:36:1 › UNDO-01: 25 changes can all be undone (4.7s)
  ✓  102 tests/e2e/undo.spec.ts:47:1 › UNDO-01: disabled right after creating the trip (463ms)
  ✓  103 tests/e2e/undo.spec.ts:53:1 › UNDO-01: still works after a reload (663ms)
  ✓  104 tests/e2e/undo.spec.ts:61:1 › UNDO-01: a second tab takes back the change made in the first (663ms)
  ✓  105 tests/e2e/undo.spec.ts:71:1 › UNDO-01: the stored history never exceeds 50 (727ms)
  ✓  106 tests/e2e/undo.spec.ts:80:1 › ENTRY-02: an open form stays and the focus stays on Undo when the entry is moved back (597ms)
  ✓  107 tests/e2e/undo.spec.ts:92:3 › UNDO-02: Control+z undoes one step from the page, a button or a checkbox (836ms)
  ✓  108 tests/e2e/undo.spec.ts:92:3 › UNDO-02: Meta+z undoes one step from the page, a button or a
... [484 more characters]
````
</details>

All 112 browser tests pass. Next, the skill's check that the tests actually catch breakage: I'm breaking each stated property in turn and confirming a test fails.


**9. Bash** 
````
cd /work/tripboard; cat > /tmp/mutate.py <<'EOF'
import subprocess,sys
C='src/model/commands.ts'; T='src/ui/TripView.tsx'; P='src/ui/Packing.tsx'; S='src/model/search.ts'
M=[
 ('PACK-01 order', C,"packing: [...trip.packing, { id, name: name.trim(), packed: false }]","packing: [{ id, name: name.trim(), packed: false }, ...trip.packing]",'PACK-01:'),
 ('PACK-01 blank', C,"if (!wanted) return 'Please enter an item';","",'PACK-01:'),
 ('PACK-01 capitals', C,"name.trim().toLowerCase();","name.trim();",'PACK-0[13]:'),
 ('PACK-01 clear', P,"setName('');","{}",'PACK-01:'),
 ('PACK-02 count', P,"filter((i) => i.packed)","filter(() => true)",'PACK-02:'),
 ('PACK-02 untick', C,"{ ...i, packed } : i","{ ...i, packed: true } : i",'PACK-02:'),
 ('PACK-03 noop', C,"return added.length ? { ...trip, packing: [...trip.packing, ...added] } : trip;","return { ...trip, packing: [...trip.packing, ...added] };",'PACK-03:'),
 ('PACK-03 keep', C,".filter((name) => !itemError(trip, name))","",'PACK-03:'),
 ('S1 note', S,"|| fold(entry.note).includes(wanted)","",'SEARCH-01:'),
 ('S1 caps', S,"text.toLowerCase().replaceAll","text.replaceAll",'SEARCH-01:'),
 ('S1 trim', S,"fold(search.trim())","fold(search)",'SEARCH-01:'),
 ('S1 days', T,"search.trim() !== '' && !holdsForm && !entries.some(isShown)","false",'SEARCH-01:'),
 ('S1 message', T,"{nothingFound && ","{false && ",'SEARCH-01:'),
 ('S1 print', 'src/ui/styles.css',"@media screen {","@media all {",'SEARCH-01:'),
 ('S2 up/down', T,"moveEntry(trip.id, entry.id, step, isShown)","moveEntry(trip.id, entry.id, step)",'SEARCH-02:'),
 ('S2 disabled', T,"moveTarget(trip, entry.id, step, isShown)","moveTarget(trip, entry.id, step)",'SEARCH-02:'),
 ('S2 next day start', C,"step < 0 ? neighbour.length : 0","neighbour.length",'SEARCH-02:'),
 ('S2 drop end', C,"relocate(trip, entryId, target.day, list.length)","relocate(trip, entryId, target.day, 0)",'SEARCH-02:'),
 ('S2 clear', T,"setSearch('');","{}",'SEARCH-02:'),
 ('S2 keep entry', T,"entry.id === form?.entryId || matches","matches",'SEARCH-02:'),
 ('S2 keep day', T,"!holdsForm && ","",'SEARCH-02:'),
 ('S2 focus', T,"document.getElementById(SEARCH_ID)?.focus();","",'SEARCH-02:'),
]
for name,f,a,b,g in M:
    s=open(f).read(); assert a in s,name
    open(f,'w').write(s.replace(a,b,1))
    try: r=subprocess.run(['npx','playwright','test','-g',g],capture_output=True,text=True)
    finally: open(f,'w').write(s)
    print(name,'caught' if r.returncode else 'SURVIVED',[l for l in r.stdout.splitlines() if ' failed' in l or ' passed' in l],flush=True)
EOF
timeout 590 python3 -I /tmp/mutate.py; git status --short
````
<details><summary>result, 2528 chars</summary>

````
PACK-01 order caught ['    Error: expect(locator).toHaveText(expected) failed', '  1 failed', '  2 passed (9.0s)']
PACK-01 blank caught ['    Error: expect(locator).toHaveText(expected) failed', '  1 failed', '  2 passed (8.9s)']
PACK-01 capitals caught ['    Error: expect(locator).toHaveText(expected) failed', '    Error: expect(locator).toHaveText(expected) failed', '  2 failed', '  7 passed (17.1s)']
PACK-01 clear caught ['    Error: expect(locator).toHaveValue(expected) failed', '  1 failed', '  2 passed (9.0s)']
PACK-02 count caught ['    Error: expect(locator).toHaveText(expected) failed', '    Error: expect(locator).toHaveText(expected) failed', '  2 failed']
PACK-02 untick caught ['  1 failed', '  1 passed (3.8s)']
PACK-03 noop caught ['  1 failed', '  5 passed (5.0s)']
PACK-03 keep caught ['    Error: expect(locator).toHaveText(expected) failed', '    Error: expect(locator).toHaveText(expected) failed', '    Error: expect(locator).toHaveText(expected) failed', '  3 failed', '  3 passed (21.1s)']
S1 note caught ['    Error: expect(locator).toHaveText(expected) failed', '  1 failed', '  3 passed (9.2s)']
S1 caps caught ['    Error: expect(locator).toHaveText(expected) failed', '  1 failed', '  3 passed (9.5s)']
S1 trim caught ['    Error: expect(locator).toBeVisible() failed', '  1 failed', '  3 passed (9.6s)']
S1 days caught []
S1 message caught []
S1 print caught ['    Error: expect(locator).toBeVisible() failed', '  1 failed', '  3 passed (8.8s)']
S2 up/down caught ['  1 failed', '  5 passed (8.7s)']
S2 disabled caught ['    Error: expect(locator).toHaveAttribute(expected) failed', '  1 failed', '  5 passed (13.8s)']
S2 next day start SURVIVED ['  6 passed (8.1s)']
S2 drop end caught ['    Error: expect(locator).toHaveText(expected) failed', '  1 failed', '  5 passed (13.8s)']
S2 clear caught ['    Error: expect(locator).toHaveValue(expected) failed', '    Error: expect(locator).toHaveValue(expected) failed', '  2 failed', '  4 passed (18.7s)']
S2 keep entry caught ['    Error: expect(locator).toBeVisible() failed', '  2 failed', '  4 passed (43.8s)']
S2 keep day caught []
S2 focus caught ['    Error: expect(locator).toBeFocused() failed', '    Error: expect(locator).toBeFocused() failed', '  2 failed', '  4 passed (18.3s)']
 M src/model/commands.ts
 M src/ui/TripView.tsx
 M src/ui/styles.css
 M tests/e2e/rules.spec.ts
?? src/model/search.ts
?? src/model/templates.ts
?? src/ui/Packing.tsx
?? tests/e2e/packing.spec.ts
?? tests/e2e/search.spec.ts
?
... [28 more characters]
````
</details>

Three mutations didn't compile, so they show nothing, and one survived: no search test moves an entry down into a day that already has entries. I'm fixing both.


**10. Bash** 
````
cd /work/tripboard; python3 - <<'EOF'
def sub(f, a, b, n=1):
    s=open(f).read(); assert s.count(a)==n,(f,a,s.count(a)); open(f,'w').write(s.replace(a,b))
f='tests/e2e/search.spec.ts'
sub(f,"""  await expect(button(page, 'Move b up')).toHaveAttribute('aria-disabled', 'false');
""","""  await expect(button(page, 'Move b up')).toHaveAttribute('aria-disabled', 'false');

  // Down into a day with entries: before all of them, the hidden ones too.
  await button(page, 'Move a down').click();
  expect(await storedNames(page)).toEqual([['x1', 'h1', 'c'], ['h2', 'h3', 'h4'], ['a', 'b']]);
  await button(page, 'Move c down').click();
  expect(await storedNames(page)).toEqual([['x1', 'h1'], ['c', 'h2', 'h3', 'h4'], ['a', 'b']]);
""")
s=open('/tmp/mutate.py').read()
a=s.index("M=[");b=s.index("]\nfor name")
s=s[:a]+"""M=[
 ('S1 days', T,"!holdsForm && !entries.some(isShown)","!holdsForm && entries.length < 0",'SEARCH-01:'),
 ('S1 message', T,"{nothingFound && ","{nothingFound && trip.days.length < 0 && ",'SEARCH-01:'),
 ('S2 keep day', T,"!holdsForm && !entries","(!holdsForm || holdsForm) && !entries",'SEARCH-02:'),
 ('S2 next day start', C,"step < 0 ? neighbour.length : 0","neighbour.length",'SEARCH-02:'),
"""+s[b:]
open('/tmp/mutate.py','w').write(s)
EOF
timeout 590 python3 -I /tmp/mutate.py
echo --- base; git stash push -q src && git stash list; npx playwright test -g "PACK-|SEARCH-|POL-" --global-timeout=400000 --timeout=4000 --workers=4 2>&1 | tail -30; git stash pop -q; git status --short
````
<details><summary>result, 905 chars</summary>

````
S1 days caught ['    Error: expect(locator).toBeHidden() failed', '    Error: expect(locator).toBeHidden() failed', '  2 failed', '  2 passed (14.7s)']
S1 message caught ['    Error: expect(locator).toBeVisible() failed', '    Error: expect(locator).toBeVisible() failed', '  2 failed', '  2 passed (14.7s)']
S2 keep day caught ['    Error: expect(locator).toBeVisible() failed', '  1 failed', '  5 passed (11.9s)']
S2 next day start caught ['  1 failed', '  5 passed (8.3s)']
--- base
stash@{0}: WIP on main: 338bde2 Add travellers, entry costs, exchange rates and the balance
Error: Process from config.webServer was not able to start. Exit code: 2

 M src/model/commands.ts
 M src/ui/TripView.tsx
 M src/ui/styles.css
 M tests/e2e/rules.spec.ts
?? src/model/search.ts
?? src/model/templates.ts
?? src/ui/Packing.tsx
?? tests/e2e/packing.spec.ts
?? tests/e2e/search.spec.ts
?? tests/unit/packing.test.ts
````
</details>

**11. Bash** 
````
cd /work/tripboard; git stash push -q -u -- src && npx playwright test -g "PACK-|SEARCH-|POL-" --global-timeout=400000 --timeout=4000 --workers=4 2>&1 | grep -E "✓|passed|failed|webServer" | head -40; git stash pop -q; git status --short; git stash list
````
<details><summary>result, 326 chars</summary>

````
Error: Process from config.webServer was not able to start. Exit code: 2
 M src/model/commands.ts
 M src/ui/TripView.tsx
 M src/ui/styles.css
 M tests/e2e/rules.spec.ts
?? src/model/search.ts
?? src/model/templates.ts
?? src/ui/Packing.tsx
?? tests/e2e/packing.spec.ts
?? tests/e2e/search.spec.ts
?? tests/unit/packing.test.ts
````
</details>

**12. Bash** 
````
cd /work/tripboard; git stash push -q -u -- src tests/unit && npx playwright test -g "PACK-|SEARCH-|POL-" --global-timeout=400000 --timeout=4000 --workers=4 2>&1 | grep -E "✓|passed|failed|webServer|✘" | head -40; git stash pop -q; git status --short; git stash list
````
<details><summary>result, 3183 chars</summary>

````
  ✘   2 tests/e2e/rules.spec.ts:23:1 › POL-UI: controls are found by role and exact name (4.0s)
  ✘   1 tests/e2e/packing.spec.ts:23:1 › PACK-01: items are appended unticked, in order, and survive reload (4.0s)
  ✘   3 tests/e2e/search.spec.ts:32:1 › SEARCH-01: What and Note match in any capitalisation, and only they (4.0s)
  ✘   4 tests/e2e/packing.spec.ts:36:1 › PACK-01: a blank item and one already there are refused (4.0s)
  ✘   5 tests/e2e/rules.spec.ts:67:1 › POL-UI: markup in a name is shown literally (4.0s)
  ✘   6 tests/e2e/search.spec.ts:58:1 › SEARCH-01: the message quotes the typed text, also with no entries (4.1s)
  ✓   8 tests/e2e/rules.spec.ts:93:1 › POL-UI: a trip is created and an entry added with the keyboard alone (865ms)
  ✘   7 tests/e2e/packing.spec.ts:54:1 › PACK-01: Undo removes the added item (4.0s)
  ✘   9 tests/e2e/search.spec.ts:64:1 › SEARCH-01: the other regions are unaffected (4.0s)
  ✘  10 tests/e2e/rules.spec.ts:134:3 › on a phone › POL-PHONE: nothing scrolls sideways and controls are at least 44 px high (4.0s)
  ✘  11 tests/e2e/packing.spec.ts:61:1 › PACK-02: ticking and unticking change the count and survive reload (4.0s)
  ✘  12 tests/e2e/search.spec.ts:84:1 › SEARCH-01: what a search hides on screen is still there in print (4.0s)
  ✘  13 tests/e2e/packing.spec.ts:77:1 › PACK-02: Undo reverses one tick (4.0s)
  ✘  14 tests/e2e/search.spec.ts:93:1 › SEARCH-02: up and down move relative to the shown entries (4.0s)
  ✘  15 tests/e2e/packing.spec.ts:89:3 › PACK-03: City adds exactly its items, in order, and one Undo removes them (4.0s)
  ✘  16 tests/e2e/search.spec.ts:136:3 › drag › SEARCH-02: a drop is relative to the shown entry, elsewhere in a day at its end (4.0s)
  ✘  17 tests/e2e/packing.spec.ts:89:3 › PACK-03: Beach adds exactly its items, in order, and one Undo removes them (4.0s)
  ✘  18 tests/e2e/search.spec.ts:149:1 › SEARCH-02: saving an entry that does not match empties the search (4.0s)
  ✘  19 tests/e2e/packing.spec.ts:89:3 › PACK-03: Hiking adds exactly its items, in order, and one Undo removes them (4.0s)
  ✘  20 tests/e2e/search.spec.ts:175:1 › SEARCH-02: an entry removed elsewhere and saved again empties the search if it does not match (4.0s)
  ✘  21 tests/e2e/packing.spec.ts:98:1 › PACK-03: an item already there is not added again and keeps its tick (4.0s)
  ✘  22 tests/e2e/search.spec.ts:189:1 › SEARCH-02: the entry or day with an open form stays visible (4.0s)
  ✘  23 tests/e2e/packing.spec.ts:106:1 › PA
... [683 more characters]
````
</details>

Every new test fails without the source (the one pass is an older keyboard test I didn't change), and every mutation that compiled is now caught. Next I'm recording my choices in the graph.


**13. Bash** 
````
cd /work/tripboard; python3 -I - <<'EOF'
import json
def edit(i, constraints=(), asserts=()):
    p=f'specgraph/nodes/behaviors/{i}.json'; d=json.load(open(p))
    if constraints: d.setdefault('constraints',[]).extend(constraints)
    d['verification'][0]['asserts'].extend(asserts)
    open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
edit('PACK-01',
 ["A blank item is refused with `Please enter an item`; `<item>` in the other message is the text as typed, without its outer spaces."],
 ["the button and Enter both append the item unticked and clear the field","a blank item says `Please enter an item`, and the other message quotes the typed text trimmed"])
edit('SEARCH-01',
 ["`<text>` in the message is the typed text without its outer spaces."])
edit('SEARCH-02',
 ["An entry that stays visible because its form is open counts as shown when others are moved.",
  "When the control that would get the focus is hidden by the search (after Cancel, or removing the last match of a day), the focus goes to \"Search trip\"."],
 ["hidden entries keep their order among themselves, and a move button with no place to go is aria-disabled",
  "an entry kept visible by its open form counts as shown when another is moved",
  "after Cancel or Remove hides the control to be focused, the focus is on the search field"])
EOF
python3 - <<'EOF'
f='tests/e2e/search.spec.ts'
s=open(f).read()
a="test.describe('drag', () => {"
s=s.replace(a,"""test('SEARCH-02: an entry kept visible by its open form counts as shown', async ({ page }) => {
  await addAll(page, ['k1', 'other', 'k2']);
  await button(page, 'Edit other').click();
  await field(page).fill('k');
  await button(page, 'Move k2 up').click();
  expect(await storedNames(page)).toEqual([['k1', 'k2', 'other'], [], []]);
});

"""+a)
open(f,'w').write(s)
EOF
ursus fmt; ursus check --strict; ursus fmt --check; for n in PACK-01 SEARCH-01 SEARCH-02; do echo "== $n"; ursus affected $n; done
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# U4 work log

- PACK-01: no message given for a blank item, though POL-UI wants refused input explained. Wanted the text in the node. Own assumption (`Please enter an item`, like the traveller one); written into PACK-01. Minor.
- PACK-01 / SEARCH-01: `<item>` and `<text>` don't say whether they are the trimmed typed text or (for PACK) the stored name. Own assumption: typed text, trimmed; written into both. Minor.
- SEARCH-02: silent on where focus goes when the search hides the control the app would focus (Cancel, Remove), and on whether an entry visible only through its open form counts as shown for moves. Own assumption; written into SEARCH-02. Minor.
EOF
npm run typecheck && npm test 2>&1 | grep -E "passed|failed|Test Files|Tests" 
````
<details><summary>result, 419 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
== PACK-01
dependents	PACK-02	1	Tick items off
dependents	PACK-03	1	Add a template list
dependents	PRINT-01	2	Print the trip
== SEARCH-01
dependents	PRINT-01	1	Print the trip
dependents	SEARCH-02	1	Changing entries while a search is active
== SEARCH-02

> tripboard@0.1.0 typecheck
> tsc --noEmit

 Test Files  5 passed (5)
      Tests  75 passed (75)
  113 passed (54.4s)
````
</details>

**14. Bash** 
````
cd /work/tripboard; git add -A; git status --short; git commit -q -F - <<'EOF'
Add the packing list and search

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
EOF
ursus sync --code src; git status --short; git log --oneline | head -1
````
<details><summary>result, 469 chars</summary>

````
M  specgraph/nodes/behaviors/PACK-01.json
M  specgraph/nodes/behaviors/SEARCH-01.json
M  specgraph/nodes/behaviors/SEARCH-02.json
M  src/model/commands.ts
A  src/model/search.ts
A  src/model/templates.ts
A  src/ui/Packing.tsx
M  src/ui/TripView.tsx
M  src/ui/styles.css
A  tests/e2e/packing.spec.ts
M  tests/e2e/rules.spec.ts
A  tests/e2e/search.spec.ts
A  tests/unit/packing.test.ts
ok: 0 of 1 change(s) break the spec/code rule
2651377 Add the packing list and search
````
</details>

I added the packing list (adding items, ticking them off, the City, Beach and Hiking templates) and trip search, including moving and editing entries while a search is active. It's committed as one commit (`2651377`).

**Checks**
- `npm run typecheck` passes.
- `npm test` passes: 75 unit tests and 113 browser tests. There is no separate lint script.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync --code src` are all ok.
- With the new source removed, 24 of the 25 selected tests failed. The one that passed is an older keyboard test I didn't change.
- I also broke the stated properties one at a time. One break went unnoticed (moving down into a day that already has entries), so I added a test that now catches it.

**Nodes changed**
I added constraints or asserts to `PACK-01`, `SEARCH-01` and `SEARCH-02`. The other nodes that `ursus affected` listed needed no change.

**Choices the spec left open, for you to overrule if you like**
- A blank item says `Please enter an item`.
- The "already on the list" and "Nothing found" messages quote what you typed, without outer spaces.
- An entry that's visible only because its form is open counts as shown when you move other entries.
- If a search hides the button that would get focus (after Cancel or Remove), focus goes to "Search trip".

**Not followed**
Nothing in the brief. `PRINT-01` isn't part of this unit, so printing during a search still includes the "Nothing found" message. That node will need to hide it.

The work log is in `/work/handoff/worklog.md`.
