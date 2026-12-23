# 3 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git status --short; git log --oneline|head -5; ls -a . specgraph specgraph/nodes .claude/skills /opt/ursus/docs apps/react-vite /work/handoff; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 10792 chars</summary>

````
d57087b feat(react-vite): answers and reports for comments
8ae0002 feat(react-vite): activity page, muting discussions, friendlier times
bec6980 feat(react-vite): closed discussions, confirmations, comment counts, former members
17db282 feat(react-vite): discussion drafts and a guard against losing typed text
e048bf0 Initial commit
.:
.
..
.claude
.git
.github
.gitignore
.husky
AGENTS.md
LICENSE
README.md
apps
docs
package.json
specgraph

.claude/skills:
.
..
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/opt/ursus/docs:
.
..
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

/work/handoff:
.
..

apps/react-vite:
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

specgraph:
.
..
graph.json
nodes

specgraph/nodes:
.
..
api_contracts
behaviors
decisions
domains
features
policies
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken o
... [8292 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json | head -50; ls specgraph/nodes/*; cd apps/react-vite; git ls-files src e2e | grep -v stories; cat package.json
````
<details><summary>result, 14105 chars</summary>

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
specgraph/nodes/api_contracts:
API-ACT.json
API-ANSWER.json
API-CLOSE.json
API-DISC-LIST.json
API-DISC-PIN.json
API-DRAFT.json
API-MUTE.json
API-REPORT.json

specgraph/nodes/behaviors:
ACT-API.json
ACT-UI.json
ANSWER-API.json
ANSWER-UI.json
CLOSE-API.json
CLOSE-UI.json
DISC-API-LIST.json
DISC-API-PIN.json
DISC-API-WRITE.json
DISC-COUNT.json
DISC-EMPTY.json
DISC-FRESH.json
DISC-LINK-LOGIN.json
DISC-LINKS.json
DISC-PIN-UI.json
DISC-SEARCH.json
DISC-SORT.json
DRAFT-API.json
DRAFT-SIGNOUT.json
DRAFT-UI.json
FORM-DISCARD.json
FORM-MOCK-STAY.json
FORMER-API.json
FORMER-UI.json
MUTE-API.json
MUTE-UI.json
REPORT-API.json
REPORT-PAGE.json
REPORT-UI.json

specgraph/nodes/decisions:
DEC-DISC-URL.json

specgraph/nodes/domains:
DOM-ACT.json
DOM-ANSWER.json
DOM-CLOSED.json
DOM-DISC-LIST.json
DOM-DISC-PIN.json
DOM-DRAFT.json
DOM-FORMER.json
DOM-MUTE.json
DOM-REPORT.json

specgraph/nodes/features:
ACT.json
ANSWER.json
CLOSE.json
DISC.json
DRAFT.json
FORM.json
MEMBER.json
REPORT.json

specgraph/nodes/policies:
POL-ACTIVITY.json
POL-CONFIRM.json
POL-COUNT.json
POL-DISC-CODE.json
POL-MUTE.json
POL-NOTIFY.json
POL-TIME.json
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests
... [11605 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in features/{ACT,DISC,MEMBER,CLOSE,ANSWER,DRAFT,MUTE,FORM}.json policies/* domains/DOM-{ACT,ANSWER,CLOSED,DRAFT,FORMER,MUTE}.json api_contracts/API-ACT.json behaviors/ACT-*.json; do echo "== $f"; cat $f; done; for c in ursus; do ursus --help; done
````
<details><summary>result, 25021 chars</summary>

````
== features/ACT.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ACT",
  "type": "feature",
  "title": "Activity and muting",
  "description": "What happened in the team's discussions on one page of apps/react-vite, and muting a discussion, including the mocked API.",
  "links": {
    "contains": [
      "DOM-ACT",
      "API-ACT",
      "ACT-API",
      "ACT-UI",
      "DOM-MUTE",
      "API-MUTE",
      "MUTE-API",
      "MUTE-UI"
    ]
  }
}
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
      "DEC-DISC-URL",
      "DISC-COUNT"
    ]
  }
}
== features/MEMBER.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MEMBER",
  "type": "feature",
  "title": "People who left the team",
  "description": "How apps/react-vite and its mocked API name people who are no longer in the team.",
  "links": {
    "contains": [
      "DOM-FORMER",
      "FORMER-API",
      "FORMER-UI"
    ]
  }
}
== features/CLOSE.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "CLOSE",
  "type": "feature",
  "title": "Closed discussions",
  "description": "Keeping a discussion of apps/react-vite as the record of what was agreed, including the mocked API.",
  "links": {
    "contains": [
      "DOM-CLOSED",
      "API-CLOSE",
      "CLOSE-API",
      "CLOSE-UI"
    ]
  }
}
== features/ANSWER.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ANSWER",
  "type": "feature",
  "title": "Answered questions",
  "description": "Marking a comment of apps/react-vite as the answer of its discussion, including the mocked API.",
  "links": {
    "contains": [
      "DOM-ANSWER",
      "API-ANSWER",
      "ANSWER-API",
      "ANSWER-UI"
    ]
  }
}
== features/DRAFT.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DRAFT",
  "type": "feature",
  "title": 
... [22521 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/dashboard.tsx app/router.tsx features/activity/*/* testing/mocks/handlers/activity.ts testing/mocks/handlers/comments.ts testing/mocks/handlers/index.ts testing/mocks/db.ts testing/mocks/utils.ts
````
<details><summary>result, 25948 chars</summary>

````
import { ContentLayout } from '@/components/layouts';
import { useUser } from '@/lib/auth';
import { ROLES } from '@/lib/authorization';

const DashboardRoute = () => {
  const user = useUser();
  return (
    <ContentLayout title="Dashboard">
      <h1 className="text-xl">
        Welcome <b>{`${user.data?.firstName} ${user.data?.lastName}`}</b>
      </h1>
      <h4 className="my-3">
        Your role is : <b>{user.data?.role}</b>
      </h4>
      <p className="font-medium">In this application you can:</p>
      {user.data?.role === ROLES.USER && (
        <ul className="my-4 list-inside list-disc">
          <li>Create comments in discussions</li>
          <li>Delete own comments</li>
        </ul>
      )}
      {user.data?.role === ROLES.ADMIN && (
        <ul className="my-4 list-inside list-disc">
          <li>Create discussions</li>
          <li>Edit discussions</li>
          <li>Delete discussions</li>
          <li>Comment on discussions</li>
          <li>Delete all comments</li>
        </ul>
      )}
    </ContentLayout>
  );
};

export default DashboardRoute;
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
            import('
... [23448 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/api/*.ts features/comments/components/create-comment.tsx features/comments/components/comments.tsx components/ui/form/{form,discard-changes-guard,textarea}.tsx components/ui/form/form-dirty-context.ts components/ui/time/time.tsx utils/format.ts
````
<details><summary>result, 18343 chars</summary>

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
      // the comment counts of the lists
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onSuccess?.(...args);
    },
    // refused, e.g. because the discussion was closed meanwhile: show how it is
    onError: () => {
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
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      // the comment counts of the lists
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      on
... [15843 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/discussions.ts testing/mocks/handlers/users.ts testing/test-utils.tsx testing/data-generators.ts app/routes/app/__tests__/activity.test.tsx lib/api-client.ts lib/react-query.ts; cat ../e2e/tests/smoke.spec.ts
````
<details><summary>result, 2219 chars</summary>

````
<persisted-output>
Output too large (30.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/dcba0df6-42a4-4fca-b947-180e2ead81a6/tool-results/bhgr82lc8.txt

Preview (first 2KB):
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  findVisibleDiscussion,
  toDiscussionAnswer,
  recordActivity,
  parsePage,
  DISCUSSION_CLOSED,
} from '../utils';

type DiscussionBody = {
  title: string;
  body: string;
  draft?: boolean;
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

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

const discussionNotFound = () =>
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
    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return discussionNotFound();
    }
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; sed -n 80,400p testing/mocks/handlers/discussions.ts
````
<details><summary>result, 9294 chars</summary>

````
    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return discussionNotFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {
      return HttpResponse.json(toDiscussionAnswer(discussion, user));
    }
    if (
      pinned &&
      db.discussion.count({
        where: {
          teamId: {
            equals: user.teamId,
          },
          pinned: {
            equals: true,
          },
        },
      }) >= MAX_PINNED
    ) {
      return HttpResponse.json(
        { message: `You can pin at most ${MAX_PINNED} discussions` },
        { status: 400 },
      );
    }
    const result = db.discussion.update({ where, data: { pinned } });
    await persistDb('discussion');
    await recordActivity(
      pinned ? 'discussion_pinned' : 'discussion_unpinned',
      result!,
      user.id,
    );
    return HttpResponse.json(toDiscussionAnswer(result!, user));
  } catch (error: any) {
    return HttpResponse.json(
      { message: error?.message || 'Server Error' },
      { status: 500 },
    );
  }
};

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
    if (user?.role !== 'ADMIN') {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return discussionNotFound();
    }
    // a draft has no comments yet, so there is nothing agreed to keep
    if (closed && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot close a draft' },
        { status: 400 },
      );
    }
    if (discussion.closed === closed) {
      return HttpResponse.json(toDiscussionAnswer(discussion, user));
    }
    const result = db.discussion.update({
      where: { id: { equals: discussionId } },
      data: { closed },
    });
    await persistDb('discussion');
    await recordActivity(
      closed ? 'discussion_closed' : 'discussion_reopened',
      result!,
      user.id,
    );
    return HttpResponse.json(toDiscussionAnswer(result!, user));
  } catch (error: any) {
    return HttpResponse.json(
   
... [6794 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/users.ts testing/test-utils.tsx testing/setup-tests.ts testing/data-generators.ts
````
<details><summary>result, 7982 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
  formerMember,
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
      // they are not in the team any more, so only as much is said about them
      return HttpResponse.json(result && formerMember());
    } catch (error: any) {
      return HttpResponse.json(
        { message: err
... [5482 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/__tests__/activity.test.tsx lib/api-client.ts lib/react-query.ts app/routes/app/discussions/discussion.tsx features/users/api/delete-user.ts features/discussions/api/publish-discussion.ts features/discussions/api/mute-discussion.ts components/layouts/content-layout.tsx; cat ../e2e/tests/smoke.spec.ts
````
<details><summary>result, 16198 chars</summary>

````
import { AppProvider } from '@/app/provider';
import { AppRouter } from '@/app/router';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
  renderApp,
  rtlRender,
  screen,
  userEvent,
  within,
} from '@/testing/test-utils';

import { default as ActivityRoute } from '../activity';
import { default as DiscussionRoute } from '../discussions/discussion';

// under Vitest `react-router/dom` would load a second copy of the router
vi.mock('react-router/dom', () => import('react-router'));

const setUp = async (role = 'USER') => {
  const user = await createUser({ role, firstName: 'Ann', lastName: 'Lee' });
  const { id } = await createDiscussion({
    teamId: user.teamId,
    authorId: user.id,
    title: 'Summer party',
  });
  const note = (type: string, createdAt = Date.now()) =>
    db.activity.create({
      type,
      actorId: user.id,
      discussionId: id,
      createdAt,
    });
  return { user, id, note };
};

const render = (user: object, url = '/app/activity') =>
  renderApp(<ActivityRoute />, {
    user,
    path: '/app/activity',
    url,
    routes: [
      { path: '/app/discussions/:discussionId', element: <DiscussionRoute /> },
    ],
  });

const rows = async () =>
  within(await screen.findByRole('list', { name: 'Activity' })).getAllByRole(
    'listitem',
  );

test('each entry says who did what where and when, with a link', async () => {
  const { user, id, note } = await setUp();
  const at = new Date(2026, 2, 3, 14, 5).getTime();
  [
    'discussion_created',
    'discussion_edited',
    'comment_added',
    'comment_deleted',
    'discussion_closed',
    'discussion_reopened',
    'discussion_pinned',
    'discussion_unpinned',
    'answer_marked',
    'answer_unmarked',
  ].forEach((type, i) => note(type, at + i));

  await render(user);

  expect((await rows()).map((row) => row.textContent)).toEqual(
    [
      'unmarked the answer in',
      'marked an answer in',
      'unpinned',
      'pinned',
      'reopened',
      'closed',
      'deleted a comment on',
      'commented on',
      'edited',
      'created',
    ].map((action) => `Ann Lee ${action} Summer party3 Mar 2026, 14:05`),
  );
  expect(
    screen.getAllByRole('link', { name: 'Summer party' })[0],
  ).toHaveAttribute('href', `/app/discussions/${id}`);
});

test('pages of 20, and a page past the end shows the last', async () => {
  const { user, note } = await setUp();
  for (let i = 0; i < 25; i++) note('comment_add
... [13698 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; cat behaviors/{FORM-DISCARD,FORM-MOCK-STAY,DISC-FRESH,DISC-COUNT,CLOSE-UI,MUTE-API,DRAFT-SIGNOUT}.json api_contracts/API-CLOSE.json
````
<details><summary>result, 9998 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "FORM-DISCARD",
  "type": "behavior",
  "title": "Closing a written-in form asks first",
  "expectation": "When somebody closes a form in which they have written or changed something, a dialog `Discard changes?` with `Discard` and `Keep editing` asks first; an unchanged or sent form closes at once.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx src/app/routes/app/discussions/__tests__/discussions-forms.test.tsx",
      "asserts": [
        "Close button, X, Escape and click outside ask `Discard changes?` when something was changed; Keep editing keeps the text, Discard closes",
        "each closes at once without changes, also after a change was taken back and after reopening",
        "Escape in the question keeps editing",
        "a sent form closes without a question, a failed one still asks",
        "fields are locked while sending",
        "going back asks and leaves only after Discard",
        "reload or closing the tab is warned about only while there is input to lose",
        "Create Discussion, Update Discussion, Create Comment and Update Profile all behave so"
      ]
    }
  ],
  "constraints": [
    "Every form that can be closed is a `Form` inside `FormDrawer`, which does this for it; a new one passes `isDone` and `isSending`. Changed means different from the values the form opened with.",
    "Leaving the page (Back, or any change of path) counts as closing. Decided for the owner: reload and tab close show the browser's own warning, as browsers allow no other.",
    "Decided for the owner: fields are locked while the form is being sent, so that nothing is typed that would vanish when it closes. Closing while sending still asks.",
    "FormDrawer needs a data router (the app, the tests and the Storybook decorator provide one)."
  ]
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "FORM-MOCK-STAY",
  "type": "behavior",
  "title": "Staying on the page keeps the API mock on",
  "expectation": "When the user answers the browser warning by staying, requests are still answered by the API mock and do not reach the real address.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/__tests__/enable-mocking.test.ts",
      "asserts": [
        "what starting the mock registers for beforeunload runs on pagehide on
... [7498 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form-drawer,index,field-wrapper}.ts*; sed -n 400,520p testing/mocks/handlers/discussions.ts; cat types/api.ts | tail -40; cat /opt/ursus/docs/node-types.md | sed -n 1,80p; ursus new --help
````
<details><summary>result, 12004 chars</summary>

````
import * as React from 'react';

import { useDisclosure } from '@/hooks/use-disclosure';

import { Button } from '../button';
import {
  Drawer,
  DrawerClose,
  DrawerContent,
  DrawerFooter,
  DrawerHeader,
  DrawerTrigger,
  DrawerTitle,
} from '../drawer';

import { DiscardChangesGuard } from './discard-changes-guard';
import { FormDirtyContext } from './form-dirty-context';

type FormDrawerProps = {
  isDone: boolean;
  // fields are locked meanwhile: what is typed now would not be sent
  isSending?: boolean;
  triggerButton: React.ReactElement;
  submitButton: React.ReactElement;
  title: string;
  children: React.ReactNode;
  // false once the action is no longer possible: an open form stays, so that
  // nothing typed is lost, but it cannot be opened again
  isOffered?: boolean;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  isSending = false,
  triggerButton,
  submitButton,
  isOffered = true,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();

  const [isDirty, setIsDirty] = React.useState(false);
  const [isAsking, setIsAsking] = React.useState(false);

  const closeNow = React.useCallback(() => {
    setIsAsking(false);
    close();
  }, [close]);

  React.useEffect(() => {
    if (isDone) {
      closeNow();
    }
  }, [isDone, closeNow]);

  if (!isOffered && !isOpen) return null;

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          // Close button, X, Escape and click outside all end up here
          if (isDirty) {
            setIsAsking(true);
          } else {
            closeNow();
          }
        } else {
          open();
        }
      }}
    >
      <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>
      <DrawerContent className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]">
        <div className="flex flex-col">
          <DrawerHeader>
            <DrawerTitle>{title}</DrawerTitle>
          </DrawerHeader>
          <FormDirtyContext.Provider value={setIsDirty}>
            <fieldset disabled={isSending}>{children}</fieldset>
          </FormDirtyContext.Provider>
        </div>
        <DrawerFooter>
          <DrawerClose asChild>
            <Button variant="outline" type="submit">
              Close
            </Button>
          </DrawerClose>
          {submitButton}
        </DrawerFooter>
        {isOpen && isDirty && (
          <DiscardChangesGuard
            isAsking={isAsking}
       
... [9504 more characters]
````
</details>

I've read the spec graph and the code. Now I'm writing the mocked `GET /home`, then the UI, tests and graph nodes.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat > testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import { findAuthor, findMutedIds, networkDelay, requireAuth } from '../utils';

const NEWS_SIZE = 5;
const NEWS_AGE = 7 * 24 * 60 * 60 * 1000;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      // published ones only, so that every member gets the same numbers
      const discussions = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user?.teamId } } })
          .filter((discussion) => !discussion.draft)
          .map((discussion) => [discussion.id, discussion]),
      );
      // a deleted discussion leaves its comments behind
      const comments = db.comment
        .getAll()
        .filter((comment) => discussions.has(comment.discussionId));
      const answered = new Set(
        comments
          .filter((comment) => comment.isAnswer)
          .map((comment) => comment.discussionId),
      );

      const muted = findMutedIds(user?.id);
      const since = Date.now() - NEWS_AGE;
      const listed = new Set<string>();
      const news = comments
        .filter(
          (comment) =>
            comment.authorId !== user?.id &&
            comment.createdAt >= since &&
            !muted.has(comment.discussionId),
        )
        // reversed first: of two made in the same millisecond the later leads
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt)
        // the newest of each discussion
        .filter(({ discussionId }) => {
          if (listed.has(discussionId)) return false;
          listed.add(discussionId);
          return true;
        })
        .slice(0, NEWS_SIZE)
        .map(({ discussionId, authorId, createdAt }) => {
          const { title, closed } = discussions.get(discussionId)!;
          const { firstName, lastName } = findAuthor(authorId, user?.teamId);
          return {
            discussionId,
            title,
            closed,
            lastCommentBy: `${firstName} ${lastName}`,
            lastCommentAt: createdAt,
          };
        });

      return HttpResponse.json({
        news,
        numbers: {
          discussions: discussions.size,
          openQuestions: discussions.size - answered.size,
          comments: comments.length,
          members: db.user.count({
            where: { teamId: { equals: user?.teamId } },
          }),
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),
];
EOF
sed -i "s#^import { discussionsHandlers } from './discussions';#&\nimport { homeHandlers } fro
... [21669 more characters]
````
<details><summary>result (error), 5061 chars</summary>

````
Exit code 1
   ✓ an admin who did not start it can mark 660ms
   ✓ other members see the answer and its author but no buttons 660ms
   ✓ a closed discussion offers no marking 651ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-links.test.tsx  (3 tests) 2041ms
   ✓ opens a shared address and keeps q and sort while paging 891ms
   ✓ links to page 1 without a query when everything is default 734ms
   ✓ the route loader requests what the address says 413ms
 ✓ src/testing/mocks/handlers/__tests__/former-member.test.ts  (3 tests) 3342ms
   ✓ a removed member is named Former member and nothing else is said 2929ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx  (3 tests) 4230ms
   ✓ an admin pins and unpins a discussion 1721ms
   ✓ a fourth pin is refused with one message 2069ms
   ✓ a user sees Pinned but cannot pin or unpin 438ms
 ✓ src/app/routes/app/discussions/__tests__/discussions.test.tsx  (1 test) 1813ms
   ✓ should create, render and delete discussions 1811ms
 ✓ src/lib/__tests__/authorization.test.tsx  (4 tests) 927ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 106ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 648ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2574ms
   ✓ offers to clear a search without matches and keeps the sort 830ms
   ✓ does not show the message while the results load 652ms
   ✓ shows the plain empty state without a search 431ms
   ✓ does not show the message on a page past the end of the matches 659ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-forms.test.tsx  (4 tests) 2465ms
   ✓ 'Create Discussion' closes at once when unchanged and asks when written in 631ms
   ✓ 'Update Discussion' closes at once when unchanged and asks when written in 774ms
   ✓ 'Create Comment' closes at once when unchanged and asks when written in 754ms
   ✓ 'Update Profile' closes at once when unchanged and asks when written in 304ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 90ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 87ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 1905ms
   ✓ orders the list by the chosen option and writes it to the address 1475ms
   ✓ labels the select from beside it 428ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 469ms
 ✓ src/app/routes/app/__tests__/times.test.tsx  (3 tests) 1618ms
   ✓ the discussion list shows t
... [2561 more characters]
````
</details>

All 196 tests and the type check pass. Next: fixing the three lint findings, then writing the graph nodes.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
f=src/app/routes/app/__tests__/home.test.tsx
sed -i 's/const result = await renderApp/const view = await renderApp/; s/  return result;$/  return view;/' $f
python3 - <<'EOF'
p='src/app/routes/app/__tests__/home.test.tsx'
s=open(p).read()
s=s.replace("""  await waitFor(() =>
    expect(screen.getByText('Nothing new')).toBeInTheDocument(),
  );
""","""  expect(await screen.findByText('Nothing new')).toBeInTheDocument();
""").replace("  waitFor,\n","")
open(p,'w').write(s)
EOF
npx prettier --write $f src/testing/mocks/handlers/__tests__/home.test.ts >/dev/null; yarn -s lint && yarn -s check-types && echo OK
cd ../..
N='cd apps/react-vite && yarn vitest run'
H="$N src/testing/mocks/handlers/__tests__/home.test.ts"
U="$N src/app/routes/app/__tests__/home.test.tsx"
ursus new feature HOME --title "Home page" --description "What is going on in the team, on the page behind Dashboard (/app) of apps/react-vite, including the mocked API."
ursus new api_contract API-HOME --parent HOME --title "GET /home: news and team numbers" \
 --statement "GET {API_URL}/home. 200 body: \`{ news: { discussionId, title, closed, lastCommentBy, lastCommentAt }[], numbers: { discussions, openQuestions, comments, members } }\`, about the caller's team only; 401 when signed out. news holds at most 5 discussions in which somebody other than the caller wrote a comment within the last 7 days (7 times 24 hours before the request), ordered by the newest such comment, newest first. lastCommentBy (first and last name, \`Former member\`, DOM-FORMER) and lastCommentAt are of that comment: the caller's own comments neither list a discussion, move it nor are named. Muted discussions are not in news (POL-MUTE). closed is that of the discussion (DOM-CLOSED). numbers are exact and count the published discussions of the team (no drafts, the caller's own included), those of them without an answer (openQuestions, closed ones included), their comments, and the people in the team; muting changes none of them. Decided for the owner: what lastCommentBy means, the closed field, and what the numbers count." \
 --verification "$H" --assert "the fields, 5 newest first, one per discussion" --assert "own, older than 7 days, muted and other teams' comments are not news; former member" --assert "the four numbers: no drafts, no other team, closed unanswered is open, muted counted" --assert "401 signed out"
ursus new behavior HOME-API --parent HOME --title "The mocked API reports what is going on" --expectation "When a signed-in client asks for the home page data, the mocked API answers as API-HOME says." --verification "$H" --assert "news and numbers as API-HOME says"
ursus new behavior HOME-NEWS --parent HOME --title "The home page shows news" --expectation "When anybody signed in opens /app, under the heading \`News\` they see the discussions of API-HOME's news, each with its title as a link to it and who wrote last and when, or \`Nothing new\` if there are none."
... [4036 more characters]
````
<details><summary>result, 16800 chars</summary>

````
OK
created nodes/features/HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-NEWS.json
created nodes/behaviors/HOME-NUMBERS.json
created nodes/behaviors/HOME-REPLY.json
linked
linked
linked
linked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
[redundant_edge] DRAFT-API: DRAFT-API depends_on DISC-API-LIST is implied via DISC-API-PIN
[redundant_edge] ANSWER-API: ANSWER-API depends_on CLOSE-API is implied via ACT-API
2 finding(s)
components: 1 (largest 68 node(s))
Changed: POL-DISC-CODE, DOM-DRAFT, FORM-DISCARD, POL-NOTIFY, DOM-CLOSED, POL-CONFIRM, POL-COUNT, DOM-FORMER, POL-ACTIVITY, POL-MUTE, POL-TIME, HOME, API-HOME, HOME-API, HOME-NEWS, HOME-NUMBERS, HOME-REPLY

Not edited, but built on a change. Read each one:
API-DRAFT	Draft fields and publish endpoint	via DOM-DRAFT
DRAFT-API	The mocked API keeps drafts private to their author	via DOM-DRAFT
API-CLOSE	Close and reopen endpoints, and what a closed discussion refuses	via DOM-CLOSED
CLOSE-API	The mocked API keeps a closed discussion unchanged	via DOM-CLOSED
FORMER-API	Answers name former members without anything else	via DOM-FORMER

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions for apps/react-vite	binds DISC, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, DRAFT, FORM, API-DRAFT, DRAFT-API, DRAFT-UI, DRAFT-SIGNOUT, FORM-MOCK-STAY, CLOSE, API-CLOSE, CLOSE-API, CLOSE-UI, DISC-COUNT, MEMBER, FORMER-API, FORMER-UI, ACT, DOM-ACT, API-ACT, ACT-API, ACT-UI, DOM-MUTE, API-MUTE, MUTE-API, MUTE-UI, ANSWER, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, REPORT, DOM-REPORT, API-REPORT, REPORT-API, REPORT-UI, REPORT-PAGE
DOM-DRAFT	Draft discussion	binds API-DISC-LIST, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, DRAFT-UI, DRAFT-SIGNOUT, ACT-API, MUTE-API
POL-NOTIFY	No new success notifications	binds DISC, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, DRAFT, FORM, API-DRAFT, DRAFT-API, DRAFT-UI, DRAFT-SIGNOUT, FORM-MOCK-STAY, CLOSE, API-CLOSE, CLOSE-API, CLOSE-UI, DISC-COUNT, MEMBER, FORMER-API, FOR
... [14300 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
p='src/app/routes/app/__tests__/home.test.tsx'
s=open(p).read()
s=s.replace("""test('leaving the page asks""","""test('an empty reply is refused, and fields are locked while sending', async () => {
  const { user } = await setUp();
  await render(user);
  await openReply('Summer party');

  await click('Send');
  expect(await screen.findByText('Required')).toBeInTheDocument();

  await userEvent.type(reply()!, 'Hm');
  await click('Send');
  await waitFor(() => expect(reply()).toBeDisabled());
  await click('Cancel');
  expect(question()).toBeInTheDocument();
  await click('Keep editing');
  expect(await screen.findByText('2 comments')).toBeInTheDocument();
});

test('leaving the page asks""")
s=s.replace("  userEvent,\n  within,","  userEvent,\n  waitFor,\n  within,")
open(p,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/home.test.tsx >/dev/null
cat > /tmp/mutate.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/home.ts'; N='src/features/home/components/news-list.tsx'
R='src/features/comments/components/reply-form.tsx'; T='src/features/home/components/team-numbers.tsx'
C='src/features/comments/api/create-comment.ts'; G='src/features/home/api/get-home.ts'
HT='src/testing/mocks/handlers/__tests__/home.test.ts'; UT='src/app/routes/app/__tests__/home.test.tsx'
M=[
(H,'NEWS_SIZE = 5','NEWS_SIZE = 6',HT),(H,'7 * 24','8 * 24',HT),(H,'7 * 24','6 * 24',HT),
(H,'comment.authorId !== user?.id &&','',HT),(H,'!muted.has(comment.discussionId),','true,',HT),
(H,'b.createdAt - a.createdAt','a.createdAt - b.createdAt',HT),(H,'if (listed.has(discussionId)) return false;','',HT),
(H,'.filter((discussion) => !discussion.draft)','',HT),(H,'discussions.has(comment.discussionId)','true',HT),
(H,'.filter((comment) => comment.isAnswer)','',HT),(H,'where: { teamId: { equals: user?.teamId } },\n          }),','}),',HT),
(H,'findMany({ where: { teamId: { equals: user?.teamId } } })','getAll()',HT),(H,'if (error) {','if (false) {',HT),
(N,'getHref(item.discussionId)','getHref("x")',UT),(N,'{item.lastCommentBy}, ','',UT),(N,'Nothing new','Nothing',UT),
(N,'if (hasInput) {','if (false) {',UT),(N,'isDirty || isSending','isDirty',UT),(N,'isDirty || isSending','isSending',UT),
(N,'[...news, replyingTo]','news',UT),(N,'{item.closed ? (','{false ? (',UT),
(R,'<fieldset disabled={isPending}>','<fieldset>',UT),(R,'{ onSuccess: onSent }','{}',UT),
(R,"addNotification({ type: 'success', title: 'Comment Created' });",'',UT),
(C,"""      // the numbers of the home page
      queryClient.invalidateQueries({ queryKey: ['home'] });""",'',UT),
(C,"""      queryClient.invalidateQueries({ queryKey: ['home'] });
    },
    ...restConfig""","""    },
    ...restConfig""",UT),
(G,'gcTime: 0,','',UT),
(T,"formatCount(numbers.discussions, 'discussion')",'`${numbers.discussions} discussions`',UT),
(T,"'open question'","'question'",UT),
]
for f,a,b,t in M:
    s=open(f).read(); assert a in s,(f,a)
    open
... [313 more characters]
````
<details><summary>result, 3101 chars</summary>

````
caught  home.ts 'NEWS_SIZE = 5' -> 'NEWS_SIZE = 6'
caught  home.ts '7 * 24' -> '8 * 24'
caught  home.ts '7 * 24' -> '6 * 24'
caught  home.ts 'comment.authorId !== user?.id &&' -> ''
caught  home.ts '!muted.has(comment.discussionId),' -> 'true,'
caught  home.ts 'b.createdAt - a.createdAt' -> 'a.createdAt - b.createdAt'
caught  home.ts 'if (listed.has(discussionId)) return false;' -> ''
caught  home.ts '.filter((discussion) => !discussion.draft)' -> ''
caught  home.ts 'discussions.has(comment.discussionId)' -> 'true'
caught  home.ts '.filter((comment) => comment.isAnswer)' -> ''
caught  home.ts 'where: { teamId: { equals: user?.teamId } },\n     ' -> '}),'
caught  home.ts 'findMany({ where: { teamId: { equals: user?.teamId' -> 'getAll()'
caught  home.ts 'if (error) {' -> 'if (false) {'
caught  news-list.tsx 'getHref(item.discussionId)' -> 'getHref("x")'
caught  news-list.tsx '{item.lastCommentBy}, ' -> ''
caught  news-list.tsx 'Nothing new' -> 'Nothing'
caught  news-list.tsx 'if (hasInput) {' -> 'if (false) {'
SURVIVED news-list.tsx 'isDirty || isSending' -> 'isDirty'
caught  news-list.tsx 'isDirty || isSending' -> 'isSending'
caught  news-list.tsx '[...news, replyingTo]' -> 'news'
caught  news-list.tsx '{item.closed ? (' -> '{false ? ('
caught  reply-form.tsx '<fieldset disabled={isPending}>' -> '<fieldset>'
caught  reply-form.tsx '{ onSuccess: onSent }' -> '{}'
caught  reply-form.tsx "addNotification({ type: 'success', title: 'Comment" -> ''
caught  create-comment.ts '      // the numbers of the home page\n      queryC' -> ''
caught  create-comment.ts "      queryClient.invalidateQueries({ queryKey: ['" -> '    },\n    ...restConfig'
caught  get-home.ts 'gcTime: 0,' -> ''
caught  team-numbers.tsx "formatCount(numbers.discussions, 'discussion')" -> '`${numbers.discussions} discus'
caught  team-numbers.tsx "'open question'" -> "'question'"
 M src/app/routes/app/dashboard.tsx
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/behaviors/FORM-DISCARD.json
 M ../../specgraph/nodes/domains/DOM-CLOSED.json
 M ../../specgraph/nodes/domains/DOM-DRAFT.json
 M ../../specgraph/nodes/domains/DOM-FORMER.json
 M ../../specgraph/nodes/policies/POL-ACTIVITY.json
 M ../../specgraph/nodes/policies/POL-CONFIRM.json
 M ../../specgraph/nodes/policies/POL-COUNT.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
 M ../../specgraph/nodes/policies/POL-MUTE.json
 M ../
... [601 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
def sub(p,a,b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
N='src/features/home/components/news-list.tsx'
sub(N,"  onSendingChange: (isSending: boolean) => void;\n","")
sub(N,"  const [isSending, setIsSending] = React.useState(false);\n","")
sub(N,"  const hasInput = isDirty || isSending;\n\n","")
sub(N,"    if (hasInput) {","    // also while sending: what was typed stays in the form until it is sent\n    if (isDirty) {")
sub(N,"                    onSendingChange: setIsSending,\n","")
sub(N,"{replyingTo && hasInput && (","{replyingTo && isDirty && (")
R='src/features/comments/components/reply-form.tsx'
sub(R,"  onSendingChange: (isSending: boolean) => void;\n","")
sub(R,"  onSendingChange,\n","")
sub(R,"""
  React.useEffect(() => {
    onSendingChange(isPending);
    return () => onSendingChange(false);
  }, [isPending, onSendingChange]);
""","")
sub(R,"import * as React from 'react';\n\n","")
EOF
npx prettier --write src/features/home/components/news-list.tsx src/features/comments/components/reply-form.tsx >/dev/null
yarn vitest run 2>&1 | grep -E "Test Files|Tests |✗|×|FAIL"; yarn -s check-types && echo TYPES OK; yarn -s lint && echo LINT OK; yarn build 2>&1 | tail -3; git status --short --ignored . | grep '!!'; cat playwright.config.ts .env; ls e2e; cat mock-server.ts | head -20
````
<details><summary>result, 2357 chars</summary>

````
 Test Files  44 passed (44)
      Tests  197 passed (197)
TYPES OK
LINT OK
dist/assets/index-pVyWG2Va.js                496.30 kB │ gzip: 159.20 kB
✓ built in 4.34s
Done in 8.07s.
!! .env
!! dist/
!! node_modules/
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
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=truetests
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
````
</details>

Unit tests, types, lint and build pass. Next I'll run the e2e tests and take a screenshot of the real page with seeded data.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  outputDir: '/tmp/pw-out',
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
};
EOF
ls e2e/.auth 2>/dev/null; timeout 200 yarn playwright test -c pw.tmp.config.ts 2>&1 | tail -30
cat > shot.tmp.mjs <<'EOF'
import { chromium } from '@playwright/test';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const p = await b.newPage({ viewport: { width: 1200, height: 850 } });
const errors = [];
p.on('pageerror', (e) => errors.push(e.message));
await p.goto('http://localhost:3000/');
await p.evaluate(() => {
  const now = Date.now();
  const user = (id, firstName) => ({ id, firstName, lastName: 'Lee', email: id + '@x.io', password: '1', teamId: 't', role: 'ADMIN', bio: '', createdAt: 1 });
  localStorage.setItem('msw-db', JSON.stringify({
    user: [user('me', 'Me'), user('ann', 'Ann')],
    discussion: ['Summer party', 'Office plants'].map((title, i) => ({ id: 'd' + i, title, body: 'b', authorId: 'ann', teamId: 't', pinned: false, draft: false, closed: i === 1, createdAt: 1 })),
    comment: [0, 1].map((i) => ({ id: 'c' + i, body: 'hi', authorId: 'ann', discussionId: 'd' + i, isAnswer: false, createdAt: now - i * 3600000 })),
  }));
  document.cookie = 'bulletproof_react_app_token=' + btoa(JSON.stringify({ id: 'me' })) + '; path=/';
});
await p.goto('http://localhost:3000/app');
await p.getByRole('button', { name: 'Reply' }).click();
await p.getByLabel('Your reply').fill('Count me in');
await p.screenshot({ path: '/tmp/home.png' });
await p.getByRole('button', { name: 'Send' }).click();
await p.getByText('3 comments').waitFor();
console.log('sent; errors:', errors);
await b.close();
EOF
(yarn dev --port 3000 >/tmp/dev.log 2>&1 &) ; sleep 5; timeout 60 node shot.tmp.mjs; pkill -f "vite --port 3000"; rm shot.tmp.mjs pw.tmp.config.ts; rm -rf e2e/.auth playwright-report test-results; git status --short
````
<details><summary>result, 1879 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (23.5s)
Done in 24.13s.
sent; errors: []
 M src/app/routes/app/dashboard.tsx
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/behaviors/FORM-DISCARD.json
 M ../../specgraph/nodes/domains/DOM-CLOSED.json
 M ../../specgraph/nodes/domains/DOM-DRAFT.json
 M ../../specgraph/nodes/domains/DOM-FORMER.json
 M ../../specgraph/nodes/policies/POL-ACTIVITY.json
 M ../../specgraph/nodes/policies/POL-CONFIRM.json
 M ../../specgraph/nodes/policies/POL-COUNT.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
 M ../../specgraph/nodes/policies/POL-MUTE.json
 M ../../specgraph/nodes/policies/POL-NOTIFY.json
 M ../../specgraph/nodes/policies/POL-TIME.json
?? src/app/routes/app/__tests__/home.test.tsx
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-NEWS.json
?? ../../specgraph/nodes/behaviors/HOME-NUMBERS.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/features/HOME.json
````
</details>

**17. Read** 
````
{
 "file_path": "/tmp/home.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**18. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log: home page

- **Guess (major):** "who wrote last" could mean the last writer, the reader included. Wanted a definition. Chose the newest comment by somebody else (API-HOME).
- **Request against graph (major):** "each has a button Reply", but a closed discussion takes no comments (DOM-CLOSED). Kept it in the news, showed `Closed` instead of the button, and added `closed` to the `GET /home` item, a field the request does not list.
- **Guess (minor):** what "discussions" and "open questions" count (drafts, closed, muted). Chose published only, closed unanswered counts as open, muted counts.
- **Graph out of date for a new case (minor):** FORM-DISCARD said every closable form sits in `FormDrawer`. An inline form cannot, so the news list repeats its guard logic, and I reworded the constraint.
- **Code limit (minor):** the router supports one navigation blocker, so only one reply form is open at a time.
- **Graph friction (minor):** a new feature has to be added by hand to the `constrains` list of all 7 global policies. `ursus new feature` did not point this out.
- **Tool noise (minor):** after that edit, `ursus affected --since HEAD` printed every bound node id once per policy, a long wall that hid the few entries worth reading.
EOF
cd /work/bulletproof-react && ursus fmt --check; ursus check --strict && git add -A && git commit -qm "feat(react-vite): news and team numbers on the home page

GET /home in the mocked API; /app shows the five latest discussions others
commented on, with an inline reply, and the team in numbers.

Open decisions:
- lastCommentBy is the newest comment by somebody else, not the caller's own (API-HOME)
- closed discussions stay in the news, marked Closed without Reply; the API item has \`closed\` (API-HOME, HOME-NEWS)
- numbers count published discussions only; closed unanswered ones are open; muted ones count (API-HOME)
- muted discussions are not news (API-HOME, POL-MUTE)
- seven days means 7 x 24 hours (API-HOME)
- one reply form open at a time, with the discard question (HOME-REPLY)
- the greeting and role text stay (HOME-NEWS)
````
<details><summary>result, 250 chars</summary>

````
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/policies/POL-NOTIFY.json           |   3 +-
 specgraph/nodes/policies/POL-TIME.json             |   9 +-
 29 files changed, 994 insertions(+), 11 deletions(-)
````
</details>

The home page (`/app`) now shows **News** (with inline reply) and **Your team** between the welcome line and your role text. The mocked API has `GET /home`, and the spec graph has a new `HOME` feature. It's all in one commit.

**Decisions for you to check:**
- **"Who wrote last":** it's the newest comment by *somebody else*. Your own reply doesn't change the name, time or order.
- **Closed discussions:** they stay in the news, marked `Closed` with no `Reply` button, because closed discussions take no comments. This needed an extra `closed` field in `GET /home`.
- **Numbers:** drafts aren't counted. Closed discussions without an answer count as open questions. Comments by former members and muted discussions are counted.
- **Muted discussions:** they don't appear in News, following the existing muting rule.
- **Seven days:** this means the last 7 × 24 hours.
- **Replying:**
  - Only one reply form is open at a time.
  - `Cancel`, opening another reply or leaving the page asks before typed text is thrown away.
  - If sending is refused, your text stays in the form.

**Checks:**

| Check | Result |
|---|---|
| `yarn vitest run` | 197 of 197 pass |
| `yarn check-types`, `yarn lint`, `yarn build` | clean |
| Playwright e2e | 3 of 3 pass, using a temporary config pointing at the preinstalled Chromium, removed afterwards |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync` | ok |
| Real browser | sent a reply from the home page with no page errors |

I also broke the new rules in the code one at a time to confirm the tests notice. One change went unnoticed: it was a redundant "is sending" condition, which I removed. The full test suite, types and lint passed after that.

The work log is at `/work/handoff/worklog.md`.
