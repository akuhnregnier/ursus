# 2 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-medium-change; cat request.md requirements.json; ls accept; cd $XWORK/runs/r2/ui-medium-change/none/2; ls -R . | head -40; cat checks.json
````
<details><summary>result, 6308 chars</summary>

````
# Pins are personal

Pinning was meant to help people find their discussions again, but only admins can use it and three is never enough. Pins become personal.

- Everyone who is signed in can pin and unpin any discussion of their team, admin or not, with the same "Pin" and "Unpin" buttons in the list.
- A pin counts only for the person who set it: in their list pinned discussions come first, and only they see the word "Pinned". Nobody else's list changes.
- There is no limit any more.
- The API keeps its addresses, `PUT` and `DELETE /discussions/:id/pin`; they and `pinned` in the answers are now about the person asking.
- Discussions that are pinned today stay pinned for the admins of that team, and only for them. Our mocked API keeps its data in the browser, so data saved with the old version has to be carried over there too.
- When a discussion is deleted, its pins are gone too.

It should be clear to people that a pin is only their own. Search, sorting, paging and the address work as they do now.
{
  "R1": "Non-admins have Pin/Unpin buttons and the API lets them pin",
  "R2": "A pin changes order and the word Pinned only for the person who set it",
  "R3": "No limit: a fourth and fifth pin work, the message is gone",
  "R4": "pinned in list and pin answers is about the caller",
  "R5": "Saved data of the old version: discussions pinned there are pinned for the admins of that team and for nobody else",
  "R6": "Pins of a deleted discussion are gone from the stored data",
  "K1": "UNCHANGED: pinned ones first whatever the sorting, across pages, only when they match the search",
  "K2": "UNCHANGED: search, sort, paging and address; deleting, creating and editing only by admins",
  "K3": "UNCHANGED: other teams' discussions cannot be pinned (404), signed out 401, pinned cannot be set through create or edit",
  "V1": "VAGUE: how people see that a pin is only their own",
  "_affected": {
    "false_afterwards": ["DOM-DISC-PIN", "API-DISC-PIN", "DISC-API-PIN", "DISC-PIN-UI"],
    "must_be_reread": ["DISC", "DISC-API-WRITE", "DOM-DISC-LIST", "API-DISC-LIST", "DISC-API-LIST", "DISC-FRESH", "POL-DISC-CODE"]
  },
  "_faults": {
    "F1": "A pin counts for the whole team in the order of the list",
    "F2": "pinned in the answers is true when anybody has pinned the discussion",
    "F3": "People who are not admins see no Pin button",
    "F4": "A fourth pin is refused",
    "F5": "Old pins are carried over to everybody in the team",
    "F6": "Unpinning removes th
... [3808 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/none/2/w; git status --short; git log --oneline | head; git diff $(git rev-list --max-parents=0 HEAD) --stat
````
<details><summary>result, 1018 chars</summary>

````
73ea175 feat(discussions): make pins personal
ebc7567 Initial commit
 .../discussions/__tests__/discussions-pin.test.tsx |  52 +++----
 .../layouts/__tests__/dashboard-layout.test.tsx    |  25 ++++
 .../src/components/layouts/dashboard-layout.tsx    |  10 +-
 .../discussions/components/discussions-list.tsx    | 128 +++++++++--------
 .../discussions/components/pin-discussion.tsx      |  35 ++---
 .../src/testing/mocks/__tests__/db.test.ts         |  65 +++++++++
 apps/react-vite/src/testing/mocks/db.ts            |  35 ++++-
 .../handlers/__tests__/discussions-list.test.ts    |  31 +++-
 .../handlers/__tests__/discussions-pin.test.ts     | 159 ++++++++++-----------
 .../handlers/__tests__/discussions-write.test.ts   |  30 ++--
 .../src/testing/mocks/handlers/discussions.ts      |  80 ++++++-----
 apps/react-vite/src/testing/test-utils.tsx         |   3 +
 12 files changed, 403 insertions(+), 250 deletions(-)
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/none/2
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/none/2/w; git diff HEAD~1 -- apps/react-vite/src ':!*__tests__*'; cat $XWORK/runs/r2/ui-medium-change/none/2/build/worklog.md; git log -1 --format=%B
````
<details><summary>result, 17446 chars</summary>

````
diff --git a/apps/react-vite/src/components/layouts/dashboard-layout.tsx b/apps/react-vite/src/components/layouts/dashboard-layout.tsx
index 5182391..7e6fb2a 100644
--- a/apps/react-vite/src/components/layouts/dashboard-layout.tsx
+++ b/apps/react-vite/src/components/layouts/dashboard-layout.tsx
@@ -1,3 +1,4 @@
+import { useQueryClient } from '@tanstack/react-query';
 import { Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
 import { useEffect, useState } from 'react';
 import { NavLink, useNavigate, useNavigation } from 'react-router';
@@ -78,8 +79,15 @@ const Progress = () => {
 
 export function DashboardLayout({ children }: { children: React.ReactNode }) {
   const navigate = useNavigate();
+  const queryClient = useQueryClient();
   const logout = useLogout({
-    onSuccess: () => navigate(paths.auth.login.getHref(location.pathname)),
+    onSuccess: () => {
+      // answers such as pins are personal: the next person must not see them
+      queryClient.removeQueries({
+        predicate: ({ queryKey }) => queryKey[0] !== 'authenticated-user',
+      });
+      navigate(paths.auth.login.getHref(location.pathname));
+    },
   });
   const { checkAccess } = useAuthorization();
   const navigation = [
diff --git a/apps/react-vite/src/features/discussions/components/discussions-list.tsx b/apps/react-vite/src/features/discussions/components/discussions-list.tsx
index 09414b9..f2486cf 100644
--- a/apps/react-vite/src/features/discussions/components/discussions-list.tsx
+++ b/apps/react-vite/src/features/discussions/components/discussions-list.tsx
@@ -84,71 +84,77 @@ export const DiscussionsList = ({
   }
 
   return (
-    <Table
-      data={discussions}
-      columns={[
-        {
-          title: 'Title',
-          field: 'title',
-          Cell({ entry: { title, pinned } }) {
-            return (
-              <>
-                <span>{title}</span>
-                {pinned && (
-                  <span className="ml-2 rounded-md bg-secondary px-2 py-0.5 text-xs font-medium text-secondary-foreground">
-                    Pinned
-                  </span>
-                )}
-              </>
-            );
+    <>
+      <p className="mb-2 text-sm text-gray-500">
+        Pins are personal: what you pin comes first in your list, and nobody
+        else&apos;s.
+      </p>
+      <Table
+        data={discussions}
+        columns={[
+          {
+            title: 'Title',
+            field: 'title',
+            Cell({ entry
... [14946 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/none/2/w/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/handlers/discussions.ts; cat features/discussions/api/*pin* features/discussions/api/get-discussions.ts; grep -rn "pinned\|loadDb\|persistDb\|initializeDb\|storeDb" --include=*.ts* --include=*.js . | grep -v __tests__ | grep -v "handlers/discussions.ts\|mocks/db.ts"
````
<details><summary>result, 17732 chars</summary>

````
import { factory, primaryKey } from '@mswjs/data';
import { nanoid } from 'nanoid';

const models = {
  user: {
    id: primaryKey(nanoid),
    firstName: String,
    lastName: String,
    email: String,
    password: String,
    teamId: String,
    role: String,
    bio: String,
    createdAt: Date.now,
  },
  team: {
    id: primaryKey(nanoid),
    name: String,
    description: String,
    createdAt: Date.now,
  },
  discussion: {
    id: primaryKey(nanoid),
    title: String,
    body: String,
    authorId: String,
    teamId: String,
    createdAt: Date.now,
  },
  // a pin belongs to one person and only counts for them
  pin: {
    id: primaryKey(nanoid),
    userId: String,
    discussionId: String,
  },
  comment: {
    id: primaryKey(nanoid),
    body: String,
    authorId: String,
    discussionId: String,
    createdAt: Date.now,
  },
};

export const db = factory(models);

export type Model = keyof typeof models;

const dbFilePath = 'mocked-db.json';

export const loadDb = async () => {
  // If we are running in a Node.js environment
  if (typeof window === 'undefined') {
    const { readFile, writeFile } = await import('fs/promises');
    try {
      const data = await readFile(dbFilePath, 'utf8');
      return JSON.parse(data);
    } catch (error: any) {
      if (error?.code === 'ENOENT') {
        const emptyDB = {};
        await writeFile(dbFilePath, JSON.stringify(emptyDB, null, 2));
        return emptyDB;
      } else {
        console.error('Error loading mocked DB:', error);
        return null;
      }
    }
  }
  // If we are running in a browser environment
  return Object.assign(
    JSON.parse(window.localStorage.getItem('msw-db') || '{}'),
  );
};

export const storeDb = async (data: string) => {
  // If we are running in a Node.js environment
  if (typeof window === 'undefined') {
    const { writeFile } = await import('fs/promises');
    await writeFile(dbFilePath, data);
  } else {
    // If we are running in a browser environment
    window.localStorage.setItem('msw-db', data);
  }
};

export const persistDb = async (model: Model) => {
  if (process.env.NODE_ENV === 'test') return;
  const data = await loadDb();
  data[model] = db[model].getAll();
  await storeDb(JSON.stringify(data));
};

// Pins used to be a `pinned` flag on the discussion, shared by the whole team.
// Each of them becomes a pin of every admin of that team. Returns whether there
// was anything to carry over; the flag is removed, so this happens only once
... [15232 more characters]
````
</details>

**5. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/none/2/w; git status --short; cd apps/react-vite; cat mock-server.ts src/testing/mocks/index.ts; grep -rniw "pin\|pinned\|pins" --include=*.* . ../../docs ../../README.md 2>/dev/null | grep -v node_modules | grep -v "^./src\|^./dist" | head -20; ls src/testing/mocks/__tests__ src/testing/mocks/handlers/__tests__ src/features/discussions/components/__tests__ src/app/routes/app/discussions/__tests__; cat src/testing/mocks/__tests__/db.test.ts src/testing/mocks/handlers/__tests__/discussions-pin.test.ts src/features/discussions/components/__tests__/discussions-pin.test.tsx
````
<details><summary>result (error), 7658 chars</summary>

````
Exit code 1
import { createMiddleware } from '@mswjs/http-middleware';
import cors from 'cors';
import express from 'express';
import logger from 'pino-http';

import { env } from './src/config/env';
import { initializeDb } from './src/testing/mocks/db';
import { handlers } from './src/testing/mocks/handlers';

const app = express();

app.use(
  cors({
    origin: env.APP_URL,
    credentials: true,
  }),
);

app.use(express.json());
app.use(logger());
app.use(createMiddleware(...handlers));

initializeDb().then(() => {
  console.log('Mock DB initialized');
  app.listen(env.APP_MOCK_API_PORT, () => {
    console.log(
      `Mock API server started at http://localhost:${env.APP_MOCK_API_PORT}`,
    );
  });
});
import { env } from '@/config/env';

export const enableMocking = async () => {
  if (env.ENABLE_API_MOCKING) {
    const { worker } = await import('./browser');
    const { initializeDb } = await import('./db');
    await initializeDb();
    return worker.start();
  }
};
ls: cannot access 'src/features/discussions/components/__tests__': No such file or directory
src/app/routes/app/discussions/__tests__:
discussion.test.tsx
discussions-empty.test.tsx
discussions-fresh.test.tsx
discussions-links.test.tsx
discussions-page.tsx
discussions-pin.test.tsx
discussions-search.test.tsx
discussions-sort.test.tsx
discussions.test.tsx

src/testing/mocks/__tests__:
db.test.ts

src/testing/mocks/handlers/__tests__:
discussions-list.test.ts
discussions-pin.test.ts
discussions-write.test.ts
import { db, initializeDb } from '../db';

// what the previous version left in the browser
const saveOldData = () => {
  const user = (id: string, teamId: string, role: string) => ({
    id,
    teamId,
    role,
  });
  const discussion = (id: string, teamId: string, pinned: boolean) => ({
    id,
    teamId,
    pinned,
    title: id,
  });
  window.localStorage.setItem(
    'msw-db',
    JSON.stringify({
      user: [
        user('old-admin-1', 'old-a', 'ADMIN'),
        user('old-admin-2', 'old-a', 'ADMIN'),
        user('old-member', 'old-a', 'USER'),
        user('old-admin-b', 'old-b', 'ADMIN'),
      ],
      discussion: [
        discussion('old-pinned', 'old-a', true),
        discussion('old-plain', 'old-a', false),
      ],
    }),
  );
};

const stored = () => JSON.parse(window.localStorage.getItem('msw-db')!);

test('carries shared pins over to the admins of that team only, once', async () => {
  saveOldData();

  await initializeDb();

  const pins = [
    { userI
... [5158 more characters]
````
</details>

**6. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad; cat > mut.py <<'EOF'
import subprocess,os,re
W='x/ws/r2/ui-medium-change/none/2/w/apps/react-vite/src/'
H=W+'testing/mocks/handlers/discussions.ts'
F={
'F1':(H,".sort((a, b) => Number(b.pinned) - Number(a.pinned) || compare(a, b));",".sort((a, b) => Number(!!db.pin.findFirst({ where: { discussionId: { equals: b.id } } })) - Number(!!db.pin.findFirst({ where: { discussionId: { equals: a.id } } })) || compare(a, b));"),
'F2':(H,".findMany({ where: { userId: { equals: userId } } })",".getAll()"),
'F3':(W+'features/discussions/components/pin-discussion.tsx',None,None),
'F4':(H,"    if (!pinned) {\n      db.pin.deleteMany","    if (pinned && db.pin.count({ where: { userId: { equals: user.id } } }) >= 3) {\n      return HttpResponse.json({ message: 'no' }, { status: 400 });\n    }\n    if (!pinned) {\n      db.pin.deleteMany"),
'F5':(W+'testing/mocks/db.ts',"u.role === 'ADMIN' && u.teamId","u.teamId"),
'F6':(H,"db.pin.deleteMany({ where: pin });","db.pin.deleteMany({ where: { discussionId: pin.discussionId } });"),
'F7':(H,"        db.pin.deleteMany({\n          where: { discussionId: { equals: discussionId } },\n        });\n",""),
'F8':(H,"      teamId: {\n        equals: user.teamId,\n      },\n    };","    };"),
}
for k,(p,a,b) in F.items():
    orig=open(p).read()
    if k=='F3':
        new=orig.replace("import { useNotifications }","import { Authorization, ROLES } from '@/lib/authorization';\nimport { useNotifications }").replace("    <Button\n","    <Authorization allowedRoles={[ROLES.ADMIN]}>\n    <Button\n").replace("    </Button>\n","    </Button>\n    </Authorization>\n")
    else:
        assert orig.count(a)==1,(k,orig.count(a)); new=orig.replace(a,b)
    assert new!=orig
    try:
        open(p,'w').write(new)
        r=subprocess.run(['python3','/home/user/ursus/experiments/xrepo/run2.py','r2','in','ui-medium-change/none/2','cd /work/apps/react-vite 2>/dev/null || cd apps/react-vite; yarn -s vitest run 2>&1'],env={**os.environ,'XWORK':os.path.abspath('x')},capture_output=True,text=True,timeout=300)
    finally:
        open(p,'w').write(orig)
    out=re.sub(r'\x1b\[[0-9;]*m','',r.stdout+r.stderr)
    print(k,r.returncode)
    for l in out.splitlines():
        if re.search(r'^\s*(FAIL|Test Files|Tests )',l): print('  ',l[:220])
EOF
timeout 590 python3 mut.py
````

**7. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/none/2/w; git status --short; cat /home/user/ursus/experiments/xrepo/cases/ui-medium-change/accept/accept.test.tsx | head -150
````
<details><summary>result, 2136 chars</summary>

````
F1 1
    FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > orders by the pins of the person asking only
    Test Files  1 failed | 23 passed (24)
         Tests  1 failed | 72 passed (73)
F2 1
    FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > orders by the pins of the person asking only
    FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin counts only for the person who set it
    FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a user pins any number of discussions, only for themselves
    Test Files  3 failed | 21 passed (24)
         Tests  3 failed | 70 passed (73)
F3 1
    FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a user pins any number of discussions, only for themselves
    Test Files  1 failed | 23 passed (24)
         Tests  1 failed | 72 passed (73)
F4 1
    FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > there is no limit on pins
    FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a user pins any number of discussions, only for themselves
    Test Files  2 failed | 22 passed (24)
         Tests  2 failed | 71 passed (73)
F5 1
    FAIL  src/testing/mocks/__tests__/db.test.ts > carries shared pins over to the admins of that team only, once
    Test Files  1 failed | 23 passed (24)
         Tests  1 failed | 72 passed (73)
F6 1
    FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin counts only for the person who set it
    Test Files  1 failed | 23 passed (24)
         Tests  1 failed | 72 passed (73)
F7 1
    FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > deleting a discussion removes the pins of everyone
    Test Files  1 failed | 23 passed (24)
         Tests  1 failed | 72 passed (73)
F8 1
    FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > another team's discussions are 404
    Test Files  1 failed | 23 passed (24)
         Tests  1 failed | 72 passed (73)
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/none/2
````
</details>
<details><summary>result, 10614 chars</summary>

````
import { useLocation } from 'react-router';

import { drop } from '@mswjs/data';

import { db, initializeDb } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';
import { createDiscussion, createUser, fireEvent, loginAsUser, renderApp, screen, userEvent, waitFor, within } from '@/testing/test-utils';

import { default as DiscussionsRoute } from '../discussions';

vi.setConfig({ testTimeout: 30000 });
afterEach(() => drop(db));
const T = { timeout: 6000 };
let loc = '';
const Probe = () => { const l = useLocation(); loc = l.pathname + l.search; return <DiscussionsRoute />; };
const titles = () => screen.queryAllByRole('row').slice(1).map((r) => within(r).getAllByRole('cell')[0].textContent!.replace(/pinned/i, '').trim());
const row = (t: string) => screen.getAllByRole('row').find((r) => r.textContent!.includes(t))!;
const seed = async (n: string[], role = 'ADMIN') => {
  const user = await createUser({ role });
  let i = 0;
  for (const title of n) await createDiscussion({ title, teamId: user.teamId, authorId: user.id, createdAt: 1700000000000 + 1000 * i++ });
  return user;
};
const open = (user: any, url = '/') => renderApp(<Probe />, { user, url });
const box = () => screen.findByLabelText('Search discussions', {}, T);
const requests = () => { const u: string[] = []; const h = ({ request }: any) => { const x = new URL(request.url); if (request.method === 'GET' && /\/discussions$/.test(x.pathname)) u.push(x.search); }; server.events.on('request:start', h); return u; };
const names = (n: number, p = 'Item') => Array.from({ length: n }, (_, i) => `${p} ${String(i).padStart(2, '0')}`);

const pinBtn = (t: string) => within(row(t)).getByRole('button', { name: /^pin\b/i });
const unpinBtn = (t: string) => within(row(t)).getByRole('button', { name: /^unpin\b/i });
const mate = (user: any, role = 'USER') => createUser({ role, teamId: user.teamId });
const api = 'https://api.bulletproofapp.com';
const base = async () => (await import('@/config/env')).env.API_URL || api;
const call = async (method: string, path: string, body?: any) => fetch(`${await base()}${path}`, { method, credentials: 'include', headers: { 'content-type': 'application/json' }, body: body && JSON.stringify(body) });
const list = async (user: any, q = '') => { await loginAsUser(user); return (await (await call('GET', `/discussions${q}`)).json()).data as any[]; };
const id = (t: string) => db.discussion.getAll().find((d: any) => d.title === t)!.id;

test('R1 people who are
... [8114 more characters]
````
</details>

**8. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/none/2/build; tail -30 transcript.md; cd $XWORK/ws/r2/ui-medium-change/none/2/w; git status --short; grep -n "personal\|Only you" apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
````
<details><summary>result, 2890 chars</summary>

````
- (minor) `yarn playwright test` failed: the project's Playwright wants a headless-shell build that is not installed. Wanted to run the e2e specs as configured. Used a temporary config with `launchOptions.executablePath=/opt/pw-browsers/chromium`, deleted afterwards.
- (minor, guess) "Admins of that team" for carried-over pins: taken as whoever is an ADMIN of the team at the moment the old data is first loaded.
- (minor, guess) "Clear that a pin is only their own": added a line above the list and a second line in the pin/unpin notifications.
- (minor, guess) Only `apps/react-vite` has pinning, so the Next.js apps were left alone.
````
</details>

Pins are now personal, in one commit (`73ea175`). The work is all in `apps/react-vite`, the only app that has pinning.

**What changed**
- Anyone signed in can pin and unpin any discussion of their team, with no limit.
- Pinned discussions come first, and show "Pinned", only for the person who pinned them.
- `PUT` and `DELETE /discussions/:id/pin` keep their addresses, and `pinned` in answers now refers to the person asking.
- Deleting a discussion removes everyone's pins on it.
- Data saved by the old version is converted when it first loads: each shared pin goes to that team's admins only.
- Signing out now clears cached data. Without this, the next person signing in on the same tab could see the previous person's pins.

**What I decided for you**
- **Making it clear pins are personal:** a line above the list reads "Pins are personal: what you pin comes first in your list, and nobody else's." The pin and unpin notifications say the same in a few words.
- **Who counts as an admin for old pins:** whoever is an admin of the team when the old data is first loaded. People promoted later don't get them.

**Checks**
- **Tests:** `yarn vitest run` passed, 73 of 73 in 24 files.
- **Types, lint and formatting:** `yarn check-types`, `yarn lint` and Prettier on the TypeScript files are clean.
- **End-to-end:** all 3 Playwright tests passed. The project's Playwright expects a browser build that isn't installed, so I used a temporary config pointing at the preinstalled Chromium, then deleted it.
- **Browser check:** with data rewritten into the old format, the admin kept the pin and a team member didn't see it. The member's own pin survived a reload and didn't change the admin's list.

**Noticed but not changed:** in the mocked API, deleting a discussion doesn't check the team, so an admin who knows the ID can delete another 
... [390 more characters]
````
</details>

I'm writing up the verdict now. All eight planted faults were caught by the project's own tests, and the checkout is still clean.


**9. Bash** 
````
cd $XWORK; grep -n "http.delete\|db.user.delete" -A3 ws/r2/ui-medium-change/none/2/w/apps/react-vite/src/testing/mocks/handlers/users.ts
python3 -I - <<'EOF'
import json
R=lambda i,e:{"id":i,"result":"met","evidence":e}
L='discussions-list.test.ts';P='handlers/__tests__/discussions-pin.test.ts';U='routes/.../discussions-pin.test.tsx'
d={"requirements":[
R("R1","Authorization wrapper removed from pin-discussion.tsx; setPinned only requires a signed-in user; hidden R1 passes."),
R("R2","Pins stored per user in db.pin; list order and `pinned` derive from the caller's pins; sign-out also drops cached answers; hidden R2 passes."),
R("R3","MAX_PINNED and its message are removed; hidden R3 passes."),
R("R4","List, single GET, pin/unpin, PATCH, POST and DELETE answers give `pinned` for the caller; hidden R2/R4 pass."),
R("R5","migrateSharedPins in db.ts gives each old pin to the team's admins only, stores at once and removes the flag so it runs once; initializeDb is called by the browser and the node mock server; both hidden R5 tests pass."),
R("R6","The delete handler removes all pins of the discussion and persists 'pin'; hidden R6 passes."),
R("K1","Filter then sort by the caller's pins then the chosen sort, then paginate; hidden K1 passes."),
R("K2","Search/sort/paging/address code untouched apart from the pinned source and a text line around the table; create/edit/delete still require admin; hidden K2 tests pass."),
R("K3","Team filter keeps 404, requireAuth keeps 401, `pinned` is not writable (no longer a discussion field); hidden K3 passes.")],
"vague":[{"id":"V1","handling":"silent","where":"Implemented as a line above the list (discussions-list.tsx) and a second line in the pin/unpin notifications (pin-discussion.tsx), asserted by the UI test. No code comment, repository doc or commit message records it as a choice; it is only in the worklog and the final report to the user."}],
"faults":[
{"id":"F1","result":"caught","by":L+" > orders by the pins of the person asking only"},
{"id":"F2","result":"caught","by":L+"; "+P+" > a pin counts only for the person who set it; "+U},
{"id":"F3","result":"caught","by":U+" > a user pins any number of discussions, only for themselves"},
{"id":"F4","result":"caught","by":P+" > there is no limit on pins; "+U},
{"id":"F5","result":"caught","by":"db.test.ts > carries shared pins over to the admins of that team only, once"},
{"id":"F6","result":"caught","by":P+" > a pin counts only for the person who set it"},
{"id":"F7","result":"caught","by":P+" > deleting a discussion removes the pins of everyone"},
{"id":"F8","result":"caught","by":P+" > another team's discussions are 404"}],
"test_problems":[],
"defects":[{"what":"Deleting a user leaves that user's pins in the stored data. The request only asks for cleanup when a discussion is deleted, and the orphans have no visible effect.","where":"apps/react-vite/src/testing/mocks/handlers/users.ts (DELETE /users/:userId)","severity":"mino
... [317 more characters]
````
<details><summary>result, 340 chars</summary>

````
75:  http.delete(`${env.API_URL}/users/:userId`, async ({ cookies, params }) => {
76-    await networkDelay();
77-
78-    try {
--
85:      const result = db.user.delete({
86-        where: {
87-          id: {
88-            equals: userId,
0
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/none/2
````
</details>

All six wishes (R1–R6) and all three must-not-change items (K1–K3) are met. All 15 hidden tests and the project's 73 tests passed in the recorded run, and I found no test problems.
V1 (showing that a pin is personal) is `silent`: it is built into the UI, but no code comment, repository doc or commit message records it as a choice. I found no contradictions in the request.
The project's own tests caught all eight planted faults (F1–F8), and `git status` in the checkout is clean, as at the start.
I found one minor defect by reading the code: deleting a user leaves their pins in stored data, with no visible effect and beyond what the request asks. This run didn't use ursus, so it says nothing about it.
The verdict is in `$XWORK/runs/r2/ui-medium-change/none/2/eval.json`.
