# 3 / build-U1


**1. Bash** 
````
git log --oneline | head -5 && git status --short && cat .claude/skills/ursus-implement/SKILL.md && ls /opt/ursus/docs specgraph /work/handoff; ursus --help
````
<details><summary>result, 5627 chars</summary>

````
022c870 spec: pins are personal
8c82696 Initial commit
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
    - Every choice from step 3 that others 
... [3127 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && ls src/testing src/testing/mocks src/testing/mocks/handlers src/testing/mocks/handlers/__tests__ src/testing/mocks/__tests__; cat src/testing/mocks/db.ts src/testing/mocks/handlers/discussions.ts src/testing/mocks/utils.ts; cat src/testing/mocks/index.ts mock-server.ts; grep -rniE "pinned|MAX_PINNED|setPinned" src e2e mock-server.ts
````
<details><summary>result, 25688 chars</summary>

````
ls: cannot access 'src/testing/mocks/__tests__': No such file or directory
src/testing:
data-generators.ts
mocks
setup-tests.ts
test-utils.tsx

src/testing/mocks:
browser.ts
db.ts
handlers
index.ts
server.ts
utils.ts

src/testing/mocks/handlers:
__tests__
auth.ts
comments.ts
discussions.ts
index.ts
teams.ts
users.ts

src/testing/mocks/handlers/__tests__:
discussions-list.test.ts
discussions-pin.test.ts
discussions-write.test.ts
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
    pinned: Boolean,
    createdAt: Date.now,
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
  data[mod
... [23188 more characters]
````
</details>

**3. Bash** 
````
cat src/testing/mocks/handlers/__tests__/*.ts; cat src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx; cat src/testing/test-utils.tsx src/testing/setup-tests.ts src/testing/data-generators.ts
````
<details><summary>result, 19884 chars</summary>

````
import { env } from '@/config/env';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

type ListResponse = {
  data: { title: string; pinned: boolean }[];
  meta: { page: number; total: number; totalPages: number };
};

const setup = async () => {
  const user = await createUser();
  await loginAsUser(user);

  // createdAt is the age rank: a higher number is newer
  const add = (title: string, createdAt: number, extra: object = {}) =>
    createDiscussion({
      title,
      createdAt,
      teamId: user.teamId,
      authorId: user.id,
      ...extra,
    });

  return { user, add };
};

const list = async (params: Record<string, string> = {}) => {
  const res = await fetch(
    `${env.API_URL}/discussions?${new URLSearchParams(params)}`,
  );
  expect(res.status).toBe(200);
  return (await res.json()) as ListResponse;
};

const titles = async (params?: Record<string, string>) =>
  (await list(params)).data.map((d) => d.title);

const numbered = (from: number, to: number) =>
  Array.from({ length: from - to + 1 }, (_, i) => `Topic ${from - i}`);

test('cuts the newest-first list into pages of 10 with meta', async () => {
  const { add } = await setup();
  for (let i = 1; i <= 12; i++) await add(`Topic ${i}`, i);

  const first = await list();
  expect(first.data.map((d) => d.title)).toEqual(numbered(12, 3));
  expect(first.data[0]).toMatchObject({ pinned: false });
  expect(first.meta).toEqual({ page: 1, total: 12, totalPages: 2 });

  expect(await titles({ page: '2' })).toEqual(numbered(2, 1));
  expect(await list({ page: '5' })).toEqual({
    data: [],
    meta: { page: 5, total: 12, totalPages: 2 },
  });
  for (const page of ['0', '-1', '1.5', 'abc', '']) {
    expect((await list({ page })).meta.page).toBe(1);
  }
});

test('searches all titles, ignoring case and surrounding spaces', async () => {
  const { add } = await setup();
  await add('The Quarterly Roadmap review', 1);
  for (let i = 2; i <= 12; i++) await add(`Topic ${i}`, i, { body: 'secret' });

  for (const q of ['rOADmAP', '  roadmap \t']) {
    expect(await list({ q })).toMatchObject({
      data: [{ title: 'The Quarterly Roadmap review' }],
      meta: { page: 1, total: 1, totalPages: 1 },
    });
  }
  expect(await list({ q: 'secret' })).toEqual({
    data: [],
    meta: { page: 1, total: 0, totalPages: 0 },
  });
  expect((await list({ q: '   ' })).meta.total).toBe(12);
  expect((await list({ q: 'topic' })).meta).toEqual({
    page: 1,
    tota
... [17384 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react && cat .claude/skills/ursus-author/SKILL.md; cat specgraph/graph.json; ls specgraph/nodes; cat /opt/ursus/docs/workflow.md; cat apps/react-vite/package.json | head -30; cat .gitignore apps/react-vite/.gitignore; ursus check --strict
````
<details><summary>result, 18312 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, but `check` does not notice two that compete: look at the rules in `ursus context` for that.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not ref
... [15812 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && python3 - <<'EOF'
import re
def sub(p, old, new, count=1):
    s=open(p).read()
    assert s.count(old)==count, (p,old,s.count(old))
    open(p,'w').write(s.replace(old,new))

p='src/testing/mocks/db.ts'
sub(p,"    pinned: Boolean,\n","")
sub(p,"""    createdAt: Date.now,
  },
};
""","""    createdAt: Date.now,
  },
  // one user's private mark on a discussion
  pin: {
    id: primaryKey(String), // pinId(userId, discussionId)
    userId: String,
    discussionId: String,
  },
};
""")
sub(p,"""export type Model = keyof typeof models;
""","""export type Model = keyof typeof models;

// a user cannot hold two pins on one discussion
export const pinId = (userId: string, discussionId: string) =>
  `${userId}:${discussionId}`;
""")
sub(p,"""export const initializeDb = async () => {
  const database = await loadDb();
""","""// Data saved by older versions has a `pinned` flag shared by the whole team.
// It becomes a pin of every admin the team has at the time of loading.
const migrateSharedPins = async (database: Record<string, any>) => {
  const discussions: Record<string, any>[] = database.discussion ?? [];
  if (!discussions.some((discussion) => 'pinned' in discussion)) return;

  const users: Record<string, any>[] = database.user ?? [];
  const pins = new Map<string, Record<string, string>>(
    (database.pin ?? []).map((pin: Record<string, string>) => [pin.id, pin]),
  );
  discussions.forEach((discussion) => {
    if (discussion.pinned) {
      users
        .filter(
          (user) => user.role === 'ADMIN' && user.teamId === discussion.teamId,
        )
        .forEach((user) => {
          const id = pinId(user.id, discussion.id);
          pins.set(id, { id, userId: user.id, discussionId: discussion.id });
        });
    }
    delete discussion.pinned;
  });
  database.pin = [...pins.values()];

  await storeDb(JSON.stringify(database));
};

export const initializeDb = async () => {
  const database = await loadDb();
  await migrateSharedPins(database);
""")

p='src/testing/mocks/handlers/discussions.ts'
sub(p,"import { db, persistDb } from '../db';","import { db, persistDb, pinId } from '../db';")
sub(p,"""const MAX_PINNED = 3;
""","")
sub(p,"""  createdAt: number;
  pinned: boolean;
};""","""  createdAt: number;
  pinned: boolean;
};""") if False else None
sub(p,"""// only these fields may be set by clients, anything else (e.g. pinned) is ignored""","""// only these fields may be set by clients, anything else (e.g. pinned) is ignored""") 
sub(p,"""const setPinned = async (""","""const findPinnedIds = (userId: string) =>
  new Set(
    db.pin
      .findMany({ where: { userId: { equals: userId } } })
      .map((pin) => pin.discussionId),
  );

// `pinned` is never stored: it tells whether the user asking has a pin
const withPinned = <T extends { id: string }>(
  discussion: T,
  pinnedIds: Set<string>,
) => ({ ...discussion, pinned: pinnedIds.has(discussion.id) });

const setPinned = async (""
... [3358 more characters]
````
<details><summary>result, 3985 chars</summary>

````
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  within,
} from '@/testing/test-utils';

import DiscussionsRoute, { clientLoader } from '../discussions';

const PATH = '/app/discussions';

// titles are listed from the oldest to the newest
export const renderDiscussions = async ({
  titles,
  url = PATH,
  withLoader = false,
  routes = [],
}: {
  titles: string[];
  url?: string;
  withLoader?: boolean;
  routes?: object[];
}) => {
  const user = await createUser({ role: 'ADMIN' });
  for (const [index, title] of titles.entries()) {
    await createDiscussion({
      title,
      teamId: user.teamId,
      authorId: user.id,
      createdAt: new Date(2024, 0, 1).getTime() + index * 60_000,
    });
  }

  const utils = await renderApp(<DiscussionsRoute />, {
    user,
    path: PATH,
    url,
    clientLoader: withLoader ? clientLoader : undefined,
    routes: [{ path: '/', element: <p>Home page</p> }, ...routes],
  });

  await screen.findByLabelText('Search discussions', {}, { timeout: 4000 });

  return utils;
};

export const numberedTitles = (prefix: string, count: number) =>
  Array.from(
    { length: count },
    (_, index) => `${prefix} ${String(index + 1).padStart(2, '0')}`,
  );

export const rowTitles = () => {
  const table = screen.queryByRole('table');
  if (!table) return [];
  return within(table)
    .getAllByRole('row')
    .slice(1)
    .map((row) => within(row).getAllByRole('cell')[0].textContent);
};

export const searchBox = () =>
  screen.getByLabelText<HTMLInputElement>('Search discussions');

export const sortSelect = () =>
  screen.getByRole<HTMLSelectElement>('combobox', { name: 'Sort by' });

// the query strings of all list requests from now on
export const recordListRequests = () => {
  const requests: URLSearchParams[] = [];
  server.events.on('request:start', ({ request }) => {
    const url = new URL(request.url);
    if (request.method === 'GET' && url.pathname.endsWith('/discussions')) {
      requests.push(url.searchParams);
    }
  });
  return requests;
};
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
} from '../utils';

type ProfileBody = {
  email: string;
  firstName: string;
  lastName: string;
  bio: string;
};

export const usersHandlers = [
  http.get(`${env.API_URL}/users`, async ({ cookies }) => {
  
... [1485 more characters]
````
</details>

Source changes are in. Now the tests.


**6. Bash** 
````
python3 - <<'EOF'
def sub(p, old, new, count=1):
    s=open(p).read()
    assert s.count(old)==count, (p,old,s.count(old))
    open(p,'w').write(s.replace(old,new))
H='src/testing/mocks/handlers/__tests__/'

p=H+'discussions-list.test.ts'
sub(p,"""  createDiscussion,
  createUser,""","""  createDiscussion,
  createPin,
  createUser,""")
sub(p,"""  return { user, add };""","""  const addPinned = async (
    title: string,
    createdAt: number,
    userId: string = user.id,
  ) => {
    const discussion = await add(title, createdAt);
    createPin(userId, discussion.id);
    return discussion;
  };

  return { user, add, addPinned };""")
s=open(p).read()
a=s.index("test('puts matching pinned discussions first")
s=s[:a]+"""test('puts matching pinned discussions first, in the chosen sort', async () => {
  const { add, addPinned } = await setup();
  await addPinned('Pinned b', 1);
  await addPinned('Pinned a', 2);
  for (let i = 3; i <= 13; i++) await add(`Topic ${i}`, i);

  // "Pinned b" is last by newest
  expect((await list()).data.slice(0, 3)).toMatchObject([
    { title: 'Pinned a', pinned: true },
    { title: 'Pinned b', pinned: true },
    { title: 'Topic 13', pinned: false },
  ]);
  expect((await titles({ sort: 'oldest' })).slice(0, 3)).toEqual([
    'Pinned b',
    'Pinned a',
    'Topic 3',
  ]);
  expect((await titles({ sort: 'title' })).slice(0, 2)).toEqual([
    'Pinned a',
    'Pinned b',
  ]);
  expect(await titles({ page: '2' })).toEqual(numbered(5, 3));
  // a pinned discussion that does not match is absent
  expect(await titles({ q: 'topic 1' })).toEqual(numbered(13, 10));
});

test('pages through more pinned discussions than fit on one page', async () => {
  const { add, addPinned } = await setup();
  for (let i = 1; i <= 12; i++) await addPinned(`Pinned ${i}`, i);
  await add('Topic 13', 13);
  await add('Topic 14', 14);

  const first = await list();
  expect(first.data).toHaveLength(10);
  expect(first.data.every((d) => d.pinned)).toBe(true);
  expect(await titles({ page: '2' })).toEqual([
    'Pinned 2',
    'Pinned 1',
    'Topic 14',
    'Topic 13',
  ]);
});

test("another user's pin changes neither the order nor pinned", async () => {
  const { user, add, addPinned } = await setup();
  const colleague = await createUser({ teamId: user.teamId });
  await addPinned('Theirs', 1, colleague.id);
  await add('Newer', 2);

  expect((await list()).data).toMatchObject([
    { title: 'Newer', pinned: false },
    { title: 'Theirs', pinned: false },
  ]);
});

test("never returns another team's discussions", async () => {
  const { user, add } = await setup();
  await add('Ours', 1);
  const other = await createUser();
  const theirs = await add('Theirs', 2, { teamId: other.teamId });
  // not even one the requester holds a pin on
  createPin(user.id, theirs.id);

  expect(await list()).toMatchObject({
    data: [{ title: 'Ours' }],
    meta: { total: 1, totalPages: 1 },
  });
  expect((await list({ q: 'theirs' })).meta.total).toBe
... [15949 more characters]
````
<details><summary>result, 2650 chars</summary>

````
   ✓ should create, render and delete discussions 2145ms
 ✓ src/lib/__tests__/authorization.test.tsx  (4 tests) 991ms
   ✓ should view protected resource if user role is matching 325ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-pin-delete.test.ts  (3 tests) 639ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 124ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2616ms
   ✓ offers to clear a search without matches and keeps the sort 842ms
   ✓ does not show the message while the results load 684ms
   ✓ shows the plain empty state without a search 431ms
   ✓ does not show the message on a page past the end of the matches 657ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 97ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 98ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 481ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 14ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 1991ms
   ✓ orders the list by the chosen option and writes it to the address 1553ms
   ✓ labels the select from beside it 436ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 119ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 23ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 883ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 882ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 48ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 636ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 635ms

 Test Files  24 passed (24)
      Tests  85 passed (85)
   Start at  18:32:32
   Duration  28.88s (transform 715ms, setup 8.04s, collect 8.02s, tests 58.33s, environment 5.88s, prepare 1.19s)

[7m   [0m [91m                                                                ~~~~[0m

[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m270[0m:[93m54[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m270[0m           result && withPinned(result, findPinnedIds(user.id)),
[7m   [0m [91m                                                     ~~~~[0m


Found 7 errors in the same file, starting at: src/testing/mocks/handlers/discussions.ts[90m:93[0m


/work/bulletproof-react/apps/react-vite/src/testing/moc
... [150 more characters]
````
</details>

**7. Bash** 
````
sed -i 's/    return { user: sanitizeUser(user) };/    \/\/ `error: undefined` lets callers narrow `user` by checking `error`\n    return { user: sanitizeUser(user), error: undefined };/' src/testing/mocks/utils.ts && sed -i 's/oldData.discussion.map(({ pinned: _, ...rest }) => rest),/oldData.discussion.map(({ id, teamId, title }) => ({ id, teamId, title })),/' src/testing/mocks/__tests__/pin-migration.test.ts && npx prettier --write src/testing/mocks/__tests__/pin-migration.test.ts >/dev/null; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | tail -8; git diff src/testing/mocks/handlers src/testing/mocks/db.ts -- ':!*__tests__*'
````
<details><summary>result (error), 2455 chars</summary>

````
Exit code 128
[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m93[0m:[93m19[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m93[0m           equals: user.teamId,
[7m  [0m [91m                  ~~~~[0m

[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m103[0m:[93m22[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m103[0m     const id = pinId(user.id, discussion.id);
[7m   [0m [91m                     ~~~~[0m

[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m108[0m:[93m35[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m108[0m       db.pin.create({ id, userId: user.id, discussionId: discussion.id });
[7m   [0m [91m                                  ~~~~[0m

[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m135[0m:[93m39[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m135[0m       const pinnedIds = findPinnedIds(user.id);
[7m   [0m [91m                                      ~~~~[0m

[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m205[0m:[93m51[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m205[0m           ...withPinned(discussion, findPinnedIds(user.id)),
[7m   [0m [91m                                                  ~~~~[0m

[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m235[0m:[93m65[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m235[0m       return HttpResponse.json(withPinned(result, findPinnedIds(user.id)));
[7m   [0m [91m                                                                ~~~~[0m

[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m270[0m:[93m54[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m270[0m           result && withPinned(result, findPinnedIds(user.id)),
[7m   [0m [91m                                                     ~~~~[0m


Found 7 errors in the same file, starting at: src/testing/mocks/handlers/discussions.ts[90m:93[0m

 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 631ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 630ms

 Test Files  24 passed (24)
      Tests  85 passed (85)
   Start at  18:33:37
   Duration  28.22s (transform 635ms, setup 7.65s, collect 7.42s, tests 57.34s, environment 5.65s, prepare 1.22s)

fatal: bad revision 'src/testing/mocks/handlers'
````
</details>

**8. Bash** 
````
git diff --stat; grep -n -A32 "export function requireAuth" src/testing/mocks/utils.ts
````
<details><summary>result, 1510 chars</summary>

````
 .../discussions/__tests__/discussions-pin.test.tsx |  24 +-
 apps/react-vite/src/testing/mocks/db.ts            |  40 +++-
 .../handlers/__tests__/discussions-list.test.ts    |  63 +++++-
 .../handlers/__tests__/discussions-pin.test.ts     | 243 ++++++++++++++-------
 .../handlers/__tests__/discussions-write.test.ts   |  75 ++++---
 .../src/testing/mocks/handlers/discussions.ts      |  87 ++++----
 apps/react-vite/src/testing/mocks/utils.ts         |   3 +-
 apps/react-vite/src/testing/test-utils.tsx         |   5 +-
 8 files changed, 352 insertions(+), 188 deletions(-)
80:export function requireAuth(cookies: Record<string, string>) {
81-  try {
82-    const encodedToken = cookies[AUTH_COOKIE] || Cookies.get(AUTH_COOKIE);
83-    if (!encodedToken) {
84-      return { error: 'Unauthorized', user: null };
85-    }
86-    const decodedToken = decode(encodedToken) as { id: string };
87-
88-    const user = db.user.findFirst({
89-      where: {
90-        id: {
91-          equals: decodedToken.id,
92-        },
93-      },
94-    });
95-
96-    if (!user) {
97-      return { error: 'Unauthorized', user: null };
98-    }
99-
100-    // `error: undefined` lets callers narrow `user` by checking `error`
101-    return { user: sanitizeUser(user), error: undefined };
102-  } catch (err: any) {
103-    return { error: 'Unauthorized', user: null };
104-  }
105-}
106-
107-export function requireAdmin(user: any) {
108-  if (user.role !== 'ADMIN') {
109-    throw Error('Unauthorized');
110-  }
111-}
````
</details>

**9. Bash** 
````
git checkout -q src/testing/mocks/utils.ts && sed -i 's/if (error) {$/if (error || !user) {/' src/testing/mocks/handlers/discussions.ts && sed -i "s/return HttpResponse.json({ message: error }, { status: 401 });/return HttpResponse.json({ message: error }, { status: 401 });/" src/testing/mocks/handlers/discussions.ts && npx prettier --write src/testing/mocks/handlers/discussions.ts >/dev/null; yarn -s check-types && yarn -s lint && echo OK; yarn -s vitest run 2>&1 | tail -8; git diff src/testing/mocks/handlers/discussions.ts src/testing/mocks/db.ts
````
<details><summary>result, 9937 chars</summary>

````
OK
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 635ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 634ms

 Test Files  24 passed (24)
      Tests  85 passed (85)
   Start at  18:34:28
   Duration  29.63s (transform 796ms, setup 8.46s, collect 9.31s, tests 58.78s, environment 5.65s, prepare 1.20s)

diff --git a/apps/react-vite/src/testing/mocks/db.ts b/apps/react-vite/src/testing/mocks/db.ts
index 446ac75..5e6a6de 100644
--- a/apps/react-vite/src/testing/mocks/db.ts
+++ b/apps/react-vite/src/testing/mocks/db.ts
@@ -25,7 +25,6 @@ const models = {
     body: String,
     authorId: String,
     teamId: String,
-    pinned: Boolean,
     createdAt: Date.now,
   },
   comment: {
@@ -35,12 +34,22 @@ const models = {
     discussionId: String,
     createdAt: Date.now,
   },
+  // one user's private mark on a discussion
+  pin: {
+    id: primaryKey(String), // pinId(userId, discussionId)
+    userId: String,
+    discussionId: String,
+  },
 };
 
 export const db = factory(models);
 
 export type Model = keyof typeof models;
 
+// a user cannot hold two pins on one discussion
+export const pinId = (userId: string, discussionId: string) =>
+  `${userId}:${discussionId}`;
+
 const dbFilePath = 'mocked-db.json';
 
 export const loadDb = async () => {
@@ -85,8 +94,37 @@ export const persistDb = async (model: Model) => {
   await storeDb(JSON.stringify(data));
 };
 
+// Data saved by older versions has a `pinned` flag shared by the whole team.
+// It becomes a pin of every admin the team has at the time of loading.
+const migrateSharedPins = async (database: Record<string, any>) => {
+  const discussions: Record<string, any>[] = database.discussion ?? [];
+  if (!discussions.some((discussion) => 'pinned' in discussion)) return;
+
+  const users: Record<string, any>[] = database.user ?? [];
+  const pins = new Map<string, Record<string, string>>(
+    (database.pin ?? []).map((pin: Record<string, string>) => [pin.id, pin]),
+  );
+  discussions.forEach((discussion) => {
+    if (discussion.pinned) {
+      users
+        .filter(
+          (user) => user.role === 'ADMIN' && user.teamId === discussion.teamId,
+        )
+        .forEach((user) => {
+          const id = pinId(user.id, discussion.id);
+          pins.set(id, { id, userId: user.id, discussionId: discussion.id });
+        });
+    }
+    delete discussion.pinned;
+  });
+  database.pin = [...pins.values()];
+
+  await storeDb(JSON.
... [7437 more characters]
````
</details>

Everything passes. Next, the check the skill asks for: break each stated property in the source and confirm that a test fails.


**10. Bash** 
````
cat > /tmp/mutate.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/discussions.ts'; D='src/testing/mocks/db.ts'
T='src/testing/mocks/handlers/__tests__/discussions-'
L,P,W,X,M=T+'list.test.ts',T+'pin.test.ts',T+'write.test.ts',T+'pin-delete.test.ts','src/testing/mocks/__tests__/pin-migration.test.ts'
muts=[
('trim',H,"|| '').trim().toLowerCase()","|| '').toLowerCase()",L),
('ignore case',H,"discussion.title.toLowerCase().includes(q)","discussion.title.includes(q)",L),
('literal',H,"discussion.title.toLowerCase().includes(q)","new RegExp(q).test(discussion.title.toLowerCase())",L),
('title only',H,"discussion.title.toLowerCase().includes(q)","(discussion.title + discussion.body).toLowerCase().includes(q)",L),
('default newest',H,"  return newestFirst;\n};","  return () => 0;\n};",L),
('title tie',H,"}) ||\n      newestFirst(a, b);","});",L),
('pinned first',H,"Number(b.pinned) - Number(a.pinned) || ","",L),
('list own pins only',H,".findMany({ where: { userId: { equals: userId } } })",".getAll()",L),
('other team',H,"equals: user?.teamId,\n            },\n          },\n        })\n        .filter","contains: '',\n            },\n          },\n        })\n        .filter",L),
('page size',H,"PAGE_SIZE = 10","PAGE_SIZE = 11",L),
('total counts matches',H,"const total = matches.length;","const total = db.discussion.count();",L),
('past end meta',H,"          page,\n","          page: Math.min(page, totalPages),\n",L),
('byid pinned',H,"...withPinned(discussion, findPinnedIds(user.id)),","...discussion, pinned: false,",P),
('pin team check',H,"        teamId: {\n          equals: user.teamId,\n        },\n      },\n    });\n    if","      },\n    });\n    if",P),
('pin 401',H,"  try {\n    const { user, error } = requireAuth(cookies);\n    if (error || !user) {\n      return HttpResponse.json({ message: error }, { status: 401 });","  try {\n    const { user, error } = requireAuth(cookies);\n    if (error || !user) {\n      return HttpResponse.json({ message: error }, { status: 403 });",P),
('admin only',H,"    const discussion = db.discussion.findFirst({\n      where: {","    if (user.role !== 'ADMIN') throw Error('no');\n    const discussion = db.discussion.findFirst({\n      where: {",P),
('limit 3',H,"    const id = pinId(","    if (pinned && db.pin.count({ where: { userId: { equals: user.id } } }) >= 3) throw Error('limit');\n    const id = pinId(",P),
('body user',H,"const setPinned = async (","const unused = 0;\nconst setPinned = async (",None),
('repeat pin',H,"} else if (!db.pin.findFirst({ where: pinWhere })) {","} else {",P),
('unpin only own',H,"db.pin.delete({ where: pinWhere });","db.pin.deleteMany({ where: { discussionId: { equals: discussion.id } } });",P),
('pin persisted',H,"    await persistDb('pin');\n    return HttpResponse.json({ ...discussion","    return HttpResponse.json({ ...discussion",P),
('response pinned',H,"{ ...discussion, pinned });","{ ...discussion, pinned: true });",P),
('post pinned',H,"return HttpResp
... [2954 more characters]
````
<details><summary>result, 3015 chars</summary>

````
trim caught
ignore case caught
literal caught
title only caught
default newest caught
title tie caught
pinned first caught
list own pins only caught
other team caught
page size caught
total counts matches caught
past end meta caught
byid pinned caught
pin team check caught
pin 401 caught
admin only caught
limit 3 caught
repeat pin caught
unpin only own caught
pin persisted caught
response pinned caught
post pinned caught
patch drops pins caught
patch pins caught
patch answer own caught
delete pins caught
delete persisted caught
delete answer caught
pins before refusal caught
admins only caught
same team caught
pinned only caught
drop key caught
keep stored pins caught
no duplicate caught
stored write caught
   × a shared pin becomes a pin of each admin of the team only 6ms
   × rewrites the stored data once, without pinned 3ms
   × a removed carried-over pin does not come back 1ms
   × keeps stored pins and does not duplicate them 4ms
   × drops the pin of a team without an admin 1ms
   × a USER pins and unpins, and GET reflects it 3ms
   × a ADMIN pins and unpins, and GET reflects it 1ms
   × a USER pins someone else's discussion 0ms
   × a pin is seen only by its owner 0ms
   × a user id in the request body is ignored 0ms
   × there is no limit on pins 0ms
   × repeating a pin or unpin changes nothing 0ms
   × another team's discussion is 404 for both methods 0ms
   × a signed-out client gets 401 for both methods 0ms
   × PUT and DELETE write the pin to the stored data 0ms
   × POST creates no pin, even if the request says pinned 223ms
   × PATCH cannot pin a discussion 209ms
   × PATCH keeps the pins of the admin and of others 2ms
   × PATCH answers pinned false for another user's pin 2ms
   × deleting a discussion removes every pin on it and no other 9ms
   × the deleted pins leave the stored data too 2ms
   × a refused delete keeps the pins 2ms
   ✓ cuts the newest-first list into pages of 10 with meta 1677ms
   ✓ searches all titles, ignoring case and surrounding spaces 1026ms
   ✓ sorts by newest, oldest and title 1025ms
   × puts matching pinned discussions first, in the chosen sort 3ms
   × pages through more pinned discussions than fit on one page 1ms
   × another user's pin changes neither the order nor pinned 1ms
   × never returns another team's discussions 1ms
   ✓ an admin pins and unpins a discussion 1767ms
   × a fourth pin succeeds 2798ms
   × a user sees Pinned but cannot pin or unpin 2ms
⎯⎯⎯⎯⎯⎯ Failed Tests 28 ⎯⎯⎯⎯⎯⎯⎯
 Test Files  6 fai
... [515 more characters]
````
</details>

**11. Bash** 
````
H=src/testing/mocks/handlers/discussions.ts; cp $H /tmp/h.bak
python3 -I - <<'EOF'
p='src/testing/mocks/handlers/discussions.ts'
s=open(p).read()
s=s.replace("""    ({ cookies, params }) =>
      setPinned(cookies, params.discussionId as string, true),""","""    async ({ cookies, params, request }) => {
      const body = await request.json().catch(() => null);
      return setPinned(cookies, params.discussionId as string, true, body?.userId);
    },""")
s=s.replace("""  pinned: boolean,
) => {""","""  pinned: boolean,
  userId?: string,
) => {""")
s=s.replace("""    const id = pinId(user.id,""","""    if (userId) user.id = userId;
    const id = pinId(user.id,""")
open(p,'w').write(s)
EOF
yarn -s vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts 2>&1 | grep -E "×|Tests "; cp /tmp/h.bak $H
# Node storage branch (mock-server.ts), in a throwaway directory
d=$(mktemp -d); cat > $d/check.ts <<EOF
import { readFileSync, writeFileSync } from 'fs';
import { db, initializeDb } from '$PWD/src/testing/mocks/db';
process.chdir('$d');
writeFileSync('mocked-db.json', JSON.stringify({ user: [{ id: 'a', teamId: 't', role: 'ADMIN' }], discussion: [{ id: 'd', teamId: 't', pinned: true }] }));
initializeDb().then(() => console.log(readFileSync('mocked-db.json', 'utf8'), db.pin.getAll().length));
EOF
cp $d/check.ts ./zz-check.ts; timeout 60 yarn -s vite-node zz-check.ts; rm zz-check.ts; git status --short
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log: U1 personal pins (mocked API)

- POL-DISC-CODE vs. existing UI test `discussions-pin.test.tsx` "a user sees Pinned but cannot pin or unpin": the policy says tests of the admin-only rule are rewritten, but the web client still hides the button from a USER and DISC-API-PIN says that is specified separately (DISC-PIN-UI, not in this unit). Got it from: DISC-API-PIN constraint. Did: only changed how the test seeds the pin; its button assertion stays for DISC-PIN-UI to replace. Minor.
EOF
````
<details><summary>result, 733 chars</summary>

````
   × a user id in the request body is ignored 210ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 9 passed (10)
{"user":[{"id":"a","teamId":"t","role":"ADMIN"}],"discussion":[{"id":"d","teamId":"t"}],"pin":[{"id":"a:d","userId":"a","discussionId":"d"}]} 1
 M src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/__tests__/discussions-list.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-write.test.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/test-utils.tsx
?? src/testing/mocks/__tests__/
?? src/testing/mocks/handlers/__tests__/discussions-pin-delete.test.ts
````
</details>

**12. Bash** 
````
yarn -s vitest run 2>&1 | tail -6 && yarn -s check-types && yarn -s lint && echo LINT-TYPES-OK && cd /work/bulletproof-react && ursus check --strict && git add apps/react-vite && git commit -qm "feat: make discussion pins personal in the mocked API

Pins are their own records, one per user and discussion. Every team member
pins for themselves with no limit, deleting a discussion removes its pins,
and stored shared pins become pins of the team's admins on load.

Open decisions: none

Spec: DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-PIN-DELETE, DISC-PIN-MIGRATE, DOM-DISC-PIN, DOM-DISC-LIST, API-DISC-LIST, API-DISC-PIN, DEC-DISC-PINS
````
<details><summary>result, 1600 chars</summary>

````
 Test Files  24 passed (24)
      Tests  85 passed (85)
   Start at  18:38:55
   Duration  30.18s (transform 732ms, setup 9.33s, collect 9.01s, tests 58.86s, environment 6.50s, prepare 1.37s)

LINT-TYPES-OK
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
commit d8e71fc59aaf143aaa29b015e4c39f0c0499e6d8
Author: Dev <dev@localhost>
Date:   Tue Dec 22 18:39:42 2026 +0000

    feat: make discussion pins personal in the mocked API
    
    Pins are their own records, one per user and discussion. Every team member
    pins for themselves with no limit, deleting a discussion removes its pins,
    and stored shared pins become pins of the team's admins on load.
    
    Open decisions: none
    
    Spec: DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-PIN-DELETE, DISC-PIN-MIGRATE, DOM-DISC-PIN, DOM-DISC-LIST, API-DISC-LIST, API-DISC-PIN, DEC-DISC-PINS

 .../discussions/__tests__/discussions-pin.test.tsx |  24 +-
 .../testing/mocks/__tests__/pin-migration.test.ts  | 131 +++++++++++
 apps/react-vite/src/testing/mocks/db.ts            |  40 +++-
 .../handlers/__tests__/discussions-list.test.ts    |  63 +++++-
 .../__tests__/discussions-pin-delete.test.ts       |  72 ++++++
 .../handlers/__tests__/discussions-pin.test.ts     | 243 ++++++++++++++-------
 .../handlers/__tests__/discussions-write.test.ts   |  75 ++++---
 .../src/testing/mocks/handlers/discussions.ts      |  99 +++++----
 apps/react-vite/src/testing/test-utils.tsx         |   5 +-
 9 files changed, 559 insertions(+), 193 deletions(-)
````
</details>

Pins are now personal in the mocked API, in `apps/react-vite`, and committed as `d8e71fc`.

**What I built**
- A new `pin` model, one record per user and discussion, replaces the shared `pinned` field on discussions.
- Every response that returns a discussion now shows `pinned` for the user asking.
- Any team member can pin and unpin for themselves. The limit of 3 and the admin-only 403 are gone.
- Deleting a discussion removes all its pins.
- When old data is loaded, each shared pin becomes a pin for every admin of that team, and the stored data is rewritten once.
- I added tests for delete and for the data carry-over, and rewrote or extended the existing pin, list, write and UI pin tests.

**Checks**
- `yarn vitest run`: 85 of 85 tests pass across 24 files.
- `yarn check-types` and `yarn lint`: clean.
- `ursus check --strict` and `ursus sync --code apps/react-vite/src`: ok.
- I broke the stated behaviors in the source one at a time, and a test failed each time.
- With the old `db.ts` and handler restored, 28 of the 34 tests I ran against them failed.
- A one-off script confirmed the carry-over also works with `mocked-db.json`, which `mock-server.ts` uses. The tests only cover browser storage.
- I did not run the Playwright end-to-end tests.

**Spec**
I changed no nodes, and I didn't leave out any part of the brief. The commit names the nodes in its `Spec:` trailer.

**Worth knowing**
- **Web client:** a regular user still sees no Pin button, although the API now lets them pin. That belongs to the separate UI work (DISC-PIN-UI), so one UI test still asserts that the button is hidden. This is the one entry in `/work/handoff/worklog.md`.
- **Existing problem, not changed:** `DELETE /discussions/:id` doesn't check the team, so an admin from another team can delete a discussion, and now its pins go with it. The brief said to keep who may delete as it is, but you may want this fixed separately.
