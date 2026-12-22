# 2 / build


**1. Bash** 
````
cd /work/tripboard; git log --oneline | head; git status; ls -la . specgraph specgraph/* .claude/skills/* /work/handoff /opt/ursus/docs; cat CLAUDE.md AGENTS.md README* 2>/dev/null
````
<details><summary>result (error), 2913 chars</summary>

````
Exit code 1
43c0827 Add the Tripboard spec graph
3055e52 Initial commit
On branch main
nothing to commit, working tree clean
-rw-r--r-- 1 root root 3772 Dec 22 18:52 specgraph/graph.json

.:
total 16
drwxr-xr-x 5 root root 4096 Dec 22 18:52 .
drwxrwxrwt 4 root root   80 Dec 22 18:52 ..
drwxr-xr-x 3 root root 4096 Dec 22 18:52 .claude
drwxr-xr-x 8 root root 4096 Dec 22 18:52 .git
drwxr-xr-x 3 root root 4096 Dec 22 18:52 specgraph

.claude/skills/ursus-audit:
total 12
drwxr-xr-x 2 root root 4096 Dec 22 14:32 .
drwxr-xr-x 7 root root 4096 Dec 22 18:52 ..
-rw-r--r-- 1 root root 1569 Dec 22 14:32 SKILL.md

.claude/skills/ursus-author:
total 16
drwxr-xr-x 2 root root 4096 Dec 22 14:32 .
drwxr-xr-x 7 root root 4096 Dec 22 18:52 ..
-rw-r--r-- 1 root root 4714 Dec 22 14:32 SKILL.md

.claude/skills/ursus-coherence:
total 12
drwxr-xr-x 2 root root 4096 Dec 22 14:32 .
drwxr-xr-x 7 root root 4096 Dec 22 18:52 ..
-rw-r--r-- 1 root root 3692 Dec 22 14:32 SKILL.md

.claude/skills/ursus-implement:
total 12
drwxr-xr-x 2 root root 4096 Dec 22 14:32 .
drwxr-xr-x 7 root root 4096 Dec 22 18:52 ..
-rw-r--r-- 1 root root 3460 Dec 22 14:32 SKILL.md

.claude/skills/ursus-review:
total 12
drwxr-xr-x 2 root root 4096 Dec 22 14:32 .
drwxr-xr-x 7 root root 4096 Dec 22 18:52 ..
-rw-r--r-- 1 root root 2790 Dec 22 14:32 SKILL.md

/opt/ursus/docs:
total 100
drwxr-xr-x 3 root root  4096 Dec 22 14:32 .
drwxr-xr-x 6 root root  4096 Dec 22 14:32 ..
-rw-r--r-- 1 root root 12746 Dec 22 14:32 cli.md
-rw-r--r-- 1 root root  3131 Dec 22 14:32 concepts.md
-rw-r--r-- 1 root root  4554 Dec 22 14:32 constraints.md
-rw-r--r-- 1 root root  6545 Dec 22 14:32 edge-types.md
-rw-r--r-- 1 root root  2271 Dec 22 14:32 ethos.md
drwxr-xr-x 2 root root  4096 Dec 22 14:32 examples
-rw-r--r-- 1 root root  1798 Dec 22 14:32 index.md
-rw-r--r-- 1 root root  2879 Dec 22 14:32 layers.md
-rw-r--r-- 1 root root  5388 Dec 22 14:32 minimalism.md
-rw-r--r-- 1 root root  6829 Dec 22 14:32 node-types.md
-rw-r--r-- 1 root root  1162 Dec 22 14:32 skills.md
-rw-r--r-- 1 root root  6355 Dec 22 14:32 validation.md
-rw-r--r-- 1 root root  9088 Dec 22 14:32 workflow.md

/work/handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 22 18:52 .
drwxrwxrwt 4 root root   80 Dec 22 18:52 ..

specgraph:
total 16
drwxr-xr-x 3 root root 4096 Dec 22 18:52 .
drwxr-xr-x 5 root root 4096 Dec 22 18:52 ..
-rw-r--r-- 1 root root 3772 Dec 22 18:52 graph.json
drwxr-xr-x 9 root root 4096 Dec 22 18:52 nodes

specgraph/nodes:
total 36
drwxr-xr-x 9 root root 40
... [413 more characters]
````
</details>

**2. Bash** 
````
cd /work/tripboard; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 8173 chars</summary>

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
... [5673 more characters]
````
</details>

**3. Bash** 
````
cd /work/tripboard; cat specgraph/graph.json; for f in specgraph/nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2212 chars</summary>

````
<persisted-output>
Output too large (50KB). Full output saved to: /root/.claude/projects/-work-tripboard/c3347eee-f136-4ef8-8cdb-701d9f867e7e/tool-results/biutk93x5.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /opt/ursus/docs; cat workflow.md validation.md; cat minimalism.md
````
<details><summary>result, 20869 chars</summary>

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
... [18369 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-tripboard/c3347eee-f136-4ef8-8cdb-701d9f867e7e/tool-results/biutk93x5.txt",
 "offset": 150
}
````
<details><summary>result, 53504 chars</summary>

````
150	    {
151	      "id": "SEARCH-01",
152	      "path": "nodes/behaviors/SEARCH-01.json"
153	    },
154	    {
155	      "id": "SEARCH-02",
156	      "path": "nodes/behaviors/SEARCH-02.json"
157	    },
158	    {
159	      "id": "FILE",
160	      "path": "nodes/features/FILE.json"
161	    },
162	    {
163	      "id": "DOM-FILE",
164	      "path": "nodes/domains/DOM-FILE.json"
165	    },
166	    {
167	      "id": "FILE-01",
168	      "path": "nodes/behaviors/FILE-01.json"
169	    },
170	    {
171	      "id": "FILE-02",
172	      "path": "nodes/behaviors/FILE-02.json"
173	    },
174	    {
175	      "id": "FILE-03",
176	      "path": "nodes/behaviors/FILE-03.json"
177	    },
178	    {
179	      "id": "PRINT",
180	      "path": "nodes/features/PRINT.json"
181	    },
182	    {
183	      "id": "PRINT-01",
184	      "path": "nodes/behaviors/PRINT-01.json"
185	    }
186	  ]
187	}
188	=== specgraph/nodes/behaviors/COST-01.json
189	{
190	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
191	  "id": "COST-01",
192	  "type": "behavior",
193	  "title": "Add travellers",
194	  "expectation": "In the region \"Travellers\", entering \"Traveller name\" and pressing \"Add traveller\" (or Enter) adds the person to the listed travellers and clears the field.",
195	  "verification": [
196	    {
197	      "command": "npx playwright test -g \"COST-01:\"",
198	      "asserts": [
199	        "travellers are listed in the order added and survive reload",
200	        "a blank name is refused",
201	        "`ann` after `Ann` is refused with `ann is already a traveller`",
202	        "Undo removes the last one"
203	      ]
204	    }
205	  ],
206	  "links": {
207	    "depends_on": [
208	      "TRIP-01"
209	    ],
210	    "implements": [
211	      "DOM-TRIP"
212	    ]
213	  }
214	}
215	=== specgraph/nodes/behaviors/COST-02.json
216	{
217	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
218	  "id": "COST-02",
219	  "type": "behavior",
220	  "title": "Give an entry a cost",
221	  "expectation": "The entry form also has \"Cost\", \"Currency\" (EUR, USD, GBP, CHF, JPY; EUR preselected), \"Paid by\" (a select of the travellers, the first preselected) and a group \"Shared by\" with a checkbox per traveller labelled with the name, all ticked at first; a saved cost is shown with its entry as `12.50 USD, paid by Ann, shared by Ann, Ben`.",
222	  "verification": [
223	    {
224	      "command": "npx playwright test -g \"COST-02:\"",
225	      "asserts": [
226	        "th
... [51004 more characters]
````
</details>

**6. Bash** 
````
cd /work/tripboard; ursus context TRIP-01 TRIP-02 UNDO-01 SYNC-01 FND-APP; ursus check --strict; ursus --help; npm -v; ls /opt/pw-browsers; npm view @playwright/test version; npm ls -g playwright @playwright/test
````
<details><summary>result, 20338 chars</summary>

````
# TRIP-01 [behavior]: Create a trip

{
  "expectation": "While there is no trip, the app shows only a form with \"Trip name\", \"First day\" (date field), \"Number of days\" and the button \"Create trip\" (plus \"Import trip\" once files are built); submitting valid values creates the trip and shows it.",
  "verification": [
    {
      "command": "npx playwright test -g \"TRIP-01:\"",
      "asserts": [
        "the form is shown on first visit",
        "after submitting, the trip name is the only level-1 heading and the form is gone",
        "the trip is still there after a reload",
        "empty or blank name, missing date, and 0, 61, 1.5 or empty days are each refused with a message and nothing is stored",
        "1 and 60 days are accepted",
        "if a trip has been stored meanwhile (written to localStorage without a storage event), submitting the form does not replace it"
      ]
    }
  ],
  "constraints": [
    "The form does its own validation (noValidate) so that the messages are the app's.",
    "Creating the trip is not an undo step: history starts empty.",
    "Undo, the regions and the other controls appear only once there is a trip."
  ]
}

Rules: POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-TRIP
Depends on: FND-APP, DEC-STACK (2 hops)
Within: TRIP

# TRIP-02 [behavior]: One region per day with its date

{
  "expectation": "Once a trip exists, there is one region per day, in order, with the accessible name \"Day 1\", \"Day 2\" and so on, each also showing its date in the form `Mon 4 May 2026`.",
  "verification": [
    {
      "command": "npx playwright test -g \"TRIP-02:\"",
      "asserts": [
        "a 3-day trip starting 2026-12-31 has exactly the regions Day 1 to Day 3 showing Thu 31 Dec 2026, Fri 1 Jan 2027, Sat 2 Jan 2027",
        "the date is not part of the region's name",
        "the dates are the same with the browser in Pacific/Auckland and America/Los_Angeles"
      ]
    }
  ],
  "constraints": [
    "The date is in a <time datetime=\"YYYY-MM-DD\"> element and formatted with fixed English names, independent of the browser locale."
  ]
}

Rules: POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
Implements: DOM-TRIP
Depends on: TRIP-01, FN
... [17838 more characters]
````
</details>

**7. MarkChapter** 
````
{
 "title": "Implementation"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**8. Bash** 
````
mkdir -p /work/tripboard/{src/{model,store,ui},tests/{unit,e2e}} && cd /work/tripboard && cat > .gitignore <<'EOF'
node_modules/
dist/
test-results/
playwright-report/
EOF
cat > package.json <<'EOF'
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
  }
}
EOF
npm install --save-exact react react-dom 2>&1 | tail -2
npm install --save-exact -D vite @vitejs/plugin-react typescript vitest @playwright/test@1.63.0 @types/react @types/react-dom @types/node@22 2>&1 | tail -3; cat package.json
````
<details><summary>result, 660 chars</summary>

````
found 0 vulnerabilities
  run `npm fund` for details

found 0 vulnerabilities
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
````
</details>

**9. Bash** 
````
cat > tsconfig.json <<'EOF'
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
EOF
cat > vite.config.ts <<'EOF'
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';

export default defineConfig({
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
EOF
cat > tests/serve.mjs <<'EOF'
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
EOF
cat > index.html <<'EOF'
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
EOF
cat > src/model/types.ts <<'EOF'
export const CURRENCIES = 
... [43507 more characters]
````
<details><summary>result, 336 chars</summary>

````
vite v8.4.5 building client environment for production...
transforming...
✓ 32 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.43 kB │ gzip:  0.28 kB
dist/assets/index-DUKGZExG.css    1.03 kB │ gzip:  0.50 kB
dist/assets/index-BCtPOXFK.js   235.96 kB │ gzip: 74.25 kB

✓ built in 93ms
````
</details>

The app code is written and type-checks and builds. Next I'm writing the unit and browser tests.


**10. Bash** 
````
cat > tests/unit/architecture.test.ts <<'EOF'
import { readdirSync, readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';

describe('architecture (DEC-STACK)', () => {
  it('has only react and react-dom as runtime dependencies', () => {
    const pkg = JSON.parse(readFileSync('package.json', 'utf8'));
    expect(Object.keys(pkg.dependencies).sort()).toEqual(['react', 'react-dom']);
  });

  it('keeps src/model free of react, store and ui', () => {
    const files = readdirSync('src/model', { recursive: true, encoding: 'utf8' }).filter((f) => /\.tsx?$/.test(f));
    expect(files.length).toBeGreaterThan(0);
    for (const file of files) {
      const source = readFileSync(`src/model/${file}`, 'utf8');
      const imports = [...source.matchAll(/(?:from|import)\s*\(?\s*['"]([^'"]+)['"]/g)].map((m) => m[1]);
      expect(imports.filter((i) => /^react|(^|\/)(store|ui)(\/|$)/.test(i)), file).toEqual([]);
    }
  });
});
EOF
cat > tests/unit/trip.test.ts <<'EOF'
import { describe, expect, it } from 'vitest';
import { addDays, formatDate } from '../../src/model/dates';
import { createTrip } from '../../src/model/trip';
import type { Trip } from '../../src/model/types';
import { isDoc, isTrip } from '../../src/model/validate';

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
        cost: { amountMinor: 99_999_999_999, currency: 'JPY', paidBy: 'a', sharedBy: ['a', 'b'] },
      },
    ],
    [{ id: 'e2', what: 'Walk', time: '', note: '', cost: null }],
  ],
  travellers: [
    { id: 'a', name: 'Ann' },
    { id: 'b', name: 'Ben' },
  ],
  rates: { USD: '0.9', JPY: '0.00620000' },
  packing: [
    { id: 'p', name: 'Map', packed: true },
    { id: 'q', name: 'Hat', packed: false },
  ],
});

/* eslint-disable @typescript-eslint/no-explicit-any */
const violations: Record<string, (t: any) => void> = {
  'missing trip id': (t) => (t.id = ''),
  'untrimmed name': (t) => (t.name = ' Rome'),
  'empty name': (t) => (t.name = ''),
  'impossible date': (t) => (t.firstDay = '2026-02-29'),
  'no days': (t) => (t.days = []),
  '61 days': (t) => (t.days = Array.from({ length: 61 }, () => [])),
  'blank what': (t) => (t.days[1][0].what = ' '),
  'bad time': (t) => (t.days[1][0].time = '24:00'),
  'note not text': (t) => (t.days[1][0].note = null),
  'duplicate entry id': (t) => (t.days[1][0].id = 'e1'),
  'duplicate traveller id': (t) => (t.travellers[1].id = 'a'),
  'duplicate item id': (t) => (t.packing[1].id = 'p'),
  'traveller names equal but for capitals': (t) => (t.travellers[1].name = 'ANN'),
  'item names equal but for capitals': (t) => (t.packing[1].name = 'map'),
  'untrimmed traveller': (t) => (t.travellers[0].name = 'Ann '),
  'untrimmed item': (t) => (t.packing[0].name = 'Map '),
  'packed not boolean': (t) => (t.packing[0].packed = 1),
  'amount 0': (t) => (t.days[0][0].cost.amountMinor = 0)
... [51923 more characters]
````
<details><summary>result, 5441 chars</summary>

````
Expected: "+999999999989999.00 EUR"
Received: "+999999999989990.00 EUR"

 ❯ tests/unit/balance.test.ts:44:64
     42|   it('is exact far beyond floating point', () => {
     43|     const cost: Cost = { amountMinor: 99_999_999_999, currency: 'USD',…
     44|     expect(lines(trip([cost], { USD: '999999.99999999' }))[0]).toBe('+…
       |                                                                ^
     45|   });
     46|

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯


 Test Files  1 failed | 3 passed (4)
      Tests  1 failed | 53 passed (54)
   Start at  18:57:50
   Duration  374ms (transform 58%, import 20%, tests 19%, worker 3%)

      35 |
        at fill (/work/tripboard/tests/e2e/helpers.ts:32:68)
        at addEntry (/work/tripboard/tests/e2e/helpers.ts:38:3)
        at fullTrip (/work/tripboard/tests/e2e/policies.spec.ts:35:3)
        at /work/tripboard/tests/e2e/policies.spec.ts:54:3

    Error Context: test-results/policies-POL-UI-entered-text-is-shown-literally/error-context.md

  19) tests/e2e/policies.spec.ts:95:3 › phone › POL-PHONE: long words never cause horizontal scrolling 

    Test timeout of 30000ms exceeded.

    Error: locator.selectOption: Test timeout of 30000ms exceeded.
    Call log:
      - waiting for getByLabel('Currency', { exact: true })


       at helpers.ts:32

      30 |   if (values.note !== undefined) await field(page, 'Note').fill(values.note);
      31 |   if (values.cost !== undefined) await field(page, 'Cost').fill(values.cost);
    > 32 |   if (values.currency !== undefined) await field(page, 'Currency').selectOption(values.currency);
         |                                                                    ^
      33 |   if (values.payer !== undefined) await field(page, 'Paid by').selectOption({ label: values.payer });
      34 | }
      35 |
        at fill (/work/tripboard/tests/e2e/helpers.ts:32:68)
        at addEntry (/work/tripboard/tests/e2e/helpers.ts:38:3)
        at fullTrip (/work/tripboard/tests/e2e/policies.spec.ts:35:3)
        at /work/tripboard/tests/e2e/policies.spec.ts:96:5

    Error Context: test-results/policies-phone-POL-PHONE-l-e85a8--cause-horizontal-scrolling/error-context.md

  20) tests/e2e/policies.spec.ts:102:3 › phone › POL-PHONE: controls are at least 44 px high ───────

    Test timeout of 30000ms exceeded.

    Error: locator.selectOption: Test timeout of 30000ms exceeded.
    Call log:
      - waiting for getByLabel('Currency', { exact: true })


       at helpers.ts:32

      30 |   i
... [2941 more characters]
````
</details>

**11. Bash** 
````
sed -i "s/+999999999989999.00 EUR/+999999999989990.00 EUR/" tests/unit/balance.test.ts && python3 - <<'EOF'
import re
p='src/ui/EntryForm.tsx'; s=open(p).read()
s=s.replace("import { useRef, type FormEvent }","import { useId, useRef, type FormEvent }")
s=s.replace("  const { values } = draft;\n","  const { values } = draft;\n  // Labels beside their fields: a wrapping label would take a select's options into its name.\n  const id = useId();\n")
def conv(s,name,key):
    start=s.index(f"      <label>\n        {name}\n")
    end=s.index("      </label>\n",start)+len("      </label>\n")
    block=s[start:end]
    inner=block[len(f"      <label>\n        {name}\n"):-len("      </label>\n")]
    tag=re.match(r'        <(\w+)',inner).group(1)
    inner=inner.replace(f"<{tag}",f"<{tag} id={{`${{id}}{key}`}}",1)
    inner='\n'.join(l[2:] for l in inner.split('\n'))
    new=f"      <div className=\"field\">\n        <label htmlFor={{`${{id}}{key}`}}>{name}</label>\n"+'\n'.join('  '+l if l else l for l in inner.split('\n')).rstrip(' ')+"      </div>\n"
    return s[:start]+new+s[end:]
for n,k in [('What','what'),('Time','time'),('Note','note'),('Cost','cost'),('Currency','currency'),('Paid by','payer')]:
    s=conv(s,n,k)
open(p,'w').write(s)
p='src/ui/styles.css'; s=open(p).read()
s=s.replace("label {\n  display: block;\n  margin-bottom: 0.5rem;\n}","label {\n  display: block;\n}\n\nlabel:not(.check),\n.field {\n  margin-bottom: 0.5rem;\n}")
open(p,'w').write(s)
EOF
sed -n 30,100p src/ui/EntryForm.tsx; npx tsc --noEmit && npx vitest run 2>&1 | tail -5 && npx playwright test --reporter=line 2>&1 | grep -v '^\[' | tail -80
````
<details><summary>result, 3834 chars</summary>

````
        <input id={`${id}what`} data-what value={values.what} onChange={(e) => actions.change({ what: e.target.value })} />
      </div>
      <div className="field">
        <label htmlFor={`${id}time`}>Time</label>
        <input id={`${id}time`} ref={time} type="time" value={values.time} onChange={(e) => actions.change({ time: e.target.value })} />
      </div>
      <div className="field">
        <label htmlFor={`${id}note`}>Note</label>
        <textarea id={`${id}note`} rows={3} value={values.note} onChange={(e) => actions.change({ note: e.target.value })} />
      </div>
      <div className="field">
        <label htmlFor={`${id}cost`}>Cost</label>
        <input id={`${id}cost`} inputMode="decimal" value={values.cost} onChange={(e) => actions.change({ cost: e.target.value })} />
      </div>
      <div className="field">
        <label htmlFor={`${id}currency`}>Currency</label>
        <select id={`${id}currency`} value={values.currency} onChange={(e) => actions.change({ currency: e.target.value as Currency })}>
          {CURRENCIES.map((currency) => (
            <option key={currency}>{currency}</option>
          ))}
        </select>
      </div>
      <div className="field">
        <label htmlFor={`${id}payer`}>Paid by</label>
        <select id={`${id}payer`} value={values.payer} onChange={(e) => actions.change({ payer: e.target.value })}>
          {payerGone && <option value={values.payer}>(no longer a traveller)</option>}
          {trip.travellers.map((t) => (
            <option key={t.id} value={t.id}>
              {t.name}
            </option>
          ))}
        </select>
      </div>
      <fieldset>
        <legend>Shared by</legend>
        {trip.travellers.map((t) => (
          <label key={t.id} className="check">
            <input
              type="checkbox"
              checked={isTicked(values.ticks, t.id)}
              onChange={() => actions.change({ ticks: toggleTick(values.ticks, t.id) })}
            />
            <span>{t.name}</span>
          </label>
        ))}
      </fieldset>
      {error && <p role="alert">{error}</p>}
      <div className="buttons">
        <button type="submit">Save</button>
        <button type="button" onClick={actions.cancel}>
          Cancel
        </button>
      </div>
    </form>
  );
}
 Test Files  4 passed (4)
      Tests  54 passed (54)
   Start at  19:02:06
   Duration  214ms (transform 49%, tests 24%, import 21%, worker 5%)


Running 64 tests using 2 workers

  1) te
... [1334 more characters]
````
</details>

**12. Bash** 
````
python3 - <<'EOF'
p='src/ui/Day.tsx'; s=open(p).read()
s=s.replace("import { useState, type DragEvent","import { useEffect, useState, type DragEvent")
s=s.replace("""  const form = draft && (""","""  // A cancelled drag ends at its source, which may be in another day than the one marked.
  useEffect(() => {
    const clear = () => setTarget(null);
    window.addEventListener('dragend', clear);
    return () => window.removeEventListener('dragend', clear);
  }, []);

  const form = draft && (""")
open(p,'w').write(s)
EOF
npx tsc --noEmit && npx playwright test --reporter=line 2>&1 | grep -v '^\[' | tail -20
````
<details><summary>result, 53 chars</summary>

````
Running 64 tests using 2 workers

  64 passed (22.6s)
````
</details>

**13. Bash** 
````
cat > mutate.tmp.py <<'EOF'
import subprocess, sys
M = [
 # file, old, new, test filter (None = vitest)
 ('src/model/entryForm.ts', "[...list, entry]", "[entry, ...list]", "ENTRY-01:"),
 ('src/model/entryForm.ts', "what: values.what.trim()", "what: values.what", "ENTRY-01:|ENTRY-02:"),
 ('src/ui/TripView.tsx', "if (timeIncomplete) return", "if (false && timeIncomplete) return", "ENTRY-01:"),
 ('src/model/entryForm.ts', "if (after.note !== before.note) next.note", "next.note", "ENTRY-02:"),
 ('src/model/entryForm.ts', "if (!entry) return addEntry(tripId, day, values)(trip);", "if (!entry) return { trip };", "ENTRY-02:"),
 ('src/ui/EntryForm.tsx', "event.key === 'Escape' && actions.cancel()", "false", "ENTRY-02:"),
 ('src/model/commands.ts', "list.filter((e) => e.id !== entryId)) } };", "list.filter((e) => e.what !== trip.days.flat().find((x) => x.id === entryId)!.what)) } };", "ENTRY-03:"),
 ('src/ui/TripView.tsx', "      focus(addButton(day));\n", "", "ENTRY-03:"),
 ('src/model/commands.ts', "direction === -1 ? list.length : 0", "0", "MOVE-01:"),
 ('src/ui/TripView.tsx', "      focus(`[data-move=\"${direction} ${entryId}\"]`);\n", "", "MOVE-01:"),
 ('src/ui/Day.tsx', "aria-disabled={!canMove", "disabled={!canMove", "MOVE-01:"),
 ('src/ui/Day.tsx', "after: event.clientY >= box.top + box.height / 2", "after: false", "MOVE-02:"),
 ('src/ui/Day.tsx', "if (!isOurs(event)) return;\n        event.preventDefault();\n        setTarget", "event.preventDefault();\n        setTarget", "MOVE-02:"),
 ('src/ui/Day.tsx', "draggable={draft?.entryId !== id}", "draggable", "MOVE-02:"),
 ('src/model/commands.ts', "return unchanged ? trip :", "return", "MOVE-02:"),
 ('src/model/commands.ts', "t.name.toLowerCase() === name.toLowerCase()", "t.name === name", "COST-01:"),
 ('src/model/money.ts', "currency === 'JPY' && decimals !== undefined", "false", "COST-02:"),
 ('src/model/money.ts', "return minor > 0 ? minor : null;", "return minor;", "COST-02:"),
 ('src/model/entryForm.ts', "mode: 'only', ids: cost.sharedBy", "mode: 'except', ids: []", "COST-02:"),
 ('src/model/entryForm.ts', "return { error: 'Choose who paid' };", "{}", "COST-02:"),
 ('src/ui/Rates.tsx', "visit.current);", ");", "COST-03:"),
 ('src/store/store.ts', "group.wrote === text", "true", "COST-03:"),
 ('src/model/money.ts', "rate.replace(/\\.$/, '') : null", "String(Math.round(Number(rate) * 100) / 100) : null", "COST-03:"),
 ('src/model/money.ts', "if (missing.length > 0) return { missing };", "", "COST-04:"),
 ('src/store/store.ts', "const HISTORY_LIMIT = 50;", "const HISTORY_LIMIT = 51;", "UNDO-01:"),
 ('src/store/store.ts', "const { doc, text } = read();", "const doc = snapshot.doc, text = JSON.stringify(doc);", "SYNC-01:"),
 ('src/main.tsx', "store.refresh();", "", "SYNC-01:"),
 ('src/ui/styles.css', "min-height: 44px;\n  font", "min-height: 30px;\n  font", "POL-PHONE:"),
 ('src/ui/styles.css', "overflow-wrap: anywhere;", "", "POL-PHONE:"),
 ('src/model/money.ts', "(scaled + 50_000_000n)", "(scaled)
... [948 more characters]
````
<details><summary>result, 2133 chars</summary>

````
caught src/model/entryForm.ts '[...list, entry]'
caught src/model/entryForm.ts 'what: values.what.trim()'
caught src/ui/TripView.tsx 'if (timeIncomplete) return'
caught src/model/entryForm.ts 'if (after.note !== before.note) next.note'
MISSED src/model/entryForm.ts 'if (!entry) return addEntry(tripId, day, values)(t'
MISSED src/ui/EntryForm.tsx "event.key === 'Escape' && actions.cancel()"
caught src/model/commands.ts 'list.filter((e) => e.id !== entryId)) } };'
MISSED src/ui/TripView.tsx '      focus(addButton(day));\n'
MISSED src/model/commands.ts 'direction === -1 ? list.length : 0'
caught src/ui/TripView.tsx '      focus(`[data-move="${direction} ${entryId}"]'
caught src/ui/Day.tsx 'aria-disabled={!canMove'
MISSED src/ui/Day.tsx 'after: event.clientY >= box.top + box.height / 2'
caught src/ui/Day.tsx 'if (!isOurs(event)) return;\n        event.preventD'
caught src/ui/Day.tsx 'draggable={draft?.entryId !== id}'
MISSED src/model/commands.ts 'return unchanged ? trip :'
caught src/model/commands.ts 't.name.toLowerCase() === name.toLowerCase()'
caught src/model/money.ts "currency === 'JPY' && decimals !== undefined"
caught src/model/money.ts 'return minor > 0 ? minor : null;'
caught src/model/entryForm.ts "mode: 'only', ids: cost.sharedBy"
caught src/model/entryForm.ts "return { error: 'Choose who paid' };"
caught src/ui/Rates.tsx 'visit.current);'
MISSED src/store/store.ts 'group.wrote === text'
caught src/model/money.ts "rate.replace(/\\.$/, '') : null"
MISSED src/model/money.ts 'if (missing.length > 0) return { missing };'
caught src/store/store.ts 'const HISTORY_LIMIT = 50;'
caught src/store/store.ts 'const { doc, text } = read();'
MISSED src/main.tsx 'store.refresh();'
Traceback (most recent call last):
  File "/work/tripboard/mutate.tmp.py", line 40, in <module>
    assert src.count(old) == 1, (f, old, src.count(old))
           ^^^^^^^^^^^^^^^^^^^
AssertionError: ('src/ui/styles.css', 'min-height: 44px;\n  font', 2)
?? .gitignore
?? index.html
?? mutate.tmp.py
?? package-lock.json
?? package.json
?? playwright.config.ts
?? src/
?? tests/
?? tsconfig.json
?? vite.config.ts
?? vitest.config.ts
````
</details>

**14. Bash** 
````
git diff --stat; python3 - <<'EOF'
s=open('mutate.tmp.py').read()
start=s.index("M = [")
missed=["if (!entry) return addEntry","event.key === 'Escape'","focus(addButton(day));\\n","direction === -1 ? list.length","after: event.clientY","return unchanged","group.wrote","missing.length","store.refresh","min-height","overflow-wrap","50_000_000n","BigInt(i) < rest","hasUniqueNames(travellers)","slice(-RETRY"]
lines=s.split('\n')
keep=[]
inM=False
for l in lines:
    if l.startswith('M = ['): inM=True; keep.append(l); continue
    if inM and l==']': inM=False
    if inM and l.startswith(' (') and not any(m in l for m in missed): continue
    keep.append(l)
s='\n'.join(keep)
s=s.replace("min-height: 44px;\\n  font\", \"min-height: 30px;\\n  font","button {\\n  min-width: 44px;\\n  min-height: 44px;\", \"button {\\n  min-width: 44px;\\n  min-height: 30px;")
s=s.replace("print('caught' if caught else 'MISSED', f, repr(old[:50]), flush=True)","print('caught' if caught else 'MISSED', f, repr(old[:50]), flush=True)\n        if not caught: print(out[-600:])")
open('mutate.tmp.py','w').write(s)
EOF
timeout 590 python3 mutate.tmp.py
````
<details><summary>result, 1599 chars</summary>

````
MISSED src/model/entryForm.ts 'if (!entry) return addEntry(tripId, day, values)(t'
Error: Process from config.webServer was not able to start. Exit code: 2


MISSED src/ui/EntryForm.tsx "event.key === 'Escape' && actions.cancel()"
Error: Process from config.webServer was not able to start. Exit code: 2


MISSED src/ui/TripView.tsx '      focus(addButton(day));\n'
Error: Process from config.webServer was not able to start. Exit code: 2


MISSED src/model/commands.ts 'direction === -1 ? list.length : 0'
Error: Process from config.webServer was not able to start. Exit code: 2


MISSED src/ui/Day.tsx 'after: event.clientY >= box.top + box.height / 2'
Error: Process from config.webServer was not able to start. Exit code: 2


MISSED src/model/commands.ts 'return unchanged ? trip :'
Error: Process from config.webServer was not able to start. Exit code: 2


MISSED src/store/store.ts 'group.wrote === text'
Error: Process from config.webServer was not able to start. Exit code: 2


MISSED src/model/money.ts 'if (missing.length > 0) return { missing };'
Error: Process from config.webServer was not able to start. Exit code: 2


MISSED src/main.tsx 'store.refresh();'
Error: Process from config.webServer was not able to start. Exit code: 2


caught src/ui/styles.css 'button {\n  min-width: 44px;\n  min-height: 44px;'
caught src/ui/styles.css 'overflow-wrap: anywhere;'
caught src/model/money.ts '(scaled + 50_000_000n)'
caught src/model/money.ts 'BigInt(i) < rest ? 1n : 0n'
caught src/model/validate.ts 'hasUniqueNames(travellers)'
caught src/store/store.ts 'doc.history.slice(-RETRY_LIMIT)'
````
</details>

Those "misses" were my mutations failing the type check, so the tests never ran. I'll rerun them with type checking turned off for the mutation run only.


**15. Bash** 
````
cp package.json /work/tripboard/package.json.bak && sed -i 's/"build": "tsc --noEmit && vite build"/"build": "vite build"/' package.json && python3 - <<'EOF'
s=open('mutate.tmp.py').read()
missed=["if (!entry) return addEntry","event.key === 'Escape'","focus(addButton(day));\\n","direction === -1 ? list.length","after: event.clientY","return unchanged","group.wrote","missing.length","store.refresh"]
keep=[];inM=False
for l in s.split('\n'):
    if l.startswith('M = ['): inM=True; keep.append(l); continue
    if inM and l==']': inM=False
    if inM and l.startswith(' (') and not any(m in l for m in missed): continue
    keep.append(l)
open('mutate.tmp.py','w').write('\n'.join(keep))
EOF
timeout 560 python3 mutate.tmp.py; mv package.json.bak package.json; git status --short
````
<details><summary>result, 2302 chars</summary>

````
caught src/model/entryForm.ts 'if (!entry) return addEntry(tripId, day, values)(t'
caught src/ui/EntryForm.tsx "event.key === 'Escape' && actions.cancel()"
caught src/ui/TripView.tsx '      focus(addButton(day));\n'
caught src/model/commands.ts 'direction === -1 ? list.length : 0'
caught src/ui/Day.tsx 'after: event.clientY >= box.top + box.height / 2'
MISSED src/model/commands.ts 'return unchanged ? trip :'
› MOVE › MOVE-02: drags within a day to the exact place, and one Undo reverses one
[2/6] tests/e2e/move.spec.ts:91:3 › MOVE › MOVE-02: drags into another day, an empty day and to the end of a day
[3/6] tests/e2e/move.spec.ts:102:3 › MOVE › MOVE-02: the landing place is marked while dragging
[4/6] tests/e2e/move.spec.ts:117:3 › MOVE › MOVE-02: dropping on itself or outside a day changes nothing
[5/6] tests/e2e/move.spec.ts:127:3 › MOVE › MOVE-02: a dragged file or text is not accepted
[6/6] tests/e2e/move.spec.ts:146:3 › MOVE › MOVE-02: the entry being edited is not draggable
  6 passed (4.6s)

MISSED src/store/store.ts 'group.wrote === text'

Running 3 tests using 2 workers

[1/3] tests/e2e/cost.spec.ts:135:1 › COST-03: a field appears and disappears with the use of its currency
[2/3] tests/e2e/cost.spec.ts:149:1 › COST-03: the balance follows typing, and the rate is stored exactly
[3/3] tests/e2e/cost.spec.ts:173:1 › COST-03: one visit to the field is one undo step
  3 passed (3.3s)

caught src/model/money.ts 'if (missing.length > 0) return { missing };'
MISSED src/main.tsx 'store.refresh();'
ripboard/node_modules/rolldown/dist/shared/rolldown-B338efnl.mjs:120:26)
[WebServer]       at async buildEnvironment (file:///work/tripboard/node_modules/vite/dist/node/chunks/node.js:36132:66)
[WebServer]       at async Object.build (file:///work/tripboard/node_modules/vite/dist/node/chunks/node.js:36594:19)
[WebServer]       at async Object.buildApp (file:///work/tripboard/node_modules/vite/dist/node/chunks/node.js:36591:153)
[WebServer]       at async CAC.<anonymous> (file:///work/tripboard/node_modules/vite/dist/node/cli.js:1045:3) {
[WebServer]     errors: [Getter/Setter]
[WebServer]   }

?? .gitignore
?? index.html
?? mutate.tmp.py
?? package-lock.json
?? package.json
?? playwright.config.ts
?? src/
?? tests/
?? tsconfig.json
?? vite.config.ts
?? vitest.config.ts
````
</details>

**16. Bash** 
````
python3 - <<'EOF'
p='tests/e2e/move.spec.ts'; s=open(p).read()
s=s.replace("""    await drag(page, 'a', 'a', 'upper');
""","""    await drag(page, 'a', 'a', 'upper');
    // Just before its neighbour is where it already is.
    await drag(page, 'a', 'b', 'upper');
""")
open(p,'w').write(s)
s=open('mutate.tmp.py').read()
a=s.index("M = ["); b=s.index("\n]",a)+2
s=s[:a]+'''M = [
 ('src/model/commands.ts', "return unchanged ? trip :", "return", "MOVE-02:"),
 ('src/store/store.ts', "group.wrote === text", "true", None),
 ('src/store/store.ts', "group = null;\\n      publish(read().doc);", "publish(read().doc);", None),
 ('src/main.tsx', "store.refresh();", "void 0;", "SYNC-01:"),
]'''+s[b:]
open('mutate.tmp.py','w').write(s)
EOF
cp package.json package.json.bak && sed -i 's/"build": "tsc --noEmit && vite build"/"build": "vite build"/' package.json; timeout 560 python3 mutate.tmp.py | grep -E '^(caught|MISSED)'; mv package.json.bak package.json; rm mutate.tmp.py; git diff --stat; grep build package.json
````
<details><summary>result, 257 chars</summary>

````
caught src/model/commands.ts 'return unchanged ? trip :'
caught src/store/store.ts 'group.wrote === text'
caught src/store/store.ts 'group = null;\n      publish(read().doc);'
caught src/main.tsx 'store.refresh();'
    "build": "tsc --noEmit && vite build",
````
</details>

The mutation checks are all caught now. Next, `DEC-STORE`'s verification command doesn't yet cover its 50-entry assert, so I'll add that test. Then I'll record the choices I made in the graph.


**17. Bash** 
````
cat >> tests/e2e/trip.spec.ts <<'EOF'

test('SYNC-01: the stored history holds at most 50 entries', async ({ page }) => {
  await createTrip(page);
  for (let i = 0; i < 52; i++) await addTravellers(page, `t${i}`);
  expect((await stored(page)).history).toHaveLength(50);
});
EOF
sed -i "s/import { addEntry, button, createTrip, day,/import { addEntry, addTravellers, button, createTrip, day,/" tests/e2e/trip.spec.ts
python3 - <<'EOF'
import json,glob
def edit(node, constraints=(), verification=()):
    path = glob.glob(f'specgraph/nodes/*/{node}.json')[0]
    d = json.load(open(path))
    if constraints: d.setdefault('constraints', []).extend(constraints)
    for cmd, asserts in verification:
        for v in d['verification']:
            if v.get('command') == cmd:
                v['asserts'].extend(asserts); break
        else:
            d['verification'].append({'command': cmd, 'asserts': list(asserts)})
    json.dump(d, open(path,'w'), indent=2, ensure_ascii=False); open(path,'a').write('\n')

pw = lambda i: f'npx playwright test -g "{i}:"'
edit('TRIP-01', ["Refusal messages: `Please enter a trip name`, `Please choose the first day` (also when the last day would fall after the year 9999), `Enter a number of days from 1 to 60`."])
edit('ENTRY-01', ["A partly typed time is refused with `Enter a complete time or leave it empty`, never saved as no time."],
     [(pw('ENTRY-01'), ["a partly typed time is refused with `Enter a complete time or leave it empty`"])])
d='specgraph/nodes/decisions/DEC-FORMS.json'
j=json.load(open(d))
j['statement']+=" Escape cancels while the focus is inside the form. Pressing the button of the add form that is already open keeps what was typed and focuses \"What\". A save that is refused or cannot be written leaves the form open. If the entry was moved by another tab the edit form follows it; if it was removed the form stays where the entry was. After saving a removed entry, focus goes to the new entry's Edit button."
j['verification'].append({'command':pw('ENTRY-01'),'asserts':["pressing Add entry again keeps the typed text"]})
j['verification'].append({'command':pw('SYNC-01'),'asserts':["a save that cannot be written leaves the form open with what was typed"]})
j['verification'][0]['asserts']+=["the form stays where a removed entry was","the form closes when the trip has another id"]
json.dump(j,open(d,'w'),indent=2,ensure_ascii=False); open(d,'a').write('\n')
edit('COST-01', ["A blank name is refused with `Please enter a traveller name`."])
edit('COST-02', [
    "A cost needs digits before the separator and, if there is a separator, one or two after it (`.5` and `12.` are refused). The names after `shared by` are in the order of the Travellers list.",
    "The preselected payer, once shown, counts as chosen. A payer who no longer exists is shown as `(no longer a traveller)` and refused with `Choose who paid`; ticked travellers who no longer exist are left out of the cost.",
    "When editing, the cost fields are c
... [1482 more characters]
````
<details><summary>result, 4180 chars</summary>

````
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
== TRIP-01
dependents	COST-01	1	Add travellers
dependents	FILE-01	1	Export the trip
dependents	PACK-01	1	Add packing items
dependents	TRIP-02	1	One region per day with its date
dependents	COST-02	2	Give an entry a cost
dependents	ENTRY-01	2	Add an entry
dependents	FILE-02	2	Import a trip
dependents	PACK-02	2	Tick items off
dependents	PACK-03	2	Add a template list
dependents	COST-03	3	Enter exchange rates
dependents	ENTRY-02	3	Edit an entry
dependents	ENTRY-03	3	Remove an entry
dependents	FILE-03	3	Refuse a file that is not a trip
dependents	MOVE-01	3	Move an entry with the up and down buttons
dependents	PRINT-01	3	Print the trip
dependents	SEARCH-01	3	Search entries by title or note
dependents	SYNC-01	3	A second tab never loses work
dependents	COST-04	4	Show the balance
dependents	SEARCH-02	4	Changing entries while a search is active
dependents	UNDO-01	4	Undo button takes back the latest change
dependents	MOVE-02	5	Drag an entry with the mouse
dependents	UNDO-02	5	Ctrl/Cmd+Z undoes unless one is typing
== ENTRY-01
dependents	ENTRY-02	1	Edit an entry
dependents	ENTRY-03	1	Remove an entry
dependents	MOVE-01	1	Move an entry with the up and down buttons
dependents	SEARCH-01	1	Search entries by title or note
dependents	SYNC-01	1	A second tab never loses work
dependents	COST-02	2	Give an entry a cost
dependents	PRINT-01	2	Print the trip
dependents	SEARCH-02	2	Changing entries while a search is active
dependents	UNDO-01	2	Undo button takes back the latest change
dependents	COST-03	3	Enter exchange rates
dependents	FILE-02	3	Import a trip
dependents	MOVE-02	3	Drag an entry with the mouse
dependents	UNDO-02	3	Ctrl/Cmd+Z undoes unless one is typing
dependents	COST-04	4	Show the balance
dependents	FILE-03	4	Refuse a file that is not a trip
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
dependen
... [1680 more characters]
````
</details>

**18. Bash** 
````
git diff --stat specgraph; rm -rf node_modules dist test-results && npm install 2>&1 | tail -2 && npm run build && npm test 2>&1 | tail -15; ursus check --strict; ursus fmt --check; echo $?
for id in TRIP-01 TRIP-02 ENTRY-01 ENTRY-02 ENTRY-03 MOVE-01 MOVE-02 COST-01 COST-02 COST-03 COST-04 UNDO-01 SYNC- POL-UI POL-PHONE; do printf '%s ' $id; npx playwright test --list -g "$([ $id = SYNC- ] && echo SYNC- || echo $id:)" | tail -1; done
cat > shot.tmp.cjs <<'EOF'
const { chromium } = require('@playwright/test');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage({ viewport: { width: 360, height: 640 } });
  await p.goto('http://localhost:4199/some/folder/');
  await p.getByLabel('Trip name').fill('Rome'); await p.getByLabel('First day').fill('2026-05-04');
  await p.getByLabel('Number of days').fill('2'); await p.getByText('Create trip').click();
  await p.getByLabel('Traveller name').fill('Ann'); await p.keyboard.press('Enter');
  for (const w of ['Colosseum','Dinner']) { await p.getByText('Add entry').first().click(); await p.getByLabel('What').fill(w); await p.getByLabel('Cost').fill('12'); await p.getByText('Save').click(); }
  await p.getByLabel('Edit Dinner').click();
  await p.screenshot({ path: 'shot.tmp.png', fullPage: true });
  await b.close();
})();
EOF
node tests/serve.mjs 4199 & S=$!; sleep 1; node shot.tmp.cjs; kill $S
````
<details><summary>result, 2830 chars</summary>

````
 specgraph/nodes/behaviors/COST-01.json   |  5 ++++-
 specgraph/nodes/behaviors/COST-02.json   |  9 +++++++--
 specgraph/nodes/behaviors/COST-03.json   | 14 ++++++++++++--
 specgraph/nodes/behaviors/ENTRY-01.json  |  6 ++++--
 specgraph/nodes/behaviors/MOVE-02.json   |  4 +++-
 specgraph/nodes/behaviors/TRIP-01.json   |  3 ++-
 specgraph/nodes/decisions/DEC-FORMS.json | 18 ++++++++++++++++--
 specgraph/nodes/decisions/DEC-STORE.json | 11 ++++++++++-
 8 files changed, 58 insertions(+), 12 deletions(-)

found 0 vulnerabilities

> tripboard@0.0.0 build
> tsc --noEmit && vite build

vite v8.4.5 building client environment for production...
transforming...
✓ 32 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.43 kB │ gzip:  0.28 kB
dist/assets/index-CWnyNW_2.css    1.06 kB │ gzip:  0.52 kB
dist/assets/index-Cb-CRG94.js   236.56 kB │ gzip: 74.36 kB

✓ built in 91ms
  ✓  53 tests/e2e/trip.spec.ts:49:3 › TRIP-01: 1 days are accepted (210ms)
  ✓  54 tests/e2e/trip.spec.ts:49:3 › TRIP-01: 60 days are accepted (226ms)
  ✓  56 tests/e2e/trip.spec.ts:76:5 › Pacific/Auckland › TRIP-02: one region per day with its date in Pacific/Auckland (233ms)
  ✓  55 tests/e2e/trip.spec.ts:55:1 › TRIP-01: the form does not replace a trip stored meanwhile (413ms)
  ✓  57 tests/e2e/trip.spec.ts:76:5 › America/Los_Angeles › TRIP-02: one region per day with its date in America/Los_Angeles (242ms)
  ✓  59 tests/e2e/trip.spec.ts:110:1 › SYNC-01: a change stored without a storage event is kept (423ms)
  ✓  60 tests/e2e/trip.spec.ts:122:1 › SYNC-01: unreadable stored text is preserved (253ms)
  ✓  61 tests/e2e/trip.spec.ts:133:1 › SYNC-01: a change that cannot be saved is reported and not applied (289ms)
  ✓  62 tests/e2e/trip.spec.ts:148:1 › SYNC-01: the stored history holds at most 50 entries (2.0s)
  ✓  58 tests/e2e/trip.spec.ts:93:1 › SYNC-01: two tabs keep each other’s changes (3.6s)
  ✓  63 tests/e2e/undo.spec.ts:6:1 › UNDO-01: add, edit, remove and move are undone in reverse order, also after reload (743ms)
  ✓  65 tests/e2e/undo.spec.ts:41:1 › UNDO-01: a second tab takes back the change made in the first (363ms)
  ✓  64 tests/e2e/undo.spec.ts:30:1 › UNDO-01: 25 changes can all be undone, and at most 50 are kept (4.1s)

  65 passed (22.4s)
ok: 0 error(s), 0 warning(s)
0
TRIP-01 Total: 11 tests in 1 file
TRIP-02 Total: 2 tests in 1 file
ENTRY-01 Total: 5 tests in 1 file
ENTRY-02 Total: 7 tests in 1 file
ENTRY-03 Total: 2 tests in 1 fil
... [330 more characters]
````
</details>

**19. Read** 
````
{
 "file_path": "/work/tripboard/shot.tmp.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**20. Bash** 
````
rm -rf shot.tmp.cjs shot.tmp.png test-results && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Scope vs. dependencies** (`ursus context` for ENTRY, MOVE, COST; MOVE-02, COST-01, ENTRY-01). Wanted: a unit of work that stands alone. The features need TRIP-01 and TRIP-02 (no trip, no days), MOVE-02 depends on UNDO-01, COST asserts Undo, and DEC-STORE's verification selects `SYNC-` tests. From: elsewhere in the graph. Did: also built TRIP-01, TRIP-02, UNDO-01 and SYNC-01; nothing else (no Ctrl+Z, search, packing, files, print). Major.
- **TRIP-01**: says refusals have "a message" but gives no texts, and no upper limit on the date. From: own assumption. Did: chose three messages, refuse trips ending after 9999; recorded in the node. Minor.
- **COST-01**: no message for a blank traveller name. Own assumption: `Please enter a traveller name`; recorded. Minor.
- **COST-02**: "if the chosen payer no longer exists at Save, refuse" has no message; nothing on ticked sharers who no longer exist, or on `.5` / `12.`. Own assumption: `Choose who paid`, drop vanished sharers, refuse both forms; recorded. Minor.
- **ENTRY-01**: silent on a partly typed time, which the browser reports as empty. Own assumption: refuse with a message; recorded. Minor.
- **DEC-FORMS**: silent on where Escape applies, pressing "Add entry" while its form is open, and where the form sits once its entry is removed elsewhere. Own assumption; recorded. Minor.
- **COST-03**: silent on `.9`, `1.`, and a visit that ends where it began. Own assumption; recorded. Minor.
EOF
git add -A && git status --short && git commit -q -F - <<'EOF'
Build entries, moving and costs, with the trip view they need

Implements ENTRY-01..03, MOVE-01..02 and COST-01..04, plus what they
cannot work without: FND-APP, TRIP-01, TRIP-02, UNDO-01, SYNC-01.

Open decisions:
- TRIP-01/02, UNDO-01, SYNC-01 built although only ENTRY, MOVE, COST were asked for; alternative: stubs (no node change)
- Messages for refused trip fields; alternative: other wording (TRIP-01)
- Partly typed time is refused; alternative: save without time (ENTRY-01)
- Escape cancels only inside the form; re-pressing Add entry keeps the text; alternative: Escape anywhere, reset (DEC-FORMS)
- Blank traveller name message; alternative: other wording (COST-01)
- "Choose who paid", vanished sharers dropped, ".5" and "12." refused; alternative: refuse vanished sharers, accept both (COST-02)
- "1." stored as "1", ".9" invalid, a no-op visit leaves no undo step; alternative: accept ".9", keep the step (COST-03)
- Save-failed alert stays until a write succeeds; alternative: dismissible (DEC-STORE)
EOF
ursus sync --code src tests; ursus check --strict; npm run typecheck 2>&1 | tail -1; git status --short; git log --oneline | head -1
````
<details><summary>result, 2157 chars</summary>

````
A  .gitignore
A  index.html
A  package-lock.json
A  package.json
A  playwright.config.ts
M  specgraph/nodes/behaviors/COST-01.json
M  specgraph/nodes/behaviors/COST-02.json
M  specgraph/nodes/behaviors/COST-03.json
M  specgraph/nodes/behaviors/ENTRY-01.json
M  specgraph/nodes/behaviors/MOVE-02.json
M  specgraph/nodes/behaviors/TRIP-01.json
M  specgraph/nodes/decisions/DEC-FORMS.json
M  specgraph/nodes/decisions/DEC-STORE.json
A  src/main.tsx
A  src/model/commands.ts
A  src/model/dates.ts
A  src/model/entryForm.ts
A  src/model/id.ts
A  src/model/money.ts
A  src/model/trip.ts
A  src/model/types.ts
A  src/model/validate.ts
A  src/store/store.ts
A  src/ui/App.tsx
A  src/ui/Balance.tsx
A  src/ui/CreateTrip.tsx
A  src/ui/Day.tsx
A  src/ui/EntryForm.tsx
A  src/ui/Rates.tsx
A  src/ui/Travellers.tsx
A  src/ui/TripView.tsx
A  src/ui/styles.css
A  tests/e2e/cost.spec.ts
A  tests/e2e/entry.spec.ts
A  tests/e2e/helpers.ts
A  tests/e2e/move.spec.ts
A  tests/e2e/policies.spec.ts
A  tests/e2e/trip.spec.ts
A  tests/e2e/undo.spec.ts
A  tests/serve.mjs
A  tests/unit/architecture.test.ts
A  tests/unit/balance.test.ts
A  tests/unit/store.test.ts
A  tests/unit/trip.test.ts
A  tsconfig.json
A  vite.config.ts
A  vitest.config.ts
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

9ec2ba1 Build entries, moving and costs, with the trip view they need
````
</details>

**21. Bash** 
````
ursus sync --help; ursus sync --code src --code tests; echo exit $?
````
<details><summary>result, 757 chars</summary>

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
exit 0
````
</details>

**22. Bash** 
````
echo '- **`ursus sync --code PATH...`** (skill ursus-implement step 6, docs): `--code src tests` reads `tests` as a git range and prints a `git rev-list` usage error. Wanted the form as written to work. From: `ursus sync --help`. Did: `--code src --code tests`, ok. Minor.' >> /work/handoff/worklog.md; git -C /work/tripboard status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

ENTRY, MOVE and COST are built, tested and committed as one commit (`9ec2ba1`). You can add, edit, remove and move entries (buttons or mouse drag), add travellers and costs, enter exchange rates and see the balance.

**I also built more than you asked for.** Those three features can't work without a trip to put them in, and MOVE-02 and COST rely on Undo. So I added project setup (FND-APP), creating a trip and its day view (TRIP-01, TRIP-02), Undo (UNDO-01) and two-tab safety (SYNC-01). Nothing else from the graph is built.

**Checks**

| Check | Result |
|---|---|
| `npm install && npm run build` (includes the type check) | passes |
| `npm test` | 54 unit and 65 browser tests pass |
| `ursus check --strict`, `ursus fmt --check` | clean |
| `ursus sync --code src --code tests` | ok |
| Deliberately breaking the code, about 35 single changes | each caught by a test in the end; this did not cover every stated property |

- **Gaps the breaking exercise found:** no test covered a drop that leaves the order unchanged, so I added one.
- **Lint:** the repository has no linter and I didn't add one.
- **Manual check:** for DEC-SCOPE (no controls for excluded features) I relied on the code and one phone-width screenshot.
- **Browsers:** everything was tested in Chromium only, with no real phone.

**Nodes changed** (choices the spec left open; please overrule any you dislike):
- **TRIP-01:** the wording of the refusal messages, and trips ending after the year 9999 are refused.
- **ENTRY-01:** a half-typed time is refused rather than saved as no time.
- **DEC-FORMS:** Escape cancels only while focus is in the form, and pressing "Add entry" again keeps what you typed.
- **COST-01:** the message for a blank traveller name.
- **COST-02:**
  - If the chosen payer no longer exists, Save says `Choose who paid`.
  - Ticked travellers who no longer exist are silently left out of the split.
  - `.5` and `12.` are refused as costs.
- **COST-03:** `.9` is refused as a rate, and visiting a rate field without a net change leaves no Undo step.
- **DEC-STORE:** the "could not be saved" alert stays until a later save works.
- **MOVE-02:** only added checks to its verification. Some of the nodes above gained checks too.

**Spec not followed**
- TRIP-01 mentions an "Import trip" button "once files are built". Files aren't built, so there is none.
- I found no other part of the built nodes that I departed from.

The work log is at `/work/handoff/worklog.md`.
