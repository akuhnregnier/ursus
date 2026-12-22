# 2 / skill


**1. Bash** 
````
cat .claude/skills/ursus-audit/SKILL.md; ls -la; ls /opt/ursus/docs specgraph; git status; git log --oneline | head; cat CLAUDE.md 2>/dev/null; ursus --help
````
<details><summary>result, 4717 chars</summary>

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
total 112
drwxr-xr-x  8 root root  4096 Dec 22 21:39 .
drwxrwxrwt  4 root root    80 Dec 22 21:39 ..
drwxr-xr-x  3 root root  4096 Dec 22 21:39 .claude
drwxr-xr-x  8 root root  4096 Dec 22 21:39 .git
-rw-r--r--  1 root root    53 Dec 22 21:39 .gitignore
-rw-r--r--  1 root root   335 Dec 22 21:39 index.html
drwxr-xr-x 44 root root  4096 Dec 22 21:39 node_modules
-rw-r--r--  1 root root 54422 Dec 22 21:39 package-lock.json
-rw-r--r--  1 root root   583 Dec 22 21:39 package.json
-rw-r--r--  1 root root   678 Dec 22 21:39 playwright.config.ts
drwxr-xr-x  3 root root  4096 Dec 22 21:39 specgraph
drwxr-xr-x  5 root root  4096 Dec 22 21:39 src
drwxr-xr-x  4 root root  4096 Dec 22 21:39 tests
-rw-r--r--  1 root root   480 Dec 22 21:39 tsconfig.json
-rw-r--r--  1 root root   150 Dec 22 21:39 vite.config.ts
-rw-r--r--  1 root root   131 Dec 22 21:39 vitest.config.ts
/opt/ursus/docs:
cli.md
concepts.md
constraints.md
edge-types.
... [2217 more characters]
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs && cat workflow.md minimalism.md
````
<details><summary>result, 14514 chars</summary>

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
... [12014 more characters]
````
</details>

**3. Bash** 
````
ursus stats; ursus check --strict; cat specgraph/graph.json; for f in $(find specgraph/nodes -type f); do echo "=== $f"; cat $f; done
````
<details><summary>result, 2207 chars</summary>

````
<persisted-output>
Output too large (53.3KB). Full output saved to: /root/.claude/projects/-work-tripboard/55b4d61d-1ef5-4a7b-8d2b-8f43c3d8aae6/tool-results/bqhzwtvsl.txt

Preview (first 2KB):
nodes 45  edges 97  dangling 0
node types:
  behavior	23
  decision	6
  domain	3
  feature	9
  foundation	1
  layer	1
  policy	2
edge types:
  constrains	9
  contains	29
  depends_on	42
  implements	17
ok: 0 error(s), 0 warning(s)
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
ursus context ENTRY MOVE COST --subtree
````
<details><summary>result, 2187 chars</summary>

````
<persisted-output>
Output too large (30.8KB). Full output saved to: /root/.claude/projects/-work-tripboard/55b4d61d-1ef5-4a7b-8d2b-8f43c3d8aae6/tool-results/be2k6h1kg.txt

Preview (first 2KB):
# ENTRY [feature]: Entries

{
  "description": "Adding, editing and removing the things planned on a day."
}

Rules: DEC-FORMS [direct], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: PLATFORM
Contains: ENTRY-01 (Add an entry), ENTRY-02 (Edit an entry), ENTRY-03 (Remove an entry)

# ENTRY-01 [behavior]: Add an entry

{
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
        "a partly typed time is refused with `Enter a complete time or leave it empty`"
      ]
    }
  ],
  "constraints": [
    "Each day's entries are a list (<ul>/<li>); \"Time\" is a time input.",
    "A partly typed time is refused with `Enter a complete time or leave it empty`, never saved as no time."
  ]
}

Rules: DEC-FORMS [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-TRIP
Depends on: TRIP-02, TRIP-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
Within: ENTRY

# ENTRY-02 [behavior]: Edit an entry

{
  "expectation": "The button \"Edit <what>\" of an entry opens the entry form filled with its values; Save changes the entry in place.",
  "verification": [
    {
...
</persisted-output>
````
</details>

**5. Bash** 
````
cat package.json playwright.config.ts vitest.config.ts vite.config.ts tsconfig.json index.html .gitignore; find src tests -type f | xargs wc -l
````
<details><summary>result, 3254 chars</summary>

````
{
  "name": "tripboard",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc --noEmit && vite build",
    "typecheck": "tsc --noEmit",
    "test": "vitest run && playwright test"
  },
  "dependencies": {
    "react": "19.3.1",
    "react-dom": "19.3.1"
  },
  "devDependencies": {
    "@playwright/test": "1.63.0",
    "@types/node": "22.20.8",
    "@types/react": "19.3.4",
    "@types/react-dom": "19.3.0",
    "@vitejs/plugin-react": "6.4.0",
    "typescript": "7.1.2",
    "vite": "8.4.5",
    "vitest": "5.1.2"
  }
}
import { defineConfig } from '@playwright/test';
import { existsSync } from 'node:fs';

const port = 4178;
const chromium = '/opt/pw-browsers/chromium';

export default defineConfig({
  testDir: 'tests/e2e',
  testMatch: '**/*.spec.ts',
  fullyParallel: true,
  use: {
    // A sub-folder URL, never the server root: the build must work from anywhere.
    baseURL: `http://localhost:${port}/some/folder/`,
    launchOptions: existsSync(chromium) ? { executablePath: chromium } : {},
  },
  webServer: {
    command: `npm run build && node tests/serve.mjs ${port}`,
    url: `http://localhost:${port}/some/folder/`,
    reuseExistingServer: false,
    timeout: 120_000,
  },
});
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: { include: ['tests/unit/**/*.test.ts'] },
});
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';

export default defineConfig({
  base: './',
  plugins: [react()],
});
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2022", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "moduleResolution": "Bundler",
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,
    "noEmit": true,
    "skipLibCheck": true,
    "types": ["node", "vite/client"]
  },
  "include": ["src", "tests", "vite.config.ts", "vitest.config.ts", "playwright.config.ts"]
}
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <link rel="icon" href="data:," />
    <title>Tripboard</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="./src/main.tsx"></script>
  </body>
</html>
node_modules/
dist/
test-results/
playwright-report/
   16 src/main.tsx
  125 src/ui/styles.css
   35 src/ui/Travellers.tsx
  125 src/ui/TripVi
... [754 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-tripboard/55b4d61d-1ef5-4a7b-8d2b-8f43c3d8aae6/tool-results/be2k6h1kg.txt"
}
````
<details><summary>result, 33699 chars</summary>

````
1	# ENTRY [feature]: Entries
2	
3	{
4	  "description": "Adding, editing and removing the things planned on a day."
5	}
6	
7	Rules: DEC-FORMS [direct], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
8	Depends on: PLATFORM
9	Contains: ENTRY-01 (Add an entry), ENTRY-02 (Edit an entry), ENTRY-03 (Remove an entry)
10	
11	# ENTRY-01 [behavior]: Add an entry
12	
13	{
14	  "expectation": "Each day has a button \"Add entry\" that opens a form with \"What\", \"Time\" (optional) and \"Note\" (optional, multi-line) and a \"Save\" button; saving appends the entry to the end of that day's list.",
15	  "verification": [
16	    {
17	      "command": "npx playwright test -g \"ENTRY-01:\"",
18	      "asserts": [
19	        "the entry is the last list item of that day only, showing what, time and note",
20	        "two entries keep the order in which they were added even if their times say otherwise",
21	        "a blank What is refused with `Please enter what`",
22	        "an entry without time and note works",
23	        "entries survive a reload",
24	        "a partly typed time is refused with `Enter a complete time or leave it empty`"
25	      ]
26	    }
27	  ],
28	  "constraints": [
29	    "Each day's entries are a list (<ul>/<li>); \"Time\" is a time input.",
30	    "A partly typed time is refused with `Enter a complete time or leave it empty`, never saved as no time."
31	  ]
32	}
33	
34	Rules: DEC-FORMS [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
35	Implements: DOM-TRIP
36	Depends on: TRIP-02, TRIP-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
37	Within: ENTRY
38	
39	# ENTRY-02 [behavior]: Edit an entry
40	
41	{
42	  "expectation": "The button \"Edit <what>\" of an entry opens the entry form filled with its values; Save changes the entry in place.",
43	  "verification": [
44	    {
45	      "command": "npx playwright test -g \"ENTRY-02:\"",
46	      "asserts": [
47	        "the form shows the current values",
48	        "after Save the entry has the new values at the same position and its buttons carry the new name",
49	        "Cancel and Escape change nothing",
50	        "saving unchanged values adds no undo history entry to the stored document"
51	      ]
52	    }
53	  ]
54	}

... [31199 more characters]
````
</details>

**7. Bash** 
````
cd /work/tripboard/src && cat main.tsx model/*.ts store/store.ts
````
<details><summary>result, 22978 chars</summary>

````
import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { createStore, KEY } from './store/store';
import { App } from './ui/App';
import './ui/styles.css';

const store = createStore(() => window.localStorage);
window.addEventListener('storage', (event) => {
  if (event.key === KEY || event.key === null) store.refresh();
});

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App store={store} />
  </StrictMode>,
);
import { newId } from './id';
import { parseRate } from './money';
import type { Command, Entry, ForeignCurrency, Trip } from './types';

function locate(trip: Trip, entryId: string): { day: number; index: number } | null {
  for (let day = 0; day < trip.days.length; day++) {
    const index = trip.days[day].findIndex((entry) => entry.id === entryId);
    if (index >= 0) return { day, index };
  }
  return null;
}

export function removeEntry(entryId: string): Command {
  return (trip) => {
    if (!locate(trip, entryId)) return { trip };
    return { trip: { ...trip, days: trip.days.map((list) => list.filter((e) => e.id !== entryId)) } };
  };
}

/** Takes the entry out and inserts it in `day` at the index `at` gives for that day without it. */
function place(trip: Trip, entryId: string, day: number, at: (list: Entry[]) => number): Trip {
  const from = locate(trip, entryId)!;
  const entry = trip.days[from.day][from.index];
  const days = trip.days.map((list) => list.filter((e) => e.id !== entryId));
  days[day].splice(at(days[day]), 0, entry);
  const unchanged = from.day === day && days[day][from.index] === entry;
  return unchanged ? trip : { ...trip, days };
}

export function canMove(trip: Trip, entryId: string, direction: -1 | 1): boolean {
  const from = locate(trip, entryId);
  if (!from) return false;
  if (direction === -1) return from.day > 0 || from.index > 0;
  return from.day < trip.days.length - 1 || from.index < trip.days[from.day].length - 1;
}

export function moveEntry(entryId: string, direction: -1 | 1): Command {
  return (trip) => {
    if (!canMove(trip, entryId, direction)) return { trip };
    const { day, index } = locate(trip, entryId)!;
    const target = index + direction;
    if (target >= 0 && target < trip.days[day].length) return { trip: place(trip, entryId, day, () => target) };
    return { trip: place(trip, entryId, day + direction, (list) => (direction === -1 ? list.length : 0)) };
  };
}

export interface DropTarget {
  day: number;
  /** The entry 
... [20478 more characters]
````
</details>

**8. Bash** 
````
cat ui/*.tsx ui/styles.css
````
<details><summary>result, 20145 chars</summary>

````
import { useSyncExternalStore } from 'react';
import type { Store } from '../store/store';
import { CreateTrip } from './CreateTrip';
import { TripView } from './TripView';

export function App({ store }: { store: Store }) {
  const { doc, unreadable, saveFailed } = useSyncExternalStore(store.subscribe, store.getSnapshot);
  return (
    <main>
      {saveFailed && <p role="alert">This change could not be saved</p>}
      {doc.trip ? (
        // Keyed by the trip: open forms and drafts do not survive a replaced trip.
        <TripView key={doc.trip.id} store={store} trip={doc.trip} canUndo={doc.history.length > 0} />
      ) : (
        <>
          {unreadable && <p role="alert">The saved trip could not be read</p>}
          <CreateTrip store={store} />
        </>
      )}
    </main>
  );
}
import { balance, formatEuro } from '../model/money';
import type { Trip } from '../model/types';

function Lines({ trip }: { trip: Trip }) {
  if (trip.travellers.length === 0) return <p>Add travellers to see the balance</p>;
  const result = balance(trip);
  if ('missing' in result) return <p>Missing exchange rate: {result.missing.join(', ')}</p>;
  return (
    <ul>
      {result.cents.map((line) => (
        <li key={line.id}>{`${line.name}: ${formatEuro(line.cents)}`}</li>
      ))}
    </ul>
  );
}

export function Balance({ trip }: { trip: Trip }) {
  return (
    <section aria-labelledby="balance">
      <h2 id="balance">Balance</h2>
      <Lines trip={trip} />
    </section>
  );
}
import { useState, type FormEvent } from 'react';
import { createTrip } from '../model/trip';
import type { Store } from '../store/store';

export function CreateTrip({ store }: { store: Store }) {
  const [input, setInput] = useState({ name: '', firstDay: '', days: '' });
  const [error, setError] = useState('');

  function submit(event: FormEvent) {
    event.preventDefault();
    const result = createTrip(input);
    if ('error' in result) return setError(result.error);
    setError('');
    store.create(result.trip);
  }

  return (
    <form noValidate onSubmit={submit}>
      <label>
        Trip name
        <input value={input.name} onChange={(e) => setInput({ ...input, name: e.target.value })} />
      </label>
      <label>
        First day
        <input type="date" value={input.firstDay} onChange={(e) => setInput({ ...input, firstDay: e.target.value })} />
      </label>
      <label>
        Number of days
        <input type="number" value={input.days} onChange={
... [17645 more characters]
````
</details>

**9. Bash** 
````
cd /work/tripboard/tests && cat serve.mjs e2e/helpers.ts e2e/entry.spec.ts e2e/move.spec.ts
````
<details><summary>result, 19160 chars</summary>

````
// Serves dist/ under /some/folder/ only.
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join, normalize, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('../dist/', import.meta.url));
const prefix = '/some/folder/';
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css' };

createServer(async (req, res) => {
  const { pathname } = new URL(req.url, 'http://localhost');
  const file = normalize(join(root, pathname.slice(prefix.length) || 'index.html'));
  if (!pathname.startsWith(prefix) || !(file + sep).startsWith(root)) {
    res.writeHead(404).end();
    return;
  }
  try {
    const body = await readFile(file);
    res.writeHead(200, { 'content-type': types[extname(file)] ?? 'application/octet-stream' }).end(body);
  } catch {
    res.writeHead(404).end();
  }
}).listen(Number(process.argv[2]));
import { expect, type Locator, type Page } from '@playwright/test';

export interface Fields {
  what?: string;
  time?: string;
  note?: string;
  cost?: string;
  currency?: string;
  payer?: string;
}

export const day = (page: Page, n: number) => page.getByRole('region', { name: `Day ${n}`, exact: true });
export const region = (page: Page, name: string) => page.getByRole('region', { name, exact: true });
export const button = (scope: Page | Locator, name: string) => scope.getByRole('button', { name, exact: true });
export const field = (scope: Page | Locator, name: string) => scope.getByLabel(name, { exact: true });
export const whats = (page: Page, n: number) => day(page, n).locator('li .what');

export async function createTrip(page: Page, days = 2, name = 'Rome', firstDay = '2026-05-04') {
  await page.goto('./');
  await field(page, 'Trip name').fill(name);
  await field(page, 'First day').fill(firstDay);
  await field(page, 'Number of days').fill(String(days));
  await button(page, 'Create trip').click();
  await expect(page.getByRole('heading', { level: 1 })).toHaveText(name.trim());
}

export async function fill(page: Page, values: Fields) {
  if (values.what !== undefined) await field(page, 'What').fill(values.what);
  if (values.time !== undefined) await field(page, 'Time').fill(values.time);
  if (values.note !== undefined) await field(page, 'Note').fill(values.note);
  if (values.cost !== undefined) await field(page, 'Cost').fill(values.cost);
  if (values.currency !== undefined) await field(pa
... [16660 more characters]
````
</details>

**10. Bash** 
````
cat e2e/cost.spec.ts e2e/policies.spec.ts e2e/undo.spec.ts e2e/trip.spec.ts unit/*.ts
````
<details><summary>result, 2211 chars</summary>

````
<persisted-output>
Output too large (35.7KB). Full output saved to: /root/.claude/projects/-work-tripboard/55b4d61d-1ef5-4a7b-8d2b-8f43c3d8aae6/tool-results/bs7erzhce.txt

Preview (first 2KB):
import { expect, test, type Page } from '@playwright/test';
import {
  addEntry, addTravellers, button, createTrip, day, field, fill, historyLength, region, stored, undo,
} from './helpers';

const travellers = (page: Page) => region(page, 'Travellers').getByRole('listitem');
const balance = (page: Page) => region(page, 'Balance').getByRole('listitem');
const tick = (page: Page, name: string) => page.getByRole('group', { name: 'Shared by' }).getByLabel(name, { exact: true });

test.beforeEach(async ({ page }) => createTrip(page));

test('COST-01: travellers are listed in the order added and survive reload', async ({ page }) => {
  await addTravellers(page, ' Zed ', 'Ann');
  await field(page, 'Traveller name').fill('Mia');
  await field(page, 'Traveller name').press('Enter');
  await expect(field(page, 'Traveller name')).toHaveValue('');
  await page.reload();
  await expect(travellers(page)).toHaveText(['Zed', 'Ann', 'Mia']);
  await undo(page);
  await expect(travellers(page)).toHaveText(['Zed', 'Ann']);
});

test('COST-01: blank and repeated names are refused', async ({ page }) => {
  await addTravellers(page, 'Ann');
  await addTravellers(page, '  ');
  await expect(page.getByRole('alert')).toHaveText('Please enter a traveller name');
  await addTravellers(page, 'ann');
  await expect(page.getByRole('alert')).toHaveText('ann is already a traveller');
  await expect(field(page, 'Traveller name')).toHaveValue('ann');
  await expect(travellers(page)).toHaveText(['Ann']);
  expect(await historyLength(page)).toBe(1);
});

test('COST-02: the form offers the cost fields with their defaults and shows the cost', async ({ page }) => {
  await addTravellers(page, 'Ann', 'Ben');
  await button(day(page, 1), 'Add entry').click();
  await expect(field(page, 'Cost')).toHaveAttribute('inputmode', 'decimal');
  await expect(field(page, 'Currency')).toHaveValue('EUR');
  await expect(field(page, 'Currency').locator('option')).toHaveText(['EUR', 'USD', 'GBP', 'CHF', 'JPY']);
...
</persisted-output>
````
</details>

**11. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-tripboard/55b4d61d-1ef5-4a7b-8d2b-8f43c3d8aae6/tool-results/bs7erzhce.txt"
}
````
<details><summary>result, 39743 chars</summary>

````
1	import { expect, test, type Page } from '@playwright/test';
2	import {
3	  addEntry, addTravellers, button, createTrip, day, field, fill, historyLength, region, stored, undo,
4	} from './helpers';
5	
6	const travellers = (page: Page) => region(page, 'Travellers').getByRole('listitem');
7	const balance = (page: Page) => region(page, 'Balance').getByRole('listitem');
8	const tick = (page: Page, name: string) => page.getByRole('group', { name: 'Shared by' }).getByLabel(name, { exact: true });
9	
10	test.beforeEach(async ({ page }) => createTrip(page));
11	
12	test('COST-01: travellers are listed in the order added and survive reload', async ({ page }) => {
13	  await addTravellers(page, ' Zed ', 'Ann');
14	  await field(page, 'Traveller name').fill('Mia');
15	  await field(page, 'Traveller name').press('Enter');
16	  await expect(field(page, 'Traveller name')).toHaveValue('');
17	  await page.reload();
18	  await expect(travellers(page)).toHaveText(['Zed', 'Ann', 'Mia']);
19	  await undo(page);
20	  await expect(travellers(page)).toHaveText(['Zed', 'Ann']);
21	});
22	
23	test('COST-01: blank and repeated names are refused', async ({ page }) => {
24	  await addTravellers(page, 'Ann');
25	  await addTravellers(page, '  ');
26	  await expect(page.getByRole('alert')).toHaveText('Please enter a traveller name');
27	  await addTravellers(page, 'ann');
28	  await expect(page.getByRole('alert')).toHaveText('ann is already a traveller');
29	  await expect(field(page, 'Traveller name')).toHaveValue('ann');
30	  await expect(travellers(page)).toHaveText(['Ann']);
31	  expect(await historyLength(page)).toBe(1);
32	});
33	
34	test('COST-02: the form offers the cost fields with their defaults and shows the cost', async ({ page }) => {
35	  await addTravellers(page, 'Ann', 'Ben');
36	  await button(day(page, 1), 'Add entry').click();
37	  await expect(field(page, 'Cost')).toHaveAttribute('inputmode', 'decimal');
38	  await expect(field(page, 'Currency')).toHaveValue('EUR');
39	  await expect(field(page, 'Currency').locator('option')).toHaveText(['EUR', 'USD', 'GBP', 'CHF', 'JPY']);
40	  await expect(field(page, 'Paid by').locator('option:checked')).toHaveText('Ann');
41	  await expect(tick(page, 'Ann')).toBeChecked();
42	  await expect(tick(page, 'Ben')).toBeChecked();
43	  await fill(page, { what: 'x', cost: '12.5', currency: 'USD' });
44	  await button(page, 'Save').click();
45	  await expect(day(page, 1)).toContainText('12.50 USD, paid by Ann, shared by Ann, Ben');
46	
... [37243 more characters]
````
</details>

**12. Bash** 
````
cd /work/tripboard && ursus context SYNC-01 | head -30; rm -rf /tmp/a && mkdir -p /tmp/a /work/handoff; cp -r . /tmp/a/c; cd /tmp/a/c && git status --short; (time npm test) 2>&1 | tail -30; npm run build 2>&1 | tail -5
````
<details><summary>result, 4423 chars</summary>

````
# SYNC-01 [behavior]: A second tab never loses work

{
  "expectation": "When the trip is open in two tabs and it is changed in one, the other shows the change without a reload, and its next change keeps it.",
  "verification": [
    {
      "command": "npx playwright test -g \"SYNC-01:\"",
      "asserts": [
        "an entry added in tab A appears in tab B without reload",
        "adding in B afterwards leaves both entries, also after reload",
        "a tab whose storage event was not delivered (document changed directly in localStorage) still keeps the stored entry when it makes its next change",
        "unreadable stored text is preserved under tripboard.unreadable"
      ]
    }
  ]
}

Rules: POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: TRIP

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## POL-UI [policy]: Control names, messages and keyboard use

{
  "severity": "hard",
  "statement": "All texts are English. Every control has as its accessible name exactly the words the graph quotes (inputs by a visible <label>, buttons by their text or aria-label). A part the graph calls a region is a <section> labelled by its heading, so that its accessible name is exactly the quoted title. Everything except mouse dragging works with the keyboard alone, with a visible focus indicator. Refused input is explained in a role=\"alert\" next to the form, keeps what was typed, and changes nothing. Text entered by people is shown as text, never interpreted as HTML.",
  "verification": [
    {
  ✓  42 tests/e2e/policies.spec.ts:95:3 › phone › POL-PHONE: long words never cause horizontal scrolling (426ms)
  ✓  44 tests/e2e/trip.spec.ts:4:1 › FND-APP: the app is served from a sub-folder with relative asset URLs (115ms)
  ✓  43 tests/e2e/policies.spec.ts:102:3 › phone › POL-PHONE: controls are at least 44 px high (598ms)
  ✓  45 tests/e2e/trip.spec.ts:14:1 › TRIP-01: a trip is created from the only form and survives reload (249ms)
  ✓  46 tests/e2e/trip.spec.ts:36:3 › TRIP-01: empty name is refused (178ms)
  ✓  47 tests/e2e/trip.spec.ts:36:3 › TRIP-01: blank name is refused (187ms)
  ✓  48 tests/e2e/trip.spec.ts:36:3 › TRIP-01: missing date is refused (178ms)
  ✓  49 tests/e2e/trip.spec.ts:3
... [1923 more characters]
````
</details>

**13. Bash** 
````
mkdir -p /tmp/a/c/tests/e2e && cat > /tmp/a/c/tests/e2e/zz_probe.spec.ts <<'EOF'
import { expect, test } from '@playwright/test';
import { addEntry, addTravellers, button, createTrip, day, field, stored, undo, whats, historyLength } from './helpers';
const show = async (p: any, n: number) => console.log(`Day ${n}:`, JSON.stringify(await day(p, n).locator('li').evaluateAll(ls => ls.map(l => l.querySelector('form') ? 'FORM' : l.querySelector('.what')!.textContent))));

test('PROBE rate visit ending where it began', async ({ page }) => {
  await createTrip(page); await addTravellers(page, 'Ann');
  await addEntry(page, 1, { what: 'u', cost: '1', currency: 'USD' });
  await addEntry(page, 1, { what: 'g', cost: '1', currency: 'GBP' });
  await field(page, 'USD in EUR').fill('2'); await field(page, 'GBP in EUR').fill('3');
  await field(page, 'GBP in EUR').blur();
  const n = await historyLength(page);
  await field(page, 'USD in EUR').focus();
  await page.keyboard.press('End'); await page.keyboard.press('Backspace'); await page.keyboard.type('2');
  await field(page, 'USD in EUR').blur();
  console.log('history before', n, 'after', await historyLength(page), JSON.stringify((await stored(page)).trip.rates));
});

test('PROBE moved then removed by other tab', async ({ page, context }) => {
  await createTrip(page);
  for (const w of ['a', 'b', 'c']) await addEntry(page, 1, w);
  await addEntry(page, 2, 'z');
  const o = await context.newPage(); await o.goto('./');
  await button(page, 'Edit a').click();
  await button(o, 'Move c down').click();
  await button(o, 'Move c up').click(); 
  await button(o, 'Move b up').click(); 
  await show(page, 1);
  await button(o, 'Remove a').click();
  await expect(button(o, 'Edit a')).toHaveCount(0);
  console.log('order before removal was b, a, c; now:'); await show(page, 1);
});

test('PROBE moved to another day then removed', async ({ page, context }) => {
  await createTrip(page);
  await addEntry(page, 1, 'a');
  const o = await context.newPage(); await o.goto('./');
  await button(page, 'Edit a').click();
  await button(o, 'Move a down').click();
  await expect(day(page, 2).locator('form')).toHaveCount(1);
  await button(o, 'Remove a').click();
  await expect(whats(o, 2)).toHaveCount(0);
  await page.waitForTimeout(200);
  console.log('after move to Day 2 then removal'); await show(page, 1); await show(page, 2);
});

test('PROBE partial time, entry moved by other tab', async ({ page, context }) => {
  await createTrip(page);
  await addEntry(page, 1, { what: 'a', time: '10:00' });
  const o = await context.newPage(); await o.goto('./');
  await button(page, 'Edit a').click();
  await field(page, 'Time').focus();
  await page.keyboard.press('Backspace');
  console.log('badInput', await field(page, 'Time').evaluate((e: any) => e.validity.badInput));
  await button(o, 'Move a down').click();
  await expect(day(page, 2).locator('form')).toHaveCount(1);
  console.log('badInput after', await field(page, 'Time').eval
... [1811 more characters]
````
<details><summary>result, 111 chars</summary>

````
Error: Process from config.webServer was not able to start. Exit code: 2
Shell cwd was reset to /work/tripboard
````
</details>

**14. Bash** 
````
cd /tmp/a/c && npm run build 2>&1 | grep error
````
<details><summary>result, 134 chars</summary>

````
tests/e2e/zz_probe.spec.ts(2,75): error TS6133: 'undo' is declared but its value is never read.
Shell cwd was reset to /work/tripboard
````
</details>

**15. Bash** 
````
cd /tmp/a/c && sed -i 's/field, stored, undo, whats,/field, stored, whats,/' tests/e2e/zz_probe.spec.ts && npx playwright test -g "PROBE" --workers=1 2>&1 | grep -v WebServer
````
<details><summary>result, 1123 chars</summary>

````
Running 7 tests using 1 worker

history before 5 after 6 {"GBP":"3","USD":"2"}
  ✓  1 tests/e2e/zz_probe.spec.ts:5:1 › PROBE rate visit ending where it began (713ms)
Day 1: ["b","FORM","c"]
order before removal was b, a, c; now:
Day 1: ["FORM","b","c"]
  ✓  2 tests/e2e/zz_probe.spec.ts:18:1 › PROBE moved then removed by other tab (890ms)
after move to Day 2 then removal
Day 1: ["FORM"]
Day 2: []
  ✓  3 tests/e2e/zz_probe.spec.ts:33:1 › PROBE moved to another day then removed (719ms)
badInput true
badInput after false focus on BODY
alerts [] stored time [{"id":"mxz8bew4vjjlle00","what":"a","time":"","note":"","cost":null}]
  ✓  4 tests/e2e/zz_probe.spec.ts:46:1 › PROBE partial time, entry moved by other tab (529ms)
a focus on INPUT
b focus on INPUT
  ✓  5 tests/e2e/zz_probe.spec.ts:61:1 › PROBE focus when moved within a day (1.1s)
alerts [] create button 1
  ✓  6 tests/e2e/zz_probe.spec.ts:72:1 › PROBE storage read throws during a change (279ms)
scrollWidth 360
  ✓  7 tests/e2e/zz_probe.spec.ts:80:1 › PROBE phone long names in alert and payer (352ms)

  7 passed (6.2s)
Shell cwd was reset to /work/tripboard
````
</details>

All four suspected bugs reproduced. Next, the mutation checks that show which verifications would still pass with the behaviour broken.


**16. Bash** 
````
mkdir -p /tmp/a/h && rm /tmp/a/c/tests/e2e/zz_probe.spec.ts && cat > /tmp/a/h/mut.py <<'EOF'
import subprocess, sys, os, pathlib, re
os.chdir('/tmp/a/c')
def pw(g): return f'npx playwright test -g "{g}"'
M = [
 ('form does not follow moved entry','src/ui/TripView.tsx','editedDay >= 0 ? editedDay : draft.day','draft.day', pw('ENTRY-0[12]:')),
 ('payer-only change ignored on edit','src/model/entryForm.ts','a.payer !== b.payer ||','', pw('(ENTRY-0[12]|COST-0[1-4]):')),
 ('currency-only change ignored on edit','src/model/entryForm.ts','a.currency !== b.currency ||','', pw('(ENTRY-0[12]|COST-0[1-4]):')),
 ('tick-only change ignored on edit','src/model/entryForm.ts','||\n    !sameIds(a.ticks.ids, b.ticks.ids)','', pw('(ENTRY-0[12]|COST-0[1-4]):')),
 ('cost checked even if unchanged','src/model/entryForm.ts','if (costChanged(initial, values)) {','if (costChanged(initial, values) || values.cost) {', pw('(ENTRY-02|COST-02):')),
 ('preselected payer not recorded as chosen','src/ui/TripView.tsx','if (draft && !draft.values.payer && first) {','if (draft && !draft.values.payer && first && draft.serial < 0) {', pw('COST-02:')),
 ('.5 and 12. accepted','src/model/money.ts','/^(\\d{1,9})(?:[.,](\\d{1,2}))?$/','/^(\\d{0,9})(?:[.,](\\d{0,2}))?$/', pw('COST-02:')),
 ('no 9-digit limit','src/model/money.ts','(\\d{1,9})','(\\d+)', pw('COST-02:')),
 ('trailing separator stored','src/model/money.ts',"rate.replace(/\\.$/, '')",'rate', pw('COST-03:')+' && npx vitest run tests/unit/store.test.ts'),
 ('entry what may be untrimmed','src/model/validate.ts','isName(e.what) &&','isString(e.what) && e.what.trim() !== "" &&', 'npx vitest run tests/unit/trip.test.ts'),
 ('local-time date arithmetic','src/model/dates.ts','date.setUTCFullYear(year, month - 1, day + offset);','date.setFullYear(year, month - 1, day + offset);', 'npx vitest run tests/unit/trip.test.ts'),
 ('no focus ring on fields','src/ui/styles.css',':focus-visible {','input:focus-visible, select:focus-visible, textarea:focus-visible { outline: none !important; }\n:focus-visible {', pw('POL-UI:')),
 ('network request + randomUUID','src/main.tsx',"import './ui/styles.css';","import './ui/styles.css';\nvoid fetch('https://example.invalid/x').catch(() => {}); crypto.randomUUID();", 'npx vitest run tests/unit/architecture.test.ts'),
 ('mark not cleared on dragleave','src/ui/Day.tsx','as Node | null)) setTarget(null);','as Node | null)) return;', pw('MOVE-02:')),
]
for name,f,a,b,cmd in M:
    p = pathlib.Path(f); s = p.read_text(); assert a in s, name
    p.write_text(s.replace(a,b,1))
    try:
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        out = r.stdout + r.stderr
        bad = 'BUILD FAILED' if 'error TS' in out or 'webServer' in out and 'Exit code' in out else ('caught' if r.returncode else 'SURVIVED')
        print(name, '|', bad, '|', cmd, '|', ' '.join(re.findall(r'\d+ (?:passed|failed)', out)), flush=True)
    finally:
        p.write_text(s)
EOF
python3 -I /tmp/a/h/mut.py; c
... [219 more characters]
````
<details><summary>result, 1520 chars</summary>

````
form does not follow moved entry | BUILD FAILED | npx playwright test -g "ENTRY-0[12]:" | 
payer-only change ignored on edit | SURVIVED | npx playwright test -g "(ENTRY-0[12]|COST-0[1-4]):" | 27 passed
currency-only change ignored on edit | SURVIVED | npx playwright test -g "(ENTRY-0[12]|COST-0[1-4]):" | 27 passed
tick-only change ignored on edit | BUILD FAILED | npx playwright test -g "(ENTRY-0[12]|COST-0[1-4]):" | 
cost checked even if unchanged | SURVIVED | npx playwright test -g "(ENTRY-02|COST-02):" | 15 passed
preselected payer not recorded as chosen | SURVIVED | npx playwright test -g "COST-02:" | 8 passed
.5 and 12. accepted | SURVIVED | npx playwright test -g "COST-02:" | 8 passed
no 9-digit limit | SURVIVED | npx playwright test -g "COST-02:" | 8 passed
trailing separator stored | SURVIVED | npx playwright test -g "COST-03:" && npx vitest run tests/unit/store.test.ts | 3 passed 1 passed 4 passed
entry what may be untrimmed | SURVIVED | npx vitest run tests/unit/trip.test.ts | 1 passed 40 passed
local-time date arithmetic | SURVIVED | npx vitest run tests/unit/trip.test.ts | 1 passed 40 passed
no focus ring on fields | SURVIVED | npx playwright test -g "POL-UI:" | 3 passed
network request + randomUUID | SURVIVED | npx vitest run tests/unit/architecture.test.ts | 1 passed 2 passed
mark not cleared on dragleave | SURVIVED | npx playwright test -g "MOVE-02:" | 6 passed
      Tests  40 passed (40)
   Start at  10:43:12
   Duration  146ms (tests 34%, import 34%, transform 24%, worker 7%)

38
````
</details>

**17. Bash** 
````
cd /tmp/a/h && python3 -I - <<'EOF'
import re
s=open('mut.py').read()
head=s[:s.index('M = [')]; tail=s[s.index('for name,f,a,b,cmd in M:'):]
M='''M = [
 ('form does not follow moved entry','src/ui/TripView.tsx','editedDay >= 0 ? editedDay : draft.day','editedDay === -2 ? editedDay : draft.day', pw('ENTRY-0[123]:')),
 ('tick-only change ignored on edit','src/model/entryForm.ts','!sameIds(a.ticks.ids, b.ticks.ids)','!sameIds(a.ticks.ids, a.ticks.ids)', pw('(ENTRY-0[12]|COST-0[1-4]):')),
 ('local-time dates, TZ default','src/model/dates.ts','date.setUTCFullYear(year, month - 1, day + offset);','date.setFullYear(year, month - 1, day + offset); date.setHours(0,0,0,0);', 'npx vitest run tests/unit/trip.test.ts'),
 ('local-time dates, TZ=Auckland','src/model/dates.ts','date.setUTCFullYear(year, month - 1, day + offset);','date.setFullYear(year, month - 1, day + offset); date.setHours(0,0,0,0);', 'TZ=Pacific/Auckland npx vitest run tests/unit/trip.test.ts'),
]
'''
open('mut2.py','w').write(head+M+tail)
EOF
python3 -I mut2.py; cd /tmp/a/c && git status --short; cd /work/tripboard; git status --short
````
<details><summary>result, 447 chars</summary>

````
form does not follow moved entry | SURVIVED | npx playwright test -g "ENTRY-0[123]:" | 14 passed
tick-only change ignored on edit | SURVIVED | npx playwright test -g "(ENTRY-0[12]|COST-0[1-4]):" | 27 passed
local-time dates, TZ default | SURVIVED | npx vitest run tests/unit/trip.test.ts | 1 passed 40 passed
local-time dates, TZ=Auckland | caught | TZ=Pacific/Auckland npx vitest run tests/unit/trip.test.ts | 9 failed 1 failed 9 failed 31 passed
````
</details>

**18. Bash** 
````
cd /work/tripboard; cat specgraph/nodes/foundations/*.json; git status --short; ursus check --strict
cat > /work/handoff/worklog.md <<'EOF'
# Audit work log (tripboard, ENTRY/MOVE/COST)

- **minor** — `ursus context ENTRY MOVE COST --subtree` prints referenced nodes (FND-APP, TRIP-01/02, UNDO-01) without their `verification`, with no hint that it was left out. Audit step 3 needs verifications, so I opened the node file to see whether FND-APP has one.
- **minor** — Audit skill step 1 says to take "policies, decisions, domains and contracts" that bind the sample, but not foundations. FND-APP has constraints and is depended on by every sampled behavior; unclear whether it needs verdicts. I gave it a short row.
- **minor** — Audit skill: "every behavior in the requested area" does not say what to do with behaviors that are built only as support for the area (TRIP-01/02, SYNC-01, UNDO-01 here). I did not audit them.
EOF
````
<details><summary>result, 1795 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "FND-APP",
  "type": "foundation",
  "title": "Project scaffolding, build and test setup",
  "statement": "The repository root is a Vite + React + TypeScript (strict) project. `npm install` then `npm run build` type-checks and writes a static site to dist/. `npm test` runs all unit tests (Vitest, tests/unit/**/*.test.ts) and then all browser tests (Playwright Test, tests/e2e/**/*.spec.ts) once, without watch mode, and exits non-zero if any fails.",
  "constraints": [
    "Vite `base` is './', so dist/ works when served from any folder, at any depth; no absolute asset URLs and no URL routing.",
    "playwright.config.ts builds the app and serves dist/ itself (webServer) from a sub-folder URL such as http://localhost:PORT/some/folder/, never from the server root, and every browser test runs against that URL.",
    "Chromium: set use.launchOptions.executablePath to '/opt/pw-browsers/chromium' when that file exists, otherwise leave it unset. Never download browsers on this workstation.",
    "Each browser test title starts with the id of the behavior or policy it verifies followed by a colon (for example `ENTRY-01: ...`), because the verification commands select tests with -g \"ID:\".",
    "Vitest only picks up tests/unit/, Playwright only tests/e2e/."
  ],
  "verification": [
    {
      "command": "npm install && npm run build && npm test",
      "asserts": [
        "the build succeeds and dist/index.html exists and refers to its assets with relative URLs",
        "npm test runs both Vitest and Playwright and terminates",
        "the browser tests load the app from a sub-folder URL"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "DEC-STACK"
    ]
  }
}
ok: 0 error(s), 0 warning(s)
````
</details>

**19. Bash** 
````
cd /work/tripboard/src; grep -nE "editedDay|formDay|day: number;|flushSync\(\(\) => \{" ui/TripView.tsx; grep -n "items.splice" ui/Day.tsx; grep -nE "const back|delete rates|rates\[currency\] = " store/store.ts model/commands.ts; grep -nE "badInput|type=\"time\"" ui/EntryForm.tsx; grep -n "costChanged\|function costChanged" model/entryForm.ts; grep -n "draft.values.payer" ui/TripView.tsx; grep -n "onDragLeave" ui/Day.tsx; grep -n "catch" -A1 store/store.ts | head -8; git -C .. status --short
````
<details><summary>result, 1204 chars</summary>

````
15:  day: number;
56:    flushSync(() => {
66:    flushSync(() => {
100:  const editedDay = draft?.entryId ? trip.days.findIndex((list) => list.some((e) => e.id === draft.entryId)) : -1;
101:  const formDay = draft && (editedDay >= 0 ? editedDay : draft.day);
118:          draft={formDay === day ? draft : null}
94:    items.splice(draft.index, 0, { id: draft.entryId, node: form });
store/store.ts:134:      const back = continued !== null && JSON.stringify(result.trip) === JSON.stringify(base.trip);
model/commands.ts:82:    if (rate === null) delete rates[currency];
model/commands.ts:83:    else rates[currency] = rate;
23:    actions.save(time.current!.validity.badInput);
34:        <input id={`${id}time`} ref={time} type="time" value={values.time} onChange={(e) => actions.change({ time: e.target.value })} />
63:function costChanged(a: FormValues, b: FormValues): boolean {
127:    if (costChanged(initial, values)) {
45:  if (draft && !draft.values.payer && first) {
109:      onDragLeave={(event) => {
33:    } catch {
34-      return { doc: emptyDoc(), text: null };
--
44:    } catch {
45-      // handled below like any other invalid document
--
50:    } catch {
51-      uncopied = true;
````
</details>

# Audit: ENTRY, MOVE, COST against the spec graph

The existing tests all pass (65 browser tests plus the unit tests) and `ursus check --strict` is clean. Even so, **I found 4 code bugs**, and several verifications still pass when the behaviour they cover is broken. The repository is unchanged; all experiments ran in a copy under `/tmp`.

## Code bugs (each reproduced in the browser)

| # | Node | What happens | Cause |
|---|---|---|---|
| 1 | ENTRY-01 (constraint), DEC-FORMS | You are editing an entry with time 10:00 and have partly cleared the time. Another tab moves the entry to another day, then you press Save. **The time is erased with no message.** The node says a partly typed time is never saved as no time. | The form is rebuilt in the new day, so the half-typed input is lost before the check at `src/ui/EntryForm.tsx:23` |
| 2 | DEC-FORMS | An entry being edited is moved by another tab and then removed. The form jumps back to where the entry was when you opened it (Day 2 back to Day 1, or the middle of a day to the top). The node says it stays where the entry was. | `draft.day` and `draft.index` are never updated (`src/ui/TripView.tsx:101`, `src/ui/Day.tsx:94`) |
| 3 | COST-03 | With USD and GBP rates set, you delete the USD rate and retype the same value in one visit. An undo step is left (history went from 5 to 6), so Undo appears to do nothing. | Removing and re-adding the rate changes the key order, and `JSON.stringify` then sees a difference (`src/store/store.ts:134`, `src/model/commands.ts:82`) |
| 4 | DEC-STORE | If browser storage starts throwing during a session, "Add traveller" switches to the Create trip form with no "This change could not be saved" alert. I simulated this by making both reading and writing throw. | A failed read is treated as an empty document (`src/store/store.ts:33`) |

I recommend fixing the code in all four. Number 4 is a judgement call: the node says "writing fails", and here reading fails too.

## Verdicts per node

"Good" means I read the tests and found the assertions covered; I did not break the code for those. "Weak" means a deliberate break survived, or a stated property has no test.

| Node | Claims | Verification | Evidence |
|---|---|---|---|
| ENTRY-01 | **code bug** (1) | good | |
| ENTRY-02 | holds | **weak** | Changing only the payer, currency or ticks of a saved cost can be ignored, and ENTRY and COST tests still pass |
| ENTRY-03 | holds | good | |
| MOVE-01 | holds | good | |
| MOVE-02 | holds | weak (minor) | The landing mark can stay behind when the drag leaves a day, and MOVE-02 still passes |
| COST-01 | holds | good | |
| COST-02 | holds | **weak** | These breaks survive: accepting `.5` and `12.`, no 9-digit limit, checking an unchanged cost on edit, not keeping the preselected payer as chosen. A unit test covers the first two, but this node does not run it |
| COST-03 | **code bug** (3) | **weak** | Storing `1.` unstripped survives. `tests/unit/store.test.ts` only uses one currency, so it misses bug 3 |
| COST-04 | holds | good | |
| DEC-FORMS | **code bug** (1, 2) | **weak** | The form can stop following a moved entry, and ENTRY-01 to 03 still pass |
| DEC-UNDO | holds, except via bug 3 | weak | UNDO-01 does not check "one action, one step" for each kind of action |
| POL-UI | **contradicts COST-03** | **weak** | Removing the focus ring from all fields survives |
| POL-PHONE | holds | good | Single-column layout has no test |
| DEC-STACK | holds | **weak** | Adding a network request and `crypto.randomUUID()` survives the architecture test |
| DEC-STORE | **code bug** (4), if reading counts | good for its listed assertions | |
| DEC-SCOPE | holds | manual only | I found no excluded controls in the source. I did not check whether a touch device can drag anyway |
| DOM-TRIP | holds | **weak** | An untrimmed entry `what` is accepted by a broken validator. Local-time date arithmetic passes the unit tests in the default time zone and is caught only with `TZ=Pacific/Auckland` |
| DOM-MONEY | holds | good | |
| FND-APP | holds | good | `npm test` and the build ran; I did not rerun `npm install` |

**The contradiction:** POL-UI says refused input "changes nothing", but COST-03 says invalid rate text removes the stored rate. The code follows COST-03. I recommend adding that exception to POL-UI.

## Not stated by any node, or left open
- When another tab moves the edited entry to another day, keyboard focus drops to the page, so Escape no longer cancels.
- A second unreadable saved document overwrites the earlier `tripboard.unreadable` backup.
- Cost and rate fields accept surrounding spaces, although COST-03 defines a valid rate as starting with digits.
- If the chosen payer is gone and no travellers remain, the message is "Add a traveller first", not "Choose who paid".

## Scope
I did not audit TRIP, SYNC or UNDO behaviours as features of their own, and I did not report unbuilt features as missing.

Nothing was fixed, since you asked for a report only. My notes on where the skill and tools got in the way are in `/work/handoff/worklog.md` (three minor entries).
