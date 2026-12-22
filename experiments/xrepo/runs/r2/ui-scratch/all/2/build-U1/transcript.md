# 2 / build-U1


**1. Bash** 
````
cd /work/tripboard; git log --oneline | head; ls -a; ls -R specgraph | head -50; cat .claude/skills/ursus-implement/SKILL.md; ls .claude/skills /opt/ursus/docs /work/handoff; cat CLAUDE.md README.md
````
<details><summary>result (error), 4548 chars</summary>

````
Exit code 1
43c0827 Add the Tripboard spec graph
3055e52 Initial commit
.
..
.claude
.git
specgraph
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

specgraph/nodes/behaviors:
COST-01.json
COST-02.json
COST-03.json
COST-04.json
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
PACK-03.json
PRINT-01.json
SEARCH-01.json
SEARCH-02.json
SYNC-01.json
TRIP-01.json
TRIP-02.json
UNDO-01.json
UNDO-02.json

specgraph/nodes/decisions:
DEC-FORMS.json
DEC-PRINT-DOM.json
DEC-SCOPE.json
DEC-STACK.json
DEC-STORE.json
DEC-UNDO.json

specgraph/nodes/domains:
DOM-FILE.json
DOM-MONEY.json
DOM-TRIP.json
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
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wr
... [2048 more characters]
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs; cat workflow.md constraints.md; cat cli.md | head -150; cat minimalism.md
````
<details><summary>result, 26689 chars</summary>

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
... [24189 more characters]
````
</details>

**3. Bash** 
````
cd /work/tripboard; cat specgraph/graph.json | head -80; cat specgraph/nodes/decisions/DEC-UNDO.json specgraph/nodes/behaviors/{UNDO,FILE,MOVE,COST-01,PACK-01,SEARCH-01}*.json specgraph/nodes/domains/{DOM-FILE,DOM-MONEY}.json; cat .claude/skills/ursus-author/SKILL.md; ursus check --strict; node -v; npm -v
````
<details><summary>result, 19882 chars</summary>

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
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DEC-UNDO",
  "type": "decision",
  "title": "What counts as an undo step",
  "category": "interface",
  "statement": "One user action is one step: add, save of an edit, remove, one move, one drop, adding a traveller or item, one tick or untick, one template click, one visit to a rate field. Creating the trip is not a step. Importing is not a step and empties the history. 50 steps are kept. History is shared between tabs and survives reload, so Undo takes back the newest change from whichever tab. There is no redo.",
  "verification": [
    {
      "command": "npx playwright test -g \"UNDO-01:\"",
      "asserts": [
        "Undo is disabled right after creating a trip",
        "25 changes can all be undone in reverse order"
      ]
    }
  ],
  "met
... [17382 more characters]
````
</details>

**4. Bash** 
````
cd /tmp; for p in react react-dom vite @vitejs/plugin-react typescript vitest @types/react @types/react-dom @types/node; do echo "$p $(npm view $p version)"; done; node -e "console.log(require('/'+require('child_process').execSync('npm root -g').toString().trim().slice(1)+'/playwright/package.json').version)"; ls -l /opt/pw-browsers/chromium
````
<details><summary>result, 328 chars</summary>

````
react 19.3.1
react-dom 19.3.1
vite 8.4.5
@vitejs/plugin-react 6.4.0
typescript 7.1.2
vitest 5.1.2
@types/react 19.3.4
@types/react-dom 19.3.0
@types/node 26.6.12
1.63.0
lrwxrwxrwx 1 root root 52 Jan  2  1980 /opt/pw-browsers/chromium -> /opt/pw-browsers/chromium-1243/chrome-linux64/chrome
Shell cwd was reset to /work/tripboard
````
</details>

**5. Bash** 
````
mkdir -p /work/tripboard/{src/{model,store,ui},tests/{unit,e2e},scripts} /work/handoff; cd /work/tripboard
cat > .gitignore <<'EOF'
node_modules/
dist/
test-results/
playwright-report/
EOF
cat > package.json <<'EOF'
{
  "name": "tripboard",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "engines": { "node": ">=22" },
  "scripts": {
    "dev": "vite",
    "typecheck": "tsc --noEmit",
    "build": "tsc --noEmit && vite build",
    "test": "vitest run && playwright test"
  }
}
EOF
npm install -q react@^19 react-dom@^19 >/dev/null && npm install -q -D vite@^8 @vitejs/plugin-react@^6 typescript@^7 vitest@^5 @types/react@^19 @types/react-dom@^19 @types/node@^22 @playwright/test@1.63.0 | tail -3; cat package.json
cat > tsconfig.json <<'EOF'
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
EOF
cat > vite.config.ts <<'EOF'
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';

export default defineConfig({
  // Relative asset URLs, so that dist/ works from any folder at any depth.
  base: './',
  plugins: [react()],
});
EOF
cat > vitest.config.ts <<'EOF'
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: { include: ['tests/unit/**/*.test.ts'] },
});
EOF
cat > playwright.config.ts <<'EOF'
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
EOF
cat > scripts/serve.mjs <<'EOF'
// Serves dist/ under one sub-folder and nothing anywhere else, for the browser tests.
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join, normalize, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const [port, folder] = process.argv.slice(2);
const root = fileURLToPath(new URL('../dist', import.meta.url));
const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };

createSe
... [27336 more characters]
````
<details><summary>result, 880 chars</summary>

````
  run `npm fund` for details

found 0 vulnerabilities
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
dist/index.html                   0.43 kB │ gzip:  0.27 kB
dist/assets/index-F0aJoQIa.css    0.77 kB │ gzip:  0.43 kB
dist/assets/index-stU7W5TQ.js   227.42 kB │ gzip: 71.50 kB

✓ built in 115ms
````
</details>

**6. Bash** 
````
cd /work/tripboard
python3 - <<'EOF'
p='src/store/store.ts'; s=open(p).read()
s=s.replace("""        setState({ doc, problem: state.problem });
        return true;""","""        // A readable document ends the complaint about an unreadable one.
        const stale = state.problem === 'unreadable' && found.unreadable === null;
        setState({ doc, problem: stale ? null : state.problem });
        return true;""")
open(p,'w').write(s)
EOF
cat > tests/unit/trip.test.ts <<'EOF'
import { describe, expect, it } from 'vitest';
import { addDays, formatDate } from '../../src/model/dates';
import type { Trip } from '../../src/model/trip';
import { isTrip } from '../../src/model/validate';

const full = (): Trip => ({
  id: 't',
  name: 'Rome',
  firstDay: '2026-05-04',
  days: [
    [
      {
        id: 'e1',
        what: 'Dinner',
        time: '19:30',
        note: 'a\nb',
        cost: { amountMinor: 1000, currency: 'JPY', paidBy: 'a', sharedBy: ['a', 'b'] },
      },
    ],
    [{ id: 'e2', what: 'Walk', time: '', note: '', cost: null }],
  ],
  travellers: [
    { id: 'a', name: 'Ann' },
    { id: 'b', name: 'Ben' },
  ],
  rates: { JPY: '0.0062', USD: '1000000' },
  packing: [
    { id: 'p', name: 'Map', packed: true },
    { id: 'q', name: 'Hat', packed: false },
  ],
});

/* eslint-disable @typescript-eslint/no-explicit-any */
const violations: [string, (t: any) => void][] = [
  ['empty trip id', (t) => (t.id = '')],
  ['blank name', (t) => (t.name = ' ')],
  ['untrimmed name', (t) => (t.name = ' Rome')],
  ['impossible first day', (t) => (t.firstDay = '2026-02-29')],
  ['first day in another form', (t) => (t.firstDay = '4.5.2026')],
  ['no days', (t) => (t.days = [])],
  ['61 days', (t) => (t.days = Array.from({ length: 61 }, () => []))],
  ['day that is no list', (t) => (t.days[1] = {})],
  ['entry that is no object', (t) => (t.days[1][0] = null)],
  ['empty entry id', (t) => (t.days[1][0].id = '')],
  ['repeated entry id across days', (t) => (t.days[1][0].id = 'e1')],
  ['blank what', (t) => (t.days[1][0].what = '')],
  ['untrimmed what', (t) => (t.days[1][0].what = 'Walk ')],
  ['time out of range', (t) => (t.days[1][0].time = '24:00')],
  ['time in another form', (t) => (t.days[1][0].time = '9:00')],
  ['note that is no string', (t) => (t.days[1][0].note = null)],
  ['missing cost', (t) => delete t.days[1][0].cost],
  ['zero amount', (t) => (t.days[0][0].cost.amountMinor = 0)],
  ['too large amount', (t) => (t.days[0][0].cost.amountMinor = 100_000_000_000)],
  ['fractional amount', (t) => (t.days[0][0].cost.amountMinor = 1.5)],
  ['unknown currency', (t) => (t.days[0][0].cost.currency = 'SEK')],
  ['unknown payer', (t) => (t.days[0][0].cost.paidBy = 'x')],
  ['unknown sharer', (t) => (t.days[0][0].cost.sharedBy = ['x'])],
  ['nobody sharing', (t) => (t.days[0][0].cost.sharedBy = [])],
  ['repeated sharer', (t) => (t.days[0][0].cost.sharedBy = ['a', 'a'])],
  ['repeated traveller id', (t) => (t.travellers[1].id = 'a')],
  ['traveller nam
... [32618 more characters]
````
<details><summary>result, 4121 chars</summary>

````
  ✓   2 tests/e2e/rules.spec.ts:5:1 › FND-APP: the app is served from a sub-folder and refers to its assets relatively (227ms)
  ✓   1 tests/e2e/entry.spec.ts:6:1 › ENTRY-01: a saved entry is the last item of its day only (626ms)
  ✓   3 tests/e2e/rules.spec.ts:23:1 › POL-UI: controls are found by role and exact name (454ms)
  ✓   5 tests/e2e/rules.spec.ts:44:1 › POL-UI: markup in a name is shown literally (382ms)
  ✓   4 tests/e2e/entry.spec.ts:23:1 › ENTRY-01: entries keep the order added, whatever their times, also after reload (552ms)
  ✓   7 tests/e2e/entry.spec.ts:33:1 › ENTRY-01: the form focuses What and has the stated fields (298ms)
  ✓   6 tests/e2e/rules.spec.ts:64:1 › POL-UI: a trip is created and an entry added with the keyboard alone (464ms)
  ✓   8 tests/e2e/entry.spec.ts:40:1 › ENTRY-01: a blank What is refused and what was typed stays (347ms)
  ✓  10 tests/e2e/entry.spec.ts:51:1 › ENTRY-01: a half-filled time is refused rather than dropped (360ms)
  ✓   9 tests/e2e/rules.spec.ts:103:3 › on a phone › POL-PHONE: nothing scrolls sideways and controls are at least 44 px high (743ms)
  ✓  11 tests/e2e/entry.spec.ts:61:1 › ENTRY-01: a change that cannot be saved is said, and the form keeps its text (515ms)
  ✓  13 tests/e2e/entry.spec.ts:73:1 › ENTRY-02: Save changes the entry in place and renames its buttons (758ms)
  ✓  14 tests/e2e/entry.spec.ts:100:1 › ENTRY-02: Cancel and Escape change nothing and return the focus (607ms)
  ✓  15 tests/e2e/entry.spec.ts:118:1 › ENTRY-02: saving unchanged values adds no undo history entry (435ms)
  ✓  16 tests/e2e/entry.spec.ts:127:1 › ENTRY-02: a change of another field in a second tab survives Save (572ms)
  ✓  17 tests/e2e/entry.spec.ts:151:1 › ENTRY-02: saving an entry removed meanwhile adds it again at the end of its day (571ms)
  ✓  18 tests/e2e/entry.spec.ts:175:1 › ENTRY-02: only one form is open at a time (417ms)
  ✓  19 tests/e2e/entry.spec.ts:193:1 › ENTRY-02: a form closes when the trip is replaced or gone (377ms)
  ✓  20 tests/e2e/entry.spec.ts:206:1 › ENTRY-03: Remove takes away only that entry, at once and for good (559ms)
  ✓  12 tests/e2e/sync.spec.ts:4:1 › SYNC-01: changes made alternately in two tabs are all present in both (4.9s)
  ✓  21 tests/e2e/trip.spec.ts:4:1 › TRIP-01: the first visit shows only the form, and submitting it creates the trip (469ms)
  ✓  22 tests/e2e/sync.spec.ts:25:1 › SYNC-01: a tab that missed the storage event keeps the stored entry (432ms)
  ✓  23 tests/e2e/trip.
... [1621 more characters]
````
</details>

All 38 browser tests passed on the first run, so I'm now breaking the code on purpose, one property at a time, to check that the tests actually catch it.


**7. Bash** 
````
mkdir -p /tmp/mut && cat > /tmp/mut/run.py <<'EOF'
import subprocess, re
M=[ # file, old, new, kind, filter
('src/model/commands.ts',"trip ?? {","(trip && false) || {",'e','TRIP-01:'),
('src/model/commands.ts',"Number(count) > MAX_DAYS","Number(count) > MAX_DAYS + 1",'e','TRIP-01:'),
('src/model/commands.ts',"Number(count) < 1 ||","Number(count) < 2 ||",'e','TRIP-01:'),
('src/model/commands.ts',"if (!name.trim())","if (!name)",'e','TRIP-01:'),
('src/model/commands.ts',"name: input.name.trim(),","name: input.name,",'e','TRIP-01:'),
('src/ui/CreateTripForm.tsx',"noValidate ","",'e','TRIP-01:'),
('src/store/store.ts',"const history = doc.trip ? [...doc.history, doc.trip].slice(-HISTORY_LIMIT) : [];","const history = [...doc.history, doc.trip!].slice(-HISTORY_LIMIT);",'e','TRIP-01:'),
('src/model/dates.ts',"result.getUTCDate() + count","result.getUTCDate() + count * 2",'e','TRIP-02:'),
('src/model/dates.ts',"d.getUTCDay()","d.getDay()",'e','TRIP-02:'),
('src/ui/TripView.tsx',"<h2 id={`day-${day}`}>Day {day + 1}</h2>","<h2 id={`day-${day}`}>Day {day + 1} {date}</h2>",'e','TRIP-02:'),
('src/model/commands.ts',"[...list, entry]","[entry, ...list]",'e','ENTRY-01:'),
('src/model/commands.ts',"[...list, entry]","[...list, entry].sort((a, b) => a.time.localeCompare(b.time))",'e','ENTRY-01:'),
('src/ui/EntryForm.tsx',"!fields.what.trim()","!fields.what",'e','ENTRY-01:'),
('src/ui/EntryForm.tsx',"time.current?.validity.badInput","false",'e','ENTRY-01:'),
('src/ui/TripView.tsx',"if (!store.apply(command)) return;","store.apply(command);",'e','ENTRY-01:'),
('src/ui/styles.css',"white-space: pre-wrap;","white-space: normal;",'e','ENTRY-01:'),
('src/ui/TripView.tsx',"const fields = { what: entry?.what ?? ''","const fields = { what: ''",'e','ENTRY-02:'),
('src/model/commands.ts',"if (after[key] !== before[key])","if (after[key] !== undefined)",'e','ENTRY-02:'),
('src/model/commands.ts',"if (!current) return withNewEntry(trip, day, fields);","if (!current) return trip;",'e','ENTRY-02:'),
('src/model/commands.ts',"      return trip;\n    }\n    return { ...trip, days: trip.days.map((list) => list.map(","      return { ...trip };\n    }\n    return { ...trip, days: trip.days.map((list) => list.map(",'e','ENTRY-02:'),
('src/ui/EntryForm.tsx',"event.key === 'Escape'","event.key === 'F2'",'e','ENTRY-02:'),
('src/ui/TripView.tsx',"exists ? editButton(opened.entryId!) : addButton(opened.day)","addButton(opened.day)",'e','ENTRY-02:'),
('src/ui/TripView.tsx',"items.splice(form.index, 0,","void (",'e','ENTRY-02:'),
('src/ui/TripView.tsx',"formRef.current?.querySelector('input')?.focus();\n      return;","",'e','ENTRY-02:'),
('src/ui/App.tsx',"key={doc.trip.id} ","",'e','ENTRY-02:'),
('src/model/commands.ts',"list.filter((e) => e.id !== entryId)","list.filter((e) => e.what !== list.find((x) => x.id === entryId)?.what)",'e','ENTRY-03:'),
('src/ui/TripView.tsx',"if (store.apply(removeEntry(trip.id, entry.id))) focusNext.current = addButton(day);","store.apply(removeEntry(trip.i
... [2713 more characters]
````
<details><summary>result, 3341 chars</summary>

````
caught src/model/commands.ts TRIP-01: (trip && false) || {
caught src/model/commands.ts TRIP-01: Number(count) > MAX_DAYS + 1
caught src/model/commands.ts TRIP-01: Number(count) < 2 ||
caught src/model/commands.ts TRIP-01: if (!name)
caught src/model/commands.ts TRIP-01: name: input.name,
caught src/ui/CreateTripForm.tsx TRIP-01: 
caught src/store/store.ts TRIP-01: const history = [...doc.history, doc.trip!].slice(-HISTORY_L
caught src/model/dates.ts TRIP-02: result.getUTCDate() + count * 2
caught src/model/dates.ts TRIP-02: d.getDay()
caught src/ui/TripView.tsx TRIP-02: <h2 id={`day-${day}`}>Day {day + 1} {date}</h2>
caught src/model/commands.ts ENTRY-01: [entry, ...list]
caught src/model/commands.ts ENTRY-01: [...list, entry].sort((a, b) => a.time.localeCompare(b.time)
caught src/ui/EntryForm.tsx ENTRY-01: !fields.what
caught src/ui/EntryForm.tsx ENTRY-01: false
caught src/ui/TripView.tsx ENTRY-01: store.apply(command);
SURVIVED src/ui/styles.css ENTRY-01: white-space: normal;
caught src/ui/TripView.tsx ENTRY-02: const fields = { what: ''
OTHER-FAIL src/model/commands.ts ENTRY-02: if (after[key] !== undefined)
Error: Process from config.webServer was not able to start. Exit code: 2


OTHER-FAIL src/model/commands.ts ENTRY-02: if (!current) return trip;
Error: Process from config.webServer was not able to start. Exit code: 2


caught src/model/commands.ts ENTRY-02:       return { ...trip };     }     return { ...trip, days: 
caught src/ui/EntryForm.tsx ENTRY-02: event.key === 'F2'
OTHER-FAIL src/ui/TripView.tsx ENTRY-02: addButton(opened.day)
Error: Process from config.webServer was not able to start. Exit code: 2


caught src/ui/TripView.tsx ENTRY-02: void (
caught src/ui/TripView.tsx ENTRY-02: 
caught src/ui/App.tsx ENTRY-02: 
caught src/model/commands.ts ENTRY-03: list.filter((e) => e.what !== list.find((x) => x.id === entr
OTHER-FAIL src/ui/TripView.tsx ENTRY-03: store.apply(removeEntry(trip.id, entry.id));
Error: Process from config.webServer was not able to start. Exit code: 2


caught src/store/browser.ts SYNC-01: {}
caught src/store/store.ts SYNC-01: const doc = state.doc;
OTHER-FAIL src/store/store.ts SYNC-01: 
Error: Process from config.webServer was not able to start. Exit code: 2


caught src/store/document.ts SYNC-01: HISTORY_LIMIT = 51
caught src/store/document.ts store HISTORY_FALLBACK = 21
caught src/store/store.ts store [doc.history]
caught src/store/store.ts store false
caught src/store/store.ts store     } catch {
caught src/store/store
... [841 more characters]
````
</details>

**8. Bash** 
````
python3 - <<'EOF'
p='tests/e2e/entry.spec.ts'; s=open(p).read()
s=s.replace("""  await expect(items.last().getByText('Table for two')).toHaveText('Table for two\\nby the window', {
    useInnerText: true,
  });""","""  // innerText, compared as is: the line break has to show (toHaveText would ignore it).
  expect(await items.last().getByText('Table for two').innerText()).toBe('Table for two\\nby the window');""")
open(p,'w').write(s)
s=open('/tmp/mut/run.py').read()
head=s[:s.index('M=[')]; tail=s[s.index(']\nfor f,o,n,k,g in M:'):]
M='''M=[
('src/ui/styles.css',"white-space: pre-wrap;","white-space: normal;",'e','ENTRY-01:'),
('src/model/commands.ts',"if (after[key] !== before[key])","if (after[key] !== before[key] || true)",'e','ENTRY-02:'),
('src/model/commands.ts',"if (!current) return withNewEntry(trip, day, fields);","if (!current) return day < 0 ? withNewEntry(trip, day, fields) : trip;",'e','ENTRY-02:'),
('src/ui/TripView.tsx',"exists ? editButton(opened.entryId!) : addButton(opened.day)","exists && !opened ? editButton(opened.entryId!) : addButton(opened.day)",'e','ENTRY-02:'),
('src/ui/TripView.tsx',"focusNext.current = addButton(day);\\n  }","focusNext.current = day < 0 ? addButton(day) : null;\\n  }",'e','ENTRY-03:'),
('src/store/store.ts',"storage.setItem(UNREADABLE_KEY, text);","storage.setItem(UNREADABLE_KEY, text.slice(1));",'e','SYNC-01:'),
'''
open('/tmp/mut/run2.py','w').write(head+M+tail)
EOF
python3 -I /tmp/mut/run2.py; git diff --stat; npm test 2>&1 | grep -E "passed|failed|✘|Tests "
````
<details><summary>result, 662 chars</summary>

````
caught src/ui/styles.css ENTRY-01: white-space: normal;
caught src/model/commands.ts ENTRY-02: if (after[key] !== before[key] || true)
caught src/model/commands.ts ENTRY-02: if (!current) return day < 0 ? withNewEntry(trip, day, field
OTHER-FAIL src/ui/TripView.tsx ENTRY-02: exists && !opened ? editButton(opened.entryId!) : addButton(
Error: Process from config.webServer was not able to start. Exit code: 2


caught src/ui/TripView.tsx ENTRY-03: focusNext.current = day < 0 ? addButton(day) : null;   }
caught src/store/store.ts SYNC-01: storage.setItem(UNREADABLE_KEY, text.slice(1));
 Test Files  3 passed (3)
      Tests  58 passed (58)
  38 passed (15.4s)
````
</details>

**9. Bash** 
````
python3 - <<'EOF'
s=open('/tmp/mut/run2.py').read()
head=s[:s.index('M=[')]; tail=s[s.index(']\nfor f,o,n,k,g in M:'):]
open('/tmp/mut/run3.py','w').write(head+'''M=[('src/ui/TripView.tsx',"exists ? editButton(opened.entryId!)","exists && opened.day < 0 ? editButton(opened.entryId!)",'e','ENTRY-02:'),
'''+tail)
EOF
python3 -I /tmp/mut/run3.py; git status --short | wc -l
````
<details><summary>result, 94 chars</summary>

````
caught src/ui/TripView.tsx ENTRY-02: exists && opened.day < 0 ? editButton(opened.entryId!)
11
````
</details>

**10. Bash** 
````
cat > /tmp/mut/nodes.py <<'EOF'
import json
def edit(path, constraints=(), asserts=(), verification=None):
    p='specgraph/nodes/'+path
    d=json.load(open(p))
    if constraints: d.setdefault('constraints',[]).extend(constraints)
    if asserts: d['verification'][0]['asserts'].extend(asserts)
    if verification: d['verification'].append(verification)
    open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')

edit('behaviors/TRIP-01.json', constraints=[
 "One refusal is shown at a time, for the first field at fault: `Please enter a trip name`, `Please enter the first day` (missing, incomplete or with a year beyond 9999), `Number of days must be a whole number from 1 to 60` (digits only)."],
 asserts=["each refusal shows the message stated for its field"])
edit('behaviors/ENTRY-01.json', constraints=[
 "A half-filled Time field is refused with `Please enter a complete time`, instead of saving the entry without a time."],
 asserts=["a half-filled time is refused with `Please enter a complete time`",
          "when the change cannot be written, the form stays open with what was typed"])
edit('decisions/DEC-FORMS.json', constraints=[
 "Pressing the button of the form that is already open keeps what was typed and focuses \"What\".",
 "A form closes only once its change has been saved; if writing fails it stays open.",
 "While its entry has been removed elsewhere, the edit form stays where the entry was. The re-added entry is a new one (new id), and since the Edit button that opened the form is gone, Save and Cancel then focus that day's Add entry button."],
 asserts=["pressing the button of the open form keeps what was typed",
          "a form whose entry was removed meanwhile stays with its text, and Save then focuses Add entry",
          "a form closes when the trip is replaced or gone"])
edit('decisions/DEC-STORE.json', constraints=[
 "Unreadable text first met while making a change (no storage event arrived) is copied and reported as above, and that change is not applied. If the copy cannot be written, nothing overwrites the text.",
 "If storage cannot be read at all, nothing is written and a change is answered with `This change could not be saved`.",
 "An alert about storage disappears with the next successful write; the one about unreadable text also once a readable document is found."],
 verification={"command":"npx vitest run tests/unit/store.test.ts","asserts":[
  "a failing write is retried once with the newest 20 history entries, and a change that still fails is not applied and reported",
  "a command that changes nothing writes nothing",
  "unreadable text is copied to tripboard.unreadable before anything overwrites it, also when first met during a change, and is never overwritten without a copy",
  "nothing is written when storage cannot be read"]})
EOF
python3 -I /tmp/mut/nodes.py && ursus fmt; ursus fmt --check; ursus check --strict; git diff --stat; for n in TRIP-01 ENTRY-01 DEC-FORMS DEC-STORE; do echo "== $n"; ursus
... [53 more characters]
````
<details><summary>result, 1858 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
 specgraph/nodes/behaviors/ENTRY-01.json  |  7 +++++--
 specgraph/nodes/behaviors/TRIP-01.json   |  6 ++++--
 specgraph/nodes/decisions/DEC-FORMS.json | 12 ++++++++++--
 specgraph/nodes/decisions/DEC-STORE.json | 14 +++++++++++++-
 4 files changed, 32 insertions(+), 7 deletions(-)
== TRIP-01
dependents:COST-01 dependents:FILE-01 dependents:PACK-01 dependents:TRIP-02 dependents:COST-02 dependents:ENTRY-01 dependents:FILE-02 dependents:PACK-02 dependents:PACK-03 dependents:COST-03 dependents:ENTRY-02 dependents:ENTRY-03 dependents:FILE-03 dependents:MOVE-01 dependents:PRINT-01 dependents:SEARCH-01 dependents:SYNC-01 dependents:COST-04 dependents:SEARCH-02 dependents:UNDO-01 dependents:MOVE-02 dependents:UNDO-02 
== ENTRY-01
dependents:ENTRY-02 dependents:ENTRY-03 dependents:MOVE-01 dependents:SEARCH-01 dependents:SYNC-01 dependents:COST-02 dependents:PRINT-01 dependents:SEARCH-02 dependents:UNDO-01 dependents:COST-03 dependents:FILE-02 dependents:MOVE-02 dependents:UNDO-02 dependents:COST-04 dependents:FILE-03 
== DEC-FORMS
constrained:ENTRY constrained:ENTRY-01 constrained:ENTRY-02 constrained:ENTRY-03 constrained:COST constrained:COST-01 constrained:COST-02 constrained:COST-03 constrained:COST-04 
== DEC-STORE
decided:FND-APP decided:DEC-STACK decided:DEC-SCOPE decided:POL-UI decided:POL-PHONE decided:TRIP decided:ENTRY decided:MOVE decided:UNDO decided:COST decided:PACK decided:SEARCH decided:FILE decided:PRINT decided:TRIP-01 decided:TRIP-02 decided:SYNC-01 decided:ENTRY-01 decided:ENTRY-02 decided:ENTRY-03 decided:MOVE-01 decided:MOVE-02 decided:UNDO-01 decided:UNDO-02 decided:COST-01 decided:COST-02 decided:COST-03 decided:COST-04 decided:PACK-01 decided:PACK-02 decided:PACK-03 decided:SEARCH-01 decided:SEARCH-02 decided:FILE-01 decided:FILE-02 decided:FILE-03 decided:PRINT-01
````
</details>

**11. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log, U1

- TRIP-01: no wording given for the create form's refusals. Wanted the messages; source: own assumption. Wrote them into TRIP-01. Minor.
- ENTRY-01 / POL-UI: silent on a half-filled time field, whose value reads as "" and would be dropped silently. Source: own assumption (refuse with `Please enter a complete time`), written into ENTRY-01. Minor.
- DEC-FORMS: "Save and Cancel return focus to the button that opened it" cannot hold when the edited entry was removed meanwhile, and where the form sits then is not said. Source: own assumption (form stays at the old place; focus goes to Add entry), written into DEC-FORMS. Minor.
- DEC-FORMS: silent on pressing the button of the form that is already open. Source: own assumption (keep what was typed), written into DEC-FORMS. Minor.
- DEC-STORE: silent on unreadable text first met during a write, on a failing copy to tripboard.unreadable, on storage that cannot be read, and on when the alerts disappear. Source: own assumption, written into DEC-STORE. Minor.
- ursus-implement step 4: "see the new tests fail on the base revision" says nothing for the first unit (there is no code at the base). Relied on the mutation checks only. Minor.
EOF
npm install 2>&1 | tail -2 && npm run build 2>&1 | tail -4 && npm test 2>&1 | grep -E "passed|failed|✘|Tests " && grep -oE '(src|href)="[^"]*"' dist/index.html && ursus check --strict && git add -A && git status --short && git commit -q -F - <<'EOF'
Add scaffolding, trip creation, entries, saving and two-tab safety

Vite + React + TypeScript project with Vitest and Playwright tests, the
stored document and its store (DEC-STORE), the create-trip form, one
region per day, and adding, editing and removing entries (FND-APP,
TRIP-01, TRIP-02, ENTRY-01..03, SYNC-01).

Open decisions:
- Create form refusals: one message at a time, with new wording; alternative: all at once or other wording (TRIP-01)
- A half-filled time is refused; alternative: save without a time (ENTRY-01)
- Pressing the open form's button keeps the typed text; alternative: reset the form (DEC-FORMS)
- A form whose entry was removed stays in place, and focus then goes to Add entry; alternative: move it to the end of the day (DEC-FORMS)
- Unreadable text met during a change: the change is dropped and reported; alternative: apply it to an empty trip (DEC-STORE)
- Without a copy of unreadable text, or if storage cannot be read, nothing is written; alternative: overwrite (DEC-STORE)
EOF
ursus sync --code src --code tests --code scripts; git log --oneline | head -1; git status --short
````
<details><summary>result, 1318 chars</summary>

````
found 0 vulnerabilities
dist/assets/index-F0aJoQIa.css    0.77 kB │ gzip:  0.43 kB
dist/assets/index-CAE7WF4d.js   227.47 kB │ gzip: 71.51 kB

✓ built in 113ms
 Test Files  3 passed (3)
      Tests  58 passed (58)
  38 passed (11.6s)
href="data:,"
src="./assets/index-CAE7WF4d.js"
href="./assets/index-F0aJoQIa.css"
ok: 0 error(s), 0 warning(s)
A  .gitignore
A  index.html
A  package-lock.json
A  package.json
A  playwright.config.ts
A  scripts/serve.mjs
M  specgraph/nodes/behaviors/ENTRY-01.json
M  specgraph/nodes/behaviors/TRIP-01.json
M  specgraph/nodes/decisions/DEC-FORMS.json
M  specgraph/nodes/decisions/DEC-STORE.json
A  src/main.tsx
A  src/model/commands.ts
A  src/model/dates.ts
A  src/model/trip.ts
A  src/model/validate.ts
A  src/store/browser.ts
A  src/store/document.ts
A  src/store/store.ts
A  src/ui/App.tsx
A  src/ui/CreateTripForm.tsx
A  src/ui/EntryForm.tsx
A  src/ui/TripView.tsx
A  src/ui/styles.css
A  tests/e2e/entry.spec.ts
A  tests/e2e/helpers.ts
A  tests/e2e/rules.spec.ts
A  tests/e2e/sync.spec.ts
A  tests/e2e/trip.spec.ts
A  tests/unit/architecture.test.ts
A  tests/unit/store.test.ts
A  tests/unit/trip.test.ts
A  tsconfig.json
A  vite.config.ts
A  vitest.config.ts
ok: 0 of 1 change(s) break the spec/code rule
920a407 Add scaffolding, trip creation, entries, saving and two-tab safety
````
</details>

U1 is built and committed as one commit (`920a407`). The app lets you create a trip, shows one region per day, lets you add, edit and remove entries, saves to `localStorage`, and keeps two tabs in step.

**What's in it**
- A Vite + React + strict TypeScript project. Code is split into `src/model` (pure functions and the trip validator), `src/store` (the stored document, history and other-tab updates) and `src/ui`.
- Unit tests, plus browser tests that run against the built app served from `/some/folder/`.

**Checks**

| Check | Result |
|---|---|
| `npm install && npm run build` (includes the type check) | Passed; `dist/index.html` uses relative asset URLs |
| `npm test` | 58 unit and 38 browser tests passed |
| Breaking the code on purpose | Every break was caught in the end. The first run showed a missing check for line breaks in notes, which I fixed; some breaks didn't compile and were rewritten |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync` | All clean |

There is no linter: the repository had none and I didn't add one. I didn't run a "new tests fail on the old code" check, because there was no code before this unit. I checked the "no excluded features" rule (DEC-SCOPE) by going through the controls in the code, not by hand in a browser.

**Nodes changed**

These fill gaps in the spec, and you can overrule any of them (they're also listed in the commit message):
- **`TRIP-01`:** the wording of the create-form error messages, shown one at a time.
- **`ENTRY-01`:** a half-filled time is refused with `Please enter a complete time` rather than silently dropped.
- **`DEC-FORMS`:**
  - Pressing the button of an already open form keeps what you typed.
  - A form stays open if saving fails.
  - If the entry being edited is removed elsewhere, the form stays where it was.
- **`DEC-STORE`:**
  - What happens if saved data turns unreadable during a change, can't be backed up, or storage can't be read.
  - When the storage alerts disappear.
  - A new unit test command in its verification.

**Where I departed from the spec**
- **Focus after Save or Cancel:** `DEC-FORMS` says focus returns to the button that opened the form. If the entry was removed meanwhile, that button no longer exists, so focus goes to the day's Add entry button. The node now says so.
- **Not built yet:** "Import trip" and Undo belong to later units. The undo history is already being saved.

The work log is in `/work/handoff/worklog.md`.
