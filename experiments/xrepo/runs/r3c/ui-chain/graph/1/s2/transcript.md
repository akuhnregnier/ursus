# 1 / s2


**1. Bash** 
````
cd /work/bulletproof-react; git status --short; git log --oneline|head -3; ls . .claude/skills specgraph apps/react-vite /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 13393 chars</summary>

````
24290b4 feat: discussion drafts and "Discard changes?" on form drawers
166bd5e Initial commit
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

/work/handoff:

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
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code
... [10893 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat specgraph/graph.json; ls specgraph/nodes
````
<details><summary>result, 15833 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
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
    API-DRAFT [api_contract]: Draft fields, publish endpoint and refusals
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: Mocked API handles drafts
    DRAFT-CACHE [behavior]: Signing in or out forgets the previous user's data
    DRAFT-PUBLISH [behavior]: Publish a draft from its page
    DRAFT-SAVE [behavior]: Save as draft, and Draft in the list
  FORMS [feature]: Forms keep typed text
    FORM-DISCARD [behavior]: Form drawers ask before losing input

# Rules that bind them

## POL-DISC-CODE [policy, hard]: Codebase conventions

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Bod
... [13333 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; git ls-files src | grep -v node_modules; cd src; cat testing/mocks/handlers/{discussions,comments,users,auth,teams}.ts testing/mocks/{db,utils}.ts types/api.ts
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (37.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/b793889e-e9c2-45cf-972c-e3969b1c3ade/tool-results/braurwfjk.txt

Preview (start and end):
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
[… 35.4KB omitted …]
  }
}

// a draft exists for nobody but its author: look discussions up through this
export const isHiddenDraft = (
  discussion: { draft: boolean; authorId: string } | null,
  userId: string | undefined,
) => !!discussion?.draft && discussion.authorId !== userId;

export function findVisibleDiscussion(discussionId: string, user: any) {
  const discussion = db.discussion.findFirst({
    where: {
      id: {
        equals: discussionId,
      },
      teamId: {
        equals: user?.teamId,
      },
    },
  });
  return isHiddenDraft(discussion, user?.id) ? null : discussion;
}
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
  draft: boolean;
}>;

export type Comment = Entity<{
  body: string;
  discussionId: string;
  author: User;
}>;
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments}.ts 
````
<details><summary>result, 14344 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
  findVisibleDiscussion,
  isHiddenDraft,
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

// the id to write to: for someone else's draft one that matches nothing, so
// that the answer is the one for a discussion that does not exist
const writableId = (discussionId: string, userId: string | undefined) => {
  const discussion = db.discussion.findFirst({
    where: {
      id: {
        equals: discussionId,
      },
    },
  });
  return isHiddenDraft(discussion, userId) ? '' : discussionId;
};

const findAuthor = (authorId: string) => {
  const author = db.user.findFirst({
    where: {
      id: {
        equals: authorId,
      },
    },
  });
  return author ? sanitizeUser(author) : {};
};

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
    const discussion = findVisibleDiscussion(discussio
... [11844 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{users,auth,teams}.ts testing/mocks/{db,utils}.ts; ls testing testing/mocks testing/mocks/handlers
````
<details><summary>result, 12723 chars</summary>

````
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
      return HttpResponse.json(result);
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.delete(`${env.API_URL}/users/:userId`, async ({ cookies, params }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const userId = params.userId as string;
      requireAdmin(user);
      const result = db.user.delete({
        where: {
          id: {
            equals: userId,
          },
          teamId: {
            equals: user?.teamId,
          },
        },
      });
      await persistDb('user');
      return HttpResponse.json(result);
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),
];
import Cookies from 'js-cookie'
... [10223 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e | grep -v testing/mocks; cat src/types/api.ts
````
<details><summary>result, 7007 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/__tests__/form-discard.test.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-page.tsx
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
src/app/routes/app/discussions/__tests__/discussions-search.test.tsx
src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx
src/app/routes/app/discussions/__tests__/discussions.test.tsx
src/app/routes/app/discussions/discussion.tsx
src/app/routes/app/discussions/discussions.tsx
src/app/routes/app/profile.tsx
src/app/routes/app/root.tsx
src/app/routes/app/users.tsx
src/app/routes/auth/login.tsx
src/app/routes/auth/register.tsx
src/app/routes/landing.tsx
src/app/routes/not-found.tsx
src/assets/logo.svg
src/components/errors/main.tsx
src/components/layouts/auth-layout.tsx
src/components/layouts/content-layout.tsx
src/components/layouts/dashboard-layout.tsx
src/components/layouts/index.ts
src/components/seo/__tests__/head.test.tsx
src/components/seo/head.tsx
src/components/seo/index.ts
src/components/ui/button/button.stories.tsx
src/components/ui/button/button.tsx
src/components/ui/button/index.ts
src/components/ui/dialog/__tests__/dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.stories.tsx
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
src/components/ui/dialog/confirmation-dialog/index.ts
src/components/ui/dialog/dialog.stories.tsx
src/components/ui/dialog/dialog.tsx
src/components/ui/dialog/index.ts
src/components/ui/drawer/__tests__/drawer.test.tsx
src/components/ui/drawer/drawer.stories.tsx
src/components/ui/drawer/drawer.tsx
src/components/ui/drawer/index.ts
src/components/ui/dropdown/dropdown.stories.tsx
src/components/ui/dropdown/dropdown.tsx
src/components/ui/dropdown/index.ts
src/components/ui/form/__tests__/form-drawer.test.tsx
src/components/ui/form/__tests_
... [4507 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/users.tsx features/discussions/components/{discussion-view,discussions-list,publish-discussion,delete-discussion,pin-discussion,update-discussion}.tsx features/discussions/api/{publish-discussion,get-discussion,get-discussions,update-discussion}.ts
````
<details><summary>result, 22169 chars</summary>

````
import { QueryClient } from '@tanstack/react-query';
import { ErrorBoundary } from 'react-error-boundary';
import { useParams, LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { Spinner } from '@/components/ui/spinner';
import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';
import { Comments } from '@/features/comments/components/comments';
import {
  useDiscussion,
  getDiscussionQueryOptions,
} from '@/features/discussions/api/get-discussion';
import { DiscussionView } from '@/features/discussions/components/discussion-view';

export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ params }: LoaderFunctionArgs) => {
    const discussionId = params.discussionId as string;

    const discussionQuery = getDiscussionQueryOptions(discussionId);
    const commentsQuery = getInfiniteCommentsQueryOptions(discussionId);

    const promises = [
      queryClient.getQueryData(discussionQuery.queryKey) ??
        (await queryClient.fetchQuery(discussionQuery)),
      queryClient.getQueryData(commentsQuery.queryKey) ??
        (await queryClient.fetchInfiniteQuery(commentsQuery)),
    ] as const;

    const [discussion, comments] = await Promise.all(promises);

    return {
      discussion,
      comments,
    };
  };

const DiscussionRoute = () => {
  const params = useParams();
  const discussionId = params.discussionId as string;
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

  const discussion = discussionQuery.data?.data;

  if (!discussion) return null;

  return (
    <>
      <ContentLayout title={discussion.title}>
        <DiscussionView discussionId={discussionId} />
        {!discussion.draft && (
          <div className="mt-8">
            <ErrorBoundary
              fallback={
                <div>Failed to load comments. Try to refresh the page.</div>
              }
            >
              <Comments discussionId={discussionId} />
            </ErrorBoundary>
          </div>
        )}
      </ContentLayout>
    </>
  );
};

export default DiscussionRoute;
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { getInfiniteComment
... [19669 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/{api,components}/* features/users/components/* features/users/api/delete-user.ts components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/table/{table,pagination}.tsx components/layouts/{content,dashboard}-layout.tsx app/routes/app/{dashboard,profile}.tsx utils/format.ts lib/{authorization.tsx,auth.tsx,api-client.ts}
````
<details><summary>result, 2157 chars</summary>

````
<persisted-output>
Output too large (43.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/b793889e-e9c2-45cf-972c-e3969b1c3ade/tool-results/b26bqt53n.txt

Preview (start and end):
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

[… 41.2KB omitted …]
    },
  });
};

export const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
  const user = useUser();
  const location = useLocation();

  if (!user.data) {
    return (
      <Navigate
        to={paths.auth.login.getHref(location.pathname + location.search)}
        replace
      />
    );
  }

  return children;
};
import Axios, { InternalAxiosRequestConfig } from 'axios';

import { useNotifications } from '@/components/ui/notifications';
import { env } from '@/config/env';
import { paths } from '@/config/paths';

function authRequestInterceptor(config: InternalAxiosRequestConfig) {
  if (config.headers) {
    config.headers.Accept = 'application/json';
  }

  config.withCredentials = true;
  return config;
}

export const api = Axios.create({
  baseURL: env.API_URL,
});

api.interceptors.request.use(authRequestInterceptor);
api.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    const message = error.response?.data?.message || error.message;
    useNotifications.getState().addNotification({
      type: 'error',
      title: 'Error',
      message,
    });

    if (error.response?.status === 401) {
      const searchParams = new URLSearchParams();
      const redirectTo =
        searchParams.get('redirectTo') ||
        window.location.pathname + window.location.search;
      window.location.href = paths.auth.login.getHref(redirectTo);
    }

    return Promise.reject(error);
  },
);
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/__tests__/{discussion-draft.test.tsx,discussions-page.tsx,discussion.test.tsx} testing/{test-utils.tsx,data-generators.ts,setup-tests.ts}; ls testing/mocks/handlers/__tests__; head -60 testing/mocks/handlers/__tests__/*draft*; cat ../e2e/tests/smoke.spec.ts
````
<details><summary>result, 18366 chars</summary>

````
import { useNotifications } from '@/components/ui/notifications';
import { db } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
} from '@/testing/test-utils';

import DiscussionRoute from '../discussion';

const renderDiscussion = async (draft: boolean) => {
  const user = await createUser({ role: 'ADMIN' });
  const discussion = await createDiscussion({
    title: 'Delicate',
    teamId: user.teamId,
    authorId: user.id,
    draft,
  });
  await renderApp(<DiscussionRoute />, {
    user,
    path: '/app/discussions/:discussionId',
    url: `/app/discussions/${discussion.id}`,
  });
  await screen.findByRole('button', { name: 'Update Discussion' });
  return discussion;
};

test('a draft is published from its page, without a success message', async () => {
  const { id } = await renderDiscussion(true);
  expect(
    screen.queryByRole('button', { name: /comment/i }),
  ).not.toBeInTheDocument();
  expect(screen.queryByText('Comments:')).not.toBeInTheDocument();

  let listed = 0;
  server.events.on('request:start', ({ request }) => {
    if (request.url.endsWith(`/discussions/${id}`)) listed += 1;
  });
  await userEvent.click(screen.getByRole('button', { name: 'Publish' }));

  expect(
    await screen.findByRole(
      'button',
      { name: 'Create Comment' },
      { timeout: 4000 },
    ),
  ).toBeInTheDocument();
  await waitFor(() =>
    expect(
      screen.queryByRole('button', { name: 'Publish' }),
    ).not.toBeInTheDocument(),
  );
  expect(listed).toBeGreaterThan(0);
  expect(db.discussion.getAll()).toMatchObject([{ draft: false }]);
  expect(useNotifications.getState().notifications).toEqual([]);
  server.events.removeAllListeners();
});

test('a published discussion has no Publish button', async () => {
  await renderDiscussion(false);

  expect(
    screen.queryByRole('button', { name: 'Publish' }),
  ).not.toBeInTheDocument();
  expect(
    screen.getByRole('button', { name: 'Create Comment' }),
  ).toBeInTheDocument();
});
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
  routes
... [15866 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; cat behaviors/DRAFT-PUBLISH.json behaviors/DRAFT-SAVE.json features/APP.json policies/POL-FORM-DISCARD.json
````
<details><summary>result, 3965 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DRAFT-PUBLISH",
  "type": "behavior",
  "title": "Publish a draft from its page",
  "expectation": "When the author opens a draft's page it has a `Publish` button, and clicking it publishes the discussion: the button goes away, the comments appear and the lists show it as published.",
  "constraints": [
    "A draft's page shows no comments section and no way to comment. A published discussion's page has no Publish button. Editing works as for other discussions.",
    "Publishing raises no success message (POL-NO-SUCCESS). Decided for the owner: no confirmation before publishing; Publish is offered on the page only."
  ],
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx",
      "asserts": [
        "draft page: Publish, no Create Comment",
        "after Publish: no Publish button, Create Comment present, no success message, lists refetched",
        "published page has no Publish button"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "DRAFT-API"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DRAFT-SAVE",
  "type": "behavior",
  "title": "Save as draft, and Draft in the list",
  "expectation": "When an admin clicks `Save as draft` in the Create Discussion form, the discussion is created as a draft, the drawer closes and the author's list shows it with `Draft` in its row.",
  "constraints": [
    "`Save as draft` stands before `Submit` in the drawer footer; both send the same validated form. Decided for the owner: pressing Enter in the title saves a draft (the harmless one of the two).",
    "A draft row's title cell holds the title and a separate element whose text is exactly `Draft`; other rows have none. A draft row has no Pin or Unpin button; View and Delete stay.",
    "Saving a draft raises no success message (POL-NO-SUCCESS)."
  ],
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx",
      "asserts": [
        "Save as draft creates a draft, closes the drawer, shows Draft in the row, no Pin button, no success message",
        "Submit still creates a published discussion with no Draft in its row",
        "Enter in the title saves a draft"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "DRAFT-API"
    ]
  }
}
{
  "$schema"
... [1465 more characters]
````
</details>

I've read the graph and the discussion code. Next come the comments, users and UI files.


**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/{api,components}/*
````
<details><summary>result, 9965 chars</summary>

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
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      onSuccess?.(...args);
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
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: deleteComment,
  });
};
import { infiniteQueryOptions, useInfiniteQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Comment, Meta } from '@/types/api';

export const getComments = ({
  discussionId,
  page = 1,
}: {
  discussionId: string;
  page
... [7465 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/users/components/* features/users/api/{delete-user,update-profile}.ts components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/table/{table,pagination}.tsx utils/format.ts
````
<details><summary>result, 18615 chars</summary>

````
import { Button } from '@/components/ui/button';
import { ConfirmationDialog } from '@/components/ui/dialog';
import { useNotifications } from '@/components/ui/notifications';
import { useUser } from '@/lib/auth';

import { useDeleteUser } from '../api/delete-user';

type DeleteUserProps = {
  id: string;
};

export const DeleteUser = ({ id }: DeleteUserProps) => {
  const user = useUser();
  const { addNotification } = useNotifications();
  const deleteUserMutation = useDeleteUser({
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'User Deleted',
        });
      },
    },
  });

  if (user.data?.id === id) return null;

  return (
    <ConfirmationDialog
      icon="danger"
      title="Delete User"
      body="Are you sure you want to delete this user?"
      triggerButton={<Button variant="destructive">Delete</Button>}
      confirmButton={
        <Button
          isLoading={deleteUserMutation.isPending}
          type="button"
          variant="destructive"
          onClick={() => deleteUserMutation.mutate({ userId: id })}
        >
          Delete User
        </Button>
      }
    />
  );
};
import { Pen } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';
import { useUser } from '@/lib/auth';

import {
  updateProfileInputSchema,
  useUpdateProfile,
} from '../api/update-profile';

export const UpdateProfile = () => {
  const user = useUser();
  const { addNotification } = useNotifications();
  const updateProfileMutation = useUpdateProfile({
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'Profile Updated',
        });
      },
    },
  });

  return (
    <FormDrawer
      isDone={updateProfileMutation.isSuccess}
      triggerButton={
        <Button icon={<Pen className="size-4" />} size="sm">
          Update Profile
        </Button>
      }
      title="Update Profile"
      submitButton={
        <Button
          form="update-profile"
          type="submit"
          size="sm"
          isLoading={updateProfileMutation.isPending}
        >
          Submit
        </Button>
      }
    >
      <Form
        id="update-profile"
        onSubmit={(values) => {
          updateProfileMutation.mutate({ data: values });
        }}
        options=
... [16115 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/dashboard-layout.tsx app/routes/app/{dashboard,profile}.tsx lib/{authorization.tsx,auth.tsx} app/routes/auth/register.tsx features/auth/components/register-form.tsx
````
<details><summary>result, 19547 chars</summary>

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
... [17047 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/create-discussion.tsx features/discussions/api/create-discussion.ts components/ui/form/{form-drawer,discard-guard,form}.tsx components/ui/dialog/dialog.tsx lib/react-query.ts; grep -rn "authorId\b" testing/mocks/handlers/__tests__ | grep -i expect; grep -rn "Submit" app features --include=*.test.tsx | head -40; grep -rn "author: {}\|author).toEqual\|author:" testing app --include=*.ts* 
````
<details><summary>result, 19986 chars</summary>

````
import { Plus } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import {
  createDiscussionInputSchema,
  useCreateDiscussion,
} from '../api/create-discussion';

export const CreateDiscussion = () => {
  const { addNotification } = useNotifications();
  const createDiscussionMutation = useCreateDiscussion({
    mutationConfig: {
      onSuccess: (_, { data }) => {
        // saving a draft raises no success message
        if (data.draft) return;
        addNotification({
          type: 'success',
          title: 'Discussion Created',
        });
      },
    },
  });
  const { isPending, variables } = createDiscussionMutation;
  const isSavingDraft = !!variables?.data.draft;

  return (
    <Authorization allowedRoles={[ROLES.ADMIN]}>
      <FormDrawer
        isDone={createDiscussionMutation.isSuccess}
        triggerButton={
          <Button size="sm" icon={<Plus className="size-4" />}>
            Create Discussion
          </Button>
        }
        title="Create Discussion"
        submitButton={
          <>
            {/* first, so that Enter saves a draft rather than publishes */}
            <Button
              form="create-discussion"
              type="submit"
              size="sm"
              variant="outline"
              isLoading={isPending && isSavingDraft}
              disabled={isPending}
            >
              Save as draft
            </Button>
            <Button
              form="create-discussion"
              type="submit"
              value="publish"
              size="sm"
              isLoading={isPending && !isSavingDraft}
              disabled={isPending}
            >
              Submit
            </Button>
          </>
        }
      >
        <Form
          id="create-discussion"
          onSubmit={(values, event) => {
            const { submitter } = event?.nativeEvent as SubmitEvent;
            // only the Submit button publishes
            const draft = submitter?.getAttribute('value') !== 'publish';
            createDiscussionMutation.mutate({ data: { ...values, draft } });
          }}
          options={{ defaultValues: { title: '', body: '' } }}
          schema={createDiscussionInputSchema}
        >
          {({ register, formState }) => (
            <>
  
... [17486 more characters]
````
</details>

Design settled. One judgement call: the Create Discussion `Submit` button also publishes irreversibly, so it will ask `Publish` too. Writing the graph first.


**15. Bash** 
````
cd /work/bulletproof-react; mkdir -p /work/handoff
A=apps/react-vite/src; V="cd apps/react-vite && yarn vitest run"
ursus new feature CLOSED --parent APP --title "Closed discussions" --description "A discussion whose outcome is agreed is closed and stays as it is."
ursus new feature MEMBERS --parent APP --title "People who left" --description "What people wrote stays when they are removed from the team."
ursus new policy POL-CONFIRM --title "Ask before anything that cannot be taken back" --severity hard --statement "Everything in the app that cannot be taken back asks first, those actions added later too, as deleting a discussion does: in a dialog with a \`Cancel\` button and a button that has the name of the action, such as \`Publish\`. Nothing happens before that button is clicked." --link constrains:APP --verification "$V src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx src/app/routes/app/discussions/__tests__/discussion.test.tsx src/app/routes/__tests__/confirm.test.tsx" --assert "publishing (draft page, Submit in Create Discussion) asks with Publish and Cancel; Cancel changes nothing" --assert "deleting a discussion, comment or user asks with Cancel and the action's button; Cancel changes nothing"
ursus new policy POL-COUNTS --title "Numbers of things are shown up to 99" --severity hard --statement "Every number of things that the app shows, those added later too, is exact up to 99 and reads \`99+\` above that (\`99+ comments\`). The noun is singular for exactly 1." --link constrains:APP --constraint "A number of things is formatted with formatCount (src/utils/format.ts). Positions such as page numbers and limits named in messages are not numbers of things. Decided for the owner: the rule is about what the app shows; the API answers exact numbers." --verification "$V src/utils/__tests__/format.test.ts" --assert "0, 1, 12, 99 are exact; 100 and more read 99+; singular only for 1"
ursus new policy POL-FORMER --title "A person who is not in the team is a Former member" --severity hard --statement "Wherever the app or the API names a person who is not in the team any more, those places added later too, it says \`Former member\`: in the API the person is exactly \`{ firstName: 'Former', lastName: 'member' }\`, with nothing else about them. Their discussions and comments stay." --link constrains:APP --constraint "A person is in the team when a user with that id exists and belongs to the caller's team. Decided for the owner: answers that carry a record's \`authorId\` leave it out when its author is not in the team, and DELETE /users/:userId answers with the Former member only. The app drops what it had fetched when a user is removed, so that no old name stays on screen." --verification "$V src/testing/mocks/handlers/__tests__/former-member.test.ts src/app/routes/__tests__/former-member.test.tsx" --assert "discussion, discussion list and comment list answers name a
... [6504 more characters]
````
<details><summary>result, 2298 chars</summary>

````
created nodes/features/CLOSED.json
created nodes/features/MEMBERS.json
created nodes/policies/POL-CONFIRM.json
created nodes/policies/POL-COUNTS.json
created nodes/policies/POL-FORMER.json
error: not a valid domain node:
  : "statement" is a required property
  : "verification" is a required property
  /description: False schema does not allow "A discussion is open or closed (`closed: boolean`, false when created, also for stored data). Only an ADMIN of its team can close or reopen it. A closed discussion is the record of what was agreed: as long as it is closed nothing in it changes, for nobody, admins included: no new comments, none deleted, no edits, nothing, whatever actions are added later. Still possible: deleting the whole discussion, pinning and unpinning it, and reopening it. Decided for the owner: a draft cannot be closed. The names shown for people are not part of the record (POL-FORMER)."
error: not a valid api_contract node:
  : "statement" is a required property
  : "verification" is a required property
  /description: False schema does not allow "PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; no body; 200 with the updated discussion, persisted. Refusals change nothing and answer { message }: 401 not signed in; 404 `Discussion not found` when the id is no discussion of the caller's team that the caller can see (checked before the role); 403 non-admin; 400 `A draft cannot be closed` for the caller's own draft on PUT. Closing a closed and reopening an open discussion succeed and change nothing. Every discussion in every answer of the API carries `closed: boolean`; clients cannot set it through POST or PATCH. While a discussion is closed, every request that would change it or its comments (PATCH the discussion, POST /comments, DELETE /comments/:commentId) answers 409 `Discussion is closed`."
error: no node API-CLOSE
error: no node CLOSE-API
created nodes/behaviors/DISC-COMMENT-COUNT.json
Traceback (most recent call last):
  File "<stdin>", line 15, in <module>
  File "<stdin>", line 3, in edit
  File "<stdin>", line 14, in lst
KeyError: 'description'
error: no node API-CLOSE
formatted nodes/behaviors/DRAFT-SAVE.json
formatted nodes/behaviors/DRAFT-PUBLISH.json
2 file(s) changed
ok: 0 error(s), 0 warning(s)
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; cat api_contracts/API-DISC-LIST.json domains/DOM-DRAFT.json
````
<details><summary>result, 2414 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-LIST",
  "type": "api_contract",
  "title": "GET /discussions with search, sort and page",
  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` and `draft: boolean` (API-DRAFT) next to the other fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).",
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
  "id": "DOM-DRAFT",
  "type": "domain",
  "title": "Draft discussion",
  "statement": "A discussion is a draft or published (`draft: boolean`). It becomes a draft only by being created as one; a published discussion never becomes a draft again. Publishing a draft sets draft to false and createdAt to the moment of publishing, so everywhere it counts as created then. The author of a draft can edit, delete and publish it, as an admin does with other discussions. A draft cannot be pinned or commented on. Who may see a draft is POL-DRAFT-PRIVATE.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts",
      "asserts": [
        "publishing sets draft false and createdAt to the publishing time",
        "PATCH with draft does not change draft",
        "a draft cannot be pinned or commented on"
      ]
    }
  ],
  "links": {
    "constrains": [
      "DRAFT-SAVE",
      "DRAFT-PUBLISH"
    ]
  }
}
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react
V="cd apps/react-vite && yarn vitest run"; T=src/testing/mocks/handlers/__tests__/discussions-close.test.ts
ursus new domain DOM-CLOSED --parent CLOSED --title "Closed discussion" --statement "A discussion is open or closed (\`closed: boolean\`, false when created, also for stored data). Only an ADMIN of its team can close or reopen it. A closed discussion is the record of what was agreed: as long as it is closed nothing in it changes, for nobody, admins included: no new comments, none deleted, no edits, nothing, whatever actions are added later. Still possible: deleting the whole discussion, pinning and unpinning it, and reopening it. Decided for the owner: a draft cannot be closed. The names shown for people are not part of the record (POL-FORMER)." --link constrains:APP --verification "$V $T" --assert "while closed every change to the discussion or its comments is refused; pin, unpin and delete work; only admins close; drafts cannot be closed"
ursus new api_contract API-CLOSE --parent CLOSED --title "Close and reopen endpoints; refusals" --statement "PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; no body; 200 with the updated discussion, persisted. Refusals change nothing and answer \`{ message }\`: 401 not signed in; 404 \`Discussion not found\` when the id is no discussion of the caller's team that the caller can see (checked before the role); 403 non-admin; 400 \`A draft cannot be closed\` for the caller's own draft on PUT. Closing a closed and reopening an open discussion succeed and change nothing. Every discussion in every answer of the API carries \`closed: boolean\`; clients cannot set it through POST or PATCH. While a discussion is closed, every request that would change it or its comments (PATCH the discussion, POST /comments, DELETE /comments/:commentId) answers 409 \`Discussion is closed\`." --link implements:DOM-CLOSED --verification "$V $T" --assert "status codes and messages of close and reopen; 409 Discussion is closed for PATCH, POST comment, DELETE comment"
ursus new behavior CLOSE-API --parent CLOSED --title "Mocked API closes discussions and freezes them" --expectation "The mocked API closes and reopens discussions for admins and refuses every change to a closed one with 409." --link depends_on:DRAFT-API --link implements:API-CLOSE --verification "$V $T" --assert "close and reopen persist, are idempotent; refusals 401, 404 (other team, foreign draft), 403, 400 own draft" --assert "closed: PATCH, POST comment, DELETE comment (admin and author) answer 409 Discussion is closed and change nothing; after reopening they work" --assert "closed: pin, unpin and delete work; other discussions are unaffected" --assert "closed is in the answers and cannot be set by POST or PATCH"
ursus new behavior CLOSE-UI --parent CLOSED --title "Close and reopen on the page, Closed in the list" --expectation "An admin closes a discussion on its page with \`Close discussion\` and op
... [1699 more characters]
````
<details><summary>result, 1239 chars</summary>

````
created nodes/domains/DOM-CLOSED.json
created nodes/api_contracts/API-CLOSE.json
created nodes/behaviors/CLOSE-API.json
created nodes/behaviors/CLOSE-UI.json
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, DRAFT-SAVE, DRAFT-PUBLISH, CLOSED, MEMBERS, POL-CONFIRM, POL-COUNTS, POL-FORMER, DISC-COMMENT-COUNT, DOM-CLOSED, API-CLOSE, CLOSE-API, CLOSE-UI
Changed, but not in what they say: DISC, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-CONFIRM	Ask before anything that cannot be taken back	binds 21 nodes
POL-COUNTS	Numbers of things are shown up to 99	binds 21 nodes
POL-FORMER	A person who is not in the team is a Former member	binds 21 nodes
DOM-CLOSED	Closed discussion	binds 21 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
88
````
</details>

Graph checks clean. Now the API side.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat > /tmp/edit.py <<'E'
import sys
def rep(p, a, b, n=1):
    s=open(p).read()
    assert s.count(a)==n, (p,a,s.count(a))
    open(p,'w').write(s.replace(a,b))
E
cat >> testing/mocks/utils.ts <<'E'

// whoever is not in the team (any more) is named like this, and nothing else
// about them is told
export const formerMember = () => ({
  firstName: 'Former',
  lastName: 'member',
});

const findMember = (userId: string, teamId: string | undefined) =>
  db.user.findFirst({
    where: {
      id: {
        equals: userId,
      },
      teamId: {
        equals: teamId,
      },
    },
  });

// answers name the author of a discussion or comment through this
export const findAuthor = (authorId: string, teamId: string | undefined) => {
  const author = findMember(authorId, teamId);
  return author ? sanitizeUser(author) : formerMember();
};

// a stored discussion or comment as answered without `author`
export const toAnswer = <T extends { authorId: string } | null>(
  record: T,
  teamId: string | undefined,
) => {
  if (!record || findMember(record.authorId, teamId)) return record;
  const { authorId: _, ...rest } = record;
  return rest;
};

export const countComments = (discussionId: string) =>
  db.comment.count({
    where: {
      discussionId: {
        equals: discussionId,
      },
    },
  });

export const isClosedDiscussion = (discussionId: string) =>
  !!db.discussion.findFirst({
    where: {
      id: {
        equals: discussionId,
      },
    },
  })?.closed;
E
python3 -I - <<'E'
exec(open('/tmp/edit.py').read())
p='testing/mocks/db.ts'
rep(p,"    draft: Boolean,\n","    draft: Boolean,\n    closed: Boolean,\n")
p='testing/mocks/handlers/discussions.ts'
rep(p,"""  sanitizeUser,
  networkDelay,""","""  networkDelay,
  findAuthor,
  toAnswer,
  countComments,""")
s=open(p).read()
a=s.index("const findAuthor = ("); b=s.index("const setPinned")
closed="""const refuseClosed = () =>
  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });

const setClosed = async (
  cookies: Record<string, string>,
  discussionId: string,
  closed: boolean,
) => {
  await networkDelay();

  try {
    const { user, error } = requireAuth(cookies);
    if (error) {
      return HttpResponse.json({ message: error }, { status: 401 });
    }
    // before the role check, which would tell that the id exists
    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
    if (user?.role !== 'ADMIN') {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    if (closed && discussion.draft) {
      return HttpResponse.json(
        { message: 'A draft cannot be closed' },
        { status: 400 },
      );
    }
    if (discussion.closed === closed) {
      return HttpResponse.json(toAnswer(discussion, user.teamId));
    }
    cons
... [18401 more characters]
````
<details><summary>result, 4700 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/testing/mocks/utils.ts
  163:21  error  '_' is assigned a value but never used  @typescript-eslint/no-unused-vars

✖ 1 problem (1 error, 0 warnings)

                [36m>[39m
                  [36m<svg[39m
                    [33mclass[39m=[32m"lucide lucide-plus size-4"[39m
                    [33mfill[39m=[32m"none"[39m
                    [33mheight[39m=[32m"24"[39m
                    [33mstroke[39m=[32m"currentColor"[39m
                    [33mstroke-linecap[39m=[32m"round"[39m
                    [33mstroke-linejoin[39m=[32m"round"[39m
                    [33mstroke-width[39m=[32m"2"[39m
                    [33mviewBox[39m=[32m"0 0 24 24"[39m
                    [33mwidth[39m=[32m"24"[39m
                    [33mxmlns[39m=[32m"http://www.w3.org/2000/svg"[39m
                  [36m>[39m
                    [36m<path[39m
                      [33md[39m=[32m"M5 12h14"[39m
                    [36m/>[39m
                    [36m<path[39m
                      [33md[39m=[32m"M12 5v14"[39m
                    [36m/>[39m
                  [36m</svg>[39m
                [36m</span>[39m
                [36m<span[39m
                  [33mclass[39m=[32m"mx-2"[39m
                [36m>[39m
                  [0mCreate Discussion[0m
                [36m</span>[39m
              [36m</button>[39m
            [36m</div>[39m
          [36m</div>[39m
          [36m<div[39m
            [33mclass[39m=[32m"mt-4"[39m
          [36m>[39m
            [36m<div[39m
              [33mclass[39m=[32m"flex h-80 flex-col items-center justify-center bg-white text-gray-500"[39m
            [36m>[39m
              [36m<svg[39m
                [33mclass[39m=[32m"lucide lucide-archive-x size-16"[39m
                [33mfill[39m=[32m"none"[39m
                [33mheight[39m=[32m"24"[39m
                [33mstroke[39m=[32m"currentColor"[39m
                [33mstroke-linecap[39m=[32m"round"[39m
     ...
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx:53:44
     51|     await userEvent.click(submitButton);
     52| 
     53|     await waitFor(() => expect(drawer).not.toBeInTheDocument());
       |                                            ^
     54| 
     55|     const row = await screen.findByRole(
 ❯ runWithExpensiveErrorDiagnosticsDisabled node_modules/@testing-library/dom/dist/config.js:47:12
 ❯ checkC
... [2200 more characters]
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'E'
exec(open('/tmp/edit.py').read())
rep('src/testing/mocks/utils.ts',"""  const { authorId: _, ...rest } = record;
  return rest;""","""  const answer: Partial<{ authorId: string }> = { ...record };
  delete answer.authorId;
  return answer;""")
E
yarn -s lint; yarn -s check-types; yarn -s vitest run 2>&1 | grep -E "✓|✗|×|❯ src|FAIL|Tests|Error:" | grep -v "✓" | head -40
cat src/app/routes/app/discussions/__tests__/discussions.test.tsx; sed -n 20,100p src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx; sed -n 90,150p src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx; cat src/app/routes/__tests__/form-discard.test.tsx | head -80
````
<details><summary>result, 8792 chars</summary>

````
 ❯ src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx  (6 tests | 1 failed) 6490ms
   × shows a created discussion in its place 1579ms
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx  (1 test | 1 failed) 2089ms
   × should create, render and delete discussions 2087ms
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  (3 tests | 1 failed) 6659ms
   × Submit still publishes 4577ms
 ❯ src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx  (2 tests | 1 failed) 5283ms
   × a draft is published from its page, without a success message 4598ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 4 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx > a draft is published from its page, without a success message
TestingLibraryElementError: Unable to find role="button" and name "Create Comment"
 ❯ src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx:46:18
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Submit still publishes
TestingLibraryElementError: Unable to find role="cell" and name `/Delicate/`
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:61:21
 FAIL  src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx > shows a created discussion in its place
AssertionError: expected [] to deeply equal [ 'Apple', 'Banana', 'Cherry' ]
 ❯ src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx:118:25
 FAIL  src/app/routes/app/discussions/__tests__/discussions.test.tsx > should create, render and delete discussions
Error: expect(element).not.toBeInTheDocument()
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx:53:44
      Tests  4 failed | 98 passed (102)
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

afterAll(() => {
  (console.error as Mock).mockRestore();
});

test(
  'should create, render and delete discussions',
  { timeout: 10000 },
  async () => {
    await renderApp(<DiscussionsRoute />);

    const newDiscussion = createDiscussion();

    expect(await screen.findByText(/no entries/i)).toBeInTheDocument();

    await userEvent.click(
      screen.getByRole('butt
... [6292 more characters]
````
</details>

The 4 failures are expected: `Submit` and `Publish` now ask first, and rows gained a comment count. Updating those tests and writing the new ones.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'E'
exec(open('/tmp/edit.py').read())
D='src/app/routes/app/discussions/__tests__/'
p=D+'discussions.test.tsx'
rep(p,"""    await userEvent.click(submitButton);

    await waitFor""","""    await userEvent.click(submitButton);
    await confirmPublish();

    await waitFor""")
rep(p,"name: `${newDiscussion.title} ${formatDate","name: `${newDiscussion.title} 0 comments ${formatDate")
rep(p,"""import {
  renderApp,""","""import {
  confirmPublish,
  renderApp,""")
p=D+'discussions-fresh.test.tsx'
rep(p,"""  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
""","""  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
  await confirmPublish();
""")
rep(p,"from '@/testing/test-utils';","  confirmPublish,\n} from '@/testing/test-utils';") if False else None
s=open(p).read(); s=s.replace("} from '@/testing/test-utils';","  confirmPublish,\n} from '@/testing/test-utils';",1); open(p,'w').write(s)
p=D+'discussions-draft.test.tsx'
rep(p,"""  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));

  const row""","""  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
  await confirmPublish();

  const row""")
s=open(p).read(); s=s.replace("} from '@/testing/test-utils';","  confirmPublish,\n} from '@/testing/test-utils';",1)
s+="""
test('Submit asks first; Cancel creates nothing and keeps the text', async () => {
  await renderDiscussions({ titles: [] });
  const drawer = await openForm();

  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
  const dialog = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  // longer than the mocked API takes to answer
  await new Promise((resolve) => setTimeout(resolve, 500));
  expect(db.discussion.getAll()).toEqual([]);
  await userEvent.click(
    within(dialog).getByRole('button', { name: 'Cancel' }),
  );

  await waitFor(() => expect(dialog).not.toBeInTheDocument());
  await new Promise((resolve) => setTimeout(resolve, 500));
  expect(db.discussion.getAll()).toEqual([]);
  expect(within(drawer).getByLabelText('Title')).toHaveValue('Delicate');
  expect(within(drawer).getByLabelText('Body')).toHaveValue('Text');
});
"""
open(p,'w').write(s)
p=D+'discussion-draft.test.tsx'
rep(p,"""  await userEvent.click(screen.getByRole('button', { name: 'Publish' }));
""","""  await userEvent.click(screen.getByRole('button', { name: 'Publish' }));
  await confirmPublish();
""")
s=open(p).read(); s=s.replace("} from '@/testing/test-utils';","  confirmPublish,\n  within,\n} from '@/testing/test-utils';",1)
s+="""
test('Publish asks first; Cancel leaves the draft', async () => {
  await renderDiscussion(true);

  await userEvent.click(screen.getByRole('button', { name: 'Publish' }));
  const dialog = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  // longer than the mocked API takes to answe
... [22639 more characters]
````
<details><summary>result, 3850 chars</summary>

````
[error] src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx: SyntaxError: ',' expected. (3:47)
[error]   1 | import { useNotifications } from '@/components/ui/notifications';
[error]   2 | import { db } from '@/testing/mocks/db';
[error] > 3 | import { screen, userEvent, waitFor, within   confirmPublish,
[error]     |                                               ^
[error]   4 | } from '@/testing/test-utils';
[error]   5 |
[error]   6 | import { renderDiscussions } from './discussions-page';
[error] src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx: SyntaxError: ',' expected. (3:52)
[error]   1 | import { useUpdateDiscussion } from '@/features/discussions/api/update-discussion';
[error]   2 | import { db } from '@/testing/mocks/db';
[error] > 3 | import { act, screen, userEvent, waitFor, within   confirmPublish,
[error]     |                                                    ^
[error]   4 | } from '@/testing/test-utils';
[error]   5 |
[error]   6 | import {

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx
  65:11  error  Prefer `findByText` query over using `waitFor` + `getByText`  testing-library/prefer-find-by

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
  3:46  error  Parsing error: ',' expected

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
  3:51  error  Parsing error: ',' expected

✖ 3 problems (3 errors, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

[96msrc/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[0m:[93m3[0m:[93m47[0m - [91merror[0m[90m TS1005: [0m',' expected.

[7m3[0m import { screen, userEvent, waitFor, within   confirmPublish,
[7m [0m [91m                                              ~~~~~~~~~~~~~~[0m

[96msrc/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx[0m:[93m3[0m:[93m52[0m - [91merror[0m[90m TS1005: [0m',' expected.

[7m3[0m import { act, screen, userEvent, waitFor, within   confirmPublish,
[7m [0m [91m                                                   ~~~~~~~~~~~~~~[0m


Found 2 errors in 2 files.

Errors  Files
     1  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[90m:3[0m
     1  src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx[90m:3[0m
 ❯ src/app/routes/app/di
... [1350 more characters]
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; D=src/app/routes/app/discussions/__tests__
sed -i 's/within   confirmPublish,/within, confirmPublish,/' $D/discussions-draft.test.tsx $D/discussions-fresh.test.tsx
python3 -I - <<'E'
exec(open('/tmp/edit.py').read())
D='src/app/routes/app/discussions/__tests__/'
p=D+'discussion-close.test.tsx'
rep(p,"""  await waitFor(
    () => expect(button('Delete Comment')).not.toBeInTheDocument(),
    { timeout: 4000 },
  );
  expect(button('Reopen discussion')).toBeInTheDocument();
""","""  // only found once the dialog, which hides the page behind it, is gone
  await screen.findByRole(
    'button',
    { name: 'Reopen discussion' },
    { timeout: 4000 },
  );
  expect(button('Delete Comment')).not.toBeInTheDocument();
""")
rep(p,"""  waitFor,
  within,
} from""","""  within,
} from""")
p=D+'discussions-comment-count.test.tsx'
s=open(p).read()
a=s.index("  const expectCount = async"); b=s.index("  await expectCount('0 comments');")
s=s[:a]+"""  const expectCount = async (text: string) => {
    const cells = within(await row('Lively'));
    expect(
      await cells.findByText(text, {}, { timeout: 4000 }),
    ).toBeInTheDocument();
  };
"""+s[b:]
s=s.replace("test('the count in the list follows new and deleted comments', async () => {","test('the count in the list follows new and deleted comments', { timeout: 20000 }, async () => {")
open(p,'w').write(s)
E
yarn -s prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s lint; yarn -s check-types; yarn -s vitest run 2>&1 | grep -E "×|FAIL|Tests|Error| ❯ src.*tsx?:" | head -30
````
<details><summary>result, 3972 chars</summary>

````
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/
... [1472 more characters]
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s lint; yarn -s check-types; yarn -s vitest run >/tmp/vt.log 2>&1; echo $?; grep -E "^ *(×|FAIL)|Tests +[0-9]|Test Files|^Error:|Errors  " /tmp/vt.log | head -30
````
<details><summary>result, 319 chars</summary>

````
1
   × the count in the list follows new and deleted comments 1365ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx > the count in the list follows new and deleted comments
 Test Files  1 failed | 34 passed (35)
      Tests  1 failed | 130 passed (131)
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -A25 "FAIL " /tmp/vt.log | grep -vE "^\s+at " | head -40
````
<details><summary>result, 1389 chars</summary>

````
 FAIL  src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx > the count in the list follows new and deleted comments
TypeError: Expected container to be an Element, a Document or a DocumentFragment but got null.
 ❯ checkContainerType node_modules/@testing-library/dom/dist/helpers.js:61:11
 ❯ node_modules/@testing-library/dom/dist/wait-for.js:86:41
 ❯ waitFor node_modules/@testing-library/dom/dist/wait-for.js:36:10
 ❯ node_modules/@testing-library/dom/dist/wait-for.js:164:54
 ❯ Object.asyncWrapper node_modules/@testing-library/react/dist/pure.js:88:28
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:164:35
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ expectCount src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx:72:21
     70|       const cells = within(await row('Lively'));
     71|       expect(
     72|         await cells.findByText(text, {}, { timeout: 4000 }),
       |                     ^
     73|       ).toBeInTheDocument();
     74|     };
 ❯ src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx:94:5

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯

 Test Files  1 failed | 34 passed (35)
      Tests  1 failed | 130 passed (131)
   Start at  23:20:43
   Duration  52.13s (transform 1.14s, setup 13.18s, collect 15.15s, tests 109.26s, environment 9.75s, prepare 2.10s)
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'E'
exec(open('/tmp/edit.py').read())
p='src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx'
rep(p,"(await screen.findByText(title, {}, { timeout: 4000 })).closest('tr')!;","(\n    await screen.findByRole('cell', { name: title }, { timeout: 4000 })\n  ).closest('tr')!;")
E
yarn -s prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s lint; yarn -s check-types; yarn -s vitest run >/tmp/vt.log 2>&1; echo $?; grep -E "^ *(×|FAIL)|Tests +[0-9]|Test Files" /tmp/vt.log | head
````
<details><summary>result, 59 chars</summary>

````
0
 Test Files  35 passed (35)
      Tests  131 passed (131)
````
</details>

All 131 tests, lint and types pass. Now checking that the new tests actually fail when each rule is broken.


**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'E'
import subprocess
H='src/testing/mocks/handlers/'; D='src/app/routes/app/discussions/__tests__/'
C=H+'__tests__/discussions-close.test.ts'; F=H+'__tests__/former-member.test.ts'
U='src/testing/mocks/utils.ts'; FD='src/features/'
M=[
('patch closed',H+'discussions.ts','return refuseClosed();','',C),
('post comment closed',H+'comments.ts','if (discussion.closed) {','if (false) {',C),
('del comment closed',H+'comments.ts','if (comment && isClosedDiscussion','if (false && isClosedDiscussion',C),
('close role',H+'discussions.ts',"""      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    if (closed""","""    }
    if (closed""",C),
('close draft',H+'discussions.ts','if (closed && discussion.draft)','if (false)',C),
('former team filter',U,"""      teamId: {
        equals: teamId,
      },
""",'',F),
('toAnswer',U,"delete answer.authorId;",'',F),
('delete user answer',H+'users.ts','result && formerMember()','result',F),
('count filter',U,"""  db.comment.count({
    where: {
      discussionId: {
        equals: discussionId,
      },
    },
  });""","db.comment.count();",D+'discussions-comment-count.test.tsx'),
('count refresh',FD+'comments/components/create-comment.tsx','onCreated();','',D+'discussions-comment-count.test.tsx'),
('cap 99','src/utils/format.ts','count > 99','count > 100','src/utils/__tests__/format.test.ts'),
('update hidden',FD+'discussions/components/discussion-view.tsx','!discussion.closed &&','true &&',D+'discussion-close.test.tsx'),
('create comment hidden',FD+'comments/components/comments.tsx','!isClosed &&','true &&',D+'discussion-close.test.tsx'),
('delete comment hidden',FD+'comments/components/comments-list.tsx','!isClosed &&','true &&',D+'discussion-close.test.tsx'),
('close admin only',FD+'discussions/components/close-discussion.tsx','[ROLES.ADMIN]','[ROLES.ADMIN, ROLES.USER]',D+'discussion-close.test.tsx'),
('no close draft',FD+'discussions/components/discussion-view.tsx','!discussion.draft && (\n            <Close','true && (\n            <Close',D+'discussion-close.test.tsx'),
('refusal refresh',FD+'comments/components/delete-comment.tsx','      onSettled,\n      onSuccess','      onSuccess',D+'discussion-close.test.tsx'),
('closed badge',FD+'discussions/components/discussions-list.tsx','{closed && (','{false && (',D+'discussion-close.test.tsx'),
('forget names',FD+'users/api/delete-user.ts','queryClient.removeQueries({','0 && queryClient.removeQueries({','src/app/routes/__tests__/former-member.test.tsx'),
('submit asks',FD+'discussions/components/create-discussion.tsx','setToPublish(values);','createDiscussionMutation.mutate({ data: { ...values, draft: false } });\n              setToPublish(values);',D+'discussions-draft.test.tsx'),
('publish asks',FD+'discussions/components/publish-discussion.tsx','<Button type="button" size="sm">','<Button type="button" size="sm" onClick={() => publishMutation.mutate({ discussionId: id })}>
... [687 more characters]
````
<details><summary>result, 542 chars</summary>

````
caught patch closed
caught post comment closed
caught del comment closed
caught close role
caught close draft
caught former team filter
caught toAnswer
caught delete user answer
caught count filter
caught count refresh
caught cap 99
caught update hidden
caught create comment hidden
caught delete comment hidden
caught close admin only
caught no close draft
caught refusal refresh
caught closed badge
caught forget names
caught submit asks
caught publish asks
caught cancel delete comment
 30 files changed, 503 insertions(+), 97 deletions(-)
````
</details>

All 22 mutations were caught. Now the e2e smoke test in a real browser.


**26. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts mock-server.ts e2e/tests/auth.setup.ts; ls -a . | grep -E "env|mocked"; which playwright; playwright --version
````
<details><summary>result, 4076 chars</summary>

````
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
import { test as setup, expect } from '@playwright/test';
import { createUser } from '../../src/testing/data-generators';

const authFile = 'e2e/.auth/user.json';

setup('authenti
... [1576 more characters]
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > pw.tmp.config.ts <<'E'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
  webServer: { ...(base.webServer as object), timeout: 60000 },
};
E
cat > e2e/tests/tmp-closed.spec.ts <<'E'
import { test, expect } from '@playwright/test';

test('tmp: close flow', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Settled thing');
  await page.getByLabel('Body').fill('body');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Cancel' }).click();
  await expect(page.getByLabel('Title')).toHaveValue('Settled thing');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(page.getByRole('cell', { name: '0 comments' })).toBeVisible();
  await page.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Close discussion' }).click();
  await expect(page.getByRole('button', { name: 'Reopen discussion' })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Create Comment' })).toHaveCount(0);
  await page.getByRole('link', { name: 'Discussions' }).click();
  await expect(page.getByText('Closed', { exact: true })).toBeVisible();
  await page.screenshot({ path: 'test-results-tmp.png' });
});
E
yarn -s playwright test -c pw.tmp.config.ts --workers=1 2>&1 | tail -30; git status --short | grep -v "^ M"
````
<details><summary>result, 1719 chars</summary>

````
Running 4 tests using 1 worker

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/tmp-closed.spec.ts:3:1 › tmp: close flow
[1A[2K  4 passed (40.4s)
?? e2e/tests/tmp-closed.spec.ts
?? pw.tmp.config.ts
?? src/app/routes/__tests__/confirm.test.tsx
?? src/app/routes/__tests__/former-member.test.tsx
?? src/app/routes/app/discussions/__tests__/discussion-close.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx
?? src/features/discussions/api/close-discussion.ts
?? src/features/discussions/api/reopen-discussion.ts
?? src/features/discussions/components/close-discussion.tsx
?? src/testing/mocks/handlers/__tests__/discussions-close.test.ts
?? src/testing/mocks/handlers/__tests__/former-member.test.ts
?? src/utils/__tests__/
?? test-results-tmp.png
?? ../../specgraph/nodes/api_contracts/API-CLOSE.json
?? ../../specgraph/nodes/behaviors/CLOSE-API.json
?? ../../specgraph/nodes/behaviors/CLOSE-UI.json
?? ../../specgraph/nodes/behaviors/DISC-COMMENT-COUNT.json
?? ../../specgraph/nodes/domains/DOM-CLOSED.json
?? ../../specgraph/nodes/features/CLOSED.json
?? ../../specgraph/nodes/features/MEMBERS.json
?? ../../specgraph/nodes/policies/POL-CONFIRM.json
?? ../../specgraph/nodes/policies/POL-COUNTS.json
?? ../../specgraph/nodes/policies/POL-FORMER.json
````
</details>

**28. Bash** 
````
cd /work/bulletproof-react
rm -rf apps/react-vite/pw.tmp.config.ts apps/react-vite/e2e/tests/tmp-closed.spec.ts apps/react-vite/test-results-tmp.png
python3 -I - <<'E'
import json
def add(p,t):
    p='specgraph/nodes/'+p; d=json.load(open(p)); d.setdefault('constraints',[]).append(t); json.dump(d,open(p,'w'),indent=2)
add('policies/POL-CONFIRM.json',"Publishing is every way of publishing: Publish on a draft's page and Submit in Create Discussion. Deleting a discussion, a comment or a user asks too. Decided for the owner: what the person can undo asks nothing (close and reopen, pin and unpin, editing a text again, signing out). The dialog of POL-FORM-DISCARD keeps its buttons `Discard` and `Keep editing`.")
add('behaviors/CLOSE-UI.json',"Every comment shows its date and author to everyone, whether or not the viewer may delete it, so that a closed discussion reads as a record.")
E
ursus fmt >/dev/null; ursus check --strict; ursus affected --since HEAD | sed -n '/Not edited/,/Changed or/p'
ursus context CLOSE-API CLOSE-UI DISC-COMMENT-COUNT DRAFT-PUBLISH DRAFT-SAVE --checks | head -c 5000; git status --short --ignored apps/react-vite | grep '!!'
````
<details><summary>result, 3559 chars</summary>

````
ok: 0 error(s), 0 warning(s)
Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts
  for CLOSE-API, DOM-CLOSED, API-CLOSE
  - close and reopen persist, are idempotent; refusals 401, 404 (other team, foreign draft), 403, 400 own draft
  - closed: PATCH, POST comment, DELETE comment (admin and author) answer 409 Discussion is closed and change nothing; after reopening they work
  - closed: pin, unpin and delete work; other discussions are unaffected
  - closed is in the answers and cannot be set by POST or PATCH
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-close.test.tsx
  for CLOSE-UI
  - Close then Reopen: controls disappear and come back, no dialog, no success message
  - non-admin and draft have no Close/Reopen; closed page has no Delete Comment for the comment's author either
  - Closed in the closed row only
  - a refused comment deletion leaves a page without Delete Comment
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx
  for DISC-COMMENT-COUNT
  - rows show 0 comments, 1 comment, 12 comments, 99+ comments, each counting only its own discussion
  - after a comment is created or deleted the list is fetched anew
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx
  for DRAFT-PUBLISH
  - draft page: Publish, no Create Comment
  - after Publish: no Publish button, Create Comment present, no success message, lists refetched
  - published page has no Publish button
  - Publish asks first; Cancel leaves the draft
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
  for DRAFT-SAVE
  - Save as draft creates a draft, closes the drawer, shows Draft in the row, no Pin button, no success message
  - Submit still creates a published discussion with no Draft in its row
  - Enter in the title saves a draft
  - Submit asks first; Cancel creates nothing and keeps the text
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint
  for POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks
... [1059 more characters]
````
</details>

**29. Bash** 
````
cd /work/bulletproof-react; rm -rf apps/react-vite/e2e/.auth apps/react-vite/test-results
cat > /work/handoff/worklog.md <<'E'
# Work log

(Entries written together before the commit, not at the moment each happened.)

- **ursus new domain / api_contract (minor).** Tried `--description` as for `ursus new feature`; rejected ("statement is a required property", "False schema does not allow ..."). Wanted a message naming the right flag. Used `--statement` with `--verification`.
- **Guess: what "cannot be taken back" covers (major for the owner).** The request names publishing as an example. Decided that `Submit` in Create Discussion publishes too and asks; reversible actions and text edits ask nothing.
- **Existing comment header (minor).** `comments-list.tsx` hid a comment's date and author from anyone who could not delete it; hiding Delete on closed discussions the same way would have removed all names from the record. Only the button is now conditional.
- **Seen, not changed (major).** The mocked API does not check the team on `DELETE /discussions/:id`, `DELETE /comments/:id` or `GET /comments`, and `PATCH /users/profile` accepts `role` and `teamId`. Outside this request.
- **Playwright (minor).** The global install does not match the repo's `@playwright/test`; ran it through a temporary config pointing at /opt/pw-browsers/chromium, then removed the config.
E
git add -A && git commit -q -F - <<'E'
feat: closed discussions, confirm publishing, comment counts, former members

- Admins close and reopen discussions; a closed one refuses every change to
  itself and its comments with 409 "Discussion is closed".
- Publishing (draft page and Create Discussion's Submit) asks first.
- The list shows each discussion's comment count, 99+ above 99.
- People no longer in the team are named "Former member".

Open decisions:
- Submit in Create Discussion asks before publishing; alternative: only the draft page asks (DRAFT-SAVE, POL-CONFIRM)
- Reversible actions and text edits ask nothing; "Discard changes?" keeps "Keep editing" instead of "Cancel" (POL-CONFIRM)
- A draft cannot be closed (DOM-CLOSED)
- Names of people are not part of the frozen record (DOM-CLOSED)
- 99+ applies to the app only; the API answers exact numbers (POL-COUNTS)
- authorId is left out for former members; DELETE /users answers the Former member only (POL-FORMER)
- Every comment shows date and author, also to those who cannot delete it (CLOSE-UI)
E
ursus check --strict; ursus sync --code apps/react-vite/src apps/react-vite/e2e; git status --short
````
<details><summary>result, 74 chars</summary>

````
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

All four changes are built in `apps/react-vite`, including the mocked API, and committed as one commit with the spec graph updated to match.

**What you get**
- **Closing:** admins can close and reopen a discussion, and the list shows "Closed". While it's closed, edits, new comments and comment deletions are refused with 409 `Discussion is closed`, and the page doesn't offer them. Pinning and deleting the whole discussion still work.
- **Asking first:** publishing now asks, with "Publish" and "Cancel". Deleting a discussion, comment or user already did.
- **Comment counts:** each list row shows them, up to "99+ comments". The same cap is now a rule for any number of things the app shows later.
- **People who left:** the app and API call them "Former member".

**Decisions for you to check**
- **`Submit` in Create Discussion also asks before publishing.** It publishes just as irreversibly as the button on a draft's page. If you meant only drafts, this is easy to remove.
- **What doesn't ask:** closing, reopening, pinning, editing text and signing out. The "Discard changes?" dialog keeps its "Keep editing" button.
- **Drafts can't be closed.**
- **Names aren't part of the frozen record,** so a closed discussion still changes to "Former member" when someone leaves.
- **The API still returns exact comment counts;** only the app shows "99+".
- **Comment authors and dates are now visible to everyone.** Before, they were hidden from anyone who couldn't delete the comment.

**Checks**
- **Tests, types and lint:** all 131 tests pass, and type check and lint are clean.
- **Do the tests catch breakage:** I broke 22 of the new behaviours one at a time, and a test failed each time.
- **Browser:** the existing end-to-end tests and a temporary close-and-publish run passed in Chromium. I added the new "Publish" click to the smoke test.
- **Spec graph:** `ursus check --strict` and `ursus sync` are clean.
- **Not tested:** if someone else closes a discussion while you're typing a comment or edit, you should get the error and keep your text. No test covers that.

**Existing problems in the mocked API, not fixed**
- Deleting discussions or comments and reading comments don't check which team you're in.
- Updating your profile lets you change your own `role` and `teamId`.

If the real backend is modelled on these handlers, fix these first. The work log is in `/work/handoff/worklog.md`; I wrote its entries at the end rather than as each thing happened.
