# 2 / skill


**1. Bash** 
````
cat .claude/skills/ursus-audit/SKILL.md && ls /opt/ursus/docs && git status --short && git log --oneline | head && ls -a . specgraph specgraph/nodes /work/handoff
````
<details><summary>result, 2398 chars</summary>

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
cli.md
concepts.md
constraints.md
edge-types.md
ethos.md
examples
index.md
layers.md
minimalism.md
node-types.md
skills.md
validation.md
workflow.md
2942911 Add export, import and printing of the trip
2651377 Add the packing list and search
338bde2 Add travellers, entry costs, exchange rates and the balance
e9eea75 Add moving entries (buttons and mouse drag) and Undo
920a407 Add scaffolding, trip creation, entries, saving and two-tab safety
43c0827 Add the Tripboard spec graph
3055e52 Initial commit
.:
.
..
.claude
.git
.gitignore
index.html
node_modules
package-lock.json
package.json
playwright.config.ts
scripts
specgraph
src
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

specgraph/nodes:
.
..
behaviors
decisions
domains
features
foundations
layers
policies
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs && cat workflow.md minimalism.md; cat cli.md
````
<details><summary>result, 27260 chars</summary>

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
... [24760 more characters]
````
</details>

**3. Bash** 
````
ursus stats; cat package.json playwright.config.ts vitest.config.ts; ls -R src tests scripts; wc -l src/*.* src/**/*.* tests/**/*.* tests/*.*; ursus check --strict 2>&1 | tail -30
````
<details><summary>result, 3761 chars</summary>

````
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
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: { include: ['tests/unit/**/*.test.ts'] },
});
scripts:
serve.mjs

src:
main.tsx
model
store
ui

src/model:
balance.ts
commands.ts
cost.ts
dates.ts
file.ts
search.ts
templates.ts
trip.ts
validate.ts

src/store:
browser.ts
document.ts
store.ts

src/ui:
App.tsx
Balance.tsx
CreateTripForm.tsx
EntryForm.tsx
ExchangeRates.tsx
ImportTrip.tsx
Packing.tsx
Travellers.tsx
TripView.tsx
downloadTrip.ts
styles.css
useDragAndDrop.ts
useUndoKey.ts

tests:
e2e
unit

tests/e2e:
cost.spec.ts
entry.spec.ts
file.spec.ts
helpers.ts
move.spec.ts
packing.spec.ts
print.spec.ts
rules.spec.ts
search.spec.ts
sync.spec.ts
trip.spec.ts
undo.spec.ts

tests/unit:
architecture.test.ts
balance.test.ts
file.test.ts
packing.test.ts
store.test.ts
trip.test.ts
    11 src/main.tsx
    68 src/model/balance.ts
   287 src/model/commands.ts
    95 src/model/cost.ts
  
... [1261 more characters]
````
</details>

**4. Bash** 
````
cat specgraph/graph.json | head -30; ursus context $(ls specgraph/nodes/features | sed 's/.json//') --subtree
````
<details><summary>result, 2221 chars</summary>

````
<persisted-output>
Output too large (55.8KB). Full output saved to: /root/.claude/projects/-work-tripboard/49e384ff-b4b9-460b-a130-082fddaf5a5e/tool-results/b6s1t1c93.txt

Preview (start and end):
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
[… 53.8KB omitted …]
        "reason": "Duplicates every text in the DOM and drifts from the screen view."
      }
    ]
  }
}

## PLATFORM [layer]: App platform

{
  "description": "Scaffolding, stack, state handling and the rules every screen follows."
}

## FND-APP [foundation]: Project scaffolding, build and test setup

{
  "statement": "The repository root is a Vite + React + TypeScript (strict) project. `npm install` then `npm run build` type-checks and writes a static site to dist/. `npm test` runs all unit tests (Vitest, tests/unit/**/*.test.ts) and then all browser tests (Playwright Test, tests/e2e/**/*.spec.ts) once, without watch mode, and exits non-zero if any fails.",
  "constraints": [
    "Vite `base` is './', so dist/ works when served from any folder, at any depth; no absolute asset URLs and no URL routing.",
    "playwright.config.ts builds the app and serves dist/ itself (webServer) from a sub-folder URL such as http://localhost:PORT/some/folder/, never from the server root, and every browser test runs against that URL.",
    "Chromium: set use.launchOptions.executablePath to '/opt/pw-browsers/chromium' when that file exists, otherwise leave it unset. Never download browsers on this workstation.",
    "Each browser test title starts with the id of the behavior or policy it verifies followed by a colon (for example `ENTRY-01: ...`), because the verification commands select tests with -g \"ID:\".",
    "Vitest only picks up tests/unit/, Playwright only tests/e2e/."
  ]
}
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-tripboard/49e384ff-b4b9-460b-a130-082fddaf5a5e/tool-results/b6s1t1c93.txt",
 "limit": 250
}
````
<details><summary>result, 13679 chars</summary>

````
1	{
2	  "$schema": "https://ursus.invalid/schemas/graph.schema.json",
3	  "specgraphVersion": "1.0.0",
4	  "root": "TRIP",
5	  "nodes": [
6	    {
7	      "id": "PLATFORM",
8	      "path": "nodes/layers/PLATFORM.json"
9	    },
10	    {
11	      "id": "FND-APP",
12	      "path": "nodes/foundations/FND-APP.json"
13	    },
14	    {
15	      "id": "DEC-STACK",
16	      "path": "nodes/decisions/DEC-STACK.json"
17	    },
18	    {
19	      "id": "DEC-STORE",
20	      "path": "nodes/decisions/DEC-STORE.json"
21	    },
22	    {
23	      "id": "DEC-SCOPE",
24	      "path": "nodes/decisions/DEC-SCOPE.json"
25	    },
26	    {
27	      "id": "POL-UI",
28	      "path": "nodes/policies/POL-UI.json"
29	    },
30	    {
31	# COST [feature]: Travellers, costs and balance
32	
33	{
34	  "description": "Who travels, what entries cost, and who owes whom."
35	}
36	
37	Rules: DEC-FORMS [direct], DEC-UNDO [direct], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
38	Depends on: PLATFORM
39	Contains: COST-01 (Add travellers), COST-02 (Give an entry a cost), COST-03 (Enter exchange rates), COST-04 (Show the balance)
40	
41	# COST-01 [behavior]: Add travellers
42	
43	{
44	  "expectation": "In the region \"Travellers\", entering \"Traveller name\" and pressing \"Add traveller\" (or Enter) adds the person to the listed travellers and clears the field.",
45	  "verification": [
46	    {
47	      "command": "npx playwright test -g \"COST-01:\"",
48	      "asserts": [
49	        "travellers are listed in the order added and survive reload",
50	        "a blank name is refused with `Please enter a traveller name`",
51	        "`ann` after `Ann` is refused with `ann is already a traveller`",
52	        "Undo removes the last one",
53	        "a name that another tab added meanwhile is refused too"
54	      ]
55	    }
56	  ],
57	  "constraints": [
58	    "A blank name is refused with `Please enter a traveller name`."
59	  ]
60	}
61	
62	Rules: DEC-FORMS [inherited], DEC-UNDO [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
63	Implements: DOM-TRIP
64	Depends on: TRIP-01, FND-APP (2 hops), DEC-STACK (3 hops)
65	Within: COST
66	
67	# COST-02 [behavior]: Give an entry a cost
68	
69	{
70	  "expectation": "The entry form also
... [11179 more characters]
````
</details>

**6. Bash** 
````
sed -n 250,560p /root/.claude/projects/-work-tripboard/49e384ff-b4b9-460b-a130-082fddaf5a5e/tool-results/b6s1t1c93.txt
````
<details><summary>result, 14929 chars</summary>

````
      "asserts": [
        "only that entry disappears, also when another has the same name",
        "it stays removed after reload",
        "focus lands on that day's Add entry button"
      ]
    }
  ]
}

Rules: DEC-FORMS [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: ENTRY

# FILE [feature]: Export and import

{
  "description": "Carrying the trip to another browser or keeping a copy."
}

Rules: DEC-UNDO [direct], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Depends on: PLATFORM
Contains: FILE-01 (Export the trip), FILE-02 (Import a trip), FILE-03 (Refuse a file that is not a trip)

# FILE-01 [behavior]: Export the trip

{
  "expectation": "The button \"Export trip\" downloads the whole trip as a Tripboard file named after the trip.",
  "verification": [
    {
      "command": "npx playwright test -g \"FILE-01:\"",
      "asserts": [
        "a trip named `Rome 2026` downloads as `Rome 2026.json`",
        "the content has entries, costs, travellers, rates and packing list",
        "characters \\ / : * ? \" < > | and control characters become `-`; leading and trailing dots and spaces are removed; if nothing is left the name is trip.json",
        "non-ASCII names are kept"
      ]
    }
  ]
}

Rules: DEC-UNDO [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-FILE, DOM-TRIP
Depends on: TRIP-01, FND-APP (2 hops), DEC-STACK (3 hops)
Within: FILE

# FILE-02 [behavior]: Import a trip

{
  "expectation": "Choosing a Tripboard file in the file field \"Import trip\" asks `Replace the current trip? This cannot be undone.` and on yes replaces the trip with the file's.",
  "verification": [
    {
      "command": "npx playwright test -g \"FILE-02:\"",
      "asserts": [
        "export, change, import restores the exported trip exactly",
        "declining changes nothing, including the undo history",
        "after accepting, the undo history is empty, Undo is disabled and the new trip survives reload",
        "anothe
... [12429 more characters]
````
</details>

**7. Bash** 
````
sed -n 560,900p /root/.claude/projects/-work-tripboard/49e384ff-b4b9-460b-a130-082fddaf5a5e/tool-results/b6s1t1c93.txt
````
<details><summary>result, 19976 chars</summary>

````
        "matches in What and in Note, in any capitalisation including non-ASCII letters (`ÉCOLE` finds `école`)",
        "time, cost and traveller names do not match",
        "days without a match are not visible",
        "clearing the field shows everything again",
        "with no match it says `Nothing found for \"<text>\"` with the typed text",
        "travellers, rates, balance and packing list are unaffected"
      ]
    }
  ],
  "constraints": [
    "The text is trimmed; only spaces means no search.",
    "The message appears also when the trip has no entries at all.",
    "`<text>` in the message is the typed text without its outer spaces."
  ]
}

Rules: DEC-PRINT-DOM [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-TRIP
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: SEARCH

# SEARCH-02 [behavior]: Changing entries while a search is active

{
  "expectation": "While a search is active, every entry control still works: moving acts relative to the shown entries, and an entry saved from the form that does not match clears the search.",
  "verification": [
    {
      "command": "npx playwright test -g \"SEARCH-02:\"",
      "asserts": [
        "Move up places the entry just before the previous shown entry of its day; with none, at the end of the previous day (down mirrored: after the next shown entry, else start of the next day), so each press has a visible effect",
        "dragging places the entry relative to the shown entry it is dropped on; dropping elsewhere in a day puts it at the day's end",
        "saving an added or edited entry that does not match empties the search field so the entry is visible",
        "the entry or day with an open form stays visible while the search changes",
        "hidden entries keep their order among themselves, and a move button with no place to go is aria-disabled",
        "an entry kept visible by its open form counts as shown when another is moved",
        "after Cancel or Remove hides the control to be focused, the focus is on the search field"
      ]
    }
  ],
  "constraints": [
    "Hidden entries keep their order among themselves.",
    "A move button is aria-disabled when the rule above gives no place to go.",
    "An entry that stays visible because its form is open counts as sho
... [17476 more characters]
````
</details>

I've read the workflow docs and most of the 45 nodes; next I'll read the rest, then check each claim against the code and run the tests.


**8. Bash** 
````
sed -n 900,1100p /root/.claude/projects/-work-tripboard/49e384ff-b4b9-460b-a130-082fddaf5a5e/tool-results/b6s1t1c93.txt; cd /work/tripboard; (npx vitest run 2>&1 | tail -8); (timeout 500 npx playwright test 2>&1 | tail -25); git status --short
````

**9. Bash** 
````
cd /work/tripboard/src && cat model/{trip,commands,validate}.ts
````

**10. Bash** 
````
cd /work/tripboard/src && cat model/{balance,cost,dates,file,search,templates}.ts store/*.ts ../index.html ../scripts/serve.mjs ../vite.config.ts ../tsconfig.json main.tsx
````

**11. Bash** 
````
cd /work/tripboard/src/ui && cat App.tsx TripView.tsx EntryForm.tsx
````

**12. Bash** 
````
cd /work/tripboard/src/ui && cat Balance.tsx CreateTripForm.tsx ExchangeRates.tsx ImportTrip.tsx Packing.tsx Travellers.tsx downloadTrip.ts useDragAndDrop.ts useUndoKey.ts styles.css
````
<details><summary>result, 12171 chars</summary>

````
    "Search text and open forms are UI state: not stored, not undoable.",
    "Unreadable text first met while making a change (no storage event arrived) is copied and reported as above, and that change is not applied. If the copy cannot be written, nothing overwrites the text.",
    "If storage cannot be read at all, nothing is written and a change is answered with `This change could not be saved`.",
    "An alert about storage disappears with the next successful write; the one about unreadable text also once a readable document is found."
  ],
  "verification": [
    {
      "command": "npx playwright test -g \"SYNC-\"",
      "asserts": [
        "changes made alternately in two tabs of one browser context are all present in both and after reload",
        "the stored document has the stated shape and at most 50 history entries"
      ]
    },
    {
      "command": "npx vitest run tests/unit/store.test.ts",
      "asserts": [
        "a failing write is retried once with the newest 20 history entries, and a change that still fails is not applied and reported",
        "a command that changes nothing writes nothing",
        "unreadable text is copied to tripboard.unreadable before anything overwrites it, also when first met during a change, and is never overwritten without a copy",
        "nothing is written when storage cannot be read"
      ]
    }
  ],
  "metadata": {
    "rationale": "The owner fears losing a trip that is open twice. Re-reading before each write makes a stale tab harmless, and keeping history in the same document means Undo can never restore a snapshot that silently drops the other tab's newer work.",
    "rejected_alternatives": [
      {
        "title": "Lock out the second tab",
        "reason": "Stops people from using two windows and needs reliable detection of closed tabs."
      },
      {
        "title": "Undo history per tab in memory",
        "reason": "Undo in a stale tab would overwrite changes made in the other one."
      }
    ]
  }
}

## DEC-SCOPE [decision]: Deliberately not built

{
  "category": "interface",
  "statement": "Not part of this version: renaming the trip or changing its dates or length, deleting the trip or starting another one (other than by import), removing or renaming travellers or packing items, redo, offline installation (service worker), dragging by touch, more than one trip. Do not add controls for these.",
  "verification": [
    {
      "kind": "manual",
      "steps": [
        "Open 
... [9671 more characters]
````
</details>
<details><summary>result, 14938 chars</summary>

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
/**
 * Pure changes to a trip. Each addresses days by index and entries by id, and returns the very
 * same object when there is nothing to change (the store relies on that).
 */
import { FOREIGN_CURRENCIES } from './balance';
import { costChanged, readCost, sameCost } from './cost';
import type { CostForm, CostReading } from './cost';
import { isDate } from './dates';
import { TEMPLATES } from './templates';
import type { TemplateName } from './templates';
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
    return `Number of days must be a whole numbe
... [12438 more characters]
````
</details>
<details><summary>result, 23179 chars</summary>

````
/** Who is owed what, in whole euro cents, without floating point (DOM-MONEY). */
import { CURRENCIES } from './trip';
import type { Cost, ForeignCurrency, Trip } from './trip';

export const FOREIGN_CURRENCIES = CURRENCIES.filter((c): c is ForeignCurrency => c !== 'EUR');

/** Rates have up to 8 decimals: a rate times this is a whole number. */
const RATE_DECIMALS = 8;
const SCALE = 10n ** BigInt(RATE_DECIMALS);

/** The rate as stored for the text typed into a rate field, or null if it is not one. */
export function parseRate(text: string): string | null {
  const rate = text.trim().replace(',', '.');
  return isRate(rate) ? rate : null;
}

export function isRate(rate: string): boolean {
  return /^\d+(\.\d{1,8})?$/.test(rate) && Number(rate) > 0 && Number(rate) <= 1_000_000;
}

function scaled(rate: string): bigint {
  const [whole = '', fraction = ''] = rate.split('.');
  return BigInt(whole + fraction.padEnd(RATE_DECIMALS, '0'));
}

/** The non-euro currencies some cost has, in the order of the list of currencies. */
export function currenciesInUse(trip: Trip): ForeignCurrency[] {
  const used = new Set(trip.days.flat().map((e) => e.cost?.currency));
  return FOREIGN_CURRENCIES.filter((c) => used.has(c));
}

/** The cost in euro cents, rounded half up. */
export function toCents(cost: Cost, rates: Trip['rates']): bigint {
  if (cost.currency === 'EUR') return BigInt(cost.amountMinor);
  // The minor unit of the yen is the yen itself: 100 times as many cents.
  const perMinor = cost.currency === 'JPY' ? 100n : 1n;
  const product = BigInt(cost.amountMinor) * scaled(rates[cost.currency]!) * perMinor;
  return (product + SCALE / 2n) / SCALE;
}

export type Balance =
  | { missing: ForeignCurrency[] }
  /** One per traveller, in their order; positive is owed to them. */
  | { lines: { id: string; name: string; cents: bigint }[] };

export function balanceOf(trip: Trip): Balance {
  const missing = currenciesInUse(trip).filter((c) => trip.rates[c] === undefined);
  if (missing.length > 0) return { missing };
  const totals = new Map(trip.travellers.map((t) => [t.id, 0n]));
  const add = (id: string, cents: bigint) => totals.set(id, totals.get(id)! + cents);
  for (const { cost } of trip.days.flat()) {
    if (!cost) continue;
    const cents = toCents(cost, trip.rates);
    const sharers = trip.travellers.filter((t) => cost.sharedBy.includes(t.id));
    const count = BigInt(sharers.length);
    add(cost.paidBy, cents);
    // The cents that do not divide g
... [20679 more characters]
````
</details>
<details><summary>result, 17043 chars</summary>

````
import { balanceOf, formatBalance } from '../model/balance';
import type { Trip } from '../model/trip';

function content(trip: Trip) {
  if (trip.travellers.length === 0) return <p>Add travellers to see the balance</p>;
  const balance = balanceOf(trip);
  if ('missing' in balance) return <p>Missing exchange rate: {balance.missing.join(', ')}</p>;
  return (
    <ul>
      {balance.lines.map(({ id, name, cents }) => (
        <li key={id}>{`${name}: ${formatBalance(cents)}`}</li>
      ))}
    </ul>
  );
}

export function Balance({ trip }: { trip: Trip }) {
  return (
    <section aria-labelledby="balance">
      <h2 id="balance">Balance</h2>
      {content(trip)}
    </section>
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
import type { FocusEvent } from 'react';
import { currenciesInUse, parseRate } from '../model/balance';
import { setRate } from '../model/commands';
import { newId } from '../model/trip';
import type { ForeignCurrency, Trip } from '../model/trip';
import type { Store } from '../store/store';

interface Props {
  trip: Trip;
  store: Store;
}

function RateField({ trip, store, currency }: Props & { currency: ForeignCurrency }) {
  /** What was typed during this focus;
... [14543 more characters]
````
</details>
<details><summary>result, 17411 chars</summary>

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
import { useLayoutEffect, useRef, useState } from 'react';
import type { FocusEvent } from 'react';
import {
  addEntry,
  entryCostError,
  moveEntry,
  moveTarget,
  removeEntry,
  saveEntry,
} from '../model/commands';
import type { EntryFields } from '../model/commands';
import { costFormOf, formatCost } from '../model/cost';
import { addDays, formatDate } from '../model/dates';
import { matches } from '../model/search';
import { newId } from '../model/trip';
import type { Entry, Trip } from '../model/trip';
import type { Store } from '../store/store';
import { Balance } from './Balance';
import { EntryForm, WHAT_ID } from './EntryForm';
import { downloadTrip } from './downloadTrip';
import { ExchangeRates } from './ExchangeRates';
import { Packing } from './Packing';
import { Travellers } from './Travellers';
import { useDragAndDrop } from './useDragAndDrop';
import { useUndoKey } from './useUndoKey';

/** The one open entry form. Its values live here, so that they survive changes to the list. */
interface OpenForm {
  /** The day the form was opened in. */
  day: number;
  /** null for the add form. */
  entryId: string | null;
  /** Where the edited entry was when it was last there; it may since 
... [14911 more characters]
````
</details>

**13. Bash** 
````
cd /work/tripboard/tests && cat e2e/helpers.ts e2e/trip.spec.ts e2e/entry.spec.ts e2e/sync.spec.ts e2e/rules.spec.ts unit/architecture.test.ts
````
<details><summary>result, 29450 chars</summary>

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
import { button, createTrip, day, dayRegions, stored } from './helpers';

test('TRIP-01: the first visit shows only the form, and submitting it creates the trip', async ({ page }) => {
  await page.goto('./');
  await expect(page.getByLabel('Trip name')).toBeVisible();
  await expect(page.getByLabel('First day')).toHaveAttribute('type', 'date');

... [26950 more characters]
````
</details>

**14. Bash** 
````
cat e2e/cost.spec.ts unit/balance.test.ts unit/trip.test.ts
````
<details><summary>result, 26813 chars</summary>

````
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

test('
... [24313 more characters]
````
</details>

**15. Bash** 
````
cat e2e/file.spec.ts unit/file.test.ts e2e/packing.spec.ts unit/packing.test.ts
````
<details><summary>result, 18655 chars</summary>

````
import { readFile } from 'node:fs/promises';
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';
import { addEntry, addTraveller, button, createTrip, day, entryForm, stored } from './helpers';

const QUESTION = 'Replace the current trip? This cannot be undone.';
const REFUSAL = 'This is not a Tripboard file';

const importField = (page: Page) => page.getByLabel('Import trip', { exact: true });
const title = (page: Page) => page.getByRole('heading', { level: 1 });

async function exportTrip(page: Page) {
  const downloading = page.waitForEvent('download');
  await button(page, 'Export trip').click();
  const download = await downloading;
  return { name: download.suggestedFilename(), text: await readFile(await download.path(), 'utf8') };
}

const file = (text: string | Buffer, name = 'trip.json') => ({
  name,
  mimeType: 'application/json',
  buffer: Buffer.from(text),
});

const tripFile = (name: string) =>
  file(
    JSON.stringify({
      format: 'tripboard',
      version: 1,
      trip: { id: 'x', name, firstDay: '2027-01-01', days: [[]], travellers: [], rates: {}, packing: [] },
    }),
  );

/** Answers every question with `accept` and returns the list of the questions asked. */
function answer(page: Page, accept: boolean) {
  const asked: string[] = [];
  page.on('dialog', (dialog) => {
    asked.push(`${dialog.type()}: ${dialog.message()}`);
    void (accept ? dialog.accept() : dialog.dismiss());
  });
  return asked;
}

/** A trip with something of everything. */
async function fullTrip(page: Page) {
  await createTrip(page, 'Rome 2026');
  await addTraveller(page, 'Ann');
  await addEntry(page, 1, 'Forum', '09:30', 'two\nlines');
  await button(page, 'Edit Forum').click();
  await page.getByLabel('Cost', { exact: true }).fill('12.50');
  await page.getByLabel('Currency').selectOption('USD');
  await button(page, 'Save').click();
  await page.getByLabel('USD in EUR').fill('0.9');
  await page.getByLabel('Item').fill('Map');
  await button(page, 'Add item').click();
}

test('FILE-01: the whole trip is downloaded under its name', async ({ page }) => {
  await fullTrip(page);
  const { name, text } = await exportTrip(page);
  expect(name).toBe('Rome 2026.json');
  const content = JSON.parse(text);
  expect(content).toEqual({ format: 'tripboard', version: 1, trip: (await stored(page)).trip });
  expect(content.trip.days[0][0].cost).toMatchObject({ amountMinor: 1250, currency: 'USD' });
  expect(content.trip
... [16155 more characters]
````
</details>

**16. Bash** 
````
cat e2e/move.spec.ts e2e/search.spec.ts
````
<details><summary>result, 21714 chars</summary>

````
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
  for (const expect
... [19214 more characters]
````
</details>

**17. Bash** 
````
cat e2e/undo.spec.ts e2e/print.spec.ts unit/store.test.ts
````
<details><summary>result, 22471 chars</summary>

````
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';
import { addEntry, button, changeStored, createTrip, day, stored } from './helpers';

test.beforeEach(async ({ page }) => createTrip(page));

const trip = async (page: Page) => (await stored(page)).trip;
const whats = (page: Page) => page.locator('.what');

test('UNDO-01: add, edit, remove and move are restored exactly, in reverse order', async ({ page }) => {
  const states = [await trip(page)];
  const record = async () => states.push(await trip(page));
  await addEntry(page, 1, 'A', '10:00', 'n');
  await record();
  await addEntry(page, 1, 'B');
  await record();
  await button(page, 'Edit A').click();
  await page.getByLabel('What').fill('A2');
  await button(page, 'Save').click();
  await record();
  await button(page, 'Move A2 down').click();
  await record();
  await button(page, 'Move A2 down').click();
  await record();
  await button(page, 'Remove B').click();
  await record();

  for (let i = states.length - 2; i >= 0; i--) {
    await button(page, 'Undo').click();
    await expect.poll(() => trip(page)).toEqual(states[i]);
  }
  await expect(whats(page)).toHaveCount(0);
  await expect(button(page, 'Undo')).toBeDisabled();
});

test('UNDO-01: 25 changes can all be undone', async ({ page }) => {
  await addEntry(page, 1, 'A');
  await button(page, 'Undo').click();
  for (let i = 1; i <= 25; i++) await addEntry(page, 1, `e${i}`);
  for (let left = 24; left >= 0; left--) {
    await button(page, 'Undo').click();
    await expect(whats(page)).toHaveText(Array.from({ length: left }, (_, i) => `e${i + 1}`));
  }
  await expect(button(page, 'Undo')).toBeDisabled();
});

test('UNDO-01: disabled right after creating the trip', async ({ page }) => {
  await expect(button(page, 'Undo')).toBeDisabled();
  await addEntry(page, 1, 'A');
  await expect(button(page, 'Undo')).toBeEnabled();
});

test('UNDO-01: still works after a reload', async ({ page }) => {
  await addEntry(page, 1, 'A');
  await addEntry(page, 1, 'B');
  await page.reload();
  await button(page, 'Undo').click();
  await expect(whats(page)).toHaveText(['A']);
});

test('UNDO-01: a second tab takes back the change made in the first', async ({ page, context }) => {
  const other = await context.newPage();
  await other.goto('./');
  await expect(button(other, 'Undo')).toBeDisabled();
  await addEntry(page, 1, 'from the first');
  await button(other, 'Undo').click();
  await expect(whats(other)).toHav
... [19971 more characters]
````
</details>

Baseline is green: 105 unit tests and 130 browser tests. I've read the code and tests. Next I'll check the suspected weak spots by breaking code in a throwaway copy, and probe one suspected bug.


**18. Bash** 
````
cd /work/tripboard; ursus show FND-APP | sed -n '/verification/,$p' | head -30; npx playwright test --list 2>/dev/null | grep -oE '› [A-Z]+-?[A-Z0-9]*(-[0-9]+)?:' | sort | uniq -c
mkdir .audit-tmp && cp -r index.html package.json playwright.config.ts scripts src tests tsconfig.json vite.config.ts vitest.config.ts .audit-tmp/ && ln -s ../node_modules .audit-tmp/node_modules
cat > .audit-tmp/tests/e2e/zz_probe.spec.ts <<'EOF'
import { expect, test } from '@playwright/test';
import { addEntry, button, createTrip, day, stored } from './helpers';

for (const [move, n] of [['Move B up', 1], ['Move B down', 2]] as const) {
  test(`PROBE half-filled time, ${move} in another tab`, async ({ page, context }) => {
    await createTrip(page);
    await addEntry(page, 1, 'A');
    await addEntry(page, 1, 'B');
    const other = await context.newPage();
    await other.goto('./');
    await button(page, 'Edit B').click();
    await page.getByLabel('Time').focus();
    await page.keyboard.type('9');
    const bad = () => page.getByLabel('Time').evaluate((el: HTMLInputElement) => el.validity.badInput);
    console.log(move, 'badInput before', await bad());
    await button(other, move).click();
    await expect.poll(async () => (await stored(page)).trip.days[n - 1].map((e: { what: string }) => e.what).join()).toBe(n === 1 ? 'B,A' : 'B');
    console.log(move, 'badInput after', await bad());
    await button(page, 'Save').click();
    console.log(move, 'alerts', await page.getByRole('alert').allTextContents(), 'form open', await page.getByLabel('What').count());
  });
}
EOF
cd .audit-tmp && E2E_PORT=4401 timeout 200 npx playwright test zz_probe 2>&1 | tail -20
````
<details><summary>result, 1452 chars</summary>

````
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
--- links out:
depends_on	DEC-STACK	React + TypeScript, plain CSS, no runtime libraries beyond React
--- linked from:
contains	PLATFORM	App platform
depends_on	TRIP-01	Create a trip
      4 › COST-01:
     12 › COST-02:
      6 › COST-03:
      4 › COST-04:
      6 › ENTRY-01:
      9 › ENTRY-02:
      1 › ENTRY-03:
      4 › FILE-01:
      4 › FILE-02:
      5 › FILE-03:
      1 › FND-APP:
      6 › MOVE-01:
      7 › MOVE-02:
      3 › PACK-01:
      2 › PACK-02:
      6 › PACK-03:
      1 › POL-PHONE:
      3 › POL-UI:
      4 › PRINT-01:
      4 › SEARCH-01:
      7 › SEARCH-02:
      5 › SYNC-01:
     11 › TRIP-01:
      3 › TRIP-02:
      6 › UNDO-01:
      6 › UNDO-02:
Error: Process from config.webServer was not able to start. Exit code: 2
````
</details>

**19. Bash** 
````
npm run build 2>&1 | tail -10
````
<details><summary>result, 148 chars</summary>

````
> tripboard@0.1.0 build
> tsc --noEmit && vite build

tests/e2e/zz_probe.spec.ts(2,40): error TS6133: 'day' is declared but its value is never read.
````
</details>

**20. Bash** 
````
sed -i 's/createTrip, day, stored/createTrip, stored/' tests/e2e/zz_probe.spec.ts && E2E_PORT=4401 timeout 200 npx playwright test zz_probe 2>&1 | tail -20
````
<details><summary>result, 470 chars</summary>

````
Running 2 tests using 1 worker

Move B up badInput before true
Move B up badInput after true
Move B up alerts [ 'Please enter a complete time' ] form open 1
  ✓  1 tests/e2e/zz_probe.spec.ts:5:3 › PROBE half-filled time, Move B up in another tab (3.1s)
Move B down badInput before true
Move B down badInput after false
Move B down alerts [] form open 0
  ✓  2 tests/e2e/zz_probe.spec.ts:5:3 › PROBE half-filled time, Move B down in another tab (763ms)

  2 passed (6.6s)
````
</details>

The suspected bug reproduces: a half-typed time is silently dropped when another tab moves the entry to a different day. Now the mutation checks, each run against the full suite in the copy.


**21. Bash** 
````
rm tests/e2e/zz_probe.spec.ts
cat > mutate.py <<'EOF'
import sys, subprocess, pathlib
M = {
 'balance-lines-by-name': ('src/model/balance.ts', "return { lines: trip.travellers.map(", "return { lines: [...trip.travellers].sort((a, b) => a.name.localeCompare(b.name)).map("),
 'odd-cent-by-name': ('src/model/balance.ts', "cost.sharedBy.includes(t.id));", "cost.sharedBy.includes(t.id)).sort((a, b) => a.name.localeCompare(b.name));"),
 'shown-sharers-stored-order': ('src/model/cost.ts', "travellers.filter((t) => cost.sharedBy.includes(t.id)).map((t) => t.name)", "cost.sharedBy.map((id) => travellers.find((t) => t.id === id)?.name)"),
 'year-beyond-9999': ('src/model/dates.ts', r"/^\d{4}-\d{2}-\d{2}$/", r"/^\d{4,6}-\d{2}-\d{2}$/"),
 'days-not-digits-only': ('src/model/commands.ts', r"!/^\d+$/.test(count)", "!Number.isInteger(Number(count))"),
 'refusal-order': ('src/model/commands.ts', "  if (!name.trim()) return 'Please enter a trip name';\n  if (!isDate(firstDay)) return 'Please enter the first day';\n", "  if (!isDate(firstDay)) return 'Please enter the first day';\n  if (!name.trim()) return 'Please enter a trip name';\n"),
 'cancel-removed-focus': ('src/ui/TripView.tsx', "focusNext.current = exists ? editButton", "focusNext.current = exists || opened.entryId ? editButton"),
 'undo-key-contenteditable': ('src/ui/useUndoKey.ts', "||\n    (target instanceof HTMLElement && target.isContentEditable)", ""),
 'secure-context-id': ('src/model/trip.ts', "return Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 10);", "return crypto.randomUUID();"),
 'phone-two-columns': ('src/ui/styles.css', "h2 {\n  margin-bottom: 0;", "@media screen and (max-width: 400px) {\n  main { display: grid; grid-template-columns: 1fr 1fr; }\n}\n\nh2 {\n  margin-bottom: 0;"),
}
for name in sys.argv[1:]:
    f, a, b = M[name]; p = pathlib.Path(f); orig = p.read_text(); assert orig.count(a) == 1, name
    p.write_text(orig.replace(a, b))
    try:
        for cmd in ('npx vitest run', 'E2E_PORT=4402 npx playwright test'):
            r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=250)
            out = r.stdout + r.stderr
            lines = [l.strip() for l in out.splitlines() if any(k in l for k in ('passed', 'failed', '✘', 'error TS', 'FAIL', '›')) and '✓' not in l]
            print(name, '|', cmd.split()[-2], 'exit', r.returncode, '|', lines[-6:])
    finally:
        p.write_text(orig)
EOF
timeout 590 python3 mutate.py balance-lines-by-name odd-cent-by-name shown-sharers-stored-order year-beyond-9999 days-not-digits-only
````

**22. Bash** 
````
timeout 590 python3 mutate.py refusal-order cancel-removed-focus undo-key-contenteditable secure-context-id phone-two-columns
````
<details><summary>result, 1249 chars</summary>

````
balance-lines-by-name | vitest exit 0 | ['Test Files  6 passed (6)', 'Tests  105 passed (105)']
balance-lines-by-name | playwright exit 1 | ['✘   83 tests/e2e/rules.spec.ts:136:3 › on a phone › POL-PHONE: nothing scrolls sideways and controls are at least 44 px high (6.8s)', '1) tests/e2e/rules.spec.ts:136:3 › on a phone › POL-PHONE: nothing scrolls sideways and controls are at least 44 px high', 'Error: expect(locator).toContainText(expected) failed', '1 failed', 'tests/e2e/rules.spec.ts:136:3 › on a phone › POL-PHONE: nothing scrolls sideways and controls are at least 44 px high', '129 passed (53.8s)']
odd-cent-by-name | vitest exit 0 | ['Test Files  6 passed (6)', 'Tests  105 passed (105)']
odd-cent-by-name | playwright exit 0 | ['130 passed (45.9s)']
shown-sharers-stored-order | vitest exit 0 | ['Test Files  6 passed (6)', 'Tests  105 passed (105)']
shown-sharers-stored-order | playwright exit 0 | ['130 passed (57.5s)']
year-beyond-9999 | vitest exit 0 | ['Test Files  6 passed (6)', 'Tests  105 passed (105)']
year-beyond-9999 | playwright exit 0 | ['130 passed (1.0m)']
days-not-digits-only | vitest exit 0 | ['Test Files  6 passed (6)', 'Tests  105 passed (105)']
days-not-digits-only | playwright exit 0 | ['130 passed (1.1m)']
````
</details>
<details><summary>result, 784 chars</summary>

````
refusal-order | vitest exit 0 | ['Test Files  6 passed (6)', 'Tests  105 passed (105)']
refusal-order | playwright exit 0 | ['130 passed (1.1m)']
cancel-removed-focus | vitest exit 0 | ['Test Files  6 passed (6)', 'Tests  105 passed (105)']
cancel-removed-focus | playwright exit 0 | ['130 passed (1.0m)']
undo-key-contenteditable | vitest exit 0 | ['Test Files  6 passed (6)', 'Tests  105 passed (105)']
undo-key-contenteditable | playwright exit 0 | ['130 passed (49.3s)']
secure-context-id | vitest exit 0 | ['Test Files  6 passed (6)', 'Tests  105 passed (105)']
secure-context-id | playwright exit 0 | ['130 passed (55.2s)']
phone-two-columns | vitest exit 0 | ['Test Files  6 passed (6)', 'Tests  105 passed (105)']
phone-two-columns | playwright exit 0 | ['130 passed (49.4s)']
````
</details>

One more probe: the same bug on an entry that already has a time, where it could erase the stored value. I'll also run `npm test` as written and remove the throwaway copy.


**23. Bash** 
````
cat > tests/e2e/zz_probe.spec.ts <<'EOF'
import { expect, test } from '@playwright/test';
import { addEntry, button, createTrip, stored } from './helpers';

test('PROBE stored time, half edited, then moved to another day', async ({ page, context }) => {
  await createTrip(page);
  await addEntry(page, 1, 'B', '10:00');
  const other = await context.newPage();
  await other.goto('./');
  await button(page, 'Edit B').click();
  await page.getByLabel('Time').focus();
  await page.keyboard.press('Delete');
  const bad = () => page.getByLabel('Time').evaluate((el: HTMLInputElement) => el.validity.badInput);
  console.log('badInput before', await bad());
  await button(other, 'Move B down').click();
  await expect.poll(async () => (await stored(page)).trip.days[1].length).toBe(1);
  console.log('badInput after', await bad());
  await button(page, 'Save').click();
  console.log('alerts', await page.getByRole('alert').allTextContents(), 'stored time', JSON.stringify((await stored(page)).trip.days[1][0].time));
});
EOF
E2E_PORT=4403 timeout 200 npx playwright test zz_probe 2>&1 | grep -vE '^$' | tail -8
cd /work/tripboard && rm -rf .audit-tmp && timeout 300 npm test 2>&1 | grep -E 'Tests |passed|failed' | tail -4; git status --short; ursus check --strict
````
<details><summary>result, 305 chars</summary>

````
Running 1 test using 1 worker
badInput before true
badInput after false
alerts [] stored time ""
  ✓  1 tests/e2e/zz_probe.spec.ts:4:1 › PROBE stored time, half edited, then moved to another day (750ms)
  1 passed (2.3s)
 Test Files  6 passed (6)
      Tests  105 passed (105)
ok: 0 error(s), 0 warning(s)
````
</details>

**24. Bash** 
````
timeout 400 npm test > /tmp/npmtest.log 2>&1; echo exit $?; tail -15 /tmp/npmtest.log; git status --short
````
<details><summary>result, 405 chars</summary>

````
exit 1

> tripboard@0.1.0 test
> vitest run && playwright test


 RUN  v5.1.2 /work/tripboard


 Test Files  6 passed (6)
      Tests  105 passed (105)
   Start at  21:29:03
   Duration  497ms (tests 40%, import 31%, transform 23%, worker 6%)

Error: http://localhost:4317/some/folder/ is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.
````
</details>

**25. Bash** 
````
ps -eo pid,ppid,lstart,args | grep -E 'serve.mjs|playwright|vite' | grep -v grep; ss -ltnp 2>/dev/null | grep -E '43|44'
````
<details><summary>result, 689 chars</summary>

````
    144       1 Tue Dec 22 21:15:49 2026 [vitest-watchdog] <defunct>
   4059       1 Tue Dec 22 21:19:01 2026 [vitest-watchdog] <defunct>
   7663       1 Tue Dec 22 21:19:56 2026 [vitest-watchdog] <defunct>
  11163       1 Tue Dec 22 21:20:43 2026 [vitest-watchdog] <defunct>
  14659       1 Tue Dec 22 21:21:42 2026 [vitest-watchdog] <defunct>
  18158       1 Tue Dec 22 21:22:44 2026 [vitest-watchdog] <defunct>
  28673       1 Tue Dec 22 21:26:05 2026 [vitest-watchdog] <defunct>
  32168       1 Tue Dec 22 21:26:56 2026 [vitest-watchdog] <defunct>
  35665       1 Tue Dec 22 21:27:53 2026 [vitest-watchdog] <defunct>
  39403       1 Tue Dec 22 21:28:59 2026 [vitest-watchdog] <defunct>
````
</details>

**26. Bash** 
````
curl -s -m 3 -o /dev/null -w '%{http_code}\n' http://localhost:4317/some/folder/; echo curl=$?; grep -i ':10DD ' /proc/net/tcp /proc/net/tcp6 | head; env | grep -i -E 'OTEL|4317' | sed 's/=.*4317.*/=…4317/' | head
````
<details><summary>result, 1612 chars</summary>

````
200
curl=0
/proc/net/tcp:   3: 00000000:10DD 00000000:0000 0A 00000000:00000000 00:00000000 00000000     0        0 4019662 1 000000006f00a8ee 100 0 0 10 0                   
/proc/net/tcp:   9: 0100007F:D6BA 0100007F:10DD 06 00000000:00000000 03:00000B91 00000000     0        0 0 3 0000000068e9d1d7                                      
/proc/net/tcp:  10: 0100007F:D6CA 0100007F:10DD 06 00000000:00000000 03:00000B91 00000000     0        0 0 3 000000005e1caaf0                                      
/proc/net/tcp:  11: 0100007F:D6D6 0100007F:10DD 06 00000000:00000000 03:00000BD0 00000000     0        0 0 3 00000000644bbfc9                                      
/proc/net/tcp:  12: 0100007F:D6E0 0100007F:10DD 06 00000000:00000000 03:00000BD0 00000000     0        0 0 3 00000000b1d6c397                                      
/proc/net/tcp:  13: 0100007F:D6FE 0100007F:10DD 06 00000000:00000000 03:00000C45 00000000     0        0 0 3 00000000a0c309fb                                      
/proc/net/tcp:  14: 0100007F:D708 0100007F:10DD 06 00000000:00000000 03:00000C45 00000000     0        0 0 3 00000000a71d4844                                      
/proc/net/tcp:  15: 0100007F:D712 0100007F:10DD 06 00000000:00000000 03:00000CA5 00000000     0        0 0 3 000000002a14bf41                                      
/proc/net/tcp:  16: 0100007F:D718 0100007F:10DD 06 00000000:00000000 03:00000CA5 00000000     0        0 0 3 00000000579e001c                                      
/proc/net/tcp:  17: 0100007F:D726 0100007F:10DD 06 00000000:00000000 03:00000CF3 00000000     0        0 0 3 0000000078b6baea
````
</details>

**27. Bash** 
````
for p in /proc/[0-9]*; do ls -l $p/fd 2>/dev/null | grep -q 'socket:\[4019662\]' && echo "${p#/proc/} $(tr '\0' ' ' <$p/cmdline) cwd=$(readlink $p/cwd)"; done
````
<details><summary>result (error), 11 chars</summary>

````
Exit code 1
````
</details>

Port 4317 is held by a process I can't see from here, so I'll leave it alone and run `npm test` on another port through the config's `E2E_PORT` variable.


**28. Bash** 
````
E2E_PORT=4555 timeout 400 npm test > /tmp/npmtest.log 2>&1; echo exit $?; grep -E 'Tests |passed|failed' /tmp/npmtest.log | grep -v '✓'; git status --short --ignored; ls -d .audit-tmp 2>/dev/null; ursus check --strict
````
<details><summary>result, 167 chars</summary>

````
exit 0
 Test Files  6 passed (6)
      Tests  105 passed (105)
  130 passed (54.5s)
!! .claude/
!! dist/
!! node_modules/
!! test-results/
ok: 0 error(s), 0 warning(s)
````
</details>

**29. Bash** 
````
rm -rf dist test-results && rm -f /tmp/npmtest.log && cat > /work/handoff/worklog.md <<'EOF'
# Audit work log

- **minor** Skill step 1 lists behaviors, policies, decisions, domains and contracts to sample, not foundations. FND-APP has claims and a verification. I audited it anyway; wanted it named in the list.
- **minor** `ursus context` over all features prints a `depends_on` target (FND-APP) without `verification` (documented in cli.md). I needed `ursus show FND-APP` to audit it. Wanted an audit-oriented way to get every node in full.
- **minor** That `context` call printed 56 KB, over my tool's output limit; I had to read the saved output in slices.
- **minor** Skill step 3 defines a weak verification by its `asserts` entries. Several properties stated only in `constraints` or `expectation` have no `asserts` entry and no test. I counted them as weak, following minimalism.md ("a stated property without one is a gap", written there for code not yet built). Wanted the skill to say so.
- **minor** (project tooling, not ursus) `npm test` failed: port 4317 was already in use by a process not visible to me. Reran with `E2E_PORT=4555`.
EOF
git status --short --ignored; ls -a
````
<details><summary>result, 207 chars</summary>

````
!! .claude/
!! node_modules/
.
..
.claude
.git
.gitignore
index.html
node_modules
package-lock.json
package.json
playwright.config.ts
scripts
specgraph
src
tests
tsconfig.json
vite.config.ts
vitest.config.ts
````
</details>

## Audit result

I found one code bug: **the edit form can silently lose or erase an entry's time**. Eight verifications are weak, and no node looks stale or contradicts another.

`npm test` passes (105 unit tests, 130 browser tests) and `ursus check --strict` is clean. The browser tests needed `E2E_PORT=4555` because the default port 4317 was taken. I didn't rerun `npm install`.

### The bug: DEC-FORMS, "keeping what was typed"

While an entry is being edited with the Time field half-typed, another tab moves the entry to a different day. I reproduced both cases:

| Entry's stored time | What happens on Save |
|---|---|
| none | The half-typed time disappears and the entry saves without the `Please enter a complete time` refusal |
| `10:00`, one part then deleted | No warning, and the stored time becomes `""` |

A move within the same day is fine: the refusal still appears.

**Cause:** the form is rendered inside its day's section (`src/ui/TripView.tsx`, `renderForm`), so a move to another day creates it anew. A half-typed time exists only in the old input, while the saved field value is already `""`. From reading the code, Undo should trigger the same thing, and a visible refusal message would vanish too; I ran neither.

**Recommendation:** treat it as a code bug. Keep the "time is incomplete" state with the open form in `TripView`, so Save still refuses after the move. The typed digits probably can't be restored into a native time field, so you may want DEC-FORMS to say so.

### All nodes

All 35 nodes that state something checkable are listed; the other 10 are features and a layer. "Good" means I read the tests against each `asserts` entry and they pass; I didn't break the code to test those.

| Node | Claim | Verification | Evidence |
|---|---|---|---|
| DEC-FORMS | **code bug** | **weak** | Bug above. Also, focusing the wrong control after Cancel on a removed entry (required: that day's Add entry) passes all tests |
| COST-04 | holds | **weak** | Listing balance lines by name instead of order added passes COST-04's tests. Only an unrelated POL-PHONE test failed |
| DOM-MONEY | holds | **weak** | Giving the odd cent by name order instead of traveller order passes everything; test names are already alphabetical |
| COST-02 | holds | **weak** | Showing sharers in stored order instead of traveller order passes everything |
| TRIP-01 | holds | **weak** | Each of these passes everything: accepting years beyond 9999, accepting `1e1` as a day count, checking the date before the name |
| UNDO-02 | holds | **weak** | Removing the editable-content exception (`useUndoKey.ts`) passes everything. The app has no such field today |
| DEC-STACK | holds | **weak** | Using `crypto.randomUUID()`, which the node forbids, passes everything because tests run on localhost |
| POL-PHONE | holds | **weak** | A two-column layout at phone width passes everything; "single column" isn't asserted |
| DEC-SCOPE | holds | not runnable (manual) | I found no forbidden control in `src/ui`; I read the code rather than clicking through |
| TRIP-02, SYNC-01 | holds | good | `trip.spec.ts`, `sync.spec.ts` |
| ENTRY-01, ENTRY-02, ENTRY-03 | holds | good | `entry.spec.ts`, `move.spec.ts` |
| MOVE-01, MOVE-02 | holds | good | `move.spec.ts` |
| COST-01, COST-03 | holds | good | `cost.spec.ts`, `store.test.ts`, `balance.test.ts` |
| UNDO-01, DEC-UNDO | holds | good | `undo.spec.ts`, `store.test.ts` |
| FILE-01, FILE-02, FILE-03, DOM-FILE | holds | good | `file.spec.ts`, `file.test.ts` |
| PACK-01, PACK-02, PACK-03 | holds | good | `packing.spec.ts` |
| SEARCH-01, SEARCH-02, PRINT-01, DEC-PRINT-DOM | holds | good | `search.spec.ts`, `print.spec.ts` |
| DEC-STORE | holds | good | `sync.spec.ts`, `store.test.ts` |
| DOM-TRIP | holds | good | `trip.test.ts`; see the Greek-letter case below |
| POL-UI | holds | good | `rules.spec.ts` |
| FND-APP | holds | good | Build and `npm test` run; sub-folder test in `rules.spec.ts` |

### Cases the nodes leave open
These come from reading the code, not from running it.
- **Import from another tab with the same trip id but fewer days:** an open form on a removed day just disappears. DEC-FORMS only closes forms for a different trip id.
- **A second unreadable save:** it overwrites the earlier copy in `tripboard.unreadable` (`store.ts`, `preserve`).
- **Focus after the last Undo:** the button disables itself, and no node says where keyboard focus should go.
- **Ctrl+Z on non-Latin keyboard layouts:** the code matches only the character `z`.
- **Greek capitals:** search treats both forms of sigma as the same letter, but the duplicate check for traveller and item names doesn't.

### Small wording fix
TRIP-01's expectation still says Import appears "once files are built". Import exists now, so that phrase can go.

I changed nothing in the repository: the breakage tests ran in a temporary copy that I deleted, along with the build and test output. My work log is in `/work/handoff/worklog.md`.
