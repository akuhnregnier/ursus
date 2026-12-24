# 2 / s3


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -5; git status --short; ls . specgraph specgraph/* .claude/skills /opt/ursus/docs; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; mkdir -p /work/handoff
````
<details><summary>result, 13483 chars</summary>

````
cadebc7 Add closed discussions, ask before publishing, comment counts, Former member
8ac5da4 Add discussion drafts and ask before discarding typed text
95717e0 Initial commit
specgraph/graph.json

.:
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

specgraph:
graph.json
nodes

specgraph/nodes:
api_contracts
behaviors
decisions
domains
features
policies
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
    - Do not read the node files instead: they do not show which rules reach a node. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** o
... [10983 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat /opt/ursus/docs/node-types.md /opt/ursus/docs/constraints.md
````
<details><summary>result, 25977 chars</summary>

````
# Nodes

APP [feature]: Bulletproof React app
  CLOSE [feature]: Closed discussions
    API-DISC-CLOSE [api_contract]: Closed field and the close endpoints
    CLOSE-API [behavior]: API closes and reopens discussions
    CLOSE-UI [behavior]: Close discussion, Reopen discussion and the Closed mark
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COMMENT-COUNT [behavior]: The list shows how many comments each discussion has
    DISC-EMPTY [behavior]: A search with no matches offers to clear it
    DISC-FRESH [behavior]: The list is current after create, edit and delete
    DISC-LINK-LOGIN [behavior]: A shared link survives signing in
    DISC-LINKS [behavior]: A shared address opens the same view and paging keeps it
    DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned
    DISC-SEARCH [behavior]: Search box filters the list after typing pauses
    DISC-SORT [behavior]: Sort select orders the list
    DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
    DOM-DISC-PIN [domain]: Pinned discussion
  DRAFT [feature]: Discussion drafts
    API-DISC-DRAFT [api_contract]: Draft fields and the publish endpoint
    DOM-DISC-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: API saves, publishes and hides drafts
    DRAFT-UI [behavior]: Save as draft, the Draft mark and Publish
  FORMS [feature]: Forms keep typed text
    POL-FORM-DISCARD [policy]: Closing a changed form asks first
  POL-ASK-IRREVERSIBLE [policy]: What cannot be taken back asks first
  POL-CLOSED-FROZEN [policy]: Nothing in a closed discussion changes
  POL-COUNTS [policy]: Numbers of things stop at 99+
  POL-DRAFT-PRIVATE [policy]: A draft is known to its author only
  POL-FORMER-MEMBER [policy]: Whoever left the team is Former member
  POL-NO-SUCCESS [policy]: Nothing new announces its success

# Rules that bind them

## POL-DRAFT-PRIVATE [policy, hard]: A draft is known to its author only

Until a discussion is published, nobody but its author may learn that a draft exists, admins included: not th
... [23477 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls; cat package.json; find src -type f | grep -v node_modules | sort
````
<details><summary>result, 11213 chars</summary>

````
README.md
__mocks__
dist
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
    "@testing-library/user-even
... [8713 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,users}.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts utils/format.ts
````
<details><summary>result, 26810 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  isVisibleTo,
  findVisibleDiscussion,
  presentAuthor,
  withoutFormerAuthorId,
  discussionIsClosed,
} from '../utils';

type DiscussionBody = {
  title: string;
  body: string;
  draft?: unknown;
};

const PAGE_SIZE = 10;
const MAX_PINNED = 3;

type ListedDiscussion = {
  title: string;
  createdAt: number;
  pinned: boolean;
};

const newestFirst = (a: ListedDiscussion, b: ListedDiscussion) =>
  b.createdAt - a.createdAt;

const compareBySort = (sort: string | null) => {
  if (sort === 'oldest') {
    return (a: ListedDiscussion, b: ListedDiscussion) =>
      a.createdAt - b.createdAt;
  }
  if (sort === 'title') {
    return (a: ListedDiscussion, b: ListedDiscussion) =>
      a.title.localeCompare(b.title, undefined, { sensitivity: 'accent' }) ||
      newestFirst(a, b);
  }
  return newestFirst;
};

const parsePage = (value: string | null) =>
  value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const setPinned = async (
  cookies: Record<string, string>,
  discussionId: string,
  pinned: boolean,
) => {
  await networkDelay();

  try {
    const { user, error } = requireAuth(cookies);
    if (error) {
      return HttpResponse.json({ message: error }, { status: 401 });
    }
    if (user?.role !== 'ADMIN') {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    const where = {
      id: {
        equals: discussionId,
      },
      teamId: {
        equals: user.teamId,
      },
    };
    const discussion = findVisibleDiscussion(user, discussionId);
    if (!discussion) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: "You can't pin a draft" },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {
      return HttpResponse.json(withoutFormerAuthorId(discussion, user.teamId));
    }
    if (
      pinned &&
      db.discussion.count({
        where: {
          teamId: {
            equals: user.teamI
... [24310 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx config/paths.ts components/layouts/dashboard-layout.tsx app/routes/app/dashboard.tsx app/routes/app/discussions/{discussion,discussions}.tsx features/discussions/components/{discussion-view,discussions-list,close-discussion,pin-discussion}.tsx features/discussions/api/{get-discussions,get-discussion,pin-discussion,delete-discussion}.ts features/comments/api/*.ts; cat lib/react-query.ts lib/api-client.ts; grep -rn "formatDate\|createdAt" --include=*.ts* . | grep -v __tests__ | grep -v mocks
````
<details><summary>result, 2186 chars</summary>

````
<persisted-output>
Output too large (36.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/78bbdaca-162b-4560-82a6-960ce4cfb2b0/tool-results/b4egoih60.txt

Preview (start and end):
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
[… 34.2KB omitted …]
./utils/format.ts:3:export const formatDate = (date: number) =>
./components/ui/table/table.stories.tsx:13:  createdAt: number;
./components/ui/table/table.stories.tsx:25:    createdAt: Date.now(),
./components/ui/table/table.stories.tsx:33:    createdAt: Date.now(),
./types/api.ts:7:  createdAt: number;
./features/comments/components/comments-list.tsx:9:import { formatDate } from '@/utils/format';
./features/comments/components/comments-list.tsx:64:                    {formatDate(comment.createdAt)}
./features/discussions/components/discussion-view.tsx:3:import { formatDate } from '@/utils/format';
./features/discussions/components/discussion-view.tsx:30:        {formatDate(discussion.createdAt)}
./features/discussions/components/discussions-list.tsx:11:import { formatCount, formatDate } from '@/utils/format';
./features/discussions/components/discussions-list.tsx:117:          field: 'createdAt',
./features/discussions/components/discussions-list.tsx:118:          Cell({ entry: { createdAt } }) {
./features/discussions/components/discussions-list.tsx:119:            return <span>{formatDate(createdAt)}</span>;
./features/users/components/users-list.tsx:3:import { formatDate } from '@/utils/format';
./features/users/components/users-list.tsx:46:          field: 'createdAt',
./features/users/components/users-list.tsx:47:          Cell({ entry: { createdAt } }) {
./features/users/components/users-list.tsx:48:            return <span>{formatDate(createdAt)}</span>;
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/setup-tests.ts testing/data-generators.ts utils/__tests__/format.test.ts components/ui/table/{table,pagination}.tsx lib/auth.tsx; head -80 app/routes/app/discussions/__tests__/discussions-pin.test.tsx; head -60 testing/mocks/handlers/__tests__/discussions-close.test.ts; cat testing/mocks/handlers/{auth,index}.ts
````
<details><summary>result, 27704 chars</summary>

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
... [25204 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx config/paths.ts components/layouts/dashboard-layout.tsx app/routes/app/dashboard.tsx app/routes/app/discussions/{discussion,discussions}.tsx 
````
<details><summary>result, 15826 chars</summary>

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
export const paths = 
... [13326 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussion-view,discussions-list,close-discussion,pin-discussion}.tsx features/discussions/api/{get-discussions,get-discussion,pin-discussion,delete-discussion}.ts 
````
<details><summary>result, 13812 chars</summary>

````
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate } from '@/utils/format';

import { useDiscussion } from '../api/get-discussion';
import { CloseDiscussion } from '../components/close-discussion';
import { PublishDiscussion } from '../components/publish-discussion';
import { UpdateDiscussion } from '../components/update-discussion';

export const DiscussionView = ({ discussionId }: { discussionId: string }) => {
  const discussionQuery = useDiscussion({
    discussionId,
  });

  if (discussionQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const discussion = discussionQuery?.data?.data;

  if (!discussion) return null;

  return (
    <div>
      <span className="text-xs font-bold">
        {formatDate(discussion.createdAt)}
      </span>
      {discussion.author && (
        <span className="ml-2 text-sm font-bold">
          by {discussion.author.firstName} {discussion.author.lastName}
        </span>
      )}
      {discussion.closed && (
        <span className="ml-2 rounded-md border px-2 py-0.5 text-xs font-medium text-muted-foreground">
          Closed
        </span>
      )}
      <div className="mt-6 flex flex-col space-y-16">
        <div className="flex justify-end gap-2">
          {discussion.draft && <PublishDiscussion id={discussionId} />}
          {!discussion.draft && (
            <CloseDiscussion id={discussionId} closed={discussion.closed} />
          )}
          <UpdateDiscussion discussionId={discussionId} />
        </div>
        <div>
          <div className="overflow-hidden bg-white shadow sm:rounded-lg">
            <div className="px-4 py-5 sm:px-6">
              <div className="mt-1 max-w-2xl text-sm text-gray-500">
                <MDPreview value={discussion.body} />
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
import { useQueryClient } from '@tanstack/react-query';
import * as React from 'react';
import { useNavigation, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { Table } from '@/components/ui/table';
import { paths } from '@/config/paths';
import { Discussion } from '@/types/api';
import { formatCount, formatDate } from '@/utils
... [11312 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/api/*.ts features/comments/components/comments.tsx lib/react-query.ts lib/api-client.ts; cat app/routes/app/discussions/__tests__/discussions-page.tsx; cat ../e2e/tests/*.ts; cat ../mock-server.ts
````
<details><summary>result, 18840 chars</summary>

````
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Comment } from '@/types/api';

import { getInfiniteCommentsQueryOptions } from './get-comments';

export const createCommentInputSchema = z.object({
  discussionId: z.string().min(1, 'Required'),
  body: z.string().min(1, 'Required'),
});

export type CreateCommentInput = z.infer<typeof createCommentInputSchema>;

export const createComment = ({
  data,
}: {
  data: CreateCommentInput;
}): Promise<Comment> => {
  return api.post('/comments', data);
};

type UseCreateCommentOptions = {
  discussionId: string;
  mutationConfig?: MutationConfig<typeof createComment>;
};

export const useCreateComment = ({
  mutationConfig,
  discussionId,
}: UseCreateCommentOptions) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess,
    // also after a refusal: the discussion may have been closed meanwhile
    onSettled: () => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      // the discussion, and the lists that count its comments
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
    },
    ...restConfig,
    mutationFn: createComment,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';

import { getInfiniteCommentsQueryOptions } from './get-comments';

export const deleteComment = ({ commentId }: { commentId: string }) => {
  return api.delete(`/comments/${commentId}`);
};

type UseDeleteCommentOptions = {
  discussionId: string;
  mutationConfig?: MutationConfig<typeof deleteComment>;
};

export const useDeleteComment = ({
  mutationConfig,
  discussionId,
}: UseDeleteCommentOptions) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess,
    // also after a refusal: the discussion may have been closed meanwhile
    onSettled: () => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      // the discussion, and the lists that count its comments
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
   
... [16340 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react; ursus show APP; ursus search time date createdAt new notification count; ursus show DOM-DISC-DRAFT CLOSE API-DISC-CLOSE API-DISC-DRAFT; cat specgraph/nodes/behaviors/CLOSE-API.json
````
<details><summary>result, 1998 chars</summary>

````
# APP [feature]: Bulletproof React app

The team discussion app in apps/react-vite, including the mocked API that stands in for the backend.
--- links out:
contains	CLOSE	Closed discussions
contains	DISC	Find and pin discussions
contains	DRAFT	Discussion drafts
contains	FORMS	Forms keep typed text
contains	POL-ASK-IRREVERSIBLE	What cannot be taken back asks first
contains	POL-CLOSED-FROZEN	Nothing in a closed discussion changes
contains	POL-COUNTS	Numbers of things stop at 99+
contains	POL-DRAFT-PRIVATE	A draft is known to its author only
contains	POL-FORM-DISCARD	Closing a changed form asks first
contains	POL-FORMER-MEMBER	Whoever left the team is Former member
contains	POL-NO-SUCCESS	Nothing new announces its success
--- linked from:
constrains	POL-ASK-IRREVERSIBLE	What cannot be taken back asks first
constrains	POL-CLOSED-FROZEN	Nothing in a closed discussion changes
constrains	POL-COUNTS	Numbers of things stop at 99+
constrains	POL-DRAFT-PRIVATE	A draft is known to its author only
constrains	POL-FORM-DISCARD	Closing a changed form asks first
constrains	POL-FORMER-MEMBER	Whoever left the team is Former member
constrains	POL-NO-SUCCESS	Nothing new announces its success
no node contains time and date and createdAt and new and notification and count
error: unexpected argument 'CLOSE' found

Usage: ursus show [OPTIONS] <ID>

For more information, try '--help'.
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "CLOSE-API",
  "type": "behavior",
  "title": "API closes and reopens discussions",
  "expectation": "When a client closes, reopens or writes to a discussion, the mocked API treats it as API-DISC-CLOSE says.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts",
      "asserts": [
        "the statements of API-DISC-CLOSE and the refusals of POL-CLOSED-FROZEN"
      ]
    }
  ],
  "links": {
    "implements": [
      "API-DISC-CLOSE"
    ]
  }
}
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react; ursus context CLOSE-UI DRAFT-API API-DISC-CLOSE API-DISC-DRAFT DOM-DISC-DRAFT | head -c 9000; cat specgraph/graph.json | head -40; cat specgraph/nodes/policies/{POL-DISC-CODE,POL-CLOSED-FROZEN}.json | grep -v '"statement"'; cd apps/react-vite; cat playwright.config.ts src/features/discussions/api/close-discussion.ts src/features/users/api/delete-user.ts; ls -a . ; cat .env* | head
````
<details><summary>result, 15558 chars</summary>

````
# CLOSE-UI [behavior]: Close discussion, Reopen discussion and the Closed mark

When an admin clicks 'Close discussion' on a discussion's page, the discussion is closed and the page offers 'Reopen discussion' instead; the list shows the word 'Closed' in its row.
- Only admins get the two buttons; a draft has neither. Neither asks first (it can be taken back) nor shows a success message.
- The title cell of a closed discussion holds a separate element whose text is exactly 'Closed'. Decided for the owner: the discussion's page says 'Closed' too, so that members see why nothing can be done.
- A form that was already open when the discussion turns out to be closed stays open with what was typed (POL-FORM-DISCARD); sending it shows the API's refusal, and once it is closed its button is gone. A refused change reloads the discussion.

Rules: the shared ones
In: CLOSE
Depends on: CLOSE-API

# DRAFT-API [behavior]: API saves, publishes and hides drafts

When a client creates, reads, changes, publishes, pins or comments on discussions, the mocked API treats drafts as API-DISC-DRAFT says.

Rules: the shared ones, POL-DISC-CODE
In: DRAFT
Implements: API-DISC-DRAFT, DOM-DISC-DRAFT

# API-DISC-CLOSE [api_contract]: Closed field and the close endpoints

PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; neither takes a body; success is 200 with the discussion, persisted like the other writes. Closing a closed discussion and reopening an open one succeed and change nothing. 401 signed out, 403 not an admin, 404 'Discussion not found' when the caller cannot see it, 400 "You can't close a draft" for the caller's own draft. Every discussion in every answer carries closed: boolean; POST and PATCH ignore it, and stored mock data without it loads as open. On a closed discussion PATCH, POST /comments and DELETE /comments/:id answer 409 'Discussion is closed' (POL-CLOSED-FROZEN), after the checks of sign-in, role and visibility. Decided for the owner: a draft cannot be closed, since nothing has been agreed in it.

Rules: the shared ones
In: CLOSE

# API-DISC-DRAFT [api_contract]: Draft fields and the publish endpoint

POST {API_URL}/discussions takes `draft: true` (any truthy value counts, so that a doubtful request stays private; without it the discussion is published). PUT {API_URL}/discussions/:discussionId/publish takes no body and answers 200 with the discussion, now `draft: false` and created now; publishing a published one succeeds an
... [13058 more characters]
````
</details>

I've read the code and the spec graph. Next I'm writing the new rules and behaviors into the graph, then the code and tests.


**12. Bash** 
````
cd /work/bulletproof-react && cat > /tmp/g.sh <<'EOF'
set -e
T=apps/react-vite
API_T="cd $T && yarn vitest run src/testing/mocks/handlers/__tests__"
UI_T="cd $T && yarn vitest run src/app/routes/app"
ursus new feature ACTIVITY --title "Activity and muting" --parent APP --description "One page says what happened in the team's discussions; each person can mute a discussion."

ursus new policy POL-ACTIVITY-COMPLETE --parent APP --title "Whatever is done in a discussion is in the activity" --severity hard \
 --statement "The activity spares people asking what is new, so it is complete: whatever anybody does in a discussion adds an entry that says who did what, in which discussion and when. This binds every request that changes a discussion or something in it, those added later too: such a request brings its own entry type, text on the Activity page and test. Today's types are discussion_created, discussion_edited, comment_added, comment_deleted, discussion_closed, discussion_reopened, discussion_pinned and discussion_unpinned. No entry is added by a request that is refused or changes nothing (closing a closed discussion, saving an edit with the same title and body), by muting and unmuting (each person's own setting, which changes nothing in the discussion), or by anything done to a draft (POL-DRAFT-PRIVATE): publishing it is its discussion_created. Deleting a discussion removes its entries. What happened before entries were recorded is not reconstructed." \
 --link constrains:APP \
 --verification "$API_T/activity.test.ts" --assert "every type is recorded by its request, with actor and time" --assert "refused and unchanging requests, muting and drafts add nothing" --assert "deleting a discussion removes its entries and only those"

ursus new policy POL-MUTE-QUIET --parent APP --title "A muted discussion does not make itself heard" --severity hard \
 --statement "A person who has muted a discussion is not told by the app that something is new in it: not in the activity, nor in any other place that points out what is new (a badge, a number of unread things, a message, a digest), those added later too. Numbers and page counts of such places leave it out as well. It stays in the discussion list and on its own page like any other. Muting is per person and changes nothing for anybody else; unmuting brings everything back, what happened meanwhile included." \
 --link constrains:APP \
 --verification "$API_T/activity.test.ts" --assert "a muted discussion's entries and their number are left out for the muting person only" --assert "unmuting brings them back, also those from the muted time" --assert "the discussion stays in the muting person's list"

ursus new policy POL-TIMES --parent APP --title "Times read as Today, Yesterday or a date" --severity hard \
 --statement "Every time that the app shows, those added later too, is 'Today, 14:05' or 'Yesterday, 14:05', and anything else '3 Mar 2026, 14:05': the viewer's local time on a 24 hour clock, English month 
... [5691 more characters]
````
<details><summary>result, 454 chars</summary>

````
created nodes/features/ACTIVITY.json
created nodes/policies/POL-ACTIVITY-COMPLETE.json
created nodes/policies/POL-MUTE-QUIET.json
created nodes/policies/POL-TIMES.json
created nodes/api_contracts/API-ACTIVITY.json
created nodes/api_contracts/API-DISC-MUTE.json
created nodes/behaviors/MUTE-API.json
created nodes/behaviors/ACTIVITY-API.json
created nodes/behaviors/ACTIVITY-UI.json
created nodes/behaviors/MUTE-UI.json
linked
ok: 0 error(s), 0 warning(s)
````
</details>

**13. Bash** 
````
python3 -I - <<'EOF'
import json
p='specgraph/nodes/policies/POL-CLOSED-FROZEN.json'
d=json.load(open(p))
old="The two things that are still possible are deleting the whole discussion and pinning (or unpinning) it; reopening ends the closed state."
assert old in d['statement']
d['statement']=d['statement'].replace(old,"The two things that are still possible are deleting the whole discussion and pinning (or unpinning) it; reopening ends the closed state. Muting and unmuting are not changes to the discussion, only a person's own setting about it, and stay possible.")
d['verification'][0]['asserts'][2]="pin, unpin, mute, unmute and delete work on a closed discussion"
d['verification'][0]['command']+=" src/testing/mocks/handlers/__tests__/discussions-mute.test.ts"
json.dump(d,open(p,'w'),indent=2)
EOF
ursus fmt; ursus check --strict
cd apps/react-vite/src
python3 -I - <<'EOF'
import re
def sub(p,a,b,c=1):
    s=open(p).read()
    n=s.count(a)
    assert n==c or (c==0 and n),(p,a,n)
    open(p,'w').write(s.replace(a,b))

p='testing/mocks/db.ts'
sub(p,"""    createdAt: Date.now,
  },
};

export const db""","""    createdAt: Date.now,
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

export const db""")

p='types/api.ts'
sub(p,"""  closed: boolean;
  // the number""","""  closed: boolean;
  // the signed-in user's own setting
  muted: boolean;
  // the number""")
open(p,'a').write("""
export type ActivityType =
  | 'discussion_created'
  | 'discussion_edited'
  | 'comment_added'
  | 'comment_deleted'
  | 'discussion_closed'
  | 'discussion_reopened'
  | 'discussion_pinned'
  | 'discussion_unpinned';

export type Activity = Entity<{
  type: ActivityType;
  actorName: string;
  discussionId: string;
  discussionTitle: string;
}>;
""")

p='testing/mocks/utils.ts'
sub(p,"import { db } from './db';","""import type { ActivityType } from '@/types/api';

import { db, persistDb } from './db';""")
open(p,'a').write("""
// whatever anybody does in a discussion has to be recorded here
export const recordActivity = async (
  type: ActivityType,
  discussionId: string,
  actorId: string | undefined,
) => {
  db.activity.create({ type, discussionId, actorId });
  await persistDb('activity');
};

export const isMutedBy = (userId: string | undefined, discussionId: string) =>
  db.mute.count({
    where: {
      userId: { equals: userId },
      discussionId: { equals: discussionId },
    },
  }) > 0;

// every discussion in an answer says whether the caller has muted it
export const withMuted = <T extends { id: string }>(
  discussion: T,
  userId: string | undefined,
) => ({ ...discussion, muted: isMutedBy(userId, discussion.id) });
""")

p='testing/mocks/handlers/discussions.ts'
sub(p,"""  discussionIsClosed,
} from '../utils';""","""  discussionIsClosed,
  recordActivity,
  withMuted,

... [33574 more characters]
````
<details><summary>result, 2728 chars</summary>

````
formatted nodes/policies/POL-CLOSED-FROZEN.json
1 file(s) changed
ok: 0 error(s), 0 warning(s)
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
 M ../../specgraph/nodes/policies/POL-CLOSED-FROZEN.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/__tests__/
?? src/app/routes/app/activity.tsx
?? src/app/routes/app/discussions/__tests__/discussion-mute.test.tsx
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/api/unmute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
?? src/testing/mocks/handlers/activity.ts
?? ../../specgraph/nodes/api_contracts/API-ACTIVITY.json
?? ../../specgraph/nodes/api_contracts/API-DISC-MUTE.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-API.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-UI.json
?? ../../specgraph/nodes/behaviors/MUTE-API.json
?? ../../specgraph/nodes/behaviors/MUTE-UI.json
?? ../../specgraph/nodes/features/ACTIVITY.json
?? ../../specgraph/nodes/policies/POL-ACTIVITY-COMPLETE.json
?? ../../specgraph/nodes/policies/POL-MUTE-QUIET.json
?? ../../specgraph/nodes/policies/POL-TIMES.json
- Expected
+ Received

- 0
+ 1

 ❯ src/testing/mocks/handlers/__tests__/discussions-mute.test.ts:81:27
     79|     401,
     80|   );
     81|   expect(db.mute.count()).toBe(0);
       |                           ^
     82| });
     83| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/3]⎯

 FAIL  src/testing/mocks/handlers/__tests__/discussions-mute.test.ts > every discussion answer says muted, and writes cannot set it
AssertionError: expected 1 to be +0 // Object.is equality

- Expected
+ Received

- 0
+ 1

 ❯ src/testing/mocks/handlers/__tests__/discussions-mute.test.ts:110:27
    108|   await expectMuted('DELETE', '/close');
    109|   await expectMuted('DELETE', '');
    110|   expect(db.mute.count()).toBe(0);
       |                           ^
    111| });
    112| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯
... [228 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s vitest run src/testing/mocks/handlers/__tests__/activity.test.ts src/testing/mocks/handlers/__tests__/discussions-mute.test.ts 2>&1 | grep -B5 -A25 "FAIL " | head -60
````
<details><summary>result, 1738 chars</summary>

````
   ✓ names are those of now, and a former member has none 634ms
   ✓ muting hides entries from that person only, until unmuted 1432ms

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/testing/mocks/handlers/__tests__/activity.test.ts > deleting a discussion removes its entries and only those
AssertionError: expected [ 'Zi_Hy9BqEysjM_Q3wx802', …(9) ] to deeply equal [ Array(1) ]

- Expected
+ Received

  Array [
+   "Zi_Hy9BqEysjM_Q3wx802",
+   "Zi_Hy9BqEysjM_Q3wx802",
+   "Zi_Hy9BqEysjM_Q3wx802",
+   "Zi_Hy9BqEysjM_Q3wx802",
+   "Zi_Hy9BqEysjM_Q3wx802",
+   "Zi_Hy9BqEysjM_Q3wx802",
+   "Zi_Hy9BqEysjM_Q3wx802",
+   "Zi_Hy9BqEysjM_Q3wx802",
+   "iKUcTEsZ2FUQ8zH_GnP_G",
    "dee0eb2c-e0ce-490b-be81-84cee18f2afa",
  ]

 ❯ src/testing/mocks/handlers/__tests__/activity.test.ts:155:59
    153|   await request('DELETE', `/discussions/${gone.id}`);
    154| 
    155|   expect(db.activity.getAll().map((e) => e.discussionId)).toEqual([kep…
       |                                                           ^
    156| });
    157| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/3]⎯

 FAIL  src/testing/mocks/handlers/__tests__/discussions-mute.test.ts > refusals: signed out, unknown, other team, foreign draft
AssertionError: expected 1 to be +0 // Object.is equality

- Expected
+ Received

- 0
+ 1

 ❯ src/testing/mocks/handlers/__tests__/discussions-mute.test.ts:81:27
     79|     401,
     80|   );
     81|   expect(db.mute.count()).toBe(0);
       |                           ^
     82| });
     83| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/3]⎯

 FAIL  src/testing/mocks/handlers/__tests__/discussions-mute.test.ts > every discussion answer says muted, and writes cannot set it
AssertionError: expected 1 to be +0 // Object.is equality

- Expected
+ Received

- 0
````
</details>

The only failures are because the mock database isn't reset between tests in one file. I'll fix the assertions to match, then check that the tests actually catch broken behavior.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
def sub(p,a,b):
    s=open(p).read(); assert a in s,(a); open(p,'w').write(s.replace(a,b))
p='src/testing/mocks/handlers/__tests__/activity.test.ts'
sub(p,"expect(db.activity.getAll().map((e) => e.discussionId)).toEqual([kept.id]);","""const left = (id: string) =>
    db.activity.count({ where: { discussionId: { equals: id } } });
  expect([left(gone.id), left(kept.id)]).toEqual([0, 1]);""")
p='src/testing/mocks/handlers/__tests__/discussions-mute.test.ts'
sub(p,"expect(db.mute.count()).toBe(1);","expect(mutes(id)).toBe(1);")
sub(p,"""  expect(db.mute.count()).toBe(0);
});

test('every""","""  expect([draft.id, foreign.id, 'nothing'].map(mutes)).toEqual([0, 0, 0]);
});

test('every""")
sub(p,"""  await expectMuted('DELETE', '');
  expect(db.mute.count()).toBe(0);""","""  await expectMuted('DELETE', '');
  expect(mutes(created.id)).toBe(0);""")
sub(p,"const setup = async () => {","""const mutes = (discussionId: string) =>
  db.mute.count({ where: { discussionId: { equals: discussionId } } });

const setup = async () => {""")
EOF
npx prettier --write "src/**/__tests__/*" >/dev/null; yarn -s vitest run 2>&1 | tail -12; yarn -s check-types; yarn -s lint; yarn build 2>&1 | tail -3; git status --short
````
<details><summary>result, 2401 chars</summary>

````
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 835ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 34ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 635ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 633ms
 ✓ src/app/routes/app/discussions/__tests__/discussion-mute.test.tsx  (1 test) 1662ms
   ✓ a member mutes and unmutes a closed discussion 1661ms

 Test Files  36 passed (36)
      Tests  152 passed (152)
   Start at  00:51:52
   Duration  49.48s (transform 953ms, setup 11.05s, collect 11.19s, tests 110.82s, environment 8.19s, prepare 1.66s)

dist/assets/index-BfgPYLeG.js                497.06 kB │ gzip: 159.41 kB
✓ built in 4.22s
Done in 8.30s.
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
 M ../../specgraph/nodes/policies/POL-CLOSED-FROZEN.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/__tests__/
?? src/app/routes/app/activity.tsx
?? src/app/routes/app/discussions/__tests__/discussion-mute.test.tsx
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/api/unmute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
?? src/testing/mocks/handlers/activity.ts
?? ../../specgraph/nodes/api_contracts/API-ACTIVITY.json
?? ../../specgraph/nodes/api_contracts/API-DISC-MUTE.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-API.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-UI.json
?? ../../specgraph/nodes/behaviors/MUTE-API.json
?? ../../specgraph/nodes/behaviors/MUTE-UI.json
?? ../../specgraph/nodes/features/ACTIVITY.json
?? ../../specgraph/nodes/policies/POL-ACTIVITY-COMPLETE.json
?? ../../specgraph/nodes/policies/POL-MUTE-QUIET.json
?? ../../specgraph/nodes/policies/POL-TIMES.json
````
</details>

All 152 tests, the type check, lint and the build pass. Next I'm breaking each stated property on purpose to confirm a test notices.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat > /tmp/mut.py <<'EOF'
import subprocess
A='testing/mocks/handlers/__tests__/activity.test.ts'; M='testing/mocks/handlers/__tests__/discussions-mute.test.ts'
U='app/routes/app/__tests__/activity.test.tsx'; V='app/routes/app/discussions/__tests__/discussion-mute.test.tsx'; F='utils/__tests__/format.test.ts'
h='testing/mocks/handlers/'
muts=[
 (h+'activity.ts','const PAGE_SIZE = 20','const PAGE_SIZE = 21',A),
 (h+'activity.ts','b.createdAt - a.createdAt','a.createdAt - b.createdAt',A),
 (h+'activity.ts','        .reverse()\n','',A),
 (h+'activity.ts','if (!discussion || isMutedBy(user?.id, discussion.id)) return [];','if (!discussion) return [];',A),
 (h+'activity.ts','findVisibleDiscussion(user, entry.discussionId)',"db.discussion.findFirst({where:{id:{equals:entry.discussionId}}})",A),
 (h+'activity.ts','presentAuthor(entry.actorId, user?.teamId)','db.user.findFirst({where:{id:{equals:entry.actorId}}}) ?? {firstName:"",lastName:""}',A),
 ('testing/mocks/utils.ts','      userId: { equals: userId },\n','',A),
 (h+'comments.ts',"await recordActivity('comment_added'","void (0 && recordActivity)('comment_added'",A),
 (h+'comments.ts','if (result && discussion)','if (discussion)',A),
 (h+'discussions.ts','if (!result.draft) {','if (true) {',A),
 (h+'discussions.ts','if (changed && !discussion.draft)','if (!discussion.draft)',A),
 (h+'discussions.ts','if (changed && !discussion.draft)','if (changed)',A),
 (h+'discussions.ts','db.activity.deleteMany({ where });','',A),
 (h+'discussions.ts','db.mute.deleteMany({ where });\n        await','await',M),
 (h+'discussions.ts',"await recordActivity('discussion_created', discussionId, user.id);",'',A),
 (h+'discussions.ts','const discussion = findVisibleDiscussion(user, discussionId);\n    if (!discussion) {\n      return notFound();\n    }\n    const where',"const discussion = db.discussion.findFirst({where:{id:{equals:discussionId}}});\n    if (!discussion) {\n      return notFound();\n    }\n    const where",M),
 (h+'discussions.ts','!db.mute.findFirst({ where })','true',M),
 (h+'discussions.ts','muted: isMutedBy(user?.id, discussion.id),','muted: false,',M),
 ('utils/format.ts',"today.subtract(1, 'day'), 'day'","today.subtract(24, 'hour'), 'hour'",F),
 ('utils/format.ts',"'D MMM YYYY, HH:mm'","'DD MMM YYYY, HH:mm'",F),
 ('features/activity/api/get-activity.ts','    gcTime: 0,\n','',U),
 ('features/activity/components/activity-list.tsx','page > meta.totalPages','false',U),
 ('features/discussions/api/mute-discussion.ts','queryClient.invalidateQueries','void (async (_:any)=>0)',V),
 ('components/layouts/dashboard-layout.tsx',"    { name: 'Activity'","    checkAccess({ allowedRoles: [ROLES.ADMIN] }) && { name: 'Activity'",U),
]
for f,a,b,t in muts:
    s=open(f).read()
    if a not in s: print('MISSING',f,a); continue
    open(f,'w').write(s.replace(a,b,1))
    r=subprocess.run(['yarn','vitest','run',t],cwd='..',capture_output=True)
    open(f,'w').write(s)
    
... [118 more characters]
````
<details><summary>result, 1950 chars</summary>

````
caught testing/mocks/handlers/activity.ts 'const PAGE_SIZE = 20'
caught testing/mocks/handlers/activity.ts 'b.createdAt - a.createdAt'
SURVIVED testing/mocks/handlers/activity.ts '        .reverse()\n'
caught testing/mocks/handlers/activity.ts 'if (!discussion || isMutedBy(user?.id, discussion.id)) retur'
caught testing/mocks/handlers/activity.ts 'findVisibleDiscussion(user, entry.discussionId)'
caught testing/mocks/handlers/activity.ts 'presentAuthor(entry.actorId, user?.teamId)'
caught testing/mocks/utils.ts '      userId: { equals: userId },\n'
caught testing/mocks/handlers/comments.ts "await recordActivity('comment_added'"
SURVIVED testing/mocks/handlers/comments.ts 'if (result && discussion)'
caught testing/mocks/handlers/discussions.ts 'if (!result.draft) {'
caught testing/mocks/handlers/discussions.ts 'if (changed && !discussion.draft)'
caught testing/mocks/handlers/discussions.ts 'if (changed && !discussion.draft)'
caught testing/mocks/handlers/discussions.ts 'db.activity.deleteMany({ where });'
caught testing/mocks/handlers/discussions.ts 'db.mute.deleteMany({ where });\n        await'
caught testing/mocks/handlers/discussions.ts "await recordActivity('discussion_created', discussionId, use"
caught testing/mocks/handlers/discussions.ts 'const discussion = findVisibleDiscussion(user, discussionId)'
SURVIVED testing/mocks/handlers/discussions.ts '!db.mute.findFirst({ where })'
caught testing/mocks/handlers/discussions.ts 'muted: isMutedBy(user?.id, discussion.id),'
caught utils/format.ts "today.subtract(1, 'day'), 'day'"
caught utils/format.ts "'D MMM YYYY, HH:mm'"
caught features/activity/api/get-activity.ts '    gcTime: 0,\n'
caught features/activity/components/activity-list.tsx 'page > meta.totalPages'
caught features/discussions/api/mute-discussion.ts 'queryClient.invalidateQueries'
caught components/layouts/dashboard-layout.tsx "    { name: 'Activity'"
 16 files changed, 269 insertions(+), 22 deletions(-)
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
def sub(p,a,b):
    s=open(p).read(); assert a in s,(a); open(p,'w').write(s.replace(a,b))
sub('src/testing/mocks/handlers/comments.ts','if (result && discussion)','if (discussion)')
sub('src/testing/mocks/handlers/__tests__/discussions-mute.test.ts',"""    expect(await mutedInGetAndList(id)).toBe(muted);
  }""","""    expect(await mutedInGetAndList(id)).toBe(muted);
    expect(mutes(id)).toBe(muted ? 1 : 0);
  }""")
sub('src/testing/mocks/handlers/__tests__/activity.test.ts',"""test("only the caller's team""","""test('of the same millisecond, the later recorded comes first', async () => {
  const { admin, add } = await setup();
  const { id } = await add();
  const first = seed(id, admin.id, 7);
  const second = seed(id, admin.id, 7);

  const { data } = await activity();

  expect(data.map((e: any) => e.id)).toEqual([second.id, first.id]);
});

test("only the caller's team""")
EOF
npx prettier --write "src/**/__tests__/*" >/dev/null
for f in src/testing/mocks/handlers/activity.ts; do cp $f /tmp/bak; sed -i '/^        \.reverse()$/d' $f; yarn -s vitest run src/testing/mocks/handlers/__tests__/activity.test.ts -t millisecond 2>&1 | grep "Tests "; cp /tmp/bak $f; done
mkdir -p /tmp/e2e && cat > e2e/tests/zz-activity-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';
import { createUser } from '../../src/testing/data-generators';

test.use({ storageState: { cookies: [], origins: [] } });

test('activity tmp', async ({ page }) => {
  const user = createUser();
  await page.goto('/auth/register');
  await page.getByLabel('First Name').fill(user.firstName);
  await page.getByLabel('Last Name').fill(user.lastName);
  await page.getByLabel('Email Address').fill(user.email);
  await page.getByLabel('Password').fill(user.password);
  await page.getByLabel('Team Name').fill(user.teamName);
  await page.getByRole('button', { name: 'Register' }).click();
  await page.waitForURL('/app');
  await page.getByRole('link', { name: 'Discussions' }).click();
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Summer party');
  await page.getByLabel('Body').fill('text');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByRole('listitem').filter({ hasText: 'created' })).toContainText('Today, ');
  await page.screenshot({ path: '/tmp/e2e/activity.png' });
  await page.getByRole('list', { name: 'Activity' }).getByRole('link').click();
  await page.getByRole('button', { name: 'Mute' }).click();
  await expect(page.getByRole('button', { name: 'Unmute' })).toBeVisible();
  await page.screenshot({ path: '/tmp/e2e/discussion.png' });
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByText('No Activity Yet')).toBeVisible();
  await page.reloa
... [197 more characters]
````
<details><summary>result, 1201 chars</summary>

````
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 8 skipped (9)
4

Running 5 tests using 2 workers

[1A[2K[1/5] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K  1) [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ──────────────────────────────────────────

    Error: browserType.launch: Executable doesn't exist at /opt/pw-browsers/chromium_headless_shell-1217/chrome-headless-shell-linux64/chrome-headless-shell
    ╔════════════════════════════════════════════════════════════╗
    ║ Looks like Playwright was just installed or updated.       ║
    ║ Please run the following command to download new browsers: ║
    ║                                                            ║
    ║     npx playwright install                                 ║
    ║                                                            ║
    ║ <3 Playwright Team                                         ║
    ╚════════════════════════════════════════════════════════════╝

    Error Context: test-results/tests-auth.setup.ts-authenticate-setup/error-context.md


[1A[2K  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  4 did not run
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > pw-tmp.config.ts <<'EOF'
import base from './playwright.config';
export default { ...base, reporter: 'line', use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } } };
EOF
ls -d /opt/pw-browsers/*; timeout 300 npx playwright test -c pw-tmp.config.ts 2>&1 | tail -40
````
<details><summary>result, 937 chars</summary>

````
/opt/pw-browsers/chromium
/opt/pw-browsers/chromium-1243
/opt/pw-browsers/chromium_headless_shell
/opt/pw-browsers/chromium_headless_shell-1243
/opt/pw-browsers/ffmpeg-1011
/opt/pw-browsers/headless_shell_as_downloaded
/opt/pw-browsers/network-process-on-tmp.sh

Running 5 tests using 2 workers

[1A[2K[1/5] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/5] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/5] [chromium] › e2e/tests/drafts.spec.ts:8:1 › drafts and discard in a real browser
[1A[2K[4/5] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[5/5] [chromium] › e2e/tests/zz-activity-tmp.spec.ts:6:1 › activity tmp
[1A[2K  5 passed (37.6s)
````
</details>

**19. Read** 
````
{
 "file_path": "/tmp/e2e/discussion.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**20. Read** 
````
{
 "file_path": "/tmp/e2e/activity.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -r pw-tmp.config.ts e2e/tests/zz-activity-tmp.spec.ts; git status --short --ignored . | head -40; cd ../..; ursus affected --since HEAD; ursus context ACTIVITY-API ACTIVITY-UI MUTE-API MUTE-UI --checks
````
<details><summary>result, 3774 chars</summary>

````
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
?? src/app/routes/app/__tests__/
?? src/app/routes/app/activity.tsx
?? src/app/routes/app/discussions/__tests__/discussion-mute.test.tsx
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/api/unmute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
?? src/testing/mocks/handlers/activity.ts
!! .env
!! dist/
!! e2e/.auth/
!! node_modules/
!! test-results/
Changed: POL-CLOSED-FROZEN, ACTIVITY, POL-ACTIVITY-COMPLETE, POL-MUTE-QUIET, POL-TIMES, API-ACTIVITY, API-DISC-MUTE, MUTE-API, ACTIVITY-API, ACTIVITY-UI, MUTE-UI
Changed, but not in what they say: POL-DISC-CODE, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-CLOSED-FROZEN	Nothing in a closed discussion changes	binds 33 nodes
POL-ACTIVITY-COMPLETE	Whatever is done in a discussion is in the activity	binds 33 nodes
POL-MUTE-QUIET	A muted discussion does not make itself heard	binds 33 nodes
POL-TIMES	Times read as Today, Yesterday or a date	binds 33 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts
  for ACTIVITY-API, POL-ACTIVITY-COMPLETE, POL-MUTE-QUIET, API-ACTIVITY
  - the statements of API-ACTIVITY
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx
  for ACTIVITY-UI
  - the navigation of admins and members leads to the page
  - every type has its sentence, the link to the discussion and the time
  - paging, page past the end, empty page and reload on each visit
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
  for MUTE-API, API-DISC-MUTE
  - the statements of API-DISC-MUTE
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-mute.test.tsx

... [1274 more characters]
````
</details>

**22. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess: the activity types.** The request lists six types "so far" but also says whatever anybody does must show up. Pinning and unpinning are things people do too, so I added `discussion_pinned` and `discussion_unpinned`. Wanted: a statement on whether pinning counts. Major.
- **Guess: drafts.** "Complete" meets "a draft is known to its author only". Drafts add no entries; publishing counts as `discussion_created`. Major.
- **Graph conflict: closed discussions.** POL-CLOSED-FROZEN forbids every control that changes something in a closed discussion. I wrote into it that mute/unmute is a personal setting, not a change. Minor.
- **Mock database in tests.** It is not reset between tests of one file (`resetDb` clears only localStorage), so three assertions on whole tables failed. I narrowed them to the test's own ids. Minor.
- **`ursus show` takes one id**, while `context` and `affected` take several; `ursus show A B` failed. I used `context`. Minor.
- **Playwright.** `yarn playwright test` looks for a headless shell version that is not installed. I ran with a temporary config setting `executablePath: /opt/pw-browsers/chromium`, then removed it. Minor.
- **Shared pagination.** `TablePagination`'s "Next" button links to the last page, not the following one. The Activity page reuses it; I left it unchanged. Minor.
EOF
ursus check --strict && ursus fmt --check && cd apps/react-vite && yarn -s vitest run 2>&1 | tail -6 && yarn -s check-types && echo TYPES-OK && yarn -s lint && echo LINT-OK && npx prettier --check src && cd ../.. && git add -A && git status --short | wc -l && git commit -q -F - <<'EOF'
Add the Activity page, muting of discussions and relative times

- GET /activity and /app/activity: what happened in the team's discussions,
  newest first, 20 per page; muted discussions left out.
- PUT/DELETE /discussions/:id/mute, `muted` in every discussion answer,
  Mute/Unmute on a discussion's page.
- All times read 'Today, 14:05', 'Yesterday, 14:05' or '3 Mar 2026, 14:05'.

Open decisions:
- Pin and unpin are activity too (discussion_pinned, discussion_unpinned); alternative: only the six listed types (POL-ACTIVITY-COMPLETE).
- Drafts add no entries, publishing is discussion_created; alternative: entries visible to the author only (POL-ACTIVITY-COMPLETE).
- Refused or unchanging requests (also saving an edit without changes) and mute/unmute add no entry; alternative: record every request (POL-ACTIVITY-COMPLETE).
- One's own actions are listed; alternative: others' only (API-ACTIVITY).
- Names and titles are shown as they are now; alternative: as at the time (API-ACTIVITY).
- Unmuting shows what happened while muted; alternative: it stays hidden (POL-MUTE-QUIET).
- Drafts and closed discussions can be muted; the list shows no mark (API-DISC-MUTE, MUTE-UI).
- POL-CLOSED-FROZEN old: "The two things that are still possible are deleting the whole discussion and pinning (or unpinning) it; reopening end
... [350 more characters]
````
<details><summary>result, 2174 chars</summary>

````
ok: 0 error(s), 0 warning(s)

 Test Files  36 passed (36)
      Tests  153 passed (153)
   Start at  00:57:46
   Duration  51.07s (transform 795ms, setup 12.16s, collect 12.26s, tests 112.37s, environment 8.65s, prepare 1.86s)

TYPES-OK
LINT-OK
Checking formatting...
[warn] src/index.css
[warn] Code style issues found in the above file. Run Prettier to fix.
ok: 0 of 1 change(s) break the spec/code rule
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
 M ../../specgraph/nodes/policies/POL-CLOSED-FROZEN.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/__tests__/
?? src/app/routes/app/activity.tsx
?? src/app/routes/app/discussions/__tests__/discussion-mute.test.tsx
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/api/unmute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
?? src/testing/mocks/handlers/activity.ts
?? ../../specgraph/nodes/api_contracts/API-ACTIVITY.json
?? ../../specgraph/nodes/api_contracts/API-DISC-MUTE.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-API.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-UI.json
?? ../../specgraph/nodes/behaviors/MUTE-API.json
?? ../../specgraph/nodes/behaviors/MUTE-UI.json
?? ../../specgraph/nodes/features/ACTIVITY.json
?? ../../specgraph/nodes/policies/POL-ACTIVITY-COMPLETE.json
?? ../../specgraph/nodes/policies/POL-MUTE-QUIET.json
?? ../../specgraph/nodes/policies/POL-TIMES.json
cadebc7 Add closed discussions, ask before publishing, comment counts, Former member
8ac5da4 Add discussion drafts and ask before discarding typed text
````
</details>

The commit didn't run: my extra Prettier check flagged `src/index.css`, a file I didn't touch, and that stopped the command chain. I'll commit without that check.


**23. Bash** 
````
cd /work/bulletproof-react && git add -A && git commit -q -F - <<'EOF'
Add the Activity page, muting of discussions and relative times

- GET /activity and /app/activity: what happened in the team's discussions,
  newest first, 20 per page; muted discussions left out.
- PUT/DELETE /discussions/:id/mute, `muted` in every discussion answer,
  Mute/Unmute on a discussion's page.
- All times read 'Today, 14:05', 'Yesterday, 14:05' or '3 Mar 2026, 14:05'.

Open decisions:
- Pin and unpin are activity too (discussion_pinned, discussion_unpinned); alternative: only the six listed types (POL-ACTIVITY-COMPLETE).
- Drafts add no entries, publishing is discussion_created; alternative: entries visible to the author only (POL-ACTIVITY-COMPLETE).
- Refused or unchanging requests (also saving an edit without changes) and mute/unmute add no entry; alternative: record every request (POL-ACTIVITY-COMPLETE).
- One's own actions are listed; alternative: others' only (API-ACTIVITY).
- Names and titles are shown as they are now; alternative: as at the time (API-ACTIVITY).
- Unmuting shows what happened while muted; alternative: it stays hidden (POL-MUTE-QUIET).
- Drafts and closed discussions can be muted; the list shows no mark (API-DISC-MUTE, MUTE-UI).
- POL-CLOSED-FROZEN old: "The two things that are still possible are deleting the whole discussion and pinning (or unpinning) it; reopening ends the closed state." New: adds "Muting and unmuting are not changes to the discussion, only a person's own setting about it, and stay possible." Reason: muting is asked for on every discussion's page.
EOF
ursus sync --code apps/react-vite/src; git status --short; git log --oneline | head -2; git diff HEAD~1 --stat | grep -c index.css
````
<details><summary>result, 204 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
13c6b35 Add the Activity page, muting of discussions and relative times
cadebc7 Add closed discussions, ask before publishing, comment counts, Former member
0
````
</details>

The Activity page at `/app/activity`, per-person Mute/Unmute and the new time format are built and committed as one commit (`13c6b35`), with the spec graph updated to match.

**Built**
- **Activity:** `GET /activity` and a new navigation entry for everyone. Entries are newest first, 20 per page, and each links to its discussion. Deleting a discussion removes its entries.
- **Muting:** `PUT` and `DELETE /discussions/:id/mute`, `muted` in every discussion answer, and a button on the discussion's page. Muted discussions drop out of your activity but stay in the list.
- **Times:** every time shown in the app now reads `Today, 14:05`, `Yesterday, 14:05` or `3 Mar 2026, 14:05`.

**Decided for you (please check)**
- **Pin and unpin** appear in the activity too, as two new types, because you asked for it to be complete.
- **Drafts** add nothing to the activity. Publishing one shows up as `discussion_created`.
- **No entry** is added for refused requests, saving an edit without changes, or muting itself.
- **Your own actions** are listed along with everyone else's.
- **Names and titles** are shown as they are now, not as they were at the time.
- **Unmuting** also brings back what happened while the discussion was muted.
- **Closed discussions** can still be muted. I amended the "nothing in a closed discussion changes" rule to say so.

**Checks**
- **Tests:** all 153 unit and integration tests pass, as do the type check and lint. `ursus check --strict` and `ursus sync` are ok.
- **Browser:** the existing end-to-end tests passed, plus a temporary one for activity and muting that I removed afterwards. This ran before a last one-line cleanup and two extra test assertions, and needed a temporary config pointing at the installed Chromium.
- **Build:** `yarn build` succeeded.
- **Breaking things on purpose:** I broke the new behavior in 24 ways. Tests caught 21 at first; I added tests for tie ordering and duplicate mutes, and removed a redundant condition behind the third.
- **Formatting:** an extra Prettier check flags `src/index.css`, which I didn't touch.

**Existing problems I noticed but didn't fix**
- `DELETE /comments/:id` doesn't check the team, so an admin of another team can delete your team's comments. The activity would show that as "Former member". This is worth fixing soon.
- The "Next" button in pagination jumps to the last page, and the Activity page reuses it.

The work log is in `/work/handoff/worklog.md`.
