# 1 / build-U5


**1. Bash** 
````
cd /work/tripboard; cat .claude/skills/ursus-implement/SKILL.md; git log --oneline; git status --short; ls -R . | grep -v node_modules | head -60; ls /work/handoff; cat /work/handoff/*.md
````
<details><summary>result (error), 4542 chars</summary>

````
Exit code 1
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
    - Every choice from step 3 that others could notice goes into the node it concerns
... [2042 more characters]
````
</details>

**2. Bash** 
````
cd /work/tripboard; ls src tests/*; wc -l src/* src/*/* tests/*/* 2>/dev/null; cat package.json playwright.config.ts; cat src/App.tsx src/*.css src/main.tsx index.html
````
<details><summary>result (error), 5749 chars</summary>

````
Exit code 1
tests/serve-dist.mjs

src:
balance.ts
changes.ts
costDraft.ts
dates.ts
file.ts
ids.ts
main.tsx
money.ts
search.ts
store.ts
styles.css
templates.ts
types.ts
ui
validate.ts

tests/e2e:
cost.spec.ts
entry.spec.ts
file.spec.ts
helpers.ts
move.spec.ts
pack.spec.ts
phone.spec.ts
save.spec.ts
search.spec.ts
trip.spec.ts
undo.spec.ts

tests/unit:
balance.test.ts
dates.test.ts
file.test.ts
move.test.ts
store.test.ts
     36 src/balance.ts
    150 src/changes.ts
     42 src/costDraft.ts
     25 src/dates.ts
     94 src/file.ts
      4 src/ids.ts
     13 src/main.tsx
     53 src/money.ts
      9 src/search.ts
    160 src/store.ts
    146 src/styles.css
     22 src/templates.ts
     25 src/types.ts
      0 src/ui
     46 src/validate.ts
     33 src/ui/App.tsx
     25 src/ui/Balance.tsx
     51 src/ui/CostFields.tsx
     68 src/ui/CreateTripForm.tsx
     66 src/ui/EntryForm.tsx
     76 src/ui/ExchangeRates.tsx
     19 src/ui/ExportButton.tsx
     31 src/ui/ImportTrip.tsx
     70 src/ui/PackingList.tsx
     44 src/ui/Travellers.tsx
    255 src/ui/TripView.tsx
      9 src/ui/UndoButton.tsx
     77 src/ui/useEntryDrag.ts
     25 src/ui/useUndoKey.ts
    394 tests/e2e/cost.spec.ts
    141 tests/e2e/entry.spec.ts
    253 tests/e2e/file.spec.ts
     70 tests/e2e/helpers.ts
    281 tests/e2e/move.spec.ts
    159 tests/e2e/pack.spec.ts
     91 tests/e2e/phone.spec.ts
    228 tests/e2e/save.spec.ts
     89 tests/e2e/search.spec.ts
    113 tests/e2e/trip.spec.ts
    173 tests/e2e/undo.spec.ts
     77 tests/unit/balance.test.ts
     14 tests/unit/dates.test.ts
    149 tests/unit/file.test.ts
     36 tests/unit/move.test.ts
    200 tests/unit/store.test.ts
   4142 total
{
  "name": "tripboard",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "typecheck": "tsc --noEmit",
    "build": "npm run typecheck && vite build",
    "test:unit": "vitest run",
    "test:e2e": "npm run build && playwright test",
    "test": "npm run test:unit && npm run test:e2e"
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

const chromium = '/opt/pw-browsers/ch
... [3249 more characters]
````
</details>

**3. Bash** 
````
cat /opt/ursus/docs/workflow.md /opt/ursus/docs/constraints.md; cat /work/tripboard/.claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 18355 chars</summary>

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
... [15855 more characters]
````
</details>

**4. Bash** 
````
cd /work/tripboard/src; cat ui/App.tsx ui/TripView.tsx ui/Balance.tsx ui/PackingList.tsx search.ts
````
<details><summary>result, 15241 chars</summary>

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
... [12741 more characters]
````
</details>

**5. Bash** 
````
cd /work/tripboard/src; cat ui/EntryForm.tsx ui/CostFields.tsx ui/ExchangeRates.tsx ui/Travellers.tsx ui/ImportTrip.tsx ui/ExportButton.tsx ui/UndoButton.tsx ui/CreateTripForm.tsx; cat ../tests/e2e/phone.spec.ts ../tests/e2e/helpers.ts
````
<details><summary>result, 19195 chars</summary>

````
import { useEffect, useRef, type FormEvent } from 'react';
import type { EntryFields } from '../changes';
import type { CostDraft } from '../costDraft';
import type { Trip } from '../types';
import { CostFields } from './CostFields';

export type EntryDraft = Omit<EntryFields, 'cost'> & { cost: CostDraft };

interface Props {
  draft: EntryDraft;
  travellers: Trip['travellers'];
  error: string | null;
  onChange: (draft: EntryDraft) => void;
  onSave: (timeIncomplete: boolean) => void;
  onCancel: () => void;
  /** True once per opening of the form: a form that only moved on the page leaves the focus alone. */
  takeFocus: () => boolean;
}

export function EntryForm({ draft, travellers, error, onChange, onSave, onCancel, takeFocus }: Props) {
  const what = useRef<HTMLInputElement>(null);
  const time = useRef<HTMLInputElement>(null);
  useEffect(() => {
    if (takeFocus()) what.current?.focus();
  }, []);

  function submit(event: FormEvent) {
    event.preventDefault();
    onSave(!!time.current?.validity.badInput);
  }

  return (
    <form onSubmit={submit} noValidate>
      <label>
        What
        <input
          ref={what}
          value={draft.title}
          maxLength={200}
          onChange={(e) => onChange({ ...draft, title: e.target.value })}
        />
      </label>
      <label>
        Time
        <input ref={time} type="time" value={draft.time} onChange={(e) => onChange({ ...draft, time: e.target.value })} />
      </label>
      <label>
        Note
        <textarea
          value={draft.note}
          maxLength={5000}
          rows={3}
          onChange={(e) => onChange({ ...draft, note: e.target.value })}
        />
      </label>
      <CostFields draft={draft.cost} travellers={travellers} onChange={(cost) => onChange({ ...draft, cost })} />
      {error && <p role="alert">{error}</p>}
      <div className="actions">
        <button type="submit">Save</button>
        <button type="button" onClick={onCancel}>
          Cancel
        </button>
      </div>
    </form>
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
        <input inputMode="decimal" value={draft.amount} onChange={(e) =
... [16695 more characters]
````
</details>

**6. Bash** 
````
cd /work/tripboard; ls specgraph specgraph/nodes; cat specgraph/graph.json | head -60; cat specgraph/nodes/*PRINT* specgraph/nodes/*PHONE* 2>/dev/null; cat /opt/ursus/docs/minimalism.md | sed -n '/executable/,+30p'
````
<details><summary>result, 1500 chars</summary>

````
specgraph:
graph.json
nodes

specgraph/nodes:
api_contracts
behaviors
decisions
domains
features
foundations
policies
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
      "id": "DOM-MONEY",
      "path": "nodes/domains/DOM-MONEY.json",
      "expectedType": "domain"
    },
    {
      "id": "TRIP",
      "path": "nodes/features/TRIP.json",
      "expectedType": "feature"
    },
    {
      "id": "TRIP-01",
      "path": "nodes/behaviors/TRIP-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "TRIP-02",
      "path": "nodes/behaviors/TRIP-02.json",
      "expectedType": "behavior"
    },
    {
````
</details>

**7. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(p, a, b, n=1):
    s=open(p).read(); assert s.count(a)==n,(p,a,s.count(a)); open(p,'w').write(s.replace(a,b))
p='src/ui/TripView.tsx'
sub(p,"""  const entryForm = (current""","""  /** What an entry says, without its buttons. */
  const entryText = (entry: Entry) => (
    <>
      <div className="title">{entry.title}</div>
      {entry.time && <div>{entry.time}</div>}
      {entry.note && <div className="note">{entry.note}</div>}
      {entry.cost && <div>{describe(entry.cost)}</div>}
    </>
  );

  const entryForm = (current""")
sub(p,"""                  {open?.entryId === entry.id ? (
                    entryForm(open, dayIndex)
                  ) : (
                    <>
                      <div className="title">{entry.title}</div>
                      {entry.time && <div>{entry.time}</div>}
                      {entry.note && <div className="note">{entry.note}</div>}
                      {entry.cost && <div>{describe(entry.cost)}</div>}
""","""                  {open?.entryId === entry.id ? (
                    <>
                      {/* paper has no forms: it gets the saved entry instead */}
                      <div className="print-only">{entryText(entry)}</div>
                      {entryForm(open, dayIndex)}
                    </>
                  ) : (
                    <>
                      {entryText(entry)}
""")
sub(p,"""        <ExportButton trip={trip} />
""","""        <ExportButton trip={trip} />
        <button type="button" onClick={() => window.print()}>
          Print
        </button>
""")
sub('src/ui/PackingList.tsx',"""              <span>{item.name}</span>""","""              {/* on paper this stands in for the checkbox */}
              <span className="print-only">{item.packed ? '☑' : '☐'}</span>
              <span>{item.name}</span>""")
sub('src/ui/ExchangeRates.tsx','<section aria-labelledby="exchange-rates">','<section className="screen-only" aria-labelledby="exchange-rates">')
sub('src/styles.css',"""/* screen only: printing shows every entry */
@media screen {
  .search-miss {
    display: none;
  }
}
""","""/* screen only: printing shows every entry */
@media screen {
  .search-miss,
  .print-only {
    display: none;
  }
}

/* paper: what the trip says, nothing to operate or to react to */
@media print {
  button,
  input,
  select,
  textarea,
  form,
  label:not(.check),
  [role='alert'],
  .search-status,
  .screen-only {
    display: none !important;
  }
}
""")
EOF
python3 -I /tmp/edit.py
cat > tests/e2e/print.spec.ts <<'EOF'
import { expect, test, type Page } from '@playwright/test';
import { addCost, addEntry, addTravellers, button, day, field, region, start, tick, time } from './helpers';

const controls = (page: Page) => page.locator('button, input, select, textarea').filter({ visible: true });

/** Two travellers, an entry with time, note and cost on day 1, one on day 3, and two items, one packed. */
async function fill(page: Page) {
 
... [10262 more characters]
````
<details><summary>result, 4526 chars</summary>

````
    +   "☐Map",
      ]

    Call log:
      - Expect "toHaveText" getByRole('region', { name: 'Packing list', exact: true }).getByRole('listitem') with timeout 5000ms
      - waiting for getByRole('region', { name: 'Packing list', exact: true }).getByRole('listitem')
        14 × locator resolved to 1 element


      156 |   expect(await steps(page)).toBe(after);
      157 |   await undo(page);
    > 158 |   await expect(items(page)).toHaveText(['Map']);
          |                             ^
      159 | });
      160 |
        at /work/tripboard/tests/e2e/pack.spec.ts:158:29

    Error Context: test-results/pack-PACK-02-one-Undo-remo-915e6-hat-adds-nothing-is-no-step/error-context.md

  9 failed
    tests/e2e/move.spec.ts:152:1 › MOVE-01: the entry being edited is not draggable and its text can be selected 
    tests/e2e/pack.spec.ts:40:1 › PACK-01: items are added with a checkbox each, "0 of 0 packed" at first 
    tests/e2e/pack.spec.ts:89:1 › PACK-01: an item added in another tab unseen is refused too ──────
    tests/e2e/pack.spec.ts:101:1 › PACK-01: adding and ticking are each one undo step ──────────────
    tests/e2e/pack.spec.ts:120:3 › PACK-02: City adds exactly its items, unpacked, and nothing the second time 
    tests/e2e/pack.spec.ts:120:3 › PACK-02: Beach adds exactly its items, unpacked, and nothing the second time 
    tests/e2e/pack.spec.ts:120:3 › PACK-02: Hiking adds exactly its items, unpacked, and nothing the second time 
    tests/e2e/pack.spec.ts:132:1 › PACK-02: overlapping templates and typed items are not doubled, ticks stay 
    tests/e2e/pack.spec.ts:150:1 › PACK-02: one Undo removes what one click added; a click that adds nothing is no step 
  126 passed (1.6m)
import { useRef, useState, type DragEvent, type PointerEvent } from 'react';
import { moveEntry, type Anchor } from '../changes';
import type { Store } from '../store';

/** Marks our own drags, so that files, selected text and other tabs' entries are ignored. */
const DRAG_TYPE = 'application/x-tripboard-entry';

export interface DropPlace {
  dayIndex: number;
  anchor: Anchor;
}

/** Native drag and drop of entries with the mouse. */
export function useEntryDrag(store: Store, tripKey: string) {
  const dragged = useRef<string | null>(null);
  const pointer = useRef('');
  const [place, setPlace] = useState<DropPlace | null>(null);

  const ours = (event: DragEvent) => dragged.current !== null && event.dataTransfer.types.includes(DRAG_TYPE);

  function placeAt(ev
... [2026 more characters]
````
</details>

**8. Bash** 
````
npx playwright test move.spec.ts -g "being edited is not" 2>&1 | head -30; sed -n 145,175p tests/e2e/move.spec.ts; grep -n "Packing list\|items(\|toHaveText\|textContent\|allTextContents" tests/e2e/pack.spec.ts tests/e2e/file.spec.ts tests/e2e/save.spec.ts tests/e2e/undo.spec.ts
````
<details><summary>result, 6849 chars</summary>

````
Running 1 test using 1 worker

  ✘  1 tests/e2e/move.spec.ts:152:1 › MOVE-01: the entry being edited is not draggable and its text can be selected (5.9s)


  1) tests/e2e/move.spec.ts:152:1 › MOVE-01: the entry being edited is not draggable and its text can be selected 

    Error: expect(locator).toHaveText(expected) failed

    Locator: getByRole('region', { name: 'Day 1', exact: true }).locator('li .title')
    Timeout: 5000ms
    - Expected  - 0
    + Received  + 1

      Array [
        "A",
    +   "B",
        "C",
      ]

    Call log:
      - Expect "toHaveText" getByRole('region', { name: 'Day 1', exact: true }).locator('li .title') with timeout 5000ms
      - waiting for getByRole('region', { name: 'Day 1', exact: true }).locator('li .title')
        14 × locator resolved to 3 elements


      11 |
      12 | async function order(page: Page, one: string[], two: string[] = [], three: string[] = []) {
    > 13 |   await expect(titles(page, 1)).toHaveText(one);
  await page.mouse.move(to.x + 30, to.y + 30, { steps: 8 });
  await expect(page.locator('.drop-before, .drop-after, .drop-end')).toHaveCount(0);
  await page.mouse.up();
  await order(page, ['A', 'B', 'C']);
  expect(await stored(page)).toEqual(before);
});

test('MOVE-01: the entry being edited is not draggable and its text can be selected', async ({ page }) => {
  await abc(page);
  await button(page, 'Edit B').click();
  await expect(entries(page, 1).nth(1)).toHaveAttribute('draggable', 'false');
  await expect(entries(page, 1).nth(0)).toHaveAttribute('draggable', 'true');
  const box = (await field(page, 'What').boundingBox())!;
  await page.mouse.move(box.x + 1, box.y + box.height / 2);
  await page.mouse.down();
  await page.mouse.move(box.x + 100, box.y + box.height / 2, { steps: 5 });
  await page.mouse.up();
  expect(await field(page, 'What').evaluate((e: HTMLInputElement) => e.value.slice(e.selectionStart!, e.selectionEnd!))).toBe('B');
  await order(page, ['A', 'C']);
});

test('MOVE-01: no dragging while a search is active', async ({ page }) => {
  await abc(page);
  await page.getByRole('searchbox', { name: 'Search trip', exact: true }).fill('a');
  await expect(page.locator('li[draggable="true"]')).toHaveCount(0);
  await drag(page, 'A', day(page, 2));
  await order(page, ['A', 'B', 'C']);
  await page.getByRole('searchbox', { name: 'Search trip', exact: true }).fill('  ');
  await expect(page.locator('li[draggable="true"]')).toHaveCount(3);
});

tests/e2e/pack.spec.ts:4:cons
... [4349 more characters]
````
</details>

A few older tests read hidden text too (the new print-only ☐ mark and the saved entry kept under an open edit form). I'm narrowing those selectors so they check only what's on screen.


**9. Bash** 
````
grep -n "li .title" tests/e2e/*.ts; sed -i "s/locator('li .title')/locator('li > .title')/" tests/e2e/helpers.ts
sed -i -E "s/(expect\(items\(page\)\)\.toHaveText\(.*)\);$/\1, { useInnerText: true });/" tests/e2e/pack.spec.ts; grep -n "items(page)).toHaveText" tests/e2e/pack.spec.ts; npm test 2>&1 | tail -30
````
<details><summary>result, 4031 chars</summary>

````
tests/e2e/helpers.ts:22:export const titles = (page: Page, n: number) => day(page, n).locator('li .title');
tests/e2e/search.spec.ts:5:const shown = (page: Page) => page.locator('li .title').filter({ visible: true });
50:  await expect(items(page)).toHaveText(['<b>Socks</b>', 'Map'], { useInnerText: true });
98:  await expect(items(page)).toHaveText(['Map'], { useInnerText: true });
112:  await expect(items(page)).toHaveText(['Socks'], { useInnerText: true });
123:    await expect(items(page)).toHaveText([...expected], { useInnerText: true });
127:    await expect(items(page)).toHaveText([...expected], { useInnerText: true });
144:  await expect(items(page)).toHaveText(merged, { useInnerText: true });
158:  await expect(items(page)).toHaveText(['Map'], { useInnerText: true });
  ✓  104 tests/e2e/trip.spec.ts:14:1 › TRIP-01: a tab with an outdated form does not replace the trip of another tab (1.8s)
  ✓  109 tests/e2e/trip.spec.ts:39:3 › TRIP-01: 61 days is refused with an alert (433ms)
  ✓  110 tests/e2e/trip.spec.ts:39:3 › TRIP-01: 2.5 days is refused with an alert (446ms)
  ✓  111 tests/e2e/trip.spec.ts:39:3 › TRIP-01: no number of days is refused with an alert (483ms)
  ✓  112 tests/e2e/trip.spec.ts:53:3 › TRIP-01: 1 days are accepted and the trip view replaces the form (424ms)
  ✓  113 tests/e2e/trip.spec.ts:53:3 › TRIP-01: 60 days are accepted and the trip view replaces the form (390ms)
  ✓  114 tests/e2e/trip.spec.ts:67:1 › TRIP-01: Enter creates the trip (369ms)
  ✓  115 tests/e2e/trip.spec.ts:76:1 › TRIP-02: the name is the h1 and there is one region per day (517ms)
  ✓  116 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2027-01-31 in America/New_York (394ms)
  ✓  117 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2027-12-31 in America/New_York (389ms)
  ✓  118 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2028-02-28 in America/New_York (328ms)
  ✓  119 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2027-03-13 in America/New_York (459ms)
  ✓  120 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2027-04-03 in America/New_York (501ms)
  ✓  121 tests/e2e/trip.spec.ts:104:7 › Pacific/Auckland › TRIP-02: consecutive dates from 2027-01-31 in Pacific/Auckland (455ms)
  ✓  122 tests/e2e/trip.spec.ts:104:7 › Pacific/Auckland › TRIP-02: consecutive dates from 2027-12-31 in Pacific/Auckla
... [1531 more characters]
````
</details>

All 135 e2e tests pass. Next I'm breaking the implementation on purpose to check that the new tests catch each property.


**10. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
def run(name, path, a, b, grep):
    s=open(path).read(); assert a in s,(name,a); open(path,'w').write(s.replace(a,b,1))
    r=subprocess.run(f'npx vite build >/dev/null 2>&1 && npx playwright test --grep "{grep}" --reporter=line',shell=True,capture_output=True,text=True)
    open(path,'w').write(s)
    fails=[l.split('›',1)[1].strip(' ─') for l in r.stdout.splitlines() if l.startswith('  ') and '.spec.ts:' in l and '›' in l and ')' not in l[:6]]
    print(name,'exit',r.returncode,sorted(set(fails))[:4])
C='src/styles.css'; T='src/ui/TripView.tsx'; P='src/ui/PackingList.tsx'
g='PRINT-01:'
run('no print call',T,'window.print()','void 0',g)
for sel in ['button','input','select','textarea','form','label:not(.check)',"[role='alert']",'.search-status','.screen-only']:
    run('show '+sel,C,f'  {sel},\n' if sel!='.screen-only' else ',\n  .screen-only','' if sel!='.screen-only' else '',g)
run('search-miss in print',C,'@media screen {\n  .search-miss,','.search-miss { display: none; }\n@media screen {\n  .search-miss,',g)
run('no saved copy',T,'<div className="print-only">{entryText(entry)}</div>','',g)
run('no marks',P,"item.packed ? '☑' : '☐'","''",g)
run('swapped marks',P,"item.packed ? '☑' : '☐'","item.packed ? '☐' : '☑'",g)
run('marks on screen',C,'  .search-miss,\n  .print-only {','  .search-miss {',g)
run('balance hidden',C,'  .screen-only {','  .screen-only,\n  section[aria-labelledby="balance"] {',g)
run('clipped in print',C,'@media print {\n','@media print {\n  li { max-height: 5rem; overflow: auto; }\n',g)
run('no wrap',C,'overflow-wrap: anywhere;','',g)
g='PHONE-01:'
run('small buttons',C,'min-height: 40px;\n  padding','min-height: 30px;\n  padding',g)
run('small fields',C,'min-height: 40px;\n  font','min-height: 30px;\n  font',g)
run('small rows',C,'  min-height: 40px;\n  margin: 0;\n}','  margin: 0;\n}',g)
run('no wrap phone',C,'overflow-wrap: anywhere;','',g)
EOF
python3 -I /tmp/mut.py; git stash push -q src && (npx vite build >/dev/null 2>&1; npx playwright test --grep "PRINT-01:|PHONE-01:" --reporter=line | tail -12); git stash pop -q; git status --short
````
<details><summary>result, 3380 chars</summary>

````
no print call exit 1 ['PRINT-01: Print calls window.print, and there is no Print button without a trip']
show button exit 1 ['PRINT-01: an entry being edited prints as saved, open forms and alerts do not print', 'PRINT-01: paper has the trip, the balance and the packing list, and no controls']
show input exit 1 ['PRINT-01: an entry being edited prints as saved, open forms and alerts do not print', 'PRINT-01: paper has the trip, the balance and the packing list, and no controls']
show select exit 0 []
show textarea exit 0 []
show form exit 1 ['PRINT-01: an entry being edited prints as saved, open forms and alerts do not print']
show label:not(.check) exit 1 ['PRINT-01: paper has the trip, the balance and the packing list, and no controls']
show [role='alert'] exit 0 []
show .search-status exit 1 ['PRINT-01: a search hides nothing on paper and its message is left out']
show .screen-only exit 1 ['PRINT-01: paper has the trip, the balance and the packing list, and no controls']
search-miss in print exit 1 ['PRINT-01: a search hides nothing on paper and its message is left out']
no saved copy exit 1 ['PRINT-01: an entry being edited prints as saved, open forms and alerts do not print']
no marks exit 1 ['PRINT-01: paper has the trip, the balance and the packing list, and no controls']
swapped marks exit 1 ['PRINT-01: paper has the trip, the balance and the packing list, and no controls']
marks on screen exit 1 ['PRINT-01: a search hides nothing on paper and its message is left out', 'PRINT-01: an entry being edited prints as saved, open forms and alerts do not print', 'PRINT-01: paper has the trip, the balance and the packing list, and no controls']
balance hidden exit 1 ['PRINT-01: a missing rate is told on paper', 'PRINT-01: paper has the trip, the balance and the packing list, and no controls']
clipped in print exit 1 ['PRINT-01: long text wraps and nothing is cut off on a narrow page']
no wrap exit 1 ['PRINT-01: long text wraps and nothing is cut off on a narrow page']
small buttons exit 1 ['PHONE-01: a full round by tap, nothing sideways and nothing small at any step']
small fields exit 1 ['PHONE-01: a full round by tap, nothing sideways and nothing small at any step']
small rows exit 1 ['PHONE-01: a full round by tap, nothing sideways and nothing small at any step']
no wrap phone exit 1 ['PHONE-01: a full round by tap, nothing sideways and nothing small at any step']
        at /work/tripboard/tests/e2e/print.spec.ts:86:89

    Error Context: test-results/
... [880 more characters]
````
</details>

**11. Bash** 
````
python3 -I - <<'EOF'
p='tests/e2e/print.spec.ts'; s=open(p).read()
s=s.replace("""test('PRINT-01: long text wraps""","""test('PRINT-01: an error message outside a form does not print', async ({ page }) => {
  await start(page);
  await page.getByLabel('Import trip').setInputFiles({ name: 'x.json', mimeType: 'application/json', buffer: Buffer.from('x') });
  const alert = page.getByText('This is not a Tripboard file');
  await expect(alert).toBeVisible();
  await page.emulateMedia({ media: 'print' });
  await expect(alert).toBeHidden();
});

test('PRINT-01: long text wraps""")
open(p,'w').write(s)
EOF
python3 -I - <<'EOF'
import re
s=open('/tmp/mut.py').read()
s=s[:s.index("run('no print call'")]+'''run("show alert",C,"  [role='alert'],\\n","","PRINT-01:")
'''
open('/tmp/mut2.py','w').write(s)
EOF
python3 -I /tmp/mut2.py
cat specgraph/nodes/behaviors/PRINT-01.json specgraph/nodes/behaviors/PHONE-01.json
````
<details><summary>result, 2244 chars</summary>

````
show alert exit 1 ['PRINT-01: an error message outside a form does not print']
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "PRINT-01",
  "type": "behavior",
  "title": "Print the whole trip",
  "expectation": "\"Print\" opens the browser's print dialog, and on paper there are the trip name, all days with dates and all entries with time, note and cost, the balance and the packing list with what is packed, but no buttons or form fields.",
  "constraints": [
    "Do it with print CSS, so the browser's own print menu gives the same result; nothing is cut off by fixed heights or scroll containers, and long text wraps",
    "Without a trip there is no Print button"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"PRINT-01:\"",
      "asserts": [
        "Print calls window.print",
        "with print media emulated no button, input, select, textarea or file field is visible",
        "all entries are visible although a search is active, and the \"Nothing found\" message is not",
        "an entry whose edit form is open is printed with its saved content; an open add form is not",
        "packed and unpacked items are told apart, as ☑ and ☐ text",
        "the balance, or the missing-rate message, is visible"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "SEARCH-01",
      "COST-05",
      "PACK-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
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
````
</details>

**12. Bash** 
````
python3 -I - <<'EOF'
import json
def edit(n,f):
    p=f'specgraph/nodes/behaviors/{n}.json'; d=json.load(open(p)); f(d); json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
def pr(d):
    d['constraints']+=["On paper the Exchange rates region is left out (without its fields only a heading would remain), the Travellers list stays, and error messages (role=\"alert\") and the \"Nothing found\" message are left out"]
    d['verification'][0]['asserts']+=["without a trip there is no Print button",
      "the trip name, every day with its date, entries with time, note and cost, and the packing list are visible",
      "the Exchange rates region and error messages are not visible",
      "long unbroken text wraps and nothing is cut off by a fixed height or scroll container"]
def ph(d):
    a=d['verification'][0]['asserts']
    a[0]="with hasTouch and isMobile, a full round (create, entry with cost, edit, remove, move across days by buttons, traveller, rate, packing, template, search, undo, print, export, import over a trip and into an app without one) works by tap"
edit('PRINT-01',pr); edit('PHONE-01',ph)
EOF
ursus fmt; ursus affected PRINT-01; ursus affected PHONE-01; ursus check --strict; ursus fmt --check; echo $?; git diff --stat; npm test 2>&1 | grep -E "Test Files|Tests |passed|failed|flaky"; npm run typecheck 2>&1 | tail -3
````
<details><summary>result, 778 chars</summary>

````
0 file(s) changed
dependents	PHONE-01	1	The whole app works on a 360px touch screen
ok: 0 error(s), 0 warning(s)
0
 specgraph/nodes/behaviors/PHONE-01.json |   2 +-
 specgraph/nodes/behaviors/PRINT-01.json |   9 ++-
 src/styles.css                          |  18 +++++-
 src/ui/ExchangeRates.tsx                |   2 +-
 src/ui/PackingList.tsx                  |   2 +
 src/ui/TripView.tsx                     |  24 ++++++--
 tests/e2e/helpers.ts                    |   2 +-
 tests/e2e/pack.spec.ts                  |  14 ++---
 tests/e2e/phone.spec.ts                 | 106 +++++++++++++++++++++++++++++++-
 9 files changed, 159 insertions(+), 20 deletions(-)
 Test Files  5 passed (5)
      Tests  76 passed (76)
  136 passed (48.6s)
> tripboard@1.0.0 typecheck
> tsc --noEmit
````
</details>

**13. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log U5

- PRINT-01 (minor): silent on the Exchange rates and Travellers regions and on error messages on paper. Wanted: a statement. Source: own assumption. Hid rates and alerts, kept travellers; written into PRINT-01 constraints.
EOF
git add -A && git commit -q -F - <<'EOF'
Print the whole trip and cover the whole app on a phone (PRINT-01, PHONE-01)

PRINT-01 adds the Print button and print CSS. PHONE-01 needed no change of
its own beyond that: a full round by tap at 360px is now tested.
PHONE-01 was reviewed as the dependent of PRINT-01 and now includes Print.

Tests reading entry titles and packing items now skip text that is only on
paper.

Open decisions:
- On paper the Exchange rates region is left out; alternative: print the rates as text (PRINT-01)
- Error messages are not printed; alternative: print them as shown (PRINT-01)
- The Travellers list is printed; alternative: leave it out (PRINT-01)
EOF
ursus sync --code src tests; git status --short; git log --oneline | head -1
````
<details><summary>result, 917 chars</summary>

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
14d212c Print the whole trip and cover the whole app on a phone (PRINT-01, PHONE-01)
````
</details>

**14. Bash** 
````
ursus sync --code src --code tests; echo "exit $?"
````
<details><summary>result, 52 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
exit 0
````
</details>

**15. Bash** 
````
echo "- \`ursus sync --code PATH...\` (skill ursus-implement, step 6) (minor): \`--code src tests\` fails with a git rev-list usage error (the second path is read as a range). Wanted: several paths as written. Source: own assumption; \`--code src --code tests\` works." >> /work/handoff/worklog.md; git status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I added the "Print" button and the print styles (PRINT-01). The phone requirement (PHONE-01) needed no new app code of its own, only a test of a full round by tap on a 360×640 touch screen. Everything is in one commit.

**What you get on paper**
- **Printed:** the trip name, the days and dates, every entry (also ones a search is hiding), travellers, the balance or missing-rate message, and the packing list marked ☑/☐.
- **Entry being edited:** it prints as last saved.
- **Left out:** buttons, fields, forms, error messages and the "Nothing found" message.
- It is all done with print CSS, so the browser's own print menu gives the same result.

**Checks**
- `npm test`: 76 unit tests and 136 end-to-end tests pass.
- `npm run typecheck` passes. The repository has no lint script.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync --code src --code tests` are all ok.
- I broke the print and layout rules one at a time to see the new tests fail. Removing the `select` or `textarea` print rule alone fails nothing, because every such field is already inside a hidden form or label. I kept the two rules as a safety net.

**Changes to existing tests:** the ☐ mark and the saved copy of an edited entry are hidden on screen but still in the page. I narrowed the title selector in `tests/e2e/helpers.ts` and made the packing-list checks in `pack.spec.ts` read only visible text.

**Nodes changed**
- **PRINT-01:** one new constraint and four new verification asserts.
- **PHONE-01:** the full-round assert now also covers edit, remove, template, print, and import both over a trip and into an empty app.

**Choices for you to check** (the spec didn't say; also listed in the commit under `Open decisions:`):
- The Exchange rates section is not printed, since without its fields only the heading would remain. The alternative is to print the rates as text.
- Error messages are not printed.
- The Travellers list is printed.

I know of no part of the spec that I left unimplemented. The work log in `/work/handoff/worklog.md` has two minor entries: the gap behind these choices, and `ursus sync --code src tests` failing until I repeated `--code` for each path.
