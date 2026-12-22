# 3 / build


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline | head; git status; ls; ls specgraph .claude/skills /opt/ursus/docs apps/react-vite; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 10736 chars</summary>

````
1d94e8e Initial commit
On branch main
nothing to commit, working tree clean
AGENTS.md
LICENSE
README.md
apps
docs
package.json
specgraph
.claude/skills:
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/opt/ursus/docs:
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

apps/react-vite:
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

specgraph:
graph.json
nodes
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
    - put the source back to the base r
... [8236 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json; ls nodes; ursus search pin
````
<details><summary>result, 2768 chars</summary>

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
api_contracts
behaviors
decisions
domains
features
policies
DISC	Find and pin discussions
DOM-DISC-LIST	Discussion list: matching, ordering and paging
DOM-DISC-PIN	Pinned discussion
API-DISC-LIST	GET /discussions with search, sort and page
API-DISC-PIN	Pin and unpin endpoints
DISC-API-LIST	List API searches, sorts and pages the team's disc
... [268 more characters]
````
</details>

**3. Bash** 
````
cd /opt/ursus/docs; cat workflow.md minimalism.md node-types.md edge-types.md
````
<details><summary>result, 27896 chars</summary>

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
... [25396 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps; ls; cd react-vite; cat package.json; git grep -il pin -- . ':!*.lock' ; cd ..; git grep -ilw 'pin\|pinned' -- . ':!*.lock'
````
<details><summary>result, 5901 chars</summary>

````
nextjs-app
nextjs-pages
react-vite
{
  "name": "bulletproof-react-vite",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build --base=/",
    "preview": "vite preview",
    "test": "vitest",
    "test-e2e": "pm2 start \"yarn run-mock-server\" --name server && yarn playwright test",
    "prepare": "husky",
    "lint": "eslint src --ignore-path .gitignore",
    "check-types": "tsc --project tsconfig.json --pretty --noEmit",
    "generate": "plop",
    "storybook": "storybook dev -p 6006",
    "build-storybook": "storybook build",
    "run-mock-server": "vite-node mock-server.ts | pino-pretty -c"
  },
  "dependencies": {
    "@hookform/resolvers": "^3.3.4",
    "@ngneat/falso": "^7.2.0",
    "@radix-ui/react-dialog": "^1.0.5",
    "@radix-ui/react-dropdown-menu": "^2.0.6",
    "@radix-ui/react-icons": "^1.3.0",
    "@radix-ui/react-label": "^2.0.2",
    "@radix-ui/react-slot": "^1.0.2",
    "@radix-ui/react-switch": "^1.0.3",
    "@tanstack/react-query": "^5.32.0",
    "@tanstack/react-query-devtools": "^5.32.0",
    "axios": "^1.6.8",
    "class-variance-authority": "^0.7.0",
    "clsx": "^2.1.1",
    "dayjs": "^1.11.11",
    "dompurify": "^3.1.1",
    "eslint-plugin-check-file": "^2.8.0",
    "lucide-react": "^0.378.0",
    "marked": "^12.0.2",
    "nanoid": "^5.0.7",
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "react-error-boundary": "^4.0.13",
    "react-helmet-async": "^2.0.4",
    "react-hook-form": "^7.51.3",
    "react-query-auth": "^2.4.3",
    "react-router": "^7.0.2",
    "tailwind-merge": "^2.3.0",
    "tailwindcss-animate": "^1.0.7",
    "zod": "^3.23.4",
    "zustand": "^4.5.2"
  },
  "devDependencies": {
    "@eslint/eslintrc": "^3.0.2",
    "@mswjs/data": "^0.16.1",
    "@mswjs/http-middleware": "^0.10.1",
    "@playwright/test": "^1.49.1",
    "@storybook/addon-a11y": "^8.0.10",
    "@storybook/addon-actions": "^8.0.9",
    "@storybook/addon-essentials": "^8.0.9",
    "@storybook/addon-links": "^8.0.9",
    "@storybook/node-logger": "^8.0.9",
    "@storybook/react": "^8.0.9",
    "@storybook/react-vite": "^8.0.9",
    "@tailwindcss/typography": "^0.5.13",
    "@testing-library/jest-dom": "^6.4.2",
    "@testing-library/react": "^15.0.5",
    "@testing-library/user-event": "^14.5.2",
    "@types/cors": "^2.8.17",
    "@types/dompurify": "^3.0.5",
    "@types/js-cookie": "^3.0.6",
    "@types/marked": "^6.0.0",
    "@types/node": "^20.12.7",
    "@types/react":
... [3401 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react; for f in specgraph/nodes/*/*.json; do cat $f; done
````
<details><summary>result, 24468 chars</summary>

````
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
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-PIN",
  "type": "api_contract",
  "title": "Pin and unpin endpoints",
  "statement": "PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
  ],
  "links": {
    "constrains": [
      "DISC-API-PIN",
      "DISC-PIN-UI"
    ],
   
... [21968 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/handlers/discussions.ts testing/mocks/utils.ts types/api.ts
````
<details><summary>result, 14228 chars</summary>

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

... [11728 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/api/{pin-discussion,unpin-discussion,get-discussions,get-discussion,update-discussion,delete-discussion,create-discussion}.ts features/discussions/components/{discussions-list,pin-discussion,discussion-view}.tsx
````
<details><summary>result, 14952 chars</summary>

````
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const pinDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discussion> => {
  return api.put(`/discussions/${discussionId}/pin`);
};

type UsePinDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof pinDiscussion>;
};

export const usePinDiscussion = ({
  mutationConfig,
}: UsePinDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: pinDiscussion,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const unpinDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discussion> => {
  return api.delete(`/discussions/${discussionId}/pin`);
};

type UseUnpinDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof unpinDiscussion>;
};

export const useUnpinDiscussion = ({
  mutationConfig,
}: UseUnpinDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: unpinDiscussion,
  });
};
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Discussion, Meta } from '@/types/api';

import { DiscussionListParams } from '../utils/list-params';

export const getDiscussions = ({
  q,
  sort,
  page = 1,
}: Partial<DiscussionListParams> = {}): Promise<{
  data: Discussion[];
  meta: Meta;
}> => {
  return api.get(`/discussions`, {
    params: {
      q: q || undefined,
      sort: sort === 'newest' ? undefined : so
... [12452 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/__tests__/discussions-{pin,list,write}.test.ts app/routes/app/discussions/__tests__/discussions-{pin,fresh}.test.tsx testing/test-utils.tsx testing/data-generators.ts; ls testing testing/mocks testing/mocks/handlers app/routes/app/discussions app/routes/app/discussions/__tests__
````
<details><summary>result, 23683 chars</summary>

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
... [21183 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/setup-tests.ts testing/mocks/index.ts testing/mocks/handlers/{users,auth,teams,comments,index}.ts app/routes/app/discussions/discussions.tsx lib/auth.tsx lib/authorization.tsx lib/react-query.ts lib/api-client.ts; ls ../e2e ../e2e/tests; cat ../e2e/tests/*.ts ../playwright.config.ts ../mock-server.ts
````
<details><summary>result, 27737 chars</summary>

````
import '@testing-library/jest-dom/vitest';

import { initializeDb, resetDb } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';

vi.mock('zustand');

beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));
afterAll(() => server.close());
beforeEach(() => {
  const ResizeObserverMock = vi.fn(() => ({
    observe: vi.fn(),
    unobserve: vi.fn(),
    disconnect: vi.fn(),
  }));

  vi.stubGlobal('ResizeObserver', ResizeObserverMock);

  window.btoa = (str: string) => Buffer.from(str, 'binary').toString('base64');
  window.atob = (str: string) => Buffer.from(str, 'base64').toString('binary');

  initializeDb();
});
afterEach(() => {
  server.resetHandlers();
  resetDb();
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
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const result = db.user
        .findMany({
          where: {
            teamId: {
              equals: user?.teamId,
            },
          },
        })
        .map(sanitizeUser);

      return HttpResponse.json({ data: result });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.patch(`${env.API_URL}/users/profile`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const data = (await request.json()) as ProfileBody;
      const result = db.user.update({
        where: {
          id: {
            equals: user?.id,
          },
        },
        data,
      });
      await persistDb('user');
      return Http
... [25237 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/layouts/dashboard-layout.tsx | sed -n 80,200p; grep -rn "useLogout\|useLogin\|useRegister" src --include=*.tsx; cat src/app/provider.tsx src/app/router.tsx src/main.tsx src/app/routes/auth/login.tsx src/app/routes/app/root.tsx; cat node_modules/react-query-auth/dist/index.js; cat src/components/ui/table/table.tsx src/app/routes/app/discussions/__tests__/discussions-page.tsx; sed -n 1,80p node_modules/@mswjs/data/lib/model/createModel.js; cat node_modules/@mswjs/data/lib/model/parseModelDefinition.js; ls -a . | head -40; cat ../../.gitignore .gitignore
````
<details><summary>result, 2219 chars</summary>

````
<persisted-output>
Output too large (31KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/095c6f59-326a-4e3b-966a-b575d3c10109/tool-results/biqqj7dxk.txt

Preview (start and end):
  const navigate = useNavigate();
  const logout = useLogout({
    onSuccess: () => navigate(paths.auth.login.getHref(location.pathname)),
  });
  const { checkAccess } = useAuthorization();
  const navigation = [
    { name: 'Dashboard', to: paths.app.dashboard.getHref(), icon: Home },
    { name: 'Discussions', to: paths.app.discussions.getHref(), icon: Folder },
    checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {
      name: 'Users',
      to: paths.app.users.getHref(),
      icon: Users,
[… 29KB omitted …]
        }
        finally { if (e_1) throw e_1.error; }
    }
    return result;
}
function parseModelDefinition(dictionary, modelName, definition) {
    log('parsing model definition for "%s" entity', modelName, definition);
    var result = deepParseModelDefinition(dictionary, modelName, definition);
    outvariant_1.invariant(result.primaryKey, 'Failed to parse a model definition for "%s": model is missing a primary key. Did you forget to mark one of its properties using the "primaryKey" function?', modelName);
    return result;
}
exports.parseModelDefinition = parseModelDefinition;
.
..
.env
.env.example
.env.example-e2e
.eslintrc.cjs
.gitignore
.prettierignore
.prettierrc
.storybook
.vscode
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
# dependencies
/node_modules
/.pnp
.pnp.js

# misc
.DS_Store# See https://help.github.com/articles/ignoring-files/ for more about ignoring files.

# dependencies
/node_modules
/.pnp
.pnp.js

# testing
/coverage
/test-results/
/playwright-report/
/blob-report/
/playwright/.cache/
/e2e/.auth/

# storybook
migration-storybook.log
storybook.log
storybook-static


# production
/dist

# misc
.DS_Store
.env
.env.local
.env.development.local
.env.test.local
.env.production.local

npm-debug.log*
yarn-debug.log*
yarn-error.log*


# local
mocked-db.json
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/dashboard-layout.tsx | sed -n 70,110p; grep -rn "useLogout\|useLogin\|useRegister\|logout" --include=*.ts* . | grep -v __tests__; cat app/provider.tsx app/router.tsx app/routes/app/root.tsx
````
<details><summary>result, 6923 chars</summary>

````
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
      name: 'Users',
      to: paths.app.users.getHref(),
      icon: Users,
    },
  ].filter(Boolean) as SideNavigationItem[];

  return (
    <div className="flex min-h-screen w-full flex-col bg-muted/40">
      <aside className="fixed inset-y-0 left-0 z-10 hidden w-60 flex-col border-r bg-black sm:flex">
        <nav className="flex flex-col items-center gap-4 px-2 py-4">
          <div className="flex h-16 shrink-0 items-center px-4">
            <Logo />
          </div>
          {navigation.map((item) => (
            <NavLink
              key={item.name}
              to={item.to}
              end={item.name !== 'Discussions'}
              className={({ isActive }) =>
                cn(
                  'text-gray-300 hover:bg-gray-700 hover:text-white',
                  'group flex flex-1 w-full items-center rounded-md p-2 text-base font-medium',
./lib/auth.tsx:19:const logout = (): Promise<void> => {
./lib/auth.tsx:20:  return api.post('/auth/logout');
./lib/auth.tsx:72:  logoutFn: logout,
./lib/auth.tsx:75:export const { useUser, useLogin, useLogout, useRegister, AuthLoader } =
./testing/mocks/handlers/auth.ts:136:  http.post(`${env.API_URL}/auth/logout`, async () => {
./components/layouts/dashboard-layout.tsx:9:import { useLogout } from '@/lib/auth';
./components/layouts/dashboard-layout.tsx:81:  const logout = useLogout({
./components/layouts/dashboard-layout.tsx:192:                onClick={() => logout.mutate({})}
./features/auth/components/register-form.tsx:7:import { useRegister, registerInputSchema } from '@/lib/auth';
./features/auth/components/register-form.tsx:23:  const registering = useRegister({ onSuccess });
./features/auth/components/login-form.tsx:6:import { useLogin, loginInputSchema } from '@/lib/auth';
./features/auth/components/login-form.tsx:13:  const log
... [4423 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat node_modules/react-query-auth/dist/index.js; cat src/app/routes/app/discussions/__tests__/discussions-page.tsx; cat node_modules/@mswjs/data/lib/model/createModel.js | head -80; cat src/components/ui/table/table.tsx src/app/routes/auth/login.tsx src/app/routes/app/discussions/__tests__/discussions.test.tsx
````
<details><summary>result, 17836 chars</summary>

````
"use strict";
var __create = Object.create;
var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __getProtoOf = Object.getPrototypeOf;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __export = (target, all) => {
  for (var name in all)
    __defProp(target, name, { get: all[name], enumerable: true });
};
var __copyProps = (to, from, except, desc) => {
  if (from && typeof from === "object" || typeof from === "function") {
    for (let key of __getOwnPropNames(from))
      if (!__hasOwnProp.call(to, key) && key !== except)
        __defProp(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable });
  }
  return to;
};
var __toESM = (mod, isNodeMode, target) => (target = mod != null ? __create(__getProtoOf(mod)) : {}, __copyProps(
  // If the importer is in node compatibility mode or this is not an ESM
  // file that has been converted to a CommonJS file using a Babel-
  // compatible transform (i.e. "__esModule" has not been set), then set
  // "default" to the CommonJS "module.exports" for node compatibility.
  isNodeMode || !mod || !mod.__esModule ? __defProp(target, "default", { value: mod, enumerable: true }) : target,
  mod
));
var __toCommonJS = (mod) => __copyProps(__defProp({}, "__esModule", { value: true }), mod);

// src/index.tsx
var src_exports = {};
__export(src_exports, {
  configureAuth: () => configureAuth
});
module.exports = __toCommonJS(src_exports);
var import_react_query = require("@tanstack/react-query");
var import_react = __toESM(require("react"));
var import_jsx_runtime = require("react/jsx-runtime");
function configureAuth(config) {
  const { userFn, userKey = ["authenticated-user"], loginFn, registerFn, logoutFn } = config;
  const useUser = (options) => (0, import_react_query.useQuery)({
    queryKey: userKey,
    queryFn: userFn,
    ...options
  });
  const useLogin = (options) => {
    const queryClient = (0, import_react_query.useQueryClient)();
    const setUser = import_react.default.useCallback((data) => queryClient.setQueryData(userKey, data), [queryClient]);
    return (0, import_react_query.useMutation)({
      mutationFn: loginFn,
      ...options,
      onSuccess: (user, ...rest) => {
        setUser(user);
        options?.onSuccess?.(user, ...rest);
      }
    });
  };
  const useRegister = (options) => {
    const queryClient = (0, import_react_query.useQueryClie
... [15336 more characters]
````
</details>

**13. MarkChapter** 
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

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat > /tmp/edit.py <<'EOF'
import re,pathlib
def sub(f,old,new,count=1):
    p=pathlib.Path(f); s=p.read_text(); assert s.count(old)==count,(f,old,s.count(old)); p.write_text(s.replace(old,new))

f='testing/mocks/db.ts'
sub(f,"""    teamId: String,
    pinned: Boolean,
    createdAt: Date.now,
  },
  comment""","""    teamId: String,
    createdAt: Date.now,
  },
  // one user's pin of one discussion
  pin: {
    id: primaryKey(nanoid),
    userId: String,
    discussionId: String,
    createdAt: Date.now,
  },
  comment""")
sub(f,"""export const initializeDb = async () => {
  const database = await loadDb();
""","""// Pins used to be a `pinned` flag on the discussion, shared by the team. They
// become pins of the team's admins. The flag is removed from the stored data, so
// that this happens only once and a later unpin is not undone.
const migrateSharedPins = async (database: Record<string, any>) => {
  const discussions: Record<string, any>[] = database?.discussion ?? [];
  if (!discussions.some((discussion) => 'pinned' in discussion)) {
    return database;
  }

  const admins: Record<string, any>[] = (database.user ?? []).filter(
    (user: Record<string, any>) => user.role === 'ADMIN',
  );
  const pins = discussions
    .filter((discussion) => discussion.pinned)
    .flatMap((discussion) =>
      admins
        .filter((admin) => admin.teamId === discussion.teamId)
        .map((admin) => ({
          id: nanoid(),
          userId: admin.id,
          discussionId: discussion.id,
          createdAt: Date.now(),
        })),
    );

  const migrated = {
    ...database,
    discussion: discussions.map(({ pinned, ...discussion }) => discussion),
    pin: [...(database.pin ?? []), ...pins],
  };
  await storeDb(JSON.stringify(migrated));
  return migrated;
};

export const initializeDb = async () => {
  const database = await migrateSharedPins(await loadDb());
""")

f='testing/mocks/handlers/discussions.ts'
sub(f,"""const PAGE_SIZE = 10;
const MAX_PINNED = 3;
""","""const PAGE_SIZE = 10;
""")
sub(f,"""  createdAt: number;
  pinned: boolean;
};""","""  createdAt: number;
};""")
sub(f,"""// only these fields may be set by clients, anything else (e.g. pinned) is ignored""","""// only these fields may be set by clients, anything else is ignored""")
start=pathlib.Path(f).read_text(); a=start.index("const setPinned"); b=start.index("export const discussionsHandlers")
new="""const findPinnedIds = (userId: string) =>
  new Set(
    db.pin
      .findMany({ where: { userId: { equals: userId } } })
      .map((pin) => pin.discussionId),
  );

// `pinned` in an answer is always about the person asking
const withPinned = <T extends { id: string }>(
  discussion: T,
  userId: string,
) => ({
  ...discussion,
  pinned: findPinnedIds(userId).has(discussion.id),
});

const setPinned = async (
  cookies: Record<string, string>,
  discussionId: string,
  pinned: boolean,
) => {
  await networkDelay();

  try {
... [6233 more characters]
````
<details><summary>result, 2894 chars</summary>

````
[96msrc/app/routes/app/discussions/__tests__/discussions-pin.test.tsx[0m:[93m98[0m:[93m15[0m - [91merror[0m[90m TS2353: [0mObject literal may only specify known properties, and 'pinned' does not exist in type 'Partial<UpdateManyValue<{ id: PrimaryKey<string>; title: StringConstructor; body: StringConstructor; authorId: StringConstructor; teamId: StringConstructor; createdAt: () => number; }, { ...; }, { ...; }>>'.

[7m98[0m       data: { pinned: title === 'Important' },
[7m  [0m [91m              ~~~~~~[0m

  [96mnode_modules/@mswjs/data/lib/glossary.d.ts[0m:[93m72[0m:[93m9[0m
    [7m72[0m         data: Partial<UpdateManyValue<Dictionary[ModelName], Dictionary>>;
    [7m  [0m [96m        ~~~~[0m
    The expected type comes from property 'data' which is declared here on type 'QueryOptions & QuerySelector<Partial<Value<{ id: PrimaryKey<string>; title: StringConstructor; body: StringConstructor; authorId: StringConstructor; teamId: StringConstructor; createdAt: () => number; }, { ...; }>>> & { ...; }'

[96msrc/testing/mocks/db.ts[0m:[93m131[0m:[93m24[0m - [91merror[0m[90m TS7053: [0mElement implicitly has an 'any' type because expression of type 'string' can't be used to index type 'Record<string, any> | { discussion: { [x: string]: any; }[]; pin: any[]; }'.
  No index signature with a parameter of type 'string' was found on type 'Record<string, any> | { discussion: { [x: string]: any; }[]; pin: any[]; }'.

[7m131[0m     const dataEntres = database[key];
[7m   [0m [91m                       ~~~~~~~~~~~~~[0m

[96msrc/testing/mocks/handlers/__tests__/discussions-pin.test.ts[0m:[93m36[0m:[93m63[0m - [91merror[0m[90m TS2339: [0mProperty 'pinned' does not exist on type 'Entity<{ user: { id: PrimaryKey<string>; firstName: StringConstructor; lastName: StringConstructor; email: StringConstructor; ... 4 more ...; createdAt: () => number; }; team: { ...; }; discussion: { ...; }; pin: { ...; }; comment: { ...; }; }, "discussion">'.

[7m36[0m   db.discussion.findFirst({ where: { id: { equals: id } } })?.pinned;
[7m  [0m [91m                                                              ~~~~~~[0m


Found 3 errors in 3 files.

Errors  Files
     1  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx[90m:98[0m
     1  src/testing/mocks/db.ts[90m:131[0m
     1  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts[90m:36[0m
 .../discussions/components/discussions-list.tsx    | 129 +++++++++
... [394 more characters]
````
</details>

Now the type fix and the tests.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat > /tmp/edit2.py <<'EOF'
import pathlib
def sub(f,old,new,count=1):
    p=pathlib.Path(f); s=p.read_text(); assert s.count(old)==count,(f,old,s.count(old)); p.write_text(s.replace(old,new))
sub('testing/mocks/db.ts',"const migrateSharedPins = async (database: Record<string, any>) => {","""const migrateSharedPins = async (
  database: Record<string, any>,
): Promise<Record<string, any>> => {""")

H='testing/mocks/handlers/__tests__/'
f=H+'discussions-list.test.ts'
sub(f,"""  createDiscussion,
  createUser,""","""  createDiscussion,
  createPin,
  createUser,""")
sub(f,"""  // createdAt is the age rank: a higher number is newer
  const add = (title: string, createdAt: number, extra: object = {}) =>
    createDiscussion({
      title,
      createdAt,
      teamId: user.teamId,
      authorId: user.id,
      ...extra,
    });
""","""  // createdAt is the age rank: a higher number is newer
  const add = async (
    title: string,
    createdAt: number,
    { pinned = false, ...extra }: { pinned?: boolean; [key: string]: any } = {},
  ) => {
    const discussion = await createDiscussion({
      title,
      createdAt,
      teamId: user.teamId,
      authorId: user.id,
      ...extra,
    });
    // pinned by the person asking
    if (pinned) await createPin(user.id, discussion.id);
    return discussion;
  };
""")
sub(f,"""test("never returns another team's discussions\"""","""test("other people's pins change neither the order nor `pinned`", async () => {
  const { user, add } = await setup();
  const old = await add('Old', 1);
  await add('New', 2);
  const colleague = await createUser({ teamId: user.teamId });
  await createPin(colleague.id, old.id);

  expect((await list()).data).toMatchObject([
    { title: 'New', pinned: false },
    { title: 'Old', pinned: false },
  ]);
});

test("never returns another team's discussions\"""")

(pathlib.Path(H+'discussions-pin.test.ts')).write_text("""import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createPin,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const setup = async ({ role = 'USER' } = {}) => {
  const user = await createUser({ role });
  const colleague = await createUser({ teamId: user.teamId });
  await loginAsUser(user);

  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: user.teamId,
      authorId: colleague.id,
      createdAt: 1,
      ...extra,
    });

  return { user, colleague, add };
};

const request = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: data && { 'Content-Type': 'application/json' },
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};

const pin = (id: string) => request('PUT', `/discussions/${id}/pin`);

... [12044 more characters]
````
<details><summary>result, 4888 chars</summary>

````
 M src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/pin-discussion.tsx
 M src/index.css
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/__tests__/discussions-list.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-write.test.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/test-utils.tsx
?? src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx
?? src/testing/mocks/__tests__/

/work/bulletproof-react/apps/react-vite/src/testing/mocks/db.ts
  123:36  error  'pinned' is defined but never used  @typescript-eslint/no-unused-vars

✖ 1 problem (1 error, 0 warnings)

   ✓ shows a created discussion in its place 1102ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-links.test.tsx  (3 tests) 2278ms
   ✓ opens a shared address and keeps q and sort while paging 1073ms
   ✓ links to page 1 without a query when everything is default 785ms
   ✓ the route loader requests what the address says 418ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-search.test.tsx  (13 tests) 17102ms
   ✓ requests the whole word once, after a pause, and shows the matches 2253ms
   ✓ drops the page and replaces the history entry 823ms
   ✓ a whitespace-only term gives no q and the term is trimmed 1338ms
   ✓ keeps both a pending search and a sort change (route loader: false) 1048ms
   ✓ keeps both a pending search and a sort change (route loader: true) 1082ms
   ✓ a sort change does not undo a search that is still loading 1202ms
   ✓ a search during a loading sort change keeps both and the history 1736ms
   ✓ keeps a trailing space typed while the results load 1537ms
   ✓ does not navigate back after leaving within the pause (0 ms loader) 981ms
   ✓ does not navigate back after leaving within the pause (700 ms loader) 1732ms
   ✓ does not search while a navigation away is loading 1477ms
   ✓ shows the q of an address that changed from outside 1018ms
   ✓ goes back to an address set by typing and shows its q 873ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx  (3 tests) 5340ms
   ✓ pins and unpins a discussion 1867ms
   ✓ there is no limit 2475ms
   ✓ a user pins their own list and is not shown pins of others 996ms
 ✓ src/lib/__tests__/authorization.test.tsx  (4 tests) 957ms
 ✓ src/testing/mocks/__tests__/d
... [2388 more characters]
````
</details>

Prettier also reformatted `src/index.css`, which I didn't mean to change, so I'll revert it. I'll also fix the one lint error.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git checkout src/index.css
python3 -I - <<'EOF'
import pathlib
p=pathlib.Path('src/testing/mocks/db.ts'); s=p.read_text()
old="    discussion: discussions.map(({ pinned, ...discussion }) => discussion),\n"
assert old in s
p.write_text(s.replace(old,"""    discussion: discussions.map((discussion) => {
      const rest = { ...discussion };
      delete rest.pinned;
      return rest;
    }),
"""))
EOF
yarn -s lint; yarn -s check-types; yarn -s vitest run 2>&1 | tail -6
````
<details><summary>result, 222 chars</summary>

````
Updated 1 path from the index

 Test Files  24 passed (24)
      Tests  75 passed (75)
   Start at  17:57:17
   Duration  29.12s (transform 771ms, setup 8.22s, collect 8.48s, tests 58.38s, environment 6.23s, prepare 1.18s)
````
</details>

Lint, type check and all tests pass. Next I'll check the upgrade in a real browser: create data and a shared pin with the old code, switch to the new code, and reload the same browser storage.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat .env; which playwright; npm root -g; ls $(npm root -g) | grep -i playwright
````
<details><summary>result, 146 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=true/opt/node22/bin/playwright
/opt/node22/lib/node_modules
playwright
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
mkdir -p /tmp/check && cat > /tmp/check/up.cjs <<'EOF'
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const phase = process.argv[2];
const U = 'http://localhost:3111';
(async () => {
  const ctx = await chromium.launchPersistentContext('/tmp/check/profile', { executablePath: undefined });
  const p = ctx.pages()[0] || (await ctx.newPage());
  const errors = []; p.on('pageerror', (e) => errors.push(e.message));
  const stored = () => p.evaluate(() => JSON.parse(localStorage.getItem('msw-db')));
  const login = async (email) => {
    await ctx.clearCookies();
    await p.goto(U + '/auth/login');
    await p.getByLabel('Email Address').fill(email);
    await p.getByLabel('Password').fill('secret123');
    await p.getByRole('button', { name: 'Log in' }).click();
    await p.waitForURL('**/app');
  };
  const register = async (email, team) => {
    await ctx.clearCookies();
    await p.goto(U + '/auth/register');
    await p.getByLabel('First Name').fill('A');
    await p.getByLabel('Last Name').fill('B');
    await p.getByLabel('Email Address').fill(email);
    await p.getByLabel('Password').fill('secret123');
    if (team) {
      await p.getByRole('switch').click();
      await p.locator('select').selectOption(team);
    } else await p.getByLabel('Team Name').fill('T');
    await p.getByRole('button', { name: 'Register' }).click();
    await p.waitForURL('**/app');
  };
  const list = async () => {
    await p.goto(U + '/app/discussions');
    await p.getByRole('table').waitFor({ timeout: 10000 });
    return p.locator('tbody tr').allInnerTexts().then((r) => r.map((x) => x.replace(/\s+/g, ' ')));
  };
  if (phase === 'old') {
    await register('admin@x.io');
    const team = (await stored()).user[0].teamId;
    await register('member@x.io', team);
    await login('admin@x.io');
    await p.goto(U + '/app/discussions');
    for (const t of ['Older', 'Newer']) {
      await p.getByRole('button', { name: 'Create Discussion' }).click();
      await p.getByLabel('Title').fill(t);
      await p.getByLabel('Body').fill('b');
      await p.getByRole('button', { name: 'Submit' }).click();
      await p.getByRole('cell', { name: t }).waitFor();
    }
    await p.locator('tr', { hasText: 'Older' }).getByRole('button', { name: 'Pin' }).click();
    await p.getByText('Discussion Pinned').waitFor();
    console.log('old admin', await list());
    console.log((await stored()).discussion.map((d) => [d.title, d.pinned]));
  } else {
    await login('admin@x.io');
    console.log('new admin', await list());
    console.log('stored', (await stored()).discussion.map((d) => Object.keys(d).includes('pinned')), (await stored()).pin.length);
    await p.screenshot({ path: '/tmp/check/admin.png' });
    await login('member@x.io');
    console.log('new member', await list());
    await p.locator('tr', { hasText: 'Newer' }).getByRole('button', { name: 'Pin' }).click();
    await p.getByText('Discussion Pin
... [1376 more characters]
````
<details><summary>result, 1707 chars</summary>

````
old admin [
  'OlderPinned December 22, 2026 5:58 PM View Unpin Delete Discussion',
  'Newer December 22, 2026 5:58 PM View Pin Delete Discussion'
]
[ [ 'Older', true ], [ 'Newer', false ] ]
page errors []
 M src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/pin-discussion.tsx
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/__tests__/discussions-list.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-write.test.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/test-utils.tsx
?? src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx
?? src/testing/mocks/__tests__/
new admin [
  'OlderPinned December 22, 2026 5:58 PM View Unpin Delete Discussion',
  'Newer December 22, 2026 5:58 PM View Pin Delete Discussion'
]
stored [ false, false ] 1
new member [
  'Newer December 22, 2026 5:58 PM View Pin ',
  'Older December 22, 2026 5:58 PM View Pin '
]
member after pin+reload [
  'NewerPinned December 22, 2026 5:58 PM View Unpin ',
  'Older December 22, 2026 5:58 PM View Pin '
]
admin after unpin+reload [
  'Newer December 22, 2026 5:58 PM View Pin Delete Discussion',
  'Older December 22, 2026 5:58 PM View Pin Delete Discussion'
]
member still [
  'NewerPinned December 22, 2026 5:58 PM View Unpin ',
  'Older December 22, 2026 5:58 PM View Pin '
]
admin in-app after member signed out [
  'Newer\tDecember 22, 2026 5:58 PM\tView\t\nPin\n\t\nDelete Discussion',
  'Older\tDecember 22, 2026 5:58 PM\tView\t\nPin\n\t\nDelete Discussion'
]
page errors []
````
</details>

The upgrade works in the browser. The old shared pin is now the admin's only, the member's pins are separate, and they survive reloads. Next: the screenshot and the repo's e2e tests.


**19. Read** 
````
{
 "file_path": "/tmp/check/admin.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; kill $(cat /tmp/check/pid) 2>/dev/null; pkill -f "port 3111"; mkdir -p e2e/.auth; timeout 300 yarn -s playwright test --reporter=line 2>&1 | tail -30; git status --short --ignored | grep -v node_modules
````
<details><summary>result, 1785 chars</summary>

````
Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K  1) [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ──────────────────────────────────────────

    Error: browserType.launch: Executable doesn't exist at /opt/pw-browsers/chromium_headless_shell-1217/chrome-headless-shell-linux64/chrome-headless-shell
    ╔════════════════════════════════════════════════════════════╗
    ║ Looks like Playwright was just installed or updated.       ║
    ║ Please run the following command to download new browsers: ║
    ║                                                            ║
    ║     yarn playwright install                                ║
    ║                                                            ║
    ║ <3 Playwright Team                                         ║
    ╚════════════════════════════════════════════════════════════╝

    Error Context: test-results/tests-auth.setup.ts-authenticate-setup/error-context.md


[1A[2K  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  2 did not run
 M src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/pin-discussion.tsx
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/__tests__/discussions-list.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-write.test.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/test-utils.tsx
?? src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx
?? src/testing/mocks/__tests__/
!! ../../.claude/
!! .env
!! test-results/
````
</details>

The repo's Playwright expects a different browser build than the one installed. I'll point it at the preinstalled Chromium through a temporary config that I delete afterwards.


**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf test-results
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
};
EOF
timeout 300 yarn -s playwright test -c pw.tmp.config.ts --reporter=line 2>&1 | tail -30; rm -rf pw.tmp.config.ts test-results e2e/.auth; git status --short --ignored | grep '!!'
````
<details><summary>result, 542 chars</summary>

````
Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (24.9s)
!! ../../.claude/
!! .env
!! node_modules/
````
</details>

All 3 e2e tests pass. Now the spec graph.


**22. MarkChapter** 
````
{
 "title": "Spec graph update"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react
cat > /tmp/graph.py <<'EOF'
import json,pathlib
def load(i):
    p=next(pathlib.Path('specgraph/nodes').rglob(i+'.json')); return p,json.loads(p.read_text())
def save(p,n): p.write_text(json.dumps(n,indent=2,ensure_ascii=False)+'\n')
def edit(i,fn):
    p,n=load(i); fn(n); save(p,n)
def rep(s,a,b):
    assert a in s,(a,s); return s.replace(a,b)
C='cd apps/react-vite && yarn vitest run '
H=C+'src/testing/mocks/handlers/__tests__/'
U=C+'src/app/routes/app/discussions/__tests__/'

def f(n):
    n['statement']="A pin belongs to one person and one discussion of that person's team. `pinned: boolean` in any answer says whether the person asking has pinned the discussion (false when created). Everyone who is signed in, ADMIN or USER, can pin and unpin any discussion of their team, and sets or removes only their own pin: nobody else's `pinned` or list order changes. There is no limit on pins. Deleting a discussion removes all its pins. The API enforces the team rule."
edit('DOM-DISC-PIN',f)
def f(n):
    n['statement']=rep(n['statement'],'matching pinned discussions first, then matching unpinned ones','first the matching discussions that the person asking has pinned (DOM-DISC-PIN), then the other matching ones')
edit('DOM-DISC-LIST',f)
def f(n):
    s=n['statement']; a=s.index('Each Discussion carries')
    n['statement']=s[:a]+"Each Discussion carries `pinned: boolean` next to today's fields, about the person asking (DOM-DISC-PIN); so do GET /discussions/:id and the discussion that POST, PATCH and DELETE answer with. It is in the `Discussion` type in src/types/api.ts. The mock database keeps pins in their own `pin` model (`userId`, `discussionId`) in src/testing/mocks/db.ts; the `discussion` model has no pinned field."
edit('API-DISC-LIST',f)
def f(n):
    n['statement']="PUT {API_URL}/discussions/:discussionId/pin pins the discussion for the person asking and DELETE on the same URL removes their pin; neither takes a body; success is 200 with the discussion and `pinned` as it now is for that person, persisted like the other writes (persistDb). Any role may call both. Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 404 `Discussion not found` when the id is not a discussion of the caller's team. Pinning a pinned discussion and unpinning an unpinned one succeed and change nothing. Decided for the owner: dedicated endpoints and these status codes."
edit('API-DISC-PIN',f)
def f(n):
    n['title']="Pin API keeps each person's pins apart, without a limit"
    n['expectation']="When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pin of the person asking or refuses exactly as API-DISC-PIN says."
    n['verification']=[{"command":H+'discussions-pin.test.ts',"asserts":[
      "a USER and an ADMIN each pin and unpin, repeating either changes nothing, and GET reflects it",
      "more than 3 discussions can be pinned and `pinned` is right on page 2",
      "another person's 
... [6637 more characters]
````
<details><summary>result, 3197 chars</summary>

````
created nodes/behaviors/DISC-PIN-DELETE.json
created nodes/behaviors/DISC-PIN-CARRY.json
created nodes/behaviors/DISC-PIN-SWITCH.json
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
components: 1 (largest 20 node(s))
== DOM-DISC-PIN
constrained	API-DISC-PIN	0	Pin and unpin endpoints
constrained	DISC-API-PIN	0	Pin API keeps each person's pins apart, without a limit
constrained	DISC-API-WRITE	0	Create and edit requests cannot set the pinned state
constrained	DISC-PIN-UI	0	Everyone pins and unpins from their own list
implementers	API-DISC-PIN	1	Pin and unpin endpoints
implementers	DISC-API-PIN	1	Pin API keeps each person's pins apart, without a limit
implementers	DISC-API-WRITE	1	Create and edit requests cannot set the pinned state
implementers	DISC-PIN-CARRY	1	Stored shared pins become pins of the team's admins
implementers	DISC-PIN-DELETE	1	Deleting a discussion removes its pins
implementers	DISC-PIN-SWITCH	1	The next person to sign in sees nothing of the previous pins
== DOM-DISC-LIST
constrained	API-DISC-LIST	0	GET /discussions with search, sort and page
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-SEARCH	0	Search box filters the list after typing pauses
constrained	DISC-EMPTY	0	A search with no matches offers to clear it
constrained	DISC-SORT	0	Sort select orders the list
constrained	DISC-LINKS	0	A shared address opens the same view and paging keeps it
constrained	DISC-FRESH	0	The list is current after create, edit and delete
implementers	API-DISC-LIST	1	GET /discussions with search, sort and page
implementers	DISC-API-LIST	1	List API searches, sorts and pages the team's discussions
== API-DISC-LIST
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-API-PIN	0	Pin API keeps each person's pins apart, without a limit
constrained	DISC-API-WRITE	0	Create and edit requests cannot set the pinned state
constrained	DISC-SEARCH	0	Search box filters the list after typing pauses
constrained	DISC-EMPTY	0	A search with no matches offers to clear it
constrained	DISC-SORT	0	Sort select orders the list
constrained	DISC-LINKS	0	A shared address opens the same view and paging keeps it
constrained	DISC-PIN-UI	0	Everyone pins and unpins from their own list
constrained	DISC-FRESH	0	The list is current after create, edit and delete
implementers	DISC-API-LIST	1	List API searches, sorts and pages the team
... [697 more characters]
````
</details>

The graph checks clean. Now the skill's mutation checks: break each stated property in turn and confirm that a test fails.


**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'EOF'
import pathlib,subprocess
H='src/testing/mocks/handlers/discussions.ts'; D='src/testing/mocks/db.ts'; A='src/lib/auth.tsx'
L='src/features/discussions/components/discussions-list.tsx'; P='src/features/discussions/components/pin-discussion.tsx'
T='src/testing/mocks/handlers/__tests__/'; U='src/app/routes/app/discussions/__tests__/'
M=[
('pins global in list',H,"findMany({ where: { userId: { equals: userId } } })","findMany({ where: {} })",[T]),
('unpin removes everyones',H,"db.pin.deleteMany({ where });","db.pin.deleteMany({ where: { discussionId: where.discussionId } });",[T+'discussions-pin']),
('repeat pin duplicates',H,"if (pinned !== Boolean(db.pin.findFirst({ where }))) {","if (true) {",[T+'discussions-pin']),
('admin only',H,"if (!user) {\n      return HttpResponse.json({ message: error }, { status: 401 });\n    }\n    const discussion","if (user?.role !== 'ADMIN') {\n      return HttpResponse.json({ message: error }, { status: 401 });\n    }\n    const discussion",[T+'discussions-pin']),
('cross team',H,"        teamId: {\n          equals: user.teamId,\n        },\n      },\n    });\n    if","      },\n    });\n    if",[T+'discussions-pin']),
('delete keeps pins',H,"        if (result) {","        if (!result) {",[T+'discussions-pin']),
('migrate to all members',D,"user.role === 'ADMIN',","!!user.role,",[ 'src/testing/mocks/__tests__']),
('migrate keeps flag',D,"      delete rest.pinned;\n","",['src/testing/mocks/__tests__']),
('migrate unpinned too',D,".filter((discussion) => discussion.pinned)\n",".filter(() => true)\n",['src/testing/mocks/__tests__']),
('migrate not stored',D,"  await storeDb(JSON.stringify(migrated));\n","",['src/testing/mocks/__tests__']),
('no cache clear',A,"      queryClient.removeQueries({","      void ({",[U+'discussions-pin-session']),
('no hint',L,"Pins are personal: they only change your own list.","",[U+'discussions-pin.test']),
('admin-only button',P,"  return (\n    <Button","  if (label) return null;\n  return (\n    <Button",[U+'discussions-pin.test']),
]
for name,f,a,b,tests in M:
    p=pathlib.Path(f); s=p.read_text(); assert a in s,name
    p.write_text(s.replace(a,b,1))
    try:
        r=subprocess.run(['yarn','-s','vitest','run',*tests],capture_output=True,text=True)
    finally: p.write_text(s)
    out=[l.strip() for l in (r.stdout+r.stderr).splitlines() if l.strip().startswith('Tests ')]
    print(name,r.returncode,out)
EOF
python3 -I /tmp/mut.py; git status --short
````
<details><summary>result, 1931 chars</summary>

````
pins global in list 1 ['Tests  2 failed | 16 passed (18)']
unpin removes everyones 1 ['Tests  1 failed | 6 passed (7)']
repeat pin duplicates 1 ['Tests  2 failed | 5 passed (7)']
admin only 1 ['Tests  4 failed | 3 passed (7)']
cross team 1 ['Tests  1 failed | 6 passed (7)']
delete keeps pins 1 ['Tests  1 failed | 6 passed (7)']
migrate to all members 1 ['Tests  2 failed (2)']
migrate keeps flag 1 ['Tests  2 failed (2)']
migrate unpinned too 1 ['Tests  2 failed (2)']
migrate not stored 1 ['Tests  2 failed (2)']
no cache clear 1 ['Tests  1 failed (1)']
no hint 1 ['Tests  1 failed | 2 passed (3)']
admin-only button 1 ['Tests  3 failed (3)']
 M src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/pin-discussion.tsx
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/__tests__/discussions-list.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-write.test.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/test-utils.tsx
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/api_contracts/API-DISC-PIN.json
 M ../../specgraph/nodes/behaviors/DISC-API-LIST.json
 M ../../specgraph/nodes/behaviors/DISC-API-PIN.json
 M ../../specgraph/nodes/behaviors/DISC-API-WRITE.json
 M ../../specgraph/nodes/behaviors/DISC-PIN-UI.json
 M ../../specgraph/nodes/domains/DOM-DISC-LIST.json
 M ../../specgraph/nodes/domains/DOM-DISC-PIN.json
 M ../../specgraph/nodes/features/DISC.json
?? src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx
?? src/testing/mocks/__tests__/
?? ../../specgraph/nodes/behaviors/DISC-PIN-CARRY.json
?? ../../specgraph/nodes/behaviors/DISC-PIN-DELETE.json
?? ../../specgraph/nodes/behaviors/DISC-PIN-SWITCH.json
````
</details>

Every mutation makes a test fail. I'll write the work log, run the final checks and commit.


**25. Bash** 
````
cd /work/bulletproof-react
mkdir -p /work/handoff && cat >> /work/handoff/worklog.md <<'EOF'
# Work log: personal pins

- (minor, guess) Tried to hold "only they see Pinned" against the app, not only the API. The request and graph say nothing about the React Query cache, which survives sign-out: the next person in the same tab would get the previous one's list. Wanted a stated rule. Did: `useLogout` drops all cached queries but the user; new node DISC-PIN-SWITCH.
- (minor, guess) "Clear to people that a pin is only their own" gives no wording. Chose one line above the table.
- (minor, guess) "Admins of that team" for carried-over pins: taken as the admins in the stored data at the time of the upgrade.
- (minor, repo) `prettier --write src` also reformatted `src/index.css`, which was not formatted at base. Wanted only my files touched. Reverted it.
- (minor, repo) `yarn playwright test` failed: the repo's Playwright wants chromium_headless_shell-1217, which is not installed. Ran with a temporary config pointing `executablePath` at /opt/pw-browsers/chromium (deleted afterwards); 3/3 passed.
- (minor, repo, not changed) The mocked `DELETE /discussions/:id` does not check the team: an admin can delete another team's discussion. Outside this request.
EOF
cd apps/react-vite && yarn -s lint && yarn -s check-types && yarn -s vitest run 2>&1 | tail -5; cd ../..
ursus check --strict && git add -A && git status --short && git commit -q -F - <<'EOF'
Make pins personal

Everyone signed in can pin any discussion of their team, without a limit.
A pin changes only its owner's list. Pins are stored in their own mock
model; shared pins in stored data become pins of the team's admins.
Deleting a discussion removes its pins, and signing out drops cached
answers so that the next person does not see them.

Open decisions:
- Sign-out drops every cached query but the user; alternative: only discussions, or the user id in the query keys (DISC-PIN-SWITCH)
- A line above the table says pins are personal; alternative: other wording or a tooltip (DISC-PIN-UI)
- Carried-over pins go to the admins stored at upgrade time; a team without an admin loses them (DISC-PIN-CARRY)
- POST, PATCH and DELETE of a discussion also answer `pinned` for the person asking; alternative: omit it there (API-DISC-LIST)
EOF
ursus sync --code apps/react-vite/src; git log --oneline | head -2; git status --short
````
<details><summary>result, 1741 chars</summary>

````
 Test Files  24 passed (24)
      Tests  75 passed (75)
   Start at  18:01:21
   Duration  30.60s (transform 611ms, setup 9.92s, collect 8.93s, tests 59.03s, environment 6.96s, prepare 1.38s)

ok: 0 error(s), 0 warning(s)
A  apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx
M  apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
M  apps/react-vite/src/features/discussions/components/discussions-list.tsx
M  apps/react-vite/src/features/discussions/components/pin-discussion.tsx
M  apps/react-vite/src/lib/auth.tsx
A  apps/react-vite/src/testing/mocks/__tests__/db-pin-migration.test.ts
M  apps/react-vite/src/testing/mocks/db.ts
M  apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts
M  apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
M  apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-write.test.ts
M  apps/react-vite/src/testing/mocks/handlers/discussions.ts
M  apps/react-vite/src/testing/test-utils.tsx
M  specgraph/graph.json
M  specgraph/nodes/api_contracts/API-DISC-LIST.json
M  specgraph/nodes/api_contracts/API-DISC-PIN.json
M  specgraph/nodes/behaviors/DISC-API-LIST.json
M  specgraph/nodes/behaviors/DISC-API-PIN.json
M  specgraph/nodes/behaviors/DISC-API-WRITE.json
A  specgraph/nodes/behaviors/DISC-PIN-CARRY.json
A  specgraph/nodes/behaviors/DISC-PIN-DELETE.json
A  specgraph/nodes/behaviors/DISC-PIN-SWITCH.json
M  specgraph/nodes/behaviors/DISC-PIN-UI.json
M  specgraph/nodes/domains/DOM-DISC-LIST.json
M  specgraph/nodes/domains/DOM-DISC-PIN.json
M  specgraph/nodes/features/DISC.json
ok: 0 of 1 change(s) break the spec/code rule
85590f7 Make pins personal
1d94e8e Initial commit
````
</details>

Pins are now personal in `apps/react-vite`, committed as one commit (`85590f7`, "Make pins personal") with the code, tests and spec graph together.

**What changed**
- Anyone signed in, admin or not, can pin and unpin any discussion of their team from the list, with no limit. A pin changes only that person's order and "Pinned" labels.
- `PUT` and `DELETE /discussions/:id/pin` keep their addresses, and `pinned` in answers is about the person asking.
- Pins already saved in the mock data are carried over to that team's admins only, once, so a later unpin stays unpinned.
- Deleting a discussion removes everyone's pins of it.
- I also fixed a leak the request didn't mention: after signing out, the next person in the same tab could be shown the previous person's cached list. Signing out now clears the cache.

**What I decided for you**
- **Making "personal" clear:** a line above the table reads "Pins are personal: they only change your own list."
- **Sign-out:** it clears all cached data except the signed-in user, not only discussions.
- **Carry-over:** the admins are those saved at the time of the upgrade. A pinned discussion in a team with no admin loses its pin.
- **Other answers:** creating, editing and deleting a discussion also return `pinned` for the person asking.

**Checks**

| Check | Result |
|---|---|
| Unit and integration tests (`yarn vitest run`) | 75 of 75 passed |
| `yarn check-types`, `yarn lint` | clean |
| `ursus check --strict`, `ursus sync` | ok |
| e2e tests (Playwright) | 3 of 3 passed |
| Upgrade in a real browser, from the old version's saved data | pins carried over as described and survived reloads |
| Deliberately breaking 13 of the new behaviors | a test failed each time |

The e2e run needed a temporary config pointing at the preinstalled Chromium, because the repo's Playwright version expects a different browser build. I deleted the config afterwards.

**Something you should know:** in the mocked API, an admin can delete another team's discussion, because `DELETE /discussions/:id` doesn't check the team. That was already the case and is outside this request, so I left it; it's a small fix if you want it.

The work log is in `/work/handoff/worklog.md`.
