# 1 / build-U1


**1. Bash** 
````
git log --oneline | head && ls -a && ls -R .claude specgraph /work/handoff /opt/ursus/docs | head -80 && cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 9200 chars</summary>

````
7336983 Add the Tripboard spec graph
3055e52 Initial commit
.
..
.claude
.git
specgraph
.claude:
skills

.claude/skills:
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

.claude/skills/ursus-audit:
SKILL.md

.claude/skills/ursus-author:
SKILL.md

.claude/skills/ursus-coherence:
SKILL.md

.claude/skills/ursus-implement:
SKILL.md

.claude/skills/ursus-review:
SKILL.md

/opt/ursus/docs:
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

/opt/ursus/docs/examples:
index.md
layers.md
minimal.md
pins.md
policy.md

/work/handoff:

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

specgraph/nodes/api_contracts:
API-FILE.json

specgraph/nodes/behaviors:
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
4. **Verify.** Run every `command` in the `verification` of the nodes 
... [6700 more characters]
````
</details>

**2. Bash** 
````
cat specgraph/graph.json | head -40; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/constraints.md /opt/ursus/docs/minimalism.md; cat specgraph/nodes/behaviors/MOVE-02.json specgraph/nodes/behaviors/FILE-02.json specgraph/nodes/behaviors/PHONE-01.json specgraph/nodes/api_contracts/API-FILE.json; ursus check --strict
````
<details><summary>result, 24863 chars</summary>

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
4. **Verify** by running every check in the node's `verification`, making sure tha
... [22363 more characters]
````
</details>

**3. Bash** 
````
node -v; npm -v; npm view vite version; npm view react version; npm view typescript version; npm view vitest version; npm view @playwright/test version; npm view @vitejs/plugin-react version; npm ls -g --depth=0; ls /opt/pw-browsers
````
<details><summary>result, 1097 chars</summary>

````
v22.23.5
10.9.9
8.4.5
19.3.1
7.1.2
5.1.2
1.66.1
6.4.0
/opt/node22/lib
├── @anthropic-ai/claude-code@2.1.42 -> ./../../npm-tools/node_modules/@anthropic-ai/claude-code
├── chromedriver@147.0.0 -> ./../../node-tools/node_modules/chromedriver
├── corepack@0.36.0
├── docx@9.7.1 -> ./../../node-tools/node_modules/docx
├── eslint@10.1.0 -> ./../../node-tools/node_modules/eslint
├── http-server@14.1.1 -> ./../../node-tools/node_modules/http-server
├── nodemon@3.1.14 -> ./../../node-tools/node_modules/nodemon
├── npm@10.9.9
├── playwright@1.63.0 -> ./../../node-tools/node_modules/playwright
├── pnpm@10.28.0 -> ./../../node-tools/node_modules/pnpm
├── prettier@3.8.1 -> ./../../node-tools/node_modules/prettier
├── serve@14.2.6 -> ./../../node-tools/node_modules/serve
├── ts-node@10.9.2 -> ./../../node-tools/node_modules/ts-node
├── typescript@6.0.2 -> ./../../node-tools/node_modules/typescript
└── yarn@1.22.22 -> ./../../node-tools/node_modules/yarn

chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh
````
</details>

**4. Bash** 
````
mkdir -p src/ui tests/unit tests/e2e
cat > package.json <<'EOF'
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
  }
}
EOF
printf 'node_modules/\ndist/\ntest-results/\nplaywright-report/\nblob-report/\n' > .gitignore
cat > tsconfig.json <<'EOF'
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
EOF
cat > vite.config.ts <<'EOF'
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';

export default defineConfig({
  base: './',
  plugins: [react()],
  build: { target: 'es2020' },
});
EOF
cat > vitest.config.ts <<'EOF'
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: { include: ['tests/unit/**/*.test.{ts,tsx}'] },
});
EOF
cat > playwright.config.ts <<'EOF'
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
EOF
cat > tests/serve-dist.mjs <<'EOF'
// Serves dist/ under /some/folder/ only; everything else, the root included, is 404.
import { readFile } from 'node:fs/promises';
import { createServer } from 'node:http';
import { extname, join, normalize, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const dist = fileURLToPath(new URL('../dist', import.meta.url));
const prefix = '/some/folder/';
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css' };

createServer(async (request, response) => {
  const { pathname } = new URL(request.url ?? '/', 'http://localhost');
  const file = normalize(join(dist, pathname.slice(prefix.length) || 'index.html'));
  try {
    if (!pathname.startsWith(prefix) || !file.startsWith(dist + sep)) throw new Error('outside');
    const body = await readFile(file);
    response.writ
... [22850 more characters]
````
<details><summary>result, 497 chars</summary>

````
found 0 vulnerabilities

12 packages are looking for funding
  run `npm fund` for details

found 0 vulnerabilities


> tripboard@1.0.0 typecheck
> tsc --noEmit

vite v8.4.5 building client environment for production...
transforming...
✓ 24 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.43 kB │ gzip:  0.27 kB
dist/assets/index-CCBh6W9t.css    0.87 kB │ gzip:  0.51 kB
dist/assets/index-C8Uzg838.js   227.24 kB │ gzip: 71.39 kB

✓ built in 96ms
````
</details>

**5. Bash** 
````
cd /work/tripboard
cat > tests/unit/store.test.ts <<'EOF'
import { describe, expect, it } from 'vitest';
import { addEntry, createTrip, editEntry, removeEntry, tripKey } from '../../src/changes';
import { createStore, STORAGE_KEY, UNREADABLE_KEY } from '../../src/store';
import type { Trip } from '../../src/types';

class FakeStorage {
  items = new Map<string, string>();
  writes = 0;
  quota = Infinity;
  getItem(key: string) {
    return this.items.get(key) ?? null;
  }
  setItem(key: string, value: string) {
    if (value.length > this.quota) throw Object.assign(new Error('full'), { name: 'QuotaExceededError' });
    this.writes++;
    this.items.set(key, value);
  }
  doc() {
    return JSON.parse(this.items.get(STORAGE_KEY)!);
  }
}

const rename = (name: string) => (trip: Trip | null) => (trip!.name === name ? trip : { ...trip!, name });

function setup() {
  const storage = new FakeStorage();
  const store = createStore(() => storage);
  store.commit(createTrip('Alps', '2027-05-03', 2));
  return { storage, store };
}

describe('store', () => {
  it('pushes exactly one history step and writes trip and history together', () => {
    const { storage, store } = setup();
    const writes = storage.writes;
    store.commit(rename('B'));
    expect(storage.writes).toBe(writes + 1);
    expect(storage.doc().version).toBe(1);
    expect(storage.doc().trip.name).toBe('B');
    expect(storage.doc().history.map((s: { trip: Trip | null }) => s.trip?.name ?? null)).toEqual([null, 'Alps']);
    expect(store.getSnapshot()).toMatchObject({ historyLength: 2, trip: { name: 'B' } });
  });

  it('applies a commit from a stale view to the latest stored trip', () => {
    const { storage, store } = setup();
    const other = createStore(() => storage);
    const key = tripKey(store.getSnapshot().trip!);
    other.commit(addEntry(key, 0, { id: 'a', title: 'A', time: '', note: '', cost: null }));
    store.commit(addEntry(key, 0, { id: 'b', title: 'B', time: '', note: '', cost: null }));
    expect(storage.doc().trip.days[0].map((e: { id: string }) => e.id)).toEqual(['a', 'b']);
  });

  it('does not bring back an entry removed elsewhere, and writes nothing for it', () => {
    const { storage, store } = setup();
    const key = tripKey(store.getSnapshot().trip!);
    store.commit(addEntry(key, 0, { id: 'a', title: 'A', time: '', note: '', cost: null }));
    createStore(() => storage).commit(removeEntry('a'));
    const writes = storage.writes;
    expect(store.commit(editEntry(key, 'a', { title: 'X', time: '', note: '' }))).toBe(true);
    expect(storage.writes).toBe(writes);
    expect(store.getSnapshot().trip!.days[0]).toEqual([]);
  });

  it('writes nothing for a no-op change', () => {
    const { storage, store } = setup();
    const writes = storage.writes;
    store.commit(rename('Alps'));
    store.commit(createTrip('Other', '2027-01-01', 5));
    store.commit(removeEntry('nothing'));
    expect(storage.writes).toBe(writes);
    expect(store.getSnapsh
... [29848 more characters]
````
<details><summary>result, 1445 chars</summary>

````
> tripboard@1.0.0 test:unit
> vitest run


 RUN  v5.1.2 /work/tripboard


 Test Files  2 passed (2)
      Tests  19 passed (19)
   Start at  15:45:23
   Duration  175ms (transform 70%, tests 16%, import 11%, worker 3%)

  1) tests/e2e/save.spec.ts:83:3 › SAVE-02: the add form closes when the trip is none and stays closed 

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


      87 |     const original = await stored(page);
      88 |     await overwrite(other, change);
    > 89 |     await expect(page.locator('form')).toHaveCount(0);
         |                                        ^
      90 |     await other.evaluate((doc) => localStorage.setItem('tripboard', JSON.stringify(doc)), original);
      91 |     await expect(page.getByRole('heading', { level: 1 })).toHaveText('Alps');
      92 |     await expect(page.locator('form')).toHaveCount(0);
        at /work/tripboard/tests/e2e/save.spec.ts:89:40

    Error Context: test-results/save-SAVE-02-the-add-form--35784-ip-is-none-and-stays-closed/error-context.md

  1 failed
    tests/e2e/save.spec.ts:83:3 › SAVE-02: the add form closes when the trip is none and stays closed 
  50 passed (17.1s)
````
</details>

**6. Bash** 
````
cd /work/tripboard
python3 - <<'EOF'
import re
p='tests/e2e/save.spec.ts'; s=open(p).read()
s=s.replace("""    await overwrite(other, change);
    await expect(page.locator('form')).toHaveCount(0);""","""    await overwrite(other, change);
    // with no trip the create form is a form too, so look for the entry form's field
    await expect(field(page, 'What')).toHaveCount(0);""")
open(p,'w').write(s)
p='tests/e2e/trip.spec.ts'; s=open(p).read()
s=s.replace("""    await createTrip(page, '  Alps  ', '2027-05-03', String(count)).catch(() => {});
""","""    await page.getByLabel('Trip name').fill('  Alps  ');
    await page.getByLabel('First day').fill('2027-05-03');
    await page.getByLabel('Number of days').fill(String(count));
    await button(page, 'Create trip').click();
""")
open(p,'w').write(s)
EOF
npm test 2>&1 | tail -8
# existing-behaviour mutation checks
run() { # file, sed expr, grep
  cp "$1" /tmp/bak; sed -i "$2" "$1"; if cmp -s "$1" /tmp/bak; then echo "NOCHANGE $2"; fi
  printf '== %s: %s -> ' "$3" "$2"
  if [ "$3" = unit ]; then npx vitest run 2>&1 | grep -E 'Tests ' ; else (npx vite build >/dev/null 2>&1; npx playwright test --grep "$3" 2>&1 | grep -E '^ +[0-9]+ (passed|failed|flaky)' | tr '\n' ' '; echo); fi
  cp /tmp/bak "$1"
}
S=src/store.ts; C=src/changes.ts; V=src/ui/TripView.tsx; F=src/ui/CreateTripForm.tsx; D=src/dates.ts
run $C 's/trip ?? {/(null as Trip | null) ?? {/' "TRIP-01:"
run $F 's/!trimmed)/false)/' "TRIP-01:"
run $F 's/count > 60/count > 61/' "TRIP-01:"
run $F 's/|| !Number.isInteger(count)//' "TRIP-01:"
run $D 's/new Date(Date.UTC(year, month - 1, day))/new Date(year, month - 1, day)/' "TRIP-02:"
run $C 's/\[\.\.\.day, entry\]/[...day, entry].sort((a, b) => a.time.localeCompare(b.time))/' "ENTRY-01:"
run $V 's/useEffect(() => what/useEffect(() => void what/' "ENTRY-01:"
run src/ui/EntryForm.tsx 's/useEffect(() => what.current?.focus(), \[\]);/useEffect(() => {}, []);/' "ENTRY-01:"
run $V 's/focusNext.current = current.entryId === null.*$/void dayIndex;/' "ENTRY-0[12]:"
run src/styles.css 's/white-space: pre-wrap;/white-space: normal;/' "ENTRY-01:"
run $C 's/{ \.\.\.entry, \.\.\.fields }/{ ...entry, ...fields, id: entry.id + 1 }/' "ENTRY-02:"
run $V 's/focusNext.current = `add:${dayIndex}`;$/return;/' "ENTRY-03:"
run $C 's/day.filter((entry) => entry.id !== id)/day.filter((entry) => entry.title !== trip.days.flat().find((e) => e.id === id)!.title)/' "ENTRY-03:"
run src/store.ts 's/  events?.addEventListener(/  void events; (undefined as EventTarget | undefined)?.addEventListener(/' "SAVE-02:"
run $V 's/if (stale) setForm(null);/if (stale) void 0;/' "SAVE-02:"
run $V 's/form.tripKey !== key ||/false ||/' "SAVE-02:"
run $S 's/const { doc, problem } = read();\n      const wanted/X/; s/    const { doc, problem } = read();$/    const { doc, problem } = events ? { doc: { version: 1 as const, trip: snapshot.trip, history: [] }, problem: snapshot.readProblem } : read();/' "SAVE-03:"
run $S 's/if (!isQuotaError(error) || 
... [743 more characters]
````
<details><summary>result, 4108 chars</summary>

````
  ✓  46 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2027-04-03 in America/New_York (285ms)
  ✓  47 tests/e2e/trip.spec.ts:104:7 › Pacific/Auckland › TRIP-02: consecutive dates from 2027-01-31 in Pacific/Auckland (281ms)
  ✓  48 tests/e2e/trip.spec.ts:104:7 › Pacific/Auckland › TRIP-02: consecutive dates from 2027-12-31 in Pacific/Auckland (238ms)
  ✓  49 tests/e2e/trip.spec.ts:104:7 › Pacific/Auckland › TRIP-02: consecutive dates from 2028-02-28 in Pacific/Auckland (271ms)
  ✓  50 tests/e2e/trip.spec.ts:104:7 › Pacific/Auckland › TRIP-02: consecutive dates from 2027-03-13 in Pacific/Auckland (254ms)
  ✓  51 tests/e2e/trip.spec.ts:104:7 › Pacific/Auckland › TRIP-02: consecutive dates from 2027-04-03 in Pacific/Auckland (236ms)

  51 passed (15.5s)
== TRIP-01:: s/trip ?? {/(null as Trip | null) ?? {/ ->   1 failed   11 passed (7.3s) 
== TRIP-01:: s/!trimmed)/false)/ ->   1 failed   11 passed (6.2s) 
== TRIP-01:: s/count > 60/count > 61/ ->   1 failed   11 passed (7.0s) 
== TRIP-01:: s/|| !Number.isInteger(count)// ->   1 failed   11 passed (7.3s) 
== TRIP-02:: s/new Date(Date.UTC(year, month - 1, day))/new Date(year, month - 1, day)/ ->   5 failed   6 passed (18.3s) 
== ENTRY-01:: s/\[\.\.\.day, entry\]/[...day, entry].sort((a, b) => a.time.localeCompare(b.time))/ ->   1 failed   5 passed (6.1s) 
NOCHANGE s/useEffect(() => what/useEffect(() => void what/
== ENTRY-01:: s/useEffect(() => what/useEffect(() => void what/ ->   6 passed (2.0s) 
== ENTRY-01:: s/useEffect(() => what.current?.focus(), \[\]);/useEffect(() => {}, []);/ ->   2 failed   4 passed (6.8s) 
== ENTRY-0[12]:: s/focusNext.current = current.entryId === null.*$/void dayIndex;/ ->   3 failed   6 passed (13.2s) 
== ENTRY-01:: s/white-space: pre-wrap;/white-space: normal;/ ->   1 failed   5 passed (2.1s) 
== ENTRY-02:: s/{ \.\.\.entry, \.\.\.fields }/{ ...entry, ...fields, id: entry.id + 1 }/ ->   1 failed   2 passed (6.3s) 
== ENTRY-03:: s/focusNext.current = `add:${dayIndex}`;$/return;/ ->   1 failed 
== ENTRY-03:: s/day.filter((entry) => entry.id !== id)/day.filter((entry) => entry.title !== trip.days.flat().find((e) => e.id === id)!.title)/ ->   1 failed 
== SAVE-02:: s/  events?.addEventListener(/  void events; (undefined as EventTarget | undefined)?.addEventListener(/ ->   6 failed 
== SAVE-02:: s/if (stale) setForm(null);/if (stale) void 0;/ ->   1 failed   5 passed (7.4s) 
== SAVE-02:: s/form.tripKey !== key ||/false ||/ ->   1 failed   5 passed (7.3s) 

... [1608 more characters]
````
</details>

**7. Bash** 
````
cd /work/tripboard
python3 - <<'EOF'
import json
def edit(path, f):
    n=json.load(open(path)); f(n); json.dump(n, open(path,'w'), indent=2, ensure_ascii=False); open(path,'a').write('\n')
b='specgraph/nodes/behaviors/'
def s2(n):
    n['constraints'].append("Trip name, first day and number of days never change within a trip: a stored trip that differs in one of them is another trip, so open forms close. One equal in all three (a re-import of the same trip) counts as the same trip, and a form stays open if its day or entry is still there")
    n['verification'][0]['asserts'] += [
        "an open edit form keeps what was typed when the other tab changes its entry, and Save wins",
        "a form closes without saving when its entry is removed or the trip is gone or replaced, and stays closed"]
edit(b+'SAVE-02.json', s2)
def s4(n):
    n['constraints'] += [
        "A stored value is unreadable if it is not JSON of the version 1 document shape (field types, 1 to 60 days, a real first day); the other DOM-TRIP invariants are not checked on loading. A newer copy replaces an older one under \"tripboard.unreadable\"",
        "The \"Could not save\" alert stays until a later save succeeds; the unreadable alert stays until a readable trip is stored"]
    n['verification'][0]['asserts'] += [
        "a form whose Save failed stays open with what was typed",
        "when storage is not available an alert says so"]
    n['verification'].append({"command":"npm run test:unit -- tests/unit/store.test.ts","asserts":["nothing is written when the unreadable value cannot be copied or storage is not available","a change is refused only if it does not fit with an empty history"]})
edit(b+'SAVE-04.json', s4)
def pp(n):
    n['verification'].append({"command":"npm run test:e2e -- --grep \"POL-PHONE:\"","asserts":["creating a trip and adding, editing and removing an entry work by tap at 360px with 200-character unbroken text, without horizontal scrolling and with controls at least 40px high"]})
edit('specgraph/nodes/policies/POL-PHONE.json', pp)
EOF
ursus fmt; git diff --stat; for n in SAVE-02 SAVE-04 POL-PHONE; do echo "== $n"; ursus affected $n; done; ursus check --strict
cat > /work/handoff/worklog.md <<'EOF'
# Work log, U1

- POL-PHONE verification (`--grep "PHONE-01:"`): selects no test in this unit, PHONE-01 is a later behavior. Wanted a check for the rule itself. Added `POL-PHONE:` e2e tests and a second verification entry on the node. Minor.
- SAVE-02: "the day of an open form no longer exists (… trip replaced by import)" does not say when a day of a replaced trip "no longer exists" (days have no identity). Own assumption: a trip with another name, first day or day count is another trip; written into SAVE-02. Minor.
- SAVE-04 / DEC-STORE: "unreadable" is not defined (JSON only, shape, or all DOM-TRIP invariants?), nor what happens to an older `tripboard.unreadable` copy. Own assumption: shape check, newest copy wins; written into SAVE-04. Minor.
- Repository
... [1448 more characters]
````
<details><summary>result, 3284 chars</summary>

````
0 file(s) changed
 specgraph/nodes/behaviors/SAVE-02.json  |  7 +++++--
 specgraph/nodes/behaviors/SAVE-04.json  | 15 +++++++++++++--
 specgraph/nodes/policies/POL-PHONE.json |  6 ++++++
 3 files changed, 24 insertions(+), 4 deletions(-)
== SAVE-02
dependents	SAVE-03	1	A tab never overwrites changes made elsewhere
== SAVE-04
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
constrained	PACK-02	0	Templates add a sensible list in one click
constrained	FILE	0	Export and import
constrained	FILE-01	0	Export the trip
constrained	FILE-02	0	Import a trip after asking
constrained	FILE-03	0	Refuse a file that is not a trip
constrained	PRINT	0	Printing
constrained	PRINT-01	0	Print the whole trip
constrained	PHONE	0	Phone use
constrained	PHONE-01	0	The whole app works on a 360px touch screen
ok: 0 error(s), 0 warning(s)
 Test Files  2 passed (2)
      Tests  19 passed (19)
  51 passed (15.6s)
fmt ok
A  .gitignore
A  index.html
A  package-lock.json
A  package.json
A  playwright.config.ts
M  specgraph/nodes/behaviors/SAVE-02.json
M  specgraph/nodes/behaviors/SAVE-04.json
M  specgraph/nodes/policies/POL-
... [784 more characters]
````
</details>

**8. Bash** 
````
ursus sync --code src --code tests --code index.html; echo "exit $?"; rm -rf node_modules dist && npm install >/dev/null 2>&1 && npm test 2>&1 | grep -E 'Tests |[0-9]+ (passed|failed)' | grep -v '✓'; git status --short
cat >> /work/handoff/worklog.md <<'EOF'
- `ursus sync --code src tests index.html` (the skill says `sync --code PATH...`): rejected, the flag has to be repeated (`--code src --code tests`). Got it from the usage error. Minor.
EOF
````
<details><summary>result, 126 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
exit 0
 Test Files  2 passed (2)
      Tests  19 passed (19)
  51 passed (15.1s)
````
</details>

U1 is built and committed as one commit (`6258668`). After a clean reinstall, `npm test` passes: 19 unit tests and 51 browser tests.

**What's built**
- A Vite, React and strict TypeScript project that builds to `dist/` and is tested from a sub-folder URL.
- One store module (`src/store.ts`) that handles all saving, including undo history, grouping and storage problems. Undo and replace-trip exist there, but their buttons belong to later units.
- Creating a trip, the day view, and adding, editing and removing entries. Other open tabs update at once and don't overwrite each other's changes.

**Checks**
- **Tests:** `npm test` passes, and the build's `tsc --noEmit` type check is clean. The repo has no linter, so none was run.
- **Do the tests catch breakage?** I broke the code on purpose, one property at a time, and each real break made a test fail. I didn't break every stated property, and didn't run the new tests against the old code, which had no app at all.
- **Spec graph:** `ursus check --strict` and `ursus fmt --check` pass, and `ursus sync` is fine after the commit.
- **No-network rule:** a search of `src/` and `index.html` found no network calls or secure-context APIs, only a comment mentioning `crypto.randomUUID`.

**Nodes I changed** (also listed under `Open decisions:` in the commit, so you can overrule them)
- **SAVE-02:** a stored trip with a different name, first day or number of days counts as another trip, so open forms close.
- **SAVE-04:**
  - A saved value counts as unreadable if it doesn't have the expected document structure; the other data rules aren't checked on loading.
  - A newer unreadable copy replaces an older one.
  - "Could not save" stays on screen until a save succeeds.
- **POL-PHONE:** added its own phone-size tests, because its existing check points to `PHONE-01`, which isn't built yet.

**Spec not followed**
- **`PHONE-01` check:** POL-PHONE's original verification can't run yet, for the reason above.
- **"Import trip" field:** left out, since TRIP-01 says it appears once FILE-02 is built.

The work log is in `/work/handoff/worklog.md`.
