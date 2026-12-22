# 1 / author


**1. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs specgraph specgraph/nodes; git log --oneline | head -5; git status --short
````
<details><summary>result, 7799 chars</summary>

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
... [5299 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json; find specgraph/nodes -type f | sort; cat /opt/ursus/docs/{node-types,edge-types,minimalism}.md
````
<details><summary>result, 21660 chars</summary>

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
specgraph/nodes/api_contracts/API-DISC-LIST.json
specgraph/nodes/api_contracts/API-DISC-PIN.json
specgraph/nodes/behaviors/DISC-API-LIST.json
specgraph/nodes/behaviors/DISC-API-PIN.json
specgraph/nodes/behaviors/DISC-API-WRITE.json
specgraph/nodes/behaviors/DISC-EMPTY.json
specgraph/nodes/behaviors/DISC-FRESH.json
specgraph/nodes/behaviors
... [19160 more characters]
````
</details>

**3. Bash** 
````
cd /opt/ursus/docs; cat cli.md workflow.md constraints.md; ursus stats -g /work/bulletproof-react/specgraph; ursus check --strict -g /work/bulletproof-react/specgraph
````
<details><summary>result, 26656 chars</summary>

````
# CLI reference

`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.

```text
ursus [-g PATH] <command> [args]
```

- `-g`, `--graph PATH` (global): A directory holding `graph.json`, or a repo root holding `specgraph/`. Without it, `ursus` looks in the current directory and its parents, up to the root of the git repository.

## Install and run

```bash
cargo install --path crates/ursus-cli     # installs the `ursus` binary
cargo run -q -p ursus-cli -- check --strict -g specgraph
just ursus show NAV-03 -g specgraph         # the same, through the justfile
```

## Exit codes

| code | meaning |
|---|---|
| `0` | ok |
| `1` | findings (`check`, `lint --strict`, `fmt --check`) |
| `2` | unreadable graph, bad usage, unknown id, or a refused write |

Errors are printed on stderr as `error: ...`. When the reader of the output goes away (`ursus ... | head`), the exit code is `141`, as for any program ended by a closed pipe.

!!! tip "Use `check` in scripts"
    `ursus check --strict` is the gate: it exits `1` on any error and `2` when the graph cannot be read at all, so `&&` chains and CI steps can branch on the code.

## Commands

### `init`

```text
ursus init ID --title T --description D [-g DIR]
```

Starts a graph in `DIR/specgraph` (default: the current directory) with `ID` as its first feature, since a graph needs at least one node. Refuses when there is a graph already.

### `check`

```text
ursus check [--strict] [-g PATH]
```

Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.

- `--strict`: Turns `pin_missing` (a `derived_from` link without a pin) from a warning into an error.

Error codes: `duplicate_id`, `invalid_ref`, `missing_path`, `root_missing`, `missing_file`, `parse_error`, `not_object`, `id_mismatch`, `expected_type_mismatch`, `sha256_mismatch`, `links_not_object`, `links_not_array`, `invalid_target`, `self_link`, `missing_target`, `layer_depends_feature`, `foundation_depends_invalid`, `depends_on_cycle`, `contains_cycle`, `implements_invalid`, `verified_by_invalid`, `orphan`, `pin_missing`, `pin_mismatch`, `schema`. See [Validation and error codes](validation.md) for what each one means.

!!! example
    ```text
    $ ursus check --strict -g sp
... [24156 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in features/* policies/* domains/* api_contracts/* decisions/* behaviors/*; do echo "== $f"; cat $f; done
````
<details><summary>result, 24987 chars</summary>

````
== features/DISC.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DISC",
  "type": "feature",
  "title": "Find and pin discussions",
  "description": "Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.",
  "links": {
    "contains": [
      "DISC-API-LIST",
      "DISC-API-PIN",
      "DISC-API-WRITE",
      "DISC-SEARCH",
      "DISC-EMPTY",
      "DISC-SORT",
      "DISC-LINKS",
      "DISC-LINK-LOGIN",
      "DISC-PIN-UI",
      "DISC-FRESH",
      "DOM-DISC-LIST",
      "DOM-DISC-PIN",
      "API-DISC-LIST",
      "API-DISC-PIN",
      "DEC-DISC-URL"
    ]
  }
}
== policies/POL-DISC-CODE.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-DISC-CODE",
  "type": "policy",
  "title": "Codebase conventions for the discussions work",
  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.",
  "severity": "hard",
  "verification": [
    "cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint"
  ],
  "links": {
    "constrains": [
      "DISC"
    ]
  }
}
== domains/DOM-DISC-LIST.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",

... [22487 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls; cat package.json; find src -type f | grep -v node_modules | sort; ls e2e e2e/tests; 
````
<details><summary>result, 10297 chars</summary>

````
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
    "@testing-library/user-event": "
... [7797 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/handlers/{discussions,users,auth,teams}.ts testing/mocks/utils.ts testing/setup-tests.ts
````
<details><summary>result, 20990 chars</summary>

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

... [18490 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/features/discussions/components/{discussions-list,pin-discussion,discussion-view}.tsx src/features/discussions/api/{pin-discussion,unpin-discussion,get-discussions,get-discussion,delete-discussion}.ts src/testing/mocks/handlers/__tests__/discussions-pin.test.ts src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
````
<details><summary>result, 20187 chars</summary>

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
... [17687 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/test-utils.tsx src/testing/data-generators.ts src/lib/{auth.tsx,react-query.ts,api-client.ts,authorization.tsx} src/app/routes/app/discussions/discussions.tsx src/features/users/api/delete-user.ts src/app/provider.tsx mock-server.ts e2e/tests/smoke.spec.ts src/testing/mocks/index.ts; cat src/testing/mocks/handlers/__tests__/discussions-write.test.ts | head -60; grep -n "pinned" -r src --include=*.ts* | grep -v __tests__
````
<details><summary>result, 22485 chars</summary>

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
... [19985 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/layouts/dashboard-layout.tsx src/features/auth/components/login-form.tsx src/app/routes/auth/{login,register}.tsx src/app/router.tsx src/app/routes/app/discussions/__tests__/{discussions-page.tsx,discussions.test.tsx} src/features/discussions/components/delete-discussion.tsx src/components/ui/table/table.tsx; cat node_modules/react-query-auth/dist/index.js | head -80; grep -n "version" node_modules/@mswjs/data/package.json; cat node_modules/@mswjs/data/lib/model/createModel.js
````
<details><summary>result, 2211 chars</summary>

````
<persisted-output>
Output too large (29.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/2d826fd7-3b65-48e4-a3a9-72bc06ae5ac0/tool-results/bvkit9hz5.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

I've read the graph and the pin code. Now I'm checking how logout treats cached data and how the mock database loads stored records, since both affect whether a pin stays private.


**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -n 70,300p src/components/layouts/dashboard-layout.tsx; cat src/app/routes/auth/login.tsx src/app/router.tsx
````
<details><summary>result, 8263 chars</summary>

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
                  isActive && 'bg-gray-900 text-white',
                )
              }
            >
              <item.icon
                className={cn(
                  'text-gray-400 group-hover:text-gray-300',
                  'mr-4 size-6 shrink-0',
                )}
                aria-hidden="true"
              />
              {item.name}
            </NavLink>
          ))}
        </nav>
      </aside>
      <div className="flex flex-col sm:gap-4 sm:py-4 sm:pl-60">
        <header className="sticky top-0 z-30 flex h-14 items-center justify-between gap-4 border-b bg-background px-4 sm:static sm:h-auto sm:justify-end sm:border-0 sm:bg-transparent sm:px-6">
          <Progress />
          <Drawer>
            <DrawerTrigger asChild>
              <Button size="icon" variant="outline" className="sm:hidden">
                <PanelLeft className="size-5" />
                <span className="sr-only">Toggle Menu</span>
   
... [5763 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/app/routes/app/discussions/__tests__/{discussions-page.tsx,discussions.test.tsx}; ls node_modules/react-query-auth/dist; cat node_modules/react-query-auth/dist/*.js | head -70; grep '"version"' node_modules/@mswjs/data/package.json; ls node_modules/@mswjs/data/lib/model; cat node_modules/@mswjs/data/lib/model/createModel.js
````
<details><summary>result, 11781 chars</summary>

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
import type { Mock } from 'vitest';

import { createDiscussion } from '@/testing/data-generators';
import {
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';
import { formatDate } from '@/utils/format';

import { default as DiscussionsRoute } from '../discussions';

beforeAll(() => {
  vi.spyOn(console, 'error').mockImplementation(() => {});
});

afterAll(() => 
... [9281 more characters]
````
</details>

**12. Bash** 
````
mkdir -p /tmp/spec && cat > /tmp/spec/edit.py <<'EOF'
import json, subprocess
R='/work/bulletproof-react'
G=R+'/specgraph'
idx={n['id']:G+'/'+n['path'] for n in json.load(open(G+'/graph.json'))['nodes']}
def load(i): return json.load(open(idx[i]))
def save(n): open(idx[n['id']],'w').write(json.dumps(n,indent=2,ensure_ascii=False)+'\n')
def ursus(*a): subprocess.run(['ursus','-g',G,*a],check=True)
T='cd apps/react-vite && yarn vitest run '
H='src/testing/mocks/handlers/__tests__/'
U='src/app/routes/app/discussions/__tests__/'
def check(f,asserts): return [{"command":T+f,"asserts":asserts}]

n=load('DISC')
n['description']="Search, sort, linkable list state and personal pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend."
save(n)

n=load('POL-DISC-CODE')
n['statement']=n['statement'].replace("Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened.",
 "Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. Tests of the earlier shared pinning (only admins pin, at most 3, `pinned` stored on the discussion) assert behavior that no longer exists: replace them with tests of the personal pins. In tests a pin is a `discussionPin` record (DEC-DISC-PIN-STORE), no longer `pinned: true` on a discussion, which the database silently ignores.")
save(n)

n=load('DOM-DISC-PIN')
n['title']="A pin belongs to one user"
n['statement']="A pin is a mark that one user sets on one discussion of their team, for themselves only. A discussion is `pinned` for a user exactly when that user has pinned it: any number of users can each pin the same discussion, and one user's pin never changes what another sees (neither order nor marker), admins included. Every signed-in user, ADMIN or USER, can pin and unpin any discussion of their own team, and none of another team. There is no limit on the number of pins. A user has at most one pin per discussion. A new discussion is pinned for nobody, its author included. Deleting a discussion deletes all its pins. Decided for the owner: deleting a user does not require deleting their pins (nobody can see them, ids are not reused)."
n['verification']=[T+H+'discussions-pin.test.ts']
n['links']['constrains']=['API-DISC-PIN','DISC-API-PIN','DISC-API-WRITE','DISC-PIN-UI','API-DISC-LIST','DISC-API-LIST']
save(n)

n=load('DOM-DISC-LIST')
s=n['statement']
s=s.replace("Order: matching pinned discussions first, then matching unpinned ones","Order: matching discussions that the person asking has pinned (DOM-DISC-PIN) first, then all other matching ones")
s=s.replace("A team's discussion list is defined by a search term q, a sort and a page.","A team's discussion list, as one user sees it, is defined by that user's pins, a search term q, a sort and a page.")
n['statement']=s
save(n)

n=load('API-DISC-L
... [12526 more characters]
````
<details><summary>result, 16446 chars</summary>

````
created nodes/behaviors/DISC-PIN-DELETE.json
linked
linked
created nodes/behaviors/DISC-PIN-MIGRATE.json
linked
created nodes/behaviors/DISC-PIN-NOTE.json
linked
created nodes/behaviors/DISC-PIN-SESSION.json
linked
linked
created nodes/decisions/DEC-DISC-PIN-STORE.json
linked
linked
linked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 22 node(s))
# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

{
  "expectation": "When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts",
      "asserts": [
        "call the mocked API with more than 10 discussions and assert: a term in mixed case matches the middle of a title and a match that would sit on page 2 unfiltered is returned on page 1",
        "a term like `.*` matches only literally",
        "a term found only in a body does not match",
        "surrounding spaces in q are ignored",
        "newest (no sort, and an unknown sort), oldest and title (with mixed-case titles) orders",
        "a discussion the caller pinned that is last in the sort comes first on page 1 and is absent when it does not match",
        "total and totalPages count matches",
        "another team's discussions never appear",
        "equal titles are ordered newest first",
        "two discussions the caller pinned follow the chosen sort among themselves",
        "a page past the end returns empty data with the true meta",
        "with a teammate's pin on a discussion, the caller's list keeps it in its sort position with pinned false, while the teammate's list has it first with pinned true",
        "more than 3 pins of the caller are all first, also across pages"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct], DOM-DISC-PIN [direct], API-DISC-LIST [direct], DEC-DISC-PIN-STORE [direct]
Implements: API-DISC-LIST, DOM-DISC-LIST
Within: DISC

# DISC-API-PIN [behavior]: Pin API sets and removes the caller's own pin

{
  "expectation": "When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the caller's own pin or refuses exactly as API-DISC-PIN says.",
  "verification": [
    {
      "command": "cd apps/react-vite
... [13946 more characters]
````
</details>

**13. Bash** 
````
python3 -I - <<'EOF'
import json
def edit(i,f):
    p='specgraph/nodes/behaviors/%s.json'%i; n=json.load(open(p)); f(n); open(p,'w').write(json.dumps(n,indent=2,ensure_ascii=False)+'\n')
edit('DISC-API-PIN',lambda n:n['constraints'].append("src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx also relies on the old API: remove its fourth-pin refusal test and set up its USER test with a `discussionPin` record instead of `data: { pinned }`, so the whole suite passes after this API change. The buttons themselves are changed by DISC-PIN-UI."))
def d(n):
    n['constraints'].append("The DELETE answer's `pinned` is the caller's pin as it was just before the delete.")
    n['verification'][0]['asserts'].append("the DELETE answer has pinned true when the caller had pinned the discussion, false when only a teammate had")
edit('DISC-PIN-DELETE',d)
EOF
ursus fmt; ursus check --strict; ursus lint; for i in DOM-DISC-PIN DOM-DISC-LIST API-DISC-LIST; do echo "## $i"; ursus affected $i; done; ursus context DISC-PIN-UI DISC-PIN-NOTE DISC-PIN-SESSION | grep -E '^(#|Rules|Implements|Depends)|Named'; grep -rniE 'limit|at most 3|admin' specgraph/nodes; mkdir -p /work/handoff
cat > /work/handoff/units.json <<'EOF'
{"units": [
  {"id": "U1", "title": "Personal pins in the mocked API, including conversion of stored data", "nodes": ["DISC-API-LIST", "DISC-API-PIN", "DISC-API-WRITE", "DISC-PIN-DELETE", "DISC-PIN-MIGRATE"]},
  {"id": "U2", "title": "Pin buttons for everyone, personal-pin note, no leaking between sessions", "nodes": ["DISC-PIN-UI", "DISC-PIN-NOTE", "DISC-PIN-SESSION"]}
]}
EOF
: > /work/handoff/worklog.md; git status --short
````
<details><summary>result, 10336 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 22 node(s))
## DOM-DISC-PIN
constrained	API-DISC-LIST	0	GET /discussions with search, sort and page
constrained	API-DISC-PIN	0	Pin and unpin endpoints act for the caller
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-API-PIN	0	Pin API sets and removes the caller's own pin
constrained	DISC-API-WRITE	0	Create and edit requests cannot set pins
constrained	DISC-PIN-UI	0	Every user pins and unpins from the list
implementers	API-DISC-PIN	1	Pin and unpin endpoints act for the caller
implementers	DISC-API-PIN	1	Pin API sets and removes the caller's own pin
implementers	DISC-API-WRITE	1	Create and edit requests cannot set pins
implementers	DISC-PIN-DELETE	1	Deleting a discussion deletes its pins
implementers	DISC-PIN-MIGRATE	1	Stored shared pins become the team admins' own pins
implementers	DISC-PIN-NOTE	1	The discussions page says that pins are personal
implementers	DISC-PIN-SESSION	1	The next user of a tab never sees the previous user's pins
## DOM-DISC-LIST
constrained	API-DISC-LIST	0	GET /discussions with search, sort and page
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-SEARCH	0	Search box filters the list after typing pauses
constrained	DISC-EMPTY	0	A search with no matches offers to clear it
constrained	DISC-SORT	0	Sort select orders the list
constrained	DISC-LINKS	0	A shared address opens the same view and paging keeps it
constrained	DISC-FRESH	0	The list is current after create, edit and delete
implementers	API-DISC-LIST	1	GET /discussions with search, sort and page
implementers	DISC-API-LIST	1	List API searches, sorts and pages the team's discussions
## API-DISC-LIST
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-API-PIN	0	Pin API sets and removes the caller's own pin
constrained	DISC-API-WRITE	0	Create and edit requests cannot set pins
constrained	DISC-SEARCH	0	Search box filters the list after typing pauses
constrained	DISC-EMPTY	0	A search with no matches offers to clear it
constrained	DISC-SORT	0	Sort select orders the list
constrained	DISC-LINKS	0	A shared address opens the same view and paging keeps it
constrained	DISC-PIN-UI	0	Every user pins and unpins from the list
constrained	DISC-FRESH	0	The list is current after create, edit and delete
implementers	DISC-API-LIST	1	List API searches, sorts and pa
... [7836 more characters]
````
</details>

**14. Bash** 
````
ursus link DEC-DISC-PIN-STORE constrains DISC-PIN-UI && ursus fmt && ursus check --strict && ursus lint && ursus context DISC-PIN-UI DISC-PIN-NOTE DISC-PIN-SESSION | grep -A5 -E 'Named|^## DEC-DISC-PIN' | head; git add specgraph && git commit -q -F - <<'EOF'
spec: make discussion pins personal

Spec only; the code follows. The verifications of DISC-API-LIST,
DISC-API-PIN, DISC-API-WRITE and DISC-PIN-UI need new assertions, and
DISC-PIN-DELETE, DISC-PIN-MIGRATE, DISC-PIN-NOTE and DISC-PIN-SESSION
name tests that do not exist yet.

Open decisions:
- Pins are stored as `discussionPin` records; `pinned` leaves the stored
  discussion (DEC-DISC-PIN-STORE).
- Old pins are converted once, to the admins the team has at that time;
  mocked-db.json of the mock server is converted too (DISC-PIN-MIGRATE).
- The page says `Pins are only visible to you.` (DISC-PIN-NOTE).
- Cached discussions are dropped when another user signs in
  (DISC-PIN-SESSION).
- Pins of a deleted user may stay stored (DOM-DISC-PIN).
- Every answer carrying a discussion has the caller's `pinned`
  (API-DISC-LIST).
EOF
git log --stat --oneline -1 | tail -3; git status --short; cat /work/handoff/units.json | python3 -I -m json.tool >/dev/null && echo json ok
````
<details><summary>result, 833 chars</summary>

````
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 22 node(s))
## DEC-DISC-PIN-STORE [decision]: Pins are records of user and discussion, not a discussion field

{
  "statement": "The mocked database (src/testing/mocks/db.ts) gets a model `discussionPin: { id: primaryKey(nanoid), userId: String, discussionId: String }`, stored like the other models under the key `discussionPin`, and the `discussion` model loses `pinned`. The handlers compute `pinned` for the signed-in user in every answer; for the list they do so before ordering and cutting into pages.",
  "category": "architecture",
  "verification": [
 specgraph/nodes/features/DISC.json                |  9 ++++--
 specgraph/nodes/policies/POL-DISC-CODE.json       |  2 +-
 16 files changed, 231 insertions(+), 41 deletions(-)
json ok
````
</details>

The spec graph now describes personal pins. It's committed as one commit (graph only), `check --strict` and `lint` are clean, and no product code or tests were touched. The new and changed test checks haven't been run, because the tests are for the developers to write.

**Added**
- `DISC-PIN-DELETE`: deleting a discussion removes everyone's pins on it.
- `DISC-PIN-MIGRATE`: old stored pins go to the team's admins, once.
- `DISC-PIN-NOTE`: the page tells people their pins are private.
- `DISC-PIN-SESSION`: the next person to sign in on the same tab doesn't see the previous user's cached pins.
- `DEC-DISC-PIN-STORE`: pins are stored as separate user–discussion records.

**Changed**
- The pin rules, list ordering, both API contracts and the pin, list, create/edit and button behaviors are now per user.
- The admin-only rule and the limit of three are gone.
- The shared codebase policy now says to replace the old shared-pinning tests rather than keep them passing.
- No nodes were removed.

**Units** (`/work/handoff/units.json`): U1 is the mocked API and data conversion, U2 is the interface.

**Decisions I took for you**
- **Who gets old pins:** only people who are admins when the data is converted. Admins added later get none, and a pinned discussion in a team with no admin ends up unpinned.
- **Mock server:** its `mocked-db.json` file is converted as well as the browser data.
- **Wording:** the page shows `Pins are only visible to you.` above the list.
- **Signing in:** cached discussions are dropped when a user signs in. Without this, one person could see another's pins for up to a minute, which your request rules out.
- **Deleted users:** their pins may stay in storage, since nobody can see them.

**Limits of the spec**
- "It should be clear to people" can only be tested as that exact sentence being on the page, not as people actually understanding it.
- The suggestion for where to clear the cache is advice to the developer. The requirement itself is only that the next user never sees the old pins.

The work log at `/work/handoff/worklog.md` is empty, as nothing in the tooling got in the way.
