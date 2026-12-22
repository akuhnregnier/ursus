# ui-small / sealed-U1


**1. Bash** 
````
ls -la . .. ../handoff; git log --oneline | head; git status; node -v; npm -v; npm ls -g --depth=0; ls /opt/pw-browsers
````
<details><summary>result, 1596 chars</summary>

````
.:
total 8
drwxr-xr-x 3 root root 4096 Dec 22 12:00 .
drwxrwxrwt 4 root root   80 Dec 22 12:00 ..
drwxr-xr-x 8 root root 4096 Dec 22 12:00 .git

..:
total 12
drwxrwxrwt  4 root root   80 Dec 22 12:00 .
drwxr-xr-x 24 root root 4096 Dec 22 11:51 ..
drwxr-xr-x  2 root root 4096 Dec 22 12:00 handoff
drwxr-xr-x  3 root root 4096 Dec 22 12:00 reading-queue

../handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 22 12:00 .
drwxrwxrwt 4 root root   80 Dec 22 12:00 ..
0ea55b9 Initial commit
On branch main
nothing to commit, working tree clean
v22.23.5
10.9.9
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

**2. Bash** 
````
cd /tmp && for p in react react-dom @types/react @types/react-dom vite @vitejs/plugin-react vitest typescript @playwright/test @axe-core/playwright @types/node; do echo "$p $(npm view $p version)"; done
````
<details><summary>result, 256 chars</summary>

````
react 19.3.1
react-dom 19.3.1
@types/react 19.3.4
@types/react-dom 19.3.0
vite 8.4.5
@vitejs/plugin-react 6.4.0
vitest 5.1.2
typescript 7.1.2
@playwright/test 1.66.1
@axe-core/playwright 4.14.1
@types/node 26.6.12
Shell cwd was reset to /work/reading-queue
````
</details>

**3. Bash** 
````
mkdir -p src/domain src/components e2e
cat > package.json <<'EOF'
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
  }
}
EOF
npm install --no-fund react react-dom 2>&1 | tail -3
npm install --no-fund -D typescript@~6.0 vite @vitejs/plugin-react vitest @types/react @types/react-dom @types/node@22 @playwright/test@1.63.0 @axe-core/playwright 2>&1 | tail -15

cat > .gitignore <<'EOF'
node_modules/
dist/
test-results/
playwright-report/
blob-report/
playwright/.cache/
EOF
cat > index.html <<'EOF'
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <link rel="icon" href="data:," />
    <title>Reading queue</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
EOF
cat > vite.config.ts <<'EOF'
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vitest/config';

export default defineConfig({
  base: './',
  plugins: [react()],
  test: {
    include: ['src/**/*.test.{ts,tsx}'],
  },
});
EOF
cat > tsconfig.json <<'EOF'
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
EOF
cat > tsconfig.node.json <<'EOF'
{
  "extends": "./tsconfig.json",
  "compilerOptions": {
    "types": ["node"]
  },
  "include": ["vite.config.ts", "playwright.config.ts", "e2e"]
}
EOF
cat > playwright.config.ts <<'EOF'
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
EOF

cat > src/domain/types.ts <<'EOF'
export interface Entry {
  id: number;
  title: string;
  url: string;
  minutes: number;
  readSeq: number | null;
}

export interface Queue {
  nextSeq: number;
  entries: Entry[];
}

export type NewEntry = Pick<Entry, 'title' | 'url' | 'minutes'>;
EOF
cat > src
... [33423 more characters]
````
<details><summary>result, 1163 chars</summary>

````
added 3 packages, and audited 4 packages in 606ms

found 0 vulnerabilities

added 48 packages, and audited 52 packages in 8s

found 0 vulnerabilities

> reading-queue@0.1.0 test
> vitest run


 RUN  v5.1.2 /work/reading-queue


 Test Files  5 passed (5)
      Tests  81 passed (81)
   Start at  12:02:26
   Duration  1.43s (transform 68%, import 18%, tests 10%, worker 3%)

    Isolate  5 workers spawned · ~429ms startup each (spawn + environment, per file)
             at least ~286ms faster with isolate: false — reuses workers across files instead of one per file


> reading-queue@0.1.0 build
> npm run typecheck && vite build


> reading-queue@0.1.0 typecheck
> tsc -p tsconfig.json && tsc -p tsconfig.node.json

e2e/add.spec.ts(52,34): error TS2739: Type 'Page' is missing the following properties from type 'Page': getByRef, webmcp
e2e/queue.spec.ts(43,34): error TS2739: Type 'Page' is missing the following properties from type 'Page': getByRef, webmcp

> reading-queue@0.1.0 test:e2e
> playwright test

Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.
````
</details>

**4. Bash** 
````
cd /work/reading-queue; npm ls playwright-core playwright; (ss -ltnp 2>/dev/null | grep 4173) ; curl -sS --noproxy '*' -i http://localhost:4173 | head -20; ps aux | grep -E 'vite|preview|serve|http' | grep -v grep
````
<details><summary>result, 800 chars</summary>

````
reading-queue@0.1.0 /work/reading-queue
├─┬ @axe-core/playwright@4.14.1
│ └── playwright-core@1.66.1
└─┬ @playwright/test@1.63.0
  └─┬ playwright@1.63.0
    └── playwright-core@1.63.0

HTTP/1.1 200 OK
Vary: Origin
Content-Type: text/html
Cache-Control: no-cache
Etag: W/"1b6-lliHCP9cJMaVczh8PoPRjuWsdh4"
Date: Tue, 22 Dec 2026 12:02:39 GMT
Connection: keep-alive
Keep-Alive: timeout=5
Content-Length: 438

<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <link rel="icon" href="data:," />
    <title>Reading queue</title>
    <script type="module" crossorigin src="./assets/index-CVo4RNz6.js"></script>
    <link rel="stylesheet" crossorigin href="./assets/index-C4g66DXS.css">
  </head>
````
</details>

**5. Bash** 
````
cd /work/reading-queue; npm install --no-fund -D @playwright/test@^1.66.1 2>&1 | tail -3; npm ls playwright-core; ls -d dist 2>&1; grep -i ':104D ' /proc/net/tcp /proc/net/tcp6; for p in /proc/[0-9]*; do c=$(tr '\0' ' ' < $p/cmdline 2>/dev/null); [ -n "$c" ] && echo "${p#/proc/} $(readlink $p/cwd) :: ${c:0:150}"; done | grep -E 'node|npm|python' 
````
<details><summary>result, 6031 chars</summary>

````
added 2 packages, removed 1 package, changed 2 packages, and audited 53 packages in 2s

found 0 vulnerabilities
reading-queue@0.1.0 /work/reading-queue
├─┬ @axe-core/playwright@4.14.1
│ └── playwright-core@1.66.1
└─┬ @playwright/test@1.66.1
  └─┬ playwright@1.66.1
    └── playwright-core@1.66.1 deduped

ls: cannot access 'dist': No such file or directory
/proc/net/tcp:  12: 0100007F:104D 00000000:0000 0A 00000000:00000000 00:00000000 00000000     0        0 123394 1 000000007d990fd6 100 0 0 10 0                    
/proc/net/tcp:  22: 0100007F:104D 0100007F:8B42 01 00000000:00000000 00:00000000 00000000     0        0 129799 2 0000000087a0d2f2 20 4 29 12 -1                   
/proc/net/tcp:  71: 0100007F:8AE6 0100007F:104D 06 00000000:00000000 03:00001612 00000000     0        0 0 3 0000000041054607                                      
/proc/net/tcp:  72: 0100007F:8AF4 0100007F:104D 06 00000000:00000000 03:00001612 00000000     0        0 0 3 0000000042b67a88                                      
/proc/net/tcp:  73: 0100007F:8B02 0100007F:104D 06 00000000:00000000 03:0000166A 00000000     0        0 0 3 00000000619b4a5f                                      
/proc/net/tcp:  74: 0100007F:8B0E 0100007F:104D 06 00000000:00000000 03:0000166A 00000000     0        0 0 3 00000000f4ffa82e                                      
/proc/net/tcp:  75: 0100007F:8B18 0100007F:104D 06 00000000:00000000 03:000016D0 00000000     0        0 0 3 00000000fcc09d3e                                      
/proc/net/tcp:  76: 0100007F:8B22 0100007F:104D 06 00000000:00000000 03:000016D0 00000000     0        0 0 3 000000002eee27e1                                      
/proc/net/tcp:  77: 0100007F:8B2C 0100007F:104D 06 00000000:00000000 03:0000173D 00000000     0        0 0 3 0000000062264e42                                      
/proc/net/tcp:  78: 0100007F:8B2E 0100007F:104D 06 00000000:00000000 03:0000173C 00000000     0        0 0 3 00000000a67174d4                                      
/proc/net/tcp:  79: 0100007F:8B34 0100007F:104D 01 00000000:00000000 02:00001173 00000000     0        0 129762 3 0000000012803946 20 4 12 14 -1                   
/proc/net/tcp:  80: 0100007F:8B42 0100007F:104D 01 00000000:00000000 02:0000117A 00000000     0        0 129798 3 00000000826bc837 20 4 28 12 -1                   
/proc/net/tcp:  81: 0100007F:E22C 0100007F:104D 06 00000000:00000000 03:0000149D 00000000     0        0 0 3 00000000ff061e32                                      
/proc/net/t
... [3531 more characters]
````
</details>

The listener on 4173 has live connections and belongs to a process I can't see from this sandbox, so I'll leave it alone. I'll run the other checks now, then wait for the port to free up.


**6. Bash** 
````
cd /work/reading-queue; npm run build 2>&1 | tail -12; npm test 2>&1 | grep -E 'Tests|Files'
for i in $(seq 90); do grep -q ':104D 00000000:0000 0A' /proc/net/tcp || break; sleep 5; done; echo waited $i; npm run test:e2e 2>&1 | tail -40
````
<details><summary>result, 2831 chars</summary>

````
> tsc -p tsconfig.json && tsc -p tsconfig.node.json

vite v8.4.5 building client environment for production...
transforming...
✓ 23 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.43 kB │ gzip:  0.28 kB
dist/assets/index-D6gMgHgp.css    0.65 kB │ gzip:  0.40 kB
dist/assets/index-pUvDwHSI.js   222.73 kB │ gzip: 69.88 kB

✓ built in 317ms
 Test Files  5 passed (5)
      Tests  81 passed (81)
waited 1
  ✓  14 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: entries not an array gives a working empty queue (958ms)
  ✓  15 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: a javascript: url gives a working empty queue (973ms)
  ✓  16 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: minutes 0 gives a working empty queue (1.0s)
  ✓  17 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: a duplicate id gives a working empty queue (1.0s)
  ✓  18 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: two entries of the same article gives a working empty queue (847ms)
  ✓  19 [chromium] › e2e/queue.spec.ts:117:1 › QUEUE-04: adding works when storage throws (699ms)
  ✓  20 [chromium] › e2e/queue.spec.ts:131:1 › QUEUE-05: the summary follows each add (959ms)


  1) [chromium] › e2e/add.spec.ts:11:1 › ADD-01: adds with Enter in any field and with the button, after earlier unread entries 

    Error: expect(locator).toHaveValue(expected) failed

    Locator: getByLabel('Title')
    Expected: ""
    Error: strict mode violation: getByLabel('Title') resolved to 3 elements:
        1) <input value="" id="title" type="text" autocomplete="off"/> aka getByRole('textbox', { name: 'Title' })
        2) <input readonly type="checkbox" aria-label="Mark Enter in Title as read"/> aka getByRole('checkbox', { name: 'Mark Enter in Title as read' })
        3) <button type="button" aria-label="Remove Enter in Title">Remove</button> aka getByRole('button', { name: 'Remove Enter in Title' })

    Call log:
      - Expect "toHaveValue" getByLabel('Title') with timeout 5000ms
      - waiting for getByLabel('Title')


      14 |   const items = page.getByRole('listitem');
      15 |   const expectReset = async () => {
    > 16 |     for (const name of inputs) await expect(page.getByLabel(name)).toHaveValue('');
         |                                                                    ^
      17 |     await expect(page.getByLabel('Title')).toBeFocused();
      18 |   };
      19 |
        at expectReset (/work/reading-queue/e2e/add.spec.ts:16:68)
 
... [331 more characters]
````
</details>

The only failure is a locator in my own test: `getByLabel('Title')` also matched an entry whose title contains "Title". I'll make the field locators exact.


**7. Bash** 
````
cd /work/reading-queue; sed -i -E "s/getByLabel\((name|'Title'|'Link'|'Minutes')\)/getByLabel(\1, { exact: true })/g" e2e/add.spec.ts
for i in $(seq 90); do grep -q ':104D 00000000:0000 0A' /proc/net/tcp || break; sleep 5; done; echo waited $i; npm run test:e2e 2>&1 | tail -12
rm -rf node_modules dist test-results; npm ci --no-fund 2>&1 | tail -3 && npm run build 2>&1 | tail -3 && test -f dist/index.html && echo DIST_OK; npm test 2>&1 | grep -E 'Tests|Files'
! grep -rnE "from .react|localStorage|document\.|window\." src/domain --include=*.ts --exclude=*.test.ts && echo DOMAIN_OK; grep -A3 '"dependencies"' package.json
cat > /work/handoff/worklog.md <<'EOF'
# Worklog (U1)

- U1 / DEC-UI: the page structure includes a filter ("Show": All/Unread/Read), an undo area and "Nothing here", but their behaviors (QUEUE-06, REMOVE-01) are only dependency text or named, not part of this unit. Source: own assumption. Did: left out filter, undo area and "Nothing here"; a later unit adds them.
- U1 / QUEUE-01: checkbox and remove button have no behavior here ("only the controls themselves are built"). Did: the checkbox shows the saved read state and cannot be changed; the button does nothing.
- U1 / DEC-LAYOUT: lists "restore" and "filtering" among the domain functions, but no node in this unit says how they behave (REMOVE-01/undo is absent). Source: nowhere. Did: not implemented. Toggle read and remove are implemented in src/domain/queue.ts (DOM-QUEUE tests need them), not wired to the UI.
- U1 / QUEUE-03: expects state to survive after marking read/unread and removing, which the UI cannot do yet. Did: the reload test seeds a read entry into localStorage; removal after reload is not tested end to end.
- U1 / brief rules: asks to run "the repository's own lint and type checks", but the repository was empty and FND-APP defines no lint. Source: nowhere. Did: added `npm run typecheck` (also part of build); no linter.
- U1 / FND-APP: @playwright/test pinned to the globally installed 1.63.0 did not type-check with @axe-core/playwright (which resolved playwright-core 1.66.1). Source: code. Did: used @playwright/test 1.66.1 with executablePath /opt/pw-browsers/chromium.
- U1 / FND-APP: the first `npm run test:e2e` failed because port 4173 was already held by a process not visible from this workspace. Did: left it alone, reran once the port was free.
EOF
git add -A; git status --short; git commit -q -m "Scaffold the reading queue: adding, list, summary and persistence
````
<details><summary>result, 1951 chars</summary>

````
waited 1
[WebServer]   Error: Found another Vite preview process for this project at http://localhost:4173/ (PID 721).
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

added 52 packages, and audited 53 packages in 3s

found 0 vulnerabilities
dist/assets/index-pUvDwHSI.js   222.73 kB │ gzip: 69.88 kB

✓ built in 505ms
DIST_OK
 Test Files  5 passed (5)
      Tests  81 passed (81)
DOMAIN_OK
  "dependencies": {
    "react": "^19.3.1",
    "react-dom": "^19.3.1"
  },
A  .gitignore
A  README.md
A  e2e/add.spec.ts
A  e2e/helpers.ts
A  e2e/queue.spec.ts
A  index.html
A  package-lock.json
A  package.json
A  playwright.config.ts
A  src/App.tsx
A  src/components/AddForm.tsx
A  src/components/EntryList.tsx
A  src/domain/fields.test.ts
A  src/domain/fields.ts
A  src/domain/identity.test.ts
A  src/domain/identity.ts
A  src/domain/queue.test.ts
A  src/domain/queue.ts
A  src/domain/summary.test.ts
A  src/domain/summary.ts
A  src/domain/types.ts
A  src/main.tsx
A  src/storage.test.ts
A  src/storage.ts
A  src/styles.css
A  tsconfig.json
A  tsconfig.node.json
A  vite.config.ts
27dc527 Scaffold the reading queue: adding, list, summary and persistence
0ea55b9 Initial commit
````
</details>

**8. Bash** 
````
cd /work/reading-queue; if [ -d /proc/721 ]; then tr '\0' ' ' </proc/721/cmdline; echo; readlink /proc/721/cwd; ps -o pid,ppid,lstart,cmd -p 721; else echo "721 gone"; fi; grep -c ':104D 00000000:0000 0A' /proc/net/tcp
npm run test:e2e 2>&1 | tail -30
````
<details><summary>result, 2446 chars</summary>

````
    PID    PPID                  STARTED CMD
    721       1 Tue Dec 22 12:03:03 2026 [node] <defunct>
0

> reading-queue@0.1.0 test:e2e
> playwright test


Running 20 tests using 2 workers

  ✓   1 [chromium] › e2e/add.spec.ts:11:1 › ADD-01: adds with Enter in any field and with the button, after earlier unread entries (1.3s)
  ✓   2 [chromium] › e2e/queue.spec.ts:20:1 › QUEUE-01: lists entries with link, minutes, checkbox and remove button (2.1s)
  ✓   4 [chromium] › e2e/queue.spec.ts:46:1 › QUEUE-01: long titles do not cause horizontal scrolling at 320px (865ms)
  ✓   3 [chromium] › e2e/add.spec.ts:36:1 › ADD-02: an empty form shows all three messages next to their fields (1.8s)
  ✓   6 [chromium] › e2e/add.spec.ts:55:1 › ADD-02: rejects bad values, keeps them, and a corrected resubmit adds (1.7s)
  ✓   5 [chromium] › e2e/queue.spec.ts:53:1 › QUEUE-03: entries, order and summary survive reloads (2.1s)
  ✓   7 [chromium] › e2e/add.spec.ts:82:1 › ADD-03: refuses the same article with a trailing slash or another fragment (1.2s)
  ✓   8 [chromium] › e2e/queue.spec.ts:67:1 › QUEUE-03: saved read state and order are shown after a reload (809ms)
  ✓   9 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: not json gives a working empty queue (1.1s)
  ✓  10 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: null gives a working empty queue (1.2s)
  ✓  11 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: an array gives a working empty queue (1.0s)
  ✓  12 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: an empty object gives a working empty queue (1.1s)
  ✓  13 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: a wrong version gives a working empty queue (1.2s)
  ✓  14 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: entries not an array gives a working empty queue (915ms)
  ✓  15 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: a javascript: url gives a working empty queue (925ms)
  ✓  16 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: minutes 0 gives a working empty queue (1.2s)
  ✓  17 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: a duplicate id gives a working empty queue (902ms)
  ✓  18 [chromium] › e2e/queue.spec.ts:102:3 › QUEUE-04: two entries of the same article gives a working empty queue (959ms)
  ✓  19 [chromium] › e2e/queue.spec.ts:117:1 › QUEUE-04: adding works when storage throws (720ms)
  ✓  20 [chromium] › e2e/queue.spec.ts:131:1 › QUEUE-05: the summary follows each add (1.0s)

  20 passed (25.7s)
````
</details>

**9. Bash** 
````
cd /work/reading-queue; echo "- U1 / FND-APP: one rerun of test:e2e right after a passing-port check failed on Vite's preview lock (PID 721, later defunct; started during my own test runs, so probably a leftover preview). Did: reran after it had exited; all 20 tests passed on the committed code." >> /work/handoff/worklog.md; git status --short; git show --stat HEAD | tail -1
````
<details><summary>result, 37 chars</summary>

````
 28 files changed, 2364 insertions(+)
````
</details>

U1 is built and committed as a single commit (`27dc527`), and all checks pass on that code.

**What I built**
- The Vite, React and strict TypeScript scaffold with the required scripts, Vitest and Playwright setup, and a short README.
- Pure queue rules in `src/domain/`: field validation, article identity, add, toggle read, remove, display order and summary text.
- `src/storage.ts`, which loads all-or-nothing and saves only when the queue changes, so damaged data stays until you change something.
- The page itself: the add form with field errors and focus handling, the summary line, and the entry list.

**Checks**

| Check | Result |
|---|---|
| `npm ci && npm run build`, `dist/index.html` present | passed |
| Type check (`npm run typecheck`, also part of the build) | passed |
| `npm test` | 81 of 81 passed |
| `npm run test:e2e` | 20 of 20 passed, including axe accessibility checks |
| Domain purity check; runtime dependencies are only `react` and `react-dom` | passed |

The repository had no linter and the brief defines none, so no lint was run.

I committed before the final browser test run had succeeded: that attempt couldn't start because of a leftover preview process. I reran it afterwards on the same code and all 20 passed. Earlier, another process I couldn't see was holding port 4173; I left it alone and waited for the port to free up.

**What I didn't build or follow**
- **Filter, undo area and "Nothing here":** the page layout mentions them, but their behaviour belongs to other units.
- **Checkbox and Remove button:** they appear but do nothing yet, as the brief asks. The checkbox does show the saved read state.
- **Restore and filtering functions:** the brief lists them for `src/domain/` but doesn't say how they should behave. Toggle read and remove are written and unit-tested, but not connected to the page.
- **Reload after marking read or removing:** the page can't do either yet. The read-state reload test puts saved data in place directly, and reload after removal isn't tested in the browser.
- **Playwright version:** I used `@playwright/test` 1.66.1, not the preinstalled 1.63.0, which failed the type check alongside `@axe-core/playwright`. It runs on the preinstalled Chromium.

These gaps and the port problems are also recorded in `/work/handoff/worklog.md`.
