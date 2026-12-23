# 2 / s4


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -5; git status --short; ls; ls .claude/skills specgraph specgraph/nodes /opt/ursus/docs; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md; ursus --help; ls /work/handoff
````
<details><summary>result, 12252 chars</summary>

````
f6e9cfd Add the Activity page, muting of discussions and Today/Yesterday times
55e8403 Close discussions, confirm publishing, count comments, name former members
ea31944 Add private discussion drafts and ask before discarding typed text
6b63fff Initial commit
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
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed
... [9752 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json; cd nodes; wc -c */* | tail -1; cat /opt/ursus/docs/{node-types,edge-types,workflow,minimalism,constraints}.md | wc -c
````
<details><summary>result, 6154 chars</summary>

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
    },
    {
      "id": "FORMS",
      "path": "nodes/features/FORMS.json",
      "expectedType": "feature"
    },
    {
      "id": "DOM-DISC-DRAFT",
      "path": "nodes/domains/DOM-DISC-DRAFT.json",
      "expectedType": "domain"
    },
    {
      "id": "API-DISC-DRAFT",
      "path": "nodes/api_contracts/API-DISC-DRAFT.json",
      "expectedType
... [3654 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e __mocks__ generators | grep -v '/components/ui/.*stories'; cat package.json; ls
````
<details><summary>result, 11512 chars</summary>

````
__mocks__/vitest-env.d.ts
__mocks__/zustand.ts
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
generators/component/component.stories.tsx.hbs
generators/component/component.tsx.hbs
generators/component/index.cjs
generators/component/index.ts.hbs
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests__/activity.test.tsx
src/app/routes/app/activity.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-former-member.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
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
src/components/ui/button/button.tsx
src/components/ui/button/index.ts
src/components/ui/dialog/__tests__/dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
src/components/ui/dialog/confirmation-dialog/index.ts
src/components/ui/dialog/dialog.tsx
src/components/ui/dialog/index.ts
src/components/ui/drawer/__tests__/drawer.test.tsx
src/components/ui/drawer/drawer.tsx
src/components/ui/drawer/index.ts
src/components/ui/dropdown/dropdown.tsx
sr
... [9012 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in features/* policies/* domains/* api_contracts/* decisions/*; do echo "== $f"; jq -c 'del(.id,.specgraphVersion,.verification)' $f; done
````
<details><summary>result, 20348 chars</summary>

````
== features/ACT.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","type":"feature","title":"See what is new","description":"The Activity page of apps/react-vite and its part of the mocked API: what happened in the team's discussions, so that nobody has to ask.","links":{"contains":["DOM-ACT","API-ACT","ACT-API","ACT-PAGE"]}}
== features/DISC.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","type":"feature","title":"Find, pin and draft discussions","description":"Search, sort, linkable list state, pinning, private drafts, closing, muting and comment counts on the Discussions pages of apps/react-vite, including the mocked API that stands in for the backend.","links":{"contains":["DISC-API-LIST","DISC-API-PIN","DISC-API-WRITE","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-LINK-LOGIN","DISC-PIN-UI","DISC-FRESH","DOM-DISC-LIST","DOM-DISC-PIN","API-DISC-LIST","API-DISC-PIN","DEC-DISC-URL","DOM-DISC-DRAFT","API-DISC-DRAFT","DISC-API-DRAFT","DISC-API-PRIVATE","DISC-DRAFT-UI","DISC-SESSION","DOM-DISC-CLOSE","API-DISC-CLOSE","DISC-API-CLOSE","DISC-CLOSE-UI","DISC-COUNT","DOM-DISC-MUTE","API-DISC-MUTE","DISC-API-MUTE","DISC-MUTE-UI"]}}
== features/FORMS.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","type":"feature","title":"Typed text is not lost","description":"Every form of apps/react-vite that can be closed (the form drawers) asks before it throws away what was typed.","links":{"contains":["FORM-DISCARD","FORM-MOCK-STAYS"]}}
== features/TEAM.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","type":"feature","title":"People in the team","description":"How apps/react-vite, including its mocked API, treats the people of a team and those who were removed from it.","links":{"contains":["DOM-FORMER-MEMBER","TEAM-FORMER-NAME"]}}
== policies/POL-ACT-COMPLETE.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","type":"policy","title":"Whatever is done in a discussion shows in the activity","statement":"The activity is complete: every way anybody changes a discussion or something in it records an entry as DOM-ACT says, so that nobody has to ask what is new. A change that adds such a way adds its entry, with a new type if none fits.","severity":"hard","links":{"constrains":["DISC","ACT"]}}
== policies/POL-CONFIRM.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","type":"policy","title":"What cannot be taken back asks first","statement":"Everything in the app that cannot b
... [17848 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in behaviors/*; do echo "== $f"; jq -c 'del(.specgraphVersion,.metadata)' $f; done
````
<details><summary>result, 2247 chars</summary>

````
<persisted-output>
Output too large (30.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/cc5ca8eb-7678-405b-aab0-c03b5fe8f6b3/tool-results/b4x6xalpa.txt

Preview (start and end):
== behaviors/ACT-API.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"ACT-API","type":"behavior","title":"API records what is done and lists it","expectation":"When anybody changes something in a discussion, the mocked API records it, and GET /activity lists it as API-ACT says.","verification":[{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts src/testing/mocks/handlers/__tests__/discussions-mute.test.ts","asserts":["eve
[… 28.9KB omitted …]
"https://ursus.invalid/schemas/node.schema.json","id":"TEAM-FORMER-NAME","type":"behavior","title":"Authors who left are shown as Former member","expectation":"When an admin has removed a person, the discussions and comments of that person are answered and shown as by `Former member`.","verification":[{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-closed.test.ts","asserts":["after DELETE /users/:id the detail, list and comments name `Former member` only","answers of PATCH, pin, unpin, publish, close, reopen and both deletions do not hold the removed id"]},{"command":"cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-former-member.test.tsx","asserts":["the page shows `by Former member` for the discussion and the comment"]},{"command":"cd apps/react-vite && yarn vitest run src/features/users/api/__tests__/delete-user.test.tsx","asserts":["removing a user drops unused cached data"]}],"constraints":["The mocked API decides this on every read from who is in the discussion's team (`findAuthor`, `hideFormerAuthor` in src/testing/mocks/utils.ts), so no stored data is rewritten. Every handler that answers with a discussion or comment somebody else may have written goes through them.","Removing a user drops the cached data that no view is using, so that the old name is not shown from the cache. Another browser may show it until its cache is stale."],"links":{"implements":["DOM-FORMER-MEMBER"]}}
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/utils.ts testing/mocks/handlers/{comments,discussions,users,activity,index}.ts
````
<details><summary>result, 2164 chars</summary>

````
<persisted-output>
Output too large (32.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/cc5ca8eb-7678-405b-aab0-c03b5fe8f6b3/tool-results/b0o3vzwya.txt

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
[… 30.7KB omitted …]
          const actor = findAuthor(actorId, user!.teamId) as {
            firstName: string;
            lastName: string;
          };
          return {
            id,
            type,
            actorName: `${actor.firstName} ${actor.lastName}`,
            discussionId,
            discussionTitle: discussions.get(discussionId)!.title,
            createdAt,
          };
        });

      return HttpResponse.json({
        data,
        meta: {
          page,
          total: entries.length,
          totalPages: Math.ceil(entries.length / PAGE_SIZE),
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
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { networkDelay } from '../utils';

import { activityHandlers } from './activity';
import { authHandlers } from './auth';
import { commentsHandlers } from './comments';
import { discussionsHandlers } from './discussions';
import { teamsHandlers } from './teams';
import { usersHandlers } from './users';

export const handlers = [
  ...activityHandlers,
  ...authHandlers,
  ...commentsHandlers,
  ...discussionsHandlers,
  ...teamsHandlers,
  ...usersHandlers,
  http.get(`${env.API_URL}/healthcheck`, async () => {
    await networkDelay();
    return HttpResponse.json({ ok: true });
  }),
];
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/api/* features/comments/components/* types/api.ts lib/authorization.tsx lib/api-client.ts lib/react-query.ts
````
<details><summary>result, 16121 chars</summary>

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
... [13621 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx config/paths.ts components/layouts/dashboard-layout.tsx app/routes/app/{activity,users}.tsx app/routes/app/discussions/discussion.tsx features/discussions/components/{discussions-list,close-discussion,pin-discussion}.tsx features/discussions/api/{close-discussion,mute-discussion}.ts features/activity/components/activity-list.tsx features/users/api/delete-user.ts
````
<details><summary>result, 28252 chars</summary>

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
          path: paths.app.activity.path,
          lazy: () =>
            import('./routes/app/activity').then(convert(queryClient)),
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
  const queryClient = useQueryCl
... [25752 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/data-generators.ts testing/setup-tests.ts app/routes/app/discussions/__tests__/{discussions-mute.test,discussions-page}.tsx; cat components/ui/form/form-drawer.tsx components/ui/form/textarea.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx; cat ../e2e/tests/smoke.spec.ts ../playwright.config.ts ../mock-server.ts
````
<details><summary>result, 20537 chars</summary>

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
... [18037 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks; cat db.ts; 
````
<details><summary>result, 2769 chars</summary>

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
  Object.entries(db
... [269 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks; cat utils.ts handlers/comments.ts handlers/users.ts
````
<details><summary>result, 11486 chars</summary>

````
import Cookies from 'js-cookie';
import { HttpResponse, delay } from 'msw';

import { ActivityType } from '@/types/api';

import { db, persistDb } from './db';

export const encode = (obj: any) => {
  const btoa =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'binary').toString('base64')
      : window.btoa;
  return btoa(JSON.stringify(obj));
};

export const decode = (str: string) => {
  const atob =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'base64').toString('binary')
      : window.atob;
  return JSON.parse(atob(str));
};

export const hash = (str: string) => {
  let hash = 5381,
    i = str.length;

  while (i) {
    hash = (hash * 33) ^ str.charCodeAt(--i);
  }
  return String(hash >>> 0);
};

export const networkDelay = () => {
  const delayTime = import.meta.env.TEST
    ? 200
    : Math.floor(Math.random() * 700) + 300;
  return delay(delayTime);
};

const omit = <T extends object>(obj: T, keys: string[]): T => {
  const result = {} as T;
  for (const key in obj) {
    if (!keys.includes(key)) {
      result[key] = obj[key];
    }
  }

  return result;
};

export const sanitizeUser = <O extends object>(user: O) =>
  omit<O>(user, ['password', 'iat']);

export function authenticate({
  email,
  password,
}: {
  email: string;
  password: string;
}) {
  const user = db.user.findFirst({
    where: {
      email: {
        equals: email,
      },
    },
  });

  if (user?.password === hash(password)) {
    const sanitizedUser = sanitizeUser(user);
    const encodedToken = encode(sanitizedUser);
    return { user: sanitizedUser, jwt: encodedToken };
  }

  const error = new Error('Invalid username or password');
  throw error;
}

export const AUTH_COOKIE = `bulletproof_react_app_token`;

export function requireAuth(cookies: Record<string, string>) {
  try {
    const encodedToken = cookies[AUTH_COOKIE] || Cookies.get(AUTH_COOKIE);
    if (!encodedToken) {
      return { error: 'Unauthorized', user: null };
    }
    const decodedToken = decode(encodedToken) as { id: string };

    const user = db.user.findFirst({
      where: {
        id: {
          equals: decodedToken.id,
        },
      },
    });

    if (!user) {
      return { error: 'Unauthorized', user: null };
    }

    return { user: sanitizeUser(user) };
  } catch (err: any) {
    return { error: 'Unauthorized', user: null };
  }
}

export function requireAdmin(user: any) {
  if (user.role !== 'ADMIN') {
    throw Error('Un
... [8986 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks; cat handlers/discussions.ts 
````
<details><summary>result, 16138 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';
import { parsePage } from '@/utils/parse-page';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  findAuthor,
  hideFormerAuthor,
  closedResponse,
  recordActivity,
  findMute,
  isMuted,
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

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

// nobody but the author may learn that a draft exists: to everybody else every
// handler has to answer as if there were no such discussion
export const isHiddenFrom = (
  discussion: { draft: boolean; authorId: string },
  userId: string | undefined,
) => discussion.draft && discussion.authorId !== userId;

const lookUp = (discussionId: string) =>
  db.discussion.findFirst({ where: { id: { equals: discussionId } } });

// `muted` is about the person who asks
const toAnswer = <
  T extends { id: string; authorId: string; teamId: string } | null,
>(
  discussion: T,
  userId: string,
) =>
  discussion && {
    ...hideFormerAuthor(discussion, discussion.teamId),
    muted: isMuted(userId, discussion.id),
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
... [13638 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes/behaviors; for f in ACT-API ACT-PAGE DISC-API-WRITE DISC-API-CLOSE DISC-CLOSE-UI DISC-COUNT DISC-FRESH FORM-DISCARD FORM-MOCK-STAYS DISC-SESSION DISC-API-PRIVATE; do echo "== $f"; jq -c '{e:.expectation,c:.constraints,l:.links}' $f.json; done; cat /opt/ursus/docs/minimalism.md | sed -n '/[Vv]erification/,+12p' | head -60; ursus new --help
````
<details><summary>result, 10042 chars</summary>

````
== ACT-API
{"e":"When anybody changes something in a discussion, the mocked API records it, and GET /activity lists it as API-ACT says.","c":null,"l":{"implements":["API-ACT","DOM-ACT"],"depends_on":["DISC-API-MUTE"]}}
== ACT-PAGE
{"e":"When a signed-in user opens `Activity` in the navigation (/app/activity), the page lists who did what in which discussion and when, with a link to the discussion.","c":["`Activity` follows `Discussions` in the side navigation and in the mobile menu, for every role. The page title is `Activity`; the entries are a list named `Activity`.","An entry reads `<actorName> <deed> <discussionTitle>` and shows the time (POL-TIMES). Deeds by type: `created`, `edited`, `pinned`, `unpinned`, `closed`, `reopened`, `commented on`, `deleted a comment on`. The title is the link to the discussion.","The page is `?page=N` (page 1 without it), with the shared pagination when there is more than one page. A page past the end replaces the address with the last page.","Nothing is kept between visits (others act at any time and muting changes the list), so every visit and page change asks the API; an open page does not poll."],"l":{"depends_on":["ACT-API"]}}
== DISC-API-WRITE
{"e":"When a client sends `pinned` in POST /discussions or PATCH /discussions/:id, it is ignored: a new discussion is unpinned and an edited one keeps its pinned state.","c":["Both handlers take only `title` and `body` from the request body into the database (POST also `draft`, API-DISC-DRAFT), so that the limit, the pin endpoints and publishing cannot be bypassed."],"l":{"implements":["DOM-DISC-PIN"]}}
== DISC-API-CLOSE
{"e":"When a client closes, reopens or tries to change a discussion, the mocked API answers as API-DISC-CLOSE says.","c":null,"l":{"implements":["API-DISC-CLOSE","DOM-DISC-CLOSE"]}}
== DISC-CLOSE-UI
{"e":"When an admin clicks `Close discussion` or `Reopen discussion` on the page of a published discussion, its state changes, and while it is closed nobody is offered anything that would change it.","c":["The button's accessible name is exactly `Close discussion` or `Reopen discussion`; admins only, not on a draft. Both act at once (each undoes the other, POL-CONFIRM) and raise no notification.","While closed the page has no `Update Discussion`, `Create Comment` or `Delete Comment`. Decided for the owner: it shows `Closed` beside the date, so that members see why; a list row of a closed discussion holds, beside the title, a separate element whose text is exactly `C
... [7542 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/__tests__/discussions-mute.test.ts | head -70; cat app/routes/app/__tests__/activity.test.tsx | head -70; sed -n '/useLogout/,+25p' lib/auth.tsx; grep -rn "createComment\|db.comment" --include=*.test.* . | head; cat app/routes/app/root.tsx features/activity/api/get-activity.ts
````
<details><summary>result, 6830 chars</summary>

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

const call = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};

const setup = async () => {
  const admin = await createUser({ role: 'ADMIN' });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const outsider = await createUser({ role: 'ADMIN' });
  const add = async (extra: object = {}) => {
    const discussion = await createDiscussion({
      teamId: admin.teamId,
      authorId: admin.id,
      title: 'Plan',
      createdAt: 1000,
      ...extra,
    });
    db.activity.create({
      type: 'discussion_created',
      actorId: admin.id,
      discussionId: discussion.id,
    });
    return discussion;
  };
  await loginAsUser(admin);
  return { admin, member, outsider, add };
};

const activityIds = async () =>
  (await call('GET', '/activity')).body.data.map((e: any) => e.discussionId);

test('muting is per person, hides from the activity only, and can be undone', async () => {
  const { admin, member, add } = await setup();
  const loud = await add();
  const quiet = await add({ closed: true });
  const path = `/discussions/${quiet.id}`;

  await loginAsUser(member);
  expect((await call('PUT', `${path}/mute`)).body.muted).toBe(true);
  expect((await call('PUT', `${path}/mute`)).body.muted).toBe(true);
  expect(await activityIds()).toEqual([loud.id]);
  expect((await call('GET', '/activity')).body.meta.total).toBe(1);
  expect((await call('GET', path)).body.data.muted).toBe(true);
  const list = (await call('GET', '/discussions')).body.data;
  expect(Object.fromEntries(list.map((d: any) => [d.id, d.muted]))).toEqual({
    [loud.id]: false,
    [quiet.id]: true,
  });

  await loginAsUser(admin);
  expect(await activityIds()).toHaveLength(2);
  expect((await call('GET', path)).body.data.muted).toBe(false);
  // somebody else's unmute leaves the member's mute alone
  expect((await call('DELETE', `${path}/mute`)).body.muted).toBe(false);

import { DashboardLayout } from '@/components/layouts';
import { db } from '@/testing/mocks/db';
import {
  crea
... [4330 more characters]
````
</details>

I've read the spec graph and the code. Now I'm writing the mocked API for answers and reports, then the UI, the tests and the graph.


**15. Bash** 
````
mkdir -p features/reports/{api,components} && cat > /tmp/edit.py <<'EOF'
import sys,re
def sub(p,a,b,n=1):
    s=open(p).read()
    assert s.count(a)>=1,(p,a)
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
    open(p,'w').write(s)
m='testing/mocks/'
sub(m+'db.ts',"""    discussionId: String,
    createdAt: Date.now,
  },
  activity:""","""    discussionId: String,
    isAnswer: Boolean,
    createdAt: Date.now,
  },
  report: {
    id: primaryKey(nanoid),
    commentId: String,
    discussionId: String,
    reporterId: String,
    reason: String,
    createdAt: Date.now,
  },
  activity:""")
u=m+'utils.ts'
s=open(u).read()
s+="""
export const isAnswered = (discussionId: string) =>
  db.comment.count({
    where: {
      discussionId: { equals: discussionId },
      isAnswer: { equals: true },
    },
  }) > 0;

// reports do not outlive what they are about
export const removeReports = async (
  key: 'commentId' | 'discussionId',
  id: string,
) => {
  db.report.deleteMany({ where: { [key]: { equals: id } } });
  await persistDb('report');
};
"""
open(u,'w').write(s)

d=m+'handlers/discussions.ts'
sub(d,"  isMuted,\n} from","  isMuted,\n  isAnswered,\n  removeReports,\n} from")
sub(d,"// `muted` is about the person who asks","// `muted` is about the person who asks, `answered` about the comments")
sub(d,"    muted: isMuted(userId, discussion.id),\n  };","    muted: isMuted(userId, discussion.id),\n    answered: isAnswered(discussion.id),\n  };")
sub(d,"          muted: isMuted(user!.id, discussion.id),\n","          muted: isMuted(user!.id, discussion.id),\n          answered: isAnswered(discussion.id),\n")
sub(d,"return HttpResponse.json({ ...result, muted: false });","return HttpResponse.json({ ...result, muted: false, answered: false });")
sub(d,"          await persistDb('mute');\n        }\n        return HttpResponse.json(answer);","          await persistDb('mute');\n          // its comments are unreachable from now on\n          await removeReports('discussionId', discussionId);\n        }\n        return HttpResponse.json(answer);")

c=m+'handlers/comments.ts'
sub(c,"  recordActivity,\n  requireAuth,\n} from","  recordActivity,\n  removeReports,\n  requireAuth,\n} from")
sub(c,"""      const comments = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
          take: 10,
          skip: 10 * (page - 1),
        })
        .map""","""      const comments = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
        })
        // the answer leads the first page, the others keep their order
        .sort((a, b) => Number(b.isAnswer) - Number(a.isAnswer))
        .slice(10 * (page - 1), 10 * page)
        .map""")
sub(c,"""      const result = db.comment.create({
        authorId: user?.id,
        ...data,
      });""","""      // only these come from the cli
... [24413 more characters]
````
<details><summary>result, 1135 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/testing/mocks/handlers/comments.ts
  17:1  error  `./discussions` import should occur before import of `./find-comment`  import/order

✖ 1 problem (1 error, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

 M src/app/router.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/activity/components/activity-list.tsx
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/index.css
 M src/lib/authorization.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
?? src/app/routes/app/reports.tsx
?? src/features/comments/api/mark-answer.ts
?? src/features/comments/components/answer-comment.tsx
?? src/features/reports/
?? src/testing/mocks/handlers/find-comment.ts
?? src/testing/mocks/handlers/reports.ts
````
</details>

**16. Bash** 
````
git checkout -q src/index.css && npx eslint --fix src/testing/mocks/handlers/comments.ts && yarn -s lint && mkdir -p src/app/routes/app/__tests__ && cat > src/testing/mocks/handlers/__tests__/answers.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const call = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};

// 12 comments `c01`..`c12`, so that they do not fit on one page
const setup = async (extra: object = {}) => {
  const admin = await createUser({ role: 'ADMIN' });
  const starter = await createUser({ role: 'USER', teamId: admin.teamId });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const outsider = await createUser({ role: 'ADMIN' });
  const discussion = await createDiscussion({
    teamId: admin.teamId,
    authorId: starter.id,
    ...extra,
  });
  const comments = Array.from({ length: 12 }, (_, i) =>
    db.comment.create({
      body: `c${String(i + 1).padStart(2, '0')}`,
      authorId: member.id,
      discussionId: discussion.id,
    }),
  );
  await loginAsUser(starter);
  return { admin, starter, member, outsider, discussion, comments };
};

const page = async (discussionId: string, number = 1) =>
  (
    await call('GET', `/comments?discussionId=${discussionId}&page=${number}`)
  ).body.data.map((c: any) => [c.body, c.isAnswer]);

const answered = async (id: string) => [
  (await call('GET', `/discussions/${id}`)).body.data.answered,
  (await call('GET', '/discussions')).body.data[0].answered,
];

const types = () => db.activity.getAll().map((a) => a.type);

test('the answer leads the first page, is replaced and unmarked', async () => {
  const { discussion, comments } = await setup();
  expect(await answered(discussion.id)).toEqual([false, false]);

  const marked = await call('PUT', `/comments/${comments[11].id}/answer`);
  expect(marked.status).toBe(200);
  expect(marked.body.isAnswer).toBe(true);
  expect((await page(discussion.id)).slice(0, 3)).toEqual([
    ['c12', true],
    ['c01', false],
    ['c02', false],
  ]);
  expect(await page(discussion.id, 2)).toEqual([
    ['c10', false],
    ['c11', false],
  ]);
  expect(await answered(discussion.id)).toEqual([true, true]);

  await call('PUT', `/comments/${comments[4].id}/answer`);
  await call('PUT', `/comments/${comments[4].id}/answer`);
  const first = await page(discussion.id);
  expect(first[0]).toEqual(['c05', true]);
  expect(first.filter((c: any) => c[1])).toHaveLength(1);

  // unmarking a comment that is not the answer changes nothing
  await call('DELETE', `/comments/${comments[0].id}/answer`);
  expect((await page(discussion.id))[0]).toEqual(['c05', true]);

  const unm
... [15428 more characters]
````
<details><summary>result (error), 2895 chars</summary>

````
Exit code 1
 ✓ src/testing/mocks/__tests__/keep-mocking.test.ts  (1 test) 9ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-former-member.test.tsx  (1 test) 866ms
   ✓ the page names somebody who is not in the team `Former member` 864ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 788ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 786ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 38ms

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > what cannot be reported
AssertionError: expected 2 to be +0 // Object.is equality

- Expected
+ Received

- 0
+ 2

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:119:29
    117|   await loginAsUser(outsider);
    118|   expect((await report(comment.id)).status).toBe(404);
    119|   expect(db.report.count()).toBe(0);
       |                             ^
    120| });
    121| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/3]⎯

 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > deleting the comment removes its reports and only those
AssertionError: expected [ 'vG9dSKEIfrQ4fYfPQVQIH', …(3) ] to deeply equal [ 'YyT15gnmVqUak4o230tku' ]

- Expected
+ Received

  Array [
+   "vG9dSKEIfrQ4fYfPQVQIH",
+   "6JF9OiO3R9nudzOWvikFa",
+   "bLn1vCnXAWzNJd64ORh81",
    "YyT15gnmVqUak4o230tku",
  ]

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:158:56
    156|     );
    157| 
    158|     expect(db.report.getAll().map((r) => r.commentId)).toEqual([kept.i…
       |                                                        ^
    159|   },
    160| );

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/3]⎯

 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > deleting the discussion removes its reports and only those
AssertionError: expected [ 'vG9dSKEIfrQ4fYfPQVQIH', …(4) ] to deeply equal [ 'GqmiiTV4YQWFcngr90JJU' ]

- Expected
+ Received

  Array [
+   "vG9dSKEIfrQ4fYfPQVQIH",
+   "6JF9OiO3R9nudzOWvikFa",
+   "bLn1vCnXAWzNJd64ORh81",
+   "YyT15gnmVqUak4o230tku",
    "GqmiiTV4YQWFcngr90JJU",
  ]

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:158:56
    156|     );
    157| 
    158|     expect(db.report.getAll().map((r) => r.commentId)).toEqual([kept.i…
       |                                                        ^
    159|   },
    160| );

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/3]⎯

 Test Files  1 failed | 40 passed (41)
      Tests  3 failed | 167 passed (170)
   Start at  08:27:38
   Duration  74.38s (tr
... [395 more characters]
````
</details>

**17. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
def sub(p,a,b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b))
p='src/testing/mocks/handlers/__tests__/reports.test.ts'
sub(p,"const open = async","// stored reports survive from test to test of this file\nconst stored = (...commentIds: string[]) =>\n  db.report\n    .getAll()\n    .filter((r) => commentIds.includes(r.commentId));\n\nconst open = async")
sub(p,"expect(db.activity.count()).toBe(0);","const where = { discussionId: { equals: discussion.id } };\n  expect(db.activity.count({ where })).toBe(0);")
sub(p,"const [{ id }] = db.report.getAll();","const [{ id }] = stored(comment.id);")
sub(p,"expect(db.report.count()).toBe(0);","expect(stored(comment.id)).toEqual([]);")
sub(p,"expect(db.report.getAll().map((r) => r.commentId)).toEqual([kept.id]);","expect(stored(comment.id, kept.id).map((r) => r.commentId)).toEqual([\n      kept.id,\n    ]);")
p='src/app/routes/app/__tests__/reports.test.tsx'
s=open(p).read()
a=s.index("    await waitFor(() =>\n"); b=s.index("    const link =")
s=s[:a]+"    expect(\n      await screen.findByRole('link', { name: 'Activity' }),\n    ).toBeInTheDocument();\n"+s[b:]
s=s.replace("  waitFor,\n","")
open(p,'w').write(s)
EOF
python3 /tmp/edit2.py; npx prettier --write 'src/**/*.test.{ts,tsx}' >/dev/null; yarn -s vitest run reports answers comment-actions answered 2>&1 | tail -15; yarn -s check-types; yarn -s lint; git status --short
````
<details><summary>result, 2443 chars</summary>

````
Traceback (most recent call last):
  File "/tmp/edit2.py", line 11, in <module>
    a=s.index("    await waitFor(() =>\n"); b=s.index("    const link =")
ValueError: substring not found
   ✓ the answer leads the first page, is replaced and unmarked 3333ms
   ✓ only the one who started the discussion and admins decide 1442ms
   ✓ a closed discussion keeps its answer as it is 632ms
   ✓ deleting the answer leaves the discussion unanswered 848ms
   ✓ a new comment is not the answer and is written in the own name 657ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-answered.test.tsx  (1 test) 721ms
   ✓ the row of an answered discussion says Answered 719ms
 ✓ src/app/routes/app/__tests__/reports.test.tsx  (4 tests) 2081ms
   ✓ an admin sees the open reports and is done with one 1369ms

 Test Files  5 passed (5)
      Tests  21 passed (21)
   Start at  08:29:31
   Duration  12.95s (transform 1.20s, setup 4.12s, collect 5.09s, tests 20.98s, environment 2.26s, prepare 448ms)


/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/reports.test.tsx
  94:9  error  Prefer `findByRole` query over using `waitFor` + `getByRole`  testing-library/prefer-find-by

✖ 1 problem (1 error, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

 M src/app/router.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/activity/components/activity-list.tsx
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/lib/authorization.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
?? src/app/routes/app/__tests__/reports.test.tsx
?? src/app/routes/app/discussions/__tests__/discussion-comment-actions.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-answered.test.tsx
?? src/app/routes/app/reports.tsx
?? src/features/comments/api/mark-answer.ts
?? src/features/comments/components/answer-comment.tsx
?? src/features/reports/
?? src/testing/mocks/handlers/__tests__/answers.test.ts
?? src/testing/mocks/handlers/__tests__/reports.test.ts
?? src/testing/mocks/handlers/find-comment.ts
?? src/testing/mocks/handlers/reports.ts
````
</details>

**18. Bash** 
````
python3 - <<'EOF'
import re
p='src/app/routes/app/__tests__/reports.test.tsx'
s=open(p).read()
a=s.index("    await waitFor("); b=s.index("    const link =")
s=s[:a]+"    expect(\n      await screen.findByRole('link', { name: 'Activity' }),\n    ).toBeInTheDocument();\n"+s[b:]
s=re.sub(r"\n  waitFor,","",s)
open(p,'w').write(s)
EOF
yarn -s lint; yarn -s check-types; yarn -s vitest run app/__tests__/reports 2>&1 | tail -5
cat >> src/testing/mocks/handlers/__tests__/answers.test.ts <<'EOF'

test('the activity names marking and unmarking', async () => {
  const { discussion, comments } = await setup();
  await call('PUT', `/comments/${comments[0].id}/answer`);
  await call('DELETE', `/comments/${comments[0].id}/answer`);

  const { data } = (await call('GET', '/activity')).body;
  expect(data.map((e: any) => [e.type, e.discussionId])).toEqual([
    ['answer_unmarked', discussion.id],
    ['answer_marked', discussion.id],
  ]);
});
EOF
sed -n '/^test(.the answer leads/,$p' /dev/null
# `types()` must only see the entries of this test's discussion
python3 - <<'EOF'
p='src/testing/mocks/handlers/__tests__/answers.test.ts'
s=open(p).read()
s=s.replace("const types = () => db.activity.getAll().map((a) => a.type);","const types = (discussionId: string) =>\n  db.activity\n    .getAll()\n    .filter((a) => a.discussionId === discussionId)\n    .map((a) => a.type);").replace("expect(types())","expect(types(discussion.id))")
open(p,'w').write(s)
EOF
python3 - <<'EOF'
p='src/app/routes/app/__tests__/activity.test.tsx'
s=open(p).read()
s+='''
test('words marking and unmarking an answer', async () => {
  const user = await createUser({ firstName: 'Ann', lastName: 'Lee' });
  const { id } = await createDiscussion({
    teamId: user.teamId,
    authorId: user.id,
    title: 'Which day?',
  });
  for (const [type, createdAt] of [
    ['answer_marked', 1000],
    ['answer_unmarked', 2000],
  ] as const) {
    db.activity.create({ type, actorId: user.id, discussionId: id, createdAt });
  }
  await renderApp(<ActivityRoute />, { user, url: PATH, path: PATH });

  await screen.findByRole('list', { name: 'Activity' });
  expect(items()[0]).toHaveTextContent('Ann Lee unmarked the answer on');
  expect(items()[1]).toHaveTextContent('Ann Lee marked an answer on');
});
'''
open(p,'w').write(s)
EOF
npx prettier --write 'src/**/*.test.{ts,tsx}' >/dev/null; yarn -s lint; yarn -s check-types; yarn -s vitest run answers activity 2>&1 | tail -15
cat > /tmp/e2e.spec.ts <<'EOF'
EOF
timeout 200 yarn -s playwright test 2>&1 | tail -30; git status --short | grep -v src
````
<details><summary>result, 2803 chars</summary>

````
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
ValueError: substring not found

/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/reports.test.tsx
  94:9  error  Prefer `findByRole` query over using `waitFor` + `getByRole`  testing-library/prefer-find-by

✖ 1 problem (1 error, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

 Test Files  1 passed (1)
      Tests  4 passed (4)
   Start at  08:30:45
   Duration  3.52s (transform 462ms, setup 521ms, collect 653ms, tests 1.71s, environment 248ms, prepare 54ms)


/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/reports.test.tsx
  94:9  error  Prefer `findByRole` query over using `waitFor` + `getByRole`  testing-library/prefer-find-by

✖ 1 problem (1 error, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

   ✓ deleting the answer leaves the discussion unanswered 821ms
   ✓ a new comment is not the answer and is written in the own name 611ms
   ✓ the activity names marking and unmarking 619ms
 ✓ src/testing/mocks/handlers/__tests__/activity.test.ts  (6 tests) 7885ms
   ✓ everything done in a discussion is recorded, with who did it 2522ms
   ✓ a draft is silent until it is published 1440ms
   ✓ what changes nothing or is refused is not recorded 2071ms
   ✓ newest first, 20 per page, only of the own team 822ms
   ✓ entries go with their discussion, and a former member has no name 823ms

 Test Files  3 passed (3)
      Tests  20 passed (20)
   Start at  08:31:10
   Duration  9.78s (transform 620ms, setup 1.71s, collect 1.95s, tests 19.22s, environment 925ms, prepare 173ms)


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
    ║ <3 Playwright Team                                 
... [303 more characters]
````
</details>

**19. Bash** 
````
sed -n 85,105p src/app/routes/app/__tests__/reports.test.tsx; tail -3 src/app/routes/app/__tests__/activity.test.tsx; ls /opt/pw-browsers; git status --short --ignored . | grep '!!' | grep -v node_modules
````
<details><summary>result, 871 chars</summary>

````
});

test.each([
  ['ADMIN', true],
  ['USER', false],
] as const)('%s has Reports in the navigation: %s', async (role, shown) => {
  const user = await createUser({ role });
  await renderApp(<DashboardLayout>page</DashboardLayout>, { user });

  await waitFor(() =>
    expect(screen.getByRole('link', { name: 'Activity' })).toBeInTheDocument(),
  );
  const link = screen.queryByRole('link', { name: 'Reports' });
  if (shown) expect(link).toHaveAttribute('href', '/app/reports');
  else expect(link).not.toBeInTheDocument();
});
  expect(items()[0]).toHaveTextContent('Ann Lee unmarked the answer on');
  expect(items()[1]).toHaveTextContent('Ann Lee marked an answer on');
});
chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh
!! .env
!! playwright-report/
!! test-results/
````
</details>

**20. Bash** 
````
python3 - <<'EOF'
p='src/app/routes/app/__tests__/reports.test.tsx'
s=open(p).read()
a=s.index("  await waitFor(() =>\n    expect(screen.getByRole('link'"); b=s.index("  const link =")
s=s[:a]+"  expect(\n    await screen.findByRole('link', { name: 'Activity' }),\n  ).toBeInTheDocument();\n"+s[b:]
s=s.replace("\n  waitFor,","")
open(p,'w').write(s)
EOF
grep -n waitFor src/app/routes/app/__tests__/reports.test.tsx; npx prettier --write 'src/**/*.test.{ts,tsx}' >/dev/null; yarn -s lint; yarn -s check-types
cat > pw.tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';

import base from './playwright.config';

export default defineConfig({
  ...base,
  reporter: 'line',
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
});
EOF
cp .env /tmp/env.bak; timeout 200 yarn -s playwright test -c pw.tmp.config.ts 2>&1 | tail -30
````
<details><summary>result, 499 chars</summary>

````
Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (25.3s)
````
</details>

Everything is built, and the lint, type and end-to-end checks pass. Next I'm updating the spec graph, then running the full test suite and checking that the tests catch broken behaviour.


**21. Bash** 
````
cd /work/bulletproof-react && rm -rf apps/react-vite/pw.tmp.config.ts apps/react-vite/test-results apps/react-vite/playwright-report && cat > /tmp/graph.py <<'EOF'
import json,subprocess,collections
def ur(*a):
    r=subprocess.run(['ursus',*a],capture_output=True,text=True)
    if r.returncode: print(a,r.stdout,r.stderr)
V='cd apps/react-vite && yarn vitest run '
H='src/testing/mocks/handlers/__tests__/'
R='src/app/routes/app/'
def new(ty,id,title,parent,key,text,verif=None,asserts=(),extra=()):
    a=['new',ty,id,'--title',title,'--parent',parent,'--'+key,text,*extra]
    if verif:
        a+=['--verification',V+verif]
        for x in asserts: a+=['--assert',x]
    ur(*a)
ur('new','feature','REPORT','--title','Report a comment','--description','Reporting comments in apps/react-vite and its mocked API: a confidential matter between the person and the admins of the team.')

new('domain','DOM-DISC-ANSWER','A discussion has at most one answer','DISC','statement',
 "Many discussions are questions. The person who started a discussion, and the admins of its team, can mark one of its comments as the answer and unmark it. A discussion has at most one answer: marking another comment replaces it. It is answered while it has an answer, so deleting that comment leaves it unanswered. A closed discussion keeps its answer as it is (DOM-DISC-CLOSE). Marking can be undone, so it asks nothing (POL-CONFIRM).",
 H+'answers.test.ts',['one answer at most','only the starter and admins decide','deleting the answer leaves the discussion unanswered','a closed discussion keeps its answer'])
new('api_contract','API-DISC-ANSWER','Answer endpoints, `isAnswer` and `answered`','DISC','statement',
 "All under {API_URL}. Every comment in every answer carries `isAnswer: boolean` and every discussion `answered: boolean`; stored comments without the field load as not the answer. PUT /comments/:id/answer marks the comment and unmarks any other of the discussion; DELETE on the same URL unmarks it. Neither takes a body; both answer 200 with the comment, and repeating either (also DELETE on a comment that is not the answer) changes nothing. 401 when signed out; 404 `Comment not found` when the id is not a comment of a visible discussion of the caller's team; 403 when the caller neither started the discussion nor is an admin; 409 `Discussion is closed`. GET /comments puts the answer first and keeps the other comments in the order they were written, before the list is cut into pages of 10. POST /comments takes only `body` and `discussionId`: the author is the caller and a new comment is never the answer.",
 H+'answers.test.ts',['answer first across pages','404 for unknown and other team, 403 for others, 409 when closed','POST ignores isAnswer and authorId'])
new('behavior','DISC-API-ANSWER','API marks the answer','DISC','expectation',
 'When a client marks or unmarks an answer, or lists comments or discussions, the mocked API answers as API-DISC-ANSWER says.',
 H+'answers.test.ts',['mar
... [10394 more characters]
````
<details><summary>result, 6191 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 59 node(s))
 specgraph/graph.json                              | 50 +++++++++++++++++++++++
 specgraph/nodes/api_contracts/API-DISC-CLOSE.json |  2 +-
 specgraph/nodes/api_contracts/API-DISC-LIST.json  |  2 +-
 specgraph/nodes/behaviors/ACT-PAGE.json           |  2 +-
 specgraph/nodes/behaviors/DISC-CLOSE-UI.json      |  2 +-
 specgraph/nodes/domains/DOM-ACT.json              |  2 +-
 specgraph/nodes/domains/DOM-DISC-CLOSE.json       |  2 +-
 specgraph/nodes/domains/DOM-FORMER-MEMBER.json    |  3 +-
 specgraph/nodes/features/DISC.json                |  8 +++-
 specgraph/nodes/policies/POL-ACT-COMPLETE.json    |  2 +-
 specgraph/nodes/policies/POL-CONFIRM.json         |  5 ++-
 specgraph/nodes/policies/POL-COUNTS.json          |  3 +-
 specgraph/nodes/policies/POL-DISC-CODE.json       |  3 +-
 specgraph/nodes/policies/POL-MUTE-QUIET.json      |  2 +-
 specgraph/nodes/policies/POL-NO-SUCCESS-NOTE.json |  3 +-
 specgraph/nodes/policies/POL-TIMES.json           |  3 +-
 16 files changed, 77 insertions(+), 17 deletions(-)
Changed: DISC, POL-DISC-CODE, API-DISC-LIST, POL-NO-SUCCESS-NOTE, DOM-DISC-CLOSE, API-DISC-CLOSE, DISC-CLOSE-UI, DOM-FORMER-MEMBER, POL-CONFIRM, POL-COUNTS, DOM-ACT, ACT-PAGE, POL-ACT-COMPLETE, POL-MUTE-QUIET, POL-TIMES, REPORT, DOM-DISC-ANSWER, API-DISC-ANSWER, DISC-API-ANSWER, DISC-ANSWER-UI, DOM-REPORT, API-REPORT, REPORT-API, REPORT-FORM, REPORT-PAGE

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST
DISC-API-CLOSE	API closes discussions and refuses to change closed ones	via DOM-DISC-CLOSE, API-DISC-CLOSE
TEAM-FORMER-NAME	Authors who left are shown as Former member	via DOM-FORMER-MEMBER
ACT-API	API records what is done and lists it	via DOM-ACT
API-ACT	GET /activity	via DOM-ACT

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions for apps/react-vite	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, FORMS, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-API-DRAFT, DISC-API-PRIVATE, DISC-DRAFT-UI, DISC-SESSION, FORM-DISCARD, FORM-MOCK-STAYS, TEAM, DISC-API-CLOSE, DISC-COUNT, TEAM-FORMER-NAME, ACT, API-ACT, ACT-API, DOM-DISC-MUTE, API-DISC-MUT
... [3691 more characters]
````
</details>

**22. Bash** 
````
python3 - <<'EOF'
import json,collections
p='specgraph/nodes/behaviors/ACT-API.json'
d=json.load(open(p),object_pairs_hook=collections.OrderedDict)
d['verification'].append({"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts src/testing/mocks/handlers/__tests__/reports.test.ts","asserts":["marking and unmarking an answer are recorded once, a repeat is not","reporting and removing a report record nothing"]})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
EOF
ursus fmt; ursus check --strict
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
os_='/work/bulletproof-react/apps/react-vite/'
H='testing/mocks/handlers/'
A=['answers'];R=['reports.test.ts'];U=['comment-actions'];P=['__tests__/reports']
muts=[
 (H+'comments.ts',".sort((a, b) => Number(b.isAnswer) - Number(a.isAnswer))","",A),
 (H+'comments.ts',"if (user!.role !== 'ADMIN' && discussion.authorId !== user!.id)","if (false)",A),
 (H+'comments.ts',"    if (discussion.closed) {\n      return closedResponse();\n    }\n    let","    let",A),
 (H+'comments.ts',"      if (isAnswer) {\n        // there","      if (false) {\n        // there",A),
 (H+'comments.ts',"if (comment.isAnswer !== isAnswer)","if (true)",A),
 (H+'comments.ts',"body: data.body,","...(data as any),",A),
 (H+'comments.ts',"await removeReports('commentId', result.id);","",R),
 (H+'discussions.ts',"await removeReports('discussionId', discussionId);","",R),
 (H+'find-comment.ts',"teamId: { equals: user.teamId },","",R+A),
 (H+'reports.ts',"if (found.comment.authorId === user!.id)","if (false)",R),
 (H+'reports.ts',"? data.reason.trim()","? data.reason",R),
 (H+'reports.ts',"      if (user!.role !== 'ADMIN') {\n        return forbidden();\n      }\n      const data","      const data",R),
 (H+'reports.ts',"        if (user!.role !== 'ADMIN') {\n          return forbidden();\n        }\n","",R),
 (H+'reports.ts',".sort((a, b) => b.createdAt - a.createdAt)",".sort((a, b) => a.createdAt - b.createdAt)",R),
 (H+'reports.ts',"if (!report || !findVisibleComment(report.commentId, user!))","if (!report)",R),
 (H+'reports.ts',"      await persistDb('report');\n      return HttpResponse.json({ id, reason","      db.activity.create({ type: 'x', discussionId: found.discussion.id });\n      return HttpResponse.json({ id, reason",R),
 ('lib/authorization.tsx',"user.role === 'ADMIN' || discussion.author?.id === user.id","true",U),
 ('lib/authorization.tsx',"user.role === 'ADMIN' || discussion.author?.id === user.id","discussion.author?.id === user.id",U),
 ('lib/authorization.tsx',"comment.author?.id !== user.id","true",U),
 ('features/comments/components/comments-list.tsx',"canMarkAnswer && !isClosed","canMarkAnswer",U),
 ('features/discussions/components/discussions-list.tsx',"{answered && (","{(",['discussions-answered']),
 ('components/layouts/dashboard-layout.tsx',"checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {\n      name: 'Reports'","true && {\n      name: 'Repo
... [571 more characters]
````
<details><summary>result, 2429 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
caught testing/mocks/handlers/comments.ts '.sort((a, b) => Number(b.isAnswer) - Number(a.isAn' -> ''
caught testing/mocks/handlers/comments.ts "if (user!.role !== 'ADMIN' && discussion.authorId " -> 'if (false)'
caught testing/mocks/handlers/comments.ts '    if (discussion.closed) {\n      return closedRe' -> '    let'
caught testing/mocks/handlers/comments.ts '      if (isAnswer) {\n        // there' -> '      if (false) {\n        // '
caught testing/mocks/handlers/comments.ts 'if (comment.isAnswer !== isAnswer)' -> 'if (true)'
caught testing/mocks/handlers/comments.ts 'body: data.body,' -> '...(data as any),'
caught testing/mocks/handlers/comments.ts "await removeReports('commentId', result.id);" -> ''
caught testing/mocks/handlers/discussions.ts "await removeReports('discussionId', discussionId);" -> ''
caught testing/mocks/handlers/find-comment.ts 'teamId: { equals: user.teamId },' -> ''
caught testing/mocks/handlers/reports.ts 'if (found.comment.authorId === user!.id)' -> 'if (false)'
caught testing/mocks/handlers/reports.ts '? data.reason.trim()' -> '? data.reason'
caught testing/mocks/handlers/reports.ts "      if (user!.role !== 'ADMIN') {\n        return" -> '      const data'
caught testing/mocks/handlers/reports.ts "        if (user!.role !== 'ADMIN') {\n          re" -> ''
caught testing/mocks/handlers/reports.ts '.sort((a, b) => b.createdAt - a.createdAt)' -> '.sort((a, b) => a.createdAt - '
caught testing/mocks/handlers/reports.ts 'if (!report || !findVisibleComment(report.commentI' -> 'if (!report)'
caught testing/mocks/handlers/reports.ts "      await persistDb('report');\n      return Http" -> '      db.activity.create({ typ'
caught lib/authorization.tsx "user.role === 'ADMIN' || discussion.author?.id ===" -> 'true'
caught lib/authorization.tsx "user.role === 'ADMIN' || discussion.author?.id ===" -> 'discussion.author?.id === user'
caught lib/authorization.tsx 'comment.author?.id !== user.id' -> 'true'
caught features/comments/components/comments-list.tsx 'canMarkAnswer && !isClosed' -> 'canMarkAnswer'
caught features/discussions/components/discussions-list.tsx '{answered && (' -> '{('
caught components/layouts/dashboard-layout.tsx 'checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {\n' -> "true && {\n      name: 'Reports"
caught app/routes/app/reports.tsx 'allowedRoles={[ROLES.ADMIN]}' -> 'allowedRoles={[ROLES.ADMIN, RO'
54
````
</details>

**23. Bash** 
````
ursus unlink REPORT-API implements DOM-FORMER-MEMBER; ursus fmt; ursus check --strict; ursus lint; ursus context DISC-ANSWER-UI REPORT-PAGE REPORT-FORM | grep -E '^#|^[A-Z]+-[A-Z-]+' | head -60; cd apps/react-vite && yarn -s vitest run 2>&1 | tail -8; yarn -s lint; yarn -s check-types; npx prettier --check src; yarn -s build 2>&1 | tail -3; git status --short --ignored . | grep -v '^ M\|??\|node_modules'
````
<details><summary>result, 1899 chars</summary>

````
unlinked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 59 node(s))
# DISC-ANSWER-UI [behavior]: Mark and see the answer
# REPORT-PAGE [behavior]: Admins work through the reports
# REPORT-FORM [behavior]: Report a comment
# Referenced nodes: rules and contracts are binding. Dependencies are other nodes these build on; the graph does not say whether the code has them (if not: --basis)
## POL-DISC-CODE [policy]: Codebase conventions for apps/react-vite
## POL-NO-SUCCESS-NOTE [policy]: New actions raise no success notification
## DOM-FORMER-MEMBER [domain]: Somebody who left the team is only a `Former member`
## POL-CONFIRM [policy]: What cannot be taken back asks first
## POL-COUNTS [policy]: Numbers of things above 99 are shown as 99+
## POL-ACT-COMPLETE [policy]: Whatever is done in a discussion shows in the activity
## POL-MUTE-QUIET [policy]: A muted discussion is never pointed out as new
## POL-TIMES [policy]: Times are Today, Yesterday or a date
## DISC-API-ANSWER [behavior]: API marks the answer
## REPORT-API [behavior]: API takes, lists and removes reports
# Groups these nodes are in
## DISC [feature]: Find, pin and draft discussions
## REPORT [feature]: Report a comment
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 715ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 37ms

 Test Files  41 passed (41)
      Tests  172 passed (172)
   Start at  08:37:10
   Duration  104.68s (transform 4.10s, setup 41.93s, collect 45.03s, tests 174.91s, environment 29.66s, prepare 6.14s)

Checking formatting...
[warn] src/index.css
[warn] Code style issues found in the above file. Run Prettier to fix.
dist/assets/db-CXamNRLQ.js                   466.57 kB │ gzip: 134.46 kB
dist/assets/index-Cei4qjoe.js                497.82 kB │ gzip: 159.68 kB
✓ built in 6.59s
!! .env
!! dist/
!! e2e/.auth/
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react && rm -rf apps/react-vite/dist apps/react-vite/e2e/.auth && mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Ran `yarn playwright test` for the e2e tests. Playwright 1.217-build browsers are not installed, only /opt/pw-browsers/chromium (1243). Wanted: the preinstalled browser to be picked up. Did: ran once with a temporary config setting `executablePath`, deleted it afterwards.
- (minor) The mocked DB (@mswjs/data) is not reset between tests of one file (`resetDb` only clears localStorage). New report tests that counted all rows failed. Did: filter by the ids of the test.
- (minor) Graph: POL-ACT-COMPLETE ("every way anybody changes a discussion or something in it records an entry") can be read to cover reports, which the request wants confidential. Guessed that reports are no change to a discussion; wrote that into the policy, DOM-ACT and DOM-REPORT.
- (minor) Graph: POL-MUTE-QUIET says "wherever the app points out what is new"; unclear whether the admins' report list counts. Decided it does not and wrote that into the policy.
- (minor) Graph: POL-NO-SUCCESS-NOTE forbids a success message "because the user sees the result anyway", which is not true for sending a report (the drawer just closes). Followed the policy.
- (minor) `ursus affected --since HEAD` after adding a feature to the `constrains` links of shared policies lists almost every node of the graph under "bound by a changed rule", although no rule text changed for them. Wanted: added links told apart from changed statements. Did: read the list, edited only what the change reaches.
- (minor) `comments-list.tsx` shows a comment's date and author only to those who may delete it (the header is inside the delete `Authorization`). Unclear whether intended; left as it was.
- (minor) `npx prettier --write src` also reformats src/index.css, which was already unformatted; reverted.
EOF
git add -A && git status --short && git commit -q -F - <<'EOF'
Add answers to discussions and reports of comments

The person who started a discussion, and admins, can mark a comment as
the answer. It leads the comments and the list row says `Answered`.

Comments of others can be reported with a reason. Admins see the open
reports of their team at /app/reports and remove them with `Done`.

POST /comments now takes only `body` and `discussionId`, so that a
client can neither mark an answer nor write in another's name.

Open decisions:
- Closed discussions: answers cannot be marked or unmarked, reporting stays possible; alternative: allow marking (DOM-DISC-CLOSE, DOM-REPORT)
- Marking and unmarking show in the activity; alternative: silent (DOM-ACT)
- Reports are never recorded in the activity (POL-ACT-COMPLETE, DOM-REPORT)
- Muting does not hide reports from admins; alternative: hide them (POL-MUTE-QUIET)
- `Done` asks first, `Send report` does not (POL-CONFIRM)
- No success notification after a report (REPORT-FORM)
- Repeated reports are kept, report
... [350 more characters]
````
<details><summary>result, 3251 chars</summary>

````
M  apps/react-vite/src/app/router.tsx
M  apps/react-vite/src/app/routes/app/__tests__/activity.test.tsx
A  apps/react-vite/src/app/routes/app/__tests__/reports.test.tsx
A  apps/react-vite/src/app/routes/app/discussions/__tests__/discussion-comment-actions.test.tsx
A  apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-answered.test.tsx
M  apps/react-vite/src/app/routes/app/discussions/discussion.tsx
A  apps/react-vite/src/app/routes/app/reports.tsx
M  apps/react-vite/src/components/layouts/dashboard-layout.tsx
M  apps/react-vite/src/config/paths.ts
M  apps/react-vite/src/features/activity/components/activity-list.tsx
A  apps/react-vite/src/features/comments/api/mark-answer.ts
A  apps/react-vite/src/features/comments/components/answer-comment.tsx
M  apps/react-vite/src/features/comments/components/comments-list.tsx
M  apps/react-vite/src/features/comments/components/comments.tsx
M  apps/react-vite/src/features/discussions/components/discussions-list.tsx
A  apps/react-vite/src/features/reports/api/create-report.ts
A  apps/react-vite/src/features/reports/api/delete-report.ts
A  apps/react-vite/src/features/reports/api/get-reports.ts
A  apps/react-vite/src/features/reports/components/report-comment.tsx
A  apps/react-vite/src/features/reports/components/reports-list.tsx
M  apps/react-vite/src/lib/authorization.tsx
M  apps/react-vite/src/testing/mocks/db.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/answers.test.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/reports.test.ts
M  apps/react-vite/src/testing/mocks/handlers/comments.ts
M  apps/react-vite/src/testing/mocks/handlers/discussions.ts
A  apps/react-vite/src/testing/mocks/handlers/find-comment.ts
M  apps/react-vite/src/testing/mocks/handlers/index.ts
A  apps/react-vite/src/testing/mocks/handlers/reports.ts
M  apps/react-vite/src/testing/mocks/utils.ts
M  apps/react-vite/src/types/api.ts
M  specgraph/graph.json
A  specgraph/nodes/api_contracts/API-DISC-ANSWER.json
M  specgraph/nodes/api_contracts/API-DISC-CLOSE.json
M  specgraph/nodes/api_contracts/API-DISC-LIST.json
A  specgraph/nodes/api_contracts/API-REPORT.json
M  specgraph/nodes/behaviors/ACT-API.json
M  specgraph/nodes/behaviors/ACT-PAGE.json
A  specgraph/nodes/behaviors/DISC-ANSWER-UI.json
A  specgraph/nodes/behaviors/DISC-API-ANSWER.json
M  specgraph/nodes/behaviors/DISC-CLOSE-UI.json
A  specgraph/nodes/behaviors/REPORT-API.json
A  specgraph/nodes/behaviors/REPORT-FORM.json
A  specgraph/nodes/behaviors/REPORT
... [751 more characters]
````
</details>

Answers and reports both work in `apps/react-vite`, including the mocked API, and code and spec graph are in one commit (`a46ab15`).

**What you get**
- **Answers:** "Mark as answer" and "Unmark answer" at the comments, for the person who started the discussion and for admins. The answer comes first with the word "Answer", and the list row says "Answered".
- **Reports:** "Report" on other people's comments opens a form with "Reason" and "Send report". Admins get a "Reports" page at `/app/reports` with "Done". Deleting a comment, or its whole discussion, removes its reports.
- **Also changed:** `POST /comments` now accepts only the text and the discussion. Before, a client could post under someone else's name, or could now have marked its own answer.

**What I decided for you**
- **Closed discussions:** answers can't be marked or unmarked, but comments can still be reported.
- **Activity:** marking and unmarking answers appear there. Reports never do, because they are confidential.
- **Muting:** muting a discussion doesn't hide its reports from admins.
- **Confirmation:** "Done" asks first; "Send report" doesn't.
- **No feedback after reporting:** the form just closes, because the project's rules forbid new success messages. If people should see "Report sent", that rule needs an exception.
- **Repeat reports:** the same person can report a comment again. Reporters can't see or withdraw their reports, and admins also see reports about their own comments.

**Checks**

| Check | Result |
|---|---|
| Unit and integration tests | 172 of 172 passed |
| End-to-end tests | 3 of 3 passed, using the preinstalled Chromium through a temporary config |
| Lint, type check, build | passed |
| Prettier | flags only `src/index.css`, which I didn't change |
| `ursus check --strict`, `ursus lint`, `ursus sync` | clean |
| Deliberately breaking 23 key rules in the code | a test failed every time |

**Worth knowing (older behaviour I left as it was)**
- **Cross-team access:** `GET /comments` doesn't check the team or draft status, and `DELETE /comments/:id` lets an admin of another team delete a comment, which now also removes its reports. I'd fix both next.
- **Hidden author and date:** a comment's author and date show only to people who may delete it. Members therefore report comments without seeing who wrote them.
- **Who can mark answers:** only admins can create discussions today, so "the person who started it" is in practice always an admin.

The work log is in `/work/handoff/worklog.md`.
