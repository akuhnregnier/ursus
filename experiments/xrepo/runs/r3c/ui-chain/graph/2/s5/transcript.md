# 2 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git status --short; git log --oneline | head -3; ls . specgraph apps/react-vite .claude/skills /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 13529 chars</summary>

````
1ba8539 Add answers and comment reports
13c6b35 Add the Activity page, muting of discussions and relative times
cadebc7 Add closed discussions, ask before publishing, comment counts, Former member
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
dist
e2e
generators
index.html
mock-server.ts
mocked-db.json
node_modules
package.json
playwright.config.ts
plopfile.cjs
postcss.config.cjs
public
src
tailwind.config.cjs
test-results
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
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and build
... [11029 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 18252 chars</summary>

````
# Nodes

APP [feature]: Bulletproof React app
  ACTIVITY [feature]: Activity and muting
    ACTIVITY-API [behavior]: API records and lists the activity
    ACTIVITY-UI [behavior]: The Activity page says who did what where
    API-ACTIVITY [api_contract]: GET /activity
    API-DISC-MUTE [api_contract]: Muted field and the mute endpoints
    MUTE-API [behavior]: API mutes discussions per person
    MUTE-UI [behavior]: Mute and Unmute on a discussion's page
  ANSWER [feature]: Answers
    ANSWER-API [behavior]: API marks and unmarks the answer
    ANSWER-UI [behavior]: Mark as answer, Unmark answer and the words Answer and Answered
    API-ANSWER [api_contract]: Answer endpoints, isAnswer and answered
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
... [15752 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; git ls-files src e2e | grep -v '\.stories' 
````
<details><summary>result, 11881 chars</summary>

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
... [9381 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; ursus search dashboard comment 'team' | head -60; cat specgraph/graph.json | head -60; ls specgraph/nodes; cat /opt/ursus/docs/node-types.md
````
<details><summary>result, 8392 chars</summary>

````
no node contains dashboard and comment and team
{
  "specgraphVersion": "1.0.0",
  "root": "APP",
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
api_contracts
behaviors
decisions
domains
features
policies
# Node types

There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`decision`, `domain`, `policy`, `foundation`) are the core ones; the others are extensions.

All node schemas set `additionalProperties: false`: a field that is not listed for a type is an error.

## Fields common to every node

| Field | Rule |
|---|---|
| `$schema` | optional; when present exactly `https://ursus.invalid/schemas/node.schema.json` |
| `id` | required, see [identifiers](concepts.md#identifiers) |
| `type` | required, one of the 14 types |
| `title` | required, 3 to 140 characters (grouping and behavior: at most 100) |
| `links` | optional object of [edge lists](edge-types.md) |
| `metadata` | optional, informative: `rationale`, `notes`, `owner`, `tags[]`, `rejected_alternatives[]` (each `{title >= 3 chars, reason >= 10 chars}`) |

## Summary matrix

Required fields per kind 
... [5892 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/dashboard.tsx app/routes/app/activity.tsx app/router.tsx testing/mocks/handlers/{activity,comments,index,users}.ts testing/mocks/db.ts testing/mocks/utils.ts
````
<details><summary>result, 24813 chars</summary>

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
import { ContentLayout } from '@/components/layouts';
import { ActivityList } from '@/features/activity/components/activity-list';

const ActivityRoute = () => {
  return (
    <ContentLayout title="Activity">
      <ActivityList />
    </ContentLayout>
  );
};

export default ActivityRoute;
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
  
... [22313 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/api/{create-comment,delete-comment}.ts features/comments/components/create-comment.tsx components/ui/form/{form,form-drawer,discard-changes-guard,textarea,field-wrapper}.tsx components/ui/form/form-changes-context.ts utils/format.ts types/api.ts
````
<details><summary>result, 19765 chars</summary>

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
   
... [17265 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react; ursus context POL-DISC-CODE ACTIVITY-UI ACTIVITY-API API-ACTIVITY 2>&1 | grep -v '^$' | head -150; cat specgraph/nodes/features/APP.json; ls specgraph/nodes/*
````
<details><summary>result, 15137 chars</summary>

````
# POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work
All work on the app is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', confirms 'Publish' after 'Submit' in the create form, and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.
# ACTIVITY-UI [behavior]: The Activity page says who did what where
When a user opens 'Activity' in the navigation (/app/activity, for every role), the page lists the entries of GET /activity, each as a sentence such as 'Ann Lee commented on Summer party' with the discussion's title linking to the discussion, and the time.
- The sentences are '<name> <verb> <title>' with the verbs: created, edited, commented on, deleted a comment on, closed, reopened, pinned, unpinned, marked an answer in, unmarked the answer in.
- 20 entries per page with the app's pagination and the page in the address (?page=N, none for page 1); a page past the end shows the last page. Without entries the page says 'No Activity Yet'.
- Each visit loads the current entries; nothing loaded on an earlier visit is shown.
Rules: the shared ones, POL-DRAFT-PRIVATE, POL-NO-SUCCESS, POL-FORM-DISCARD, POL-CLOSED-FROZEN, POL-ASK-IRREVERSIBLE, POL-COUNTS, POL-FORMER-MEMBER, POL-ACTIVITY-COMPLETE, POL-MUTE-QUIET, POL-TIMES, POL-REPORT-PRIVATE
In: ACTIVITY
Depends on: ACTIVITY-AP
... [12637 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/activity/api/get-activity.ts features/activity/components/activity-list.tsx features/discussions/api/{delete-discussion,publish-discussion,mute-discussion,create-discussion}.ts features/users/api/delete-user.ts lib/react-query.ts lib/auth.tsx testing/test-utils.tsx
````
<details><summary>result, 15249 chars</summary>

````
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { Activity, Meta } from '@/types/api';

export const getActivity = ({ page = 1 }: { page?: number } = {}): Promise<{
  data: Activity[];
  meta: Meta;
}> => {
  return api.get('/activity', { params: { page } });
};

export const getActivityQueryOptions = (page: number) => {
  return queryOptions({
    queryKey: ['activity', page],
    queryFn: () => getActivity({ page }),
    // others act at any time: nothing of an earlier visit is shown
    gcTime: 0,
  });
};

export const useActivity = ({ page }: { page: number }) => {
  return useQuery(getActivityQueryOptions(page));
};
import { Navigate, useSearchParams } from 'react-router';

import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { TablePagination } from '@/components/ui/table/pagination';
import { paths } from '@/config/paths';
import { Activity, ActivityType } from '@/types/api';
import { formatDate } from '@/utils/format';

import { useActivity } from '../api/get-activity';

const verbs: Record<ActivityType, string> = {
  discussion_created: 'created',
  discussion_edited: 'edited',
  comment_added: 'commented on',
  comment_deleted: 'deleted a comment on',
  discussion_closed: 'closed',
  discussion_reopened: 'reopened',
  discussion_pinned: 'pinned',
  discussion_unpinned: 'unpinned',
  answer_marked: 'marked an answer in',
  answer_unmarked: 'unmarked the answer in',
};

const ActivityEntry = ({ entry }: { entry: Activity }) => (
  <li className="flex flex-wrap items-baseline justify-between gap-2 px-4 py-3">
    <p>
      {entry.actorName} {verbs[entry.type]}{' '}
      <Link to={paths.app.discussion.getHref(entry.discussionId)}>
        {entry.discussionTitle}
      </Link>
    </p>
    <span className="text-xs text-muted-foreground">
      {formatDate(entry.createdAt)}
    </span>
  </li>
);

export const ActivityList = () => {
  const [searchParams] = useSearchParams();
  const value = Number(searchParams.get('page'));
  const page = Number.isInteger(value) && value > 0 ? value : 1;
  const activityQuery = useActivity({ page });

  if (activityQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  if (!activityQuery.data) return null;

  const { data, meta } = activityQuery.data;

  // e.g. after a discussion with many entries was 
... [12749 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/__tests__/activity.test.tsx testing/data-generators.ts testing/setup-tests.ts; head -80 testing/mocks/handlers/__tests__/activity.test.ts; cat app/routes/app/root.tsx components/layouts/content-layout.tsx config/paths.ts components/ui/link/link.tsx app/provider.tsx lib/api-client.ts; cat ../e2e/tests/smoke.spec.ts
````
<details><summary>result, 17140 chars</summary>

````
import { DashboardLayout } from '@/components/layouts';
import { paths } from '@/config/paths';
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
import { ActivityType } from '@/types/api';

import ActivityRoute from '../activity';

const PATH = '/app/activity';

const setup = async (role = 'ADMIN') => {
  const user = await createUser({ role, firstName: 'Ann', lastName: 'Lee' });
  const discussion = await createDiscussion({
    title: 'Summer party',
    teamId: user.teamId,
    authorId: user.id,
  });
  const seed = (type: ActivityType, createdAt: number) =>
    db.activity.create({
      type,
      createdAt,
      actorId: user.id,
      discussionId: discussion.id,
    });
  return { user, discussion, seed };
};

const render = (user: object, url = PATH, ui = <ActivityRoute />) =>
  renderApp(ui, {
    user,
    path: PATH,
    url,
    routes: [{ path: '/', element: <p>Home page</p> }],
  });

const entries = () =>
  within(screen.getByRole('list', { name: 'Activity' })).getAllByRole(
    'listitem',
  );

test('each type has its sentence, the link and the time, newest first', async () => {
  const { user, discussion, seed } = await setup();
  const types: [ActivityType, string][] = [
    ['discussion_created', 'created'],
    ['discussion_edited', 'edited'],
    ['comment_added', 'commented on'],
    ['comment_deleted', 'deleted a comment on'],
    ['discussion_closed', 'closed'],
    ['discussion_reopened', 'reopened'],
    ['discussion_pinned', 'pinned'],
    ['discussion_unpinned', 'unpinned'],
    ['answer_marked', 'marked an answer in'],
    ['answer_unmarked', 'unmarked the answer in'],
  ];
  types.forEach(([type], index) =>
    seed(type, new Date(2024, 0, 1, 14, index).getTime()),
  );

  await render(user);

  await screen.findByRole('list', { name: 'Activity' });
  expect(entries().map((entry) => entry.textContent)).toEqual(
    types
      .map(
        ([, verb], index) =>
          `Ann Lee ${verb} Summer party1 Jan 2024, 14:0${index}`,
      )
      .reverse(),
  );
  expect(
    within(entries()[0]).getByRole('link', { name: 'Summer party' }),
  ).toHaveAttribute('href', paths.app.discussion.getHref(discussion.id));
});

test.each(['ADMIN', 'USER'])(
  'the navigation of a %s leads to the page',
  async (role) => {
    const { user } = await setup(role);
    await render(
      user,
      PATH,
      <Dashboar
... [14640 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react; cat specgraph/nodes/behaviors/ACTIVITY-UI.json specgraph/nodes/policies/POL-DISC-CODE.json | head -90; ursus new behavior --help; grep -n "delete" -A40 apps/react-vite/src/testing/mocks/handlers/discussions.ts | grep -n comment
````
<details><summary>result, 5068 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ACTIVITY-UI",
  "type": "behavior",
  "title": "The Activity page says who did what where",
  "expectation": "When a user opens 'Activity' in the navigation (/app/activity, for every role), the page lists the entries of GET /activity, each as a sentence such as 'Ann Lee commented on Summer party' with the discussion's title linking to the discussion, and the time.",
  "constraints": [
    "The sentences are '<name> <verb> <title>' with the verbs: created, edited, commented on, deleted a comment on, closed, reopened, pinned, unpinned, marked an answer in, unmarked the answer in.",
    "20 entries per page with the app's pagination and the page in the address (?page=N, none for page 1); a page past the end shows the last page. Without entries the page says 'No Activity Yet'.",
    "Each visit loads the current entries; nothing loaded on an earlier visit is shown."
  ],
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx",
      "asserts": [
        "the navigation of admins and members leads to the page",
        "every type has its sentence, the link to the discussion and the time",
        "paging, page past the end, empty page and reload on each visit"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "ACTIVITY-API"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-DISC-CODE",
  "type": "policy",
  "title": "Codebase conventions for the discussions work",
  "statement": "All work on the app is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', confirms 'Publish' after 'Submit' in t
... [2568 more characters]
````
</details>

I've read the graph and code. Now I'm writing the spec nodes for the dashboard, then the code and tests.


**11. Bash** 
````
cd /work/bulletproof-react; set -e
T='cd apps/react-vite && yarn vitest run'
ursus new feature HOME --title "Dashboard: what is going on" --description "The page behind 'Dashboard' (/app) shows the team's recent comments and the team in numbers, below the greeting it had." --parent APP
ursus new api_contract API-HOME --title "GET /home" --parent HOME \
 --statement "GET {API_URL}/home answers any signed-in user, whatever the role, with 200 { news: News[], numbers: { discussions, openQuestions, comments, members } } about the caller's team; 401 signed out. A News is { discussionId, title, lastCommentBy, lastCommentAt, closed }: title is the discussion's title now, lastCommentBy a first and last name ('Former member' per POL-FORMER-MEMBER) and nothing else about the person, lastCommentAt that comment's createdAt, closed whether the discussion is closed. The numbers are exact." \
 --verification "$T src/testing/mocks/handlers/__tests__/home.test.ts" --assert "401 signed out; the shape of the answer, for admins and members"
ursus new behavior HOME-API --title "API picks the news and counts the team" --parent HOME --link implements:API-HOME --link depends_on:MUTE-API \
 --expectation "When a client reads /home, the mocked API answers with the news and the numbers of the caller's team as API-HOME says." \
 --constraint "News: for each discussion of the team take the latest comment written by somebody other than the caller (a former member is somebody else; the caller's own comments are ignored, also when they are later). Those not older than 7 times 24 hours are listed, newest first (comments of the same millisecond: the later recorded first), 5 at most, one entry per discussion." \
 --constraint "Muted discussions are not in the news (POL-MUTE-QUIET); closed ones are." \
 --constraint "Numbers: discussions are the team's published ones; openQuestions those of them without an answer, closed ones included; comments those on them; members the users of the team, admins and the caller included. Drafts count for nobody, their author included, so that everyone gets the same numbers. The numbers say what the team has, not what is new: muted discussions are counted." \
 --verification "$T src/testing/mocks/handlers/__tests__/home.test.ts" \
 --assert "latest comment by somebody else decides name, time and order; own comments are ignored" --assert "7 times 24 hours limit, at most 5, one per discussion" --assert "other teams, drafts and muted discussions are not in the news; closed ones are; muting by somebody else hides nothing" --assert "former member named Former member" --assert "each number, of the own team only, drafts left out, muted and closed counted"
ursus new behavior HOME-UI --title "The Dashboard shows the news and the team in numbers" --parent HOME --link depends_on:HOME-API \
 --expectation "When a user opens 'Dashboard' (/app, every role), below the greeting the page shows the news under the heading 'News' and the numbers of GET /home under the h
... [2336 more characters]
````
<details><summary>result, 3313 chars</summary>

````
created nodes/features/HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-UI.json
created nodes/behaviors/HOME-REPLY.json
linked
ok: 0 error(s), 0 warning(s)
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts
  for HOME-API, API-HOME
  - latest comment by somebody else decides name, time and order; own comments are ignored
  - 7 times 24 hours limit, at most 5, one per discussion
  - other teams, drafts and muted discussions are not in the news; closed ones are; muting by somebody else hides nothing
  - former member named Former member
  - each number, of the own team only, drafts left out, muted and closed counted
  - 401 signed out; the shape of the answer, for admins and members
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx
  for HOME-UI, HOME-REPLY
  - greeting and both headings, for admins and members
  - each entry has linked title, name and time, in the API's order; 'Nothing new' without entries
  - the four numbers with their words, singular and 99+
  - loads again on each visit
  - Send adds a comment to that discussion, closes the form, updates the page, no success message
  - empty reply refused
  - Cancel and another Reply ask only for typed text; leaving the page asks
  - no Reply on closed; the form and text stay after a refusal and when the entry drops out
  - Send and Cancel disabled while sending
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint
  for POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts src/app/routes/app/discussions/__tests__/draft-session.test.tsx
  for POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/drafts.test.tsx
  for POL-NO-SUCCESS, POL-ASK-IRREVERSIBLE
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx
  for POL-FORM-DISCARD
cd apps/react-vite && yarn playwright test drafts.spec.ts
  for POL-FORM-DISCARD
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
  for POL-CLOSED-FROZEN
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts src/testing/mocks/handlers/__tests__/reports.test.ts src/ap
... [813 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; set -e
cat >> types/api.ts <<'EOF'

export type News = {
  discussionId: string;
  title: string;
  // of the latest comment by somebody other than the signed-in user
  lastCommentBy: string;
  lastCommentAt: number;
  closed: boolean;
};

export type TeamNumbers = {
  discussions: number;
  openQuestions: number;
  comments: number;
  members: number;
};

export type Home = {
  news: News[];
  numbers: TeamNumbers;
};
EOF
cat > testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  isAnswered,
  isMutedBy,
  networkDelay,
  presentAuthor,
  requireAuth,
} from '../utils';

const NEWS_LIMIT = 5;
const NEWS_AGE = 7 * 24 * 60 * 60 * 1000;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const where = { teamId: { equals: user?.teamId } };
      // drafts count for nobody, so that everyone gets the same numbers
      const discussions = db.discussion
        .findMany({ where })
        .filter((discussion) => !discussion.draft);
      const byId = new Map(discussions.map((d) => [d.id, d]));
      const comments = db.comment
        .getAll()
        .filter((comment) => byId.has(comment.discussionId));

      const since = Date.now() - NEWS_AGE;
      const listed = new Set<string>();
      const news = comments
        .filter(
          (comment) =>
            comment.authorId !== user?.id &&
            comment.createdAt >= since &&
            !isMutedBy(user?.id, comment.discussionId),
        )
        // the later recorded first among those of the same millisecond
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt)
        // the latest one of each discussion
        .filter((comment) => {
          if (listed.has(comment.discussionId)) return false;
          listed.add(comment.discussionId);
          return true;
        })
        .slice(0, NEWS_LIMIT)
        .map((comment) => {
          const discussion = byId.get(comment.discussionId)!;
          const author = presentAuthor(comment.authorId, user?.teamId);
          return {
            discussionId: discussion.id,
            title: discussion.title,
            lastCommentBy: `${author.firstName} ${author.lastName}`,
            lastCommentAt: comment.createdAt,
            closed: discussion.closed,
          };
        });

      return HttpResponse.json({
        news,
        numbers: {
          discussions: discussions.length,
          openQuestions: discussions.filter((d) => !isAnswered(d.id)).length,
          comments: comments.length,
          members: db.user.count({ where }),
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message
... [24575 more characters]
````
<details><summary>result, 2785 chars</summary>

````
export * from './form';
export * from './input';
export * from './select';
export * from './textarea';
export * from './form-drawer';
export * from './label';
export * from './switch';
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/use-form-changes.ts
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/behaviors/HOME-UI.json
?? ../../specgraph/nodes/features/HOME.json
+ Received

- 2
+ 9

 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:252:30
    250|   await press('Discard');
    251|   expect(field()).not.toBeInTheDocument();
    252|   expect(db.comment.count()).toBe(2);
       |                              ^
    253| });
    254| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/4]⎯

 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > keeps the form and the text when the discussion is closed meanwhile
AssertionError: expected 11 to be 1 // Object.is equality

- Expected
+ Received

- 1
+ 11

 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:297:32
    295|     }
    296|     expect(field()).toHaveValue('too late');
    297|     expect(db.comment.count()).toBe(1);
       |                                ^
    298|   },
    299| );

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/4]⎯

 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > keeps the form and the text when the discussion is gone from the news meanwhile
AssertionError: expected 12 to be 1 // Object.is equality

- Expected
+ Received

- 1
+ 12

 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:297:32
    295|     }
    296|     expect(field()).toHaveValue('too late');
    297|     expect(db.comment.count()).toBe(1);
       |                                ^
    298|   },
    299| );

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[4/4]⎯

 Test Files  1 failed | 1 passed (2)
      Tests  4 failed | 17 passed (21)
   Start at  01:20:31
   Duration  8.69s (transform 527ms, setup 855ms, collect 1.05s, tests 8.91s, environment 437ms, prepare
... [285 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
p='src/app/routes/app/__tests__/dashboard.test.tsx'; s=open(p).read()
s=s.replace("""const render = (user: object) =>
  renderApp(<DashboardRoute />, {""","""const commentsOn = (discussionId: string) =>
  db.comment.findMany({ where: { discussionId: { equals: discussionId } } });

// with the notifications, to see what the page says
const render = (user: object) =>
  renderApp(
    <>
      <Notifications />
      <DashboardRoute />
    </>,
    {""")
s=s.replace("""    routes: [{ path: '/', element: <p>Elsewhere</p> }],
  });
""","""    routes: [{ path: '/', element: <p>Elsewhere</p> }],
    },
  );
""")
s=s.replace("""  await renderApp(
    <>
      <Notifications />
      <DashboardRoute />
    </>,
    { user: me, path: PATH, url: PATH },
  );
  await newsList();""","""  await render(me);
  await newsList();""")
s=s.replace("""  await add('Party');
  await render(me);
  await newsList();

  await reply('Party');
  await press('Send');""","""  const party = await add('Party');
  await render(me);
  await newsList();

  await reply('Party');
  await press('Send');""")
s=s.replace("""  expect(field()).toBeInTheDocument();
  expect(db.comment.count()).toBe(1);""","""  expect(field()).toBeInTheDocument();
  expect(commentsOn(party.id)).toHaveLength(1);""")
s=s.replace("""  await add('Party');
  await add('Other', Date.now() - 1000);
  const { router }""","""  const party = await add('Party');
  const other = await add('Other', Date.now() - 1000);
  const { router }""")
s=s.replace("""  expect(db.comment.count()).toBe(2);""","""  expect(commentsOn(party.id)).toHaveLength(1);
  expect(commentsOn(other.id)).toHaveLength(1);""")
a=s.index("""    // the reloaded numbers""")
s=s[:a]+"""    if (what === 'closed') {
      await screen.findByText('Discussion is closed', undefined, WAIT);
    } else {
      // the numbers show that the news have been loaded again
      await screen.findByText('0 discussions', undefined, WAIT);
    }
    await waitFor(
      () =>
        expect(screen.getByRole('button', { name: 'Send' })).toBeEnabled(),
      WAIT,
    );
    expect(field()).toHaveValue('too late');
    expect(commentsOn(party.id)).toHaveLength(1);

    // the loaded news say that there is nothing to reply to any more
    await press('Cancel');
    await press('Discard');
    await waitFor(
      () =>
        expect(
          screen.queryByRole('button', { name: 'Reply' }),
        ).not.toBeInTheDocument(),
      WAIT,
    );
  },
);
"""
open(p,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/dashboard.test.tsx >/dev/null; yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx 2>&1 | grep -v '^ *$' | head -60
````
<details><summary>result, 4580 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run src/app/routes/app/__tests__/dashboard.test.tsx
WebSocket server error: Port is already in use
 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite
stderr | src/app/routes/app/__tests__/dashboard.test.tsx > loads the current data on each visit
Warning: An update to RouterProvider inside a test was not wrapped in act(...).
When testing, code that causes React state updates should be wrapped into act(...):
act(() => {
  /* fire events that update state */
});
/* assert on the output */
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:23:24)
    at wrapper
stderr | src/app/routes/app/__tests__/dashboard.test.tsx > loads the current data on each visit
Warning: An update to RouterProvider inside a test was not wrapped in act(...).
When testing, code that causes React state updates should be wrapped into act(...):
act(() => {
  /* fire events that update state */
});
/* assert on the output */
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query
... [2080 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx --silent 2>&1 | grep -v '^ *$' | grep -B5 -A40 -E '✓|✗|×|FAIL' | head -80
````
<details><summary>result, 3450 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run src/app/routes/app/__tests__/dashboard.test.tsx --silent
WebSocket server error: Port is already in use
 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx  (13 tests | 1 failed) 10768ms
   ✓ greets a ADMIN and shows both headings 505ms
   ✓ greets a USER and shows both headings 447ms
   ✓ lists each news with linked title, name and time, latest first 455ms
   ✓ loads the current data on each visit 653ms
   ✓ Send adds the comment, closes the form and updates the page quietly 940ms
   ✓ does not send an empty reply 465ms
   ✓ asks before typed text is lost, and only then 741ms
   ✓ offers no Reply on a closed discussion 432ms
   × keeps the form and the text when the discussion is closed meanwhile 4485ms
     → Found multiple elements with the text: Discussion is closed
Here are the matching elements:
Ignored nodes: comments, script, style
[36m<p[39m
  [33mclass[39m=[32m"mt-1 text-sm text-gray-500"[39m
[36m>[39m
  [0mDiscussion is closed[0m
[36m</p>[39m
Ignored nodes: comments, script, style
[36m<p[39m
  [33mclass[39m=[32m"mt-1 text-sm text-gray-500"[39m
[36m>[39m
  [0mDiscussion is closed[0m
[36m</p>[39m
(If this is intentional, then use the `*AllBy*` variant of the query (like `queryAllByText`, `getAllByText`, or `findAllByText`)).
Ignored nodes: comments, script, style
[36m<body[39m
  [33mstyle[39m=[32m""[39m
[36m>[39m
  [36m<div>[39m
    [36m<div[39m
      [33maria-live[39m=[32m"assertive"[39m
      [33mclass[39m=[32m"pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6"[39m
    [36m>[39m
      [36m<div[39m
        [33mclass[39m=[32m"flex w-full flex-col items-center space-y-4 sm:items-end"[39m
      [36m>[39m
        [36m<div[39m
          [33mclass[39m=[32m"pointer-events-auto w-full max-w-sm overflow-hidden rounded-lg bg-white shadow-lg ring-1 ring-black/5"[39m
        [36m>[39m
          [36m<div[39m
            [33maria-label[39m=[32m"Error"[39m
            [33mclass[39m=[32m"p-4"[39m
            [33mrole[39m=[32m"alert"[39m
          [36m>[39m
            [36m<div[39m
              [33mclass[39m=[32m"flex items-start"[39m
            [36m>[39m
              [36m<div[39m
                [33mclass[39m=[32m"shrink-0"[39m
--
        [36m</section>[39m
      [36m</div>
... [950 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
p='src/app/routes/app/__tests__/dashboard.test.tsx'; s=open(p).read()
a=s.index('// with the notifications'); b=s.index('const newsList')
s=s[:a]+"""const render = (user: object) =>
  renderApp(<DashboardRoute />, {
    user,
    path: PATH,
    url: PATH,
    routes: [{ path: '/', element: <p>Elsewhere</p> }],
  });

"""+s[b:]
s=s.replace("import { Notifications } from '@/components/ui/notifications';\n","")
open(p,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/dashboard.test.tsx >/dev/null; for i in 1 2; do yarn vitest run --silent 2>&1 | grep -E '×|FAIL|Test Files|Tests ' ; done; yarn check-types | tail -3; yarn lint | tail -5
````
<details><summary>result, 268 chars</summary>

````
 Test Files  43 passed (43)
      Tests  199 passed (199)
 Test Files  43 passed (43)
      Tests  199 passed (199)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.62s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 13.24s.
````
</details>

Unit and integration tests, types and lint pass. Next I'm breaking each stated property on purpose to confirm that a test catches it.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > /tmp/mut.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/home.ts';N='src/features/home/components/news-list.tsx';R='src/features/comments/components/reply-form.tsx';Q='src/features/home/api/get-home.ts';D='src/app/routes/app/dashboard.tsx';T='src/features/home/components/team-numbers.tsx'
M=[(H,"comment.authorId !== user?.id &&",""),(H,"createdAt >= since &&","createdAt >= 0 &&"),(H,"7 * 24","8 * 24"),(H,"NEWS_LIMIT = 5","NEWS_LIMIT = 6"),(H,"!isMutedBy(user?.id, comment.discussionId)","true"),
(H,"if (listed.has(comment.discussionId)) return false;",""),(H,"b.createdAt - a.createdAt","a.createdAt - b.createdAt"),(H,".filter((discussion) => !discussion.draft)",""),(H,"findMany({ where })","getAll()"),
(H,".filter((comment) => byId.has(comment.discussionId));",";"),(H,"db.user.count({ where })","db.user.count()"),(H,".filter((d) => !isAnswered(d.id))",""),(H,"closed: discussion.closed","closed: false"),(H,"if (error) {","if (false) {"),
(H,"presentAuthor(comment.authorId, user?.teamId)","db.user.findFirst({where:{id:{equals:comment.authorId}}}) ?? {firstName:'',lastName:''}"),
(Q,"gcTime: 0,",""),(D,"Welcome <b>","Welcome <b hidden>x"),(N,"Nothing new","None"),(N,"formatDate(item.lastCommentAt)","item.lastCommentAt"),(N,"item.lastCommentBy","''"),(N,"getHref(item.discussionId)","getHref('x')"),
(T,"numbers.members, 'member'","numbers.members, 'person'"),(T,"formatCount(numbers.comments, 'comment')","`${numbers.comments} comments`"),
(R,"{ onSuccess: onSent, onError: onRefused }","{ onError: onRefused }"),(R,"onError: onRefused","onError: () => {}"),(N,"      reload();\n",""),(R,"disabled={createCommentMutation.isPending}\n              onClick","onClick"),(R,"isLoading={createCommentMutation.isPending}\n              disabled={createCommentMutation.isPending}",""),
(N,"disabled={isSending}",""),(N,"if (hasChanges()) setRequested","if (false) setRequested"),(N,"if (hasChanges()) setRequested","if (true) setRequested"),(N,"hasChanges={hasChanges}","hasChanges={() => false}"),
(N,"!item.closed && ",""),(N,"entries.splice(reply.index, 0, reply.item);",""),
(R,"useCreateComment({ discussionId })","useCreateComment({ discussionId, mutationConfig: { onSuccess: () => useNotifications.getState().addNotification({type:'success',title:'Comment Created'}) } })")]
for f,a,b in M:
    o=open(f).read()
    if a not in o: print('NOMATCH',f,a);continue
    n=o.replace(a,b,1)
    if 'useNotifications.' in b: n="import { useNotifications } from '@/components/ui/notifications';\n"+n
    open(f,'w').write(n)
    r=subprocess.run('yarn vitest run --silent dashboard.test home.test',shell=True,capture_output=True)
    open(f,'w').write(o)
    print('caught' if r.returncode else 'SURVIVED',f.split('/')[-1],a[:50].replace('\n',' '),'->',b[:30],flush=True)
EOF
python3 /tmp/mut.py; git status --short
````
<details><summary>result, 3014 chars</summary>

````
caught home.ts comment.authorId !== user?.id && -> 
caught home.ts createdAt >= since && -> createdAt >= 0 &&
caught home.ts 7 * 24 -> 8 * 24
caught home.ts NEWS_LIMIT = 5 -> NEWS_LIMIT = 6
caught home.ts !isMutedBy(user?.id, comment.discussionId) -> true
caught home.ts if (listed.has(comment.discussionId)) return false -> 
caught home.ts b.createdAt - a.createdAt -> a.createdAt - b.createdAt
caught home.ts .filter((discussion) => !discussion.draft) -> 
caught home.ts findMany({ where }) -> getAll()
caught home.ts .filter((comment) => byId.has(comment.discussionId -> ;
caught home.ts db.user.count({ where }) -> db.user.count()
caught home.ts .filter((d) => !isAnswered(d.id)) -> 
caught home.ts closed: discussion.closed -> closed: false
caught home.ts if (error) { -> if (false) {
caught home.ts presentAuthor(comment.authorId, user?.teamId) -> db.user.findFirst({where:{id:{
caught get-home.ts gcTime: 0, -> 
caught dashboard.tsx Welcome <b> -> Welcome <b hidden>x
caught news-list.tsx Nothing new -> None
caught news-list.tsx formatDate(item.lastCommentAt) -> item.lastCommentAt
caught news-list.tsx item.lastCommentBy -> ''
caught news-list.tsx getHref(item.discussionId) -> getHref('x')
caught team-numbers.tsx numbers.members, 'member' -> numbers.members, 'person'
caught team-numbers.tsx formatCount(numbers.comments, 'comment') -> `${numbers.comments} comments`
caught reply-form.tsx { onSuccess: onSent, onError: onRefused } -> { onError: onRefused }
caught reply-form.tsx onError: onRefused -> onError: () => {}
caught news-list.tsx       reload();  -> 
caught reply-form.tsx disabled={createCommentMutation.isPending}         -> onClick
caught reply-form.tsx isLoading={createCommentMutation.isPending}        -> 
caught news-list.tsx disabled={isSending} -> 
caught news-list.tsx if (hasChanges()) setRequested -> if (false) setRequested
caught news-list.tsx if (hasChanges()) setRequested -> if (true) setRequested
caught news-list.tsx hasChanges={hasChanges} -> hasChanges={() => false}
caught news-list.tsx !item.closed &&  -> 
caught news-list.tsx entries.splice(reply.index, 0, reply.item); -> 
caught reply-form.tsx useCreateComment({ discussionId }) -> useCreateComment({ discussionI
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-DISC-C
... [514 more characters]
````
</details>

All 36 deliberate breakages were caught. Next, the end-to-end specs and a look at the real page.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts; ls .env* ; cp mocked-db.json /tmp/mocked-db.bak; git check-ignore mocked-db.json test-results dist; ls e2e/.auth 2>/dev/null
````
<details><summary>result, 1690 chars</summary>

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
.env
.env.example
.env.example-e2e
mocked-db.json
test-results
dist
user.json
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -h . .env; PLAYWRIGHT_HTML_OPEN=never timeout 500 yarn playwright test --reporter=line 2>&1 | tail -30; git status --short | grep -v specgraph
````
<details><summary>result, 1878 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=true
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test --reporter=line

Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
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
  3 did not run
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/use-form-changes.ts
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- **minor** (repo/workstation): `yarn playwright test` failed at launch: the project's Playwright wants `chromium_headless_shell-1217`, which is not installed. Wanted: the e2e command in the graph (`yarn playwright test drafts.spec.ts`) to run as written. Did: ran it with a temporary, uncommitted config setting `launchOptions.executablePath=/opt/pw-browsers/chromium`.
EOF
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('look', async ({ page }) => {
  await page.goto('http://localhost:3000/app');
  await expect(page.getByRole('heading', { name: 'News' })).toBeVisible();
  // somebody else comments on a new discussion
  await page.evaluate(() => {
    const db = JSON.parse(localStorage.getItem('msw-db') || '{}');
    const token = document.cookie.split('bulletproof_react_app_token=')[1].split(';')[0];
    const me = JSON.parse(atob(decodeURIComponent(token)));
    db.discussion = [{ id: 'd1', title: 'Summer party', body: 'b', teamId: me.teamId, authorId: me.id, createdAt: 1, pinned: false, draft: false, closed: false }];
    db.comment = [{ id: 'c1', body: 'hi', discussionId: 'd1', authorId: 'gone', createdAt: Date.now(), isAnswer: false }];
    localStorage.setItem('msw-db', JSON.stringify(db));
  });
  await page.reload();
  await page.getByRole('button', { name: 'Reply' }).click();
  await page.getByLabel('Your reply').fill('See you');
  await page.screenshot({ path: '/tmp/home.png', fullPage: true });
  await page.keyboard.press('Tab');
  await page.getByRole('button', { name: 'Send' }).click();
  await expect(page.getByLabel('Your reply')).toBeHidden();
  await expect(page.getByText('2 comments')).toBeVisible();
});
EOF
PLAYWRIGHT_HTML_OPEN=never timeout 500 yarn playwright test -c pw.tmp.config.ts --reporter=line --workers=1 2>&1 | tail -30; git status --short | grep -v specgraph
````
<details><summary>result, 1296 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts --reporter=line --workers=1

Running 5 tests using 1 worker

[1A[2K[1/5] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/5] [chromium] › e2e/tests/drafts.spec.ts:8:1 › drafts and discard in a real browser
[1A[2K[3/5] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[4/5] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[5/5] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › look
[1A[2K  5 passed (48.7s)
Done in 49.41s.
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
?? e2e/tests/zz-tmp.spec.ts
?? pw.tmp.config.ts
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/use-form-changes.ts
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
````
</details>

**20. Read** 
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

**21. Bash** 
````
cd /work/bulletproof-react; rm apps/react-vite/pw.tmp.config.ts apps/react-vite/e2e/tests/zz-tmp.spec.ts /tmp/home.png /tmp/mut.py
sed -i "s/While a reply is being sent, 'Send' and 'Cancel' cannot be pressed./While a reply is being sent, 'Send', 'Cancel' and the other 'Reply' buttons cannot be pressed./; s/Send and Cancel disabled while sending/Send, Cancel and the other Reply buttons disabled while sending/" specgraph/nodes/behaviors/HOME-REPLY.json
ursus fmt; ursus check --strict; ursus affected --since HEAD; ursus context HOME-API HOME-UI HOME-REPLY API-HOME | head -30
git add -A; git status --short
git commit -q -F - <<'EOF'
Show news and team numbers on the Dashboard

The page behind /app keeps its greeting and now shows the five discussions
in which somebody else commented most recently (with an inline reply) and
the team in numbers, fed by the new mocked GET /home.

Open decisions:
- News takes each discussion's latest comment by somebody else, also if I wrote after it; alternative: only discussions whose last comment is not mine (HOME-API)
- "Last seven days" is 7 x 24 hours; alternative: calendar days (HOME-API)
- Muted discussions are left out of the news but counted in the numbers; alternative: leave them out of both (HOME-API)
- Drafts count for nobody, their author included; alternative: count one's own as the discussion list does (HOME-API)
- Open questions include closed discussions without an answer; alternative: only open ones (HOME-API)
- Closed discussions stay in the news without Reply (POL-CLOSED-FROZEN); alternative: leave them out (HOME-API, HOME-REPLY)
- News items carry `closed` in addition to the requested fields; alternative: load each discussion (API-HOME)
- A reply shows no success message (POL-NO-SUCCESS); alternative: reuse "Comment Created" (HOME-REPLY)
- One reply form at a time, and typed text is kept or asked about (POL-FORM-DISCARD); alternative: several forms (HOME-REPLY)
EOF
ursus sync --code apps/react-vite/src; git status --short; git log --oneline | head -1
````
<details><summary>result, 3996 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: HOME, API-HOME, HOME-API, HOME-UI, HOME-REPLY
Changed, but not in what they say: POL-DISC-CODE, APP
Nothing else is reached.
# HOME-API [behavior]: API picks the news and counts the team

When a client reads /home, the mocked API answers with the news and the numbers of the caller's team as API-HOME says.
- News: for each discussion of the team take the latest comment written by somebody other than the caller (a former member is somebody else; the caller's own comments are ignored, also when they are later). Those not older than 7 times 24 hours are listed, newest first (comments of the same millisecond: the later recorded first), 5 at most, one entry per discussion.
- Muted discussions are not in the news (POL-MUTE-QUIET); closed ones are.
- Numbers: discussions are the team's published ones; openQuestions those of them without an answer, closed ones included; comments those on them; members the users of the team, admins and the caller included. Drafts count for nobody, their author included, so that everyone gets the same numbers. The numbers say what the team has, not what is new: muted discussions are counted.

Rules: the shared ones
In: HOME
Implements: API-HOME
Depends on: MUTE-API

# HOME-UI [behavior]: The Dashboard shows the news and the team in numbers

When a user opens 'Dashboard' (/app, every role), below the greeting the page shows the news under the heading 'News' and the numbers of GET /home under the heading 'Your team'.
- Each news entry has the discussion's title as a link to the discussion, the name of who wrote last (lastCommentBy) and when. Without entries the page says 'Nothing new'.
- The numbers read as '12 discussions', '3 open questions', '48 comments' and '5 members' (POL-COUNTS).
- Each visit loads the current data; nothing loaded on an earlier visit is shown.

Rules: the shared ones
In: HOME
Depends on: HOME-API

# HOME-REPLY [behavior]: Reply to a discussion from the Dashboard

When a user presses 'Reply' on a news entry, a form with the field 'Your reply' and the buttons 'Send' and 'Cancel' opens in that entry; 'Send' adds the text as a comment to the discussion.
- An empty reply is not sent. After sending, the form closes and the news and numbers are loaded again; no success message (POL-NO-SUCCESS). After a refusal the form stays with its text and the news is loaded again.
- One reply form is open at a time. Cancel, or Reply on another entry, asks as POL-FORM-DISCARD 
... [1496 more characters]
````
</details>

The Dashboard (`/app`) now shows **News** and **Your team** below the greeting, served by a new mocked `GET /home`. It's committed as one commit (`1cbf7c6`), with new spec nodes under a `HOME` feature.

**What you get**
- **News:** up to five discussions, each with a linked title, who wrote and when, or "Nothing new". "Reply" opens "Your reply" with "Send" and "Cancel" right there.
- **Your team:** the four counts, worded as you asked. As elsewhere in the app, anything above 99 shows as "99+".

**What I decided for you** (also listed in the commit message)
- **Which comment counts:** each discussion's latest comment by somebody else counts, even if you've written after it.
- **Seven days:** this means the last 7 × 24 hours.
- **Muted discussions:** they're left out of News but still counted in the numbers.
- **Drafts:** they aren't counted, not even your own.
- **Closed discussions:** they stay in News without a "Reply" button, because nothing in a closed discussion may change. An unanswered one still counts as an open question.
- **API:** each news item also has a `closed` field, so the page knows when to hide "Reply".
- **Replying:**
  - No "Comment Created" message appears, because the app's rules forbid new success messages.
  - Only one reply form is open at a time.
  - You're asked "Discard changes?" before typed text is lost.

**Checks**

| Check | Result |
|---|---|
| `yarn vitest run` | 199 of 199 passed (43 files), twice |
| `yarn check-types`, `yarn lint` | clean |
| Deliberately breaking the new behaviour in the code | the new tests caught all 36 breakages |
| Playwright | passed: the three existing specs, the sign-in setup and a temporary Dashboard check, which I removed afterwards |
| `ursus check --strict`, `ursus sync` | ok |

Playwright wouldn't start as configured because the browser version it expects isn't installed. I ran it with a temporary, uncommitted setting that points to the preinstalled Chromium; this is noted in `/work/handoff/worklog.md`.
