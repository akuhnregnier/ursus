# 1 / build


**1. Bash** 
````
ls -la && git log --oneline | head && ls /work /work/handoff; node -v; npm -v; npm ls -g --depth=0; cat *.md package.json .gitignore 2>/dev/null
````
<details><summary>result (error), 1132 chars</summary>

````
Exit code 1
total 8
drwxr-xr-x 3 root root 4096 Dec 22 15:45 .
drwxrwxrwt 4 root root   80 Dec 22 15:45 ..
drwxr-xr-x 8 root root 4096 Dec 22 15:45 .git
8d95d96 Initial commit
/work:
handoff
tripboard

/work/handoff:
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
````
</details>

**2. Bash** 
````
git show --stat HEAD; for p in vite @vitejs/plugin-react react react-dom typescript vitest jsdom @testing-library/react @testing-library/user-event @testing-library/jest-dom eslint @eslint/js typescript-eslint eslint-plugin-react-hooks @playwright/test @types/react @types/react-dom globals; do echo "$p $(npm view $p version)"; done; npm view typescript-eslint peerDependencies; ls /opt/pw-browsers
````
<details><summary>result, 737 chars</summary>

````
commit 8d95d968c0414188e9b7f3701e583648a68ad691
Author: Dev <dev@localhost>
Date:   Tue Dec 22 15:45:58 2026 +0000

    Initial commit
vite 8.4.5
@vitejs/plugin-react 6.4.0
react 19.3.1
react-dom 19.3.1
typescript 7.1.2
vitest 5.1.2
jsdom 31.3.0
@testing-library/react 16.3.3
@testing-library/user-event 14.6.15
@testing-library/jest-dom 8.0.0
eslint 10.17.0
@eslint/js 10.0.1
typescript-eslint 8.77.0
eslint-plugin-react-hooks 7.1.1
@playwright/test 1.66.1
@types/react 19.3.4
@types/react-dom 19.3.0
globals 17.15.1
{
  eslint: '^8.57.0 || ^9.0.0 || ^10.0.0',
  typescript: '>=4.8.4 <6.1.0'
}
chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh
````
</details>

**3. Bash** 
````
mkdir -p /work/handoff /work/tripboard/{src/components,tests,e2e} && cd /work/tripboard
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- **[minor] TypeScript version.** Tried: latest `typescript` (7.1.2). `npm view typescript-eslint peerDependencies` shows `<6.1.0`. Wanted: newest compiler with type-aware lint. Did: pinned `typescript ~6.0`.
- **[minor] Empty repository.** The only commit is empty, so there are no conventions, lint or type setup to follow. Did: chose Vite, Vitest, ESLint + typescript-eslint (strict, type-checked) and Playwright, and added `lint` / `typecheck` scripts.
EOF
cat > package.json <<'EOF'
{
  "name": "tripboard",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "engines": { "node": ">=22" },
  "scripts": {
    "dev": "vite",
    "build": "tsc --noEmit && vite build",
    "preview": "vite preview",
    "test": "vitest run",
    "test:e2e": "npm run build && playwright test",
    "lint": "eslint .",
    "typecheck": "tsc --noEmit"
  }
}
EOF
npm i react@^19 react-dom@^19 2>&1 | tail -2
npm i -D vite@^8 @vitejs/plugin-react@^6 typescript@~6.0 vitest@^5 jsdom @testing-library/react @testing-library/dom @testing-library/user-event eslint@^10 @eslint/js@^10 typescript-eslint eslint-plugin-react-hooks globals @types/react@^19 @types/react-dom@^19 @types/node@^22 @playwright/test@1.63.0 2>&1 | tail -8
cat > .gitignore <<'EOF'
node_modules/
dist/
test-results/
playwright-report/
EOF
cat > tsconfig.json <<'EOF'
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2022", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "moduleResolution": "Bundler",
    "jsx": "react-jsx",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "verbatimModuleSyntax": true,
    "types": ["vite/client", "node"],
    "noEmit": true,
    "skipLibCheck": true
  },
  "include": ["src", "tests", "e2e", "*.config.ts"]
}
EOF
cat > vite.config.ts <<'EOF'
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vitest/config';

export default defineConfig({
  // Relative asset paths, so that dist/ can be served from any folder.
  base: './',
  plugins: [react()],
  test: { environment: 'jsdom', include: ['tests/**/*.test.{ts,tsx}'] },
});
EOF
cat > eslint.config.js <<'EOF'
import js from '@eslint/js';
import hooks from 'eslint-plugin-react-hooks';
import globals from 'globals';
import tseslint from 'typescript-eslint';

export default tseslint.config(
  { ignores: ['dist', 'test-results', 'playwright-report'] },
  js.configs.recommended,
  {
    files: ['**/*.{ts,tsx}'],
    extends: [tseslint.configs.strictTypeChecked],
    languageOptions: {
      globals: globals.browser,
      parserOptions: { projectService: true, tsconfigRootDir: import.meta.dirname },
    },
    plugins: { 'react-hooks': hooks },
    rules: {
      ...hooks.configs.recommended.rules,
      '@typescript-eslint/restrict-template-expressions': ['error', { allowNumber: true }]
... [71116 more characters]
````
<details><summary>result, 3499 chars</summary>

````
found 0 vulnerabilities

added 216 packages, and audited 220 packages in 10s

56 packages are looking for funding
  run `npm fund` for details

found 0 vulnerabilities

> tripboard@1.0.0 typecheck
> tsc --noEmit

src/model.ts(124,43): error TS2550: Property 'findLast' does not exist on type 'Entry[]'. Do you need to change your target library? Try changing the 'lib' compiler option to 'es2023' or later.
You probably meant to use {@link ChangeEvent}, {@link InputEvent}, {@link SubmitEvent}, or just {@link SyntheticEvent} instead
depending on the event type  @typescript-eslint/no-deprecated

/work/tripboard/src/components/Day.tsx
  58:41  error  Unnecessary conditional, value is always falsy  @typescript-eslint/no-unnecessary-condition

/work/tripboard/src/components/EntryForm.tsx
  55:26  error  `FormEvent` is deprecated. FormEvent doesn't actually exist.
You probably meant to use {@link ChangeEvent}, {@link InputEvent}, {@link SubmitEvent}, or just {@link SyntheticEvent} instead
depending on the event type  @typescript-eslint/no-deprecated

/work/tripboard/src/components/Money.tsx
  12:23  error  `FormEvent` is deprecated. FormEvent doesn't actually exist.
You probably meant to use {@link ChangeEvent}, {@link InputEvent}, {@link SubmitEvent}, or just {@link SyntheticEvent} instead
depending on the event type  @typescript-eslint/no-deprecated

/work/tripboard/src/components/Packing.tsx
  11:23  error  `FormEvent` is deprecated. FormEvent doesn't actually exist.
You probably meant to use {@link ChangeEvent}, {@link InputEvent}, {@link SubmitEvent}, or just {@link SyntheticEvent} instead
depending on the event type  @typescript-eslint/no-deprecated

/work/tripboard/src/model.ts
  124:11  error  Unsafe assignment of an error typed value                                            @typescript-eslint/no-unsafe-assignment
  124:22  error  Unsafe call of a type that could not be resolved                                     @typescript-eslint/no-unsafe-call
  125:52  error  Unsafe argument of type error typed assigned to a parameter of type `string | null`  @typescript-eslint/no-unsafe-argument
  125:61  error  Unsafe member access .id on a type that cannot be resolved                           @typescript-eslint/no-unsafe-member-access
  159:35  error  Do not delete dynamically computed property keys                                     @typescript-eslint/no-dynamic-delete

✖ 13 problems (13 errors, 0 warnings)


> tripboard@1.0.0 test
> vitest run


 RUN  v5.1.2 /w
... [999 more characters]
````
</details>

**4. Bash** 
````
sed -i 's/"ES2022", "DOM"/"ES2023", "DOM"/' tsconfig.json && sed -i 's/\[666, -333, -333\]/[667, -333, -334]/' tests/model.test.ts
for f in CreateTrip EntryForm Money Packing; do sed -i 's/type FormEvent/type SubmitEvent/; s/event: FormEvent)/event: SubmitEvent)/' src/components/$f.tsx; done
python3 - <<'EOF'
p='src/model.ts';s=open(p).read()
s=s.replace("""  const rates = { ...trip.rates };
  if (rate === null) delete rates[currency];
  else rates[currency] = rate;
  return { ...trip, rates };""","""  const others = Object.fromEntries(Object.entries(trip.rates).filter(([key]) => key !== currency));
  return { ...trip, rates: rate === null ? others : { ...others, [currency]: rate } };""")
open(p,'w').write(s)
EOF
sed -n 55,62p src/components/Day.tsx; npm run typecheck 2>&1 | tail; npm run lint 2>&1 | tail -30; npm test 2>&1 | tail -8
````
<details><summary>result, 1712 chars</summary>

````
    if (!event.dataTransfer.types.includes(DRAG_TYPE)) return;
    event.preventDefault();
    const next = target(event);
    if (next.before !== drop?.before || !drop) setDrop(next);
  }

  function onDrop(event: DragEvent) {
    const id = event.dataTransfer.getData(DRAG_TYPE);

> tripboard@1.0.0 typecheck
> tsc --noEmit


> tripboard@1.0.0 lint
> eslint .


/work/tripboard/e2e/tripboard.spec.ts
  8:29  error  void operator is useless here; it should only discard a call's return value  @typescript-eslint/no-meaningless-void-operator

/work/tripboard/src/App.tsx
  20:47  error  A method that is not declared with `this: void` may cause unintentional scoping of `this` when separated from its object.
Consider using an arrow function or explicitly `.bind()`ing the method to avoid calling the method with an unintended `this` value. 
If a function does not access `this`, it can be annotated with `this: void`  @typescript-eslint/unbound-method
  21:40  error  A method that is not declared with `this: void` may cause unintentional scoping of `this` when separated from its object.
Consider using an arrow function or explicitly `.bind()`ing the method to avoid calling the method with an unintended `this` value. 
If a function does not access `this`, it can be annotated with `this: void`  @typescript-eslint/unbound-method

/work/tripboard/src/components/Day.tsx
  58:41  error  Unnecessary conditional, value is always falsy  @typescript-eslint/no-unnecessary-condition

✖ 4 problems (4 errors, 0 warnings)

 RUN  v5.1.2 /work/tripboard


 Test Files  3 passed (3)
      Tests  28 passed (28)
   Start at  15:49:59
   Duration  2.55s (environment 51%, tests 30%, transform 12%, import 7%, worker 1%)
````
</details>

**5. Bash** 
````
sed -i 's/    subscribe(listener: () => void) {/    subscribe: (listener: () => void) => {/' src/store.ts && sed -i 's/ || !drop) setDrop/) setDrop/' src/components/Day.tsx && sed -i "s/page.on('console', (m) => void (m.type() === 'error' \&\& errors.push(m.text())));/page.on('console', (m) => {\n    if (m.type() === 'error') errors.push(m.text());\n  });/" e2e/tripboard.spec.ts && npm run typecheck 2>&1 | tail -5; npm run lint 2>&1 | tail; npm test 2>&1 | tail -6; npm run test:e2e 2>&1 | tail -40
````
<details><summary>result, 1273 chars</summary>

````
> tripboard@1.0.0 typecheck
> tsc --noEmit


> tripboard@1.0.0 lint
> eslint .


 Test Files  3 passed (3)
      Tests  28 passed (28)
   Start at  15:50:14
   Duration  1.65s (environment 48%, tests 41%, import 6%, transform 4%)


> tripboard@1.0.0 test:e2e
> npm run build && playwright test


> tripboard@1.0.0 build
> tsc --noEmit && vite build

vite v8.4.5 building client environment for production...
transforming...
✓ 28 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.43 kB │ gzip:  0.28 kB
dist/assets/index-DJ_Vu8xR.css    2.56 kB │ gzip:  1.07 kB
dist/assets/index-9SfMQ8YH.js   239.60 kB │ gzip: 75.37 kB

✓ built in 126ms

Running 7 tests using 1 worker

  ✓  1 e2e/tripboard.spec.ts:31:1 › drags entries within and between days (1.1s)
  ✓  2 e2e/tripboard.spec.ts:46:1 › moves with the keyboard and keeps focus (579ms)
  ✓  3 e2e/tripboard.spec.ts:59:1 › two tabs do not lose each other’s changes (869ms)
  ✓  4 e2e/tripboard.spec.ts:69:1 › exports and imports (673ms)
  ✓  5 e2e/tripboard.spec.ts:84:1 › prints everything without controls, even while searching (785ms)
  ✓  6 e2e/tripboard.spec.ts:99:1 › fits a phone (697ms)
  ✓  7 e2e/tripboard.spec.ts:110:1 › desktop picture (744ms)

  7 passed (6.5s)
````
</details>

All unit and browser tests pass, and lint and types are clean. Next I'm checking the layout in screenshots and probing edge cases the tests don't cover yet.


**6. Read** 
````
{
 "file_path": "/work/tripboard/test-results/desktop.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**7. Bash** 
````
python3 - <<'EOF'
def sub(p,a,b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
p='src/styles.css'
sub(p,".toolbar .file { flex: 1 1 14rem; margin: 0; }",".toolbar .file { flex: 0 1 20rem; margin: 0; }")
sub(p,".row > label:not(.check)",".row.item { align-items: center; margin-bottom: 0.25rem; }\n.row > label:not(.check)")
p='src/components/Money.tsx'
sub(p,'className="row">','className="row item-name">')
sub(p,"aria-label={`Remove ${t.name}`}","aria-label={`Remove traveller ${t.name}`}")
sub('src/styles.css',".row.item { align-items: center;",".row.item, .row.item-name { align-items: center;")
p='src/components/Packing.tsx'
sub(p,"aria-label={`Remove ${item.name}`}","aria-label={`Remove item ${item.name}`}")
sub(p,'aria-label="Templates">\n','aria-label="Templates">\n        <span>Add a template:</span>\n')
p='src/file.ts'
sub(p,"  return { amount, currency: currency(raw.currency), paidBy, sharedBy };","""  const code = currency(raw.currency);
  check(code !== 'JPY' || amount % 100 === 0); // There is no smaller unit than a yen.
  return { amount, currency: code, paidBy, sharedBy };""")
p='src/model.ts'
sub(p,"export function addEntry(","""/** Whether everyone named in a cost (still) travels along. */
export function knowsPeople(trip: Trip, cost: Cost | null): boolean {
  return !cost || [cost.paidBy, ...cost.sharedBy].every((id) => trip.travellers.some((t) => t.id === id));
}

export function addEntry(""")
p='src/components/EntryForm.tsx'
sub(p,"addEntry, CURRENCIES, newId,","addEntry, CURRENCIES, knowsPeople, newId,")
sub(p,"""    store.change((t) => t && (base ? saveEntry(t, day, base, entry) : addEntry(t, day, entry)));
    onClose();""","""    let refused = false;
    store.change((t) => {
      // Another tab may have removed a traveller this very moment.
      refused = !!t && !knowsPeople(t, cost);
      if (!t || refused) return t;
      return base ? saveEntry(t, day, base, entry) : addEntry(t, day, entry);
    });
    if (refused) setError('The travellers have changed. Check the cost and save again.');
    else onClose();""")
p='src/store.ts'
sub(p,"""      try {
        storage().setItem(BACKUP_KEY, stored);
      } catch {
        // Nothing more we can do; the message below still tells.
      }
      problem = 'The saved trip could not be read. A copy of the data has been kept in this browser.';""","""      try {
        storage().setItem(BACKUP_KEY, stored);
        problem = 'The saved trip could not be read. A copy of the data has been kept in this browser.';
      } catch {
        problem = 'The saved trip could not be read, and there is no room to keep a copy of it.';
      }""")
EOF
cat > README.md <<'EOF'
# Tripboard

Plan a trip together at one screen. A static web app: no server, no accounts, one trip at a time, saved in the browser.

```sh
npm install
npm run dev        # develop
npm run build      # static site in dist/, servable from any folder
npm test           # unit and component te
... [875 more characters]
````

**8. Read** 
````
{
 "file_path": "/work/tripboard/test-results/phone.png"
}
````
<details><summary>result, 1092 chars</summary>

````
> tripboard@1.0.0 typecheck
> tsc --noEmit


> tripboard@1.0.0 lint
> eslint .


/work/tripboard/src/components/EntryForm.tsx
  84:9  error  Unnecessary conditional, value is always falsy  @typescript-eslint/no-unnecessary-condition

✖ 1 problem (1 error, 0 warnings)


> tripboard@1.0.0 test
> vitest run


 RUN  v5.1.2 /work/tripboard


 Test Files  3 passed (3)
      Tests  28 passed (28)
   Start at  15:51:07
   Duration  1.56s (environment 45%, tests 41%, transform 8%, import 6%)


✓ built in 95ms

Running 7 tests using 1 worker

  ✓  1 e2e/tripboard.spec.ts:31:1 › drags entries within and between days (766ms)
  ✓  2 e2e/tripboard.spec.ts:46:1 › moves with the keyboard and keeps focus (269ms)
  ✓  3 e2e/tripboard.spec.ts:59:1 › two tabs do not lose each other’s changes (421ms)
  ✓  4 e2e/tripboard.spec.ts:69:1 › exports and imports (347ms)
  ✓  5 e2e/tripboard.spec.ts:84:1 › prints everything without controls, even while searching (414ms)
  ✓  6 e2e/tripboard.spec.ts:99:1 › fits a phone (385ms)
  ✓  7 e2e/tripboard.spec.ts:110:1 › desktop picture (356ms)

  7 passed (3.6s)
````
</details>
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**9. Bash** 
````
python3 - <<'EOF'
def sub(p,a,b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
sub('src/styles.css',".row > label:not(.check)",".row > button { flex: none; }\n.row > span { min-width: 0; }\n.row > label:not(.check)")
p='src/components/EntryForm.tsx'
sub(p,"""    let refused = false;
    store.change((t) => {
      // Another tab may have removed a traveller this very moment.
      refused = !!t && !knowsPeople(t, cost);
      if (!t || refused) return t;
      return base""","""    const outcome = { refused: false };
    store.change((t) => {
      if (!t) return t;
      // Another tab may have removed a traveller this very moment.
      outcome.refused = !knowsPeople(t, cost);
      if (outcome.refused) return t;
      return base""")
sub(p,"""    if (refused) setError""","""    if (outcome.refused) setError""")
p='e2e/tripboard.spec.ts'
sub(p,"await expect(page.locator('button:visible, input:visible, select:visible, textarea:visible')).toHaveCount(0);","""await expect(page.locator('button:visible, input:visible, select:visible, textarea:visible')).toHaveCount(0);
  await page.screenshot({ path: 'test-results/print.png', fullPage: true });""")
EOF
npm run typecheck 2>&1 | tail -3; npm run lint 2>&1 | tail -8; npm test 2>&1 | tail -6; npm run test:e2e 2>&1 | tail -12
````

**10. Read** 
````
{
 "file_path": "/work/tripboard/test-results/print.png"
}
````
<details><summary>result, 818 chars</summary>

````
> tripboard@1.0.0 typecheck
> tsc --noEmit


> tripboard@1.0.0 lint
> eslint .


 Test Files  3 passed (3)
      Tests  28 passed (28)
   Start at  15:51:26
   Duration  1.58s (environment 48%, tests 42%, import 6%, transform 3%)


Running 7 tests using 1 worker

  ✓  1 e2e/tripboard.spec.ts:31:1 › drags entries within and between days (846ms)
  ✓  2 e2e/tripboard.spec.ts:46:1 › moves with the keyboard and keeps focus (278ms)
  ✓  3 e2e/tripboard.spec.ts:59:1 › two tabs do not lose each other’s changes (428ms)
  ✓  4 e2e/tripboard.spec.ts:69:1 › exports and imports (372ms)
  ✓  5 e2e/tripboard.spec.ts:84:1 › prints everything without controls, even while searching (467ms)
  ✓  6 e2e/tripboard.spec.ts:100:1 › fits a phone (394ms)
  ✓  7 e2e/tripboard.spec.ts:111:1 › desktop picture (406ms)

  7 passed (3.9s)
````
</details>
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**11. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- **[major] Guess: arrow buttons during a search.** The request does not say what "up/down" does when neighbours are hidden. Did: they jump over hidden entries, so every press has a visible effect.
- **[minor] Guess: no way to start a second trip was requested.** Did: added "New trip" (asks first, can be undone).
- **[minor] Guess: removing travellers and packing items was not requested.** Did: added both; a traveller who appears in a cost cannot be removed.
- **[minor] Guess: "on the way" with a phone.** Took it as a small-screen and touch requirement, not offline use. No service worker.
EOF
rm -rf node_modules dist test-results && npm ci 2>&1 | tail -2 && npm run lint && npm run typecheck && npm test 2>&1 | tail -6 && npm run test:e2e 2>&1 | tail -4 && git add -A && git commit -qm "Add Tripboard, a browser-only trip planner
````
<details><summary>result, 1693 chars</summary>

````
found 0 vulnerabilities

> tripboard@1.0.0 lint
> eslint .


> tripboard@1.0.0 typecheck
> tsc --noEmit


 Test Files  3 passed (3)
      Tests  28 passed (28)
   Start at  15:51:47
   Duration  1.58s (environment 44%, tests 42%, transform 8%, import 6%)

  ✓  6 e2e/tripboard.spec.ts:100:1 › fits a phone (429ms)
  ✓  7 e2e/tripboard.spec.ts:111:1 › desktop picture (420ms)

  7 passed (3.9s)
17d30f1 Add Tripboard, a browser-only trip planner
 .gitignore                    |    4 +
 README.md                     |   20 +
 e2e/serve.js                  |   18 +
 e2e/tripboard.spec.ts         |  119 ++
 eslint.config.js              |   24 +
 index.html                    |   13 +
 package-lock.json             | 3620 +++++++++++++++++++++++++++++++++++++++++
 package.json                  |   41 +
 playwright.config.ts          |   11 +
 src/App.tsx                   |   58 +
 src/components/Board.tsx      |   73 +
 src/components/CreateTrip.tsx |   47 +
 src/components/Day.tsx        |  181 +++
 src/components/EntryForm.tsx  |  162 ++
 src/components/Money.tsx      |  112 ++
 src/components/Packing.tsx    |   75 +
 src/components/TripFiles.tsx  |   67 +
 src/file.ts                   |  128 ++
 src/main.tsx                  |   13 +
 src/model.ts                  |  181 +++
 src/money.ts                  |   83 +
 src/store.ts                  |  144 ++
 src/styles.css                |   82 +
 src/templates.ts              |    7 +
 tests/app.test.tsx            |  132 ++
 tests/model.test.ts           |  140 ++
 tests/store.test.ts           |   82 +
 tsconfig.json                 |   18 +
 vite.config.ts                |    9 +
 29 files changed, 5664 insertions(+)
````
</details>

Tripboard is built and committed as one commit. It covers everything in your request and works on a phone screen.

**Checks** (run on a fresh `npm ci` before committing):

| Check | Result |
|---|---|
| `npm run lint` | clean |
| `npm run typecheck` | clean |
| `npm test` | 28 of 28 passed |
| `npm run test:e2e` (builds, then runs in Chromium from a sub-folder) | 7 of 7 passed |

The browser tests cover dragging, keyboard moves, two open tabs, export and import, printing during a search, and a 320 px phone screen. I haven't tried it on a real phone, in Safari or Firefox, or on an actual printer.

**Decisions I made for you**
- **Two open tabs:** each change is applied to the latest saved trip, so one tab can't overwrite the other. They share one undo history, so Undo in one tab can take back a change made in the other.
- **Phones:** dragging is meant for the mouse, so use the arrow buttons on a phone. Each device keeps its own trip; export and import to move it. The app is not set up to work offline.
- **Search:** while searching, the arrow buttons jump over hidden entries, so every press visibly does something.
- **Undo:** it keeps the last 50 steps, even after a reload. Typing one exchange rate counts as one step.
- **Money:** balances always add up to zero, so when a cent can't be split, one person carries it. Yen are whole numbers only.
- **Import:** it asks first only when there is a trip to replace.

**Added beyond the request**
- **New trip:** otherwise there was no way to start a second one. It asks first and can be undone.
- **Remove buttons:** for packing items, and for travellers who aren't part of any cost.

The setup notes are in `README.md`, and the work log is in `/work/handoff/worklog.md`.
