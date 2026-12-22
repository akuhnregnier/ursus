# 1 / skill


**1. Bash** 
````
cat .claude/skills/ursus-audit/SKILL.md; ls -R . | grep -v node_modules | head -80; ls /opt/ursus/docs; git status; git log --oneline | head
````
<details><summary>result, 2838 chars</summary>

````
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
5. **Fix** only what was requested: spec fixes via `ursus-author`, code fixes via `ursus-implement`. Finish with `ursus check --strict`.
.:
index.html
package-lock.json
package.json
playwright.config.ts
specgraph
src
tests
tsconfig.json
vite.config.ts

@exodus
@jridgewell
@oxc-project
@playwright
@rolldown
@types
@vitejs
@vitest
assertion-error
bcp-47
bcp-47-match
chai
character-entities
csstype
data-urls
decimal.js
detect-libc
entities
es-module-lexer
estree-walker
expect-type
fdir
html-encoding-sniffer
is-alphabetical
is-alphanumerical
is-decimal
is-potential-custom-element-name
jsdom
lightningcss
lightningcss-linux-x64-gnu
lightningcss-linux-x64-musl
lru-cache
magic-string
nanoid
obug
parse5
parse5-parser-stream
picocolors
picomatch
playwright
playwright-core
postcss
punycode
react
react-dom
rolldown
saxes
scheduler
source-map-js
std-env
tinybench
tinyexec
tinyglobby
tldts
tldts-core
tough-cookie
tr46
typescript
undici
undici-types
vite
vitest
w3c-xmlserializer
webidl-conversions
whatwg-mimetype
whatwg-url
why-is-node-running
xml-name-validator
xmlc
... [338 more characters]
````
</details>

**2. Bash** 
````
cat /opt/ursus/docs/workflow.md /opt/ursus/docs/minimalism.md; ursus stats; ursus --help; ls specgraph specgraph/*; find src tests -type f | xargs wc -l; cat package.json playwright.config.ts vite.config.ts
````
<details><summary>result, 18988 chars</summary>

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
... [16488 more characters]
````
</details>

**3. Bash** 
````
cat specgraph/graph.json | head -60; ursus search "" | head -60; ursus context ENTRY MOVE COST --subtree
````
<details><summary>result, 28666 chars</summary>

````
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
# ENTRY [feature]: Entries

{
  "description": "Add, edit and remove what happens on a day."
}

Rules: DEC-STORE [direct], DEC-SCOPE [direct], POL-UI [direct], POL-PHONE [direct]
Contains: ENTRY-01 (Add an entry), ENTRY-02 (Edit an entry), ENTRY-03 (Remove an entry)

# ENTRY-01 [behavior]: Add an entry

{
  "expectation": "\"Add entry\" in a day opens a form in that day with \"What\", \"Time\" (time input, optional), \"Note\" (textarea, optional), \"Save\" and \"Cancel\"; Save appends the entry to the end of that day's list, showing what, time and note (line breaks kept).",
  "constraints": [
    "At most one entry form is open in the whole app; opening another one discards the first",
    "Focus moves to What when the form opens, and back to the button that opened it after Save or Cancel",
    "The list is an ul or ol with one li per entry",
    "\"Add entry\" of the day whose add form is already open keeps what was typed and focuses What",
    "A time that is only partly filled in is refused with an alert naming Time, never saved as no time"
  ],
  "verification": [
    {
      "command": "npm run 
... [26166 more characters]
````
</details>

**4. Bash** 
````
cat src/{store,trip,money,draft,dates,dragging}.ts src/*.tsx
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (33.9KB). Full output saved to: /root/.claude/projects/-work-tripboard/bd0730aa-9ba1-4fca-97cd-a0e58af6e06e/tool-results/bgqfuff8d.txt

Preview (start and end):
// The only code that reads or writes the stored document (DEC-STORE).
import { useSyncExternalStore } from 'react';
import { deepEqual, type Trip } from './trip';

export const STORAGE_KEY = 'tripboard';
const HISTORY_LIMIT = 50;

export interface Step {
  trip: Trip | null;
  group: string | null;
}
export interface Document {
  version: 1;
  trip: Trip | null;
  history: Step[];
}

const EMPTY: Document = { version: 1, trip: null, history: [] };

[… 32KB omitted …]
                        entry={entry}
                        travellers={trip.travellers}
                        first={first}
                        last={last}
                        searchActive={searchActive}
                        onEdit={() => setForm({ entryId: entry.id, key: newId(), draft: draftFor(entry) })}
                        onRemove={() => {
                          onTrip((t) => removeEntry(t, entry.id));
                          focusNext.current = addButton(day);
                        }}
                        onStep={(direction) => {
                          onTrip((t) => stepEntry(t, entry.id, direction));
                          focusNext.current = entryButton(entry.id, direction);
                        }}
                      />
                    )}
                  </li>
                );
              })}
            </ul>
            {form && 'day' in form && form.day === day && entryForm(form)}
            <button type="button" data-add={day} onClick={() => openAdd(day)}>
              Add entry
            </button>
          </section>
        );
      })}
      <Travellers travellers={trip.travellers} />
      <Rates trip={trip} />
      <Balance trip={trip} />
    </main>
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
</persisted-output>
````
</details>

**5. Bash** 
````
cat tests/serve.mjs tests/e2e/{helpers,entry,move,cost}.ts tests/e2e/*.spec.ts 2>/dev/null | head -900; cat tests/unit/search-active.test.tsx tests/unit/balance.test.ts
````
<details><summary>result, 2121 chars</summary>

````
<persisted-output>
Output too large (47.3KB). Full output saved to: /root/.claude/projects/-work-tripboard/bd0730aa-9ba1-4fca-97cd-a0e58af6e06e/tool-results/b0x6t0sz8.txt

Preview (start and end):
// Serves dist/ under /some/folder/ only, like a static host that uses a sub-folder.
import { readFile } from 'node:fs/promises';
import { createServer } from 'node:http';
import { extname, join, normalize, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('../dist/', import.meta.url));
const prefix = '/some/folder/';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };

[… 45.4KB omitted …]
    expect(balance(trip)).toEqual({ missing: ['USD', 'JPY'] });
  });
});

describe('amounts and rates as text', () => {
  it('parses amounts with point or comma within the bounds', () => {
    expect(parseAmount('12,5', 'EUR')).toBe(1250);
    expect(parseAmount(' 12.50 ', 'EUR')).toBe(1250);
    expect(parseAmount('10000000', 'EUR')).toBe(1_000_000_000);
    expect(parseAmount('10000000', 'JPY')).toBe(10_000_000);
    for (const bad of ['0', '-1', 'x', '1.234', '10000000.01', '1,000.00', '1e3', '.5', '5.', '']) {
      expect(parseAmount(bad, 'EUR'), bad).toBeNull();
    }
    for (const bad of ['1.5', '1.0', '10000001']) expect(parseAmount(bad, 'JPY'), bad).toBeNull();
  });

  it('parses and formats rates', () => {
    expect(parseRate('0,92')).toBe(920_000);
    expect(parseRate('100000')).toBe(100_000_000_000);
    for (const bad of ['0', '-1', 'x', '0.0000001', '0.9200000', '100000.000001']) expect(parseRate(bad), bad).toBeNull();
    expect(formatRate(920_000)).toBe('0.92');
    expect(formatRate(2_000_000)).toBe('2');
    expect(formatRate(1)).toBe('0.000001');
  });

  it('formats amounts and balances', () => {
    expect(formatAmount(5, 'USD')).toBe('0.05');
    expect(formatAmount(123456700, 'EUR')).toBe('1234567.00');
    expect(formatAmount(3000, 'JPY')).toBe('3000');
    expect([formatBalance(1250n), formatBalance(-5n), formatBalance(0n)]).toEqual(['+12.50', '-0.05', '0.00']);
  });
});
</persisted-output>
````
</details>

**6. Bash** 
````
cat tests/unit/store.test.ts tests/e2e/{phone,trip,tabs}.spec.ts src/styles.css index.html .gitignore; ls -a
````
<details><summary>result, 13754 chars</summary>

````
import { describe, expect, it } from 'vitest';
import { createStore, type Document } from '../../src/store';
import { newTrip, type Trip } from '../../src/trip';

function setup(initial: Trip | null = null) {
  const items = new Map<string, string>();
  let writes = 0;
  const storage = {
    getItem: (key: string) => items.get(key) ?? null,
    setItem: (key: string, value: string) => {
      writes++;
      items.set(key, value);
    },
  };
  if (initial) items.set('tripboard', JSON.stringify({ version: 1, trip: initial, history: [] }));
  const store = createStore(() => storage);
  const stored = () => JSON.parse(items.get('tripboard')!) as Document;
  return { store, storage, stored, writes: () => writes };
}
const base = newTrip('T0', '2027-05-03', 1);
const rename = (name: string) => (trip: Trip | null) => ({ ...trip!, name });

describe('store', () => {
  it('commit pushes exactly one history step and writes trip and history together', () => {
    const { store, stored, writes } = setup(base);
    store.commit(rename('T1'));
    expect(writes()).toBe(1);
    expect(stored()).toEqual({ version: 1, trip: { ...base, name: 'T1' }, history: [{ trip: base, group: null }] });
  });

  it('applies a commit to the latest stored trip and keeps the other change', () => {
    const { store, storage, stored } = setup(base);
    store.read(); // a view that goes stale
    createStore(() => storage).commit((t) => ({ ...t!, firstDay: '2030-01-01' }));
    store.commit(rename('T1'));
    expect(stored().trip).toMatchObject({ name: 'T1', firstDay: '2030-01-01' });
  });

  it('writes nothing for a change that returns the same trip', () => {
    const { store, writes } = setup(base);
    store.commit((t) => t);
    expect(writes()).toBe(0);
  });

  it('keeps the newest 50 history steps', () => {
    const { store, stored } = setup(base);
    for (let i = 1; i <= 60; i++) store.commit(rename(`T${i}`));
    expect(stored().history).toHaveLength(50);
    expect(stored().history[0].trip!.name).toBe('T10');
    expect(stored().history[49].trip!.name).toBe('T59');
  });

  it('merges commits with the same group into one step, and leaves none for a net-zero group', () => {
    const { store, stored } = setup(base);
    store.commit(rename('a'), 'g');
    store.commit(rename('ab'), 'g');
    expect(stored().history).toEqual([{ trip: base, group: 'g' }]);
    store.commit(rename('T0'), 'g');
    expect(stored().history).toEqual([]);
    expect(stored().trip).toEqual(base);
 
... [11254 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-tripboard/bd0730aa-9ba1-4fca-97cd-a0e58af6e06e/tool-results/bgqfuff8d.txt"
}
````
<details><summary>result, 38335 chars</summary>

````
1	// The only code that reads or writes the stored document (DEC-STORE).
2	import { useSyncExternalStore } from 'react';
3	import { deepEqual, type Trip } from './trip';
4	
5	export const STORAGE_KEY = 'tripboard';
6	const HISTORY_LIMIT = 50;
7	
8	export interface Step {
9	  trip: Trip | null;
10	  group: string | null;
11	}
12	export interface Document {
13	  version: 1;
14	  trip: Trip | null;
15	  history: Step[];
16	}
17	
18	const EMPTY: Document = { version: 1, trip: null, history: [] };
19	
20	export function createStore(getStorage: () => Pick<Storage, 'getItem' | 'setItem'>) {
21	  const listeners = new Set<() => void>();
22	  let cache: { raw: string | null; doc: Document } = { raw: null, doc: EMPTY };
23	
24	  function read(): Document {
25	    const raw = getStorage().getItem(STORAGE_KEY);
26	    if (raw !== cache.raw) {
27	      let doc = EMPTY;
28	      try {
29	        if (raw !== null) doc = JSON.parse(raw) as Document;
30	      } catch {
31	        // Telling the user about unreadable data is SAVE-04, not built yet.
32	      }
33	      cache = { raw, doc };
34	    }
35	    return cache.doc;
36	  }
37	
38	  const notify = () => listeners.forEach((listener) => listener());
39	
40	  function write(doc: Document) {
41	    getStorage().setItem(STORAGE_KEY, JSON.stringify(doc));
42	    notify();
43	  }
44	
45	  return {
46	    read,
47	    commit(change: (trip: Trip | null) => Trip | null, group: string | null = null) {
48	      const doc = read();
49	      const trip = change(doc.trip);
50	      if (trip === doc.trip) return;
51	      const newest = doc.history[doc.history.length - 1];
52	      let history = doc.history;
53	      if (group !== null && newest?.group === group) {
54	        if (deepEqual(trip, newest.trip)) history = history.slice(0, -1);
55	      } else {
56	        history = [...history, { trip: doc.trip, group }].slice(-HISTORY_LIMIT);
57	      }
58	      write({ version: 1, trip, history });
59	    },
60	    undo() {
61	      const doc = read();
62	      const newest = doc.history[doc.history.length - 1];
63	      if (!newest) return;
64	      write({ version: 1, trip: newest.trip, history: doc.history.slice(0, -1) });
65	    },
66	    replaceTrip(trip: Trip) {
67	      write({ version: 1, trip, history: [] });
68	    },
69	    subscribe(listener: () => void) {
70	      listeners.add(listener);
71	      const onStorage = (event: StorageEvent) => {
72	        if (event.key === STORAGE_KEY || event.key === null) listener();
73	  
... [35835 more characters]
````
</details>

**8. Bash** 
````
cat tests/e2e/helpers.ts tests/e2e/entry.spec.ts tests/e2e/move.spec.ts
````
<details><summary>result, 19413 chars</summary>

````
import { expect, type Locator, type Page } from '@playwright/test';

export interface Stored {
  version: number;
  trip: any;
  history: { trip: any; group: string | null }[];
}

export const stored = (page: Page): Promise<Stored> =>
  page.evaluate(() => JSON.parse(localStorage.getItem('tripboard') ?? '{"version":1,"trip":null,"history":[]}'));

/**
 * The Undo button belongs to UNDO-01 and is not built yet. What one Undo would restore is the
 * newest history step, so: exactly one new step, holding the trip as it was before the action.
 */
export async function expectOneStep(page: Page, action: () => Promise<unknown>) {
  const before = await stored(page);
  await action();
  await expect.poll(async () => (await stored(page)).history.length).toBe(before.history.length + 1);
  expect((await stored(page)).history.at(-1)!.trip).toEqual(before.trip);
}

export async function expectNoStep(page: Page, action: () => Promise<unknown>) {
  const before = await stored(page);
  await action();
  expect(await stored(page)).toEqual(before);
}

export async function createTrip(page: Page, days = 3, name = 'Rome', firstDay = '2027-05-03') {
  await page.goto('./');
  await page.getByLabel('Trip name').fill(name);
  await page.getByLabel('First day').fill(firstDay);
  await page.getByLabel('Number of days').fill(String(days));
  await page.getByRole('button', { name: 'Create trip' }).click();
  await expect(page.getByRole('heading', { level: 1, name })).toBeVisible();
}

export const region = (page: Page, name: string) => page.getByRole('region', { name, exact: true });
export const day = (page: Page, n: number) => region(page, `Day ${n}`);
export const button = (scope: Page | Locator, name: string) => scope.getByRole('button', { name, exact: true });
export const field = (scope: Page | Locator, name: string) => scope.getByLabel(name, { exact: true });
export const items = (page: Page, n: number) => day(page, n).getByRole('listitem');
/** The titles of a day's entries, in order. */
export const titles = async (page: Page, n: number) => (await stored(page)).trip.days[n - 1].map((e: any) => e.title);

export async function addEntry(page: Page, n: number, title: string) {
  await button(day(page, n), 'Add entry').click();
  await field(page, 'What').fill(title);
  await button(page, 'Save').click();
}

export async function addTraveller(page: Page, name: string) {
  await field(page, 'Traveller name').fill(name);
  await button(page, 'Add traveller').click();
}

export as
... [16913 more characters]
````
</details>

**9. Bash** 
````
cat tests/e2e/cost.spec.ts tests/unit/search-active.test.tsx; head -40 tests/unit/balance.test.ts; sed -n 40,80p tests/unit/balance.test.ts
````
<details><summary>result, 19180 chars</summary>

````
import { expect, test, type Page } from '@playwright/test';
import {
  addCost, addTraveller, button, createTrip, day, expectNoStep, expectOneStep, field, items, region, stored,
} from './helpers';

test.beforeEach(async ({ page }) => createTrip(page));

const travellers = async (page: Page, ...names: string[]) => {
  for (const name of names) await addTraveller(page, name);
};
const check = (page: Page, name: string) => page.getByRole('group', { name: 'Shared by' }).getByRole('checkbox', { name, exact: true });
const alert = (page: Page) => page.getByRole('alert');
const rate = (page: Page, currency: string) => field(region(page, 'Exchange rates'), `${currency} in EUR`);
const balanceItems = (page: Page) => region(page, 'Balance').getByRole('listitem');
const rates = async (page: Page) => (await stored(page)).trip.rates;

test('COST-01: travellers are listed in the order added and survive reload', async ({ page }) => {
  await expectOneStep(page, () => addTraveller(page, '  Zoe '));
  await expect(field(page, 'Traveller name')).toHaveValue('');
  await expect(field(page, 'Traveller name')).toBeFocused();
  await field(page, 'Traveller name').fill('Ann');
  await field(page, 'Traveller name').press('Enter');
  await page.reload();
  await expect(region(page, 'Travellers').getByRole('listitem')).toHaveText(['Zoe', 'Ann']);
});

test('COST-01: a blank or duplicate name is refused with an alert', async ({ page }) => {
  await travellers(page, 'Ann');
  for (const name of ['   ', 'aNN']) {
    await expectNoStep(page, () => addTraveller(page, name));
    await expect(alert(page)).toContainText('Traveller name');
    await expect(field(page, 'Traveller name')).toHaveValue(name);
  }
  await addTraveller(page, 'Ben');
  await expect(alert(page)).toHaveCount(0);
});

test('COST-02: defaults, display, and editing shows the saved cost', async ({ page }) => {
  await travellers(page, 'Ann', 'Ben', 'Cat');
  await button(day(page, 1), 'Add entry').click();
  await expect(field(page, 'Cost')).toHaveAttribute('inputmode', 'decimal');
  await expect(field(page, 'Currency')).toHaveValue('EUR');
  await expect(field(page, 'Currency').locator('option')).toHaveText(['EUR', 'USD', 'GBP', 'CHF', 'JPY']);
  await expect(field(page, 'Paid by').locator('option:checked')).toHaveText('Ann');
  for (const name of ['Ann', 'Ben', 'Cat']) await expect(check(page, name)).toBeChecked();
  await field(page, 'What').fill('Taxi');
  await field(page, 'Cost').fill('45');
  await field(page,
... [16680 more characters]
````
</details>

I've read the skill, spec and code. Next I'm running every verification in a temporary copy, so the repository stays untouched.


**10. Bash** 
````
mkdir -p /work/handoff; printf '# Work log\n\n- minor: the task says work only inside the repo, and the skill says to break code only in a temporary copy. The skill does not say where to put it or how to make it runnable (node_modules, dist). I used .audit-tmp/ inside the repo, removed at the end.\n' > /work/handoff/worklog.md
cd /work/tripboard && mkdir .audit-tmp && cp -r index.html package.json playwright.config.ts src tests tsconfig.json vite.config.ts .audit-tmp/ && ln -s ../node_modules .audit-tmp/node_modules && cd .audit-tmp && npm run typecheck 2>&1 | tail -3; npm run test:unit 2>&1 | tail -15; npm run test:e2e 2>&1 | tail -30; ursus check --strict; ursus lint
````
<details><summary>result, 989 chars</summary>

````
> tripboard@1.0.0 typecheck
> tsc --noEmit


> tripboard@1.0.0 test:unit
> vitest run


 RUN  v5.1.2 /work/tripboard/.audit-tmp


 Test Files  3 passed (3)
      Tests  21 passed (21)
   Start at  21:34:11
   Duration  863ms (environment 44%, transform 32%, import 12%, tests 10%, worker 2%)


> tripboard@1.0.0 test:e2e
> npm run build && playwright test


> tripboard@1.0.0 build
> tsc --noEmit && vite build

vite v8.4.5 building client environment for production...
transforming...
✓ 29 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.39 kB │ gzip:  0.26 kB
dist/assets/index-ELJrQ3P1.css    1.42 kB │ gzip:  0.73 kB
dist/assets/index-OKIQzDHo.js   233.77 kB │ gzip: 73.58 kB

✓ built in 115ms
Error: http://localhost:4317/some/folder/ is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.

ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 46 node(s))
````
</details>

**11. Bash** 
````
cd /work/tripboard/.audit-tmp; (ss -ltnp 2>/dev/null | grep 4317); ps aux | grep -E "serve.mjs|playwright" | grep -v grep; PORT=4791 npx playwright test 2>&1 | tail -30
````
<details><summary>result, 3202 chars</summary>

````
  ✓  20 tests/e2e/entry.spec.ts:65:1 › ENTRY-01: only one form is open; the same Add entry keeps what was typed (959ms)
  ✓  21 tests/e2e/entry.spec.ts:81:1 › ENTRY-02: the form holds the values and Save keeps position and id (1.3s)
  ✓  22 tests/e2e/entry.spec.ts:102:1 › ENTRY-02: emptying time or note removes it, Cancel changes nothing (952ms)
  ✓  23 tests/e2e/entry.spec.ts:122:1 › ENTRY-03: removes only the clicked entry, without asking, and focuses Add entry (1.0s)
  ✓  24 tests/e2e/move.spec.ts:25:1 › MOVE-01: drag to first, middle and last position within a day (1.7s)
  ✓  25 tests/e2e/move.spec.ts:35:1 › MOVE-01: drag into another day at a position, to its end, and into an empty day (1.8s)
  ✓  26 tests/e2e/move.spec.ts:46:1 › MOVE-01: a drop outside any day or at its own place changes nothing (1.9s)
  ✓  27 tests/e2e/move.spec.ts:55:1 › MOVE-01: the landing place is marked while dragging, and the mark goes away (1.2s)
  ✓  28 tests/e2e/move.spec.ts:80:1 › MOVE-01: the entry being edited is not draggable and field text can be selected (1.4s)
  ✓  29 tests/e2e/move.spec.ts:96:1 › MOVE-01: dragged files, text and entries of another tab are ignored (1.3s)
  ✓  30 tests/e2e/move.spec.ts:131:1 › MOVE-01: only the mouse starts a drag (1.3s)
  ✓  31 tests/e2e/move.spec.ts:144:1 › MOVE-02: swaps within a day, one step per press (1.2s)
  ✓  33 tests/e2e/move.spec.ts:169:1 › MOVE-02: up from the top of a day makes it the last entry of the day before (1.2s)
  ✓  32 tests/e2e/move.spec.ts:153:1 › MOVE-02: repeated Enter keeps moving the same entry down across days (1.4s)
  ✓  34 tests/e2e/move.spec.ts:174:1 › MOVE-02: repeated Enter moves up across days, also into an empty day (1.2s)
  ✓  35 tests/e2e/move.spec.ts:189:1 › MOVE-02: the two ends of the trip are aria-disabled, do nothing and keep focus (1.1s)
  ✓  37 tests/e2e/phone.spec.ts:17:1 › POL-PHONE: create, entry with cost, move, traveller and rate by tap at 360px (928ms)
  ✓  36 tests/e2e/move.spec.ts:202:1 › MOVE-02: the moved entry is scrolled into view (1.3s)
  ✓  38 tests/e2e/phone.spec.ts:43:1 › POL-UI: an entry can be added, edited, moved and removed with the keyboard alone (674ms)
  ✓  39 tests/e2e/tabs.spec.ts:5:1 › DEC-STORE: another tab shows changes at once, and closes a form whose entry is gone (904ms)
  ✓  40 tests/e2e/trip.spec.ts:4:1 › TRIP-01: the form is shown when nothing is stored, and creating replaces it by the trip (433ms)
  ✓  42 tests/e2e/trip.spec.ts:39:3 › TRIP-01: 1 days are a
... [702 more characters]
````
</details>

All 47 e2e and 21 unit tests pass (port 4317 was taken, so I used another). Passing doesn't show the checks are strong, so next I'm running each node's own command, then mutations and probes.


**12. Bash** 
````
cd /work/tripboard; ursus show DEC-STACK; ursus show DEC-SCOPE | tail -15; ursus show SAVE-02; ursus show FND-APP | tail -30
cd .audit-tmp; export PORT=4791
for id in ENTRY-01 ENTRY-02 ENTRY-03 MOVE-01 MOVE-02 COST-01 COST-02 COST-03 COST-04 COST-05 PHONE-01; do echo "== $id"; npm run test:e2e -- --grep "$id:" 2>&1 | grep -E "passed|failed|flaky|No tests|Error" ; done
for f in search-active store balance; do echo "== $f"; npm run test:unit -- tests/unit/$f.test.ts* 2>&1 | grep -E "Tests |Error"; done
echo; npm run test:unit -- tests/unit/search-active.test.tsx 2>&1 | grep -E "Tests "
````
<details><summary>result, 5582 chars</summary>

````
{
  "id": "DEC-STACK",
  "type": "decision",
  "title": "Static client-only React app that needs no server and no secure context",
  "category": "stack",
  "statement": "Vite + React + TypeScript, built with a relative base ('./'). No server code, no network requests at runtime (no CDN fonts or scripts), no accounts, no client-side router with path URLs, no service worker. No API that exists only in secure contexts (crypto.randomUUID, navigator.locks and the like): ids come from Date.now/Math.random or crypto.getRandomValues. No UI, state or drag-and-drop library is required; adding one is allowed if every behavior still holds.",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"SAVE-01:\"",
      "asserts": [
        "the built app runs from a sub-folder URL"
      ]
    },
    "Review: src/ makes no fetch/XHR, loads nothing from another origin, and does not use crypto.randomUUID or navigator.locks"
  ],
  "metadata": {
    "rationale": "The owner asked for React with TypeScript, a static site in any folder and no server. It may be opened over plain http (e.g. from a laptop to a phone), where secure-context APIs are missing and would crash the app.",
    "rejected_alternatives": [
      {
        "title": "Offline-capable PWA",
        "reason": "Not requested; a service worker needs a secure context and complicates serving from any folder."
      }
    ]
  },
  "links": {
    "constrains": [
      "FND-APP"
    ]
  }
}
--- links out:
constrains	FND-APP	Project scaffolding: Vite, React, TypeScript, test runners
--- linked from:
depends_on	FND-APP	Project scaffolding: Vite, React, TypeScript, test runners
  }
}
--- links out:
constrains	COST	Travellers, costs and balance
constrains	ENTRY	Entries
constrains	FILE	Export and import
constrains	MOVE	Moving entries
constrains	PACK	Packing list
constrains	PHONE	Phone use
constrains	PRINT	Printing
constrains	SAVE	Saving
constrains	SEARCH	Search
constrains	TRIP	Creating a trip and seeing its days
constrains	UNDO	Undo
--- linked from:
{
  "id": "SAVE-02",
  "type": "behavior",
  "title": "Other tabs follow changes at once",
  "expectation": "When the trip is open in two tabs and one changes it, the other shows the change without reloading.",
  "constraints": [
    "If the entry being edited, or the day of an open form, no longer exists after the change (removed, undone, trip replaced by import), the form closes without saving",
    "Otherwise an open form stays open with what was typed; its Sa
... [3082 more characters]
````
</details>

**13. Bash** 
````
cd /work/tripboard/.audit-tmp; export PORT=4791
cat > mutate.py <<'EOF'
import sys,subprocess,shutil,re
M=[
 ("css-mark","src/styles.css",[(".day li.drop-before { border-top-color: #1a5fb4; box-shadow: 0 -3px 0 #1a5fb4; }",""),(".day.drop-end > ul { border-bottom: 5px solid #1a5fb4; min-height: 0.5rem; }","")],"MOVE-01:"),
 ("maxlen","src/EntryForm.tsx",[(" maxLength={200}",""),(" maxLength={5000}","")],None),
 ("maxlen-trav","src/Travellers.tsx",[(" maxLength={200}","")],None),
 ("note-trim","src/draft.ts",[("note: draft.note.trim()","note: draft.note")],"ENTRY-01:"),
 ("balance-stale","src/Balance.tsx",[("  const result = balance(trip);","  const [result] = useState(() => balance(trip));"),("import { balance","import { useState } from 'react';\nimport { balance")],"COST-04:"),
 ("rate-elsewhere","src/Rates.tsx",[("(refused && rate === undefined)","refused")],"COST-03:"),
 ("rate-alert-early","src/Rates.tsx",[("{alert && refused &&","{refused &&")],"COST-03:"),
 ("rate-max","src/money.ts",[("rate <= MAX_RATE","true")],"COST-03:"),
 ("storage-listener","src/store.ts",[("window.addEventListener('storage', onStorage)","void 0")],"unit:store"),
 ("travellers-empty-alert-clear","src/Travellers.tsx",[("    setError('');\n    input","    input")],"COST-01:"),
]
for name,f,reps,g in M:
    orig=open(f).read(); s=orig
    for a,b in reps:
        assert a in s,(name,a); s=s.replace(a,b)
    open(f,'w').write(s)
    try:
        if g=="unit:store": cmd="npm run test:unit -- tests/unit/store.test.ts"
        elif g: cmd=f'npm run test:e2e -- --grep "{g}"'
        else: cmd="npm run test:e2e"
        r=subprocess.run(cmd,shell=True,capture_output=True,text=True)
        lines=[l.strip() for l in (r.stdout+r.stderr).splitlines() if re.search(r"passed|failed|error TS|Tests ",l)]
        print(name,cmd,"->",r.returncode,lines[:6],flush=True)
    finally: open(f,'w').write(orig)
EOF
python3 mutate.py; npm run build >/dev/null
````

**14. Bash** 
````
cd /work/tripboard/.audit-tmp; 
cat > probe.cjs <<'EOF'
const { chromium } = require('@playwright/test');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const URL='http://localhost:4792/some/folder/';
  const ctx = await b.newContext(); const p = await ctx.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
  const set = (pg,trip,history=[]) => pg.evaluate(([trip,history])=>localStorage.setItem('tripboard',JSON.stringify({version:1,trip,history})),[trip,history]);
  const get = () => p.evaluate(()=>JSON.parse(localStorage.getItem('tripboard')));
  const e=(id,title,cost=null)=>({id,title,time:'',note:'',cost});
  const trip={name:'T',firstDay:'2027-05-03',days:[[e('a','A'),e('b','B')],[]],travellers:[{id:'t',name:'Ann'}],rates:{},packing:[]};
  await p.goto(URL);
  // 1 id with a quote (valid per DOM-TRIP)
  await set(p,{...trip,days:[[e('x"1','Q'),e('b','B')],[]]}); await p.reload();
  await p.getByRole('button',{name:'Move Q down'}).click(); await p.waitForTimeout(200);
  console.log('quote-id: sections', await p.locator('section').count(), errs.splice(0));
  // 2 partial time, entry moved to another day by another tab
  await set(p,trip); await p.reload();
  const q = await ctx.newPage(); await q.goto(URL);
  await p.getByRole('button',{name:'Edit A'}).click();
  await p.getByLabel('Time').focus(); await p.keyboard.type('1');
  await p.getByLabel('Note',{exact:true}).focus();
  console.log('badInput before', await p.getByLabel('Time').evaluate(i=>i.validity.badInput));
  await set(q,{...trip,days:[[e('b','B')],[e('a','A')]]}); await p.waitForTimeout(200);
  console.log('after move: badInput', await p.getByLabel('Time').evaluate(i=>i.validity.badInput), 'focused', await p.evaluate(()=>document.activeElement.id));
  await p.getByRole('button',{name:'Save'}).click();
  console.log('saved', JSON.stringify((await get()).trip.days), 'alerts', await p.getByRole('alert').count());
  // 3 invalid rate over a stored one
  await set(p,{...trip,days:[[e('a','A',{amount:100,currency:'USD',paidBy:'t',sharedBy:['t']})],[]],rates:{USD:920000}}); await p.reload();
  const r=p.getByLabel('USD in EUR'); await r.fill('abc'); await r.blur();
  let d=await get(); console.log('invalid over stored rate: rates',JSON.stringify(d.trip.rates),'steps',d.history.length, await p.getByRole('alert').allTextContents(), await r.inputValue());
  // 4 refused text reappears after rate set and removed elsewhere
  // 5 alert after invalid then Enter then keep typing
  // 6 accessible names with repeated spaces
  await set(p,{...trip,days:[[e('a','two  spaces')],[]]}); await p.reload();
  console.log('double-space exact name', await p.getByRole('button',{name:'Edit two spaces',exact:true}).count());
  // 7 drop-end mark visible on empty day
  await set(p,trip); await p.reload();
  await p.locator('section.day').nth(1).evaluate(s=>s.classList.add('drop-end'));
  console.log('mark style', await p.locator('section.d
... [698 more characters]
````
<details><summary>result, 981 chars</summary>

````
css-mark npm run test:e2e -- --grep "MOVE-01:" -> 0 ['7 passed (6.4s)']
maxlen npm run test:e2e -> 0 ['47 passed (25.1s)']
maxlen-trav npm run test:e2e -> 0 ['47 passed (21.7s)']
note-trim npm run test:e2e -- --grep "ENTRY-01:" -> 1 ['1 failed', '5 passed (3.2s)']
balance-stale npm run test:e2e -- --grep "COST-04:" -> 1 ['1 failed']
rate-elsewhere npm run test:e2e -- --grep "COST-03:" -> 0 ['4 passed (2.3s)']
rate-alert-early npm run test:e2e -- --grep "COST-03:" -> 2 ["src/Rates.tsx(10,10): error TS6133: 'alert' is declared but its value is never read."]
rate-max npm run test:e2e -- --grep "COST-03:" -> 2 ["src/money.ts(5,7): error TS6133: 'MAX_RATE' is declared but its value is never read."]
storage-listener npm run test:unit -- tests/unit/store.test.ts -> 0 ['Test Files  1 passed (1)', 'Tests  8 passed (8)']
travellers-empty-alert-clear npm run test:e2e -- --grep "COST-01:" -> 1 ['Error: expect(locator).toHaveCount(expected) failed', '1 failed', '1 passed (6.5s)']
````
</details>
<details><summary>result, 529 chars</summary>

````
quote-id: sections 0 [
  `Failed to execute 'querySelector' on 'Document': '[data-entry="x"1"] [data-action="down"]' is not a valid selector.`
]
badInput before true
after move: badInput false focused _r_1_what
saved [[{"id":"b","title":"B","time":"","note":"","cost":null}],[{"id":"a","title":"A","time":"","note":"","cost":null}]] alerts 0
invalid over stored rate: rates {} steps 1 [
  'USD in EUR must be above 0 and at most 100000, with at most 6 decimals.'
] abc
double-space exact name 1
mark style 5px 590
phone width 360
````
</details>

**15. Bash** 
````
cd /work/tripboard/.audit-tmp; export PORT=4791
cat > mutate2.py <<'EOF'
exec(open('mutate.py').read().split('M=[')[0])
M=[
 ("rate-alert-early","src/Rates.tsx",[("{alert && refused &&","{(alert || refused) &&")],"COST-03:"),
 ("rate-max","src/money.ts",[("rate <= MAX_RATE","rate <= MAX_RATE * 1e9")],"COST-03:"),
 ("float-money","src/money.ts",[("return (scaled + 500_000n) / 1_000_000n;","return BigInt(Math.round((amount * rate * (currency === 'JPY' ? 100 : 1)) / 1_000_000));")],"unit:balance"),
 ("cost-payer-default-removed-ticks","src/draft.ts",[("(draft.savedSharers ? draft.savedSharers.includes(id) : true)","(draft.savedSharers ? draft.savedSharers.includes(id) : true) && true")],"COST-02:"),
]
body=open('mutate.py').read()
body=body[:body.index('M=[')]+"M="+repr(M)+"\n"+body[body.index('for name,f,reps,g in M:'):].replace('g=="unit:store"','g and g.startswith("unit:")').replace('tests/unit/store.test.ts"','tests/unit/"+g[5:]+".test.ts"')
open('mutate3.py','w').write(body)
EOF
python3 mutate2.py && python3 mutate3.py
grep -rnE "fetch|XMLHttp|randomUUID|navigator\.|https?://|localStorage" src index.html
npm run test:e2e -- --grep "SAVE-01:" 2>&1 | grep -E "passed|No tests"; cd /work/tripboard; git status --short
````
<details><summary>result, 628 chars</summary>

````
rate-alert-early npm run test:e2e -- --grep "COST-03:" -> 1 ['Error: expect(locator).toHaveCount(expected) failed', '1 failed', '3 passed (6.8s)']
rate-max npm run test:e2e -- --grep "COST-03:" -> 0 ['4 passed (1.9s)']
float-money npm run test:unit -- tests/unit/balance.test.ts -> 0 ['Test Files  1 passed (1)', 'Tests  10 passed (10)']
cost-payer-default-removed-ticks npm run test:e2e -- --grep "COST-02:" -> 2 ["src/draft.ts(33,29): error TS5076: '??' and '&&' operations cannot be mixed without parentheses."]
src/store.ts:83:export const store = createStore(() => window.localStorage);
Error: No tests found
?? .audit-tmp/
````
</details>

**16. Bash** 
````
cd /work/tripboard/.audit-tmp; export PORT=4791
sed -i "s/window.addEventListener('storage', onStorage)/void 0/" src/store.ts; npm run test:e2e -- --grep "DEC-STORE:" 2>&1 | grep -E "passed|failed$"; cp ../src/store.ts src/store.ts
node -e '
for(let a=999999999;a>999000000;a--){for(const r of [99999999999,99999999937,99999999501]){const x=BigInt(a)*BigInt(r);const e=(x+500000n)/1000000n;const f=BigInt(Math.round(a*r/1e6));if(e!==f){console.log(a,r,String(e),String(f));process.exit()}}}console.log("none")'
cd ..; rm -rf .audit-tmp; git status --short; echo clean
````
<details><summary>result, 126 chars</summary>

````
    Error: expect(locator).toContainText(expected) failed
  1 failed
999999027 99999999501 99999902201000 99999902201001
clean
````
</details>

**17. Bash** 
````
cd /work/tripboard; cat >> /work/handoff/worklog.md <<'EOF'
- minor: audit of a partly built product. POL-PHONE and DEC-STACK verify via tests named for unbuilt behaviors (PHONE-01:, SAVE-01:), and some asserts need unbuilt features (COST-04 "unaffected by search"). The skill's verdicts (good/weak/not runnable; holds/code bug/stale/contradiction) have no "waits for an unbuilt node". I reported "not runnable (not built yet)". Wanted: a named verdict and a line on how to treat rules whose check arrives later.
- minor: SKILL step 3 calls a verification weak when an `asserts` entry is untested or it passes with the behavior broken; minimalism.md also wants every stated property pinned. For constraints with no assert (POL-UI maxlength, COST-03 exception) I had to choose; I counted them as weak.
- minor: the skill does not say how to treat unbuilt nodes that already bind built behavior (SAVE-02 states what an open form does after another tab's change). I cited it as context, without a verdict.
EOF
grep -n "data-entry=\|const entryButton\|useEffect(() => what\|badInput\|time.current" src/TripView.tsx src/EntryForm.tsx; grep -n "commit((trip) => trip && setRate" src/Rates.tsx; grep -n "PHONE-01\|SAVE-01" specgraph/nodes/*/{POL-PHONE,DEC-STACK}.json; grep -n "drop-before\|drop-end" src/styles.css; git status --short
````
<details><summary>result, 813 chars</summary>

````
src/TripView.tsx:48:  const entryButton = (id: string, action: string) => `[data-entry="${id}"] [data-action="${action}"]`;
src/TripView.tsx:111:                    data-entry={entry.id}
src/EntryForm.tsx:19:  useEffect(() => what.current?.focus(), []);
src/EntryForm.tsx:24:    if (time.current?.validity.badInput) return setError('Time is incomplete.');
42:          commit((trip) => trip && setRate(trip, currency, value), group.current);
specgraph/nodes/policies/POL-PHONE.json:10:      "command": "npm run test:e2e -- --grep \"PHONE-01:\"",
specgraph/nodes/decisions/DEC-STACK.json:10:      "command": "npm run test:e2e -- --grep \"SAVE-01:\"",
24:.day li.drop-before { border-top-color: #1a5fb4; box-shadow: 0 -3px 0 #1a5fb4; }
25:.day.drop-end > ul { border-bottom: 5px solid #1a5fb4; min-height: 0.5rem; }
````
</details>

**Audit result for ENTRY, MOVE and COST:** all 47 end-to-end and 21 unit tests pass, but I found two code bugs, one contradiction in the spec, and several checks that miss breakage. `ursus check --strict` and `ursus lint` are clean. I changed nothing in the repository; all edits and probes ran in a temporary copy that I've removed.

## Findings

1. **A partly typed time can be saved as no time (ENTRY-01, code bug).** Open Edit on an entry, type only part of the time, then let another tab move that entry to another day. The form is rebuilt, the partial time disappears and focus jumps to What. Save then stores `time: ""` with no alert. It needs two tabs at once, so it's an edge case.
2. **A quote mark in an entry id blanks the app (MOVE-02, latent code bug).** With the id `x"1`, pressing Move down throws `'[data-entry="x"1"] …' is not a valid selector` and the whole page disappears (`src/TripView.tsx:48`). DOM-TRIP allows any string up to 64 characters. The app's own ids are safe, so this would take imported (not built yet) or hand-edited data.
3. **Invalid rate text removes a saved rate (COST-03 contradicts POL-UI).** With USD = 0.92 stored, typing `abc` leaves `rates: {}`. COST-03 requires this ("no rate, if not valid"), and the code follows it (`src/Rates.tsx:42`). POL-UI says "Invalid input saves nothing".

## Verdicts

"Not mutated" means I judged the check by reading its tests and running it.

| Node | Claims | Verification | Evidence |
|---|---|---|---|
| ENTRY-01 | **code bug** | good | finding 1; removing note trimming fails the tests |
| ENTRY-02 | holds (shares the form in finding 1) | good, not mutated | 2 tests pass |
| ENTRY-03 | holds | good, not mutated | 1 test passes |
| MOVE-01 | holds | **weak** | deleting both CSS rules that show the landing place still passes 7/7; tests check only class names |
| MOVE-02 | **code bug** (latent) | good, not mutated | finding 2 |
| COST-01 | holds | good | breaking alert clearing fails a test |
| COST-02 | holds | good, not mutated | 6 tests pass |
| COST-03 | holds, but **contradicts POL-UI** | **weak** | keeping refused text even after a rate exists still passes 4/4 |
| COST-04 | holds | **weak** | "unaffected by search" has no test, because search isn't built |
| COST-05 | holds | good, not mutated | 1 test passes |
| DEC-STORE | holds for what's built | **weak** | removing the `storage` listener passes all 8 store tests; `tabs.spec.ts` catches it, but the node doesn't run it |
| DEC-SCOPE | holds | manual review only | no extra actions in `src/` |
| DEC-STACK | holds | **not runnable yet** (command part) | `--grep "SAVE-01:"` finds no tests; a search of `src/` found no network calls or secure-context APIs |
| POL-UI | **contradicts COST-03** | **weak** | removing every `maxlength` in the entry form, or the traveller one, still passes 47/47 |
| POL-PHONE | holds for what's built | **not runnable yet** | `--grep "PHONE-01:"` finds no tests; `phone.spec.ts` has a `POL-PHONE:` test the node doesn't name |
| DOM-TRIP | holds for what I checked, except as above | **not runnable yet** | waits for the file format (API-FILE) |
| DOM-MONEY | holds | **weak** | see below |

**The DOM-MONEY gap:** replacing the BigInt conversion with floating-point `Math.round` passes all 10 balance tests. For amount 999999027 at rate 99999999501 (both within limits), that version is one cent off.

## Recommendations (your call)

- **Finding 1:** fix the code, so the form keeps its input when its entry changes day. SAVE-02, not built yet, also says an open form keeps what was typed.
- **Finding 2:** fix the code by escaping the id (`CSS.escape`) or finding the element without a selector string.
- **Finding 3:** I'd amend POL-UI or COST-03 to say that live-saved rate fields are an exception, if removing the rate is what you want.
- **Weak checks:**
  - Assert that the landing mark is visible.
  - Test the length limits.
  - Add the large-number rounding case.
  - Test that refused text gives way to a rate set elsewhere.
  - Add `tabs.spec.ts` to DEC-STORE's verification.
- **POL-PHONE:** until PHONE-01 is built, point its verification at the existing `POL-PHONE:` test.

## Behaviour and open cases

I found no extra user actions that the graph doesn't cover. Closing an edit form when another tab removes its entry is built and tested, and is described by SAVE-02.

The work log is in `/work/handoff/worklog.md`.
