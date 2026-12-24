# 2 / s3


**1. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls . specgraph /opt/ursus/docs /work/handoff apps/react-vite apps/react-vite/src; git log --oneline | head -5; git status --short
````
<details><summary>result, 15150 chars</summary>

````
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **
... [12650 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 12234 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  CLOSE [feature]: Closed discussions
    API-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-API [behavior]: The API closes, reopens and protects closed discussions
    CLOSE-UI [behavior]: Close and reopen on the page; Closed in the list
    DOM-CLOSED [domain]: Closed discussion
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COMMENT-COUNT [behavior]: Each row shows the number of comments
    DISC-EMPTY [behavior]: A search with no matches offers to clear it
    DISC-FRESH [behavior]: The list is current after create, edit and delete
    DISC-LINK-LOGIN [behavior]: A shared link survives signing in
    DISC-LINKS [behavior]: A shared address opens the same view and paging keeps it
    DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned
    DISC-SEARCH [behavior]: Search box filters the list after typing pauses
    DISC-SORT [behavior]: Sort select orders the list
    DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
    DOM-DISC-PIN [domain]: Pinned discussion
  DRAFT [feature]: Drafts
    API-DRAFT [api_contract]: Drafts in the API
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The API saves, publishes and protects drafts
    DRAFT-SWITCH-USER [behavior]: The next user sees nothing loaded before
    DRAFT-UI [behavior]: Save as draft and publish
  FORMS [feature]: Forms
    FORM-DISCARD [behavior]: Closing a changed form asks first
  TEAM [feature]: People who left
    TEAM-FORMER [behavior]: Removed people are named Former member

# Rules that bind them

## POL-DISC-CODE [policy, hard]: Codebase conventions

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives i
... [9734 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; find src -type f | grep -v assets | sort; ls e2e e2e/*
````
<details><summary>result, 11161 chars</summary>

````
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
    "@types/react": "^18.3.1",
    "@types/react-dom":
... [8661 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; ursus context APP CLOSE DRAFT TEAM API-CLOSE CLOSE-API CLOSE-UI DOM-CLOSED > /tmp/c1.txt; wc -c /tmp/c1.txt; cat /tmp/c1.txt; ursus context API-DRAFT DOM-DRAFT DRAFT-API TEAM-FORMER --rule-titles
````
<details><summary>result, 13340 chars</summary>

````
10164 /tmp/c1.txt
# APP [feature]: Team discussion app

The product: teams start discussions and comment on them (apps/react-vite).

Rules: the shared ones
Contains: CLOSE, DISC, DRAFT, FORMS, TEAM

# CLOSE [feature]: Closed discussions

Admins close a discussion so that it stays as the record of what was agreed, and can reopen it.

Rules: the shared ones
In: APP
Contains: API-CLOSE, CLOSE-API, CLOSE-UI, DOM-CLOSED

# DRAFT [feature]: Drafts

Prepare a discussion before the team sees it, then publish it.

Rules: the shared ones
In: APP
Contains: API-DRAFT, DOM-DRAFT, DRAFT-API, DRAFT-SWITCH-USER, DRAFT-UI

# TEAM [feature]: People who left

What the app shows of people who have been removed from the team.

Rules: the shared ones
In: APP
Contains: TEAM-FORMER

# API-CLOSE [api_contract]: Close and reopen endpoints

PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; neither takes a body; success is 200 with the discussion, persisted; repeating either changes nothing. Every discussion in every answer has `closed`; POST and PATCH ignore it. Refusals answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` for an id that is no discussion the caller can see; 400 `A draft cannot be closed` for closing one's own draft. On a closed discussion PATCH, POST /comments and DELETE /comments/:id answer 409 `Discussion is closed`, after the refusals they already had.

Rules: the shared ones
In: CLOSE
Implements: DOM-CLOSED

# CLOSE-API [behavior]: The API closes, reopens and protects closed discussions

When a client closes, reopens or changes discussions and comments, the mocked API answers as API-CLOSE says.

Rules: the shared ones
In: CLOSE
Implements: API-CLOSE, DOM-CLOSED

# CLOSE-UI [behavior]: Close and reopen on the page; Closed in the list

When an admin clicks `Close discussion` on a discussion page, it is closed and the button becomes `Reopen discussion`, which opens it again; while it is closed its row in the list says `Closed` and its page offers no `Update Discussion`, `Create Comment` or `Delete Comment`.
- Only admins get the two buttons; a draft has neither. Neither asks first nor reports success.
- Decided for the owner: the page of a closed discussion shows `Closed` too.
- When a change is refused (closed meanwhile by somebody else), the discussion is loaded again. A form already open stays open with what was typed, and closing it still asks (POL-DISCARD); only the butto
... [10840 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/handlers/{discussions,comments,users}.ts testing/mocks/utils.ts testing/mocks/handlers/index.ts
````
<details><summary>result, 25602 chars</summary>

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
    draft: Boolean,
    closed: Boolean,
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

export const resetDb 
... [23102 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx app/routes/app/{dashboard.tsx,root.tsx,users.tsx,discussions/discussion.tsx,discussions/discussions.tsx} components/layouts/dashboard-layout.tsx config/paths.ts
````
<details><summary>result, 17362 chars</summary>

````
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { useMemo } from 'react';
import { createBrowserRouter } from 'react-router';
import { RouterProvider } from 'react-router/dom';

import { paths } from '@/config/paths';
import { ProtectedRoute } from '@/lib/auth';

import {
  default as AppRoot,
  ErrorBoundary as AppRootErrorBoundary,
} from './routes/app/root';

const convert = (queryClient: QueryClient) => (m: any) => {
  const { clientLoader, clientAction, default: Component, ...rest } = m;
  return {
    ...rest,
    loader: clientLoader?.(queryClient),
    action: clientAction?.(queryClient),
    Component,
  };
};

export const createAppRouter = (queryClient: QueryClient) =>
  createBrowserRouter([
    {
      path: paths.home.path,
      lazy: () => import('./routes/landing').then(convert(queryClient)),
    },
    {
      path: paths.auth.register.path,
      lazy: () => import('./routes/auth/register').then(convert(queryClient)),
    },
    {
      path: paths.auth.login.path,
      lazy: () => import('./routes/auth/login').then(convert(queryClient)),
    },
    {
      path: paths.app.root.path,
      element: (
        <ProtectedRoute>
          <AppRoot />
        </ProtectedRoute>
      ),
      ErrorBoundary: AppRootErrorBoundary,
      children: [
        {
          path: paths.app.discussions.path,
          lazy: () =>
            import('./routes/app/discussions/discussions').then(
              convert(queryClient),
            ),
        },
        {
          path: paths.app.discussion.path,
          lazy: () =>
            import('./routes/app/discussions/discussion').then(
              convert(queryClient),
            ),
        },
        {
          path: paths.app.users.path,
          lazy: () => import('./routes/app/users').then(convert(queryClient)),
        },
        {
          path: paths.app.profile.path,
          lazy: () => import('./routes/app/profile').then(convert(queryClient)),
        },
        {
          path: paths.app.dashboard.path,
          lazy: () =>
            import('./routes/app/dashboard').then(convert(queryClient)),
        },
      ],
    },
    {
      path: '*',
      lazy: () => import('./routes/not-found').then(convert(queryClient)),
    },
  ]);

export const AppRouter = () => {
  const queryClient = useQueryClient();

  const router = useMemo(() => createAppRouter(queryClient), [queryClient]);

  return <RouterProvider router={router} />;
};
import { ContentLayou
... [14862 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussions-list,discussion-view,pin-discussion,close-discussion}.tsx features/discussions/api/{get-discussions,get-discussion,pin-discussion,close-discussion,update-discussion,create-discussion,publish-discussion,delete-discussion}.ts features/comments/api/{create-comment,delete-comment}.ts features/comments/components/comments-list.tsx features/users/components/{users-list.tsx,delete-user.tsx} features/users/api/delete-user.ts
````
<details><summary>result, 26858 chars</summary>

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
import { formatCount, formatDate } from '@/utils/format';

import { getDiscussionQueryOptions } from '../api/get-discussion';
import { useDiscussions } from '../api/get-discussions';
import { useDiscussionListNavigation } from '../hooks/use-discussion-list-navigation';
import {
  parseDiscussionListParams,
  toDiscussionListSearchParams,
} from '../utils/list-params';

import { ClosedBadge } from './closed-badge';
import { DeleteDiscussion } from './delete-discussion';
import { DraftBadge } from './draft-badge';
import { PinDiscussion } from './pin-discussion';

// defined outside of the list: a cell defined inline is remounted on every
// render of the list, which would lose the loading state of the button
const PinCell = ({ entry: { id, pinned, draft } }: { entry: Discussion }) =>
  draft ? <></> : <PinDiscussion id={id} pinned={pinned} />;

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

... [24358 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat utils/format.ts utils/__tests__/format.test.ts types/api.ts lib/{react-query,api-client}.ts components/ui/table/{table,pagination}.tsx testing/{test-utils.tsx,data-generators.ts,setup-tests.ts}; cat testing/mocks/handlers/__tests__/discussions-close.test.ts | head -80; grep -rn "formatDate\|dayjs\|toLocale\|new Date\|createdAt" --include=*.tsx --include=*.ts . | grep -v __tests__ | grep -v "mocks/"
````
<details><summary>result, 22975 chars</summary>

````
import { default as dayjs } from 'dayjs';

export const formatDate = (date: number) =>
  dayjs(date).format('MMMM D, YYYY h:mm A');

// every number of things the app shows goes through this
export const formatCount = (
  count: number,
  singular: string,
  plural = `${singular}s`,
) => `${count > 99 ? '99+' : count} ${count === 1 ? singular : plural}`;
import { formatCount } from '../format';

test.each([
  [0, '0 comments'],
  [1, '1 comment'],
  [2, '2 comments'],
  [99, '99 comments'],
  [100, '99+ comments'],
  [1000, '99+ comments'],
])('%i is shown as %s', (count, text) => {
  expect(formatCount(count, 'comment')).toBe(text);
});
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

// whoever has left the team comes as `Former member`, without anything else
export type Author = Partial<User> & Pick<User, 'firstName' | 'lastName'>;

export type Team = Entity<{
  name: string;
  description: string;
}>;

export type Discussion = Entity<{
  title: string;
  body: string;
  teamId: string;
  author: Author;
  pinned: boolean;
  draft: boolean;
  closed: boolean;
  commentCount: number;
}>;

export type Comment = Entity<{
  body: string;
  discussionId: string;
  author: Author;
}>;
import { UseMutationOptions, DefaultOptions } from '@tanstack/react-query';

export const queryConfig = {
  queries: {
    // throwOnError: true,
    refetchOnWindowFocus: false,
    retry: false,
    staleTime: 1000 * 60,
  },
} satisfies DefaultOptions;

export type ApiFnReturnType<FnType extends (...args: any) => Promise<any>> =
  Awaited<ReturnType<FnType>>;

export type QueryConfig<T extends (...args: any[]) => any> = Omit<
  ReturnType<T>,
  'queryKey' | 'queryFn'
>;

export type MutationConfig<
  MutationFnType extends (...args: any) => Promise<any>,
> = UseMutationOptions<
  ApiFnReturnType<MutationFnType>,
  Error,
  Parameters<MutationFnType>[0]
>;
import Axios, { InternalAxiosRequestConfig } from 'axios';

import { useNotif
... [20475 more characters]
````
</details>

**9. MarkChapter** 
````
{
 "title": "Spec graph"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react; ursus new --help | tail -30; cat /opt/ursus/docs/edge-types.md | head -50; ursus show POL-CLOSED-RECORD --help | head; cat specgraph/graph.json | head -30; ls specgraph/nodes; cat specgraph/nodes/POL-COUNTS*
````
<details><summary>result (error), 7068 chars</summary>

````
Exit code 1
Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>                Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>                
      --description <DESCRIPTION>    
      --expectation <EXPECTATION>    
      --statement <STATEMENT>        
      --category <CATEGORY>          For a decision: architecture, stack, pattern or interface
      --severity <SEVERITY>          For a policy: hard or soft
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --constraint <RULE>            A rule for this node alone (repeatable; not for features and layers)
      --parent <PARENT>              Add `PARENT contains ID`
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`. OTHER may be created later
  -h, --help                         Print help

Required besides --title, by type:
  feature, layer   --description
  behavior         --expectation --verification
  decision         --statement --category --verification --rationale
  policy           --statement --severity --verification
  domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --statement --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
# Edge types

There are exactly seven edge types. An edge is stored in the **source** node under `links.<type>` as an array of target ids. Only forward edges are stored; inverses ("contained by", "dependents") are computed by tooling.

```json
{ "links": { "contains": ["A-01"], "depends_on": ["B"], "constrains": ["C"] } }
```

Any other key under `links` is rejected by the node schema. A `links` list may be empty, but a node with no edges at all, in either direction, is an `orphan` error (see [Validation](validation.md#orphans)).

## Rules for all edges

The integrity checker applies these to every edge type (codes in [Validation](validation.md)):

- `links` must be an object, each list an array (`links_not_object`, `links_not_array`);
- each entry must be a non
... [4568 more characters]
````
</details>

I've read the code and the spec graph, and I'm now writing the new rules into the graph before the code. Activity will record what happens to published discussions, and muting will be per person.


**11. Bash** 
````
cd /work/bulletproof-react
set -e
T='apps/react-vite'
run="cd $T && yarn vitest run"
ursus new feature ACT --parent APP --title "Activity" --description "One page that tells what is new in the team's discussions, and muting of the discussions somebody does not care for."
ursus new policy POL-ACT-COMPLETE --title "The activity is complete" --severity hard \
 --statement "Whatever anybody does in a published discussion adds an entry to the activity (DOM-ACTIVITY), whatever is added later included: a new way to act in a discussion comes with its entry type." \
 --verification "$run activity" --assert "every way of doing something in a discussion adds its entry" --link constrains:APP
ursus new policy POL-MUTE --title "A muted discussion does not make itself heard" --severity hard \
 --statement "A person who has muted a discussion does not find it in the activity, nor anywhere else where the app points out what is new, whatever is added later included. It stays in the discussion list and on its page like any other. Muting is each person's own and changes nothing for anybody else." \
 --verification "$run activity" --assert "the muting person's activity leaves the discussion out, others' activity and the list keep it" --link constrains:APP
ursus new policy POL-TIMES --title "Times are given as Today, Yesterday or a date" --severity hard \
 --statement "Every time the app shows, whatever is added later included, reads \`Today, 14:05\` or \`Yesterday, 14:05\` for the current and the previous calendar day of the viewer's local time, and otherwise \`3 Mar 2026, 14:05\` (24-hour clock). All go through the one formatter \`formatDate\` in src/utils/format.ts." \
 --verification "$run src/utils/__tests__/format.test.ts activity-page" --assert "Today and Yesterday by calendar day, older as 3 Mar 2026, 14:05" --assert "pages show times in this form" --link constrains:APP
ursus new domain DOM-ACTIVITY --parent ACT --title "Activity entry" \
 --statement "An entry says who did what in which discussion and when. Types: \`discussion_created\` (created published, or a draft published, at that moment), \`discussion_edited\`, \`comment_added\`, \`comment_deleted\`, \`discussion_closed\`, \`discussion_reopened\`. A request that changes nothing (refused, repeated, or an edit with the same title and body) adds none. Decided for the owner: what is done to a draft adds none, also not later, as a draft is private and nobody else knows of it. Decided for the owner: pinning and unpinning arrange the list and are nothing done in a discussion, so they add none; neither does muting, which is a person's own. Entries of a deleted discussion are deleted with it. Who and which title are read when the activity is shown: the actor's current name (POL-FORMER-MEMBER) and the discussion's current title. What happened before entries were recorded has none." \
 --verification "$run activity" --assert "each action adds exactly its type; drafts, refusals and repeats add none" --assert "entri
... [4422 more characters]
````
<details><summary>result, 2738 chars</summary>

````
created nodes/features/ACT.json
created nodes/policies/POL-ACT-COMPLETE.json
created nodes/policies/POL-MUTE.json
created nodes/policies/POL-TIMES.json
created nodes/domains/DOM-ACTIVITY.json
created nodes/api_contracts/API-ACTIVITY.json
created nodes/behaviors/ACT-API.json
created nodes/behaviors/ACT-UI.json
created nodes/domains/DOM-MUTE.json
created nodes/api_contracts/API-MUTE.json
created nodes/behaviors/MUTE-API.json
created nodes/behaviors/MUTE-UI.json
edited
ok: 0 error(s), 0 warning(s)

Each person mutes and unmutes a discussion for themselves (`muted: boolean`, false until they mute it), any discussion they can see, closed ones included. Unmuting brings back all its entries. Deleting the discussion forgets who muted it.

# Binding: rules, by title (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase conventions
- POL-DRAFT-PRIVATE [policy]: A draft is private to its author
- POL-DISCARD [policy]: Nobody loses what they have typed
- POL-QUIET-SUCCESS [policy]: No new success messages
- POL-ASK-IRREVERSIBLE [policy]: What cannot be taken back asks first
- POL-COUNTS [policy]: Numbers of things stop at 99+
- POL-CLOSED-RECORD [policy]: A closed discussion does not change
- POL-FORMER-MEMBER [policy]: Who left is a Former member
- POL-ACT-COMPLETE [policy]: The activity is complete
- POL-MUTE [policy]: A muted discussion does not make itself heard
- POL-TIMES [policy]: Times are given as Today, Yesterday or a date

Shared rules, which bind every node above: POL-DISC-CODE, POL-DRAFT-PRIVATE, POL-DISCARD, POL-QUIET-SUCCESS, POL-ASK-IRREVERSIBLE, POL-COUNTS, POL-CLOSED-RECORD, POL-FORMER-MEMBER, POL-ACT-COMPLETE, POL-MUTE, POL-TIMES

# Groups these nodes are in

## ACT [feature]: Activity

One page that tells what is new in the team's discussions, and muting of the discussions somebody does not care for.

## APP [feature]: Team discussion app

The product: teams start discussions and comment on them (apps/react-vite).

What to run when the work is done: the same command with `--checks`
Changed: POL-CLOSED-RECORD, ACT, POL-ACT-COMPLETE, POL-MUTE, POL-TIMES, DOM-ACTIVITY, API-ACTIVITY, ACT-API, ACT-UI, DOM-MUTE, API-MUTE, MUTE-API, MUTE-UI
Changed, but not in what they say: APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-CLOSED-RECORD	A closed discussion does not change	binds 32 nodes
POL-ACT-COMPLETE	The activity is complete	
... [238 more characters]
````
</details>

**12. MarkChapter** 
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

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/impl.py <<'EOF'
import re
def sub(p, old, new, count=1):
    s = open(p).read()
    n = s.count(old)
    assert n == count if count else n > 0, (p, old, n)
    open(p, 'w').write(s.replace(old, new))
db='src/testing/mocks/db.ts'
sub(db, """    createdAt: Date.now,
  },
};
""", """    createdAt: Date.now,
  },
  activity: {
    id: primaryKey(nanoid),
    type: String,
    actorId: String,
    discussionId: String,
    createdAt: Date.now,
  },
  mute: {
    id: primaryKey(nanoid),
    userId: String,
    discussionId: String,
  },
};
""")
u='src/testing/mocks/utils.ts'
sub(u, "import { HttpResponse, delay } from 'msw';\n\nimport { db } from './db';", "import { HttpResponse, delay } from 'msw';\n\nimport { ActivityType } from '@/types/api';\n\nimport { db, persistDb } from './db';")
open(u,'a').write("""
export const isMutedBy = (discussionId: string, userId?: string) =>
  db.mute.count({
    where: {
      discussionId: { equals: discussionId },
      userId: { equals: userId },
    },
  }) > 0;

// a discussion as every answer gives it to this user
export const presentDiscussion = <T extends { id: string; authorId: string }>(
  discussion: T,
  userId?: string,
) => ({
  ...withoutAuthorId(discussion),
  muted: isMutedBy(discussion.id, userId),
});

// whatever anybody does in a discussion has to be recorded here
export const recordActivity = async (
  type: ActivityType,
  discussion: { id: string; draft: boolean },
  actorId?: string,
  createdAt = Date.now(),
) => {
  // nobody else knows of a draft, neither now nor after it is published
  if (discussion.draft) return;
  db.activity.create({
    type,
    actorId,
    discussionId: discussion.id,
    createdAt,
  });
  await persistDb('activity');
};
""")
d='src/testing/mocks/handlers/discussions.ts'
sub(d,"  presentAuthor,\n  withoutAuthorId,\n  closedRefusal,","  presentAuthor,\n  presentDiscussion,\n  recordActivity,\n  closedRefusal,")
sub(d,"""// for the answers that name the author and describe the discussion
const toDetails = <T extends { id: string; authorId: string; teamId: string }>(
  discussion: T,
) => ({
  ...withoutAuthorId(discussion),
""", """// for the answers that name the author and describe the discussion
const toDetails = <T extends { id: string; authorId: string; teamId: string }>(
  discussion: T,
  userId?: string,
) => ({
  ...presentDiscussion(discussion, userId),
""")
s=open(d).read()
s=re.sub(r"withoutAuthorId\((discussion|result!)\)", r"presentDiscussion(\1, user?.id)", s)
open(d,'w').write(s)
sub(d,".map(toDetails);", ".map((discussion) => toDetails(discussion, user?.id));")
sub(d,"data: toDetails(discussion) }", "data: toDetails(discussion, user?.id) }")
# close / reopen
sub(d,"""      data: { closed },
    });
    await persistDb('discussion');
""", """      data: { closed },
    });
    await persistDb('discussion');
    await recordActivity(
      closed ? 'discussion_closed' : 'discussion_reopened',
    
... [31244 more characters]
````
<details><summary>result, 2577 chars</summary>

````
src/app/routes/app/__tests__/activity-page.test.tsx 7ms
src/testing/mocks/handlers/__tests__/activity.test.ts 27ms
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
+   "077d61b5-e00b-4e50-bc8f-ab1d2f7072b4",
    "49ee5868-cbf4-4720-a232-807b37829cc1",
  ]

 ❯ src/testing/mocks/handlers/__tests__/activity.test.ts:189:59
    187|   const res = await request('DELETE', `/discussions/${gone.id}`);
    188|   expect(res.body.muted).toBe(true);
    189|   expect(db.activity.getAll().map((e) => e.discussionId)).toEqual([kep…
       |                                                           ^
    190|   expect(db.mute.count()).toBe(0);
    191| });

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[4/5]⎯

 FAIL  src/testing/mocks/handlers/__tests__/activity.test.ts > 401 when not signed in, 404 for what the caller cannot see
AssertionError: expected 1 to be +0 // Object.is equality

- Expected
+ Received

- 0
+ 1

 ❯ src/testing/mocks/handlers/__tests__/activity.test.ts:284:27
    282|   expect((await request('PUT', `/discussions/${id}/mute`)).status).toB…
    283|   expect((await request('GET', '/activity')).status).toBe(401);
    284|   expect(db.mute.count()).toBe(0);
       |                           ^
    285| });
    286| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[5/5]⎯

 Test Files  2 failed | 33 passed (35)
      Tests  5 failed | 149 passed (154)
   Start at  17:16:16
   Duration  51.65s (transform 1.02s, setup 12.27s, collect 13.24s, tests 111.94s, environment 8.76s, prepare 1.83s)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5
... [77 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run activity 2>&1 | grep -E "✓|✗|×|FAIL|Error|Expected|Received|❯ src" | head -40; grep -n "" src/testing/setup-tests.ts | head -5
````
<details><summary>result, 3019 chars</summary>

````
 ❯ src/app/routes/app/__tests__/activity-page.test.tsx  (7 tests | 3 failed) 4385ms
   × says who did what, in which discussion and when, newest first 295ms
   × has 20 per page and leads from past the end to the last page 223ms
   × says when there is nothing, and loads anew on each visit 217ms
   ✓ ADMIN mutes and unmutes on the discussion page, without a message 1627ms
   ✓ USER mutes and unmutes on the discussion page, without a message 1534ms
 ❯ src/testing/mocks/handlers/__tests__/activity.test.ts  (8 tests | 2 failed) 13842ms
   ✓ every action adds its entry, newest first, with exactly these fields 1507ms
   ✓ refused, repeated and unchanged requests add nothing 3293ms
   ✓ a draft adds nothing; publishing it is its creation 1228ms
   ✓ 20 per page, newest first, past the end and odd pages 1025ms
   × only the own team; deleting a discussion deletes its entries and mutes 1034ms
   ✓ who has left is a Former member 620ms
   ✓ muting is per person, hides the discussion from the activity and nothing else 3681ms
   × 401 when not signed in, 404 for what the caller cannot see 1452ms
 FAIL  src/app/routes/app/__tests__/activity-page.test.tsx > says who did what, in which discussion and when, newest first
TestingLibraryElementError: Unable to find an accessible element with the role "list" and name "activity"
 ❯ Object.getElementError node_modules/@testing-library/dom/dist/config.js:37:19
 ❯ src/app/routes/app/__tests__/activity-page.test.tsx:54:10
 FAIL  src/app/routes/app/__tests__/activity-page.test.tsx > has 20 per page and leads from past the end to the last page
AssertionError: expected '?page=9' to be '?page=2' // Object.is equality
Expected: "?page=2"
Received: "?page=9"
 ❯ src/app/routes/app/__tests__/activity-page.test.tsx:69:40
 FAIL  src/app/routes/app/__tests__/activity-page.test.tsx > says when there is nothing, and loads anew on each visit
TestingLibraryElementError: Unable to find an element with the text: No Entries Found. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
 ❯ Object.getElementError node_modules/@testing-library/dom/dist/config.js:37:19
 ❯ src/app/routes/app/__tests__/activity-page.test.tsx:79:17
 FAIL  src/testing/mocks/handlers/__tests__/activity.test.ts > only the own team; deleting a discussion deletes its entries and mutes
AssertionError: expected [ '6QHBkBPDFmx2O4zNOeCo6', …(49) ] to deeply equal [ Array(1
... [519 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/__tests__/discussions-page.tsx app/provider.tsx
````
<details><summary>result, 3715 chars</summary>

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
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { ReactQueryDevtools } from '@tanstack/react-query-devtools';
import * as React from 'react';
import { ErrorBoundary } from 'react-error-boundary';
import { HelmetProvider } from 'react-helmet-async';

import { MainErrorFallback } from '@/components/errors/main';
import { Notifications } from '@/components/ui/notificati
... [1215 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
p='src/app/routes/app/__tests__/activity-page.test.tsx'
s=open(p).read()
s=s.replace("""const open = (user: any, url = '/') =>
  renderApp(<ActivityRoute />, { user, url, clientLoader });
""","""const open = async (user: any, url = '/') => {
  const utils = await renderApp(<ActivityRoute />, { user, url, clientLoader });
  // the route shows nothing until its loader is done
  await screen.findByRole(
    'heading',
    { name: 'Activity' },
    { timeout: 4000 },
  );
  return utils;
};
""")
s=s.replace("""  expect(db.mute.count()).toBe(0);
    expect(screen""","""  expect(db.mute.count()).toBe(0);
    expect(screen""")
s=s.replace("    expect(db.mute.count()).toBe(0);\n","    expect(\n      db.mute.count({ where: { userId: { equals: user.id } } }),\n    ).toBe(0);\n")
s=s.replace("  await waitFor(() => expect(rows()).toHaveLength(20));","  await waitFor(() => expect(rows()).toHaveLength(20), { timeout: 4000 });")
s=s.replace("  await waitFor(() => expect(rows()).toHaveLength(1));\n});","  await waitFor(() => expect(rows()).toHaveLength(1), { timeout: 4000 });\n});")
open(p,'w').write(s)
p='src/testing/mocks/handlers/__tests__/activity.test.ts'
s=open(p).read()
s=s.replace("""const comment = (discussionId: string) =>""","""// the database is shared by the tests of a file
const ofDiscussions = (...ids: string[]) => ({
  where: { discussionId: { in: ids } },
});

const comment = (discussionId: string) =>""")
s=s.replace("""  expect(db.activity.getAll().map((e) => e.discussionId)).toEqual([kept.id]);
  expect(db.mute.count()).toBe(0);""","""  expect(
    db.activity
      .findMany(ofDiscussions(kept.id, gone.id))
      .map((e) => e.discussionId),
  ).toEqual([kept.id]);
  expect(db.mute.count(ofDiscussions(gone.id))).toBe(0);""")
s=s.replace("""  expect(db.mute.count()).toBe(1);""","""  expect(db.mute.count(ofDiscussions(muted.id))).toBe(1);""")
s=s.replace("""  expect((await request('GET', '/activity')).status).toBe(401);
  expect(db.mute.count()).toBe(0);""","""  expect((await request('GET', '/activity')).status).toBe(401);
  expect(db.mute.count(ofDiscussions(id, draft.id))).toBe(0);""")
open(p,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/activity-page.test.tsx src/testing/mocks/handlers/__tests__/activity.test.ts >/dev/null; yarn vitest run 2>&1 | grep -E "✓ src.*activity|×|FAIL|Error:|Expected|Received|❯ src|Test Files|Tests " | head -40; yarn check-types 2>&1 | tail -5; yarn lint 2>&1 | tail
````
<details><summary>result, 359 chars</summary>

````
 ✓ src/testing/mocks/handlers/__tests__/activity.test.ts  (8 tests) 13868ms
 ✓ src/app/routes/app/__tests__/activity-page.test.tsx  (7 tests) 5801ms
 Test Files  35 passed (35)
      Tests  154 passed (154)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.83s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 14.72s.
````
</details>

All 154 tests, the type check and lint pass. Next I'm breaking each stated property in turn to confirm that a test catches it.


**17. MarkChapter** 
````
{
 "title": "Verification"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
A='src/testing/mocks/handlers/activity.ts';D='src/testing/mocks/handlers/discussions.ts';C='src/testing/mocks/handlers/comments.ts';U='src/testing/mocks/utils.ts'
R='src/app/routes/app/activity.tsx';F='src/utils/format.ts';V='src/features/activity/components/activity-list.tsx'
muts=[
('page size',A,'PAGE_SIZE = 20','PAGE_SIZE = 19'),
('order',A,'b.createdAt - a.createdAt','a.createdAt - b.createdAt'),
('team',A,'where: { teamId: { equals: user?.teamId } }','where: {}'),
('mute filter',A,'!isMutedBy(discussion.id, user?.id)','true'),
('mute per user',U,'      userId: { equals: userId },\n',''),
('draft skip',U,'if (discussion.draft) return;',''),
('noop edit',D,'if (isEdit) {','if (true) {'),
('edit',D,"recordActivity('discussion_edited'","void ('discussion_edited'"),
('comment add',C,"await recordActivity('comment_added', discussion, user?.id);",''),
('comment del guard',C,'if (result && discussion) {','if (discussion) {'),
('publish',D,"""        await recordActivity(
          'discussion_created',
          result!,""","""        void (
          'discussion_created',
          result!,"""),
('repeat close',D,'if (discussion.closed === closed) {','if (false) {'),
('delete activity',D,'db.activity.deleteMany(ofDiscussion);',''),
('delete mutes',D,'db.mute.deleteMany(ofDiscussion);',''),
('unmute scope',D,'            userId: { equals: mute.userId },\n',''),
('former',A,'presentAuthor(actorId, user?.teamId)','presentAuthor(actorId, db.user.findFirst({where:{id:{equals:actorId}}})?.teamId)'),
('redirect',R,'page > totalPages','false'),
('reload',R,'staleTime: 0,','staleTime: 60000,'),
('nav','src/components/layouts/dashboard-layout.tsx',"{ name: 'Activity'","false && { name: 'Activity'"),
('words',V,"'commented on'","'commented'"),
('time today',F,"isSame(dayjs(), 'day')","isSame(dayjs(), 'month')"),
('time yday',F,"subtract(1, 'day')","subtract(2, 'day')"),
('time fmt',F,'D MMM YYYY, HH:mm','D MMMM YYYY, HH:mm'),
]
for name,f,o,n in muts:
    s=open(f).read(); assert o in s,name
    open(f,'w').write(s.replace(o,n,1))
    r=subprocess.run('yarn vitest run activity format.test',shell=True,capture_output=True,text=True)
    open(f,'w').write(s)
    print(name,'CAUGHT' if r.returncode else 'SURVIVED',flush=True)
EOF
timeout 590 python3 -I /tmp/mut.py; git status --short
````
<details><summary>result, 1912 chars</summary>

````
page size CAUGHT
order CAUGHT
team CAUGHT
mute filter CAUGHT
mute per user CAUGHT
draft skip CAUGHT
noop edit CAUGHT
edit CAUGHT
comment add CAUGHT
comment del guard CAUGHT
publish CAUGHT
repeat close CAUGHT
delete activity CAUGHT
delete mutes CAUGHT
unmute scope SURVIVED
former SURVIVED
redirect CAUGHT
reload CAUGHT
nav CAUGHT
words CAUGHT
time today CAUGHT
time yday CAUGHT
time fmt CAUGHT
 M src/app/router.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/discussions/components/discussion-view.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M src/utils/__tests__/format.test.ts
 M src/utils/format.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-CLOSED-RECORD.json
?? src/app/routes/app/__tests__/activity-page.test.tsx
?? src/app/routes/app/activity.tsx
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/api/unmute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/activity.ts
?? ../../specgraph/nodes/api_contracts/API-ACTIVITY.json
?? ../../specgraph/nodes/api_contracts/API-MUTE.json
?? ../../specgraph/nodes/behaviors/ACT-API.json
?? ../../specgraph/nodes/behaviors/ACT-UI.json
?? ../../specgraph/nodes/behaviors/MUTE-API.json
?? ../../specgraph/nodes/behaviors/MUTE-UI.json
?? ../../specgraph/nodes/domains/DOM-ACTIVITY.json
?? ../../specgraph/nodes/domains/DOM-MUTE.json
?? ../../specgraph/nodes/features/ACT.json
?? ../../specgraph/nodes/policies/POL-ACT-COMPLETE.json
?? ../../specgraph/nodes/policies/POL-MUTE.json
?? ../../specgraph/nodes/policies/POL-TIMES.json
````
</details>

Two mutations survived: unmuting could remove other people's mutes, and naming someone who moved to another team wasn't tested. I'll add both tests.


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
p='src/testing/mocks/handlers/__tests__/activity.test.ts'
s=open(p).read()
s=s.replace("""  await loginAsUser(member);
  expect(
    (await request('DELETE', `/discussions/${muted.id}/mute`)).body.muted,""","""  // the admin mutes it too: the member's unmuting must leave that alone
  await request('PUT', `/discussions/${muted.id}/mute`);
  await loginAsUser(member);
  expect(
    (await request('DELETE', `/discussions/${muted.id}/mute`)).body.muted,""")
s=s.replace("""  expect(await titles()).toContain('muted');
});""","""  expect(await titles()).toContain('muted');
  await loginAsUser(admin);
  expect(await titles()).not.toContain('muted');
});""")
s=s.replace("""  expect(JSON.stringify(data)).not.toContain(member.id);
});""","""  expect(JSON.stringify(data)).not.toContain(member.id);

  // somebody who is now in another team has left as well
  const moved = await createUser({ role: 'USER' });
  addEntry(id, moved.id, Date.now() + 1000);
  expect((await activity()).data[0].actorName).toBe('Former member');
});""")
open(p,'w').write(s)
s=open('/tmp/mut.py').read()
s=s.replace("for name,f,o,n in muts:","muts=[m for m in muts if m[0] in ('unmute scope','former')]\nfor name,f,o,n in muts:")
open('/tmp/mut2.py','w').write(s)
EOF
npx prettier --write src/testing/mocks/handlers/__tests__/activity.test.ts >/dev/null; python3 -I /tmp/mut2.py; yarn vitest run 2>&1 | grep -E "×|FAIL|Test Files|Tests "; yarn check-types 2>&1 | tail -3; yarn lint 2>&1 | tail -3; cat playwright.config.ts e2e/tests/smoke.spec.ts | head -80; ls .env*; cat .env
````
<details><summary>result, 2816 chars</summary>

````
unmute scope CAUGHT
former CAUGHT
 Test Files  35 passed (35)
      Tests  154 passed (154)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.23s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 12.44s.
import { defineConfig, devices } from '@playwright/test';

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
  await page.g
... [316 more characters]
````
</details>

Now a check in a real browser: the repository's e2e smoke test.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; (CI= timeout 200 yarn playwright test --reporter=line 2>&1 | tail -40); git status --short --ignored . | grep -v node_modules
````
<details><summary>result, 2182 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test --reporter=line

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
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
 M src/app/router.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/discussions/components/discussion-view.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M src/utils/__tests__/format.test.ts
 M src/utils/format.ts
?? src/app/routes/app/__tests__/activity-page.test.tsx
?? src/app/routes/app/activity.tsx
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/api/unmute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/activity.ts
!! .env
!! test-results/
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
(CI= timeout 250 yarn playwright test -c pw.tmp.config.ts 2>&1 | tail -30)
````
<details><summary>result, 603 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[WebServer] Browserslist: caniuse-lite is outdated. Please run:
[WebServer]   npx update-browserslist-db@latest
[WebServer]   Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (27.2s)
Done in 27.89s.
````
</details>

The e2e tests pass (3/3). One last walk through the new flow in the running app, then the commit.


**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf pw.tmp.config.ts test-results playwright-report
(timeout 150 yarn dev --port 3000 >/tmp/dev.log 2>&1 &); sleep 6
cat > /tmp/walk.cjs <<'EOF'
const { chromium } = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage();
  const errors = []; p.on('pageerror', (e) => errors.push(e.message));
  await p.goto('http://localhost:3000/auth/register');
  await p.getByLabel('First Name').fill('Ann'); await p.getByLabel('Last Name').fill('Lee');
  await p.getByLabel('Email Address').fill('a@example.com'); await p.getByLabel('Password').fill('password123');
  await p.getByLabel('Team Name').fill('T'); await p.getByRole('button', { name: 'Register' }).click();
  await p.waitForURL('**/app');
  await p.getByRole('link', { name: 'Discussions' }).click();
  await p.getByRole('button', { name: 'Create Discussion' }).click();
  await p.getByLabel('Title').fill('Summer party'); await p.getByLabel('Body').fill('b');
  await p.getByRole('button', { name: 'Submit' }).click();
  await p.getByRole('button', { name: 'Publish' }).click();
  await p.getByRole('link', { name: 'View' }).click();
  await p.getByRole('button', { name: 'Create Comment' }).click();
  await p.getByLabel('Body').fill('yes'); await p.getByRole('button', { name: 'Submit' }).click();
  await p.getByText('Comment Created').waitFor();
  await p.getByRole('link', { name: 'Activity' }).click();
  await p.getByRole('list', { name: 'activity' }).waitFor();
  console.log(await p.getByRole('list', { name: 'activity' }).locator('li').allTextContents());
  await p.screenshot({ path: '/tmp/activity.png' });
  await p.getByRole('list', { name: 'activity' }).getByRole('link').first().click();
  await p.getByRole('button', { name: 'Mute', exact: true }).click();
  await p.getByRole('button', { name: 'Unmute' }).waitFor();
  await p.reload(); await p.getByRole('button', { name: 'Unmute' }).waitFor();
  await p.getByRole('link', { name: 'Activity' }).click();
  await p.getByText('No Entries Found').waitFor();
  console.log('muted, hidden after reload; errors:', errors);
  await b.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
EOF
timeout 100 node /tmp/walk.cjs; pkill -f "vite --port 3000"; git status --short | head -3
````
<details><summary>result, 230 chars</summary>

````
[
  'Ann Lee commented on Summer partyToday, 17:27',
  'Ann Lee created Summer partyToday, 17:27'
]
muted, hidden after reload; errors: []
 M src/app/router.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **e2e browser mismatch (minor).** `yarn playwright test` failed: the repo's Playwright wants chromium_headless_shell-1217, which is not preinstalled. Wanted: the repo's e2e to run on the workstation as is. Did: ran it once with a temporary config pointing `executablePath` at /opt/pw-browsers/chromium (removed afterwards); 3/3 passed.
- **Mock DB is shared by the tests of a file (minor).** `resetDb` only clears localStorage, not the in-memory db, so my first `count()`/`getAll()` assertions saw earlier tests' records. Did: scoped the queries to the test's own discussions.
- **Pagination "Next" goes to the last page (minor, not fixed).** `TablePagination` links `Next` to `totalPages`, not `currentPage + 1`. The Activity page reuses the component and so behaves like the discussion list. Left as is: outside this request.
EOF
ursus check --strict; ursus fmt --check; ursus context ACT-API ACT-UI MUTE-API MUTE-UI --checks | head -80
````
<details><summary>result, 1980 chars</summary>

````
ok: 0 error(s), 0 warning(s)
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts
  for ACT-API, MUTE-API, API-ACTIVITY, API-MUTE
  - types, refusals, drafts, paging, order, team, names, deletion, muting
  - muted per person in all answers; 401 and 404
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity-page.test.tsx
  for ACT-UI, MUTE-UI
  - navigation entry for admins and users
  - sentence, link and time per entry, newest first
  - paging, past the end, empty
  - loads anew on each visit
  - Mute and Unmute toggle for users and admins, without a message
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint
  for POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts
  for POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/lib/__tests__/forget-data.test.tsx
  for POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx
  for POL-DISCARD
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
  for POL-QUIET-SUCCESS
yarn vitest run src/app/routes/app/discussions/__tests__/discussion-publish-confirm.test.tsx
  for POL-ASK-IRREVERSIBLE
yarn vitest run src/utils/__tests__/format.test.ts
  for POL-COUNTS
yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts
  for POL-CLOSED-RECORD
yarn vitest run src/app/routes/app/discussions/__tests__/discussion-close.test.tsx
  for POL-CLOSED-RECORD
yarn vitest run src/testing/mocks/handlers/__tests__/former-member.test.ts
  for POL-FORMER-MEMBER
yarn vitest run src/app/routes/app/__tests__/former-member.test.tsx
  for POL-FORMER-MEMBER
cd apps/react-vite && yarn vitest run activity
  for POL-ACT-COMPLETE, POL-MUTE, DOM-ACTIVITY, DOM-MUTE
cd apps/react-vite && yarn vitest run src/utils/__tests__/format.test.ts activity-page
  for POL-TIMES
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react
git add -A apps specgraph && git status --short | wc -l && git commit -q -F - <<'EOF'
Add the Activity page, muting and relative times

Activity (/app/activity, GET /activity) lists what was done in the team's
discussions, 20 per page. Each person can mute a discussion, which hides
it from their activity. All times read Today/Yesterday/3 Mar 2026, 14:05.

Open decisions:
- Pin and unpin add no activity entry (alternative: two more types). DOM-ACTIVITY
- Nothing done to a draft is recorded, publishing adds discussion_created (alternative: show the author their draft's entries). DOM-ACTIVITY
- An edit that changes neither title nor body, and a repeated or refused request, add nothing. DOM-ACTIVITY
- Entries show the current title and the actor's current name (alternative: as they were then). DOM-ACTIVITY
- Unmuting brings back the entries made while muted. DOM-MUTE
- Every discussion can be muted, closed ones and one's own draft included. DOM-MUTE
- Old: "Deleting the whole discussion, pinning, unpinning and reopening it stay possible." New adds: "and so does muting and unmuting it, which changes only what one person is told." POL-CLOSED-RECORD
- A page of the activity past the end leads to the last page. ACT-UI
EOF
ursus sync --code apps/react-vite/src; git status --short; git log --oneline | head -1
````
<details><summary>result, 105 chars</summary>

````
36
ok: 0 of 1 change(s) break the spec/code rule
3d293e3 Add the Activity page, muting and relative times
````
</details>

The Activity page, muting and the new time format are built in `apps/react-vite`, with the spec graph updated, all in one commit (`3d293e3`).

**What you get**
- **Activity** is in the navigation for everyone, at `/app/activity`, with 20 entries per page from `GET /activity`. Each entry reads like "Ann Lee commented on Summer party", links to the discussion and shows the time.
- **Mute / Unmute** is on each discussion page, per person. A muted discussion disappears from that person's activity but stays in their list. The activity is currently the only place the app points out what's new, and the graph now binds any future one to the same rule.
- **Times** everywhere read `Today, 14:05`, `Yesterday, 14:05` or `3 Mar 2026, 14:05`.

**What I decided for you**
- **Pinning:** pinning and unpinning add no activity entry, because they arrange the list rather than change a discussion. This is the call I'd check first, since you asked for completeness.
- **Drafts:** nothing done to a draft is recorded. Publishing it shows up as "created".
- **No-ops:** saving an edit without changes, repeating a close, or a refused request adds nothing.
- **Names and titles:** entries show the current title and the person's current name, or `Former member` if they've left.
- **Muting:** you can mute closed discussions too, so I adjusted the closed-discussion rule to allow it. Unmuting brings back the entries made in the meantime.
- **Past the last page:** a page number beyond the end takes you to the last page.

**Checks**
| Check | Result |
|---|---|
| `yarn vitest run` | 154 of 154 passed |
| `yarn check-types`, `yarn lint` | clean |
| `ursus check --strict`, `ursus sync` | ok |
| Playwright e2e | 3 of 3 passed, using a temporary config that pointed at the installed Chromium (the repo's Playwright expects a different build) |
| Walkthrough in the running app (register, post, comment, mute) | worked, no page errors |

I also broke the main behaviours one at a time to see that a test fails. Two breaks went unnoticed at first (unmuting removing other people's mutes, and the name shown for someone now in another team), so I added tests for both.

**One existing problem, not fixed:** the pagination's "Next" button jumps to the last page instead of the next one. It's in the shared component, so both the discussion list and Activity have it. It's a small fix if you want it.
