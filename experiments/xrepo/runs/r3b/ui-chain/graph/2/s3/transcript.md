# 2 / s3


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -5; ls . .claude/skills specgraph /opt/ursus/docs apps/react-vite; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /work/handoff
````
<details><summary>result, 12638 chars</summary>

````
On branch main
nothing to commit, working tree clean
5d1376f Close discussions, confirm publishing, count comments, name former members
288c271 Add draft discussions and ask before discarding form changes
2b2d30a Initial commit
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
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Use it even if you have read the node files: they do not show which rules reach a node. Read all of it; every rule is binding. The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if ther
... [10138 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json; ls specgraph/nodes; cat /opt/ursus/docs/cli.md | head -80; ursus show $(jq -r .root specgraph/graph.json)
````
<details><summary>result, 9590 chars</summary>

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
      "id": "APP",
      "path": "nodes/features/APP.json",
      "expectedType": "feature"
    },
    {
      "id": "FORMS",
      "path": "nodes/features/FORMS.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-DRAFT-PRIVATE",
      "path": "nodes/policies/POL-DRAFT-PRIVATE.json",
      "expectedType": "policy"
    },

... [7090 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in *; do echo "== $f"; cat $f | jq -c 'del(.verification)'; done
````
<details><summary>result, 263 chars</summary>

````
== api_contracts
cat: api_contracts: Is a directory
== behaviors
cat: behaviors: Is a directory
== decisions
cat: decisions: Is a directory
== domains
cat: domains: Is a directory
== features
cat: features: Is a directory
== policies
cat: policies: Is a directory
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in */*.json; do echo "== $f"; jq -c 'del(."$schema",.id)|if .verification then .verification|=map(.command) else . end' $f; done
````
<details><summary>result, 24214 chars</summary>

````
== api_contracts/API-DISC-CLOSE.json
{"type":"api_contract","title":"Close, reopen and refusals of a closed discussion","statement":"PUT {API_URL}/discussions/:id/close closes and DELETE on the same URL reopens; no body; 200 with the updated discussion, persisted; closing a closed or reopening an open one changes nothing and answers 200. 401 signed out, 403 non-admin, 404 `Discussion not found` when the caller cannot see the id, 400 `You cannot close a draft` for one's own draft. Every answer that holds a discussion has `closed`. On a closed discussion PATCH, POST /comments and DELETE /comments/:id (for any comment of it, whoever asks) answer 409 `{ message: 'Discussion is closed' }` and change nothing; the refusals by sign-in and role of PATCH come first. POST and PATCH /discussions ignore `closed`.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-closed.test.ts"],"links":{"implements":["DOM-DISC-CLOSED"]}}
== api_contracts/API-DISC-DRAFT.json
jq: error (at api_contracts/API-DISC-DRAFT.json:19): Cannot index string with string "command"
== api_contracts/API-DISC-LIST.json
jq: error (at api_contracts/API-DISC-LIST.json:26): Cannot index string with string "command"
== api_contracts/API-DISC-PIN.json
jq: error (at api_contracts/API-DISC-PIN.json:19): Cannot index string with string "command"
== behaviors/DISC-API-CLOSE.json
{"type":"behavior","title":"The API closes, reopens and protects closed discussions","expectation":"When a client closes, reopens or changes a discussion, the mocked API acts as API-DISC-CLOSE says.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-closed.test.ts"],"links":{"implements":["API-DISC-CLOSE","DOM-DISC-CLOSED"]}}
== behaviors/DISC-API-DRAFT.json
{"type":"behavior","title":"The API creates, hides, refuses and publishes drafts","expectation":"When a client creates, reads, changes or publishes discussions, the mocked API treats drafts as API-DISC-DRAFT and DOM-DRAFT say.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts"],"links":{"implements":["API-DISC-DRAFT","DOM-DRAFT"]}}
== behaviors/DISC-API-LIST.json
{"type":"behavior","title":"List API searches, sorts and pages the team's discussions","expectation":"When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order
... [21714 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; git ls-files src e2e generators __mocks__ | grep -v '\.stories\.'; ls ..; 
````
<details><summary>result, 10865 chars</summary>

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
... [8365 more characters]
````
</details>

**6. Bash** 
````
cd src; cat testing/mocks/handlers/{discussions,comments,closed,people,users,index}.ts testing/mocks/db.ts testing/mocks/utils.ts
````
<details><summary>result, 25550 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import { requireAuth, requireAdmin, networkDelay } from '../utils';

import { closedRefusal } from './closed';
import { presentAuthor, presentRecord } from './people';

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

const parsePage = (value: string | null) =>
  value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

// a draft exists for its author only
const isVisibleTo = (
  discussion: { draft: boolean; authorId: string },
  userId?: string,
) => !discussion.draft || discussion.authorId === userId;

// the discussion of the user's team, unless it is somebody else's draft
export const findVisibleDiscussion = (
  discussionId: string,
  user: { id?: string; teamId?: string } | null | undefined,
) => {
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
  return discussion && isVisibleTo(discussion, user?.id) ? discussion : null;
};

const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const publish = async (
  cookies: Record<string, string>,
  discussionId: string,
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
    const discussion = findVisi
... [23050 more characters]
````
</details>

**7. Bash** 
````
cd src; cat app/router.tsx config/paths.ts components/layouts/dashboard-layout.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/dashboard.tsx utils/format.ts types/api.ts
````
<details><summary>result, 17447 chars</summary>

````
/bin/bash: line 1: cd: src: No such file or directory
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

  return <Route
... [14947 more characters]
````
</details>

**8. Bash** 
````
cd src; cat features/discussions/api/{get-discussions,get-discussion,close-discussion,delete-discussion}.ts features/discussions/components/{discussion-view,discussions-list,close-discussion}.tsx features/comments/components/comments-list.tsx features/comments/api/{create,delete}-comment.ts features/users/components/users-list.tsx components/ui/table/{table,pagination}.tsx lib/react-query.ts
````
<details><summary>result, 29213 chars</summary>

````
/bin/bash: line 1: cd: src: No such file or directory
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
      sort: sort === 'newest' ? undefined : sort,
      page,
    },
  });
};

export const getDiscussionsQueryOptions = (params?: DiscussionListParams) => {
  return queryOptions({
    queryKey: params ? ['discussions', params] : ['discussions'],
    queryFn: () => getDiscussions(params),
  });
};

type UseDiscussionsOptions = {
  params?: DiscussionListParams;
  queryConfig?: QueryConfig<typeof getDiscussionsQueryOptions>;
};

export const useDiscussions = ({
  queryConfig,
  params,
}: UseDiscussionsOptions) => {
  return useQuery({
    ...getDiscussionsQueryOptions(params),
    ...queryConfig,
  });
};
import { useQuery, queryOptions } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

export const getDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<{ data: Discussion }> => {
  return api.get(`/discussions/${discussionId}`);
};

export const getDiscussionQueryOptions = (discussionId: string) => {
  return queryOptions({
    queryKey: ['discussions', discussionId],
    queryFn: () => getDiscussion({ discussionId }),
  });
};

type UseDiscussionOptions = {
  discussionId: string;
  queryConfig?: QueryConfig<typeof getDiscussionQueryOptions>;
};

export const useDiscussion = ({
  discussionId,
  queryConfig,
}: UseDiscussionOptions) => {
  return useQuery({
    ...getDiscussionQueryOptions(discussionId),
    ...queryConfig,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const closeDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discussion> => {
  return api.put(`/discussions/${discussionId}/close`);
};

type UseCloseDiscussionOp
... [26713 more characters]
````
</details>

**9. Bash** 
````
cd src; cat app/routes/app/discussions/__tests__/{discussions-closed.test.tsx,discussions-page.tsx} testing/test-utils.tsx testing/setup-tests.ts | head -250; head -60 testing/mocks/handlers/__tests__/discussions-closed.test.ts; grep -rn "formatDate\|createdAt\|toLocale\|dayjs" --include=*.ts* . | grep -v __tests__; cat ../e2e/tests/smoke.spec.ts
````
<details><summary>result, 15115 chars</summary>

````
/bin/bash: line 1: cd: src: No such file or directory
import { useNotifications } from '@/components/ui/notifications';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';

import DiscussionRoute from '../discussion';
import DiscussionsRoute from '../discussions';

const setup = async ({ role = 'ADMIN', closed = false } = {}) => {
  const user = await createUser({ role });
  const discussion = await createDiscussion({
    teamId: user.teamId,
    authorId: user.id,
    closed,
  });
  db.comment.create({
    discussionId: discussion.id,
    authorId: user.id,
    body: 'We agree',
  });
  return { user, discussion };
};

const openPage = async (user: any, id: string) => {
  await renderApp(<DiscussionRoute />, {
    user,
    path: '/app/discussions/:discussionId',
    url: `/app/discussions/${id}`,
  });
  await screen.findByText('We agree', {}, { timeout: 4000 });
};

const button = (name: string) => screen.queryByRole('button', { name });

const changing = ['Update Discussion', 'Create Comment', 'Delete Comment'];

test('Close discussion takes every change away, Reopen brings it back', async () => {
  const { user, discussion } = await setup();
  await openPage(user, discussion.id);
  changing.forEach((name) => expect(button(name)).toBeInTheDocument());
  expect(screen.queryByText('Closed')).not.toBeInTheDocument();

  await userEvent.click(button('Close discussion')!);

  await screen.findByRole(
    'button',
    { name: 'Reopen discussion' },
    { timeout: 4000 },
  );
  changing.forEach((name) => expect(button(name)).not.toBeInTheDocument());
  expect(screen.getByText('Closed')).toBeInTheDocument();
  // the record still says who said it
  expect(screen.getAllByText(new RegExp(`by ${user.firstName}`))).toHaveLength(
    2,
  );

  await userEvent.click(button('Reopen discussion')!);

  await screen.findByRole(
    'button',
    { name: 'Create Comment' },
    { timeout: 4000 },
  );
  changing.forEach((name) => expect(button(name)).toBeInTheDocument());
  expect(
    useNotifications
      .getState()
      .notifications.filter((n) => n.type === 'success'),
  ).toEqual([]);
});

test('a member gets neither Close nor anything that changes it', async () => {
  const { user, discussion } = await setup({ role: 'USER', closed: true });
  await openPage(user, discussion.id);

  [...changing, 'Close discussion', 'Reopen discussion'].for
... [12615 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in policies/POL-DISC-CODE domains/DOM-DRAFT domains/DOM-DISC-LIST domains/DOM-DISC-PIN decisions/DEC-DISC-URL api_contracts/API-DISC-LIST api_contracts/API-DISC-DRAFT; do echo "== $f"; jq -c 'del(."$schema",.id,.verification)' $f.json; done; cd ../../apps/react-vite/src; cat lib/auth.tsx lib/api-client.ts testing/data-generators.ts testing/mocks/handlers/auth.ts features/discussions/api/{publish,update,create}*.ts features/discussions/api/pin-discussion.ts; sed -n 60,200p testing/test-utils.tsx; cat ../vite.config.ts ../mock-server.ts; cat ../playwright.config.ts
````
<details><summary>result, 26971 chars</summary>

````
== policies/POL-DISC-CODE
{"type":"policy","title":"Codebase conventions for the discussions work","statement":"All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.","severity":"hard","links":{"constrains":["DISC"]}}
== domains/DOM-DRAFT
{"type":"domain","title":"Draft discussion","statement":"A discussion is a draft or published (`draft: boolean`, false unless asked for when created). Publishing turns a draft into a published discussion whose createdAt is the moment of publishing; there is no way back. Only its author sees a draft (POL-DRAFT-PRIVATE). The author edits and deletes it like any discussion, and can neither pin, close nor comment on it. A draft needs a title and a body like any discussion (decided for the owner).","links":{"constrains":["API-DISC-DRAFT","DISC-API-DRAFT","DISC-DRAFT-UI","DISC-API-LIST","DISC-API-PIN","DISC-API-WRITE","DISC-PIN-UI","DISC-FRESH"]}}
== domains/DOM-DISC-LIST
{"type":"domain","title":"Discussion list: matching, ordering and paging","statement":"A team's discussion list, as one user sees it, holds the team's published discussions and that user's own drafts (DOM-DRAFT); it is defined by a search term q, a sort and a page. Matching: q with leading and trailing whitespace removed; empty means
... [24471 more characters]
````
</details>

I've read the graph, the mocked API and the UI. Next I'm writing the mock API side (activity log and muting), then the page, the time format, the tests and the spec nodes.


**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat > /tmp/patch.py <<'EOF'
import re,sys
def sub(f,a,b,n=1):
    s=open(f).read()
    assert s.count(a)==n,(f,a,s.count(a))
    open(f,'w').write(s.replace(a,b))

H='testing/mocks/handlers/'
sub('testing/mocks/db.ts','''    createdAt: Date.now,
  },
};''','''    createdAt: Date.now,
  },
  // something somebody did in a discussion
  activity: {
    id: primaryKey(nanoid),
    type: String,
    actorId: String,
    discussionId: String,
    createdAt: Date.now,
  },
  // one person's muting of one discussion
  mute: {
    id: primaryKey(nanoid),
    userId: String,
    discussionId: String,
  },
};''')

open(H+'activity-log.ts','w').write('''import { ActivityType } from '@/types/api';

import { db, persistDb } from '../db';

// every handler that does something in a discussion reports it here
export const recordActivity = async (
  type: ActivityType,
  discussion: { id: string; draft: boolean },
  actorId?: string,
) => {
  // nobody else may learn of a draft; publishing it is what creates it
  if (discussion.draft) return;
  db.activity.create({ type, actorId, discussionId: discussion.id });
  await persistDb('activity');
};
''')

open(H+'muted.ts','w').write('''import { db, persistDb } from '../db';

import { presentRecord } from './people';

type Viewer = { id?: string; teamId?: string };

const muteOf = (discussionId: string, userId?: string) => ({
  where: {
    discussionId: { equals: discussionId },
    userId: { equals: userId },
  },
});

export const isMuted = (discussionId: string, userId?: string) =>
  db.mute.count(muteOf(discussionId, userId)) > 0;

export const setMuted = async (
  discussionId: string,
  userId: string | undefined,
  muted: boolean,
) => {
  if (isMuted(discussionId, userId) === muted) return;
  if (muted) {
    db.mute.create({ discussionId, userId });
  } else {
    db.mute.deleteMany(muteOf(discussionId, userId));
  }
  await persistDb('mute');
};

// every answer that holds a stored discussion is made here
export const presentDiscussion = <
  T extends { id: string; authorId: string },
>(
  discussion: T,
  viewer?: Viewer | null,
) => ({
  ...presentRecord(discussion, viewer?.teamId),
  muted: isMuted(discussion.id, viewer?.id),
});
''')

open(H+'activity.ts','w').write('''import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import { networkDelay, requireAuth } from '../utils';

import { isMuted } from './muted';
import { presentAuthor } from './people';

const PAGE_SIZE = 20;

export const activityHandlers = [
  http.get(`${env.API_URL}/activity`, async ({ cookies, request }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      const value = new URL(request.url).searchParams.get('page') || '';
      const page = /^\\d+$/.test(value) && Number(value) > 0 ? Number(
... [31190 more characters]
````
<details><summary>result, 2354 chars</summary>

````
/tmp/patch.py:1029: DeprecationWarning: 'count' is passed as positional argument
  s=re.sub(r"import \{([^}]*)\} from '\.\./format';",lambda m:"import {"+(m[1].rstrip()+', formatDate ')+"} from '../format';",s,1)
import { formatCount, formatDate } from '../format';

test.each([
  [0, '0 comments'],
  [1, '1 comment'],
  [12, '12 comments'],
  [99, '99 comments'],
  [100, '99+ comments'],
+   "e422f258-d8d9-4586-b78b-cc97b0fc37b0",
+   "e422f258-d8d9-4586-b78b-cc97b0fc37b0",
+   "e422f258-d8d9-4586-b78b-cc97b0fc37b0",
+   "80e436af-5b70-4db7-9e7e-15a2a73da2ed",
    "ed399364-8c75-4e96-9222-2a2de727dac4",
  ]

 ❯ src/testing/mocks/handlers/__tests__/activity.test.ts:173:67
    171|   await request('DELETE', `/discussions/${gone.id}`);
    172|   expect((await feed()).data).toHaveLength(1);
    173|   expect(db.activity.getAll().map((entry) => entry.discussionId)).toEq…
       |                                                                   ^
    174|     kept.id,
    175|   ]);

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/3]⎯

 FAIL  src/testing/mocks/handlers/__tests__/activity.test.ts > signed out gets 401
AssertionError: expected 200 to be 401 // Object.is equality

- Expected
+ Received

- 401
+ 200

 ❯ src/testing/mocks/handlers/__tests__/activity.test.ts:179:54
    177| 
    178| test('signed out gets 401', async () => {
    179|   expect((await request('GET', '/activity')).status).toBe(401);
       |                                                      ^
    180| });
    181| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/3]⎯

 FAIL  src/testing/mocks/handlers/__tests__/discussions-mute.test.ts > only who sees a discussion can mute it
AssertionError: expected 404 to be 401 // Object.is equality

- Expected
+ Received

- 401
+ 404

 ❯ src/testing/mocks/handlers/__tests__/discussions-mute.test.ts:120:50
    118|   for (const method of ['PUT', 'DELETE']) {
    119|     const path = `/discussions/${published.id}/mute`;
    120|     expect((await request(method, path)).status).toBe(401);
       |                                                  ^
    121|   }
    122|   await loginAsUser(member);

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/3]⎯

 Test Files  2 failed | 34 passed (36)
      Tests  3 failed | 147 passed (150)
   Start at  16:20:55
   Duration  50.11s (transform 1.37s, setup 13.64s, collect 14.58s, tests 103.15s, environment 10.12s, prepare 1.99s)
````
</details>

**12. Bash** 
````
cat src/testing/setup-tests.ts; sed -n 20,58p src/testing/test-utils.tsx; grep -rn "Cookies\|drop(db\|signed out" src/testing/mocks/handlers/__tests__/discussions-closed.test.ts src/testing/mocks/index.ts | head; yarn -s check-types; yarn -s lint
````
<details><summary>result, 1733 chars</summary>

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
````
</details>

**13. Bash** 
````
python3 - <<'EOF'
def sub(f,a,b,n=1):
    s=open(f).read(); assert s.count(a)==n,(a,s.count(a)); open(f,'w').write(s.replace(a,b))
D='src/testing/mocks/handlers/__tests__/'
f=D+'activity.test.ts'
s=open(f).read()
a=s.index("  expect(db.activity.getAll()"); b=s.index("test('signed out")
s=s[:a]+'''  const left = db.activity.getAll().map((entry) => entry.discussionId);
  expect(left).not.toContain(gone.id);
  expect(left).toContain(kept.id);
});

'''+s[b:]
s=s.replace("import { env }","import Cookies from 'js-cookie';\n\nimport { env }").replace("import { db } from '@/testing/mocks/db';","import { db } from '@/testing/mocks/db';\nimport { AUTH_COOKIE } from '@/testing/mocks/utils';")
s=s.replace("test('signed out gets 401', async () => {\n","test('signed out gets 401', async () => {\n  Cookies.remove(AUTH_COOKIE);\n")
open(f,'w').write(s)
f=D+'discussions-mute.test.ts'
s=open(f).read()
s=s.replace("import { env }","import Cookies from 'js-cookie';\n\nimport { env }").replace("import { db } from '@/testing/mocks/db';","import { db } from '@/testing/mocks/db';\nimport { AUTH_COOKIE } from '@/testing/mocks/utils';")
s=s.replace('''const heard = async''','''const mutesOf = (discussionId: string) =>
  db.mute.count({ where: { discussionId: { equals: discussionId } } });
const heard = async''')
s=s.replace("expect(db.mute.count()).toBe(1);\n    expect(await heard","expect(mutesOf(quiet.id)).toBe(1);\n    expect(await heard")
s=s.replace('''    expect(await request('DELETE', path)).toMatchObject(yes);
    expect(db.mute.count()).toBe(1);''','''    expect(await request('DELETE', path)).toMatchObject(yes);
    expect(mutesOf(id)).toBe(0);
    expect(mutesOf(draft.id)).toBe(1);''')
s=s.replace('''  for (const method of ['PUT', 'DELETE']) {
    const path''','''  Cookies.remove(AUTH_COOKIE);
  for (const method of ['PUT', 'DELETE']) {
    const path''')
s=s.replace('''  ).toBe(404);
  expect(db.mute.count()).toBe(0);''','''  ).toBe(404);
  expect(mutesOf(draft.id) + mutesOf(published.id)).toBe(0);''')
open(f,'w').write(s)
EOF
npx prettier --write src/testing/mocks/handlers/__tests__/*.ts >/dev/null; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | tail -30
````
<details><summary>result, 1936 chars</summary>

````
   ✓ does not show the message while the results load 724ms
   ✓ shows the plain empty state without a search 458ms
   ✓ does not show the message on a page past the end of the matches 700ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 131ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 159ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 2158ms
   ✓ orders the list by the chosen option and writes it to the address 1709ms
   ✓ labels the select from beside it 447ms
 ✓ src/lib/__tests__/auth-cache.test.tsx  (2 tests) 545ms
   ✓ after login nothing cached for the previous user is left 304ms
 ✓ src/features/users/api/__tests__/delete-user.test.tsx  (1 test) 341ms
   ✓ removing somebody forgets everything cached that may name them 340ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 27ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 517ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 196ms
 ✓ src/utils/__tests__/format.test.ts  (12 tests) 18ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 955ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 950ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 17ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-former.test.tsx  (1 test) 826ms
   ✓ the page calls somebody who left Former member 825ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 37ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 681ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 680ms

 Test Files  36 passed (36)
      Tests  150 passed (150)
   Start at  16:22:46
   Duration  53.45s (transform 1.81s, setup 17.20s, collect 15.96s, tests 105.59s, environment 11.35s, prepare 2.20s)
````
</details>

Checks and all 150 tests pass. Next, one test for the four places that show times, then the spec nodes.


**14. Bash** 
````
cat > src/app/routes/app/__tests__/times.test.tsx <<'EOF'
import dayjs from 'dayjs';

import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
} from '@/testing/test-utils';

import DiscussionRoute from '../discussions/discussion';
import DiscussionsRoute from '../discussions/discussions';
import UsersRoute from '../users';

// long past, so that the text does not depend on the day the test runs
const createdAt = new Date(2024, 2, 3, 14, 5).getTime();
const shown = '3 Mar 2024, 14:05';

const setup = async () => {
  const user = await createUser({ role: 'ADMIN', createdAt });
  const discussion = await createDiscussion({
    teamId: user.teamId,
    authorId: user.id,
    createdAt,
  });
  db.comment.create({
    discussionId: discussion.id,
    authorId: user.id,
    body: 'We agree',
    createdAt: dayjs(createdAt).add(1, 'day').valueOf(),
  });
  return { user, discussion };
};

test('the list of discussions', async () => {
  const { user } = await setup();
  await renderApp(<DiscussionsRoute />, { user });

  expect(
    await screen.findByText(shown, {}, { timeout: 4000 }),
  ).toBeInTheDocument();
});

test('a discussion and its comments', async () => {
  const { user, discussion } = await setup();
  await renderApp(<DiscussionRoute />, {
    user,
    path: '/app/discussions/:discussionId',
    url: `/app/discussions/${discussion.id}`,
  });

  expect(
    await screen.findByText(shown, {}, { timeout: 4000 }),
  ).toBeInTheDocument();
  expect(
    await screen.findByText('4 Mar 2024, 14:05', {}, { timeout: 4000 }),
  ).toBeInTheDocument();
});

test('the list of users', async () => {
  const { user } = await setup();
  await renderApp(<UsersRoute />, { user });

  expect(
    await screen.findByText(shown, {}, { timeout: 4000 }),
  ).toBeInTheDocument();
});
EOF
npx prettier --write src/app/routes/app/__tests__/*.tsx >/dev/null; yarn -s vitest run src/app/routes/app/__tests__ 2>&1 | tail -20; ls .env*; grep -o 'e2e[^ ]*' ../../.gitignore .gitignore 2>/dev/null
````
<details><summary>result, 1380 chars</summary>

````
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:23:24)
    at wrapper

 ✓ src/app/routes/app/__tests__/activity.test.tsx  (5 tests) 4088ms
   ✓ says who did what where and when, with a link 543ms
   ✓ shows 20 per page, and a page past the end the last one 957ms
   ✓ Mute on the page of a discussion silences it, Unmute brings it back 2105ms

 Test Files  2 passed (2)
      Tests  8 passed (8)
   Start at  16:23:48
   Duration  6.52s (transform 758ms, setup 908ms, collect 2.20s, tests 5.75s, environment 835ms, prepare 162ms)

.env
.env.example
.env.example-e2e
.gitignore:e2e/.auth/
````
</details>

**15. MarkChapter** 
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

**16. Bash** 
````
cd /work/bulletproof-react; ursus new --help; cat specgraph/nodes/policies/POL-COUNTS.json
````
<details><summary>result, 2692 chars</summary>

````
Create a node (validated against the schema before writing) and index it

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
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`
  -h, --help                         Print help

Required besides --title, by type:
  feature, layer   --description
  behavior         --expectation --verification
  decision         --statement --category --verification --rationale
  policy           --statement --severity --verification
  domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --statement --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-COUNTS",
  "type": "policy",
  "title": "Numbers of things stop at 99+",
  "statement": "Every number of things that the app shows, whatever is added later too, is exact up to 99 and `99+` above, followed by the noun: `1 comment`, `12 comments`, `99+ comments`. It is a rule of what the app shows; the API answers the exact number. Page numbers name a page and are not numbers of things. Decided for the owner: none is written `0 comments`. `formatCount` in src/utils/format.ts does this.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/utils/__tests__/format.test.ts",
      "asserts": [
        "
... [192 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react; cat > /tmp/graph.sh <<'EOF'
set -e
V='cd apps/react-vite && yarn vitest run'
FEED=src/testing/mocks/handlers/__tests__/activity.test.ts
MUTE=src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
PAGE=src/app/routes/app/__tests__/activity.test.tsx
ursus new feature ACTIVITY --title "See what is new, and mute what does not matter" --description "The Activity page, the record of what is done in discussions and each person's muting, in apps/react-vite including the mocked API." --parent APP

ursus new policy POL-ACTIVITY-COMPLETE --title "Whatever is done in a discussion shows up in the activity" --severity hard --parent ACTIVITY --link constrains:APP \
 --statement "Activity spares people asking each other what is new, so it is complete: whatever anybody does in a discussion, through whatever is added later too, is recorded as an entry of the activity (DOM-ACTIVITY), with a type of its own if none fits. Decided for the owner, what is not such a doing: a request that is refused or changes nothing; whatever happens to a draft, which only its author may know of (POL-DRAFT-PRIVATE); muting and unmuting, which concern nobody else; reading; and deleting the discussion, which takes its entries along." \
 --verification "$V $FEED" --assert "create, edit, comment, comment delete, close, reopen, pin and unpin each leave an entry" --assert "refused requests and requests that change nothing leave none" --assert "a draft leaves none until it is published"

ursus new policy POL-MUTED-SILENT --title "A muted discussion does not make itself heard" --severity hard --parent ACTIVITY --link constrains:APP \
 --statement "Whoever has muted a discussion does not find it in the activity, nor anywhere else where the app points out what is new, whatever is added later too (feeds, badges, counts of news, notifications, mails). It is personal: what others find is unchanged. Everywhere else, such as the list of discussions and its page, a muted discussion stays like any other. The message that answers one's own action is not pointing out news." \
 --verification "$V $MUTE" --assert "a muted discussion is absent from the activity of who muted it, and present for others"

ursus new policy POL-TIMES --title "Times read Today, Yesterday or a date" --severity hard --parent APP --link constrains:APP \
 --statement "Every time that the app shows, whatever is added later too, is written \`Today, 14:05\` or \`Yesterday, 14:05\` for the current and the previous calendar day of the viewer, and \`3 Mar 2026, 14:05\` for any other (day without leading zero, English month of three letters, 24 hour clock, the viewer's time zone). The API answers timestamps in milliseconds. formatDate in src/utils/format.ts does this. Decided for the owner: the day word is right at the moment the time is drawn; a page left open over midnight corrects it when it is drawn again." \
 --verification "$V src/utils/__tests__/format.test.ts src/app/routes/app/__tests__/times.test
... [6484 more characters]
````
<details><summary>result, 2102 chars</summary>

````
created nodes/features/ACTIVITY.json
created nodes/policies/POL-ACTIVITY-COMPLETE.json
created nodes/policies/POL-MUTED-SILENT.json
created nodes/policies/POL-TIMES.json
created nodes/domains/DOM-ACTIVITY.json
created nodes/api_contracts/API-ACTIVITY.json
created nodes/behaviors/ACT-API.json
created nodes/behaviors/ACT-PAGE.json
created nodes/domains/DOM-MUTE.json
created nodes/api_contracts/API-DISC-MUTE.json
created nodes/behaviors/DISC-API-MUTE.json
created nodes/behaviors/DISC-MUTE-UI.json
linked
formatted nodes/api_contracts/API-DISC-LIST.json
formatted nodes/domains/DOM-DISC-CLOSED.json
2 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, DOM-DISC-CLOSED, ACTIVITY, POL-ACTIVITY-COMPLETE, POL-MUTED-SILENT, POL-TIMES, DOM-ACTIVITY, API-ACTIVITY, ACT-API, ACT-PAGE, DOM-MUTE, API-DISC-MUTE, DISC-API-MUTE, DISC-MUTE-UI
Changed, but not in what they say: POL-DISC-CODE, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST
API-DISC-CLOSE	Close, reopen and refusals of a closed discussion	via DOM-DISC-CLOSED
DISC-API-CLOSE	The API closes, reopens and protects closed discussions	via DOM-DISC-CLOSED
DISC-CLOSE-UI	Close and reopen on the page; closed ones offer no change	via DOM-DISC-CLOSED

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
DOM-DISC-CLOSED	Closed discussion	binds 33 nodes
POL-ACTIVITY-COMPLETE	Whatever is done in a discussion shows up in the activity	binds 33 nodes
POL-MUTED-SILENT	A muted discussion does not make itself heard	binds 33 nodes
POL-TIMES	Times read Today, Yesterday or a date	binds 33 nodes
DOM-ACTIVITY	Activity entry	binds 33 nodes
DOM-MUTE	Muted discussion	binds 33 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

Graph is clean. Now I'm adding a test for every entry wording, then breaking the implementation on purpose to confirm the tests notice.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat >> src/app/routes/app/__tests__/activity.test.tsx <<'EOF'

test('words every kind of entry', async () => {
  const { user, discussion } = await setup({ entries: 0 });
  const verbs = {
    discussion_created: 'created',
    discussion_edited: 'edited',
    discussion_closed: 'closed',
    discussion_reopened: 'reopened',
    discussion_pinned: 'pinned',
    discussion_unpinned: 'unpinned',
    comment_added: 'commented on',
    comment_deleted: 'deleted a comment on',
  };
  Object.keys(verbs).forEach((type) =>
    db.activity.create({
      type,
      actorId: user.id,
      discussionId: discussion.id,
    }),
  );
  await open(user);

  await screen.findByRole('list', { name: 'activity' }, { timeout: 4000 });
  const sentences = items().map((item) => item.querySelector('p')!.textContent);
  expect(sentences.reverse()).toEqual(
    Object.values(verbs).map(
      (verb) => `${user.firstName} ${user.lastName} ${verb} Summer party`,
    ),
  );
});
EOF
npx prettier --write src/app/routes/app/__tests__/activity.test.tsx >/dev/null
cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/'
T=[H+'__tests__/activity.test.ts',H+'__tests__/discussions-mute.test.ts','src/app/routes/app/__tests__','src/utils/__tests__/format.test.ts']
M=[
 ('activity-log',H+'activity-log.ts','if (discussion.draft) return;',''),
 ('order',H+'activity.ts','b.createdAt - a.createdAt','a.createdAt - b.createdAt'),
 ('pagesize',H+'activity.ts','PAGE_SIZE = 20','PAGE_SIZE = 25'),
 ('team',H+'activity.ts','where: { teamId: { equals: user?.teamId } }','where: {}'),
 ('mutefilter',H+'activity.ts','!isMuted(id, user?.id)','true'),
 ('muteperuser',H+'muted.ts','userId: { equals: userId },',''),
 ('former',H+'activity.ts','presentAuthor(actorId, user?.teamId)','{firstName:"x",lastName:"y"}'),
 ('delentries',H+'discussions.ts','db.activity.deleteMany(ofIt);',''),
 ('delmutes',H+'discussions.ts','db.mute.deleteMany(ofIt);',''),
 ('noopedit',H+'discussions.ts','result!.title !== discussion.title ||','true ||'),
 ('commentdel',H+'comments.ts','if (result && discussion)','if (discussion && !discussion)'),
 ('pinrec',H+'discussions.ts',"pinned ? 'discussion_pinned' : 'discussion_unpinned',","'discussion_pinned',"),
 ('publishrec',H+'discussions.ts',"await recordActivity('discussion_created', result!, user.id);",''),
 ('mutevisible',H+'discussions.ts','const discussion = findVisibleDiscussion(discussionId, user);\n    if (!discussion) {\n      return notFound();\n    }\n    await setMuted','const discussion = db.discussion.findFirst({where:{id:{equals:discussionId}}})!;\n    await setMuted'),
 ('today','src/utils/format.ts',"`Today, ${day.format('HH:mm')}`","day.format('D MMM YYYY, HH:mm')"),
 ('yesterday','src/utils/format.ts',"now.subtract(1, 'day'), 'day'","now.subtract(2, 'day'), 'day'"),
 ('pastend','src/features/activity/components/activity-list.tsx','if (isPastEnd) {','if (false) {'),
 ('gc','src/features/activity/api
... [503 more characters]
````
<details><summary>result, 2003 chars</summary>

````
activity-log CAUGHT
order CAUGHT
pagesize CAUGHT
team CAUGHT
mutefilter CAUGHT
muteperuser CAUGHT
former CAUGHT
delentries CAUGHT
delmutes CAUGHT
noopedit CAUGHT
commentdel CAUGHT
pinrec CAUGHT
publishrec CAUGHT
mutevisible CAUGHT
today CAUGHT
yesterday CAUGHT
pastend CAUGHT
gc CAUGHT
nav CAUGHT
 M src/app/router.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/discussions/components/discussion-view.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M src/utils/__tests__/format.test.ts
 M src/utils/format.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/domains/DOM-DISC-CLOSED.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/__tests__/
?? src/app/routes/app/activity.tsx
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
?? src/testing/mocks/handlers/activity-log.ts
?? src/testing/mocks/handlers/activity.ts
?? src/testing/mocks/handlers/muted.ts
?? ../../specgraph/nodes/api_contracts/API-ACTIVITY.json
?? ../../specgraph/nodes/api_contracts/API-DISC-MUTE.json
?? ../../specgraph/nodes/behaviors/ACT-API.json
?? ../../specgraph/nodes/behaviors/ACT-PAGE.json
?? ../../specgraph/nodes/behaviors/DISC-API-MUTE.json
?? ../../specgraph/nodes/behaviors/DISC-MUTE-UI.json
?? ../../specgraph/nodes/domains/DOM-ACTIVITY.json
?? ../../specgraph/nodes/domains/DOM-MUTE.json
?? ../../specgraph/nodes/features/ACTIVITY.json
?? ../../specgraph/nodes/policies/POL-ACTIVITY-COMPLETE.json
?? ../../specgraph/nodes/policies/POL-MUTED-SILENT.json
?? ../../specgraph/nodes/policies/POL-TIMES.json
````
</details>

All 19 deliberate breakages were caught. Next, a run through the real app in a browser, including the repo's smoke e2e.


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat .env; ls e2e/.auth 2>/dev/null; mkdir -p /tmp/e2e; cat > /tmp/e2e/pw.config.cjs <<'EOF'
const base = require('@playwright/test');
EOF
cat > e2e/zz-tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';
import base from '../playwright.config';
export default defineConfig({
  ...base,
  testDir: '.',
  reporter: 'line',
  outputDir: '/tmp/e2e/out',
  use: { baseURL: 'http://localhost:3000', launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  webServer: { command: 'yarn dev --port 3000', port: 3000, cwd: '..', timeout: 60000 },
});
EOF
cat > e2e/tests/zz-activity.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('activity', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Summer party');
  await page.getByLabel('Body').fill('b');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByRole('list', { name: 'activity' })).toContainText('created Summer party');
  await page.screenshot({ path: '/tmp/e2e/activity.png' });
  await page.getByRole('link', { name: 'Summer party' }).click();
  await page.getByRole('button', { name: 'Mute' }).click();
  await expect(page.getByRole('button', { name: 'Unmute' })).toBeVisible();
  await page.screenshot({ path: '/tmp/e2e/discussion.png' });
  await page.reload();
  await expect(page.getByRole('button', { name: 'Unmute' })).toBeVisible();
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByText('No Activity Yet')).toBeVisible();
});
EOF
timeout 400 npx playwright test -c e2e/zz-tmp.config.ts 2>&1 | tail -40; git status --short --untracked-files=all . | grep -v '^ M'
````
<details><summary>result, 1309 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueuser.json

Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-activity.spec.ts:3:1 › activity
[1A[2K  4 passed (28.4s)
?? e2e/tests/zz-activity.spec.ts
?? e2e/zz-tmp.config.ts
?? src/app/routes/app/__tests__/activity.test.tsx
?? src/app/routes/app/__tests__/times.test.tsx
?? src/app/routes/app/activity.tsx
?? src/features/activity/api/get-activity.ts
?? src/features/activity/components/activity-list.tsx
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
?? src/testing/mocks/handlers/activity-log.ts
?? src/testing/mocks/handlers/activity.ts
?? src/testing/mocks/handlers/muted.ts
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm e2e/zz-tmp.config.ts e2e/tests/zz-activity.spec.ts
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**21. Read** 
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

**22. Read** 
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

**23. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log: Activity

- Guess (major): the request lists six types "so far" and also says "whatever anybody does in a discussion shows up". Pin and unpin are not in the list. I added `discussion_pinned` and `discussion_unpinned`.
- Guess (minor): drafts record nothing (POL-DRAFT-PRIVATE); publishing records `discussion_created`.
- Guess (minor): "muted in all answers" read as: every answer that holds a discussion, not only those of the mute endpoints.
- Repo (minor): the mock database is not emptied between tests of one file (`resetDb` only clears localStorage) and the auth cookie stays. My first API tests failed (3 of them) on leftovers; I scoped the assertions to their own records and removed the cookie for the 401 cases.
- Repo (minor): the Playwright config names no browser path; to use the preinstalled Chromium I ran e2e through a temporary config with `executablePath`, deleted afterwards.
- Repo (minor, not changed): `DELETE /comments/:id` in the mock API does not check the team, so an admin of another team can delete a comment by id (it would show as deleted by "Former member"); `GET /comments` does not check visibility either. Both predate this change.
EOF
cd /work/bulletproof-react/apps/react-vite; yarn -s check-types && yarn -s lint && echo TYPES_LINT_OK; yarn -s vitest run 2>&1 | tail -6; cd ../..; ursus check --strict; ursus fmt --check; git add -A; git status --short; git commit -q -F - <<'EOF'
Add Activity page, muting of discussions, and relative times

- GET /activity and /app/activity: what was done in the team's discussions
- PUT/DELETE /discussions/:id/mute, `muted` in every discussion answer
- All times read `Today, 14:05`, `Yesterday, 14:05` or `3 Mar 2026, 14:05`

Open decisions:
- Pin and unpin are listed (discussion_pinned/_unpinned); alternative: only the six named types (DOM-ACTIVITY)
- Drafts leave no entry, publishing counts as creation; alternative: show the author their draft doings (POL-ACTIVITY-COMPLETE)
- Refused and no-change requests leave no entry, nor does muting; alternative: record every request (POL-ACTIVITY-COMPLETE)
- One's own doings are in one's activity; alternative: only others' (DOM-ACTIVITY)
- Entries show the current title and name; alternative: those at the time (DOM-ACTIVITY)
- Muting allowed for every role, on closed discussions and drafts; alternative: published and open only (DOM-MUTE)
- DOM-DISC-CLOSED: "and so does reopening." became "and so does reopening, as does muting it (DOM-MUTE), which is personal and changes nothing in it."
- The day word is set when the time is drawn; alternative: redraw at midnight (POL-TIMES)
EOF
ursus sync --code apps/react-vite/src; echo sync=$?; git status --short; git log --oneline | head -1
````
<details><summary>result, 2474 chars</summary>

````
TYPES_LINT_OK

 Test Files  37 passed (37)
      Tests  154 passed (154)
   Start at  16:29:13
   Duration  55.59s (transform 1.75s, setup 16.94s, collect 17.95s, tests 110.05s, environment 11.62s, prepare 2.47s)

ok: 0 error(s), 0 warning(s)
M  apps/react-vite/src/app/router.tsx
A  apps/react-vite/src/app/routes/app/__tests__/activity.test.tsx
A  apps/react-vite/src/app/routes/app/__tests__/times.test.tsx
A  apps/react-vite/src/app/routes/app/activity.tsx
M  apps/react-vite/src/components/layouts/dashboard-layout.tsx
M  apps/react-vite/src/config/paths.ts
A  apps/react-vite/src/features/activity/api/get-activity.ts
A  apps/react-vite/src/features/activity/components/activity-list.tsx
A  apps/react-vite/src/features/discussions/api/mute-discussion.ts
M  apps/react-vite/src/features/discussions/components/discussion-view.tsx
A  apps/react-vite/src/features/discussions/components/mute-discussion.tsx
M  apps/react-vite/src/testing/mocks/db.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/activity.test.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
A  apps/react-vite/src/testing/mocks/handlers/activity-log.ts
A  apps/react-vite/src/testing/mocks/handlers/activity.ts
M  apps/react-vite/src/testing/mocks/handlers/comments.ts
M  apps/react-vite/src/testing/mocks/handlers/discussions.ts
M  apps/react-vite/src/testing/mocks/handlers/index.ts
A  apps/react-vite/src/testing/mocks/handlers/muted.ts
M  apps/react-vite/src/types/api.ts
M  apps/react-vite/src/utils/__tests__/format.test.ts
M  apps/react-vite/src/utils/format.ts
M  specgraph/graph.json
A  specgraph/nodes/api_contracts/API-ACTIVITY.json
M  specgraph/nodes/api_contracts/API-DISC-LIST.json
A  specgraph/nodes/api_contracts/API-DISC-MUTE.json
A  specgraph/nodes/behaviors/ACT-API.json
A  specgraph/nodes/behaviors/ACT-PAGE.json
A  specgraph/nodes/behaviors/DISC-API-MUTE.json
A  specgraph/nodes/behaviors/DISC-MUTE-UI.json
A  specgraph/nodes/domains/DOM-ACTIVITY.json
M  specgraph/nodes/domains/DOM-DISC-CLOSED.json
A  specgraph/nodes/domains/DOM-MUTE.json
A  specgraph/nodes/features/ACTIVITY.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/policies/POL-ACTIVITY-COMPLETE.json
M  specgraph/nodes/policies/POL-DISC-CODE.json
A  specgraph/nodes/policies/POL-MUTED-SILENT.json
A  specgraph/nodes/policies/POL-TIMES.json
ok: 0 of 1 change(s) break the spec/code rule
sync=0
1e64f9c Add Activity page, muting of discussions, and relative times
````
</details>

I built the Activity page, Mute and Unmute, and the new time format in `apps/react-vite`, including the mocked API, and updated the spec graph to match. It is all in one commit, `1e64f9c`.

**What's in it**
- **Activity** is in the navigation for everyone at `/app/activity`, 20 entries per page, newest first. `GET /activity` returns the fields you listed.
- **Mute and Unmute** are on the discussion page, personal to each user. Every answer that holds a discussion now has `muted`. The activity page is currently the only place that points out what is new.
- **Times** now read `Today, 14:05`, `Yesterday, 14:05` or `3 Mar 2026, 14:05` everywhere the app shows one.
- **Spec graph:** "complete", "muted stays silent" and the time format are now rules for the whole app, so later features have to follow them too.

**Decisions for you to check**
- **Pin and unpin** also appear in the activity, as `discussion_pinned` and `discussion_unpinned`. They weren't in your list, but you asked for it to be complete.
- **Drafts** leave no trace. Publishing one shows as "created".
- **What doesn't count:** refused requests, saves that change nothing, and muting are not listed.
- **Your own actions** appear in your activity too.
- **Current names:** entries show the discussion's current title and the person's current name, or "Former member" if they have left.
- **Muting** is open to every role, including on closed discussions and drafts. I added that exception to the closed-discussion rule.
- **Midnight:** a page left open overnight keeps saying "Today" until it is redrawn.

**Checks**

| Check | Result |
|---|---|
| Type check and lint | pass |
| Unit and integration tests | 154 of 154 pass |
| Breaking the new code on purpose (19 changes) | the tests caught every one |
| Browser run: existing e2e tests plus a temporary Activity and Mute test | 4 of 4 pass |
| `ursus check --strict` and `ursus sync` | pass |

The browser run used a temporary config pointing at the preinstalled Chromium, which I removed afterwards along with the temporary test.

**An existing problem I did not fix:** in the mocked API, an admin from another team can delete a comment if they know its ID, and reading comments doesn't check who may see the discussion. A real backend should check both. It's noted in `/work/handoff/worklog.md`.
