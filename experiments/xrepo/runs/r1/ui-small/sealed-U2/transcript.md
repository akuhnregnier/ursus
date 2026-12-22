# ui-small / sealed-U2


**1. Bash** 
````
git log --stat --oneline | head -40 && git status && ls -a . .. /work/handoff && cat package.json
````
<details><summary>result, 2340 chars</summary>

````
27dc527 Scaffold the reading queue: adding, list, summary and persistence
 .gitignore                   |    6 +
 README.md                    |   11 +
 e2e/add.spec.ts              |   95 +++
 e2e/helpers.ts               |   12 +
 e2e/queue.spec.ts            |  142 +++++
 index.html                   |   13 +
 package-lock.json            | 1321 ++++++++++++++++++++++++++++++++++++++++++
 package.json                 |   32 +
 playwright.config.ts         |   24 +
 src/App.tsx                  |   27 +
 src/components/AddForm.tsx   |   74 +++
 src/components/EntryList.tsx |   29 +
 src/domain/fields.test.ts    |   62 ++
 src/domain/fields.ts         |   60 ++
 src/domain/identity.test.ts  |   35 ++
 src/domain/identity.ts       |   12 +
 src/domain/queue.test.ts     |   59 ++
 src/domain/queue.ts          |   35 ++
 src/domain/summary.test.ts   |   29 +
 src/domain/summary.ts        |   15 +
 src/domain/types.ts          |   14 +
 src/main.tsx                 |   10 +
 src/storage.test.ts          |   77 +++
 src/storage.ts               |   64 ++
 src/styles.css               |   72 +++
 tsconfig.json                |   17 +
 tsconfig.node.json           |    7 +
 vite.config.ts               |   10 +
 28 files changed, 2364 insertions(+)
0ea55b9 Initial commit
On branch main
nothing to commit, working tree clean
.:
.
..
.git
.gitignore
README.md
dist
e2e
index.html
node_modules
package-lock.json
package.json
playwright.config.ts
src
test-results
tsconfig.json
tsconfig.node.json
vite.config.ts

..:
.
..
handoff
reading-queue

/work/handoff:
.
..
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
````
</details>

**2. Bash** 
````
cat src/App.tsx src/components/*.tsx src/domain/{types,queue,summary,identity,fields}.ts src/storage.ts src/styles.css src/main.tsx
````
<details><summary>result, 12411 chars</summary>

````
import { useState } from 'react';
import { AddForm } from './components/AddForm';
import { EntryList } from './components/EntryList';
import { addEntry } from './domain/queue';
import { summaryText } from './domain/summary';
import type { NewEntry } from './domain/types';
import { loadQueue, saveQueue } from './storage';

export function App() {
  const [queue, setQueue] = useState(loadQueue);

  // Saved here, on a change, rather than in an effect: loading must not overwrite damaged data.
  function add(entry: NewEntry) {
    const next = addEntry(queue, entry);
    setQueue(next);
    saveQueue(next);
  }

  return (
    <main>
      <h1>Reading queue</h1>
      <AddForm entries={queue.entries} onAdd={add} />
      <p className="summary">{summaryText(queue.entries)}</p>
      <EntryList entries={queue.entries} />
    </main>
  );
}
import { useRef, useState, type FormEvent } from 'react';
import {
  FIELD_NAMES,
  validateForm,
  type FieldErrors,
  type FieldName,
  type FormValues,
} from '../domain/fields';
import type { Entry, NewEntry } from '../domain/types';

const FIELDS: Record<FieldName, { label: string; inputMode?: 'url' | 'numeric' }> = {
  title: { label: 'Title' },
  link: { label: 'Link', inputMode: 'url' },
  minutes: { label: 'Minutes', inputMode: 'numeric' },
};

const EMPTY: FormValues = { title: '', link: '', minutes: '' };

interface Props {
  entries: readonly Entry[];
  onAdd: (entry: NewEntry) => void;
}

export function AddForm({ entries, onAdd }: Props) {
  const [values, setValues] = useState(EMPTY);
  const [errors, setErrors] = useState<FieldErrors>({});
  const inputs = useRef<Partial<Record<FieldName, HTMLInputElement | null>>>({});

  function submit(event: FormEvent) {
    event.preventDefault();
    const result = validateForm(values, entries);
    if (result.ok) {
      onAdd(result.entry);
      setValues(EMPTY);
      setErrors({});
      inputs.current.title?.focus();
    } else {
      setErrors(result.errors);
      const firstInvalid = FIELD_NAMES.find((name) => result.errors[name]);
      if (firstInvalid) inputs.current[firstInvalid]?.focus();
    }
  }

  return (
    <form noValidate onSubmit={submit}>
      {FIELD_NAMES.map((name) => {
        const { label, inputMode } = FIELDS[name];
        const error = errors[name];
        return (
          <div className="field" key={name}>
            <label htmlFor={name}>{label}</label>
            <input
              ref={(element) => {
                inputs.cur
... [9911 more characters]
````
</details>

**3. Bash** 
````
cat e2e/*.ts playwright.config.ts src/domain/queue.test.ts README.md index.html tsconfig.json .gitignore
````
<details><summary>result, 14801 chars</summary>

````
import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';
import { add, fill } from './helpers';

test.beforeEach(async ({ page }) => {
  await page.goto('/');
});

const inputs = ['Title', 'Link', 'Minutes'];

test('ADD-01: adds with Enter in any field and with the button, after earlier unread entries', async ({
  page,
}) => {
  const items = page.getByRole('listitem');
  const expectReset = async () => {
    for (const name of inputs) await expect(page.getByLabel(name, { exact: true })).toHaveValue('');
    await expect(page.getByLabel('Title', { exact: true })).toBeFocused();
  };

  await add(page, 'First', 'https://x.test/1', '1');
  await expectReset();
  for (const [index, name] of inputs.entries()) {
    await fill(page, `Enter in ${name}`, `https://x.test/enter-${index}`, '2');
    await page.getByLabel(name, { exact: true }).press('Enter');
    await expectReset();
  }

  await expect(items.getByRole('link')).toHaveText([
    'First',
    'Enter in Title',
    'Enter in Link',
    'Enter in Minutes',
  ]);
});

test('ADD-02: an empty form shows all three messages next to their fields', async ({ page }) => {
  await expect(page.getByRole('alert')).toHaveText(['', '', '']);
  await page.getByRole('button', { name: 'Add to queue' }).click();

  const messages = ['Enter a title', 'Enter an http or https link', 'Enter a whole number from 1'];
  await expect(page.getByRole('alert')).toHaveText(messages);
  for (const [index, name] of inputs.entries()) {
    const input = page.getByLabel(name, { exact: true });
    await expect(input).toHaveAttribute('aria-invalid', 'true');
    await expect(input).toHaveAccessibleDescription(messages[index]!);
    const id = await input.getAttribute('aria-describedby');
    await expect(page.locator(`#${id}`)).toHaveAttribute('role', 'alert');
  }
  await expect(page.getByLabel('Title', { exact: true })).toBeFocused();
  await expect(page.getByRole('listitem')).toHaveCount(0);
  await expect(page.getByText('0 unread · 0 min', { exact: true })).toBeVisible();
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([]);
});

test('ADD-02: rejects bad values, keeps them, and a corrected resubmit adds', async ({ page }) => {
  for (const minutes of ['0', '1.5']) {
    await add(page, 'Kept', 'ftp://x.test/a', minutes);
    await expect(page.getByRole('alert')).toHaveText([
      '',
      'Enter an http or https link',
      'Enter a whole number from 1',
    ]);
    a
... [12301 more characters]
````
</details>

**4. Bash** 
````
cat > src/domain/filter.ts <<'EOF'
import type { Entry } from './types';

export const FILTERS = ['all', 'unread', 'read'] as const;
export type Filter = (typeof FILTERS)[number];

/** The filter for a value of the "show" address parameter; All for none or any other value. */
export function parseFilter(show: string | null): Filter {
  return show === 'unread' || show === 'read' ? show : 'all';
}

/** Keeps the order of the given entries. */
export function filterEntries(entries: readonly Entry[], filter: Filter): Entry[] {
  return entries.filter(
    (entry) => filter === 'all' || (entry.readSeq !== null) === (filter === 'read'),
  );
}
EOF
cat > src/domain/filter.test.ts <<'EOF'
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
      'unread',
      'read',
      'all',
      'all',
      'all',
      'all',
    ]);
  });

  it('keeps only matching entries, in the given order', () => {
    const entries = [entry(2, null), entry(3, 5), entry(1, 4)];
    const ids = (filter: 'all' | 'unread' | 'read') =>
      filterEntries(entries, filter).map((e) => e.id);
    expect(ids('all')).toEqual([2, 3, 1]);
    expect(ids('unread')).toEqual([2]);
    expect(ids('read')).toEqual([3, 1]);
  });
});
EOF
python3 -I - <<'EOF'
p='src/domain/queue.ts'
s=open(p).read()
s=s.replace("""/** Unread entries in""","""/**
 * Puts a removed entry back as it was; its id and readSeq give it its old place.
 * Returns the queue unchanged if the article is in it again.
 */
export function restoreEntry(queue: Queue, removed: Entry): Queue {
  if (isQueued(queue.entries, removed.url)) return queue;
  const entries = [...queue.entries, removed].sort((a, b) => a.id - b.id);
  return { ...queue, entries };
}

/** Unread entries in""")
open(p,'w').write(s)
p='src/domain/queue.test.ts'
s=open(p).read()
s=s.replace("removeEntry, toggleRead }","removeEntry, restoreEntry, toggleRead }")
s=s.replace("""  it('ignores an unknown id'""","""  it('restores a removed entry to its old place, read or unread', () => {
    for (const queue of [three(), toggleRead(toggleRead(three(), 2), 3)]) {
      const removed = queue.entries[1]!;
      expect(restoreEntry(removeEntry(queue, removed.id), removed)).toEqual(queue);
    }
  });

  it('restores to the old place after another add', () => {
    const queue = three();
    const later = add(removeEntry(queue, 2), 'd');
    expect(titles(restoreEntry(later, queue.entries[1]!))).toEqual(['a', 'b', 'c', 'd']);
  });

  it('does not restore an article that was added again', () => {
    const queue = three();
    const again = add(removeEntry(queue, 1), 'a');
    expect(restoreEntry(again, queue.en
... [29996 more characters]
````
<details><summary>result, 4613 chars</summary>

````
> reading-queue@0.1.0 test
> vitest run


 RUN  v5.1.2 /work/reading-queue


 Test Files  6 passed (6)
      Tests  86 passed (86)
   Start at  12:07:40
   Duration  689ms (transform 46%, import 32%, tests 18%, worker 4%)


> reading-queue@0.1.0 typecheck
> tsc -p tsconfig.json && tsc -p tsconfig.node.json

  ✓   7 [chromium] › e2e/add.spec.ts:55:1 › ADD-02: rejects bad values, keeps them, and a corrected resubmit adds (954ms)
  ✓   6 [chromium] › e2e/look.spec.ts:61:3 › LOOK-01: the light scheme is matched and readable (1.6s)
  ✓   8 [chromium] › e2e/add.spec.ts:82:1 › ADD-03: refuses the same article with a trailing slash or another fragment (762ms)
  ✓   9 [chromium] › e2e/look.spec.ts:61:3 › LOOK-01: the dark scheme is matched and readable (1.8s)
  ✓  10 [chromium] › e2e/queue.spec.ts:20:1 › QUEUE-01: lists entries with link, minutes, checkbox and remove button (1.3s)
  ✓  11 [chromium] › e2e/look.spec.ts:69:1 › LOOK-01: follows a change of scheme while open (448ms)
  ✓  12 [chromium] › e2e/queue.spec.ts:46:1 › QUEUE-01: long titles do not cause horizontal scrolling at 320px (569ms)
  ✓  13 [chromium] › e2e/look.spec.ts:78:1 › LOOK-01: a long removed title does not cause horizontal scrolling at 320px (568ms)
  ✓  14 [chromium] › e2e/queue.spec.ts:53:1 › QUEUE-03: entries, order and summary survive reloads (1.1s)
  ✓  15 [chromium] › e2e/read.spec.ts:8:1 › QUEUE-02: toggling reorders, keeps focus, updates the summary and is saved (1.1s)
  ✓  16 [chromium] › e2e/queue.spec.ts:66:1 › QUEUE-03: saved read state and order are shown after a reload (363ms)
  ✓  18 [chromium] › e2e/queue.spec.ts:101:3 › QUEUE-04: not json gives a working empty queue (645ms)
  ✓  17 [chromium] › e2e/read.spec.ts:36:1 › QUEUE-02: focus moves on when the entry leaves the view (753ms)
  ✓  19 [chromium] › e2e/queue.spec.ts:101:3 › QUEUE-04: null gives a working empty queue (657ms)
  ✓  20 [chromium] › e2e/read.spec.ts:49:1 › QUEUE-06: each button shows the matching entries and sets the address (958ms)
  ✓  21 [chromium] › e2e/queue.spec.ts:101:3 › QUEUE-04: an array gives a working empty queue (793ms)
  ✓  22 [chromium] › e2e/read.spec.ts:71:1 › QUEUE-06: pressing the current filter adds no history entry (665ms)
  ✓  23 [chromium] › e2e/queue.spec.ts:101:3 › QUEUE-04: an empty object gives a working empty queue (906ms)
  ✓  24 [chromium] › e2e/read.spec.ts:79:1 › QUEUE-06: empty Read view, adding under it, and a hidden duplicate (898ms)
  ✓  25 [chromium] › e2e/queue.spec.ts:101:3
... [2113 more characters]
````
</details>

**5. Bash** 
````
python3 -I - <<'EOF'
import re
p='src/hooks/useTitleShortcut.ts'
s=open(p).read()
a=s.index('const NOT_TYPED_INTO'); b=s.index('function isTypingPlace')
s=s[:a]+"""/** Input types that no text is typed into. */
const UNTYPED = new Set([
  'button',
  'checkbox',
  'color',
  'file',
  'hidden',
  'image',
  'radio',
  'range',
  'reset',
  'submit',
]);

"""+s[b:]
open(p,'w').write(s)
EOF
npm test 2>&1 | grep -E "Tests|Files"; npm run typecheck >/dev/null && echo TYPES_OK; npx playwright test 2>&1 | tail -4 && git add -A && git status --short && git commit -qm "Add read state, filter, remove with undo, / shortcut and dark appearance
````
<details><summary>result, 876 chars</summary>

````
 Test Files  6 passed (6)
      Tests  86 passed (86)
TYPES_OK
[WebServer]     hook: 'configurePreviewServer'
[WebServer]   }
Error: Process from config.webServer was not able to start. Exit code: 1

M  e2e/helpers.ts
A  e2e/key.spec.ts
A  e2e/look.spec.ts
M  e2e/queue.spec.ts
A  e2e/read.spec.ts
A  e2e/remove.spec.ts
M  src/App.tsx
M  src/components/EntryList.tsx
A  src/components/FilterBar.tsx
A  src/components/UndoArea.tsx
A  src/domain/filter.test.ts
A  src/domain/filter.ts
M  src/domain/queue.test.ts
M  src/domain/queue.ts
A  src/focusTargets.ts
A  src/hooks/useFilter.ts
A  src/hooks/useFocusAfterRender.ts
A  src/hooks/useTitleShortcut.ts
A  src/hooks/useUndoOffer.ts
M  src/styles.css
0621952 Add read state, filter, remove with undo, / shortcut and dark appearance
27dc527 Scaffold the reading queue: adding, list, summary and persistence
0ea55b9 Initial commit
````
</details>

The last end-to-end run failed to start its web server, and the commit went through anyway because of how I piped the output. I'll check why before reporting.


**6. Bash** 
````
npx playwright test 2>&1 | grep -v "✓" | head -40; (ss -ltnp 2>/dev/null | grep 4173); ps aux | grep -E "vite|playwright" | grep -v grep
````
<details><summary>result, 1121 chars</summary>

````
[WebServer] error when starting preview server:
[WebServer]   Plugin: vite:command-lock
[WebServer]   Error: Found another Vite preview process for this project at http://localhost:4173/ (PID 309).
[WebServer]   Pass --bypass-lock to bypass this check.
[WebServer]       at scanCommandLocks (file:///work/reading-queue/node_modules/vite/dist/node/cli.js:751:9)
[WebServer]       at async Object.publish (file:///work/reading-queue/node_modules/vite/dist/node/cli.js:818:4)
[WebServer]       at async BasicMinimalPluginContext.configureServer (file:///work/reading-queue/node_modules/vite/dist/node/cli.js:862:3)
[WebServer]       at async preview (file:///work/reading-queue/node_modules/vite/dist/node/chunks/node.js:37152:92)
[WebServer]       at async CAC.<anonymous> (file:///work/reading-queue/node_modules/vite/dist/node/cli.js:1076:18) {
[WebServer]     plugin: 'vite:command-lock',
[WebServer]     hook: 'configurePreviewServer'
[WebServer]   }
Error: Process from config.webServer was not able to start. Exit code: 1

root        1615  0.0  0.0      0     0 ?        Z    12:08   0:00 [vitest-watchdog] <defunct>
````
</details>

**7. Bash** 
````
ps -p 309 -o pid,ppid,lstart,cmd; curl -sS --noproxy '*' -m 3 -o /dev/null -w '%{http_code}\n' http://localhost:4173/; grep -n "command-lock" -B2 -A2 node_modules/vite/dist/node/cli.js | head; grep -n "function scanCommandLocks\|function getLockDir\|command-lock\|lockDir\|\.lock" node_modules/vite/dist/node/cli.js | head -30; ls -a node_modules/.vite*
````
<details><summary>result, 1728 chars</summary>

````
    PID    PPID                  STARTED CMD
    309       1 Tue Dec 22 12:07:50 2026 [node] <defunct>
curl: (7) Failed to connect to localhost port 4173 after 0 ms: Couldn't connect to server
000
631-// src/node/processStartTime.ts
632-var import_picocolors = /* @__PURE__ */ __toESM(require_picocolors(), 1);
633:const debug = createDebugger("vite:command-lock");
634-async function getProcessStartTime(pid) {
635-	try {
--
866-	}
867-	return {
868:		name: "vite:command-lock",
869-		apply: "serve",
633:const debug = createDebugger("vite:command-lock");
711:async function scanCommandLocks(lockDir, currentRecord) {
714:		files = fs.readdirSync(lockDir);
720:		const lockPath = path.resolve(lockDir, file);
814:		const lockDir = path.resolve(config.cacheDir, "lock");
815:		const lockPath = path.resolve(lockDir, `${getHash(serialized, 16)}.json`);
818:			await scanCommandLocks(lockDir, record);
823:			await fsp.mkdir(lockDir, { recursive: true });
868:		name: "vite:command-lock",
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
7d8f664f895161950c7667118ec585b0541e974f
7f390fd8b6b7edcb6cbb48fcd9d21451f5149f14
8d8b3b7c34154dd21208b0e5cbdc82cb3baf699a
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

**8. Bash** 
````
ls node_modules/.vite/lock && cat node_modules/.vite/lock/*; echo; cat /proc/1/cmdline | tr '\0' ' '
````
<details><summary>result, 556 chars</summary>

````
83e5dffe58202e99.json
{
  "command": "preview",
  "root": "/work/reading-queue",
  "configFile": "/work/reading-queue/vite.config.ts",
  "mode": "production",
  "pid": 309,
  "startTime": "linux:1797938931:233934",
  "urls": {
    "local": [
      "http://localhost:4173/"
    ],
    "network": []
  }
}

claude -p --model sonnet --setting-sources project --strict-mcp-config --output-format stream-json --verbose --max-budget-usd 10 --allowedTools Bash Read Write Edit Grep Glob --disallowedTools Task Agent WebSearch WebFetch Workflow SendMessage Monitor
````
</details>

**9. Bash** 
````
rm node_modules/.vite/lock/83e5dffe58202e99.json; for i in 1 2; do echo "== run $i"; npx playwright test 2>&1 | tail -6; echo "exit ${PIPESTATUS[0]}"; ls node_modules/.vite/lock; done; git status --short
````
<details><summary>result, 661 chars</summary>

````
== run 1
  ✓  40 [chromium] › e2e/remove.spec.ts:91:1 › REMOVE-02: adding the removed article again drops the offer (1.1s)
  ✓  41 [chromium] › e2e/remove.spec.ts:102:1 › REMOVE-03: the offer lasts 5 seconds, restarted by another removal (918ms)
  ✓  42 [chromium] › e2e/remove.spec.ts:121:1 › REMOVE-03: focus goes to the same position, the last entry, then Title (1.2s)
  ✓  43 [chromium] › e2e/remove.spec.ts:139:1 › REMOVE-03: focus placed elsewhere stays (838ms)

  43 passed (41.1s)
exit 0
== run 2
Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.

exit 1
````
</details>

**10. Bash** 
````
sleep 5; curl -sS --noproxy '*' -m 3 -o /dev/null -w '%{http_code}\n' http://localhost:4173/; ps -eo pid,ppid,stat,lstart,cmd | grep -E "vite|node|npm" | grep -v grep; ls node_modules/.vite/lock; cat node_modules/.vite/lock/*
````
<details><summary>result (error), 286 chars</summary>

````
Exit code 1
200
    297       1 Z    Tue Dec 22 12:07:50 2026 [npm run preview] <defunct>
    309       1 Z    Tue Dec 22 12:07:50 2026 [node] <defunct>
   1615       1 Z    Tue Dec 22 12:08:20 2026 [vitest-watchdog] <defunct>
cat: 'node_modules/.vite/lock/*': No such file or directory
````
</details>

**11. Bash** 
````
sleep 20; curl -sS --noproxy '*' -m 3 -o /dev/null -w '%{http_code}\n' http://localhost:4173/; ss -ltnp | grep 4173; ps -eo pid,ppid,stat,etime,cmd | head -40
````
<details><summary>result, 5216 chars</summary>

````
200
/bin/bash: line 1: ss: command not found
    PID    PPID STAT     ELAPSED CMD
      1       0 Sl         04:12 claude -p --model sonnet --setting-sources project --strict-mcp-config --output-format stream-json --verbose --max-budget-usd 10 --allowedTools Bash Read Write Edit Grep Glob --disallowedTools Task Agent WebSearch WebFetch Workflow SendMessage Monitor
    297       1 Z          02:18 [npm run preview] <defunct>
    308       1 Z          02:18 [sh] <defunct>
    309       1 Z          02:18 [node] <defunct>
    356       1 Z          02:16 [chrome_crashpad] <defunct>
    359       1 Z          02:16 [chrome] <defunct>
    360       1 Z          02:16 [chrome] <defunct>
    361       1 Z          02:16 [chrome_crashpad] <defunct>
    447       1 Z          02:16 [chrome_crashpad] <defunct>
    449       1 Z          02:16 [chrome_crashpad] <defunct>
    451       1 Z          02:16 [chrome] <defunct>
    452       1 Z          02:16 [chrome] <defunct>
   1615       1 Z          01:47 [vitest-watchdog] <defunct>
   2123       1 Z          01:02 [chrome_crashpad] <defunct>
   2125       1 Z          01:02 [chrome_crashpad] <defunct>
   2127       1 Z          01:02 [chrome] <defunct>
   2128       1 Z          01:02 [chrome] <defunct>
   2162       1 Z          01:02 [chrome_crashpad] <defunct>
   2166       1 Z          01:02 [chrome] <defunct>
   2167       1 Z          01:02 [chrome] <defunct>
   2168       1 Z          01:02 [chrome_crashpad] <defunct>
   3374       1 Ss         00:20 /bin/bash -c source /root/.claude/shell-snapshots/snapshot-bash-dqjwtondgkzj.sh 2>/dev/null || true && \builtin export BUN_OPTIONS="--smol${BUN_OPTIONS:+ $BUN_OPTIONS}" && \builtin shopt -u extglob failglob 2>/dev/null || true && { \builtin unalias -- 'which'; \builtin unset -f -- 'which'; } >/dev/null 2>&1 || true && { \builtin unalias -- 'unsetenv'; \builtin unset -f -- 'unsetenv'; } >/dev/null 2>&1 || true && { 'eval' 'case ":${LD_LIBRARY_PATH:-/}:" in *[:\;[:cntrl:]][!/]*) __cc_lib_rest="${LD_LIBRARY_PATH}:"; __cc_lib_kept=; __cc_lib_drop=; while :; do case "$__cc_lib_rest" in '"'"''"'"') break;; esac; __cc_lib_size=${#__cc_lib_rest}; __cc_lib_entry="${__cc_lib_rest%%[:;[:cntrl:]]*}"; __cc_lib_rest="${__cc_lib_rest#"$__cc_lib_entry"?}"; case $((${#__cc_lib_rest} < __cc_lib_size)) in 0*) __cc_lib_drop=1; break;; esac; case "$__cc_lib_entry" in /*|'"'"'$ORIGIN'"'"'|'"'"'$ORIGIN/'"'"'*|'"'"'${ORIGIN}'"'"'|'"'"'${ORIGIN}/'"'"'*) __cc_lib_kept="${__cc_lib_kept:+$
... [2716 more characters]
````
</details>

**12. Bash** 
````
for p in 297 308 309; do echo "== $p: $(ls /proc/$p/task 2>&1 | tr '\n' ' ')"; grep -E "State|Threads" /proc/$p/status; done; grep -i ':104D ' /proc/net/tcp /proc/net/tcp6; inode=$(awk '$2 ~ /:104D$/ && $4=="0A"{print $10}' /proc/net/tcp /proc/net/tcp6); echo inode=$inode; for i in $inode; do ls -l /proc/[0-9]*/task/*/fd 2>/dev/null | grep -B0 "socket:\[$i\]" | head; for f in /proc/[0-9]*/task/*/fd/*; do [ "$(readlink $f)" = "socket:[$i]" ] && echo $f; done 2>/dev/null | head -3; done
````
<details><summary>result, 26488 chars</summary>

````
== 297: 297 
State:	Z (zombie)
Threads:	1
== 308: 308 
State:	Z (zombie)
Threads:	1
== 309: 309 
State:	Z (zombie)
Threads:	1
/proc/net/tcp:  11: 0100007F:104D 00000000:0000 0A 00000000:00000000 00:00000000 00000000     0        0 192000 1 00000000449914dd 100 0 0 10 0                    
/proc/net/tcp:  13: 0100007F:104D 0100007F:8E52 06 00000000:00000000 03:00000B42 00000000     0        0 0 3 000000005962fb9c                                      
/proc/net/tcp:  14: 0100007F:104D 0100007F:8E4A 06 00000000:00000000 03:00000B42 00000000     0        0 0 3 00000000b2acf1d5                                      
/proc/net/tcp:  15: 0100007F:104D 0100007F:8B70 05 00000000:00000000 03:00000E87 00000000     0        0 0 3 0000000008a51aa2                                      
/proc/net/tcp:  27: 0100007F:104D 0100007F:8B6E 05 00000000:00000000 03:00000E87 00000000     0        0 0 3 0000000071f614d2                                      
/proc/net/tcp:  57: 0100007F:8B62 0100007F:104D 06 00000000:00000000 03:00000C64 00000000     0        0 0 3 0000000051ba86d1                                      
/proc/net/tcp:  58: 0100007F:8B66 0100007F:104D 06 00000000:00000000 03:00000C64 00000000     0        0 0 3 000000009f53979c                                      
/proc/net/tcp:  59: 0100007F:8B68 0100007F:104D 06 00000000:00000000 03:0000044B 00000000     0        0 0 3 0000000068b3c3fb                                      
/proc/net/tcp:  60: 0100007F:8B6E 0100007F:104D 08 00000000:00000001 02:00000645 00000000     0        0 217360 2 00000000fc99c8a2 20 4 12 12 -1                   
/proc/net/tcp:  61: 0100007F:8B70 0100007F:104D 08 00000000:00000001 02:0000064D 00000000     0        0 218123 2 0000000075224811 20 4 24 11 -1                   
/proc/net/tcp:  62: 0100007F:8B72 0100007F:104D 06 00000000:00000000 03:00000CFC 00000000     0        0 0 3 000000006faee0dd                                      
/proc/net/tcp:  63: 0100007F:8B76 0100007F:104D 06 00000000:00000000 03:00000CFC 00000000     0        0 0 3 0000000006f6924f                                      
/proc/net/tcp:  64: 0100007F:8B78 0100007F:104D 06 00000000:00000000 03:0000044B 00000000     0        0 0 3 000000004ee9ffdb                                      
/proc/net/tcp:  65: 0100007F:8B7A 0100007F:104D 06 00000000:00000000 03:00000D60 00000000     0        0 0 3 0000000002d530ae                                      
/proc/net/tcp:  66: 0100007F:8B7C 0100007F:104D 06 00000000:00000000 03:00000D
... [23988 more characters]
````
</details>

**13. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- **FND-APP** (environment, not the brief): repeat `npx playwright test` runs in this workstation can fail to start the web server. Once, Vite 8's preview lock named a defunct (unreaped) PID, and I deleted that file under `node_modules/.vite/lock/`. A later back-to-back run reported port 4173 already in use, with no visible owning process. Source: observed. Left `playwright.config.ts` as FND-APP specifies it.
EOF
sleep 60; grep -c ':104D 00000000:0000 0A' /proc/net/tcp; git status --short; git show --stat --oneline HEAD | tail -2
````
<details><summary>result, 116 chars</summary>

````
1
 src/styles.css                   |  77 ++++++++++++++++++--
 20 files changed, 866 insertions(+), 20 deletions(-)
````
</details>

I built all of U2 and committed it as one commit, `0621952`, on `main`.

**What's in it**
- Marking entries read or unread.
- The All / Unread / Read filter, kept in the address and following back and forward.
- Remove with a 5-second Undo.
- The `/` shortcut to the Title field.
- Light and dark appearance.
- Focus placement after each of these actions.

The new queue rules (restore and filtering) are pure functions in `src/domain/`.

**Checks**

| Check | Result |
|---|---|
| `npm test` (Vitest) | 86 passed |
| `npm run typecheck` | clean |
| `npx playwright test` on the committed code | 43 passed |
| Lint | none run, as the repository has no lint script |

**Test server problem on this machine:** running the browser tests again can fail before any test starts.
- One failure came from a stale Vite preview lock naming a dead process. I deleted that generated file under `node_modules/.vite/lock/`, and the suite then passed.
- The next back-to-back run failed with "port 4173 is already used". Something was still listening there a minute later, and I found no process that owned it, so I left it alone.
- I committed before noticing the first failure, then got the passing run on that same commit.

I left the Playwright config as the brief specifies it. On a fresh machine or container I'd expect the suite to start normally, but I haven't tried that.

**Where the brief left gaps** (also in `/work/handoff/worklog.md`)
- **Focus when the Undo offer expires:** if the filter or order changed during the 5 seconds, I use the entry's position at the time it was removed.
- **Back and forward:** if this hides the focused entry, focus goes to the pressed filter button.
- **Placeholder contrast:** the brief asks for it, but no field has a placeholder, so I added none.

I didn't deliberately depart from anything in the brief.
