# 3 / author


**1. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs specgraph; git log --oneline | head; git status
````
<details><summary>result, 7774 chars</summary>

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
... [5274 more characters]
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs; cat minimalism.md node-types.md edge-types.md cli.md workflow.md concepts.md
````
<details><summary>result, 2200 chars</summary>

````
<persisted-output>
Output too large (42.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/4a8e7de7-711e-4cb7-94dc-2913386e2d34/tool-results/brfmd450r.txt

Preview (first 2KB):
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance; [`ursus lint`](cli.md#lint) reports some of them (redundant edges, near-duplicates, stale pins, components).

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects, with whatever the project's test runner offers (for example `pytest --collect-only`, `vitest list -t T`, `cargo test -- --list FILTER`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it has `asserts` that no test it runs covers;
...
</persisted-output>
Shell cwd was reset to /work/bulletproof-react
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json; ursus stats; ursus check --strict; for f in nodes/*; do echo "=== $f"; cat $f; done | head -c 60000; ls nodes | wc -l
````
<details><summary>result, 2724 chars</summary>

````
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "DISC",
      "path": "nodes/features/DISC.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-DISC-CODE",
      "path": "nodes/policies/POL-DISC-CODE.json",
      "expectedType": "policy"
    },
    {
      "id": "DOM-DISC-LIST",
      "path": "nodes/domains/DOM-DISC-LIST.json",
      "expectedType": "domain"
    },
    {
      "id": "DOM-DISC-PIN",
      "path": "nodes/domains/DOM-DISC-PIN.json",
      "expectedType": "domain"
    },
    {
      "id": "API-DISC-LIST",
      "path": "nodes/api_contracts/API-DISC-LIST.json",
      "expectedType": "api_contract"
    },
    {
      "id": "API-DISC-PIN",
      "path": "nodes/api_contracts/API-DISC-PIN.json",
      "expectedType": "api_contract"
    },
    {
      "id": "DEC-DISC-URL",
      "path": "nodes/decisions/DEC-DISC-URL.json",
      "expectedType": "decision"
    },
    {
      "id": "DISC-API-LIST",
      "path": "nodes/behaviors/DISC-API-LIST.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-API-PIN",
      "path": "nodes/behaviors/DISC-API-PIN.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-API-WRITE",
      "path": "nodes/behaviors/DISC-API-WRITE.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-SEARCH",
      "path": "nodes/behaviors/DISC-SEARCH.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-EMPTY",
      "path": "nodes/behaviors/DISC-EMPTY.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-SORT",
      "path": "nodes/behaviors/DISC-SORT.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-LINKS",
      "path": "nodes/behaviors/DISC-LINKS.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-LINK-LOGIN",
      "path": "nodes/behaviors/DISC-LINK-LOGIN.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-PIN-UI",
      "path": "nodes/behaviors/DISC-PIN-UI.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-FRESH",
      "path": "nodes/behaviors/DISC-FRESH.json",
      "expectedType": "behavior"
    }
  ]
}
nodes 17  edges 59  dangling 0
node types:
  api_contract	2
  behavior	10
  decision	1
  domain	2
  feature	1
  policy	1
edge types:
  constrains	29
  contains	15
  depends_on	8
  implements	7
ok: 0 error(s), 0 warning(s)
cat: nodes/api_contracts: Is a directory
cat: nodes/behaviors: Is a directory
cat: nodes/decisions: Is a directory
cat:
... [224 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 25106 chars</summary>

````
=== nodes/api_contracts/API-DISC-LIST.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-LIST",
  "type": "api_contract",
  "title": "GET /discussions with search, sort and page",
  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
  ],
  "links": {
    "constrains": [
      "DISC-API-LIST",
      "DISC-SEARCH",
      "DISC-EMPTY",
      "DISC-SORT",
      "DISC-LINKS",
      "DISC-FRESH",
      "DISC-PIN-UI",
      "DISC-API-PIN",
      "DISC-API-WRITE"
    ],
    "implements": [
      "DOM-DISC-LIST"
    ]
  }
}
=== nodes/api_contracts/API-DISC-PIN.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-PIN",
  "type": "api_contract",
  "title": "Pin and unpin endpoints",
  "statement": "PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
  ],

... [22606 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/4a8e7de7-711e-4cb7-94dc-2913386e2d34/tool-results/brfmd450r.txt"
}
````
<details><summary>result, 46375 chars</summary>

````
1	# Minimalism properties
2	
3	A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.
4	
5	!!! warning "Status of this page"
6	    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance; [`ursus lint`](cli.md#lint) reports some of them (redundant edges, near-duplicates, stale pins, components).
7	
8	## 1. Atomic
9	
10	One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".
11	
12	## 2. Executable verification
13	
14	Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).
15	
16	**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:
17	
18	- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
19	- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects, with whatever the project's test runner offers (for example `pytest --collect-only`, `vitest list -t T`, `cargo test -- --list FILTER`); a filter that selects the test asserting the outcome is not weak for being a filter;
20	- it has `asserts` that no test it runs covers;
21	- it exercises something nearby (a build, a different case) instead of the stated outcome;
22	- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail), then restore the code. If it fails only because the code did not exist yet (an import or compile error), this says nothing, and only the next check does;
23	- it does not pin a pr
... [43875 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat /opt/ursus/docs/constraints.md | head -60; git ls-files src e2e mock-server.ts | grep -v components/ui; cat package.json
````
<details><summary>result, 11307 chars</summary>

````
# Constraints and propagation

A node's **effective constraints** are everything a conforming implementation of that node must satisfy. They come from three sources, in this order of listing:

1. the node's own `constraints[]` strings;
2. constraining nodes reached by the **direct rule** (through `contains` ancestors);
3. constraining nodes reached by the **layer rule** (through layers the node depends on).

The rules below are those pinned by the golden data (23 query graphs) recorded from upstream specgraph.

## Own constraints

`constraints` is an array of strings on a behavior or contract-shaped node. It applies to that node **only**. It is never inherited by contained nodes. Result: `origin` direct, not inherited, distance 0.

## Direct rule: down through `contains`

> A constrainer X is effective on node N if and only if X `constrains` M for some M in {N} together with all `contains`-ancestors of N.

- Propagation is **downward only**: a constraint on a behavior never affects its feature.
- It is transitive over any number of `contains` levels.
- It is a **union** over several parents: a node contained by two features inherits constraints from both.
- `constrains` itself **never flows over `depends_on`**: a dependency does not pick up its dependents' constraints, nor the reverse.
- The constraint is borne by the constraining node (its `statement` and its `constraints[]`; `ursus context` prints the whole node), with the path `constrainer -> attach point -> ... -> N` along which it travelled. If several routes exist the shortest is reported.
- The constraint is marked **inherited** when the attach point is not N itself.

```text
POL-PRIV-01 --constrains--> NOTES --contains--> NOTES-02
```

## Layer rule: through dependencies on layers

Layers carry shared guidance. From a node N the tooling does a breadth-first search (hop distance) over:

- the node's `depends_on` targets, and
- the node's `contains` **parents that are grouping nodes** (`feature` or `layer`).

Every reached node of type `layer` (other than N) is a **layer dependency** at distance d, the hop count of the nearest route.

For each such layer L, take L and everything in the `contains` closure of L. Every constrainer that applies to any of those nodes under the direct rule becomes effective on N, with:

- `via_layers` including L (all layers it came through, nearest first),
- `precedence_distance` = the smallest d among them,
- origin `layer`; or `direct+layer` if it is also effective by t
... [8807 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/handlers/discussions.ts testing/mocks/utils.ts testing/mocks/handlers/users.ts testing/mocks/handlers/auth.ts
````
<details><summary>result, 19757 chars</summary>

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

... [17257 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussions-list,pin-discussion,discussion-view}.tsx features/discussions/api/{pin,unpin,get,delete}*discussion*.ts types/api.ts lib/authorization.tsx lib/auth.tsx lib/react-query.ts app/routes/app/discussions/discussions.tsx app/routes/app/discussions/discussion.tsx; cat testing/test-utils.tsx testing/setup-tests.ts testing/data-generators.ts testing/mocks/index.ts
````
<details><summary>result, 27837 chars</summary>

````
import { useQueryClient } from '@tanstack/react-query';
import * as React from 'react';
import { useNavigation, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { Table } from '@/components/ui/table';
import { paths } from '@/config/paths';
import { Discussion } from '@/types/api';
import { formatDate } from '@/utils/format';

import { getDiscussionQueryOptions } from '../api/get-discussion';
import { useDiscussions } from '../api/get-discussions';
import { useDiscussionListNavigation } from '../hooks/use-discussion-list-navigation';
import {
  parseDiscussionListParams,
  toDiscussionListSearchParams,
} from '../utils/list-params';

import { DeleteDiscussion } from './delete-discussion';
import { PinDiscussion } from './pin-discussion';

// defined outside of the list: a cell defined inline is remounted on every
// render of the list, which would lose the loading state of the button
const PinCell = ({ entry: { id, pinned } }: { entry: Discussion }) => (
  <PinDiscussion id={id} pinned={pinned} />
);

export type DiscussionsListProps = {
  onDiscussionPrefetch?: (id: string) => void;
};

export const DiscussionsList = ({
  onDiscussionPrefetch,
}: DiscussionsListProps) => {
  const [searchParams] = useSearchParams();

  const params = parseDiscussionListParams(searchParams);
  const discussionsQuery = useDiscussions({ params });
  const { navigateList } = useDiscussionListNavigation();
  const queryClient = useQueryClient();
  const isNavigating = Boolean(useNavigation().location);

  const meta = discussionsQuery.data?.meta;
  // e.g. after deleting the only discussion of the last page
  const isPastEnd = !!meta && meta.total > 0 && params.page > meta.totalPages;
  // only a settled answer counts, a cached one may be about to change
  const redirectPage =
    isPastEnd && !discussionsQuery.isFetching && !isNavigating
      ? meta.totalPages
      : undefined;

  React.useEffect(() => {
    if (redirectPage) {
      navigateList({ page: redirectPage }, { replace: true });
    }
  }, [redirectPage, navigateList]);

  if (discussionsQuery.isLoading || isPastEnd) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const discussions = discussionsQuery.data?.data;

  if (!discussions) return null;

  if (params.q && meta?.total === 0
... [25337 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/mocks/handlers/__tests__/discussions-{pin,write,list}.test.ts src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx src/app/routes/app/discussions/__tests__/discussions-page.tsx src/app/routes/app/discussions/__tests__/discussions.test.tsx mock-server.ts e2e/tests/smoke.spec.ts
````
<details><summary>result, 22931 chars</summary>

````
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const setup = async ({ role = 'ADMIN' } = {}) => {
  const user = await createUser({ role });
  await loginAsUser(user);

  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: user.teamId,
      authorId: user.id,
      createdAt: 1,
      ...extra,
    });

  return { user, add };
};

const request = async (method: string, path: string) => {
  const res = await fetch(`${env.API_URL}${path}`, { method });
  return { status: res.status, body: await res.json() };
};

const pin = (id: string) => request('PUT', `/discussions/${id}/pin`);
const unpin = (id: string) => request('DELETE', `/discussions/${id}/pin`);

const isPinned = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } })?.pinned;

const limitRefusal = {
  status: 400,
  body: { message: 'You can pin at most 3 discussions' },
};

test('an admin pins and unpins, and GET reflects it', async () => {
  const { add } = await setup();
  const { id } = await add();

  expect(await pin(id)).toMatchObject({
    status: 200,
    body: { id, pinned: true },
  });
  expect(await request('GET', `/discussions/${id}`)).toMatchObject({
    body: { data: { pinned: true } },
  });

  expect(await unpin(id)).toMatchObject({
    status: 200,
    body: { id, pinned: false },
  });
  expect(await request('GET', `/discussions/${id}`)).toMatchObject({
    body: { data: { pinned: false } },
  });
  expect(await unpin(id)).toMatchObject({
    status: 200,
    body: { pinned: false },
  });
});

test('refuses a fourth pin but allows re-pinning', async () => {
  const { add } = await setup();
  const first = await add({ pinned: true });
  await add({ pinned: true });
  await add({ pinned: true });
  const fourth = await add();

  expect(await pin(fourth.id)).toEqual(limitRefusal);
  expect(isPinned(fourth.id)).toBe(false);
  expect(await pin(first.id)).toMatchObject({
    status: 200,
    body: { pinned: true },
  });
});

test('unpinning or deleting a pinned discussion frees its place', async () => {
  const { add } = await setup();
  const first = await add({ pinned: true });
  const second = await add({ pinned: true });
  await add({ pinned: true });
  const fourth = await add();
  const fifth = await add();

  await unpin(first.id)
... [20431 more characters]
````
</details>

I'm reading the current code to see where per-user pins would touch it. Next I'm checking logout and login, since the list cache isn't keyed by user.


**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/layouts/dashboard-layout.tsx src/app/routes/auth/{login,register}.tsx src/app/router.tsx src/app/provider.tsx src/lib/api-client.ts src/features/discussions/components/{delete-discussion,create-discussion,discussions-filters}.tsx src/features/users/components/delete-user.tsx; cat node_modules/react-query-auth/dist/index.js 2>/dev/null | head -80; ls node_modules/react-query-auth node_modules/react-query-auth/dist
````
<details><summary>result, 25414 chars</summary>

````
import { Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
import { useEffect, useState } from 'react';
import { NavLink, useNavigate, useNavigation } from 'react-router';

import logo from '@/assets/logo.svg';
import { Button } from '@/components/ui/button';
import { Drawer, DrawerContent, DrawerTrigger } from '@/components/ui/drawer';
import { paths } from '@/config/paths';
import { useLogout } from '@/lib/auth';
import { ROLES, useAuthorization } from '@/lib/authorization';
import { cn } from '@/utils/cn';

import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from '../ui/dropdown';
import { Link } from '../ui/link';

type SideNavigationItem = {
  name: string;
  to: string;
  icon: (props: React.SVGProps<SVGSVGElement>) => JSX.Element;
};

const Logo = () => {
  return (
    <Link className="flex items-center text-white" to={paths.home.getHref()}>
      <img className="h-8 w-auto" src={logo} alt="Workflow" />
      <span className="text-sm font-semibold text-white">
        Bulletproof React
      </span>
    </Link>
  );
};

const Progress = () => {
  const { state, location } = useNavigation();

  const [progress, setProgress] = useState(0);

  useEffect(() => {
    setProgress(0);
  }, [location?.pathname]);

  useEffect(() => {
    if (state === 'loading') {
      const timer = setInterval(() => {
        setProgress((oldProgress) => {
          if (oldProgress === 100) {
            clearInterval(timer);
            return 100;
          }
          const newProgress = oldProgress + 10;
          return newProgress > 100 ? 100 : newProgress;
        });
      }, 300);

      return () => {
        clearInterval(timer);
      };
    }
  }, [state]);

  if (state !== 'loading') {
    return null;
  }

  return (
    <div
      className="fixed left-0 top-0 h-1 bg-blue-500 transition-all duration-200 ease-in-out"
      style={{ width: `${progress}%` }}
    ></div>
  );
};

export function DashboardLayout({ children }: { children: React.ReactNode }) {
  const navigate = useNavigate();
  const logout = useLogout({
    onSuccess: () => navigate(paths.auth.login.getHref(location.pathname)),
  });
  const { checkAccess } = useAuthorization();
  const navigation = [
    { name: 'Dashboard', to: paths.app.dashboard.getHref(), icon: Home },
    { name: 'Discussions', to: paths.app.discussions.getHref(), icon: Folder },
    checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {
      name: 
... [22914 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; mkdir -p /tmp/p; cat > src/zz.test.ts <<'EOF'
import { factory, primaryKey } from '@mswjs/data';
test('probe', () => {
  const db = factory({ d: { id: primaryKey(String), title: String } });
  const r = db.d.create({ id: '1', title: 'a', pinned: true } as any);
  console.log(JSON.stringify(r), JSON.stringify(db.d.getAll()));
  try { db.d.create({ id: '1', title: 'a' }); } catch (e: any) { console.log(e.message); }
});
EOF
yarn vitest run src/zz.test.ts 2>&1 | tail -30; rm src/zz.test.ts; yarn vitest run 2>&1 | tail -15; git status --short
````
<details><summary>result, 1436 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run src/zz.test.ts

 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite

stdout | src/zz.test.ts > probe
{"id":"1","title":"a"} [{"id":"1","title":"a"}]
Failed to create a "d" entity: an entity with the same primary key "1" ("id") already exists.

 ✓ src/zz.test.ts  (1 test) 8ms

 Test Files  1 passed (1)
      Tests  1 passed (1)
   Start at  18:27:49
   Duration  1.02s (transform 132ms, setup 429ms, collect 5ms, tests 8ms, environment 222ms, prepare 53ms)

Done in 1.37s.
   ✓ the protected route keeps the query in redirectTo 300ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 212ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 22ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 938ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 937ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 33ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 696ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 694ms

 Test Files  22 passed (22)
      Tests  70 passed (70)
   Start at  18:27:50
   Duration  28.28s (transform 887ms, setup 9.30s, collect 8.95s, tests 53.96s, environment 6.45s, prepare 1.30s)

Done in 28.62s.
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > src/zz.test.ts <<'EOF'
import { db, persistDb, initializeDb } from '@/testing/mocks/db';
test('probe', async () => {
  vi.stubEnv('NODE_ENV', 'development');
  db.team.create({ id: 't', name: 'x' });
  await persistDb('team');
  console.log(window.localStorage.getItem('msw-db'));
  db.team.deleteMany({ where: { id: { equals: 't' } } });
  await initializeDb();
  console.log(db.team.count());
  vi.unstubAllEnvs();
});
EOF
yarn vitest run src/zz.test.ts 2>&1 | tail -20; rm src/zz.test.ts; git status --short; cat .prettierignore ../../.prettierignore 2>/dev/null
````
<details><summary>result (error), 517 chars</summary>

````
Exit code 1
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run src/zz.test.ts

 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite

stdout | src/zz.test.ts > probe
{"team":[{"id":"t","name":"x","description":"","createdAt":1797964150141}]}
1

 ✓ src/zz.test.ts  (1 test) 4ms

 Test Files  1 passed (1)
      Tests  1 passed (1)
   Start at  18:29:09
   Duration  880ms (transform 129ms, setup 404ms, collect 4ms, tests 4ms, environment 222ms, prepare 49ms)

Done in 1.34s.
*.hbs
````
</details>

**13. MarkChapter** 
````
{
 "title": "Writing the graph"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react && cat > /tmp/p/edit.py <<'EOF'
import json, subprocess, glob

def run(*a):
    subprocess.run(['ursus', *a], check=True)

def path(i):
    return glob.glob(f'specgraph/nodes/*/{i}.json')[0]

def edit(i, fn):
    p = path(i); n = json.load(open(p)); fn(n)
    json.dump(n, open(p, 'w'), indent=2, ensure_ascii=False); open(p, 'a').write('\n')

def put(i, **kw):
    edit(i, lambda n: n.update(kw))

def check(file, asserts):
    return [{'command': f'cd apps/react-vite && yarn vitest run {file}', 'asserts': asserts}]

H = 'src/testing/mocks/handlers/__tests__/'
R = 'src/app/routes/app/discussions/__tests__/'

# ---- decision
run('new', 'decision', 'DEC-DISC-PINS', '--title', 'Pins are their own records, one per user and discussion',
    '--category', 'architecture', '--parent', 'DISC',
    '--statement', "The mocked API stores pins in their own `pin` model in src/testing/mocks/db.ts: `{ id, userId, discussionId }`, with `id: primaryKey(String)` set to `${userId}:${discussionId}`, so a user cannot hold two pins on one discussion. The `discussion` model loses its `pinned` field. Handlers compute `pinned` in each response from the requester's pins and persist pin changes with `persistDb('pin')`. The `Discussion` type in src/types/api.ts keeps `pinned: boolean`, now meaning the requester's pin.",
    '--rationale', "A pin belongs to a user and a discussion. As separate records, other users' pins cannot leak into responses that spread the discussion record, and deleting and carrying over work on pins alone.",
    '--verification', f'cd apps/react-vite && yarn vitest run {H}discussions-pin.test.ts',
    '--assert', 'pins of two users on one discussion are separate records and each sees only their own',
    '--assert', 'pinning twice leaves one record')
def f(n):
    n['constraints'] = [
        "Test setup: seed a pin with `db.pin.create({ id: `${userId}:${discussionId}`, userId, discussionId })`. The mock database silently drops unknown fields, so an old `createDiscussion({ pinned: true })` or `db.discussion.update({ data: { pinned } })` pins nothing: such setups must be rewritten.",
        "`persistDb` does nothing when NODE_ENV is `test`: a test of what gets stored calls `vi.stubEnv('NODE_ENV', 'development')`, reads localStorage `msw-db` (one key per model), then `vi.unstubAllEnvs()`. Between tests of one file only localStorage is cleared, not the in-memory db.",
    ]
    n['metadata']['rejected_alternatives'] = [
        {'title': 'A pinnedBy list on the discussion', 'reason': 'Every response spreading the record would expose who pinned it unless each one stripped the list.'},
        {'title': 'Keep pins only in the web client', 'reason': 'The API orders and pages the list, so it has to know the pins of the requester.'},
    ]
edit('DEC-DISC-PINS', f)

# ---- domain
put('DOM-DISC-PIN', title='Personal pin',
    statement="A pin is one user's private mark on one discussion of their team. Pinned is not a property of the dis
... [15505 more characters]
````
<details><summary>result, 2507 chars</summary>

````
created nodes/decisions/DEC-DISC-PINS.json
created nodes/behaviors/DISC-PIN-DELETE.json
created nodes/behaviors/DISC-PIN-MIGRATE.json
created nodes/behaviors/DISC-PIN-HINT.json
created nodes/behaviors/DISC-PIN-SWITCH.json
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 22 node(s))
constrained	API-DISC-PIN	0	Pin and unpin endpoints act on the requester's own pin
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-API-PIN	0	Pin API pins and unpins for the requester only
constrained	DISC-API-WRITE	0	Create and edit requests change nobody's pin
constrained	DISC-PIN-UI	0	Every user pins and unpins from the list and sees only their own
constrained	DISC-PIN-HINT	0	The Discussions page says that pins are personal
constrained	DISC-PIN-SWITCH	0	The next user signing in on the same tab sees only their own pins
implementers	API-DISC-PIN	1	Pin and unpin endpoints act on the requester's own pin
implementers	DISC-API-PIN	1	Pin API pins and unpins for the requester only
implementers	DISC-API-WRITE	1	Create and edit requests change nobody's pin
implementers	DISC-PIN-DELETE	1	Deleting a discussion removes all its pins
implementers	DISC-PIN-MIGRATE	1	Stored shared pins become pins of the team's admins
constrained	DISC-API-PIN	0	Pin API pins and unpins for the requester only
constrained	DISC-PIN-UI	0	Every user pins and unpins from the list and sees only their own
implementers	DISC-API-PIN	1	Pin API pins and unpins for the requester only
specgraph/nodes/domains/DOM-DISC-PIN.json:6:  "statement": "A pin is one user's private mark on one discussion of their team. Pinned is not a property of the discussion: wherever a discussion is retur
specgraph/nodes/policies/POL-DISC-CODE.json:6:  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows
specgraph/nodes/api_contracts/API-DISC-PIN.json:6:  "statement": "PUT {API_URL}/discussions/:discussionId/pin adds the requester's pin, DELETE on the same URL removes it. Neither takes a body, and any
specgraph/nodes/behaviors/DISC-API-PIN.json:34:    "The limit of 3, its message and the admin-only 403 are removed from the handler (`MAX_PINNED`, `setPinned`), with their tests.",
17649 /tmp/p/u1.md
16785 /tmp/p/u2.md
3443
... [7 more characters]
````
</details>

The graph checks clean. Now I'll read both briefs as the developers will get them.


**15. Bash** 
````
cat /tmp/p/u2.md; echo ----------; grep -nE "^#|Named|Rules|Depends|not part|Within|Implements" /tmp/p/u1.md; sed -n '/[Nn]amed/,$p' /tmp/p/u1.md
````
<details><summary>result, 28788 chars</summary>

````
# DISC-PIN-UI [behavior]: Every user pins and unpins from the list and sees only their own

{
  "expectation": "When a signed-in user clicks `Pin` or `Unpin` in a row, the API is called and their list reloads with the new state and order; `Pinned` shows only on rows that user has pinned.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx",
      "asserts": [
        "a USER (not admin): Pin on the oldest row moves it first and shows Pinned and Unpin; Unpin restores order and button",
        "an ADMIN can do the same",
        "each success shows the notification `Discussion Pinned` or `Discussion Unpinned`",
        "a fourth pin succeeds: four rows show Pinned",
        "a discussion pinned only by another user of the team shows no Pinned, has a Pin button and keeps its place",
        "the button shows a loading state while its request runs",
        "a refused request (PUT overridden to 404 `Discussion not found`) shows that message exactly once and no Pinned in the row"
      ]
    }
  ],
  "constraints": [
    "Columns: Title, Created At, View, Pin/Unpin, Delete. A pinned row's title cell holds the title and a separate element whose text is exactly `Pinned`; unpinned rows have no such element.",
    "The button's text and accessible name are exactly `Pin` or `Unpin`. Every signed-in user gets it: remove the ADMIN `Authorization` wrapper in pin-discussion.tsx. Delete stays admin-only, so a USER's row name is `<title> <date> View Pin` and an admin's stays `<title> <date> View Pin Delete Discussion`.",
    "The mutation hooks in src/features/discussions/api invalidate all discussion lists on success (DEC-DISC-URL), as today.",
    "A refused request shows the API's message once: the api client interceptor already raises the error notification, add no second one.",
    "Decided for the owner: the success notifications stay as they are, and pinning is offered only in the list, not on the discussion page."
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct], DOM-DISC-PIN [direct], API-DISC-LIST [direct], API-DISC-PIN [direct], DEC-DISC-URL [direct], DEC-DISC-PINS [direct]
Depends on: DISC-API-PIN, DISC-API-LIST (2 hops)
Within: DISC

# DISC-PIN-HINT [behavior]: The Discussions page says that pins are personal

{
  "expectation": "When a signed-in user opens the Discussions page, it shows the text `Pins are only visible to you.`",
  "verification":
... [26288 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > src/zz.test.tsx <<'EOF'
import { AppProvider } from '@/app/provider';
import { AppRouter } from '@/app/router';
import { db } from '@/testing/mocks/db';
import { createDiscussion, createUser, loginAsUser, rtlRender, screen, userEvent, waitFor } from '@/testing/test-utils';

test('probe', { timeout: 20000 }, async () => {
  const a = await createUser({ role: 'ADMIN' });
  const b = await createUser({ role: 'USER', teamId: a.teamId });
  await createDiscussion({ title: 'Mine', teamId: a.teamId, authorId: a.id, createdAt: 1, pinned: true });
  await loginAsUser(a);
  window.history.pushState({}, '', '/app/discussions');
  rtlRender(<AppProvider><AppRouter /></AppProvider>);
  await screen.findByText('Pinned', {}, { timeout: 8000 });
  await userEvent.click(screen.getByRole('button', { name: 'Open user menu' }));
  await userEvent.click(await screen.findByText('Sign Out'));
  const email = await screen.findByLabelText('Email Address', {}, { timeout: 8000 });
  // change behind the app's back: a fresh request would no longer say Pinned
  db.discussion.update({ where: { title: { equals: 'Mine' } }, data: { pinned: false } });
  await userEvent.type(email, b.email);
  await userEvent.type(screen.getByLabelText('Password'), b.password);
  await userEvent.click(screen.getByRole('button', { name: 'Log in' }));
  await waitFor(() => expect(screen.getByRole('table')).toBeInTheDocument(), { timeout: 8000 });
  console.log('URL', window.location.pathname + window.location.search, 'STALE', !!screen.queryByText('Pinned'));
});
EOF
yarn vitest run src/zz.test.tsx 2>&1 | grep -vE "^\s*$" | head -40; rm src/zz.test.tsx; git status --short
````
<details><summary>result, 5791 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run src/zz.test.tsx
 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite
stderr | src/zz.test.tsx > probe
No `HydrateFallback` element provided to render during initial hydration
stderr | src/zz.test.tsx > probe
Error: Uncaught [Error: useLocation() may be used only in the context of a <Router> component.]
    at reportException (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/helpers/runtime-script-errors.js:66:24)
    at innerInvokeEventListeners (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:353:9)
    at invokeEventListeners (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:286:3)
    at HTMLUnknownElementImpl._dispatch (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:233:9)
    at HTMLUnknownElementImpl.dispatchEvent (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:104:17)
    at HTMLUnknownElement.dispatchEvent (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/generated/EventTarget.js:241:34)
    at Object.invokeGuardedCallbackDev (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:4213:16)
    at invokeGuardedCallback (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:4277:31)
    at beginWork$1 (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:27490:7)
    at performUnitOfWork (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:26599:12) Error: useLocation() may be used only in the context of a <Router> component.
    at invariant (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:327:11)
    at Proxy.useLocation (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4227:3)
    at ProtectedRoute (/work/bulletproof-react/apps/react-vite/src/lib/auth.tsx:80:20)
    at renderWithHooks (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:15486:18)
    at mountIndeterminateComponent (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:20103:13)
    at beginWork (/work/bulletpro
... [3291 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > src/zz.test.tsx <<'EOF'
import { DashboardLayout } from '@/components/layouts';
import { ProtectedRoute } from '@/lib/auth';
import LoginRoute from '@/app/routes/auth/login';
import DiscussionsRoute, { clientLoader } from '@/app/routes/app/discussions/discussions';
import { db } from '@/testing/mocks/db';
import { createDiscussion, createUser, renderApp, screen, userEvent, waitFor } from '@/testing/test-utils';

test('probe', { timeout: 20000 }, async () => {
  const a = await createUser({ role: 'ADMIN' });
  const b = await createUser({ role: 'USER', teamId: a.teamId });
  await createDiscussion({ title: 'Mine', teamId: a.teamId, authorId: a.id, createdAt: 1, pinned: true });
  const path = '/app/discussions';
  const { router } = await renderApp(
    <ProtectedRoute><DashboardLayout><DiscussionsRoute /></DashboardLayout></ProtectedRoute>,
    { user: a, path, url: path, clientLoader, routes: [{ path: '/auth/login', element: <LoginRoute /> }, { path: '/', element: <p>home</p> }] },
  );
  await screen.findByText('Pinned', {}, { timeout: 8000 });
  await userEvent.click(screen.getByRole('button', { name: 'Open user menu' }));
  await userEvent.click(await screen.findByText('Sign Out'));
  const email = await screen.findByLabelText('Email Address', {}, { timeout: 8000 });
  console.log('URL', router.state.location.pathname + router.state.location.search);
  db.discussion.update({ where: { title: { equals: 'Mine' } }, data: { pinned: false } });
  await userEvent.type(email, b.email);
  await userEvent.type(screen.getByLabelText('Password'), b.password);
  await userEvent.click(screen.getByRole('button', { name: 'Log in' }));
  await waitFor(() => expect(screen.getByRole('table')).toBeInTheDocument(), { timeout: 8000 });
  console.log('URL', router.state.location.pathname, 'STALE', !!screen.queryByText('Pinned'));
});
EOF
yarn vitest run src/zz.test.tsx 2>&1 | grep -vE "^\s*$|^\s+at " | head -30; rm src/zz.test.tsx; git status --short | grep -v specgraph
````
<details><summary>result, 663 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run src/zz.test.tsx
 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite
stderr | src/zz.test.tsx > probe
No `HydrateFallback` element provided to render during initial hydration
stdout | src/zz.test.tsx > probe
URL /auth/login?redirectTo=%2Fapp%2Fdiscussions
 ✓ src/zz.test.tsx  (1 test) 1246ms
   ✓ probe 1245ms
stdout | src/zz.test.tsx > probe
URL /app/discussions STALE true
 Test Files  1 passed (1)
      Tests  1 passed (1)
   Start at  18:30:49
   Duration  3.30s (transform 537ms, setup 508ms, collect 860ms, tests 1.25s, environment 242ms, prepare 85ms)
Done in 3.75s.
````
</details>

That works, and it confirms the leak: after A signs out and B logs in, B is still shown A's `Pinned`. Correcting the node's test hint to the approach that runs.


**18. Bash** 
````
cd /work/bulletproof-react && python3 -I - <<'EOF'
import json
p='specgraph/nodes/behaviors/DISC-PIN-SWITCH.json'
n=json.load(open(p))
n['constraints'][-1]="For the test: `renderApp` with `<ProtectedRoute><DashboardLayout><DiscussionsRoute/></DashboardLayout></ProtectedRoute>` at /app/discussions, the discussions `clientLoader`, and extra routes for /auth/login and /auth/register works; signing out leads to the login page with redirectTo set to the discussions page. Rendering `AppRouter` from src/app/router.tsx does not work under Vitest (router context error). A team to register into must exist in `db.team`."
json.dump(n,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
EOF
ursus fmt; ursus pin; ursus check --strict && ursus fmt --check && ursus lint
mkdir -p /work/handoff
cat > /work/handoff/units.json <<'EOF'
{"units": [
  {"id": "U1", "title": "Personal pins in the mocked API: per-user records, endpoints, delete, carry-over of stored data", "nodes": ["DISC-API-LIST", "DISC-API-PIN", "DISC-API-WRITE", "DISC-PIN-DELETE", "DISC-PIN-MIGRATE"]},
  {"id": "U2", "title": "Personal pins in the web client: buttons for everyone, personal-pin text, no carry-over between users on one tab", "nodes": ["DISC-PIN-UI", "DISC-PIN-HINT", "DISC-PIN-SWITCH"]}
]}
EOF
cat > /work/handoff/worklog.md <<'EOF'
# Work log

No problems with ursus, its docs or the format that needed a workaround.
EOF
python3 -I -c "import json;json.load(open('/work/handoff/units.json'))" && git add specgraph && git commit -q -F - <<'EOF'
spec: pins are personal

Spec ahead of code: the changed and new nodes are not yet implemented.
Their verifications name tests the implementers add or rewrite.

Open decisions:
- Pins are stored as their own records (DEC-DISC-PINS).
- Carry-over goes to the admins present when the old data is loaded; a
  team without an admin loses its pins (DISC-PIN-MIGRATE).
- The page says "Pins are only visible to you." (DISC-PIN-HINT).
- Cached lists are dropped when the signed-in user changes
  (DISC-PIN-SWITCH).
- Deleting a user leaves their (invisible) pins in the data (DOM-DISC-PIN).
- Pin endpoints: 401 and 404 only; no 403 and no limit (API-DISC-PIN).

Not yet failing or passing: DEC-DISC-PINS, DISC-API-LIST, DISC-API-PIN,
DISC-API-WRITE, DISC-PIN-DELETE, DISC-PIN-MIGRATE, DISC-PIN-UI,
DISC-PIN-HINT, DISC-PIN-SWITCH.
EOF
git status --short; git show --stat HEAD | tail -20
````
<details><summary>result, 1336 chars</summary>

````
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 22 node(s))

 specgraph/graph.json                             | 25 +++++++++++++
 specgraph/nodes/api_contracts/API-DISC-LIST.json |  6 ++--
 specgraph/nodes/api_contracts/API-DISC-PIN.json  |  4 +--
 specgraph/nodes/behaviors/DISC-API-LIST.json     |  8 +++--
 specgraph/nodes/behaviors/DISC-API-PIN.json      | 28 +++++++++------
 specgraph/nodes/behaviors/DISC-API-WRITE.json    | 13 +++----
 specgraph/nodes/behaviors/DISC-PIN-DELETE.json   | 30 ++++++++++++++++
 specgraph/nodes/behaviors/DISC-PIN-HINT.json     | 20 +++++++++++
 specgraph/nodes/behaviors/DISC-PIN-MIGRATE.json  | 35 ++++++++++++++++++
 specgraph/nodes/behaviors/DISC-PIN-SWITCH.json   | 26 ++++++++++++++
 specgraph/nodes/behaviors/DISC-PIN-UI.json       | 24 +++++++------
 specgraph/nodes/decisions/DEC-DISC-PINS.json     | 45 ++++++++++++++++++++++++
 specgraph/nodes/decisions/DEC-DISC-URL.json      |  3 +-
 specgraph/nodes/domains/DOM-DISC-LIST.json       |  5 +--
 specgraph/nodes/domains/DOM-DISC-PIN.json        |  9 +++--
 specgraph/nodes/features/DISC.json               |  9 +++--
 specgraph/nodes/policies/POL-DISC-CODE.json      |  2 +-
 17 files changed, 248 insertions(+), 44 deletions(-)
````
</details>

**19. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Minor. Vitest with the real `AppRouter`.** Tried: a throwaway test rendering `AppRouter` inside `AppProvider`, to check a test hint for DISC-PIN-SWITCH. Happened: `useLocation() may be used only in the context of a <Router>` (probably `react-router/dom` loading a second router context). Wanted: to drive the app as it ships. Did: used `renderApp` with extra routes, which worked, and wrote that into the node.
- ursus, its docs and the format: nothing needed a workaround.
EOF
git log -1 --format=%B | sed 's/^Not yet failing or passing:/Nodes the code does not satisfy yet:/' | git commit --amend -q -F - && git log -1 --format=%B && git status --short
````
<details><summary>result, 891 chars</summary>

````
spec: pins are personal

Spec ahead of code: the changed and new nodes are not yet implemented.
Their verifications name tests the implementers add or rewrite.

Open decisions:
- Pins are stored as their own records (DEC-DISC-PINS).
- Carry-over goes to the admins present when the old data is loaded; a
  team without an admin loses its pins (DISC-PIN-MIGRATE).
- The page says "Pins are only visible to you." (DISC-PIN-HINT).
- Cached lists are dropped when the signed-in user changes
  (DISC-PIN-SWITCH).
- Deleting a user leaves their (invisible) pins in the data (DOM-DISC-PIN).
- Pin endpoints: 401 and 404 only; no 403 and no limit (API-DISC-PIN).

Nodes the code does not satisfy yet: DEC-DISC-PINS, DISC-API-LIST, DISC-API-PIN,
DISC-API-WRITE, DISC-PIN-DELETE, DISC-PIN-MIGRATE, DISC-PIN-UI,
DISC-PIN-HINT, DISC-PIN-SWITCH.
````
</details>

The spec graph now describes personal pins, committed as one graph-only commit. `ursus check --strict`, `fmt --check` and `lint` are clean. No product code or tests changed, so the new and changed checks don't pass yet.

The work is split into two units in `/work/handoff/units.json`: U1 is the mocked API, including carrying over existing pins; U2 is the web client.

**Added**
- `DEC-DISC-PINS`: each pin is its own record, one per user and discussion.
- `DISC-PIN-DELETE`: deleting a discussion removes everyone's pins on it.
- `DISC-PIN-MIGRATE`: today's pins go to the team's admins, once, so an unpinned one doesn't come back on reload.
- `DISC-PIN-HINT`: the page says pins are personal.
- `DISC-PIN-SWITCH`: the next person to sign in on the same tab doesn't see the previous person's pins.

**Changed**
- The pin rules, both API contracts, list ordering, the pin API, create/edit and the list buttons now work per user.
- The code conventions node now says tests of the old rules are rewritten to test the new ones.

**Removed:** the limit of 3 and admin-only pinning, as rules. No nodes were deleted.

**Something the request didn't mention:** today, if one person signs out and another signs in on the same tab, the second is shown the first one's cached list. I reproduced this with a throwaway test, which showed the old `Pinned` label still there. With personal pins that would break "only they see it", so `DISC-PIN-SWITCH` requires fixing it.

**Decisions I took for you**
- **Making it clear a pin is your own:** the Discussions page shows "Pins are only visible to you." Button names, the "Pinned" label and notification titles stay the same.
- **Who gets today's pins:** people who are admins when the old data is first loaded. Later admins get none, and a team with no admin loses its old pins.
- **Deleted users:** their pins stay in the data, where nobody can see them.
- **API refusals:** only "not signed in" (401) and "discussion not found" (404) remain.
- **Carry-over in the file-based mock server:** it applies there as well as in the browser.

**What I couldn't express well:** `ursus` can't mark a node as specified but not yet built, so I listed those nodes in the commit message. Test setup tips, such as how to seed a pin, are written as constraints on `DEC-DISC-PINS`, though they aren't really requirements.

The work log has one minor entry: the app's real router wouldn't run under Vitest, so the node tells the developer which test setup does work.
