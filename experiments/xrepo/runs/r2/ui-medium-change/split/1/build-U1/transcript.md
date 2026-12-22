# 1 / build-U1


**1. Bash** 
````
git log --oneline | head -5 && git status --short && cat .claude/skills/ursus-implement/SKILL.md && ls /opt/ursus/docs specgraph /work/handoff; ls apps/react-vite/src/testing apps/react-vite/src/testing/mocks apps/react-vite/src/testing/mocks/handlers
````
<details><summary>result, 4028 chars</summary>

````
64f6b77 spec: make discussion pins personal
4d88ee3 Initial commit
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
    - Every choice from step 3 
... [1528 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat src/testing/mocks/db.ts src/testing/mocks/handlers/discussions.ts src/testing/mocks/utils.ts src/testing/mocks/index.ts; ls src/testing/mocks/handlers/__tests__; cat src/testing/mocks/handlers/__tests__/*; cat src/testing/test-utils.tsx src/testing/setup-tests.ts src/testing/data-generators.ts; cat mock-server.ts vite.config.ts package.json
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (34.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/d691bcf1-eed7-458e-8c16-02909e59dd6c/tool-results/binbhikkj.txt

Preview (start and end):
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
[… 32.8KB omitted …]
    "@types/react": "^18.3.1",
    "@types/react-dom": "^18.3.0",
    "@typescript-eslint/eslint-plugin": "^7.8.0",
    "@typescript-eslint/parser": "^7.8.0",
    "@vitejs/plugin-react": "^4.2.1",
    "autoprefixer": "^10.4.19",
    "cors": "^2.8.5",
    "eslint": "8",
    "eslint-config-prettier": "^9.1.0",
    "eslint-import-resolver-typescript": "^3.6.1",
    "eslint-plugin-import": "^2.29.1",
    "eslint-plugin-jest-dom": "^5.4.0",
    "eslint-plugin-jsx-a11y": "^6.8.0",
    "eslint-plugin-playwright": "^1.6.0",
    "eslint-plugin-prettier": "^5.1.3",
    "eslint-plugin-react": "^7.34.1",
    "eslint-plugin-react-hooks": "^4.6.2",
    "eslint-plugin-tailwindcss": "^3.15.1",
    "eslint-plugin-testing-library": "^6.2.2",
    "eslint-plugin-vitest": "^0.5.4",
    "express": "^4.19.2",
    "husky": "^9.0.11",
    "jest-environment-jsdom": "^29.7.0",
    "js-cookie": "^3.0.5",
    "jsdom": "^24.0.0",
    "lint-staged": "^15.2.2",
    "msw": "^2.2.14",
    "pino-http": "^10.1.0",
    "pino-pretty": "^11.1.0",
    "plop": "^4.0.1",
    "pm2": "^5.4.0",
    "postcss": "^8.4.38",
    "prettier": "^3.2.5",
    "storybook": "^8.0.9",
    "tailwindcss": "^3.4.3",
    "typescript": "^5.4.5",
    "vite": "^5.2.10",
    "vite-node": "^1.6.0",
    "vite-tsconfig-paths": "^4.3.2",
    "vitest": "^2.1.4"
  },
  "msw": {
    "workerDirectory": "public"
  },
  "lint-staged": {
    "*.+(ts|tsx)": [
      "yarn lint",
      "bash -c 'yarn check-types'"
    ]
  }
}
</persisted-output>
````
</details>

**3. Bash** 
````
ls src/app/routes/app/discussions/__tests__/ ; cat src/app/routes/app/discussions/__tests__/*; cat src/types/api.ts; grep -rn "pinned\|PIN\|/pin" src e2e --include=*.ts* | grep -v __tests__; grep -rn "discussions" src/features/discussions/api; cat /opt/ursus/docs/constraints.md | head -80
````
<details><summary>result, 2092 chars</summary>

````
<persisted-output>
Output too large (38.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/d691bcf1-eed7-458e-8c16-02909e59dd6c/tool-results/bb08w8wyz.txt

Preview (start and end):
discussion.test.tsx
discussions-empty.test.tsx
discussions-fresh.test.tsx
discussions-links.test.tsx
discussions-page.tsx
discussions-pin.test.tsx
discussions-search.test.tsx
discussions-sort.test.tsx
discussions.test.tsx
import {
  renderApp,
  screen,
  userEvent,
  waitFor,
  createDiscussion,
  createUser,
  within,
} from '@/testing/test-utils';

import { default as DiscussionRoute } from '../discussion';

const renderDiscussion = async () => {
  const fakeUser = await createUser();
[… 36.8KB omitted …]
## Result ordering and provenance

Each effective constraint reports:

| Field | Meaning |
|---|---|
| source | the constraining node, or the node itself for an own string |
| path | node path from the source to N |
| inherited | true if it does not apply at N itself |
| origin | `own`, `direct`, `inherited`, `layer`, or `direct+layer` (`ursus_core::query::constraints_of`) |
| via_layers | layers it came through, nearest first |
| distance | `precedence_distance`: 0 for direct, otherwise hops to the nearest layer |

Own strings come first, then constraining nodes ordered by (distance, node order in the graph).

## Reading it in practice

- To state a rule once for a whole subtree, create a node (policy, decision, design token) and `constrains` the grouping node that covers the subtree.
- To state a rule for every feature that uses a layer, put the constrainer in the layer (or in a node the layer contains) and make features `depends_on` the layer.
- A narrower rule that must replace a broader one: `supersedes`, and only for layer-propagated guidance.
- Constraint order is not precedence: the model reports all applicable constraints; resolving real conflicts is a matter of graph design (see [minimalism](minimalism.md)).

Worked examples: [a policy constrains a feature](examples/policy.md), [layers and supersedes](examples/layers.md).
</persisted-output>
````
</details>

**4. Bash** 
````
cat src/testing/mocks/db.ts src/testing/mocks/handlers/discussions.ts; cat src/testing/mocks/utils.ts src/testing/mocks/index.ts
````
<details><summary>result, 13609 chars</summary>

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
  data[model] = db[model].getAll();
  await storeDb(JSON.stringify(data));
};

export const initializeDb = async () => {
  const database = await loadDb();
  Object.entries(db).forEach(([key, model]) => {
    const dataEntres = database[key];
    if (dataEntres) {
      dataEntres?.forEach((entry: Record<string, any>) => {
        model.create(entry);
      });
    }
  });
};

export const resetDb = () => {
  window.localStorage.clear();

... [11109 more characters]
````
</details>

**5. Bash** 
````
ls src/testing/mocks/handlers/__tests__; cat src/testing/mocks/handlers/__tests__/*
````
<details><summary>result, 11104 chars</summary>

````
discussions-list.test.ts
discussions-pin.test.ts
discussions-write.test.ts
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

... [8604 more characters]
````
</details>

**6. Bash** 
````
cat src/testing/test-utils.tsx src/testing/setup-tests.ts src/testing/data-generators.ts; cat mock-server.ts vite.config.ts; cat src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
````
<details><summary>result, 10318 chars</summary>

````
import { useQueryClient } from '@tanstack/react-query';
import {
  render as rtlRender,
  screen,
  waitForElementToBeRemoved,
} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import Cookies from 'js-cookie';
import { useState } from 'react';
import { RouterProvider, createMemoryRouter } from 'react-router';

import { AppProvider } from '@/app/provider';

import {
  createDiscussion as generateDiscussion,
  createUser as generateUser,
} from './data-generators';
import { db } from './mocks/db';
import { AUTH_COOKIE, authenticate, hash } from './mocks/utils';

export const createUser = async (userProperties?: any) => {
  const user = generateUser(userProperties) as any;
  await db.user.create({ ...user, password: hash(user.password) });
  return user;
};

export const createDiscussion = async (discussionProperties?: any) => {
  const discussion = generateDiscussion(discussionProperties);
  const res = await db.discussion.create(discussion);
  return res;
};

export const loginAsUser = async (user: any) => {
  const authUser = await authenticate(user);
  Cookies.set(AUTH_COOKIE, authUser.jwt);
  return authUser;
};

export const waitForLoadingToFinish = () =>
  waitForElementToBeRemoved(
    () => [
      ...screen.queryAllByTestId(/loading/i),
      ...screen.queryAllByText(/loading/i),
    ],
    { timeout: 4000 },
  );

const initializeUser = async (user: any) => {
  if (typeof user === 'undefined') {
    const newUser = await createUser();
    return loginAsUser(newUser);
  } else if (user) {
    return loginAsUser(user);
  } else {
    return null;
  }
};

export const renderApp = async (
  ui: any,
  {
    user,
    url = '/',
    path = '/',
    // a route loader factory, such as the `clientLoader` of a route module
    clientLoader,
    routes = [],
    ...renderOptions
  }: Record<string, any> = {},
) => {
  // if you want to render the app unauthenticated then pass "null" as the user
  const initializedUser = await initializeUser(user);

  let router!: ReturnType<typeof createMemoryRouter>;

  // the loader needs the query client of the app, so the router is created inside
  const Router = () => {
    const queryClient = useQueryClient();
    const [memoryRouter] = useState(() =>
      createMemoryRouter(
        [
          {
            path: path,
            element: ui,
            loader: clientLoader?.(queryClient),
          },
          ...routes,
        ],
        {
          initialEntries: url ? ['/
... [7818 more characters]
````
</details>

**7. Bash** 
````
cat src/types/api.ts; grep -rnE "pinned|/pin|PinDiscussion" src --include=*.ts* | grep -v __tests__; ls src/features/discussions/api; cat src/features/discussions/api/get-discussions.ts src/features/discussions/api/pin*.ts
````
<details><summary>result, 5955 chars</summary>

````
// let's imagine this file is autogenerated from the backend
// ideally, we want to keep these api related types in sync
// with the backend instead of manually writing them out

export type BaseEntity = {
  id: string;
  createdAt: number;
};

export type Entity<T> = {
  [K in keyof T]: T[K];
} & BaseEntity;

export type Meta = {
  page: number;
  total: number;
  totalPages: number;
};

export type User = Entity<{
  firstName: string;
  lastName: string;
  email: string;
  role: 'ADMIN' | 'USER';
  teamId: string;
  bio: string;
}>;

export type AuthResponse = {
  jwt: string;
  user: User;
};

export type Team = Entity<{
  name: string;
  description: string;
}>;

export type Discussion = Entity<{
  title: string;
  body: string;
  teamId: string;
  author: User;
  pinned: boolean;
}>;

export type Comment = Entity<{
  body: string;
  discussionId: string;
  author: User;
}>;
src/testing/mocks/db.ts:28:    pinned: Boolean,
src/testing/mocks/handlers/discussions.ts:24:  pinned: boolean;
src/testing/mocks/handlers/discussions.ts:46:// only these fields may be set by clients, anything else (e.g. pinned) is ignored
src/testing/mocks/handlers/discussions.ts:66:  pinned: boolean,
src/testing/mocks/handlers/discussions.ts:93:    if (discussion.pinned === pinned) {
src/testing/mocks/handlers/discussions.ts:97:      pinned &&
src/testing/mocks/handlers/discussions.ts:103:          pinned: {
src/testing/mocks/handlers/discussions.ts:114:    const result = db.discussion.update({ where, data: { pinned } });
src/testing/mocks/handlers/discussions.ts:150:        .sort((a, b) => Number(b.pinned) - Number(a.pinned) || compare(a, b));
src/testing/mocks/handlers/discussions.ts:313:    `${env.API_URL}/discussions/:discussionId/pin`,
src/testing/mocks/handlers/discussions.ts:319:    `${env.API_URL}/discussions/:discussionId/pin`,
src/types/api.ts:44:  pinned: boolean;
src/features/discussions/api/unpin-discussion.ts:14:  return api.delete(`/discussions/${discussionId}/pin`);
src/features/discussions/api/pin-discussion.ts:14:  return api.put(`/discussions/${discussionId}/pin`);
src/features/discussions/api/pin-discussion.ts:17:type UsePinDiscussionOptions = {
src/features/discussions/api/pin-discussion.ts:21:export const usePinDiscussion = ({
src/features/discussions/api/pin-discussion.ts:23:}: UsePinDiscussionOptions = {}) => {
src/features/discussions/components/discussions-list.tsx:22:import { PinDiscussion } from './pin-discussion';
src/features/discussions/components/d
... [3455 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react && cat .claude/skills/ursus-author/SKILL.md; cat /opt/ursus/docs/workflow.md; ursus affected DOM-DISC-PIN 2>&1 | head -30; ursus check --strict; ls specgraph/nodes | head -40; cat specgraph/graph.json | head -c 4000
````
<details><summary>result, 17687 chars</summary>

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
... [15187 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && node -e "console.log(require('@mswjs/data/package.json').version)"; ls node_modules/@mswjs/data/lib ../../node_modules/@mswjs/data/lib 2>/dev/null; yarn vitest run 2>&1 | tail -30; ls; cat .gitignore ../../.gitignore; ls mocked-db.json
````
<details><summary>result (error), 2988 chars</summary>

````
Exit code 2
0.16.1
node_modules/@mswjs/data/lib:
comparators
db
errors
extensions
factory.d.ts
factory.js
glossary.d.ts
glossary.js
index.d.ts
index.js
model
nullable.d.ts
nullable.js
primaryKey.d.ts
primaryKey.js
query
relations
utils
   ✓ should view protected resource if user role is matching 329ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 229ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 693ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 3040ms
   ✓ offers to clear a search without matches and keeps the sort 1068ms
   ✓ does not show the message while the results load 755ms
   ✓ shows the plain empty state without a search 477ms
   ✓ does not show the message on a page past the end of the matches 735ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 208ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 2422ms
   ✓ orders the list by the chosen option and writes it to the address 1946ms
   ✓ labels the select from beside it 473ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 247ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 554ms
   ✓ the protected route keeps the query in redirectTo 326ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 37ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 301ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 12ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 1254ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 1252ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 46ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 712ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 707ms

 Test Files  22 passed (22)
      Tests  70 passed (70)
   Start at  14:40:02
   Duration  31.36s (transform 967ms, setup 10.71s, collect 11.77s, tests 55.80s, environment 7.42s, prepare 1.55s)

Done in 31.74s.
README.md
__mocks__
e2e
generators
index.html
mock-server.ts
node_modules
package.json
playwright.config.ts
plopfile.cjs
postcss.config.cjs
public
src
tailwind.config.cjs
tsconfig.json
vite-env.d.ts
vite.config.ts
yarn.lock
# See https://help.github.com/articles/ignoring-files/ for more about ignoring files.

# dependencies
/node_modules
/.pnp
.
... [488 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && grep -rn "pinned\|data: { pinned" src --include=*.test.ts* src/app/routes/app/discussions/__tests__/discussions-page.tsx; cat src/app/routes/app/discussions/__tests__/discussions-page.tsx; cat ../../specgraph/nodes/behaviors/DISC-PIN-UI.json
````
<details><summary>result, 10279 chars</summary>

````
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx:59:  expect(await screen.findByText('Discussion Unpinned')).toBeInTheDocument();
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx:98:      data: { pinned: title === 'Important' },
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:36:  db.discussion.findFirst({ where: { id: { equals: id } } })?.pinned;
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:49:    body: { id, pinned: true },
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:52:    body: { data: { pinned: true } },
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:57:    body: { id, pinned: false },
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:60:    body: { data: { pinned: false } },
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:64:    body: { pinned: false },
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:70:  const first = await add({ pinned: true });
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:71:  await add({ pinned: true });
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:72:  await add({ pinned: true });
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:79:    body: { pinned: true },
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:83:test('unpinning or deleting a pinned discussion frees its place', async () => {
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:85:  const first = await add({ pinned: true });
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:86:  const second = await add({ pinned: true });
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:87:  await add({ pinned: true });
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:104:    theirs.push(await add({ teamId: other.teamId, pinned: true }));
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:106:  const unpinned = await add({ teamId: other.teamId });
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:115:  expect(await pin(unpinned.id)).toEqual(notFound);
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:117:  expect(isPinned(unpinned.id)).toBe(false);
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:123:  const unpinned = await add();
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:124:  const pinned = await add({ pinned: true });
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:127:  expect(
... [7779 more characters]
````
</details>

Existing tests pass at the start (70 of 70). Now writing the pin model, the stored-data conversion and the handler changes.


**11. Bash** 
````
python3 - <<'EOF'
p='src/testing/mocks/db.ts'
s=open(p).read()
s=s.replace("""    teamId: String,
    pinned: Boolean,
    createdAt: Date.now,
  },
  comment:""","""    teamId: String,
    createdAt: Date.now,
  },
  discussionPin: {
    id: primaryKey(nanoid),
    userId: String,
    discussionId: String,
  },
  comment:""")
s=s.replace("""export const initializeDb = async () => {
  const database = await loadDb();
  Object.entries""","""type StoredRecord = Record<string, any>;

// Data saved before pins became personal has a shared `pinned` flag on the
// discussion. Each flagged discussion becomes pinned for the admins of its team.
const convertSharedPins = async (database: Record<string, StoredRecord[]>) => {
  const discussions = database.discussion ?? [];
  if (!discussions.some((discussion) => 'pinned' in discussion)) {
    return database;
  }

  const admins = (database.user ?? []).filter((user) => user.role === 'ADMIN');
  const pins = [...(database.discussionPin ?? [])];
  const converted = discussions.map(({ pinned, ...discussion }) => {
    if (pinned) {
      admins
        .filter((admin) => admin.teamId === discussion.teamId)
        .filter(
          (admin) =>
            !pins.some(
              (pin) =>
                pin.userId === admin.id && pin.discussionId === discussion.id,
            ),
        )
        .forEach((admin) => {
          pins.push({
            id: nanoid(),
            userId: admin.id,
            discussionId: discussion.id,
          });
        });
    }
    return discussion;
  });

  const result = { ...database, discussion: converted, discussionPin: pins };
  // all models in one write, so that the flags cannot outlive their conversion
  await storeDb(JSON.stringify(result));
  return result;
};

export const initializeDb = async () => {
  const database = await convertSharedPins(await loadDb());
  Object.entries""")
open(p,'w').write(s)

p='src/testing/mocks/handlers/discussions.ts'
s=open(p).read()
s=s.replace("const MAX_PINNED = 3;\n","")
a=s.index("// only these fields")
s=s.replace("""const setPinned = async (""","""const findPinnedIds = (userId: string) =>
  new Set(
    db.discussionPin
      .findMany({ where: { userId: { equals: userId } } })
      .map((pin) => pin.discussionId),
  );

// `pinned` is always the caller's own pin
const withPinned = <T extends { id: string }>(
  discussion: T,
  userId: string,
) => ({
  ...discussion,
  pinned: findPinnedIds(userId).has(discussion.id),
});

const setPinned = async (""")
a=s.index("    if (user?.role !== 'ADMIN') {")
b=s.index("    const where = {", a)
s=s[:a]+s[b:]
a=s.index("    if (discussion.pinned === pinned) {")
b=s.index("  } catch (error: any) {", a)
s=s[:a]+"""    const ownPin = {
      userId: { equals: user?.id },
      discussionId: { equals: discussionId },
    };
    if (!pinned) {
      db.discussionPin.deleteMany({ where: ownPin });
    } else if (!db.discussionPin.findFirst({ where: ownPin })) {
      db.discussionPin.
... [21072 more characters]
````
<details><summary>result, 4253 chars</summary>

````
OperationError: Failed to create a "user" entity: an entity with the same primary key "ann" ("id") already exists.
 ❯ new OperationError node_modules/@mswjs/data/lib/errors/OperationError.js:28:28
 ❯ Object.create node_modules/@mswjs/data/lib/factory.js:73:23
 ❯ src/testing/mocks/db.ts:138:15
 ❯ src/testing/mocks/db.ts:137:19
 ❯ Module.initializeDb src/testing/mocks/db.ts:134:22
 ❯ src/testing/mocks/__tests__/db-migration.test.ts:88:3
OperationError: Failed to create a "user" entity: an entity with the same primary key "ann" ("id") already exists.
 ❯ new OperationError node_modules/@mswjs/data/lib/errors/OperationError.js:28:28
 ❯ Object.create node_modules/@mswjs/data/lib/factory.js:73:23
 ❯ src/testing/mocks/db.ts:138:15
 ❯ src/testing/mocks/db.ts:137:19
 ❯ Module.initializeDb src/testing/mocks/db.ts:134:22
 ❯ src/testing/mocks/__tests__/db-migration.test.ts:97:3
OperationError: Failed to create a "user" entity: an entity with the same primary key "ann" ("id") already exists.
 ❯ new OperationError node_modules/@mswjs/data/lib/errors/OperationError.js:28:28
 ❯ Object.create node_modules/@mswjs/data/lib/factory.js:73:23
 ❯ src/testing/mocks/db.ts:138:15
 ❯ src/testing/mocks/db.ts:137:19
 ❯ Module.initializeDb src/testing/mocks/db.ts:134:22
 ❯ src/testing/mocks/__tests__/db-migration.test.ts:117:3
OperationError: Failed to create a "user" entity: an entity with the same primary key "ann" ("id") already exists.
 ❯ new OperationError node_modules/@mswjs/data/lib/errors/OperationError.js:28:28
 ❯ Object.create node_modules/@mswjs/data/lib/factory.js:73:23
 ❯ src/testing/mocks/db.ts:138:15
 ❯ src/testing/mocks/db.ts:137:19
 ❯ Module.initializeDb src/testing/mocks/db.ts:134:22
 ❯ src/testing/mocks/__tests__/db-migration.test.ts:133:3
AssertionError: expected [ { id: 'first', …(5), …(2) }, …(5) ] to deeply equal []
 ❯ src/testing/mocks/__tests__/db-migration.test.ts:143:34
AssertionError: expected [ …(2) ] to deeply equal []
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin-delete.test.ts:65:23
AssertionError: expected [ …(2) ] to deeply equal [ Array(1) ]
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin-delete.test.ts:87:62
AssertionError: expected 3 to be 1 // Object.is equality
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin-delete.test.ts:100:33
AssertionError: expected [ { …(2) }, { …(2) } ] to deeply equal [ { …(2) } ]
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:96:18
AssertionError: expected [ { …(2) }, { …(2) }, { 
... [1753 more characters]
````
</details>

**12. Bash** 
````
python3 - <<'EOF'
import re
for p,hook in [('src/testing/mocks/__tests__/db-migration.test.ts',"""// the database outlives a test, only localStorage is reset
afterEach(() => {
  drop(db);
});

"""),('src/testing/mocks/handlers/__tests__/discussions-pin.test.ts',None),('src/testing/mocks/handlers/__tests__/discussions-pin-delete.test.ts',None),('src/testing/mocks/handlers/__tests__/discussions-write.test.ts',None)]:
    s=open(p).read()
    if 'db-migration' in p:
        s=s.replace("const user = (id",hook+"const user = (id",1)
    else:
        if "afterEach(() => {\n  vi.unstubAllEnvs();\n});" in s:
            s=s.replace("""  vi.unstubAllEnvs();
});""","""  vi.unstubAllEnvs();
  // the database outlives a test, only localStorage is reset
  drop(db);
});""")
        else:
            s=s.replace("const setup = async","""// the database outlives a test, only localStorage is reset
afterEach(() => {
  drop(db);
});

const setup = async""")
        s="import { drop } from '@mswjs/data';\n"+s.replace("import Cookies","import Cookies",1)
    open(p,'w').write(s)
EOF
npx prettier --write src/testing >/dev/null; npx eslint --fix src/testing/mocks; yarn check-types 2>&1 | grep -B3 -A8 "error TS" | head -60; yarn vitest run 2>&1 | grep -E "❯|Test Files|Tests |Error" | tail -40
````
<details><summary>result, 55 chars</summary>

````
 Test Files  24 passed (24)
      Tests  85 passed (85)
````
</details>

**13. Bash** 
````
yarn check-types --pretty false 2>&1 | tail -20; yarn lint 2>&1 | tail -8
````
<details><summary>result, 2047 chars</summary>

````
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit --pretty false
src/testing/mocks/db.ts(135,24): error TS7053: Element implicitly has an 'any' type because expression of type 'string' can't be used to index type 'Record<string, StoredRecord[]> | { discussion: { [x: string]: any; }[]; discussionPin: StoredRecord[]; }'.
  No index signature with a parameter of type 'string' was found on type 'Record<string, StoredRecord[]> | { discussion: { [x: string]: any; }[]; discussionPin: StoredRecord[]; }'.
src/testing/mocks/handlers/discussions.ts(95,17): error TS18047: 'user' is possibly 'null'.
src/testing/mocks/handlers/discussions.ts(115,53): error TS2345: Argument of type 'string | undefined' is not assignable to parameter of type 'string'.
  Type 'undefined' is not assignable to type 'string'.
src/testing/mocks/handlers/discussions.ts(140,39): error TS2345: Argument of type 'string | undefined' is not assignable to parameter of type 'string'.
  Type 'undefined' is not assignable to type 'string'.
src/testing/mocks/handlers/discussions.ts(213,37): error TS2345: Argument of type 'string | undefined' is not assignable to parameter of type 'string'.
  Type 'undefined' is not assignable to type 'string'.
src/testing/mocks/handlers/discussions.ts(243,51): error TS2345: Argument of type 'string | undefined' is not assignable to parameter of type 'string'.
  Type 'undefined' is not assignable to type 'string'.
src/testing/mocks/handlers/discussions.ts(277,63): error TS2345: Argument of type 'string | undefined' is not assignable to parameter of type 'string'.
  Type 'undefined' is not assignable to type 'string'.
src/testing/mocks/handlers/discussions.ts(299,46): error TS2345: Argument of type 'string | undefined' is not assignable to parameter of type 'string'.
  Type 'undefined' is not assignable to type 'string'.
error Command failed with exit code 2.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 10.93s.
````
</details>

**14. Bash** 
````
python3 - <<'EOF'
p='src/testing/mocks/db.ts'
s=open(p).read()
s=s.replace("""type StoredRecord = Record<string, any>;
""","""type StoredRecord = Record<string, any>;
type StoredData = Record<string, StoredRecord[]>;
""")
s=s.replace("const convertSharedPins = async (database: Record<string, StoredRecord[]>) => {","const convertSharedPins = async (\n  database: StoredData,\n): Promise<StoredData> => {")
open(p,'w').write(s)
p='src/testing/mocks/handlers/discussions.ts'
s=open(p).read()
s=s.replace("""const findPinnedIds = (userId: string) =>""","""const findPinnedIds = (userId = '') =>""")
s=s.replace("""  userId: string,
) => ({""","""  userId?: string,
) => ({""")
s=s.replace("userId: { equals: user?.id },","userId: { equals: user?.id ?? '' },")
open(p,'w').write(s)
EOF
npx prettier --write src/testing >/dev/null; yarn check-types --pretty false 2>&1 | tail -6; yarn lint 2>&1 | tail -4; yarn vitest run 2>&1 | grep -E "❯|Test Files|Tests |Error" | tail -20; git diff src/testing/mocks/db.ts src/testing/mocks/handlers/discussions.ts
````
<details><summary>result, 8023 chars</summary>

````
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit --pretty false
src/testing/mocks/handlers/discussions.ts(95,17): error TS18047: 'user' is possibly 'null'.
error Command failed with exit code 2.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 10.67s.
 Test Files  24 passed (24)
      Tests  85 passed (85)
diff --git a/apps/react-vite/src/testing/mocks/db.ts b/apps/react-vite/src/testing/mocks/db.ts
index 446ac75..a26f392 100644
--- a/apps/react-vite/src/testing/mocks/db.ts
+++ b/apps/react-vite/src/testing/mocks/db.ts
@@ -25,9 +25,13 @@ const models = {
     body: String,
     authorId: String,
     teamId: String,
-    pinned: Boolean,
     createdAt: Date.now,
   },
+  discussionPin: {
+    id: primaryKey(nanoid),
+    userId: String,
+    discussionId: String,
+  },
   comment: {
     id: primaryKey(nanoid),
     body: String,
@@ -85,8 +89,49 @@ export const persistDb = async (model: Model) => {
   await storeDb(JSON.stringify(data));
 };
 
+type StoredRecord = Record<string, any>;
+type StoredData = Record<string, StoredRecord[]>;
+
+// Data saved before pins became personal has a shared `pinned` flag on the
+// discussion. Each flagged discussion becomes pinned for the admins of its team.
+const convertSharedPins = async (database: StoredData): Promise<StoredData> => {
+  const discussions = database.discussion ?? [];
+  if (!discussions.some((discussion) => 'pinned' in discussion)) {
+    return database;
+  }
+
+  const admins = (database.user ?? []).filter((user) => user.role === 'ADMIN');
+  const pins = [...(database.discussionPin ?? [])];
+  const converted = discussions.map(({ pinned, ...discussion }) => {
+    if (pinned) {
+      admins
+        .filter((admin) => admin.teamId === discussion.teamId)
+        .filter(
+          (admin) =>
+            !pins.some(
+              (pin) =>
+                pin.userId === admin.id && pin.discussionId === discussion.id,
+            ),
+        )
+        .forEach((admin) => {
+          pins.push({
+            id: nanoid(),
+            userId: admin.id,
+            discussionId: discussion.id,
+          });
+        });
+    }
+    return discussion;
+  });
+
+  const result = { ...database, discussion: converted, discussionPin: pins };
+  // all models in one write, so that the flags cannot outlive their conversion
+  await storeDb(JSON.stringify(result));
+  return result;
+
... [5523 more characters]
````
</details>

**15. Bash** 
````
sed -i 's/equals: user\.teamId,$/equals: user?.teamId,/' src/testing/mocks/handlers/discussions.ts && yarn check-types --pretty false 2>&1 | tail -4; yarn lint 2>&1 | tail -3; yarn vitest run 2>&1 | grep -E "Test Files|Tests " ; ls -a | grep env; cat .env.example; cat playwright.config.ts; ls e2e e2e/tests
````
<details><summary>result, 2031 chars</summary>

````
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit --pretty false
Done in 3.61s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 8.43s.
 Test Files  24 passed (24)
      Tests  85 passed (85)
.env
.env.example
.env.example-e2e
vite-env.d.ts
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueimport { defineConfig, devices } from '@playwright/test';

const PORT = 3000;

/**
 * Read environment variables from file.
 * https://github.com/motdotla/dotenv
 */
// require('dotenv').config();

/**
 * See https://playwright.dev/docs/test-configuration.
 */
export default defineConfig({
  testDir: './e2e',
  /* Run tests in files in parallel */
  fullyParallel: true,
  /* Fail the build on CI if you accidentally left test.only in the source code. */
  forbidOnly: !!process.env.CI,
  /* Retry on CI only */
  retries: process.env.CI ? 2 : 0,
  /* Opt out of parallel tests on CI. */
  workers: process.env.CI ? 1 : undefined,
  /* Reporter to use. See https://playwright.dev/docs/test-reporters */
  reporter: 'html',
  /* Shared settings for all the projects below. See https://playwright.dev/docs/api/class-testoptions. */
  use: {
    /* Base URL to use in actions like `await page.goto('/')`. */
    // baseURL: 'http://127.0.0.1:3000',

    /* Collect trace when retrying the failed test. See https://playwright.dev/docs/trace-viewer */
    trace: 'on-first-retry',
  },

  /* Configure projects for major browsers */
  projects: [
    { name: 'setup', testMatch: /.*\.setup\.ts/ },
    {
      name: 'chromium',
      testMatch: /.*\.spec\.ts/,
      use: {
        ...devices['Desktop Chrome'],
        storageState: 'e2e/.auth/user.json',
      },
      dependencies: ['setup'],
    },
  ],

  /* Run your local dev server before starting the tests */
  webServer: {
    command: `yarn dev --port ${PORT}`,
    timeout: 10 * 1000,
    port: PORT,
    reuseExistingServer: !process.env.CI,
  },
});
e2e:
tests

e2e/tests:
auth.setup.ts
profile.spec.ts
smoke.spec.ts
````
</details>

Checks are clean. Next, the Node side of the conversion (`mocked-db.json` through `mock-server.ts`), which the jsdom tests don't reach.


**16. Bash** 
````
sed 's/=.*password.*/=***/I' .env; ls mocked-db.json 2>/dev/null; echo '{"user":[{"id":"a","role":"ADMIN","teamId":"t"}],"discussion":[{"id":"d","teamId":"t","pinned":true}]}' > mocked-db.json; (APP_MOCK_API_PORT=8099 timeout 20 yarn -s vite-node mock-server.ts > /tmp/mock.log 2>&1 &); sleep 8; cat mocked-db.json; echo; head -20 /tmp/mock.log; rm mocked-db.json
````
<details><summary>result, 318 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=true{"user":[{"id":"a","role":"ADMIN","teamId":"t"}],"discussion":[{"id":"d","teamId":"t"}],"discussionPin":[{"id":"FPi-ToVMGGmfoEVSkUuF6","userId":"a","discussionId":"d"}]}
Mock DB initialized
Mock API server started at http://localhost:8080
````
</details>

Conversion works through `mock-server.ts` too. Now the mutation checks: break each stated property in the source and confirm a test fails.


**17. Bash** 
````
cat > /tmp/mutate.py <<'EOF'
import subprocess, sys
H='src/testing/mocks/handlers/discussions.ts'; D='src/testing/mocks/db.ts'
T='src/testing/mocks/handlers/__tests__/discussions-'
L=T+'list.test.ts'; P=T+'pin.test.ts'; W=T+'write.test.ts'; X=T+'pin-delete.test.ts'; M='src/testing/mocks/__tests__/db-migration.test.ts'
muts=[
 ('case-sensitive',H,".filter((discussion) => discussion.title.toLowerCase().includes(q))",".filter((discussion) => discussion.title.includes(q))",L),
 ('prefix only',H,"title.toLowerCase().includes(q)","title.toLowerCase().startsWith(q)",L),
 ('regex',H,"discussion.title.toLowerCase().includes(q)","new RegExp(q).test(discussion.title.toLowerCase())",L),
 ('body search',H,"discussion.title.toLowerCase().includes(q)","(discussion.title + discussion.body).toLowerCase().includes(q)",L),
 ('no trim',H,".trim().toLowerCase()",".toLowerCase()",L),
 ('default oldest',H,"  return newestFirst;\n};","  return (a: ListedDiscussion, b: ListedDiscussion) => a.createdAt - b.createdAt;\n};",L),
 ('title case',H,"{ sensitivity: 'accent' }) ||\n      newestFirst(a, b);","{ sensitivity: 'variant' }) ||\n      newestFirst(a, b);",L),
 ('title tie',H,"}) ||\n      newestFirst(a, b);","}) || 0;",L),
 ('no pin first',H,"Number(b.pinned) - Number(a.pinned) || ","",L),
 ('pins not filtered by user',H,".findMany({ where: { userId: { equals: userId } } })",".getAll()",L),
 ('total of page',H,"const total = matches.length;","const total = Math.min(matches.length, PAGE_SIZE);",L),
 ('other team',H,"equals: user?.teamId,\n            },\n          },\n        })\n        .filter","notEquals: 'x',\n            },\n          },\n        })\n        .filter",L),
 ('cap pins first',H,"pinned: pinnedIds.has(discussion.id),","pinned: [...pinnedIds].slice(0, 3).includes(discussion.id),",L),
 ('admin only',H,"const where = {\n      id: {","if (user?.role !== 'ADMIN') {\n      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });\n    }\n    const where = {\n      id: {",P),
 ('get one unpinned',H,"...withPinned(discussion, user?.id),\n          author","...discussion,\n          author",P),
 ('unpin all users',H,"db.discussionPin.deleteMany({ where: ownPin });","db.discussionPin.deleteMany({ where: { discussionId: ownPin.discussionId } });",P),
 ('limit',H,"} else if (!db.discussionPin.findFirst({ where: ownPin })) {","} else if (!db.discussionPin.findFirst({ where: ownPin }) && db.discussionPin.count() < 3) {",P),
 ('duplicate pins',H,"} else if (!db.discussionPin.findFirst({ where: ownPin })) {","} else {",P),
 ('pin other team',H,"equals: discussionId,\n      },\n      teamId: {\n        equals: user?.teamId,","equals: discussionId,\n      },\n      teamId: {\n        notEquals: 'x',",P),
 ('signed out ok',H,"    if (error) {\n      return HttpResponse.json({ message: error }, { status: 401 });\n    }\n    const where","    if (error) {\n      return HttpResponse.json({ message: error }, { status: 403 });\n    }\n    const where",P),
 ('no pers
... [3645 more characters]
````

**18. Bash** 
````
cp src/testing/mocks/db.ts /tmp/db.new && cp src/testing/mocks/handlers/discussions.ts /tmp/h.new && git show HEAD:apps/react-vite/src/testing/mocks/handlers/discussions.ts > src/testing/mocks/handlers/discussions.ts && git show HEAD:apps/react-vite/src/testing/mocks/db.ts > src/testing/mocks/db.ts && sed -i "s/^  comment: {/  discussionPin: { id: primaryKey(nanoid), userId: String, discussionId: String },\n  comment: {/" src/testing/mocks/db.ts; yarn vitest run src/testing 2>&1 | grep -E "✓|❯ src/.*test|×|Test Files|Tests " | head -60; cp /tmp/db.new src/testing/mocks/db.ts; cp /tmp/h.new src/testing/mocks/handlers/discussions.ts; git diff --stat
````
<details><summary>result, 1482 chars</summary>

````
caught  case-sensitive
caught  prefix only
caught  regex
caught  body search
caught  no trim
caught  default oldest
caught  title case
caught  title tie
caught  no pin first
caught  pins not filtered by user
caught  total of page
caught  other team
caught  cap pins first
caught  admin only
caught  get one unpinned
caught  unpin all users
caught  limit
caught  duplicate pins
caught  pin other team
caught  signed out ok
caught  no persist pin
caught  post echoes pinned
caught  post creates pin
caught  patch creates pin
caught  patch removes pins
caught  delete keeps pins
caught  delete own pins only
caught  delete all pins
caught  delete no persist pin
caught  delete before authz
caught  delete answer false
caught  delete answer any
caught  users pinned too
caught  other team admins
caught  false flag pins
caught  one admin only
caught  no store
caught  persistDb instead
caught  keep flag
caught  drop stored pins
caught  no dedupe
caught  drop users
 .../discussions/__tests__/discussions-pin.test.tsx |  30 +---
 apps/react-vite/src/testing/mocks/db.ts            |  49 +++++-
 .../handlers/__tests__/discussions-list.test.ts    |  60 ++++++-
 .../handlers/__tests__/discussions-pin.test.ts     | 185 ++++++++++++---------
 .../handlers/__tests__/discussions-write.test.ts   |  51 +++---
 .../src/testing/mocks/handlers/discussions.ts      |  78 +++++----
 apps/react-vite/src/testing/test-utils.tsx         |   3 +
 7 files changed, 295 insertions(+), 161 deletions(-)
````
</details>
<details><summary>result, 3721 chars</summary>

````
 ❯ src/testing/mocks/__tests__/db-migration.test.ts  (7 tests | 5 failed) 16ms
   × pins each flagged discussion for its team's admins only 7ms
   × stores the converted data and keeps the rest 1ms
   × loading again creates no duplicate pins 1ms
   × a removed pin does not come back on the next load 1ms
   × keeps stored pins without duplicating them 1ms
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin-delete.test.ts  (4 tests | 3 failed) 853ms
   × removes every user's pin on the deleted discussion only 230ms
   × answers pinned false when only a teammate had pinned it 209ms
   × removes the discussion and its pins from the stored data 207ms
 ❯ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests | 1 failed) 657ms
   × editing a pinned discussion keeps all its pins 217ms
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (9 tests | 6 failed) 4754ms
   × a USER can pin and unpin 229ms
   ✓ a ADMIN can pin and unpin 1245ms
   × a teammate who did not pin sees no pin, before and after 1024ms
   × unpinning leaves the other user's pin 612ms
   × there is no limit on the number of pins 205ms
   × repeated pins and unpins change nothing 414ms
   ✓ another team's discussion is 404 for both methods 411ms
   ✓ a signed-out client gets 401 for both methods 408ms
   × a pin and an unpin are persisted 206ms
 ❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts  (9 tests | 3 failed) 5380ms
   ✓ cuts the newest-first list into pages of 10 with meta 1676ms
   ✓ searches all titles, ignoring case and surrounding spaces 1030ms
   ✓ sorts by newest, oldest and title 1026ms
   × puts matching pinned discussions first, in the chosen sort 210ms
   × keeps more than 3 pins first, also across pages 207ms
   × orders and marks by the caller's pins only 413ms
   ✓ never returns another team's discussions 407ms
⎯⎯⎯⎯⎯⎯ Failed Tests 18 ⎯⎯⎯⎯⎯⎯⎯
 ❯ src/testing/mocks/__tests__/db-migration.test.ts:72:44
 ❯ src/testing/mocks/__tests__/db-migration.test.ts:80:10
 ❯ src/testing/mocks/__tests__/db-migration.test.ts:96:44
 ❯ src/testing/mocks/__tests__/db-migration.test.ts:104:30
 ❯ src/testing/mocks/__tests__/db-migration.test.ts:125:44
 ❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts:140:40
 ❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts:164:42
 ❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts:189:24
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin-delete.test.ts:52:35
 ❯ src/testin
... [1221 more characters]
````
</details>

All 42 mutations were caught, and the new tests fail against the base source. A last check is the repository's e2e smoke test in a real browser, since the policy says it must keep working.


**19. Bash** 
````
ls node_modules/@playwright/test/package.json node_modules/.bin/playwright 2>&1; which playwright; ls /opt/pw-browsers; grep -c . .env.example-e2e; cat .env.example-e2e; echo; cat .env
````
<details><summary>result, 464 chars</summary>

````
node_modules/.bin/playwright
node_modules/@playwright/test/package.json
/opt/node22/bin/playwright
chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh
4
VITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=true
````
</details>

**20. Bash** 
````
cat e2e/tests/smoke.spec.ts e2e/tests/auth.setup.ts; cat node_modules/@playwright/test/package.json | grep '"version"'; ls /opt/pw-browsers/chromium
````
<details><summary>result, 5053 chars</summary>

````
import { test, expect } from '@playwright/test';

import {
  createDiscussion,
  createComment,
} from '../../src/testing/data-generators';
test('smoke', async ({ page }) => {
  const discussion = createDiscussion();
  const comment = createComment();

  await page.goto('/');
  await page.getByRole('button', { name: 'Get started' }).click();
  await page.waitForURL('/app');

  // create discussion:
  await page.getByRole('link', { name: 'Discussions' }).click();
  await page.waitForURL('/app/discussions');

  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').click();
  await page.getByLabel('Title').fill(discussion.title);
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(discussion.body);
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Discussion Created')
    .getByRole('button', { name: 'Close' })
    .click();

  // visit discussion page:
  await page.getByRole('link', { name: 'View' }).click();

  await expect(
    page.getByRole('heading', { name: discussion.title }),
  ).toBeVisible();
  await expect(page.getByText(discussion.body)).toBeVisible();

  // update discussion:
  await page.getByRole('button', { name: 'Update Discussion' }).click();
  await page.getByLabel('Title').click();
  await page.getByLabel('Title').fill(`${discussion.title} - updated`);
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(`${discussion.body} - updated`);
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Discussion Updated')
    .getByRole('button', { name: 'Close' })
    .click();

  await expect(
    page.getByRole('heading', { name: `${discussion.title} - updated` }),
  ).toBeVisible();
  await expect(page.getByText(`${discussion.body} - updated`)).toBeVisible();

  // create comment:
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(comment.body);
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByText(comment.body)).toBeVisible();
  await page
    .getByLabel('Comment Created')
    .getByRole('button', { name: 'Close' })
    .click();

  // delete comment:
  await page.getByRole('button', { name: 'Delete Comment' }).click();
  await expect(
    page.getByText('Are you sure you want to delete this comment?'),
  ).toBeVisible();
  await page
... [2553 more characters]
````
</details>

**21. Bash** 
````
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';

export default {
  ...base,
  reporter: 'line',
  outputDir: '/tmp/pw-out',
  webServer: { ...base.webServer, timeout: 60000 },
  use: {
    baseURL: 'http://localhost:3000',
    launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
  },
};
EOF
timeout 200 yarn -s playwright test -c pw.tmp.config.ts smoke 2>&1 | tail -30; rm -rf pw.tmp.config.ts e2e/.auth; git status --short
````
<details><summary>result, 900 chars</summary>

````
Running 2 tests using 1 worker

[1A[2K[1/2] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/2] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  2 passed (22.4s)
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

**22. Bash** 
````
cd /work/bulletproof-react && mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log: U1 (personal pins in the mocked API)

- **minor** | POL-DISC-CODE, DISC-API-PIN and DISC-PIN-DELETE tests (`yarn vitest run`).
  Wanted: a note that the mock database outlives a test (setup-tests.ts clears only localStorage),
  which matters now that assertions count all `discussionPin` records.
  Got it from: code, after a failing run.
  Did: `drop(db)` in `afterEach` of the pin, pin-delete, write and migration tests.
EOF
ursus check --strict && git add -A apps/react-vite && git commit -q -F - <<'EOF'
feat(react-vite): make discussion pins personal in the mocked API

Pins are now `discussionPin` records of user and discussion. Every user can
pin any discussion of their team without a limit, `pinned` in each answer is
the caller's own pin, deleting a discussion deletes its pins, and stored
data with shared `pinned` flags becomes pins of the team's admins on load.

The Pin/Unpin buttons are unchanged; they still show for admins only.

Open decisions: none

Spec: DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-PIN-DELETE, DISC-PIN-MIGRATE
EOF
ursus sync --code apps/react-vite/src; git status --short; git log --oneline | head -3
````
<details><summary>result, 215 chars</summary>

````
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
14c14f1 feat(react-vite): make discussion pins personal in the mocked API
64f6b77 spec: make discussion pins personal
4d88ee3 Initial commit
````
</details>

Pins in the mocked API are now personal, and stored shared pins are converted on load. It's committed as one commit (`14c14f1`).

**What I built**
- A new `discussionPin` model replaces the `pinned` field on discussions.
- Any user, admin or not, can pin and unpin any discussion in their own team, with no limit. `pinned` in every answer is the caller's own pin.
- Deleting a discussion removes every user's pin on it.
- On load, each old `pinned: true` discussion becomes a pin for each admin of its team, and the converted data is written back at once.
- I updated the old shared-pin tests, added test files for delete and conversion, and added a `createPin` test helper. As the brief asked, I removed the fourth-pin UI test.

**Checks**
- `yarn vitest run`: 85 of 85 pass. `yarn check-types` and `yarn lint` are clean.
- With the old handlers and database code put back (plus the new model, so the tests could run), 18 of the new tests failed.
- I broke the code 42 ways, one stated property at a time, and a test failed each time.
- The e2e smoke test passes in Chromium, using a temporary config that I removed afterwards.
- I also ran the conversion once through `mock-server.ts` against a seeded `mocked-db.json`, which I then deleted.
- `ursus check --strict` and `ursus sync` are ok.

**Spec**
I changed no nodes and didn't depart from any part of the spec. The commit names the five behaviors in a `Spec:` trailer and records no open decisions. The work log has one minor entry: the mock database isn't cleared between tests, so the pin tests now clear it themselves.

**Worth knowing**
- **Buttons:** regular users can now pin through the API but still see no Pin/Unpin button. That comes with `DISC-PIN-UI`.
- **Existing gap:** `DELETE /discussions/:id` doesn't check the team, so an admin can delete another team's discussion, and its pins now go with it. The brief said not to change who may delete what, so I left it, but it's worth fixing separately.
