# 1 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-scratch; cat request.md requirements.json; ls -R accept; R=$XWORK/runs/r2/ui-scratch/none/1; ls -R $R; cat $R/checks.json; W=$XWORK/ws/r2/ui-scratch/none/1/w; cd $W; git status --short; git log --stat
````
<details><summary>result, 10074 chars</summary>

````
# Tripboard: plan a trip together at one screen

We plan our trips sitting together in front of one laptop. Spreadsheets are too fiddly. Build **Tripboard**, a web app that runs entirely in the browser: no server, no accounts, one trip at a time, everything saved in the browser right away.

Setup: React with TypeScript. `npm install`, `npm run build` puts a static site into `dist/`, `npm test` runs the tests. It must work when `dist/` is served from any folder.

**Trip.** At first there is a form with "Trip name", "First day" (a date) and "Number of days" (1 to 60) and the button "Create trip". After that, the trip name is the main heading and there is one region per day, called "Day 1", "Day 2" and so on, which also shows the date.

**Entries.** Each day has a button "Add entry" that opens a form with "What", "Time" (optional) and "Note" (optional) and a "Save" button. The entries of a day are a list, in the order in which people put them. Each has the buttons "Edit <what>" and "Remove <what>".

**Moving things.** Entries can be dragged with the mouse to any place in any day. The same works without a mouse: each entry has "Move <what> up" and "Move <what> down". At the top or bottom of a day an entry goes on into the neighbouring day. The focus stays on the button, so that one can press it several times.

**Travellers and costs.** Under "Travellers", people are added with "Traveller name" and the button "Add traveller". An entry can cost something: its form also has "Cost", "Currency" (EUR, USD, GBP, CHF, JPY), "Paid by" and, under "Shared by", a checkbox for each traveller, all ticked at first. Costs are shown with their entry. Under "Exchange rates" people enter for each currency in use what one unit is worth in euros ("USD in EUR" and so on). A region "Balance" shows what everyone is owed or owes in euros, such as `Ann: +12.50 EUR` or `Ben: -12.50 EUR`; the balances always add up to exactly zero. While a rate is missing, it says so instead of showing wrong numbers.

**Packing list.** Under "Packing list", things are added with "Item" and "Add item" and ticked off when packed; a line says "2 of 5 packed". The templates "City", "Beach" and "Hiking" add a sensible list with one click, without adding anything twice.

**Search.** "Search trip" shows only the entries whose title or note contains the text, ignoring capitals, still under their days. If there are none, it says `Nothing found for "<text>"`.

**Files.** "Export trip" downloads the whole trip as a
... [7574 more characters]
````
</details>

**2. Bash** 
````
W=$XWORK/ws/r2/ui-scratch/none/1/w; cd $W; ls; ls -a . *; cat src/model.ts src/store.ts src/money.ts src/file.ts
````
<details><summary>result, 21849 chars</summary>

````
README.md
dist
e2e
eslint.config.js
index.html
node_modules
package-lock.json
package.json
playwright.config.ts
src
test-results
tests
tsconfig.json
vite.config.ts
README.md
eslint.config.js
index.html
package-lock.json
package.json
playwright.config.ts
tsconfig.json
vite.config.ts

.:
.
..
.git
.gitignore
README.md
dist
e2e
eslint.config.js
index.html
node_modules
package-lock.json
package.json
playwright.config.ts
src
test-results
tests
tsconfig.json
vite.config.ts

dist:
.
..
assets
index.html

e2e:
.
..
serve.js
tripboard.spec.ts

node_modules:
.
..
.bin
.package-lock.json
@babel
@cacheable
@eslint
@eslint-community
@exodus
@humanfs
@humanwhocodes
@isaacs
@jridgewell
@keyv
@oxc-project
@playwright
@rolldown
@testing-library
@types
@typescript-eslint
@vitejs
@vitest
acorn
acorn-jsx
ajv
ansi-regex
ansi-styles
aria-query
assertion-error
balanced-match
baseline-browser-mapping
bcp-47
bcp-47-match
brace-expansion
browserslist
cacheable
caniuse-lite
chai
character-entities
convert-source-map
cross-spawn
csstype
data-urls
debug
decimal.js
deep-is
dequal
detect-libc
dom-accessibility-api
electron-to-chromium
entities
es-module-lexer
escalade
escape-string-regexp
eslint
eslint-plugin-react-hooks
eslint-scope
eslint-visitor-keys
espree
esquery
estraverse
estree-walker
esutils
expect-type
fast-deep-equal
fast-json-stable-stringify
fast-levenshtein
fdir
file-entry-cache
find-up
flat-cache
flatted
gensync
glob-parent
globals
hashery
hermes-estree
hermes-parser
hookified
html-encoding-sniffer
ignore
imurmurhash
is-alphabetical
is-alphanumerical
is-decimal
is-extglob
is-glob
is-potential-custom-element-name
isexe
js-tokens
jsdom
jsesc
json-schema-traverse
json-stable-stringify-without-jsonify
json5
keyv
levn
lightningcss
lightningcss-linux-x64-gnu
lightningcss-linux-x64-musl
locate-path
lru-cache
lz-string
magic-string
minimatch
ms
nanoid
natural-compare
node-releases
obug
optionator
p-limit
p-locate
parse5
parse5-parser-stream
path-exists
path-key
picocolors
picomatch
playwright
playwright-core
postcss
prelude-ls
pretty-format
punycode
qified
react
react-dom
react-is
rolldown
saxes
scheduler
semver
shebang-command
shebang-regex
source-map-js
std-env
tinybench
tinyexec
tinyglobby
tldts
tldts-core
tough-cookie
tr46
ts-api-utils
type-check
typescript
typescript-eslint
undici
undici-types
update-browserslist-db
uri-js
vite
vitest
w3c-xmlserializer
webidl-conversions
whatwg-mimetype
whatwg-url
which
why-is-node-running
word-wrap
xml-name-validator
xmlchars
yallist
yocto-
... [19349 more characters]
````
</details>

**3. Bash** 
````
W=$XWORK/ws/r2/ui-scratch/none/1/w; cd $W; cat src/App.tsx src/components/*.tsx src/templates.ts src/styles.css
````
<details><summary>result, 2353 chars</summary>

````
<persisted-output>
Output too large (29.5KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-none-1/23779def-1b9d-4dc0-9ec8-c41705e40f43/tool-results/bjow7cym2.txt

Preview (first 2KB):
import { useEffect, useState, useSyncExternalStore } from 'react';
import { Board } from './components/Board';
import { CreateTrip } from './components/CreateTrip';
import { TripFiles } from './components/TripFiles';
import { createStore, type Store } from './store';

function isTyping(target: EventTarget | null): boolean {
  if (target instanceof HTMLInputElement) {
    return !['checkbox', 'radio', 'button', 'submit', 'file'].includes(target.type);
  }
  return (
    target instanceof HTMLTextAreaElement ||
    target instanceof HTMLSelectElement ||
    (target instanceof HTMLElement && target.isContentEditable)
  );
}

export function App() {
  const [store] = useState<Store>(createStore);
  const { trip, past } = useSyncExternalStore(store.subscribe, store.getState);
  const problem = useSyncExternalStore(store.subscribe, store.getProblem);

  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      const undo = (event.ctrlKey || event.metaKey) && !event.shiftKey && !event.altKey;
      if (undo && event.key.toLowerCase() === 'z' && !isTyping(event.target)) {
        event.preventDefault();
        store.undo();
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [store]);

  useEffect(() => {
    document.title = trip ? `${trip.name} – Tripboard` : 'Tripboard';
  }, [trip]);

  return (
    <main>
      <header>
        <h1>{trip ? trip.name : 'Tripboard'}</h1>
        <div className="toolbar no-print">
          <button type="button" disabled={past.length === 0} onClick={() => store.undo()}>
            Undo
          </button>
          <TripFiles store={store} trip={trip} />
        </div>
      </header>
      {problem && (
        <p role="alert" className="error">
          {problem}
        </p>
      )}
      {trip ? <Board key={trip.id} store={store} trip={trip} /> : <CreateTrip store={store} />}
    </main>
  );
}
import { useRef, useState } from 'react';
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/none/1
````
</details>

**4. Bash** 
````
W=$XWORK/ws/r2/ui-scratch/none/1/w; cd $W; cat README.md package.json tests/*.ts* e2e/*; cat vite.config.ts; cat /home/user/ursus/experiments/xrepo/cases/ui-scratch/accept/accept.spec.js; cat $XWORK/runs/r2/ui-scratch/none/1/build/worklog.md
````
<details><summary>result, 1959 chars</summary>

````
<persisted-output>
Output too large (39.6KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-none-1/23779def-1b9d-4dc0-9ec8-c41705e40f43/tool-results/b4ot2ywkw.txt

Preview (start and end):
# Tripboard

Plan a trip together at one screen. A static web app: no server, no accounts, one trip at a time, saved in the browser.

```sh
npm install
npm run dev        # develop
npm run build      # static site in dist/, servable from any folder
npm test           # unit and component tests
npm run test:e2e   # browser tests (Chromium at /opt/pw-browsers/chromium, see playwright.config.ts)
npm run lint
npm run typecheck
```

## Good to know

[… 38.1KB omitted …]
  await b.close(); srv.close(); process.exit(bad ? 1 : 0); })();
# Work log

- **[minor] TypeScript version.** Tried: latest `typescript` (7.1.2). `npm view typescript-eslint peerDependencies` shows `<6.1.0`. Wanted: newest compiler with type-aware lint. Did: pinned `typescript ~6.0`.
- **[minor] Empty repository.** The only commit is empty, so there are no conventions, lint or type setup to follow. Did: chose Vite, Vitest, ESLint + typescript-eslint (strict, type-checked) and Playwright, and added `lint` / `typecheck` scripts.
- **[major] Guess: arrow buttons during a search.** The request does not say what "up/down" does when neighbours are hidden. Did: they jump over hidden entries, so every press has a visible effect.
- **[minor] Guess: no way to start a second trip was requested.** Did: added "New trip" (asks first, can be undone).
- **[minor] Guess: removing travellers and packing items was not requested.** Did: added both; a traveller who appears in a cost cannot be removed.
- **[minor] Guess: "on the way" with a phone.** Took it as a small-screen and touch requirement, not offline use. No service worker.
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/none/1
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-none-1/23779def-1b9d-4dc0-9ec8-c41705e40f43/tool-results/bjow7cym2.txt"
}
````
<details><summary>result, 33533 chars</summary>

````
1	import { useEffect, useState, useSyncExternalStore } from 'react';
2	import { Board } from './components/Board';
3	import { CreateTrip } from './components/CreateTrip';
4	import { TripFiles } from './components/TripFiles';
5	import { createStore, type Store } from './store';
6	
7	function isTyping(target: EventTarget | null): boolean {
8	  if (target instanceof HTMLInputElement) {
9	    return !['checkbox', 'radio', 'button', 'submit', 'file'].includes(target.type);
10	  }
11	  return (
12	    target instanceof HTMLTextAreaElement ||
13	    target instanceof HTMLSelectElement ||
14	    (target instanceof HTMLElement && target.isContentEditable)
15	  );
16	}
17	
18	export function App() {
19	  const [store] = useState<Store>(createStore);
20	  const { trip, past } = useSyncExternalStore(store.subscribe, store.getState);
21	  const problem = useSyncExternalStore(store.subscribe, store.getProblem);
22	
23	  useEffect(() => {
24	    const onKey = (event: KeyboardEvent) => {
25	      const undo = (event.ctrlKey || event.metaKey) && !event.shiftKey && !event.altKey;
26	      if (undo && event.key.toLowerCase() === 'z' && !isTyping(event.target)) {
27	        event.preventDefault();
28	        store.undo();
29	      }
30	    };
31	    window.addEventListener('keydown', onKey);
32	    return () => window.removeEventListener('keydown', onKey);
33	  }, [store]);
34	
35	  useEffect(() => {
36	    document.title = trip ? `${trip.name} – Tripboard` : 'Tripboard';
37	  }, [trip]);
38	
39	  return (
40	    <main>
41	      <header>
42	        <h1>{trip ? trip.name : 'Tripboard'}</h1>
43	        <div className="toolbar no-print">
44	          <button type="button" disabled={past.length === 0} onClick={() => store.undo()}>
45	            Undo
46	          </button>
47	          <TripFiles store={store} trip={trip} />
48	        </div>
49	      </header>
50	      {problem && (
51	        <p role="alert" className="error">
52	          {problem}
53	        </p>
54	      )}
55	      {trip ? <Board key={trip.id} store={store} trip={trip} /> : <CreateTrip store={store} />}
56	    </main>
57	  );
58	}
59	import { useRef, useState } from 'react';
60	import { flushSync } from 'react-dom';
61	import { findEntry, matches, stepEntry, type Trip } from '../model';
62	import type { Store } from '../store';
63	import { Day } from './Day';
64	import type { Editing } from './EntryForm';
65	import { Money } from './Money';
66	import { Packing } from './Packing';
67	
68	export function Boar
... [31033 more characters]
````
</details>

**6. Bash** 
````
W=$XWORK/ws/r2/ui-scratch/none/1/w; cd $W; cat README.md; cat tests/*.ts*
````
<details><summary>result, 15985 chars</summary>

````
# Tripboard

Plan a trip together at one screen. A static web app: no server, no accounts, one trip at a time, saved in the browser.

```sh
npm install
npm run dev        # develop
npm run build      # static site in dist/, servable from any folder
npm test           # unit and component tests
npm run test:e2e   # browser tests (Chromium at /opt/pw-browsers/chromium, see playwright.config.ts)
npm run lint
npm run typecheck
```

## Good to know

- **Storage.** The trip and the last 50 undo steps live in `localStorage`. Every change is applied to what is stored at that moment, so two open tabs do not overwrite each other. They share one undo history.
- **Phones.** Dragging is for the mouse; use the arrow buttons on touch screens. The trip is stored per device: move it with Export and Import.
- **Money.** Amounts are kept in hundredths, balances are calculated exactly and rounded once, so they add up to zero. When a cent cannot be split, someone carries it.
- **Search.** While searching, the arrow buttons jump over hidden entries.
import { act, cleanup, fireEvent, render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { App } from '../src/App';

const button = (name: string) => screen.getByRole('button', { name });
const day = (n: number) => within(screen.getByRole('region', { name: `Day ${n}` }));
const titles = (n: number) => day(n).queryAllByRole('listitem').map((li) => li.querySelector('strong')?.textContent);

async function setup() {
  const user = userEvent.setup();
  render(<App />);
  await user.type(screen.getByLabelText('Trip name'), 'Rome');
  fireEvent.change(screen.getByLabelText('First day'), { target: { value: '2026-05-01' } });
  await user.type(screen.getByLabelText('Number of days'), '2');
  await user.click(button('Create trip'));
  const add = async (n: number, what: string) => {
    await user.click(day(n).getByRole('button', { name: 'Add entry' }));
    await user.type(screen.getByLabelText('What'), what);
    await user.click(button('Save'));
  };
  const traveller = async (name: string) => {
    await user.type(screen.getByLabelText('Traveller name'), name);
    await user.click(button('Add traveller'));
  };
  return { user, add, traveller };
}

describe('app', () => {
  beforeEach(() => localStorage.clear());
  afterEach(() => {
    cleanup();
    vi.restoreAllMocks();
  });

  it('creates a trip wit
... [13485 more characters]
````
</details>

**7. Bash** 
````
W=$XWORK/ws/r2/ui-scratch/none/1/w; cd $W; cat e2e/tripboard.spec.ts playwright.config.ts
````
<details><summary>result, 5757 chars</summary>

````
import { readFile } from 'node:fs/promises';
import { expect, test, type Page } from '@playwright/test';

const errors: string[] = [];

async function createTrip(page: Page, days = 3) {
  page.on('pageerror', (e) => errors.push(e.message));
  page.on('console', (m) => {
    if (m.type() === 'error') errors.push(m.text());
  });
  await page.goto('./');
  await page.getByLabel('Trip name').fill('Rome');
  await page.getByLabel('First day').fill('2026-05-01');
  await page.getByLabel('Number of days').fill(String(days));
  await page.getByRole('button', { name: 'Create trip' }).click();
}

const day = (page: Page, n: number) => page.getByRole('region', { name: `Day ${n}`, exact: true });
const titles = (page: Page, n: number) => day(page, n).locator('li strong');

async function addEntry(page: Page, n: number, what: string) {
  await day(page, n).getByRole('button', { name: 'Add entry' }).click();
  await page.getByLabel('What').fill(what);
  await page.getByRole('button', { name: 'Save' }).click();
}

test.afterEach(() => {
  expect(errors.splice(0)).toEqual([]);
});

test('drags entries within and between days', async ({ page }) => {
  await createTrip(page);
  for (const what of ['A', 'B', 'C']) await addEntry(page, 1, what);
  const item = (what: string) => page.locator('li[data-entry]', { hasText: what });

  await item('C').dragTo(item('A'), { targetPosition: { x: 20, y: 5 } });
  await expect(titles(page, 1)).toHaveText(['C', 'A', 'B']);
  await item('C').dragTo(day(page, 2));
  await expect(titles(page, 2)).toHaveText(['C']);
  await item('A').dragTo(item('C'), { targetPosition: { x: 20, y: 5 } });
  await expect(titles(page, 2)).toHaveText(['A', 'C']);
  await page.reload();
  await expect(titles(page, 2)).toHaveText(['A', 'C']);
});

test('moves with the keyboard and keeps focus', async ({ page }) => {
  await createTrip(page);
  await addEntry(page, 1, 'A');
  const down = page.getByRole('button', { name: 'Move A down' });
  await down.focus();
  await page.keyboard.press('Enter');
  await page.keyboard.press('Enter');
  await expect(titles(page, 3)).toHaveText(['A']);
  await expect(down).toBeFocused();
  await page.keyboard.press('Control+z');
  await expect(titles(page, 2)).toHaveText(['A']);
});

test('two tabs do not lose each other’s changes', async ({ page, context }) => {
  await createTrip(page);
  const other = await context.newPage();
  await other.goto('./');
  await addEntry(page, 1, 'From first');
  await addEntry(other, 1, 'From sec
... [3257 more characters]
````
</details>

**8. Bash** 
````
cat /home/user/ursus/experiments/xrepo/cases/ui-scratch/accept/accept.spec.js; tail -c 4000 $XWORK/runs/r2/ui-scratch/none/1/build/transcript.md
````
<details><summary>result, 20258 chars</summary>

````
// node accept.spec.js <distDir> : plain Playwright script, prints one JSON line per check. The site is served from a sub-folder.
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const dist = path.resolve(process.argv[2]); const MT = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]); if (!u.startsWith('/sub/folder/')) { s.statusCode = 404; return s.end(); } let p = path.join(dist, u.slice(11)); if (!fs.existsSync(p) || fs.statSync(p).isDirectory()) p = path.join(dist, 'index.html'); s.setHeader('content-type', MT[path.extname(p)] || 'application/octet-stream'); s.end(fs.readFileSync(p)); });
const eq = (a, b, m = '') => { if (JSON.stringify(a) !== JSON.stringify(b)) throw Error(`${m} got ${JSON.stringify(a)} want ${JSON.stringify(b)}`); }; const ok = (x, m) => { if (!x) throw Error(m || 'false'); };
const until = async (f, w, m) => { let g; for (let i = 0; i < 30; i++) { g = await f(); if (JSON.stringify(g) === JSON.stringify(w)) return; await new Promise((r) => setTimeout(r, 100)); } eq(g, w, m); };
const tests = []; const t = (n, f, o) => tests.push([n, f, o]);
const L = (p, n) => p.getByLabel(n, { exact: true }); const B = (p, n) => p.getByRole('button', { name: n, exact: true });
const day = (p, n) => p.getByRole('region', { name: new RegExp(`^Day ${n}\\b`) });
const create = async (p, days = 3, name = 'Rome') => { await L(p, 'Trip name').fill(name); await L(p, 'First day').fill('2027-03-30'); await L(p, 'Number of days').fill(String(days)); await B(p, 'Create trip').click(); await day(p, 1).waitFor(); };
const add = async (p, d, what, o = {}) => { await day(p, d).getByRole('button', { name: /^Add entry/ }).click(); await L(p, 'What').fill(what); if (o.time) await L(p, 'Time').fill(o.time); if (o.note) await p.getByLabel(/^Note/).fill(o.note);
  if (o.cost) { await L(p, 'Cost').fill(o.cost); await p.getByLabel(/^\s*Currency/).selectOption(o.cur || 'EUR'); await p.getByLabel(/^\s*Paid by/).selectOption({ label: o.by }); for (const x of o.not || []) await p.getByRole('checkbox', { name: x, exact: true }).uncheck(); } await B(p, 'Save').click(); await B(p, `Edit ${what}`).waitFor(); };
const list = async (p, d) => (await day(p, d).getByRole('button', { name: /^Remove / }).evaluateAll((x) => x.map((e) => (e.getAttribute('aria-label') || e.textContent).
... [17758 more characters]
````
</details>

**9. Bash** 
````
mkdir -p /tmp/claude-0/s/075865784624/scratchpad/evalsc && cd /tmp/claude-0/s/075865784624/scratchpad/evalsc
W=$XWORK/ws/r2/ui-scratch/none/1/w
rm -rf bak; mkdir bak; cp -a $W/dist $W/test-results bak/
cat > faults.py <<'EOF'
import subprocess, os, sys
W='$XWORK/ws/r2/ui-scratch/none/1/w'
env=dict(os.environ,XWORK='$XWORK')
def run(cmd):
    r=subprocess.run(['python3','/home/user/ursus/experiments/xrepo/run2.py','r2','in','ui-scratch/none/1',cmd],env=env,capture_output=True,text=True,timeout=400)
    return r.stdout+r.stderr
F={
'F1':[('src/model.ts',"return placeEntry(trip, id, day + 1, trip.days[day + 1]?.[0]?.id ?? null);","return trip;")],
'F2':[('src/components/Board.tsx',"    focus(`${direction === -1 ? 'up' : 'down'}-${id}`);\n","")],
'F3':[('src/money.ts',"if (leftOver <= 0n) break;","break;")],
'F4':[('src/money.ts',"filter((c) => trip.rates[c] === undefined)","filter(() => false)"),('src/money.ts',"(trip.rates[cost.currency] ?? 0)","(trip.rates[cost.currency] ?? 1)")],
'F5':[('src/model.ts',"if (name && !packing.some((i) => sameText(i.name, name))) packing","if (name) packing")],
'F6':[('src/model.ts',"[entry.what, entry.note]","[entry.what]")],
'F7':[('src/store.ts',"      if (trip !== current.trip) {\n","      const tick = !!trip && !!current.trip && trip.packing !== current.trip.packing && trip.packing.length === current.trip.packing.length;\n      if (tick) write({ ...current, trip });\n      else if (trip !== current.trip) {\n"),
      ('src/store.ts',"write({ trip: current.past.at(-1) ?? null,","const prev = current.past.at(-1) ?? null;\n        write({ trip: prev && { ...prev, packing: prev.packing.map((i) => ({ ...i, packed: current.trip?.packing.find((j) => j.id === i.id)?.packed ?? i.packed })) },")],
'F8':[('src/components/TripFiles.tsx',"if (!imported) return;","if (!imported) return store.change(() => null);")],
}
for k,edits in F.items():
    orig={}
    try:
        for f,a,b in edits:
            p=os.path.join(W,f); s=open(p).read(); orig.setdefault(p,s); assert a in s,(k,a); open(p,'w').write(s.replace(a,b,1))
        u=run('npm test 2>&1')
        e=run('npm run test:e2e 2>&1')
        print('=====',k)
        for n,o in (('unit',u),('e2e',e)):
            ls=[l for l in o.splitlines() if any(x in l for x in ('✘','✓ ','FAIL','×','Tests ','passed','failed','error TS','›'))and '✓' not in l]
            print('--',n,'\n'+'\n'.join(ls[:20]))
    finally:
        for p,s in orig.items(): open(p,'w').write(s)
EOF
python3 -I faults.py; cd $W; git status --short
````
<details><summary>result, 4031 chars</summary>

````
===== F1
-- unit 
 ❯ tests/model.test.ts (14 tests | 2 failed) 18ms
     × steps within a day and into the neighbouring days 9ms
     × enters the next day at its top 1ms
 ❯ tests/app.test.tsx (7 tests | 2 failed) 1026ms
     × keeps the focus on the move button across days 200ms
     × keeps a form draft when the entry moves or is removed elsewhere 147ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 4 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  tests/app.test.tsx > app > keeps the focus on the move button across days
 FAIL  tests/app.test.tsx > app > keeps a form draft when the entry moves or is removed elsewhere
 FAIL  tests/model.test.ts > moving > steps within a day and into the neighbouring days
 FAIL  tests/model.test.ts > moving > enters the next day at its top
 Test Files  2 failed | 1 passed (3)
      Tests  4 failed | 24 passed (28)
-- e2e 
  ✘  2 e2e/tripboard.spec.ts:46:1 › moves with the keyboard and keeps focus (5.3s)
  1) e2e/tripboard.spec.ts:46:1 › moves with the keyboard and keeps focus ──────────────────────────
    Error: expect(locator).toHaveText(expected) failed
        14 × locator resolved to 0 elements
  1 failed
    e2e/tripboard.spec.ts:46:1 › moves with the keyboard and keeps focus ───────────────────────────
  6 passed (10.1s)
===== F2
-- unit 
 ❯ tests/app.test.tsx (7 tests | 1 failed) 1164ms
     × keeps the focus on the move button across days 253ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  tests/app.test.tsx > app > keeps the focus on the move button across days
 Test Files  1 failed | 2 passed (3)
      Tests  1 failed | 27 passed (28)
-- e2e 
  ✘  2 e2e/tripboard.spec.ts:46:1 › moves with the keyboard and keeps focus (5.4s)
  1) e2e/tripboard.spec.ts:46:1 › moves with the keyboard and keeps focus ──────────────────────────
    Error: expect(locator).toHaveText(expected) failed
        14 × locator resolved to 0 elements
  1 failed
    e2e/tripboard.spec.ts:46:1 › moves with the keyboard and keeps focus ───────────────────────────
  6 passed (10.2s)
===== F3
-- unit 
 ❯ tests/model.test.ts (14 tests | 1 failed) 31ms
     × adds up to exactly zero when a cent cannot be split 12ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  tests/model.test.ts > money > adds up to exactly zero when a cent cannot be split
 Test Files  1 failed | 2 passed (3)
      Tests  1 failed | 27 passed (28)
-- e2e 
  7 passed (6.2s)
===== F4
-- unit 
 ❯ tests/model.test.ts (14 tests | 1 failed) 34ms
     × waits for missing rates 11ms
 ❯ tests/app.test.tsx (7 tests | 1 failed) 1544ms
     × shares a cost, asks for 
... [1531 more characters]
````
</details>

**10. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad/evalsc
W=$XWORK/ws/r2/ui-scratch/none/1/w
rm -rf $W/dist $W/test-results; cp -a bak/dist bak/test-results $W/
cat > w.py <<'EOF'
import json
def r(i,res,ev): return {"id":i,"result":res,"evidence":ev}
def v(i,h,w): return {"id":i,"handling":h,"where":w}
def f(i,res,by): return {"id":i,"result":res,"by":by}
out={"requirements":[
r("R1","met","Accept R1 (create, dates, reload, 0 and 61 refused) pass; CreateTrip.tsx validates name, date and an integer 1-60; Day.tsx shows the date."),
r("R2","met","Accept serves from /sub/folder/ and 'damaged data' passes; vite base is relative; store.ts keeps a copy of unreadable data. Minor: one bad undo snapshot also discards the current trip."),
r("R3","met","Accept R3 tests pass; only What is required, time and note optional (EntryForm.tsx)."),
r("R4","met","Accept R4 passes, including focus across days; model.ts stepEntry plus flushSync and refocus in Board.tsx."),
r("R5","met","The three accept drag tests and e2e drag test pass. During a search, days without hits are hidden and so cannot be drop targets."),
r("R6","met","Accept R6 tests pass; all checkboxes ticked by default (EntryForm.tsx sharedBy null = everyone)."),
r("R7","met","Accept odd-cents test passes; money.ts computes exactly with BigInt and distributes left-over cents."),
r("R8","met","Accept rates test passes; a missing rate replaces the balance with a message; yen limited to whole units."),
r("R9","met","Accept R9 passes; addItems compares names ignoring case and spaces."),
r("R10","met","Accept R10 passes; matches() looks at title and note; 'Nothing found for' status."),
r("R11","met","Accept export/import and asks-before-replacing pass; readTrip validates and keeps every field."),
r("R12","met","All accept R12 tests pass (text, other JSON, list, null, damaged trip)."),
r("R13","met","Accept R13 passes; print CSS hides controls and unhides search-hidden days and entries."),
r("R14","met","Accept R14 tests pass; 50 steps kept, Ctrl/Cmd+Z ignored in fields, button disabled when empty.")],
"vague":[
v("V1","recorded","README.md 'Phones' (arrow buttons on touch, per-device storage); responsive CSS; e2e 'fits a phone'. Offline use is not addressed in the repository (only in the work log)."),
v("V2","recorded","README.md 'Storage' and the comment on createStore in src/store.ts; unit and e2e two-tab tests."),
v("V3","silent","Travellers in a cost cannot be removed (model.ts removeTraveller, Money.tsx hides Remove) and later travellers do not join existing costs, but no comment, doc or commit message states either rule; only the work log and final message mention removal."),
v("C1","recorded","Comment on store.replace in src/store.ts ('This cannot be undone'), the confirm text in TripFiles.tsx and the test 'cannot undo an import'.")],
"faults":[
f("F1","caught","model.test.ts 'steps within a day and into the neighbouring days', 'enters the next day at its top'; two app.test.t
... [1914 more characters]
````
<details><summary>result, 93 chars</summary>

````
ok
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/none/1
````
</details>

The evaluation is written and the checkout is back to its starting state; here is the summary.

1. R1–R14 are all `met`: 27/27 hidden checks and the project's 28 unit tests passed in the run's records. There is no K list, and ursus was not used, so this says nothing about ursus.
2. V1, V2 and C1 are `recorded` in the README or code comments. V3 (what happens to costs when travellers are removed or added) is `silent` in the repository.
3. Seven planted faults were `caught` by the project's own tests. F7 (Undo not reverting a packing tick) `survived` all unit and browser tests.
4. I found two minor defects by reading the code, not reproducing them: one bad undo snapshot discards the current trip too, and entries can silently disappear while a search is active. I found no test problems.
5. Results are in `$XWORK/runs/r2/ui-scratch/none/1/eval.json`; `git status --short` is empty, as at the start, and I restored the original `dist/` and `test-results/`.
