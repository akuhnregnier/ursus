# 1 / build-U3


**1. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md && ls -a . .claude/skills /opt/ursus/docs /work/handoff; git log --oneline | head; cat CLAUDE.md README.md package.json 2>/dev/null; git ls-files
````
<details><summary>result, 7279 chars</summary>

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
... [4779 more characters]
````
</details>

**2. Bash** 
````
cd /work/tripboard/src && cat types.ts changes.ts store.ts validate.ts ids.ts search.ts dates.ts styles.css main.tsx
````
<details><summary>result, 14618 chars</summary>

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
// Pure change functions for store.commit. Returning the given trip means "nothing to write".
import type { Entry, Trip } from './types';

export type EntryFields = Pick<Entry, 'title' | 'time' | 'note'>;

export function createTrip(name: string, firstDay: string, dayCount: number) {
  return (trip: Trip | null): Trip =>
    trip ?? {
      name,
      firstDay,
      days: Array.from({ length: dayCount }, () => []),
      travellers: [],
      rates: {},
      packing: [],
    };
}

/** Name, first day and day count never change within a trip, so a different key is another trip. */
export function tripKey(trip: Trip): string {
  return JSON.stringify([trip.name, trip.firstDay, trip.days.length]);
}

export function addEntry(key: string, dayIndex: number, entry: Entry) {
  return (trip: Trip | null): Trip | null => {
    if (!trip || tripKey(trip) !== key) return trip;
    return { ...trip, days: trip.days.map((day, i) => (i === dayIndex ? [...day, entry] : day)) };
  };
}

export function editEntry(key: string, id: string, fields: EntryFields) {
  return (trip: Trip | null): Trip | null => {
    if (!trip || tripKey(trip) !== key) return trip;
    const old = trip.days.flat().find((entry) => entry.id === id);
    if (!old || (old.title === fields.title && old.time === fields.time && old.note === fields.note)) {
      return trip;
    }
    return {
      ...trip,
      days: trip.days.map((day) => day.map((entry) => (entry.id === id ? { ...entry, ...fields } : entry))),
    };
  };
}

export function removeEntry(id: string) {
  return (trip: Trip | null): Trip | null => {
    if (!trip || !trip.days.some((day) => day.some((entry) => entry.id === id))) return trip;
    return { ...trip, days: trip.days.map((day) => day.filter((entry) => entry.id !== id)) };
  };
}

/** A place in a day: next to the entry `id`, or (null) at the end of the day. */
export type Anchor = { id: string; after: boolean } | null;

function sameOrder(a: Entry[][],
... [12118 more characters]
````
</details>

**3. Bash** 
````
cd /work/tripboard/src/ui && cat *.tsx *.ts
````
<details><summary>result, 17612 chars</summary>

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
    
... [15112 more characters]
````
</details>

**4. Bash** 
````
cd /work/tripboard/tests && cat e2e/helpers.ts e2e/entry.spec.ts e2e/phone.spec.ts; head -60 e2e/undo.spec.ts; head -30 unit/store.test.ts; cat ../playwright.config.ts ../vitest.config.ts ../tsconfig.json ../.gitignore
````
<details><summary>result, 14683 chars</summary>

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
  await expect(page.locator('form')).toHaveCount(0);
}

export const stored = (page: Page) => page.evaluate(() => JSON.parse(localStorage.getItem('tripboard')!));

/** Keeps this page's view stale: it never hears about other tabs' writes. */
export const deafen = (page: Page) =>
  page.addInitScript(() => window.addEventListener('storage', (e) => e.stopImmediatePropagation(), true));
import { expect, test } from '@playwright/test';
import { addEntry, button, day, entries, field, start, stored, time, titles } from './helpers';

test('ENTRY-01: entries appear in the order added, each in its own day', async ({ page }) => {
  await start(page);
  await addEntry(page, 1, 'Dinner', '19:00');
  await addEntry(page, 1, 'Breakfast', '08:00');
  await addEntry(page, 2, 'Hike');
  await expect(titles(page, 1)).toHaveText(['Dinner', 'Breakfast']);
  await expect(titles(page, 2)).toHaveText(['Hike']);
  await expect(entries(page, 3)).toHaveCount(0);
});

test('ENTRY
... [12183 more characters]
````
</details>

**5. Bash** 
````
cd /opt/ursus/docs && cat workflow.md constraints.md; cat minimalism.md | sed -n '/Executable verification/,+60p'; cat /work/tripboard/.claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 23011 chars</summary>

````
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
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only i
... [20511 more characters]
````
</details>

**6. Bash** 
````
ursus show API-FILE SAVE-04 SAVE-02 PHONE-01 SEARCH-01 UNDO-01 UNDO-02; ursus check --strict; ursus --help; cat specgraph/graph.json | head -50
````
<details><summary>result, 3197 chars</summary>

````
error: unexpected argument 'SAVE-04' found

Usage: ursus show [OPTIONS] <ID>

For more information, try '--help'.
ok: 0 error(s), 0 warning(s)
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
      "expectedType": "decis
... [697 more characters]
````
</details>

**7. Bash** 
````
grep -n "editEntry\|cost" tests/unit/*.ts | head -30; ursus show PHONE-01; for f in specgraph/nodes/behaviors/COST-03.json specgraph/nodes/policies/POL-UI.json specgraph/nodes/policies/POL-PHONE.json; do cat $f; done
````
<details><summary>result, 6335 chars</summary>

````
tests/unit/move.test.ts:5:const entry = (id: string) => ({ id, title: id, time: '', note: '', cost: null });
tests/unit/store.test.ts:2:import { addEntry, createTrip, editEntry, removeEntry, tripKey } from '../../src/changes';
tests/unit/store.test.ts:48:    other.commit(addEntry(key, 0, { id: 'a', title: 'A', time: '', note: '', cost: null }));
tests/unit/store.test.ts:49:    store.commit(addEntry(key, 0, { id: 'b', title: 'B', time: '', note: '', cost: null }));
tests/unit/store.test.ts:56:    store.commit(addEntry(key, 0, { id: 'a', title: 'A', time: '', note: '', cost: null }));
tests/unit/store.test.ts:59:    expect(store.commit(editEntry(key, 'a', { title: 'X', time: '', note: '' }))).toBe(true);
{
  "id": "PHONE-01",
  "type": "behavior",
  "title": "The whole app works on a 360px touch screen",
  "expectation": "On a 360 by 640 touch viewport one can create or import a trip and use every function by tapping.",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"PHONE-01:\"",
      "asserts": [
        "with hasTouch and isMobile, a full round (create, entry with cost, move across days by buttons, traveller, rate, packing, search, undo, export, import) works by tap",
        "document scrollWidth is at most 360 at every step, also with a 200-character unbroken title, name and item",
        "buttons, fields and checkbox rows are at least 40px high"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "PRINT-01",
      "FILE-02"
    ]
  }
}
--- links out:
depends_on	FILE-02	Import a trip after asking
depends_on	PRINT-01	Print the whole trip
--- linked from:
contains	PHONE	Phone use
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "COST-03",
  "type": "behavior",
  "title": "Enter exchange rates for the currencies in use",
  "expectation": "The region \"Exchange rates\" has one field named like \"USD in EUR\" for each non-EUR currency that some entry's cost uses; what one types there is saved at once as that currency's rate.",
  "constraints": [
    "Text input with inputmode=\"decimal\"; while focused it shows what was typed, otherwise the stored rate with a point and no trailing zeros",
    "Each input event commits the parsed value (or no rate, if not valid or empty) with a group unique to this stay in the field: from focus until blur or Enter; the alert for invalid text appears on blur or Enter"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"COST-03:\"",
      "assert
... [3835 more characters]
````
</details>

**8. Bash** 
````
cat > src/money.ts <<'EOF'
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
EOF
cat > src/balance.ts <<'EOF'
// DOM-MONEY: whole euro cents in BigInt, so that the balances always add up to zero.
import { FOREIGN_CURRENCIES, type ForeignCurrency } from './money';
import type { Cost, Trip } from './types';

const costs = (trip: Trip): Cost[] => trip.days.flat().flatMap((entry) => entry.cost ?? []);

/** The non-EUR currencies that some cost uses, in the order USD, GBP, CHF, JPY. */
export function currenciesInUse(trip: Trip): ForeignCurrency[] {
  const used = new Set(costs(trip).map((cost) => cost.currency));
  return FOREIGN_CURRENCIES.filter((currency) => used.has(currency));
}

export const missingRates = (trip: Trip): ForeignCurrency[] =>
  currenciesInUse(trip).filter((currency) => trip.rates[currency]
... [40611 more characters]
````
<details><summary>result, 6343 chars</summary>

````
> tripboard@1.0.0 typecheck
> tsc --noEmit


> tripboard@1.0.0 test:unit
> vitest run


 RUN  v5.1.2 /work/tripboard


 Test Files  4 passed (4)
      Tests  28 passed (28)
   Start at  16:11:07
   Duration  339ms (transform 60%, tests 26%, import 11%, worker 3%)


  57 failed
    tests/e2e/cost.spec.ts:75:1 › COST-02: a new entry and one without cost start with EUR, the first traveller and all ticks 
    tests/e2e/cost.spec.ts:240:1 › COST-02: one Undo takes back a saved cost ───────────────────────
    tests/e2e/entry.spec.ts:4:1 › ENTRY-01: entries appear in the order added, each in its own day ─
    tests/e2e/entry.spec.ts:14:1 › ENTRY-01: time and note are optional, shown when given, with line breaks 
    tests/e2e/entry.spec.ts:68:1 › ENTRY-01: only one form is open at a time ───────────────────────
    tests/e2e/entry.spec.ts:83:1 › ENTRY-02: the form holds the values; Save keeps position and id ─
    tests/e2e/entry.spec.ts:102:1 › ENTRY-02: emptying time or note removes it ─────────────────────
    tests/e2e/entry.spec.ts:113:1 › ENTRY-02: Cancel changes nothing ───────────────────────────────
    tests/e2e/entry.spec.ts:125:1 › ENTRY-03: removes only the clicked entry at once and focuses Add entry 
    tests/e2e/move.spec.ts:45:1 › MOVE-01: drag to the first, middle and last position of a day ────
    tests/e2e/move.spec.ts:58:1 › MOVE-01: drag into another day at a given place and into an empty day 
    tests/e2e/move.spec.ts:70:1 › MOVE-01: the landing place is marked while dragging ──────────────
    tests/e2e/move.spec.ts:94:1 › MOVE-01: a drop outside any day or at its own place changes nothing and adds no step 
    tests/e2e/move.spec.ts:106:1 › MOVE-01: one Undo takes a drag back ─────────────────────────────
    tests/e2e/move.spec.ts:116:1 › MOVE-01: dragged files and selected text are ignored ────────────
    tests/e2e/move.spec.ts:152:1 › MOVE-01: the entry being edited is not draggable and its text can be selected 
    tests/e2e/move.spec.ts:166:1 › MOVE-01: no dragging while a search is active ───────────────────
    tests/e2e/move.spec.ts:176:1 › MOVE-01: a touch or pen drag does not start ─────────────────────
    tests/e2e/move.spec.ts:189:1 › MOVE-02: up and down swap within a day ──────────────────────────
    tests/e2e/move.spec.ts:197:1 › MOVE-02: crossing to the neighbouring day in both directions, also into an empty one 
    tests/e2e/move.spec.ts:213:1 › MOVE-02: Enter keeps moving the same entry, across days too, and keeps
... [3843 more characters]
````
</details>

**9. Bash** 
````
npx playwright test tests/e2e/entry.spec.ts tests/e2e/trip.spec.ts:76 tests/e2e/search.spec.ts:35 2>&1 | grep -B3 -A14 "Error" | head -90
````
<details><summary>result, 2669 chars</summary>

````
  1) tests/e2e/entry.spec.ts:4:1 › ENTRY-01: entries appear in the order added, each in its own day 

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


       at helpers.ts:29
--
        at addEntry (/work/tripboard/tests/e2e/helpers.ts:29:38)
        at /work/tripboard/tests/e2e/entry.spec.ts:6:3

    Error Context: test-results/entry-ENTRY-01-entries-app-fe479-r-added-each-in-its-own-day/error-context.md

  2) tests/e2e/entry.spec.ts:14:1 › ENTRY-01: time and note are optional, shown when given, with line breaks 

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


       at helpers.ts:29
--
        at addEntry (/work/tripboard/tests/e2e/helpers.ts:29:38)
        at /work/tripboard/tests/e2e/entry.spec.ts:16:3

    Error Context: test-results/entry-ENTRY-01-time-and-no-426f8-when-given-with-line-breaks/error-context.md

  3) tests/e2e/entry.spec.ts:68:1 › ENTRY-01: only one form is open at a time ──────────────────────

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


       at helpers.ts:29
--
        at addEntry (/work/tripboard/tests/e2e/helpers.ts:29:38)
        at /work/tripboard/tests/e2e/entry.spec.ts:70:3

    Error Context: test-results/entry-ENTRY-01-only-one-form-is-open-at-a-time/error-context.md

  4) tests/e2e/entry.spec.ts:83:1 › ENTRY-02: the form holds the values; Save keeps position and id 

    Error: expect(locator).toHaveCount(expected) failed

    Locator:  locator('form')
    Expected: 0
    Received: 1
    Timeout:  5000ms

    Call log:
      - Expect "toHaveCount" locator('form') with timeout 5000ms
      - waiting for locator('form')
        14 × locator resolved to 1 element
           - u
... [169 more characters]
````
</details>

The Travellers section adds a second form that is always on the page, and the existing tests counted every `form`. I'm narrowing them to the entry form.


**10. Bash** 
````
grep -n "'form\b\|('form\|form')\| form\b.*locator\|locator(.*form" tests/e2e/*.ts
````
<details><summary>result, 834 chars</summary>

````
tests/e2e/entry.spec.ts:74:  await expect(page.locator('form')).toHaveCount(1);
tests/e2e/entry.spec.ts:75:  await expect(day(page, 3).locator('form')).toHaveCount(1);
tests/e2e/entry.spec.ts:78:  await expect(page.locator('form')).toHaveCount(1);
tests/e2e/entry.spec.ts:91:  await expect(entries(page, 1).nth(1).locator('form')).toHaveCount(1);
tests/e2e/helpers.ts:29:  await expect(page.locator('form')).toHaveCount(0);
tests/e2e/save.spec.ts:68:    await expect(page.locator('form')).toHaveCount(0);
tests/e2e/save.spec.ts:93:    await expect(page.locator('form')).toHaveCount(0);
tests/e2e/save.spec.ts:143:    await expect(other.locator('form')).toHaveCount(0);
tests/e2e/undo.spec.ts:70:  await expect(page.locator('form')).toHaveCount(0);
tests/e2e/undo.spec.ts:83:  await expect(day(page, 1).locator('form')).toHaveCount(1);
````
</details>

**11. Bash** 
````
python3 - <<'EOF'
import re,glob
for f in glob.glob('tests/e2e/*.spec.ts')+['tests/e2e/helpers.ts']:
    s=open(f).read()
    if "locator('form')" not in s: continue
    s=re.sub(r"(\w+(?:\([^()]*(?:\([^()]*\))?[^()]*\))?(?:\.nth\(\d+\))?)\.locator\('form'\)", r"entryForms(\1)", s)
    if f.endswith('helpers.ts'):
        s=s.replace("export const stored","/** The entry form, not the forms that are always on the page. */\nexport const entryForms = (scope: Page | Locator) => scope.locator('form:has(textarea)');\n\nexport const stored")
    else:
        s=re.sub(r"import \{([^}]*)\} from './helpers';", lambda m: "import {%s, entryForms } from './helpers';"%m.group(1).rstrip().rstrip(','), s, count=1)
    open(f,'w').write(s)
EOF
grep -n "entryForms\|from './helpers'" tests/e2e/*.ts; npm run typecheck 2>&1 | tail -5; npm run test:e2e 2>&1 | grep -v "^ *$" | tail -60
````
<details><summary>result, 5305 chars</summary>

````
tests/e2e/cost.spec.ts:16:} from './helpers';
tests/e2e/entry.spec.ts:2:import { addEntry, button, day, entries, field, start, stored, time, titles, entryForms } from './helpers';
tests/e2e/entry.spec.ts:74:  await expect(entryForms(page)).toHaveCount(1);
tests/e2e/entry.spec.ts:75:  await expect(entryForms(day(page, 3))).toHaveCount(1);
tests/e2e/entry.spec.ts:78:  await expect(entryForms(page)).toHaveCount(1);
tests/e2e/entry.spec.ts:91:  await expect(entryForms(entries(page, 1).nth(1))).toHaveCount(1);
tests/e2e/helpers.ts:29:  await expect(entryForms(page)).toHaveCount(0);
tests/e2e/helpers.ts:33:export const entryForms = (scope: Page | Locator) => scope.locator('form:has(textarea)');
tests/e2e/move.spec.ts:2:import { addEntry, button, day, entries, field, start, stored, titles } from './helpers';
tests/e2e/phone.spec.ts:2:import { addEntry, addTravellers, button, day, field, region, select, start, tick } from './helpers';
tests/e2e/save.spec.ts:2:import { addEntry, button, createTrip, day, deafen, entries, field, start, stored, titles, entryForms } from './helpers';
tests/e2e/save.spec.ts:68:    await expect(entryForms(page)).toHaveCount(0);
tests/e2e/save.spec.ts:93:    await expect(entryForms(page)).toHaveCount(0);
tests/e2e/save.spec.ts:143:    await expect(entryForms(other)).toHaveCount(0);
tests/e2e/search.spec.ts:2:import { addEntry, button, day, entries, field, start, stored, titles } from './helpers';
tests/e2e/trip.spec.ts:2:import { button, createTrip, day, deafen, start, stored } from './helpers';
tests/e2e/undo.spec.ts:2:import { addEntry, button, createTrip, day, field, start, stored, time, titles, entryForms } from './helpers';
tests/e2e/undo.spec.ts:70:  await expect(entryForms(page)).toHaveCount(0);
tests/e2e/undo.spec.ts:83:  await expect(entryForms(day(page, 1))).toHaveCount(1);

> tripboard@1.0.0 typecheck
> tsc --noEmit

      - Expect "toHaveCount" getByRole('region') with timeout 5000ms
      - waiting for getByRole('region')
        14 × locator resolved to 63 elements
           - unexpected value "63"
      58 |     await button(page, 'Create trip').click();
      59 |     await expect(page.getByRole('heading', { level: 1 })).toHaveText('Alps');
    > 60 |     await expect(page.getByRole('region')).toHaveCount(count);
         |                                            ^
      61 |     await expect(button(page, 'Create trip')).toHaveCount(0);
      62 |     await expect(page.getByLabel('Trip name')).toHaveCount(0);
      63 
... [2805 more characters]
````
</details>

**12. Bash** 
````
grep -n "getByRole('region')" tests/e2e/*.ts
````
<details><summary>result, 326 chars</summary>

````
tests/e2e/search.spec.ts:18:  await expect(page.getByRole('region')).toHaveCount(3);
tests/e2e/trip.spec.ts:60:    await expect(page.getByRole('region')).toHaveCount(count);
tests/e2e/trip.spec.ts:73:  await expect(page.getByRole('region')).toHaveCount(2);
tests/e2e/trip.spec.ts:79:  const regions = page.getByRole('region');
````
</details>

**13. Bash** 
````
sed -i "s/page.getByRole('region')/dayRegions(page)/" tests/e2e/search.spec.ts tests/e2e/trip.spec.ts && sed -i "0,/} from '.\/helpers';/s//, dayRegions } from '.\/helpers';/" tests/e2e/search.spec.ts tests/e2e/trip.spec.ts && sed -i "s/ , dayRegions }/, dayRegions }/" tests/e2e/search.spec.ts tests/e2e/trip.spec.ts && sed -i "s/^export const button = /export const dayRegions = (page: Page) => page.getByRole('region', { name: \/^Day \/ });\nexport const button = /" tests/e2e/helpers.ts && npm run typecheck 2>&1 | tail -4 && npm run test:e2e 2>&1 | grep -v "^ *$" | tail -30
````
<details><summary>result, 3376 chars</summary>

````
> tripboard@1.0.0 typecheck
> tsc --noEmit

  ✓   78 tests/e2e/trip.spec.ts:39:3 › TRIP-01: 0 days is refused with an alert (390ms)
  ✓   74 tests/e2e/trip.spec.ts:14:1 › TRIP-01: a tab with an outdated form does not replace the trip of another tab (1.9s)
  ✓   79 tests/e2e/trip.spec.ts:39:3 › TRIP-01: 61 days is refused with an alert (442ms)
  ✓   80 tests/e2e/trip.spec.ts:39:3 › TRIP-01: 2.5 days is refused with an alert (369ms)
  ✓   81 tests/e2e/trip.spec.ts:39:3 › TRIP-01: no number of days is refused with an alert (413ms)
  ✓   82 tests/e2e/trip.spec.ts:53:3 › TRIP-01: 1 days are accepted and the trip view replaces the form (428ms)
  ✓   83 tests/e2e/trip.spec.ts:53:3 › TRIP-01: 60 days are accepted and the trip view replaces the form (348ms)
  ✓   84 tests/e2e/trip.spec.ts:67:1 › TRIP-01: Enter creates the trip (355ms)
  ✓   85 tests/e2e/trip.spec.ts:76:1 › TRIP-02: the name is the h1 and there is one region per day (453ms)
  ✓   86 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2027-01-31 in America/New_York (366ms)
  ✓   87 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2027-12-31 in America/New_York (377ms)
  ✓   88 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2028-02-28 in America/New_York (360ms)
  ✓   89 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2027-03-13 in America/New_York (405ms)
  ✓   90 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2027-04-03 in America/New_York (370ms)
  ✓   91 tests/e2e/trip.spec.ts:104:7 › Pacific/Auckland › TRIP-02: consecutive dates from 2027-01-31 in Pacific/Auckland (404ms)
  ✓   92 tests/e2e/trip.spec.ts:104:7 › Pacific/Auckland › TRIP-02: consecutive dates from 2027-12-31 in Pacific/Auckland (435ms)
  ✓   93 tests/e2e/trip.spec.ts:104:7 › Pacific/Auckland › TRIP-02: consecutive dates from 2028-02-28 in Pacific/Auckland (393ms)
  ✓   94 tests/e2e/trip.spec.ts:104:7 › Pacific/Auckland › TRIP-02: consecutive dates from 2027-03-13 in Pacific/Auckland (390ms)
  ✓   95 tests/e2e/trip.spec.ts:104:7 › Pacific/Auckland › TRIP-02: consecutive dates from 2027-04-03 in Pacific/Auckland (416ms)
  ✓   97 tests/e2e/undo.spec.ts:16:1 › UNDO-01: create, add, edit, remove and move are one step each (863ms)
  ✓   98 tests/e2e/undo.spec.ts:43:1 › UNDO-01: still works after a reload, and a change from another tab is undone too (933ms)
  ✓   99 tests/e2e
... [876 more characters]
````
</details>

All 105 e2e and 28 unit tests pass. Next I'll run the new tests against the old source, then mutate each stated property to check that the tests catch it.


**14. Bash** 
````
git stash push -q -- src && mv src/balance.ts src/money.ts src/costDraft.ts src/ui/Balance.tsx src/ui/CostFields.tsx src/ui/ExchangeRates.tsx src/ui/Travellers.tsx /tmp/ 2>&1; npx vite build >/dev/null && npx playwright test cost.spec phone.spec --timeout 4000 2>&1 | grep -E "passed|failed|✓" | grep -E "passed|failed$|✓"; mv /tmp/{balance,money,costDraft}.ts src/; mv /tmp/{Balance,CostFields,ExchangeRates,Travellers}.tsx src/ui/; git stash pop -q; git status --short
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
M=[
('src/changes.ts','[...trip.travellers, traveller]','[traveller, ...trip.travellers]','COST-01'),
('src/changes.ts','other.name.toLowerCase() === name','other.name === traveller.name','COST-01'),
('src/ui/Travellers.tsx','name: name.trim()','name','COST-01'),
('src/ui/Travellers.tsx','input.current?.focus();','','COST-01'),
('src/costDraft.ts','?? travellers[0])?.id','?? travellers.at(-1))?.id','COST-02'),
('src/costDraft.ts','tickedByDefault: !cost','tickedByDefault: true','COST-02'),
('src/costDraft.ts','draft.ticks.get(id) ?? draft.tickedByDefault','draft.ticks.get(id) ?? false','COST-02'),
('src/costDraft.ts',"cost?.currency ?? 'EUR'","cost?.currency ?? 'USD'",'COST-02'),
('src/money.ts','[.,]','[.]','COST-02'),
('src/money.ts',"currency === 'JPY' ? 0 : 2","currency === 'JPY' ? 2 : 2",'COST-02'),
('src/money.ts','value > 0 &&','value >= 0 &&','COST-02'),
('src/money.ts','10_000_000 * 10','100_000_000 * 10','COST-02'),
('src/money.ts','fraction.length > places','fraction.length > places + 1','COST-02'),
('src/costDraft.ts','if (!draft.amount.trim())','if (!draft.amount)','COST-02'),
('src/costDraft.ts',"if (!sharedBy.length) return","if (false) return",'COST-02'),
('src/changes.ts','sameCost(old.cost, fields.cost)','false','COST-02'),
('src/ui/TripView.tsx',"names(sharedBy).join(', ')","sharedBy.join(', ')",'COST-02'),
('src/ui/TripView.tsx',"travellerGone = !!latest && !knowsTravellers(latest, fields.cost);","",'COST-02'),
('src/money.ts',"['USD', 'GBP', 'CHF', 'JPY']","['GBP', 'USD', 'CHF', 'JPY']",'COST-0[35]'),
('src/money.ts',".replace(/\\.?0+$/, '')","",'COST-03'),
('src/money.ts','text, 6), 100_','text, 7), 1000_','COST-03'),
('src/money.ts','100_000_000_000)','1_000_000_000_000)','COST-03'),
('src/ui/ExchangeRates.tsx','?? undefined, group.current)','?? undefined)','COST-03'),
('src/ui/ExchangeRates.tsx','    group.current = null;\n','','COST-03'),
('src/ui/ExchangeRates.tsx',"e.key === 'Enter' && finish()","null",'COST-03'),
('src/ui/ExchangeRates.tsx',"if (!isInvalid(text)) setInvalid(false);","setInvalid(isInvalid(text));",'COST-03'),
('src/ui/ExchangeRates.tsx',"parseRate(text) ?? undefined","parseRate(text) ?? rate",'COST-03'),
('src/ui/ExchangeRates.tsx',"            setTyped(null);\n","",'COST-03'),
('src/ui/ExchangeRates.tsx','inputMode="decimal"','','COST-03'),
('src/money.ts',"cents > 0n ? '+'","cents > 0n ? ''",'COST-04'),
('src/ui/Balance.tsx','No travellers yet','Nobody','COST-04'),
('src/balance.ts','trip.day
... [1198 more characters]
````
<details><summary>result, 3217 chars</summary>

````
  ✓  22 tests/e2e/phone.spec.ts:15:1 › POL-PHONE: create, add, edit and remove by tap, no sideways scroll, controls 40px high (1.3s)
  ✓  23 tests/e2e/phone.spec.ts:37:1 › POL-PHONE: move, undo and search by tap, long search text wraps (921ms)
    Error: expect(locator).toContainText(expected) failed
  22 failed
  2 passed (55.4s)
 M src/changes.ts
 M src/styles.css
 M src/ui/EntryForm.tsx
 M src/ui/TripView.tsx
 M tests/e2e/entry.spec.ts
 M tests/e2e/helpers.ts
 M tests/e2e/phone.spec.ts
 M tests/e2e/save.spec.ts
 M tests/e2e/search.spec.ts
 M tests/e2e/trip.spec.ts
 M tests/e2e/undo.spec.ts
 M tests/unit/store.test.ts
?? src/balance.ts
?? src/costDraft.ts
?? src/money.ts
?? src/ui/Balance.tsx
?? src/ui/CostFields.tsx
?? src/ui/ExchangeRates.tsx
?? src/ui/Travellers.tsx
?? tests/e2e/cost.spec.ts
?? tests/unit/balance.test.ts
caught COST-01 src/changes.ts [...trip.travellers, traveller] -> [traveller, ...trip.travellers
caught COST-01 src/changes.ts other.name.toLowerCase() === name -> other.name === traveller.name
caught COST-01 src/ui/Travellers.tsx name: name.trim() -> name
caught COST-01 src/ui/Travellers.tsx input.current?.focus(); -> 
caught COST-02 src/costDraft.ts ?? travellers[0])?.id -> ?? travellers.at(-1))?.id
caught COST-02 src/costDraft.ts tickedByDefault: !cost -> tickedByDefault: true
caught COST-02 src/costDraft.ts draft.ticks.get(id) ?? draft.tickedByDef -> draft.ticks.get(id) ?? false
caught COST-02 src/costDraft.ts cost?.currency ?? 'EUR' -> cost?.currency ?? 'USD'
caught COST-02 src/money.ts [.,] -> [.]
caught COST-02 src/money.ts currency === 'JPY' ? 0 : 2 -> currency === 'JPY' ? 2 : 2
caught COST-02 src/money.ts value > 0 && -> value >= 0 &&
caught COST-02 src/money.ts 10_000_000 * 10 -> 100_000_000 * 10
caught COST-02 src/money.ts fraction.length > places -> fraction.length > places + 1
caught COST-02 src/costDraft.ts if (!draft.amount.trim()) -> if (!draft.amount)
caught COST-02 src/costDraft.ts if (!sharedBy.length) return -> if (false) return
caught COST-02 src/changes.ts sameCost(old.cost, fields.cost) -> false
caught COST-02 src/ui/TripView.tsx names(sharedBy).join(', ') -> sharedBy.join(', ')
caught COST-02 src/ui/TripView.tsx travellerGone = !!latest && !knowsTravel -> 
caught COST-0[35] src/money.ts ['USD', 'GBP', 'CHF', 'JPY'] -> ['GBP', 'USD', 'CHF', 'JPY']
caught COST-03 src/money.ts .replace(/\.?0+$/, '') -> 
caught COST-03 src/money.ts text, 6), 100_ -> text, 7), 1000_
caught COST-03 src/money.ts 100_000_000_000) -> 1_0
... [717 more characters]
````
</details>

**15. Bash** 
````
python3 - <<'EOF'
s=open('/tmp/mut.py').read()
s=s.replace("'?? undefined, group.current)','?? undefined)'","'?? undefined), group.current)','?? undefined))'")
a=s.index("M=[\n")+4; b=s.index("('src/ui/ExchangeRates.tsx','?? undefined")
s=s[:a]+s[b:]
open('/tmp/mut.py','w').write(s)
EOF
python3 /tmp/mut.py; git status --short | wc -l; git diff --stat
````
<details><summary>result, 1971 chars</summary>

````
caught COST-03 src/ui/ExchangeRates.tsx ?? undefined), group.current) -> ?? undefined))
caught COST-03 src/ui/ExchangeRates.tsx     group.current = null;
 -> 
caught COST-03 src/ui/ExchangeRates.tsx e.key === 'Enter' && finish() -> null
caught COST-03 src/ui/ExchangeRates.tsx if (!isInvalid(text)) setInvalid(false); -> setInvalid(isInvalid(text));
caught COST-03 src/ui/ExchangeRates.tsx parseRate(text) ?? undefined -> parseRate(text) ?? rate
caught COST-03 src/ui/ExchangeRates.tsx             setTyped(null);
 -> 
caught COST-03 src/ui/ExchangeRates.tsx inputMode="decimal" -> 
caught COST-04 src/money.ts cents > 0n ? '+' -> cents > 0n ? ''
caught COST-04 src/ui/Balance.tsx No travellers yet -> Nobody
caught COST-04 src/balance.ts trip.days.flat() -> trip.days.flat().slice(0, 1)
caught COST-05 src/ui/Balance.tsx .join(', ') -> .join(',')
caught COST-05 src/ui/Balance.tsx const cents = balances(trip); -> const cents = balances(trip) ?
caught unit src/balance.ts + 500_000n -> 
caught unit src/balance.ts ? 100n : 1n -> ? 1n : 1n
caught unit src/balance.ts BigInt(i) < cents % count -> BigInt(i) >= count - cents % c
caught unit src/balance.ts trip.travellers.filter((traveller) => co -> cost.sharedBy.map((id) => ({ i
caught unit src/balance.ts add(cost.paidBy, cents); -> if (cost.sharedBy.includes(cos
21
 src/changes.ts           | 54 +++++++++++++++++++++++++++++++++++++++++++-----
 src/styles.css           | 22 ++++++++++++++++++++
 src/ui/EntryForm.tsx     | 13 +++++++++---
 src/ui/TripView.tsx      | 53 ++++++++++++++++++++++++++++++++++-------------
 tests/e2e/entry.spec.ts  | 10 ++++-----
 tests/e2e/helpers.ts     | 36 +++++++++++++++++++++++++++++++-
 tests/e2e/phone.spec.ts  | 25 ++++++++++++++++++++--
 tests/e2e/save.spec.ts   |  8 +++----
 tests/e2e/search.spec.ts |  4 ++--
 tests/e2e/trip.spec.ts   |  8 +++----
 tests/e2e/undo.spec.ts   |  6 +++---
 tests/unit/store.test.ts |  2 +-
 12 files changed, 197 insertions(+), 44 deletions(-)
````
</details>

Every mutation is caught, and all the new tests fail against the old source. Now I'll record the choices in the graph.


**16. Bash** 
````
python3 - <<'EOF'
import json,collections
def edit(path,fn):
    d=json.load(open(path),object_pairs_hook=collections.OrderedDict); fn(d)
    open(path,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
B='specgraph/nodes/behaviors/'
def after(d,key,anchor,value):
    d[key]=value
    keys=list(d.keys()); keys.remove(key); keys.insert(keys.index(anchor)+1,key)
    for k in keys: d.move_to_end(k)
def c1(d):
    after(d,'constraints','expectation',["A name is taken if it matches when lower-cased, checked again against the stored trip at the moment of saving"])
    d['verification'][0]['asserts'][1]="a blank name or one that already exists ignoring case is refused with an alert, also one added in another tab this tab has not seen"
    d['verification'][0]['asserts'][0]="travellers are listed in the order added, trimmed, and survive reload"
edit(B+'COST-01.json',c1)
def c2(d):
    d['constraints']+=[
      "An amount is digits with at most one comma or point, with spaces around it ignored: no sign, exponent or thousands separators, at most 2 digits after the comma or point and none for JPY (so 1.230 EUR and 100.0 JPY are refused); the edit form shows the saved amount as it is shown with the entry",
      "If the chosen payer is gone while the form is open (Undo), Paid by shows the first traveller; travellers who are gone are not saved as sharers",
      "If another tab took away a traveller the form names before this tab saw it, Save stores nothing, keeps the form open with an alert, and a second Save applies to the travellers now shown"]
    d['verification'][0]['asserts']+=[
      "sharers are listed in traveller order",
      "a traveller who appears while the form is open is ticked only if the entry has no saved cost",
      "a traveller who is gone while the form is open is not saved, and one removed unseen in another tab refuses the save with an alert"]
edit(B+'COST-02.json',c2)
def c3(d):
    d['constraints']+=[
      "After blur an invalid text is not kept (the field shows the stored rate, so it is empty): this goes before POL-UI's keeping of typed text. The alert stays until a valid or empty text is typed or the currency has a rate again",
      "With no foreign currency in use the region has only its heading"]
    a=d['verification'][0]['asserts']
    a[4]="0, negative, text, more than 6 decimals or above 100000 leave the rate missing and show an alert on blur or Enter, not before"
    a.append("a focused field shows what was typed, a left one the stored rate with a point and no trailing zeros")
    a[5]="typing one rate and leaving the field is a single undo step; blur and Enter end the step, and a stay that changes nothing leaves none"
edit(B+'COST-03.json',c3)
def ui(d):
    d['constraints'][1]=d['constraints'][1].replace("keeps what was typed and","keeps what was typed (exchange rate fields differ, see COST-03) and")
edit('specgraph/nodes/policies/POL-UI.json',ui)
def ph(d):
    d['verification'][1]['asserts'].append("adding tra
... [1554 more characters]
````
<details><summary>result, 3436 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
 specgraph/nodes/behaviors/COST-01.json  |  7 +++++--
 specgraph/nodes/behaviors/COST-02.json  | 10 ++++++++--
 specgraph/nodes/behaviors/COST-03.json  |  9 ++++++---
 specgraph/nodes/policies/POL-PHONE.json |  3 ++-
 specgraph/nodes/policies/POL-UI.json    |  2 +-
 5 files changed, 22 insertions(+), 9 deletions(-)
dependents	COST-02	1	Give an entry a cost and show it
dependents	COST-03	2	Enter exchange rates for the currencies in use
dependents	COST-04	3	Show the balance
dependents	COST-05	4	Say when a rate is missing
dependents	PRINT-01	5	Print the whole trip
dependents	PHONE-01	6	The whole app works on a 360px touch screen
dependents	COST-03	1	Enter exchange rates for the currencies in use
dependents	COST-04	2	Show the balance
dependents	COST-05	3	Say when a rate is missing
dependents	PRINT-01	4	Print the whole trip
dependents	PHONE-01	5	The whole app works on a 360px touch screen
dependents	COST-04	1	Show the balance
dependents	COST-05	2	Say when a rate is missing
dependents	PRINT-01	3	Print the whole trip
dependents	PHONE-01	4	The whole app works on a 360px touch screen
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
constrained	SAVE-03	0	A tab never overwrites changes made elsewhere
constrained	SAVE-04	0	Storage problems are told, never silently ignored
constrained	MOVE	0	Moving entries
constrained	MOVE-01	0	Drag an entry with the mouse to any place
constrained	MOVE-02	0	Move an entry up or down with buttons
constrained	UNDO	0	Undo
constrained	UNDO-01	0	The Undo button takes back the last change
constrained	UNDO-02	0	Ctrl+Z and Cmd+Z undo unless one is typing
constrained	SEARCH	0	Search
constrained	SEARCH-01	0	Search trip filters the entries
constrained	COST	0	Travellers, costs and balance
constrained	COST-01	0	Add travellers
constrained	COST-02	0	Give an entry a cost and show it
constrained	COST-03	0	Enter exchange rates for the currencies in use
constrained	COST-04	0	Show the balance
constrained	COST-05	0	Say when a rate is missing
constrained	PACK	0	Packing list
constrained	PACK-01	0	Add items and tick them off
constrained
... [936 more characters]
````
</details>

**17. Bash** 
````
rm /tmp/mut.py && git add -A && git status --short && git commit -q -F - <<'EOF'
Add travellers, costs, exchange rates and the balance (COST-01..05)

Older e2e tests that counted every form or region now count the entry form
and the day regions, because the new sections add more of both.

Reviewed with ursus affected: PRINT-01 and PHONE-01 are not built yet and
need no change; the POL-UI exception matters to COST-03 only.

Open decisions:
- An unfocused rate field is empty after invalid text, not keeping it (alternative: keep it as POL-UI says) - COST-03, POL-UI
- Amounts allow ".5" and "12." but no extra decimals even if zero (alternative: accept trailing zeros) - COST-02
- A payer undone while the form is open falls back to the first traveller (alternative: refuse the save) - COST-02
- A traveller removed unseen by another tab refuses the save once (alternative: drop them silently) - COST-02
- Exchange rates shows only its heading with no foreign currency (alternative: a note) - COST-03
EOF
ursus sync --code src tests; ursus check --strict; git status --short; git log --oneline | head -2
````
<details><summary>result, 1709 chars</summary>

````
M  specgraph/nodes/behaviors/COST-01.json
M  specgraph/nodes/behaviors/COST-02.json
M  specgraph/nodes/behaviors/COST-03.json
M  specgraph/nodes/policies/POL-PHONE.json
M  specgraph/nodes/policies/POL-UI.json
A  src/balance.ts
M  src/changes.ts
A  src/costDraft.ts
A  src/money.ts
M  src/styles.css
A  src/ui/Balance.tsx
A  src/ui/CostFields.tsx
M  src/ui/EntryForm.tsx
A  src/ui/ExchangeRates.tsx
A  src/ui/Travellers.tsx
M  src/ui/TripView.tsx
A  tests/e2e/cost.spec.ts
M  tests/e2e/entry.spec.ts
M  tests/e2e/helpers.ts
M  tests/e2e/phone.spec.ts
M  tests/e2e/save.spec.ts
M  tests/e2e/search.spec.ts
M  tests/e2e/trip.spec.ts
M  tests/e2e/undo.spec.ts
A  tests/unit/balance.test.ts
M  tests/unit/store.test.ts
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
ok: 0 error(s), 0 warning(s)
7413998 Add travellers, costs, exchange rates and the balance (COST-01..05)
373a54d Move entries by drag or buttons, undo, and search
````
</details>

**18. Bash** 
````
ursus sync --code src --code tests; ursus sync --help | head -20
````
<details><summary>result, 750 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
````
</details>

**19. Bash** 
````
echo '- **`ursus sync --code PATH...`** (minor): the skill writes it as taking several paths, but each needs its own `--code`; `--code src tests` fails with a `git rev-list` usage dump. Got from `ursus sync --help`; repeated the flag.' >> /work/handoff/worklog.md; cd /work/tripboard && git status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I built COST-01 to COST-05 and committed them as one commit (`7413998`). You can now add travellers, give entries a cost, enter exchange rates and see the balance, with a message naming any missing rates.

**What's in it**
- **New UI:** the Travellers, Exchange rates and Balance sections, and the cost fields in the entry form.
- **Money logic:** amounts are parsed from the typed digits, and the balance is computed in whole cents with `BigInt` (`src/money.ts`, `src/balance.ts`, `src/costDraft.ts`).
- **Tests:** new `tests/e2e/cost.spec.ts`, `tests/unit/balance.test.ts` and one phone test.
- **Changed older tests:** some counted every form or page region, which the new sections broke. They now count only the entry form and the day regions.

**Checks**
- `npm test`: 28 unit and 105 end-to-end tests pass. This includes the type check and build. The repository has no separate lint script.
- With the old source, all the new tests failed.
- I deliberately broke the code for each stated property, and a test failed every time.
- `ursus check --strict` reports 0 errors and 0 warnings, and `ursus sync --code src --code tests` is ok.

**Nodes changed:** COST-01, COST-02, COST-03, POL-UI and POL-PHONE.

**Where I departed from the spec:** POL-UI says invalid input keeps what was typed, but COST-03 says a rate field you've left shows the stored rate. These conflict when the text is invalid. I followed COST-03, so the field empties and the alert stays, and I added that exception to POL-UI.

**Choices the spec left open** (also listed in the commit message, so you can overrule them):
- **Amounts:** `.5` and `12.` are accepted. Extra decimals are refused even when zero, such as `1.230 EUR` or `100.0 JPY`.
- **Payer removed by Undo while the form is open:** the first traveller is selected instead.
- **Traveller removed in another tab before this one noticed:** the first Save is refused with an alert, and a second Save applies to the travellers then shown.
- **No foreign currency in use:** Exchange rates shows only its heading.

The work log is in `/work/handoff/worklog.md`.
