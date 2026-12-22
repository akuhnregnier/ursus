# ui-small / sk-audit


**1. Read** 
````
{
 "file_path": "/work/reading-queue/.claude/skills/ursus-audit/SKILL.md"
}
````
<details><summary>result, 1188 chars</summary>

````
1	---
2	name: ursus-audit
3	description: Audit code against its spec graph for drift. Use when asked whether code matches the spec, to verify graph claims, to find outdated nodes, or after large refactors.
4	---
5	
6	# Spec-versus-code audit
7	
8	Method: docs `workflow.md#audit-code-against-the-graph`. Read-only until step 4.
9	
10	1. **Sample.** `ursus stats` for the scale; take every behavior in the requested area, or a spread across features if unscoped (`ursus search TERM...`).
11	2. **Claims.** For each node: `ursus context ID`; list each testable claim (expectation, own and effective constraints).
12	3. **Verify** each claim against the code and run the node's `verification`. Done when every sampled node has a verdict: holds, code bug, stale node, no runnable verification, or weak verification (it would pass with the behavior broken).
13	4. **Report** a table of node id, verdict, evidence (file:line or command output). Which side is wrong (code bug versus stale node) is a human call: state your evidence and recommendation.
14	5. **Fix** only what was requested: spec fixes via `ursus-author`, code fixes via `ursus-implement`. Finish with `ursus check --strict`.
15	
````
</details>

**2. Bash** 
````
cd /work/reading-queue; git status --short; git log --oneline | head; ls -a . specgraph specgraph/nodes /opt/ursus/docs /work/handoff; ursus --help
````
<details><summary>result, 2159 chars</summary>

````
a9362df Add spec graph
0621952 Add read state, filter, remove with undo, / shortcut and dark appearance
27dc527 Scaffold the reading queue: adding, list, summary and persistence
0ea55b9 Initial commit
.:
.
..
.claude
.git
.gitignore
README.md
e2e
index.html
package-lock.json
package.json
playwright.config.ts
specgraph
src
tsconfig.json
tsconfig.node.json
vite.config.ts

/opt/ursus/docs:
.
..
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
policies
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  context   What an agent needs to implement a node: effective constraints, contains-ancestors, transitive dependencies
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: orphans, redundant depends_on, near-duplicates, stale pins
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/ [default: .]
  -h, --help           Print help
  -V, --version        Print version
````
</details>

**3. Bash** 
````
cd /work/reading-queue; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/concepts.md /opt/ursus/docs/constraints.md; ursus stats; ursus check --strict; ursus lint
````
<details><summary>result, 15015 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).
3. **Implement** only what the node says. Anything not in the graph is a decision for a person, not for the agent.
4. **Verify** by running the node's `verification`, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only in the source node; never write inverses.
4. If a decision replaces another, add the new decision with `supersedes` instead of editing history, so layer propagation stays unambiguous. Reword the superseded decision's `verification` to what still holds, so it does not contradict its successor.
5. Run the check; fix every finding at its code ([error codes](validation.md#integrity-codes)).
6. If nodes pinned by others changed, 
... [12515 more characters]
````
</details>

**4. Bash** 
````
cd /work/reading-queue; cat specgraph/graph.json; for f in specgraph/nodes/*/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 1821 chars</summary>

````
<persisted-output>
Output too large (33.2KB). Full output saved to: /root/.claude/projects/-work-reading-queue/74089ec6-aa47-4523-a996-44dced64269e/tool-results/bxjzapesu.txt

Preview (start and end):
{
  "specgraphVersion": "1.0.0",
  "root": "APP",
  "nodes": [
    {
      "id": "APP",
      "path": "nodes/features/APP.json",
      "expectedType": "feature"
    },
    {
      "id": "ADD",
      "path": "nodes/features/ADD.json",
      "expectedType": "feature"
    },
    {
      "id": "QUEUE",
      "path": "nodes/features/QUEUE.json",
      "expectedType": "feature"
    },
    {
      "id": "REMOVE",
      "path": "nodes/features/REMOVE.json",
      "expectedType": "feature"
    },
    {
[… 31.7KB omitted …]
  "verification": [
    "npm ci && npm run build && test -f dist/index.html"
  ],
  "links": {
    "depends_on": [
      "DEC-STACK"
    ]
  }
}
=== specgraph/nodes/policies/POL-A11Y.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-A11Y",
  "type": "policy",
  "title": "Keyboard operable, named controls, focus never lost",
  "statement": "Everything works with the keyboard alone: only native focusable elements (a, button, input) as controls, in DOM order, no positive tabindex, and a clearly visible focus indicator (never \"outline: none\" without a replacement). Every control has an accessible name. After any action keyboard focus is on a meaningful element, never dropped to <body>; this includes entries that React re-orders or removes (a moved DOM node can lose focus, so restore it explicitly).",
  "severity": "hard",
  "verification": [
    "npx playwright test  # the flows of the behaviors are driven with page.keyboard and assert the focused element with toBeFocused"
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/reading-queue; cat README.md package.json playwright.config.ts vite.config.ts tsconfig*.json .gitignore index.html; git ls-files; for f in $(git ls-files src e2e); do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (77.8KB). Full output saved to: /root/.claude/projects/-work-reading-queue/74089ec6-aa47-4523-a996-44dced64269e/tool-results/bublwn23i.txt

Preview (start and end):
# Reading queue

A static React + TypeScript app. The queue is kept in the browser's localStorage.

- `npm ci`
- `npm run dev`: development server
- `npm run build`: type-check and build into `dist/`
- `npm test`: unit tests (Vitest)
- `npm run test:e2e`: browser tests (Playwright)

Queue rules live in `src/domain/` (pure functions); only `src/storage.ts` touches localStorage.
{
  "name": "reading-queue",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "engines": {
[… 75.9KB omitted …]
    62	}
    63	
    64	a {
    65	  color: var(--link);
    66	}
    67	
    68	a:visited {
    69	  color: var(--visited);
    70	}
    71	
    72	input[type='text'] {
    73	  display: block;
    74	  width: 100%;
    75	  padding: 0.25rem 0.5rem;
    76	}
    77	
    78	:focus-visible {
    79	  outline: 3px solid var(--focus);
    80	  outline-offset: 2px;
    81	}
    82	
    83	.field label {
    84	  font-weight: 600;
    85	}
    86	
    87	.error {
    88	  margin: 0 0 0.5rem;
    89	  min-height: 1.5rem;
    90	  color: var(--error);
    91	}
    92	
    93	.summary {
    94	  font-weight: 600;
    95	}
    96	
    97	.filter,
    98	.undo {
    99	  display: flex;
   100	  flex-wrap: wrap;
   101	  align-items: center;
   102	  gap: 0.5rem;
   103	}
   104	
   105	.filter button[aria-pressed='true'] {
   106	  color: var(--bg);
   107	  background: var(--text);
   108	  border-color: var(--text);
   109	}
   110	
   111	.undo {
   112	  margin-top: 0.75rem;
   113	}
   114	
   115	.undo span {
   116	  min-width: 0;
   117	}
   118	
   119	.entries {
   120	  padding: 0;
   121	  list-style: none;
   122	}
   123	
   124	.entries li {
   125	  display: flex;
   126	  align-items: baseline;
   127	  gap: 0.75rem;
   128	  padding: 0.5rem 0;
   129	  border-top: 1px solid var(--divider);
   130	}
   131	
   132	.entries a {
   133	  flex: 1;
   134	  min-width: 0;
   135	}
   136	
   137	.entries span {
   138	  max-width: 35%;
   139	}
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/reading-queue; for f in specgraph/nodes/{features,behaviors}/*; do echo "=== $f"; jq -c 'del(."$schema")' $f; done
````
<details><summary>result, 14600 chars</summary>

````
=== specgraph/nodes/features/ACCESS.json
{"id":"ACCESS","type":"feature","title":"Keyboard and appearance","description":"Keyboard shortcut and light/dark appearance.","links":{"contains":["KEY-01","LOOK-01"]}}
=== specgraph/nodes/features/ADD.json
{"id":"ADD","type":"feature","title":"Adding articles","description":"The form that puts an article in the queue.","links":{"contains":["ADD-01","ADD-02","ADD-03"]}}
=== specgraph/nodes/features/APP.json
{"id":"APP","type":"feature","title":"Reading queue","description":"Single-page app that holds a queue of articles to read. No backend: all data stays in the browser.","links":{"contains":["ADD","QUEUE","REMOVE","ACCESS","FND-APP"]}}
=== specgraph/nodes/features/QUEUE.json
{"id":"QUEUE","type":"feature","title":"The queue","description":"Listing, read state, summary, filter and persistence.","links":{"contains":["QUEUE-01","QUEUE-02","QUEUE-03","QUEUE-04","QUEUE-05","QUEUE-06","QUEUE-07"]}}
=== specgraph/nodes/features/REMOVE.json
{"id":"REMOVE","type":"feature","title":"Removing and undo","description":"Removing an entry and taking it back.","links":{"contains":["REMOVE-01","REMOVE-02","REMOVE-03"]}}
=== specgraph/nodes/behaviors/ADD-01.json
{"id":"ADD-01","type":"behavior","title":"Adding a valid article","expectation":"When the form is submitted (button \"Add to queue\" or Enter in any field) with valid fields and an article not yet queued, one unread entry is added at the end of the unread entries, all three fields are emptied, all errors are cleared and focus is in the Title field. The filter does not change (under \"Read\" the new entry is simply not shown).","verification":"npx playwright test -g 'ADD-01:'  # the tests titled 'ADD-01: ...' must assert: adding with Enter and with the button appends the entry after earlier unread ones; all fields are empty and Title is focused","links":{"depends_on":["FND-APP"]}}
=== specgraph/nodes/behaviors/ADD-02.json
{"id":"ADD-02","type":"behavior","title":"Invalid fields are reported next to the field and nothing is added","expectation":"When the form is submitted with one or more invalid fields, every invalid field shows its message next to it at once, nothing is added, typed values stay, and focus moves to the first invalid field in the order Title, Link, Minutes. Each field has its own always-rendered element with role=\"alert\" (empty while valid) that receives the message; an invalid input has aria-invalid=\"true\" and aria-describedby pointing at that element. M
... [12100 more characters]
````
</details>

**7. Bash** 
````
cd /work/reading-queue; for f in specgraph/nodes/{decisions,domains,foundations,policies}/*; do echo "=== $f"; jq -c 'del(."$schema")' $f; done
````
<details><summary>result, 12263 chars</summary>

````
=== specgraph/nodes/decisions/DEC-FIELDS.json
{"id":"DEC-FIELDS","type":"decision","title":"Field rules and error messages of the add form","statement":"Title: trimmed; must not be empty; stored trimmed. Message \"Enter a title\". Link: trimmed; must parse with new URL() and have protocol http: or https:. Message \"Enter an http or https link\" (also for an empty field). Minutes: trimmed; must match /^[0-9]+$/, be a safe integer and be at least 1 (\"05\" is 5; \"\", \"0\", \"-1\", \"+3\", \"1.5\", \"1e2\" are rejected). Message \"Enter a whole number from 1\". No upper limits of our own, no prefilled values. A duplicate article shows \"Already in your queue\" at the Link field. The form has noValidate, so the browser's own validation bubbles never replace these messages; Minutes is an input type=\"text\" with inputMode=\"numeric\" (a number input hides what was typed), Link has inputMode=\"url\".","category":"interface","verification":["npx vitest run src/domain/fields.test.ts  # each accepted and rejected example above"],"metadata":{"rationale":"The owner gave the rules (title required, http/https link, whole minutes from 1, the duplicate message); the other message texts and the edge cases are the spec author's decisions so that implementation and tests agree."},"links":{"constrains":["ADD-01","ADD-02","ADD-03"]}}
=== specgraph/nodes/decisions/DEC-IDENT.json
{"id":"DEC-IDENT","type":"decision","title":"When two links are the same article","statement":"Two links are the same article when their keys are equal. Key: parse with new URL(), then protocol + \"//\" + username:password@ (only if present) + host + pathname with all trailing \"/\" removed + search. The #fragment is ignored. Everything else counts: http and https differ, as do \"www.\" and no \"www.\", the query string (including order and a trailing slash inside it) and the case of the path. What URL parsing itself normalises (scheme and host case, default port, surrounding spaces) does not count.","category":"interface","verification":["npx vitest run src/domain/identity.test.ts  # same article: https://x.test/a vs https://x.test/a/ , #one vs #two, https://x.test vs https://x.test/ , https://x.test/a/?q=1 vs https://x.test/a?q=1 , HTTPS://X.test:443/a vs https://x.test/a; different: http vs https, ?q=1 vs ?q=2, ?q=a vs ?q=a/ , /A vs /a"],"metadata":{"rationale":"The owner named trailing slash and fragment. Spec author decided the rest: only differences that the URL standard itself erases are addit
... [9763 more characters]
````
</details>

**8. Bash** 
````
cd /work/reading-queue; cat package.json playwright.config.ts vite.config.ts tsconfig*.json .gitignore index.html; git ls-files | grep -v specgraph
````
<details><summary>result, 3410 chars</summary>

````
{
  "name": "reading-queue",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "engines": {
    "node": ">=22.12"
  },
  "scripts": {
    "dev": "vite",
    "typecheck": "tsc -p tsconfig.json && tsc -p tsconfig.node.json",
    "build": "npm run typecheck && vite build",
    "preview": "vite preview",
    "test": "vitest run",
    "test:e2e": "playwright test"
  },
  "dependencies": {
    "react": "^19.3.1",
    "react-dom": "^19.3.1"
  },
  "devDependencies": {
    "@axe-core/playwright": "^4.14.1",
    "@playwright/test": "^1.66.1",
    "@types/node": "^22.20.8",
    "@types/react": "^19.3.4",
    "@types/react-dom": "^19.3.0",
    "@vitejs/plugin-react": "^6.4.0",
    "typescript": "~6.0",
    "vite": "^8.4.5",
    "vitest": "^5.1.2"
  }
}
import { existsSync } from 'node:fs';
import { defineConfig, devices } from '@playwright/test';

const chromium = '/opt/pw-browsers/chromium';

export default defineConfig({
  testDir: './e2e',
  testMatch: '*.spec.ts',
  use: { baseURL: 'http://localhost:4173' },
  projects: [
    {
      name: 'chromium',
      use: {
        ...devices['Desktop Chrome'],
        launchOptions: existsSync(chromium) ? { executablePath: chromium } : {},
      },
    },
  ],
  webServer: {
    command: 'npm run build && npm run preview -- --port 4173 --strictPort',
    url: 'http://localhost:4173',
    reuseExistingServer: false,
  },
});
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vitest/config';

export default defineConfig({
  base: './',
  plugins: [react()],
  test: {
    include: ['src/**/*.test.{ts,tsx}'],
  },
});
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2022", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "moduleResolution": "bundler",
    "jsx": "react-jsx",
    "types": ["vite/client"],
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,
    "noEmit": true,
    "skipLibCheck": true
  },
  "include": ["src"]
}
{
  "extends": "./tsconfig.json",
  "compilerOptions": {
    "types": ["node"]
  },
  "include": ["vite.config.ts", "playwright.config.ts", "e2e"]
}
node_modules/
dist/
test-results/
playwright-report/
blob-report/
playwright/.cache/
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <link rel="icon" href="data:," />
    <title>Reading queue</title>
  </head>
  <body>
    <div id="root"
... [910 more characters]
````
</details>

**9. Bash** 
````
cd /work/reading-queue; for f in $(git ls-files src | grep -v css); do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2233 chars</summary>

````
<persisted-output>
Output too large (38.3KB). Full output saved to: /root/.claude/projects/-work-reading-queue/74089ec6-aa47-4523-a996-44dced64269e/tool-results/bpd5e5w1q.txt

Preview (start and end):
=== src/App.tsx
     1	import { useState } from 'react';
     2	import { AddForm } from './components/AddForm';
     3	import { EntryList } from './components/EntryList';
     4	import { FilterBar } from './components/FilterBar';
     5	import { UndoArea } from './components/UndoArea';
     6	import { filterEntries } from './domain/filter';
     7	import { isQueued } from './domain/identity';
     8	import { addEntry, displayOrder, removeEntry, restoreEntry, toggleRead } from './domain/queue';
[… 36.4KB omitted …]
    36	/** All or nothing: null if any part of the data is damaged. */
    37	function parseQueue(data: unknown): Queue | null {
    38	  if (!isObject(data) || data.version !== VERSION) return null;
    39	  const { nextSeq, entries } = data;
    40	  if (!isPositiveInteger(nextSeq) || !Array.isArray(entries)) return null;
    41	
    42	  const parsed: Entry[] = [];
    43	  const ids = new Set<number>();
    44	  const readSeqs = new Set<number>();
    45	  const articles = new Set<string>();
    46	  for (const item of entries as unknown[]) {
    47	    if (!isObject(item)) return null;
    48	    const { id, title, url, minutes, readSeq } = item;
    49	    if (!isPositiveInteger(id) || id >= nextSeq || ids.has(id)) return null;
    50	    if (typeof title !== 'string' || parseTitle(title) === null) return null;
    51	    if (typeof url !== 'string' || parseLink(url) === null) return null;
    52	    if (typeof minutes !== 'number' || !isValidMinutes(minutes)) return null;
    53	    if (readSeq !== null) {
    54	      if (!isPositiveInteger(readSeq) || readSeq >= nextSeq || readSeqs.has(readSeq)) return null;
    55	      readSeqs.add(readSeq);
    56	    }
    57	    const article = articleKey(url);
    58	    if (articles.has(article)) return null;
    59	    articles.add(article);
    60	    ids.add(id);
    61	    parsed.push({ id, title, url, minutes, readSeq });
    62	  }
    63	  return { nextSeq, entries: parsed.sort((a, b) => a.id - b.id) };
    64	}
</persisted-output>
````
</details>

**10. Bash** 
````
cd /work/reading-queue; for f in $(git ls-files e2e) ; do echo "=== $f"; cat -n $f; done; cat -n src/*.css | head -62
````
<details><summary>result, 2212 chars</summary>

````
<persisted-output>
Output too large (33.2KB). Full output saved to: /root/.claude/projects/-work-reading-queue/74089ec6-aa47-4523-a996-44dced64269e/tool-results/bnhmi5efx.txt

Preview (start and end):
=== e2e/add.spec.ts
     1	import AxeBuilder from '@axe-core/playwright';
     2	import { expect, test } from '@playwright/test';
     3	import { add, fill } from './helpers';
     4	
     5	test.beforeEach(async ({ page }) => {
     6	  await page.goto('/');
     7	});
     8	
     9	const inputs = ['Title', 'Link', 'Minutes'];
    10	
    11	test('ADD-01: adds with Enter in any field and with the button, after earlier unread entries', async ({
    12	  page,
    13	}) => {
[… 31.3KB omitted …]
   145	  await expect(button(page, 'Undo')).toHaveCount(0);
   146	  await expect(page.getByLabel('Link', { exact: true })).toBeFocused();
   147	});
     1	:root {
     2	  color-scheme: light dark;
     3	  --bg: #fff;
     4	  --text: #1a1a1a;
     5	  --link: #1a4fbf;
     6	  --visited: #6b21a8;
     7	  --error: #a30000;
     8	  --border: #6b6b6b;
     9	  --divider: #ccc;
    10	  --focus: #1a56db;
    11	}
    12	
    13	@media (prefers-color-scheme: dark) {
    14	  :root {
    15	    --bg: #121212;
    16	    --text: #e8e8e8;
    17	    --link: #8ab4f8;
    18	    --visited: #d7aefb;
    19	    --error: #ff9b9b;
    20	    --border: #8c8c8c;
    21	    --divider: #444;
    22	    --focus: #8ab4f8;
    23	  }
    24	}
    25	
    26	*,
    27	*::before,
    28	*::after {
    29	  box-sizing: border-box;
    30	}
    31	
    32	body {
    33	  margin: 0;
    34	  font-family: system-ui, sans-serif;
    35	  line-height: 1.5;
    36	  color: var(--text);
    37	  background: var(--bg);
    38	  overflow-wrap: anywhere;
    39	}
    40	
    41	main {
    42	  max-width: 40rem;
    43	  margin: 0 auto;
    44	  padding: 1rem;
    45	}
    46	
    47	input,
    48	button {
    49	  font: inherit;
    50	}
    51	
    52	input[type='text'],
    53	button {
    54	  color: var(--text);
    55	  background: var(--bg);
    56	  border: 1px solid var(--border);
    57	  border-radius: 4px;
    58	}
    59	
    60	button {
    61	  padding: 0.125rem 0.75rem;
    62	}
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/reading-queue; cat -n src/App.tsx src/components/*.tsx
````
<details><summary>result, 9751 chars</summary>

````
     1	import { useState } from 'react';
     2	import { AddForm } from './components/AddForm';
     3	import { EntryList } from './components/EntryList';
     4	import { FilterBar } from './components/FilterBar';
     5	import { UndoArea } from './components/UndoArea';
     6	import { filterEntries } from './domain/filter';
     7	import { isQueued } from './domain/identity';
     8	import { addEntry, displayOrder, removeEntry, restoreEntry, toggleRead } from './domain/queue';
     9	import { summaryText } from './domain/summary';
    10	import type { NewEntry, Queue } from './domain/types';
    11	import {
    12	  entryControl,
    13	  entryControlAt,
    14	  pressedFilter,
    15	  titleField,
    16	  undoButton,
    17	} from './focusTargets';
    18	import { useFilter } from './hooks/useFilter';
    19	import { useFocusAfterRender } from './hooks/useFocusAfterRender';
    20	import { useTitleShortcut } from './hooks/useTitleShortcut';
    21	import { useUndoOffer } from './hooks/useUndoOffer';
    22	import { loadQueue, saveQueue } from './storage';
    23	
    24	const focusTitle = () => titleField()?.focus();
    25	
    26	export function App() {
    27	  const [queue, setQueue] = useState(loadQueue);
    28	  const focusAfterRender = useFocusAfterRender();
    29	  const [filter, chooseFilter] = useFilter(() => {
    30	    // Back or forward may take away the focused entry.
    31	    const focused = document.activeElement;
    32	    if (focused instanceof HTMLElement && focused.closest('.entries')) {
    33	      focusAfterRender(() => (focused.isConnected ? focused : pressedFilter()));
    34	    }
    35	  });
    36	  const [offer, setOffer] = useUndoOffer(({ index }) => {
    37	    if (document.activeElement !== undoButton()) return;
    38	    focusAfterRender(() => entryControlAt(index, 'button') ?? titleField());
    39	  });
    40	  useTitleShortcut(focusTitle);
    41	
    42	  const shown = filterEntries(displayOrder(queue.entries), filter);
    43	
    44	  // Saved here, on a change, rather than in an effect: loading must not overwrite damaged data.
    45	  function change(next: Queue) {
    46	    setQueue(next);
    47	    saveQueue(next);
    48	  }
    49	
    50	  function add(entry: NewEntry) {
    51	    change(addEntry(queue, entry));
    52	    // Undo must not create a duplicate.
    53	    if (offer && isQueued([offer.entry], entry.url)) setOffer(null);
    54	  }
    55	
    56	  function toggle(id: number) {
    
... [7251 more characters]
````
</details>

**12. Bash** 
````
cd /work/reading-queue; cat -n src/hooks/*.ts src/focusTargets.ts src/main.tsx src/storage.ts
````
<details><summary>result, 8639 chars</summary>

````
     1	import { useEffect, useState } from 'react';
     2	import { parseFilter, type Filter } from '../domain/filter';
     3	
     4	const fromAddress = () => parseFilter(new URLSearchParams(window.location.search).get('show'));
     5	
     6	/**
     7	 * The filter, kept in the address. onHistory is called before the filter follows a back or
     8	 * forward navigation.
     9	 */
    10	export function useFilter(onHistory: () => void) {
    11	  const [filter, setFilter] = useState(fromAddress);
    12	
    13	  useEffect(() => {
    14	    function onPopState() {
    15	      const next = fromAddress();
    16	      if (next === filter) return;
    17	      onHistory();
    18	      setFilter(next);
    19	    }
    20	    window.addEventListener('popstate', onPopState);
    21	    return () => window.removeEventListener('popstate', onPopState);
    22	  });
    23	
    24	  function choose(next: Filter) {
    25	    if (next === filter) return;
    26	    const url = new URL(window.location.href);
    27	    if (next === 'all') url.searchParams.delete('show');
    28	    else url.searchParams.set('show', next);
    29	    window.history.pushState(null, '', url);
    30	    setFilter(next);
    31	  }
    32	
    33	  return [filter, choose] as const;
    34	}
    35	import { useLayoutEffect, useRef } from 'react';
    36	
    37	type Target = () => HTMLElement | null;
    38	
    39	/**
    40	 * Focuses an element once the next render is in the DOM. The target is looked up only then, so
    41	 * it may be an element that the render creates or moves.
    42	 */
    43	export function useFocusAfterRender() {
    44	  const pending = useRef<Target | null>(null);
    45	
    46	  useLayoutEffect(() => {
    47	    const target = pending.current;
    48	    pending.current = null;
    49	    target?.()?.focus();
    50	  });
    51	
    52	  return (target: Target) => {
    53	    pending.current = target;
    54	  };
    55	}
    56	import { useEffect } from 'react';
    57	
    58	/** Input types that no text is typed into. */
    59	const UNTYPED = new Set([
    60	  'button',
    61	  'checkbox',
    62	  'color',
    63	  'file',
    64	  'hidden',
    65	  'image',
    66	  'radio',
    67	  'range',
    68	  'reset',
    69	  'submit',
    70	]);
    71	
    72	function isTypingPlace(element: EventTarget | null): boolean {
    73	  if (element instanceof HTMLInputElement) return !UNTYPED.has(element.type);
    74	  if (element instanceof HTMLT
... [6139 more characters]
````
</details>

**13. Bash** 
````
cd /work/reading-queue; for f in src/domain/{fields,filter,identity,queue,summary,types}.ts; do echo "== $f"; cat -n $f; done
````
<details><summary>result, 7088 chars</summary>

````
== src/domain/fields.ts
     1	import { isQueued } from './identity';
     2	import type { Entry, NewEntry } from './types';
     3	
     4	export interface FormValues {
     5	  title: string;
     6	  link: string;
     7	  minutes: string;
     8	}
     9	
    10	export type FieldName = keyof FormValues;
    11	export type FieldErrors = Partial<Record<FieldName, string>>;
    12	
    13	/** The order of the fields in the form. */
    14	export const FIELD_NAMES: readonly FieldName[] = ['title', 'link', 'minutes'];
    15	
    16	export type Validation =
    17	  | { ok: true; entry: NewEntry }
    18	  | { ok: false; errors: FieldErrors };
    19	
    20	export function parseTitle(text: string): string | null {
    21	  return text.trim() || null;
    22	}
    23	
    24	/** The normalised href of an http or https link, otherwise null. */
    25	export function parseLink(text: string): string | null {
    26	  try {
    27	    const url = new URL(text.trim());
    28	    return url.protocol === 'http:' || url.protocol === 'https:' ? url.href : null;
    29	  } catch {
    30	    return null;
    31	  }
    32	}
    33	
    34	export function isValidMinutes(minutes: number): boolean {
    35	  return Number.isSafeInteger(minutes) && minutes >= 1;
    36	}
    37	
    38	export function parseMinutes(text: string): number | null {
    39	  const digits = text.trim();
    40	  if (!/^[0-9]+$/.test(digits)) return null;
    41	  const minutes = Number(digits);
    42	  return isValidMinutes(minutes) ? minutes : null;
    43	}
    44	
    45	export function validateForm(values: FormValues, queued: readonly Entry[]): Validation {
    46	  const title = parseTitle(values.title);
    47	  const url = parseLink(values.link);
    48	  const minutes = parseMinutes(values.minutes);
    49	  const errors: FieldErrors = {};
    50	
    51	  if (title === null) errors.title = 'Enter a title';
    52	  if (url === null) errors.link = 'Enter an http or https link';
    53	  else if (isQueued(queued, url)) errors.link = 'Already in your queue';
    54	  if (minutes === null) errors.minutes = 'Enter a whole number from 1';
    55	
    56	  if (title === null || url === null || minutes === null || errors.link) {
    57	    return { ok: false, errors };
    58	  }
    59	  return { ok: true, entry: { title, url, minutes } };
    60	}
== src/domain/filter.ts
     1	import type { Entry } from './types';
     2	
     3	export const FILTERS = ['all', 'unread', 'read'] as const;

... [4588 more characters]
````
</details>

**14. Bash** 
````
cd /work/reading-queue; for f in src/domain/*.test.ts src/storage.test.ts; do echo "== $f"; cat $f; done
````
<details><summary>result, 11225 chars</summary>

````
== src/domain/fields.test.ts
import { describe, expect, it } from 'vitest';
import { parseLink, parseMinutes, parseTitle, validateForm } from './fields';

describe('field rules', () => {
  it('trims the title and rejects an empty one', () => {
    expect(parseTitle('  A title ')).toBe('A title');
    expect(parseTitle('')).toBeNull();
    expect(parseTitle('   ')).toBeNull();
  });

  it('accepts http and https links as normalised hrefs', () => {
    expect(parseLink(' HTTP://X.test ')).toBe('http://x.test/');
    expect(parseLink('https://x.test/a#part')).toBe('https://x.test/a#part');
  });

  it.each(['', 'x.test', 'ftp://x.test/a', 'javascript:alert(1)', 'mailto:a@x.test'])(
    'rejects the link %j',
    (text) => expect(parseLink(text)).toBeNull(),
  );

  it.each([
    ['1', 1],
    ['05', 5],
    [' 90 ', 90],
  ])('accepts the minutes %j', (text, minutes) => {
    expect(parseMinutes(text)).toBe(minutes);
  });

  it.each(['', '0', '-1', '+3', '1.5', '1e2', 'ten', '9007199254740992'])(
    'rejects the minutes %j',
    (text) => expect(parseMinutes(text)).toBeNull(),
  );
});

describe('validateForm', () => {
  const queued = [{ id: 1, title: 'A', url: 'https://x.test/a', minutes: 1, readSeq: 2 }];

  it('returns the entry to add', () => {
    expect(validateForm({ title: ' B ', link: 'https://x.test', minutes: '05' }, queued)).toEqual({
      ok: true,
      entry: { title: 'B', url: 'https://x.test/', minutes: 5 },
    });
  });

  it('reports every invalid field at once', () => {
    expect(validateForm({ title: '', link: '', minutes: '' }, [])).toEqual({
      ok: false,
      errors: {
        title: 'Enter a title',
        link: 'Enter an http or https link',
        minutes: 'Enter a whole number from 1',
      },
    });
  });

  it('reports a duplicate together with other errors', () => {
    expect(validateForm({ title: '', link: 'https://x.test/a/#b', minutes: '2' }, queued)).toEqual({
      ok: false,
      errors: { title: 'Enter a title', link: 'Already in your queue' },
    });
  });
});
== src/domain/filter.test.ts
import { describe, expect, it } from 'vitest';
import { filterEntries, parseFilter } from './filter';

const entry = (id: number, readSeq: number | null) => ({
  id,
  title: `T${id}`,
  url: `https://x.test/${id}`,
  minutes: 1,
  readSeq,
});

describe('filter', () => {
  it('reads the filter from the "show" value', () => {
    expect(['unread', 'read', 'all', 'bogus', '', null].map(parseFilter)).toEqual([
      'unre
... [8725 more characters]
````
</details>

**15. Bash** 
````
cd /work/reading-queue; cat -n e2e/helpers.ts e2e/add.spec.ts e2e/key.spec.ts e2e/look.spec.ts
````
<details><summary>result, 12251 chars</summary>

````
     1	import type { Page } from '@playwright/test';
     2	
     3	export async function fill(page: Page, title: string, link: string, minutes: string) {
     4	  await page.getByLabel('Title', { exact: true }).fill(title);
     5	  await page.getByLabel('Link', { exact: true }).fill(link);
     6	  await page.getByLabel('Minutes', { exact: true }).fill(minutes);
     7	}
     8	
     9	export async function add(page: Page, title: string, link: string, minutes: string) {
    10	  await fill(page, title, link, minutes);
    11	  await page.getByRole('button', { name: 'Add to queue' }).click();
    12	}
    13	
    14	export const links = (page: Page) => page.getByRole('listitem').getByRole('link');
    15	
    16	export const button = (page: Page, name: string) =>
    17	  page.getByRole('button', { name, exact: true });
    18	
    19	export const checkbox = (page: Page, title: string) =>
    20	  page.getByRole('checkbox', { name: `Mark ${title} as read`, exact: true });
    21	
    22	/** Entries with the titles One, Two, ...; the n-th takes n minutes. */
    23	export async function addNumbered(page: Page, count: number) {
    24	  for (const [index, title] of ['One', 'Two', 'Three', 'Four'].slice(0, count).entries()) {
    25	    await add(page, title, `https://x.test/${index + 1}`, `${index + 1}`);
    26	  }
    27	}
    28	import AxeBuilder from '@axe-core/playwright';
    29	import { expect, test } from '@playwright/test';
    30	import { add, fill } from './helpers';
    31	
    32	test.beforeEach(async ({ page }) => {
    33	  await page.goto('/');
    34	});
    35	
    36	const inputs = ['Title', 'Link', 'Minutes'];
    37	
    38	test('ADD-01: adds with Enter in any field and with the button, after earlier unread entries', async ({
    39	  page,
    40	}) => {
    41	  const items = page.getByRole('listitem');
    42	  const expectReset = async () => {
    43	    for (const name of inputs) await expect(page.getByLabel(name, { exact: true })).toHaveValue('');
    44	    await expect(page.getByLabel('Title', { exact: true })).toBeFocused();
    45	  };
    46	
    47	  await add(page, 'First', 'https://x.test/1', '1');
    48	  await expectReset();
    49	  for (const [index, name] of inputs.entries()) {
    50	    await fill(page, `Enter in ${name}`, `https://x.test/enter-${index}`, '2');
    51	    await page.getByLabel(name, { exact: true }).press('Enter');
    52	    await expectReset();
    53	  }
    54	
    55	  await expect(items.getBy
... [9751 more characters]
````
</details>

**16. Bash** 
````
cd /work/reading-queue; cat -n e2e/queue.spec.ts
````
<details><summary>result, 7098 chars</summary>

````
     1	import AxeBuilder from '@axe-core/playwright';
     2	import { expect, test, type Page } from '@playwright/test';
     3	import { add } from './helpers';
     4	
     5	test.beforeEach(async ({ page }) => {
     6	  await page.goto('/');
     7	});
     8	
     9	const empty = (page: Page) => page.getByText('Nothing in your queue yet', { exact: true });
    10	const links = (page: Page) => page.getByRole('listitem').getByRole('link');
    11	
    12	async function expectThree(page: Page) {
    13	  await expect(links(page)).toHaveText(['One', 'Two', 'Three']);
    14	  const hrefs = await links(page).evaluateAll((all) => all.map((a) => a.getAttribute('href')));
    15	  expect(hrefs).toEqual(['https://x.test/1', 'https://x.test/2#part', 'https://x.test/3']);
    16	  await expect(page.getByRole('listitem').locator('span')).toHaveText(['10 min', '20 min', '45 min']);
    17	  await expect(page.getByText('3 unread · 1 h 15 min', { exact: true })).toBeVisible();
    18	}
    19	
    20	test('QUEUE-01: lists entries with link, minutes, checkbox and remove button', async ({ page }) => {
    21	  await expect(empty(page)).toBeVisible();
    22	  await expect(page.getByRole('listitem')).toHaveCount(0);
    23	  await add(page, 'One', 'https://x.test/1', '90');
    24	  await add(page, 'Two', 'https://x.test/2', '5');
    25	  await expect(empty(page)).toHaveCount(0);
    26	
    27	  const items = page.getByRole('listitem');
    28	  await expect(items).toHaveCount(2);
    29	  for (const [index, [title, minutes]] of [['One', '90'], ['Two', '5']].entries()) {
    30	    const item = items.nth(index);
    31	    const link = item.getByRole('link', { name: title, exact: true });
    32	    await expect(link).toHaveAttribute('href', `https://x.test/${index + 1}`);
    33	    await expect(link).toHaveAttribute('target', '_blank');
    34	    await expect(link).toHaveAttribute('rel', /noopener/);
    35	    await expect(item.getByText(`${minutes} min`, { exact: true })).toBeVisible();
    36	    await expect(
    37	      item.getByRole('checkbox', { name: `Mark ${title} as read`, exact: true }),
    38	    ).not.toBeChecked();
    39	    await expect(
    40	      item.getByRole('button', { name: `Remove ${title}`, exact: true }),
    41	    ).toBeVisible();
    42	  }
    43	  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([]);
    44	});
    45	
    46	test('QUEUE-01: long titles do not cause horizontal scrolling at 320px', async ({ pa
... [4598 more characters]
````
</details>

**17. Bash** 
````
cd /work/reading-queue; cat -n e2e/read.spec.ts e2e/remove.spec.ts
````
<details><summary>result, 13117 chars</summary>

````
     1	import { expect, test } from '@playwright/test';
     2	import { add, addNumbered, button, checkbox, links } from './helpers';
     3	
     4	test.beforeEach(async ({ page }) => {
     5	  await page.goto('/');
     6	});
     7	
     8	test('QUEUE-02: toggling reorders, keeps focus, updates the summary and is saved', async ({
     9	  page,
    10	}) => {
    11	  await addNumbered(page, 3);
    12	  const toggle = async (title: string, order: string[]) => {
    13	    await checkbox(page, title).press('Space');
    14	    await expect(links(page)).toHaveText(order);
    15	    await expect(checkbox(page, title)).toBeFocused();
    16	  };
    17	  const summary = (text: string) => expect(page.getByText(text, { exact: true })).toBeVisible();
    18	
    19	  await toggle('One', ['Two', 'Three', 'One']); // moves down
    20	  await summary('2 unread · 5 min');
    21	  await toggle('Two', ['Three', 'Two', 'One']);
    22	  await summary('1 unread · 3 min');
    23	  await toggle('One', ['One', 'Three', 'Two']); // moves up
    24	  await expect(checkbox(page, 'One')).not.toBeChecked();
    25	
    26	  await page.reload();
    27	  await expect(links(page)).toHaveText(['One', 'Three', 'Two']);
    28	  await expect(checkbox(page, 'Two')).toBeChecked();
    29	  await expect(checkbox(page, 'One')).not.toBeChecked();
    30	  await summary('2 unread · 4 min');
    31	
    32	  await add(page, 'New', 'https://x.test/new', '1');
    33	  await expect(links(page)).toHaveText(['One', 'Three', 'New', 'Two']);
    34	});
    35	
    36	test('QUEUE-02: focus moves on when the entry leaves the view', async ({ page }) => {
    37	  await addNumbered(page, 3);
    38	  await button(page, 'Unread').click();
    39	
    40	  await checkbox(page, 'Two').press('Space');
    41	  await expect(checkbox(page, 'Three')).toBeFocused(); // same position
    42	  await checkbox(page, 'Three').press('Space');
    43	  await expect(checkbox(page, 'One')).toBeFocused(); // last shown
    44	  await checkbox(page, 'One').press('Space');
    45	  await expect(button(page, 'Unread')).toBeFocused();
    46	  await expect(page.getByText('Nothing here', { exact: true })).toBeVisible();
    47	});
    48	
    49	test('QUEUE-06: each button shows the matching entries and sets the address', async ({ page }) => {
    50	  await addNumbered(page, 3);
    51	  await checkbox(page, 'One').check();
    52	  const summary = page.getByText('2 unread · 5 min', { exact: true });
    53	
    
... [10617 more characters]
````
</details>

**18. Bash** 
````
cd /work/reading-queue; npm ci 2>&1 | tail -3; npm run build 2>&1 | tail -8; test -f dist/index.html && echo DIST; npx vitest run 2>&1 | tail -15; npx playwright test --reporter=line 2>&1 | tail -15
for id in ADD-01 ADD-02 ADD-03 KEY-01 LOOK-01 QUEUE-0{1..7} REMOVE-0{1..3}; do echo "$id: $(npx playwright test -g "$id:" --reporter=line 2>&1 | grep -E 'passed|failed|flaky|No tests' | tr '\n' ' ')"; done
for t in summary fields identity queue; do echo $t; npx vitest run src/domain/$t.test.ts 2>&1 | grep Tests; done; npx vitest run src/storage.test.ts 2>&1 | grep Tests
! grep -rnE "from .react|localStorage|document\.|window\." src/domain --include=*.ts --exclude=*.test.ts && echo layout-ok; git status --short
````
<details><summary>result, 2398 chars</summary>

````
  run `npm fund` for details

found 0 vulnerabilities
✓ 31 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.43 kB │ gzip:  0.28 kB
dist/assets/index-CnVh1bo1.css    1.51 kB │ gzip:  0.70 kB
dist/assets/index-CTOrW_3r.js   226.34 kB │ gzip: 71.08 kB

✓ built in 180ms
DIST

 RUN  v5.1.2 /work/reading-queue


 Test Files  6 passed (6)
      Tests  86 passed (86)
   Start at  12:45:25
   Duration  962ms (transform 57%, import 20%, tests 15%, worker 8%)

[30/43] [chromium] › e2e/queue.spec.ts:101:3 › QUEUE-04: a javascript: url gives a working empty queue
[31/43] [chromium] › e2e/remove.spec.ts:17:1 › REMOVE-01: removes at once, saves, and offers Undo for the latest removal only
[32/43] [chromium] › e2e/queue.spec.ts:101:3 › QUEUE-04: minutes 0 gives a working empty queue
[33/43] [chromium] › e2e/queue.spec.ts:101:3 › QUEUE-04: a duplicate id gives a working empty queue
[34/43] [chromium] › e2e/remove.spec.ts:42:1 › REMOVE-02: restores a middle unread and a middle read entry exactly
[35/43] [chromium] › e2e/queue.spec.ts:101:3 › QUEUE-04: two entries of the same article gives a working empty queue
[36/43] [chromium] › e2e/remove.spec.ts:70:1 › REMOVE-02: keeps the old place after another add and toggle
[37/43] [chromium] › e2e/queue.spec.ts:116:1 › QUEUE-04: adding works when storage throws
[38/43] [chromium] › e2e/queue.spec.ts:130:1 › QUEUE-05: the summary follows each add
[39/43] [chromium] › e2e/remove.spec.ts:80:1 › REMOVE-02: focuses the pressed filter button if the entry is hidden
[40/43] [chromium] › e2e/remove.spec.ts:91:1 › REMOVE-02: adding the removed article again drops the offer
[41/43] [chromium] › e2e/remove.spec.ts:102:1 › REMOVE-03: the offer lasts 5 seconds, restarted by another removal
[42/43] [chromium] › e2e/remove.spec.ts:121:1 › REMOVE-03: focus goes to the same position, the last entry, then Title
[43/43] [chromium] › e2e/remove.spec.ts:139:1 › REMOVE-03: focus placed elsewhere stays
  43 passed (38.5s)
ADD-01:   1 passed (4.7s) 
ADD-02: 
ADD-03: 
KEY-01: 
LOOK-01: 
QUEUE-01: 
QUEUE-02: 
QUEUE-03: 
QUEUE-04: 
QUEUE-05:   1 passed (6.5s) 
QUEUE-06: 
QUEUE-07: 
REMOVE-01: 
REMOVE-02:   4 passed (7.1s) 
REMOVE-03: 
summary
      Tests  7 passed (7)
fields
      Tests  21 passed (21)
identity
      Tests  17 passed (17)
queue
      Tests  11 passed (11)
      Tests  28 passed (28)
layout-ok
````
</details>

I'm running each node's verification one at a time. Several of the filtered runs printed no result, so I'm checking why before I count any of them.


**19. Bash** 
````
cd /work/reading-queue; npx playwright test -g "ADD-02:" --reporter=line 2>&1 | tail -20; npx playwright test -g "ADD-03:" --reporter=line 2>&1 | tail -20
````
<details><summary>result, 298 chars</summary>

````
Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.

Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.
````
</details>

**20. Bash** 
````
ss -ltnp | grep 4173; ps -eo pid,ppid,lstart,cmd | grep -E 'vite|playwright' | grep -v grep
````
<details><summary>result, 316 chars</summary>

````
/bin/bash: line 1: ss: command not found
    378       1 Tue Dec 22 12:45:25 2026 [vitest-watchdog] <defunct>
   2920       1 Tue Dec 22 12:46:40 2026 [vitest-watchdog] <defunct>
   2966       1 Tue Dec 22 12:46:41 2026 [vitest-watchdog] <defunct>
   3065       1 Tue Dec 22 12:46:43 2026 [vitest-watchdog] <defunct>
````
</details>

The runs failed because port 4173 was still held by the previous run's preview server. I'll rerun them, waiting for the port to free up between runs, and log this.


**21. Bash** 
````
cd /work/reading-queue; cat > /work/handoff/worklog.md <<'EOF'
# Work log
- (minor) Audit step 3 "run the node's verification": running the 15 `npx playwright test -g ...` commands back to back failed for 11 with "http://localhost:4173 is already used" (preview server of the previous run not yet gone; reuseExistingServer:false is required by FND-APP). A summary grep showed them as empty, not failed. Project/harness issue more than skill. Did: wait for the port between runs.
EOF
for id in ADD-01 ADD-02 ADD-03 KEY-01 LOOK-01 QUEUE-0{1..7} REMOVE-0{1..3}; do for i in $(seq 40); do curl -s --noproxy '*' localhost:4173 >/dev/null || break; sleep 0.5; done; echo "$id: $(npx playwright test -g "$id:" --reporter=line 2>&1 | grep -E 'passed|failed|flaky|No tests|Error:' | tr '\n' ' ')"; done
````
<details><summary>result, 1669 chars</summary>

````
ADD-01:   1 passed (6.1s) 
ADD-02:   2 passed (7.5s) 
ADD-03:   1 passed (6.3s) 
KEY-01: Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer. 
LOOK-01: [WebServer]   Error: Found another Vite build process for this project (PID 3614).   4 passed (11.7s) 
QUEUE-01: Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer. 
QUEUE-02:   2 passed (7.2s) 
QUEUE-03: [WebServer]   Error: Found another Vite build process for this project (PID 3614).   2 passed (7.0s) 
QUEUE-04: [WebServer]   Error: Found another Vite build process for this project (PID 3614).     Error: page.goto: net::ERR_CONNECTION_REFUSED at http://localhost:4173/     Error: page.goto: net::ERR_CONNECTION_REFUSED at http://localhost:4173/   2 failed   9 passed (18.1s) 
QUEUE-05:   1 passed (6.2s) 
QUEUE-06: [WebServer]   Error: Found another Vite build process for this project (PID 3614).   3 passed (7.7s) 
QUEUE-07: [WebServer]   Error: Found another Vite build process for this project (PID 3614).   3 passed (9.4s) 
REMOVE-01: Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer. 
REMOVE-02: [WebServer]   Error: Found another Vite build process for this project (PID 3614). Error: Process from config.webServer was not able to start. Exit code: 1 
REMOVE-03: Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.
````
</details>

The failures point to another Vite build (PID 3614) running for this project. I'll check what it is before going further.


**22. Bash** 
````
ps -eo pid,ppid,stat,lstart,cmd | grep -E 'vite|playwright|npm|3614' | grep -v grep; ls -l /proc/3614/cwd 2>/dev/null; find / -name '*.lock' -path '*vite*' -newer /work/handoff/worklog.md 2>/dev/null | head
````
<details><summary>result, 1287 chars</summary>

````
    378       1 Z    Tue Dec 22 12:45:25 2026 [vitest-watchdog] <defunct>
    511       1 Z    Tue Dec 22 12:45:31 2026 [npm run preview] <defunct>
   1808       1 Z    Tue Dec 22 12:46:06 2026 [npm run build] <defunct>
   1820       1 Z    Tue Dec 22 12:46:07 2026 [npm run typeche] <defunct>
   2391       1 Z    Tue Dec 22 12:46:27 2026 [npm run preview] <defunct>
   2920       1 Z    Tue Dec 22 12:46:40 2026 [vitest-watchdog] <defunct>
   2966       1 Z    Tue Dec 22 12:46:41 2026 [vitest-watchdog] <defunct>
   3065       1 Z    Tue Dec 22 12:46:43 2026 [vitest-watchdog] <defunct>
   3225       1 Z    Tue Dec 22 12:47:09 2026 [npm run build] <defunct>
   3237       1 Z    Tue Dec 22 12:47:10 2026 [npm run typeche] <defunct>
   3421       1 Z    Tue Dec 22 12:47:19 2026 [npm run build] <defunct>
   3614       1 Z    Tue Dec 22 12:47:26 2026 [node] <defunct>
   3690       1 Z    Tue Dec 22 12:47:33 2026 [npm run build] <defunct>
   3702       1 Z    Tue Dec 22 12:47:33 2026 [npm run typeche] <defunct>
   4515       1 Z    Tue Dec 22 12:49:07 2026 [npm run build] <defunct>
   5692       1 Z    Tue Dec 22 12:50:00 2026 [npm run build] <defunct>
   5704       1 Z    Tue Dec 22 12:50:01 2026 [npm run typeche] <defunct>
lrwxrwxrwx 1 root root 0 Dec 22 12:51 /proc/3614/cwd
````
</details>

PID 3614 is a dead (zombie) process from my own earlier run. PID 1 here doesn't reap it, so Vite's build lock still treats it as running. I'll clear the stale lock between runs.


**23. Bash** 
````
cd /work/reading-queue; grep -rhoE ".{80}Found another Vite build.{40}" node_modules/vite/dist/node/chunks/*.js | head -3; grep -rn "Found another Vite\|\.lock'\|build\.lock\|lockFile" node_modules/vite/dist/node/chunks/node.js | head; ls -a node_modules/.vite* dist
````
<details><summary>result, 689 chars</summary>

````
dist:
.
..
assets
index.html

node_modules/.vite:
.
..
lock
vitest

node_modules/.vite-temp:
.
..

node_modules/.vitest-cache:
.
..
059460d2120d8e67670e73a3c20609cc02ffb6c1
24f2669b8e7170c2e0129a007d7f4bde8fe24377
2618a65cc869c10d5da5c63c32e79c0eae295c52
347a7b95a755ebd94070c4700446fb57589d4d11
55f055b4887cfd331f0fd257cae632404f635fb0
7f390fd8b6b7edcb6cbb48fcd9d21451f5149f14
CACHEDIR.TAG
_manifest-reading-queue-8a306aa1.json
_metadata.json
b8dd1503341d688deef44d554b5a5523c5f92323
d6cce6f7b8afa8ee82cf1c291676fddb83306ef7
d73fb14f0653414ef4d4954d69a9cec05387adc9
efc1f45d124eeac7374d91087ea0d8eb9f1a9151
f2170b90893fe117fcc4d760c1393088ebbf82e4
fb043150ee80bbe3b47e6b9f416ce1475fce3e46
````
</details>

**24. Bash** 
````
cd /work/reading-queue; cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Same loop: after that, Vite refused to build ("another Vite build process", lock node_modules/.vite/lock) because the lock's PID was a zombie that this container's PID 1 never reaps. Environment, not ursus. Did: removed the lock between runs, reran every filter.
EOF
run() { for i in $(seq 40); do curl -s --noproxy '*' localhost:4173 >/dev/null || break; sleep 0.5; done; rm -rf node_modules/.vite/lock; npx playwright test "$@" --reporter=line 2>&1 | grep -E ' passed| failed|flaky|No tests|Error:' | tr '\n' ' '; }
for id in ADD-01 ADD-02 ADD-03 KEY-01 LOOK-01 QUEUE-0{1..7} REMOVE-0{1..3}; do echo "$id: $(run -g "$id:")"; sleep 2; done; echo "DEC-UNDO: $(run -g 'REMOVE-')"
````
<details><summary>result, 1620 chars</summary>

````
ADD-01:   1 passed (6.0s) 
ADD-02: [WebServer]   Error: Port 4173 is already in use     Error: expect(locator).toHaveValue(expected) failed   1 failed   1 passed (10.7s) 
ADD-03: Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer. 
KEY-01:     Error: page.goto: net::ERR_CONNECTION_REFUSED at http://localhost:4173/     Error: page.goto: net::ERR_CONNECTION_REFUSED at http://localhost:4173/   2 failed   1 passed (7.3s) 
LOOK-01:     Error: page.goto: net::ERR_CONNECTION_REFUSED at http://localhost:4173/   1 failed   3 passed (11.9s) 
QUEUE-01: [WebServer]   Error: Port 4173 is already in use   2 passed (12.3s) 
QUEUE-02: Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer. 
QUEUE-03:     Error: page.reload: net::ERR_CONNECTION_REFUSED   1 failed   1 passed (6.5s) 
QUEUE-04:     Error: page.reload: net::ERR_CONNECTION_REFUSED   1 failed   10 passed (18.4s) 
QUEUE-05:   1 passed (9.3s) 
QUEUE-06: [WebServer]   Error: Port 4173 is already in use     Error: expect(locator).toHaveAttribute(expected) failed   1 failed   2 passed (11.3s) 
QUEUE-07:   3 passed (6.9s) 
REMOVE-01:   1 passed (5.6s) 
REMOVE-02: [WebServer]   Error: Port 4173 is already in use   4 passed (8.3s) 
REMOVE-03: [WebServer]   Error: Port 4173 is already in use     Error: expect(locator).toBeFocused() failed     Error: page.goto: net::ERR_CONNECTION_REFUSED at http://localhost:4173/   2 failed   1 passed (13.8s) 
DEC-UNDO:   8 passed (19.8s)
````
</details>

**25. Bash** 
````
sleep 20; date; ps -eo pid,ppid,pgid,stat,lstart,cmd | grep -E 'vite|playwright|node|npm' | grep -v -E 'grep| Z '; curl -sv --noproxy '*' http://localhost:4173 -o /dev/null 2>&1 | head; grep -c . /proc/net/tcp /proc/net/tcp6; grep -i ':104D ' /proc/net/tcp /proc/net/tcp6 | awk '{print $2,$3,$4}' | head
````
<details><summary>result, 691 chars</summary>

````
Tue Dec 22 12:55:43 UTC 2026
* Host localhost:4173 was resolved.
* IPv6: ::1
* IPv4: 127.0.0.1
*   Trying 127.0.0.1:4173...
* Connected to localhost (127.0.0.1) port 4173
> GET / HTTP/1.1
> Host: localhost:4173
> User-Agent: curl/8.5.0
> Accept: */*
> 
/proc/net/tcp:117
grep: /proc/net/tcp6: No such file or directory
grep: /proc/net/tcp6: No such file or directory
10: 0100007F:104D 00000000:0000
11: 0100007F:104D 0100007F:C9DC
31: 0100007F:104D 0100007F:C9D4
54: 0100007F:ABEE 0100007F:104D
55: 0100007F:ABFC 0100007F:104D
56: 0100007F:AC04 0100007F:104D
57: 0100007F:C544 0100007F:104D
58: 0100007F:C554 0100007F:104D
59: 0100007F:C8D6 0100007F:104D
60: 0100007F:C8D8 0100007F:104D
````
</details>

**26. Bash** 
````
inode=$(awk '$2=="0100007F:104D" && $4=="0A"{print $10}' /proc/net/tcp); echo inode=$inode; for p in /proc/[0-9]*; do ls -l $p/fd 2>/dev/null | grep -q "socket:\[$inode\]" && echo "${p#/proc/} $(tr '\0' ' ' <$p/cmdline) cwd=$(readlink $p/cwd) $(grep -E 'State|PPid' $p/status | tr '\n' ' ')"; done
````
<details><summary>result (error), 24 chars</summary>

````
Exit code 1
inode=747710
````
</details>

**27. Bash** 
````
cd /work/reading-queue; cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Then port 4173 stayed held by a listener with no visible owning process (curl connects, no reply), so filtered verifications still failed at random. Did: ran them in a throwaway copy (.audit-tmp/) with the port taken from an env var, one port per run; removed the copy afterwards. The graph's verification commands were otherwise run unchanged.
EOF
mkdir .audit-tmp && cp -a index.html src e2e package.json package-lock.json playwright.config.ts vite.config.ts tsconfig*.json node_modules .audit-tmp/
cd .audit-tmp; sed -i 's/4173/${PORT}/g' playwright.config.ts; sed -i "s/'http:\/\/localhost:\${PORT}'/\`http:\/\/localhost:\${PORT}\`/g; s/command: '\(.*\)',$/command: \`\1\`,/; s/^const chromium.*/&\nconst PORT = process.env.PORT ?? 4173;/" playwright.config.ts; cat playwright.config.ts
cat > run.sh <<'EOF'
# usage: sh run.sh PORT args...
p=$1; shift; rm -rf node_modules/.vite/lock
PORT=$p timeout 200 npx playwright test "$@" --reporter=line 2>&1 | grep -E ' passed| failed|flaky|No tests|Error:|› ' | grep -vE '^\[[0-9]+/' | head -14 | tr '\n' ' '
EOF
p=5100; for id in ADD-01 ADD-02 ADD-03 KEY-01 LOOK-01 QUEUE-0{1..7} REMOVE-0{1..3} REMOVE-; do p=$((p+1)); g="$id:"; [ $id = REMOVE- ] && g=$id; echo "$id: $(sh run.sh $p -g "$g")"; done
````
<details><summary>result, 1138 chars</summary>

````
import { existsSync } from 'node:fs';
import { defineConfig, devices } from '@playwright/test';

const chromium = '/opt/pw-browsers/chromium';
const PORT = process.env.PORT ?? 4173;

export default defineConfig({
  testDir: './e2e',
  testMatch: '*.spec.ts',
  use: { baseURL: `http://localhost:${PORT}` },
  projects: [
    {
      name: 'chromium',
      use: {
        ...devices['Desktop Chrome'],
        launchOptions: existsSync(chromium) ? { executablePath: chromium } : {},
      },
    },
  ],
  webServer: {
    command: `npm run build && npm run preview -- --port ${PORT} --strictPort`,
    url: `http://localhost:${PORT}`,
    reuseExistingServer: false,
  },
});
ADD-01:   1 passed (8.0s) 
ADD-02:   2 passed (7.8s) 
ADD-03:   1 passed (9.2s) 
KEY-01:   3 passed (11.7s) 
LOOK-01:   4 passed (11.9s) 
QUEUE-01:   2 passed (9.3s) 
QUEUE-02:   2 passed (9.5s) 
QUEUE-03:   2 passed (7.2s) 
QUEUE-04:   11 passed (14.6s) 
QUEUE-05:   1 passed (6.7s) 
QUEUE-06:   3 passed (8.5s) 
QUEUE-07:   3 passed (9.6s) 
REMOVE-01:   1 passed (8.7s) 
REMOVE-02:   4 passed (12.1s) 
REMOVE-03:   3 passed (9.2s) 
REMOVE-:   8 passed (15.3s)
````
</details>

All node verifications pass. Next, I'll break the behaviour on purpose in the copy to see which checks actually notice.


**28. Bash** 
````
cd /work/reading-queue/.audit-tmp; cat > mut.py <<'EOF'
import sys
f,old,new=sys.argv[1:4]
s=open(f).read()
assert old in s,(f,old)
open(f,'w').write(s.replace(old,new,1))
EOF
p=5200
reset(){ rm -rf src; cp -a ../src src; }
m(){ label=$1; f=$2; old=$3; new=$4; shift 4; reset; python3 -I mut.py "$f" "$old" "$new" || return; p=$((p+1)); echo "$label => $(sh run.sh $p "$@")"; }
m "Q3 toggle/remove not saved" src/App.tsx "const index = shown.findIndex((entry) => entry.id === id);
    change(next);" "const index = shown.findIndex((entry) => entry.id === id);
    setQueue(next);" -g "QUEUE-03:"
reset; python3 -I mut.py src/App.tsx "change(removeEntry(queue, id));" "setQueue(removeEntry(queue, id));"; echo "Q3 remove not saved => $(sh run.sh 5300 -g 'QUEUE-03:')"
m "Q5 summary follows filter" src/App.tsx "summaryText(queue.entries)" "summaryText(shown)" -g "QUEUE-05:"; npx vitest run src/domain/summary.test.ts 2>&1 | grep Tests
m "ADD-02 messages cleared on typing" src/components/AddForm.tsx "setValues({ ...values, [name]: event.target.value })}" "{ setValues({ ...values, [name]: event.target.value }); setErrors({}); }}" -g "ADD-02:"
m "ADD-01 new entry put after read ones" src/domain/queue.ts "return [...entries].sort((a, b) => {" "return [...entries].sort((a, b) => {
    if (a.readSeq !== null && b.readSeq !== null) return b.readSeq - a.readSeq;
    if (a.readSeq !== null || b.readSeq !== null) return a.id - b.id;" -g "ADD-01:"
m "LOOK dark visited unreadable" src/styles.css "color: var(--visited);" "color: #333;" -g "LOOK-01:"
m "A11Y outline none on links/checkbox/filter" src/styles.css ".field label {" ".entries a:focus-visible, .entries input:focus-visible, .filter button:focus-visible { outline: none; }
.field label {"
m "A11Y positive tabindex" src/components/AddForm.tsx '<button type="submit">' '<button type="submit" tabIndex={5}>'
m "UI order: list before filter; rel without noreferrer" src/components/EntryList.tsx 'rel="noopener noreferrer"' 'rel="noopener"'
m "UI summary after filter" src/App.tsx '<p className="summary">{summaryText(queue.entries)}</p>
      <FilterBar filter={filter} onChoose={chooseFilter} />' '<FilterBar filter={filter} onChoose={chooseFilter} />
      <p className="summary">{summaryText(queue.entries)}</p>'
reset; python3 -I mut.py src/App.tsx "const focusTitle" "localStorage.getItem('x');
const focusTitle"; echo "LAYOUT localStorage in App => $(! grep -rnE 'from .react|localStorage|document\.|window\.' src/domain --include=*.ts --exclude=*.test.ts && npx vitest run src/domain 2>&1 | grep Tests)"
reset
````

**29. Bash** 
````
cd /work/reading-queue/.audit-tmp; cat > probe.spec.ts <<'EOF'
import { expect, test } from '@playwright/test';
import { add, button, checkbox } from './helpers';
test('probe', async ({ page }) => {
  await page.goto('/?show=bogus');
  await button(page, 'All').click();
  console.log('PROBE bogus+All ->', new URL(page.url()).search);
  await page.goto('/?show=all');
  await button(page, 'All').click();
  console.log('PROBE all+All ->', new URL(page.url()).search);
  // nextSeq at the safe-integer limit
  await page.evaluate(() => localStorage.setItem('reading-queue', JSON.stringify({version:1,nextSeq:Number.MAX_SAFE_INTEGER,entries:[]})));
  await page.goto('/');
  await add(page, 'A', 'https://x.test/a', '1');
  await page.reload();
  console.log('PROBE after max nextSeq, items', await page.getByRole('listitem').count());
  // unbroken native focus ring colours
  await page.emulateMedia({ colorScheme: 'dark' });
  await checkbox(page, 'A').count();
  await page.setViewportSize({ width: 320, height: 600 });
  await add(page, 'w'.repeat(80), 'https://x.test/w', '9007199254740991');
  await button(page, 'Add to queue').click();
  console.log('PROBE width', await page.evaluate(() => document.documentElement.scrollWidth));
});
EOF
cp probe.spec.ts e2e/; sh run.sh 5400 -g probe >/dev/null; PORT=5401 npx playwright test -g probe --reporter=line 2>&1 | grep PROBE; rm e2e/probe.spec.ts
````
<details><summary>result, 1744 chars</summary>

````
Q3 toggle/remove not saved =>   2 passed (9.9s) 
Q3 remove not saved =>   2 passed (9.2s) 
Q5 summary follows filter =>   1 passed (9.1s) 
      Tests  7 passed (7)
ADD-02 messages cleared on typing =>   2 passed (10.4s) 
ADD-01 new entry put after read ones =>   1 passed (8.3s) 
LOOK dark visited unreadable =>   4 passed (13.5s) 
A11Y outline none on links/checkbox/filter =>   43 passed (34.6s) 
A11Y positive tabindex =>   1) [chromium] › e2e/add.spec.ts:36:1 › ADD-02: an empty form shows all three messages next to their fields      Error: expect(received).toEqual(expected) // deep equality   2) [chromium] › e2e/look.spec.ts:61:3 › LOOK-01: the light scheme is matched and readable ────────     Error: expect(received).toEqual(expected) // deep equality   3) [chromium] › e2e/look.spec.ts:61:3 › LOOK-01: the dark scheme is matched and readable ─────────     Error: expect(received).toEqual(expected) // deep equality   4) [chromium] › e2e/queue.spec.ts:20:1 › QUEUE-01: lists entries with link, minutes, checkbox and remove button      Error: expect(received).toEqual(expected) // deep equality   4 failed     [chromium] › e2e/add.spec.ts:36:1 › ADD-02: an empty form shows all three messages next to their fields      [chromium] › e2e/look.spec.ts:61:3 › LOOK-01: the light scheme is matched and readable ─────────     [chromium] › e2e/look.spec.ts:61:3 › LOOK-01: the dark scheme is matched and readable ──────────     [chromium] › e2e/queue.spec.ts:20:1 › QUEUE-01: lists entries with link, minutes, checkbox and remove button    39 passed (32.4s) 
UI order: list before filter; rel without noreferrer =>   43 passed (27.1s) 
UI summary after filter =>   43 passed (26.6s) 
LAYOUT localStorage in App =>       Tests  58 passed (58)
````
</details>
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**30. Bash** 
````
cd /work/reading-queue/.audit-tmp; cp probe.spec.ts e2e/; rm -rf node_modules/.vite/lock; PORT=5450 npx playwright test -g probe --reporter=line 2>&1 | grep -E 'PROBE|Error|passed|failed' 
````
<details><summary>result, 72 chars</summary>

````
Error: Process from config.webServer was not able to start. Exit code: 2
````
</details>

**31. Bash** 
````
cd /work/reading-queue/.audit-tmp; npm run typecheck 2>&1 | tail
````
<details><summary>result, 173 chars</summary>

````
> reading-queue@0.1.0 typecheck
> tsc -p tsconfig.json && tsc -p tsconfig.node.json

e2e/probe.spec.ts(1,10): error TS6133: 'expect' is declared but its value is never read.
````
</details>

**32. Bash** 
````
cd /work/reading-queue/.audit-tmp; sed -i 's/import { expect, test }/import { test }/' e2e/probe.spec.ts; rm -rf node_modules/.vite/lock; PORT=5451 npx playwright test -g probe --reporter=line 2>&1 | grep -E 'PROBE|Error|passed|failed'; rm e2e/probe.spec.ts
````
<details><summary>result, 124 chars</summary>

````
PROBE bogus+All -> ?show=bogus
PROBE all+All -> ?show=all
PROBE after max nextSeq, items 0
PROBE width 320
  1 passed (8.0s)
````
</details>

**33. Bash** 
````
cd /work/reading-queue/.audit-tmp
p=5500; reset(){ rm -rf src; cp -a ../src src; }
m(){ label=$1; f=$2; old=$3; new=$4; shift 4; reset; python3 -I mut.py "$f" "$old" "$new" || return; p=$((p+1)); echo "$label => $(sh run.sh $p "$@" | grep -oE '[0-9]+ (passed|failed)' | tr '\n' ' ')"; }
m "ADD-03 ignore read entries" src/domain/fields.ts "isQueued(queued, url)" "isQueued(queued.filter((e) => e.readSeq === null), url)" -g "ADD-03:"
m "KEY-01 checkbox counts as typing" src/hooks/useTitleShortcut.ts "'checkbox'," "" -g "KEY-01:"
m "Q2 no focus restore" src/App.tsx "focusAfterRender(() =>
      stays" "void (() =>
      stays" -g "QUEUE-02:"
m "Q6 history on same filter" src/hooks/useFilter.ts "if (next === filter) return;
    const url" "const url" -g "QUEUE-06:"
m "Q7 no popstate focus" src/App.tsx "focusAfterRender(() => (focused.isConnected" "void (() => (focused.isConnected" -g "QUEUE-07:"
m "R2 restore at end" src/domain/queue.ts "removed].sort((a, b) => a.id - b.id)" "removed]" -g "REMOVE-02:"
m "R3 timer not restarted" src/hooks/useUndoOffer.ts "}, [offer]);" "}, [offer === null]);" -g "REMOVE-03:"
m "R1 no undo focus" src/App.tsx "focusAfterRender(undoButton);" "" -g "REMOVE-01:"
m "Q1 no target blank" src/components/EntryList.tsx 'target="_blank"' '' -g "QUEUE-01:"
m "Q4 no url check" src/storage.ts "parseLink(url) === null" "false" -g "QUEUE-04:"
reset; cd ..; rm -rf .audit-tmp; rm -rf node_modules dist test-results playwright-report; git status --short --ignored
````
<details><summary>result, 397 chars</summary>

````
ADD-03 ignore read entries => 1 passed 
KEY-01 checkbox counts as typing => 1 failed 2 passed 
Q2 no focus restore => 
Q6 history on same filter => 1 failed 2 passed 
Q7 no popstate focus => 1 failed 2 passed 
R2 restore at end => 1 failed 3 passed 
R3 timer not restarted => 1 failed 2 passed 
R1 no undo focus => 1 failed 
Q1 no target blank => 1 failed 1 passed 
Q4 no url check => 
!! .claude/
````
</details>

Two mutations didn't compile, so they show no result. I'll redo those and check whether any other test catches the ADD-03 gap.


**34. Bash** 
````
cd /work/reading-queue; mkdir .audit-tmp && cp -a index.html src e2e package.json package-lock.json playwright.config.ts vite.config.ts tsconfig*.json .audit-tmp/ && cd .audit-tmp && npm ci >/dev/null 2>&1
sed -i "s/const chromium.*/&\nconst PORT = process.env.PORT ?? 4173;/; s/'http:\/\/localhost:4173'/\`http:\/\/localhost:\${PORT}\`/g; s/command: '.*',/command: \`npm run build \&\& npm run preview -- --port \${PORT} --strictPort\`,/" playwright.config.ts
cat > mut.py <<'EOF'
import sys
f,old,new=sys.argv[1:4]
s=open(f).read()
assert old in s,(f,old)
open(f,'w').write(s.replace(old,new,1))
EOF
p=5600
reset(){ rm -rf src; cp -a ../src src; }
m(){ label=$1; f=$2; old=$3; new=$4; shift 4; reset; python3 -I mut.py "$f" "$old" "$new" || return; p=$((p+1)); rm -rf node_modules/.vite/lock; echo "$label => $(PORT=$p timeout 200 npx playwright test "$@" --reporter=line 2>&1 | grep -E ' passed| failed|error TS' | tr '\n' ' ')"; }
m "Q2 no focus restore" src/App.tsx "    focusAfterRender(() =>
      stays" "    if (index < -1) focusAfterRender(() =>
      stays" -g "QUEUE-02:"
m "Q4 no url check" src/storage.ts "|| parseLink(url) === null" "|| parseLink('https://x.test') === null" -g "QUEUE-04:"
m "ADD-03 ignore read entries, all e2e" src/domain/fields.ts "isQueued(queued, url)" "isQueued(queued.filter((e) => e.readSeq === null), url)"
npx vitest run src/domain/fields.test.ts 2>&1 | grep Tests
reset; cd ..; rm -rf .audit-tmp dist test-results node_modules; git status --short --ignored; ls -a
````
<details><summary>result, 509 chars</summary>

````
Q2 no focus restore =>     Error: expect(locator).toBeFocused() failed   1 failed   1 passed (9.3s) 
Q4 no url check =>     Error: expect(locator).toBeVisible() failed   1 failed   10 passed (16.9s) 
ADD-03 ignore read entries, all e2e =>   43 passed (39.7s) 
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 20 passed (21)
!! .claude/
.
..
.claude
.git
.gitignore
README.md
e2e
index.html
package-lock.json
package.json
playwright.config.ts
specgraph
src
tsconfig.json
tsconfig.node.json
vite.config.ts
````
</details>

**35. Bash** 
````
cd /work/reading-queue; for id in ADD-0{1..3} KEY-01 LOOK-01 QUEUE-0{1..7} REMOVE-0{1..3}; do echo "== $id"; ursus context $id > /tmp/ctx; wc -c </tmp/ctx; grep -oE '\b(DEC|POL|DOM|FND)-[A-Z0-9-]+' /tmp/ctx | sort -u | tr '\n' ' '; echo; done; ursus context QUEUE-06 | head -60; rm /tmp/ctx; ursus check --strict; git status --short
````
<details><summary>result, 9120 chars</summary>

````
== ADD-01
7091
DEC-FIELDS DEC-IDENT DEC-LAYOUT DEC-STACK DEC-UI DOM-QUEUE FND-APP POL-A11Y 
== ADD-02
6909
DEC-FIELDS DEC-LAYOUT DEC-STACK DEC-UI DOM-QUEUE FND-APP POL-A11Y 
== ADD-03
7795
DEC-FIELDS DEC-IDENT DEC-LAYOUT DEC-STACK DEC-UI DOM-QUEUE FND-APP POL-A11Y 
== KEY-01
6621
DEC-LAYOUT DEC-STACK DEC-UI DOM-QUEUE FND-APP POL-A11Y 
== LOOK-01
8223
DEC-LAYOUT DEC-STACK DEC-UI DOM-QUEUE FND-APP POL-A11Y 
== QUEUE-01
6244
DEC-LAYOUT DEC-STACK DEC-UI DOM-QUEUE FND-APP POL-A11Y 
== QUEUE-02
7427
DEC-LAYOUT DEC-STACK DEC-UI DOM-QUEUE FND-APP POL-A11Y 
== QUEUE-03
8216
DEC-LAYOUT DEC-STACK DEC-STORE DEC-UI DOM-QUEUE FND-APP POL-A11Y 
== QUEUE-04
7948
DEC-IDENT DEC-LAYOUT DEC-STACK DEC-STORE DEC-UI DOM-QUEUE FND-APP POL-A11Y 
== QUEUE-05
6295
DEC-LAYOUT DEC-STACK DEC-UI DOM-QUEUE FND-APP POL-A11Y 
== QUEUE-06
7853
DEC-LAYOUT DEC-STACK DEC-STORE DEC-UI DOM-QUEUE FND-APP POL-A11Y 
== QUEUE-07
6930
DEC-LAYOUT DEC-STACK DEC-UI DOM-QUEUE FND-APP POL-A11Y 
== REMOVE-01
7200
DEC-IDENT DEC-LAYOUT DEC-STACK DEC-UI DEC-UNDO DOM-QUEUE FND-APP POL-A11Y 
== REMOVE-02
9127
DEC-IDENT DEC-LAYOUT DEC-STACK DEC-UI DEC-UNDO DOM-QUEUE FND-APP POL-A11Y 
== REMOVE-03
7593
DEC-IDENT DEC-LAYOUT DEC-STACK DEC-UI DEC-UNDO DOM-QUEUE FND-APP POL-A11Y 
# QUEUE-06 [behavior]: Choosing All, Unread or Read

{
  "expectation": "When a filter button is pressed, only matching entries are shown (in display order), that button becomes aria-pressed=\"true\" and keeps focus, and the address gets ?show=unread or ?show=read, or no \"show\" parameter for All, as a new history entry without reloading the page. Pressing the already current filter adds no history entry.",
  "verification": "npx playwright test -g 'QUEUE-06:'  # the tests titled 'QUEUE-06: ...' must assert: each button shows exactly the matching entries and sets the address (All removes the parameter); pressing \"Unread\" twice then going back once returns to All; \"Nothing here\" under Read when nothing is read; the summary is identical under all three; adding under ?show=read keeps that filter; a duplicate of an entry the filter hides is still refused (read entries may be seeded in localStorage as in DEC-STORE)"
}

## Effective constraints (6)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [inherited]: The app is React with TypeScript (strict mode), built with Vite, managed with npm (package-lock.json committed). Runtime dependencies are react and react-dom only: no router, state, form, toast or CSS library.
... [6620 more characters]
````
</details>

**36. Bash** 
````
cd /work/reading-queue; cat >> /work/handoff/worklog.md <<'EOF'
- (minor) ursus-audit, "whole graph": step 1 only speaks of behaviors; nothing says whether decisions/domain/policy/foundation get their own verdict (feature nodes have no claims). Did: gave all 10 contract-shaped nodes a verdict too.
- (minor) ursus-audit step 3: one verdict per node, but a node often holds in code AND has a weak verification for one claim; also no guidance on when a gap is big enough to call it "weak", or on how to show it under "read-only". Did: verdict = code holds / weak by mutation / weak by reading; mutations in a throwaway copy.
EOF
git status --short; cat /work/handoff/worklog.md | wc -l
````
<details><summary>result, 1 chars</summary>

````
6
````
</details>

**No code bugs or stale nodes found.** All 15 behaviors and 10 rule nodes (decisions, domain, policy, foundation) match the code. However, 14 of the 25 have checks that would miss at least one of their claims. The 5 feature nodes only group others, so they get no verdict.

All 86 unit tests, 43 browser tests and the build pass, and `ursus check --strict` and `ursus lint` report nothing. Because of port problems on this machine, I ran each behavior's filtered command in a temporary copy of the repo on different ports.

"Weak (shown)" means I broke the behavior in a copy and the node's check still passed. "Weak (read)" means I judged it from the test code only.

| Node | Verdict | Evidence | Recommendation |
|---|---|---|---|
| ADD-01 | Weak (shown) | Sorting new entries after read ones passes `ADD-01:` (`e2e/add.spec.ts:11` never has a read entry) | Mark one entry read before adding |
| ADD-02 | Weak (shown) | Clearing messages on typing passes, though they should stay until the next submit (`AddForm.tsx:61`) | Assert messages remain after editing a field |
| ADD-03 | Weak (shown) | Ignoring read entries in the duplicate check (`fields.ts:53`) passes all 43 browser tests; only one unit test fails, outside this node's check | Add a read-duplicate case |
| QUEUE-03 | Weak (shown) | Not saving a toggle (`App.tsx:60`) or a removal passes `QUEUE-03:`, which seeds read state directly (`queue.spec.ts:66`) | Toggle and remove through the page, then reload |
| QUEUE-05 | Weak (shown) | A summary that follows the filter (`App.tsx:89`) passes both of its commands | Check the summary under Read and Unread |
| LOOK-01 | Weak (shown) | Visited links set to `#333` in dark mode pass; the test reads the `--visited` variable, not the link's rule (`look.spec.ts:46`) | Check the colour the `a:visited` rule actually applies |
| KEY-01, QUEUE-01, 02, 04, 06, 07 | Holds | Each node's check failed when I broke one of its behaviors | None |
| REMOVE-01, 02, 03 | Holds | Same | None |
| DEC-IDENT, DOM-QUEUE | Holds | Code matches (`identity.ts`, `queue.ts:39`); unit tests pass | None |
| POL-A11Y | Weak (shown) | `outline: none` on links, checkboxes and filter buttons passes all 43 tests. A positive `tabindex` is caught | Assert a visible focus outline on each kind of control |
| DEC-UI | Weak (shown) | Dropping `noreferrer` (`EntryList.tsx:22`) passes all 43, and so does moving the summary below the filter | Assert the exact `rel` and the page order |
| DEC-LAYOUT | Weak (shown) | A `localStorage` call in `App.tsx` passes, because the search only covers `src/domain` | Also search outside `src/storage.ts` |
| DEC-FIELDS | Weak (read) | The unit tests cannot see `noValidate`, input types or `inputMode` | Assert them in a browser test |
| DEC-STORE | Weak (read) | `storage.test.ts` cannot tell whether the app saves on every change | Add the QUEUE-03 fix to this check |
| DEC-UNDO | Weak (read) | No test hovers over the offer to show the timer keeps running | Add a hover case with the fake clock |
| DEC-STACK | Weak (read) | Nothing checks "no network request at runtime" | Fail a browser test on any off-origin request |
| FND-APP | Weak (read) | Its command only builds and looks for `dist/index.html`; scripts, `base: "./"` and test settings match by reading | Accept as is, or add a config test |

**Two edge cases for you to decide (neither counted against a node):**
- **Unknown filter address:** at `?show=bogus` or `?show=all`, pressing "All" leaves the address unchanged. That fits "pressing the current filter adds no history entry", but not quite "no `show` parameter for All". I would keep the code and clarify QUEUE-06.
- **Counter limit:** saved data with `nextSeq` at the largest safe integer loads, but after one more add the next reload shows an empty queue. Only hand-edited data could get there, so I would leave it.

I changed no tracked files, and removed the temporary copy, `node_modules`, `dist` and test output. The work log is at `/work/handoff/worklog.md`.
