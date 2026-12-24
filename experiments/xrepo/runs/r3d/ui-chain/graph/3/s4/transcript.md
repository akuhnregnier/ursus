# 3 / s4


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline | head -5; git status --short; ls . .claude/skills specgraph apps/react-vite /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15183 chars</summary>

````
ba8487a feat: activity page, muted discussions and relative times
99cbe51 feat: closed discussions, confirmations, comment counts, former members
5d4608a Add discussion drafts and ask before discarding form input
3c55fe5 Initial commit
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rule
... [12683 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; ursus lint 2>&1 | tail -5; ursus check --strict
````
<details><summary>result, 14015 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  ACT [feature]: Activity
    ACT-API [behavior]: The mocked API records and lists the activity
    ACT-UI [behavior]: The Activity page
    API-ACT [api_contract]: GET /activity
    DOM-ACT [domain]: Activity entry
    POL-ACT-COMPLETE [policy]: Everything done in a discussion shows in the activity
    POL-TIMES [policy]: How times are shown
  CLOSE [feature]: Closed discussions
    CLOSE-API [behavior]: The mocked API closes, reopens and freezes discussions
    CLOSE-UI [behavior]: Admins close and reopen on the page; the app offers no change to a closed one
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COUNT [behavior]: Each row shows the number of comments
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
    API-DRAFT [api_contract]: Draft creation, publishing and refusals
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API creates, publishes and protects drafts
    DRAFT-UI [behavior]: Authors save, see and publish drafts
  FORMS [feature]: Forms
    FORM-DISCARD [behavior]: A closing form drawer asks before it discards changes
  MUTE [feature]: Muted discussions
    API-MUTE [api_contract]: Mute and unmute endpoints
    MUTE-API [behavior]: The mocked API keeps each person's mutes
    MUTE-UI [behavior]: Mute and Unmute on the discussion page
    POL-MUTED [policy]: A muted discussion does not make itself heard
  PEOPLE [f
... [11515 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus search comment notification report answer; ursus context MUTE-UI POL-ACT-COMPLETE API-ACT DOM-ACT ACT-API CLOSE-API CLOSE-UI DISC-COUNT PEOPLE-FORMER --rule-titles
````
<details><summary>result, 12736 chars</summary>

````
DISC-PIN-UI	Admins pin and unpin from the list; everyone sees Pinned	(only comment, notification)
POL-DRAFT-PRIVATE	An unpublished draft is known to its author alone	(only comment, answer)
POL-NO-SUCCESS-MSG	No new success messages	(only comment, notification)
FORM-DISCARD	A closing form drawer asks before it discards changes	(only comment, answer)
API-DRAFT	Draft creation, publishing and refusals	(only comment, answer)
DRAFT-API	The mocked API creates, publishes and protects drafts	(only comment, answer)
DRAFT-UI	Authors save, see and publish drafts	(only comment, notification)
PEOPLE-FORMER	Removed members are named 'Former member'	(only comment, answer)
CLOSE-API	The mocked API closes, reopens and freezes discussions	(only comment, answer)
DISC-COUNT	Each row shows the number of comments	(only comment, answer)
POL-COUNTS	How numbers of things are shown	(only comment, answer)
API-CLOSE	Close and reopen endpoints, and refusals on closed discussions	(only comment, answer)
API-DISC-LIST	GET /discussions with search, sort and page	(only comment)
API-DISC-PIN	Pin and unpin endpoints	(only answer)
APP	Team discussion app	(only comment)
DOM-DRAFT	Draft discussion	(only comment)
CLOSE-UI	Admins close and reopen on the page; the app offers no change to a closed one	(only comment)
POL-CONFIRM	What cannot be taken back asks first	(only comment)
POL-FORMER	People who left are 'Former member'	(only answer)
DOM-CLOSED	Closed discussion	(only comment)
POL-TIMES	How times are shown	(only comment)
DOM-ACT	Activity entry	(only comment)
API-ACT	GET /activity	(only answer)
ACT-UI	The Activity page	(only comment)
API-MUTE	Mute and unmute endpoints	(only answer)
MUTE-API	The mocked API keeps each person's mutes	(only answer)
no node contains comment and notification and report and answer; these contain some:
# MUTE-UI [behavior]: Mute and Unmute on the discussion page

When anybody clicks 'Mute' on a discussion's page, it is muted for them without a dialog or success message and the button becomes 'Unmute', which undoes it.

Rules: the shared ones
In: MUTE
Depends on: MUTE-API

# POL-ACT-COMPLETE [policy, hard]: Everything done in a discussion shows in the activity

Whatever anybody does in a discussion shows up in the activity, those actions added later too: every way of changing a discussion or what is in it records who did it, in which discussion and when. A request that is refused or changes nothing records nothing. Nothing is recorded about a draft: publishing it records
... [10236 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src mock-server.ts e2e | grep -v '\.stories'; cat src/testing/mocks/handlers/{comments,discussions,index,activity,users}.ts src/testing/mocks/{db,utils}.ts; cat package.json | head -30
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (36.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/3b57b240-00bf-48c7-877e-0ec4081da485/tool-results/bfm5av15q.txt

Preview (start and end):
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
mock-server.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests__/activity.test.tsx
src/app/routes/app/__tests__/former-member.test.tsx
src/app/routes/app/__tests__/forms-discard.test.tsx
src/app/routes/app/__tests__/times.test.tsx
src/app/routes/app/activity.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/confirm.test.tsx
[… 35KB omitted …]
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
    throw Error('Unauthorized');
  }
}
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
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/comments.ts testing/mocks/handlers/index.ts testing/mocks/db.ts testing/mocks/utils.ts
````
<details><summary>result, 10647 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { recordActivity } from '../activity';
import { closedRefusal } from '../closed';
import { db, persistDb } from '../db';
import { findVisibleDiscussion } from '../discussion-visibility';
import { findAuthor, presentRecord } from '../people';
import { networkDelay, requireAuth } from '../utils';

type CreateCommentBody = {
  body: string;
  discussionId: string;
};

export const commentsHandlers = [
  http.get(`${env.API_URL}/comments`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const url = new URL(request.url);
      const discussionId = url.searchParams.get('discussionId') || '';
      const page = Number(url.searchParams.get('page') || 1);

      const total = db.comment.count({
        where: {
          discussionId: {
            equals: discussionId,
          },
        },
      });

      const totalPages = Math.ceil(total / 10);

      const comments = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
          take: 10,
          skip: 10 * (page - 1),
        })
        .map(({ authorId, ...comment }) => ({
          ...comment,
          author: findAuthor(user?.teamId, authorId),
        }));
      return HttpResponse.json({
        data: comments,
        meta: {
          page,
          total,
          totalPages,
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.post(`${env.API_URL}/comments`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const data = (await request.json()) as CreateCommentBody;
      const discussion = findVisibleDiscussion(user, data.discussionId);
      if (!discussion) {
        return HttpResponse.json(
          { message: 'Discussion not found' },
          { status: 404 },
        );
      }
      if (discussion.draft) {
        return HttpResponse.json(
          { message: 'A draft cannot be commented on' },
          { status: 400 },
       
... [8147 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,users}.ts types/api.ts
````
<details><summary>result, 17857 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { recordActivity } from '../activity';
import { closedRefusal } from '../closed';
import { db, persistDb } from '../db';
import { findVisibleDiscussion, isVisibleTo } from '../discussion-visibility';
import { isMuted, setMuted } from '../mutes';
import { findAuthor } from '../people';
import { presentDiscussion } from '../present-discussion';
import { requireAuth, requireAdmin, networkDelay, parsePage } from '../utils';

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
    const discussion = findVisibleDiscussion(user, discussionId);
    if (!discussion) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'A draft cannot be pinned' },
        { status: 400 },
      );
    }
    const where = { id: { equals: discussionId } };
    if (discussion.pinned === pinned) {
      return HttpResponse.json(presentDiscussion(user, discussion));
    }
    if (
      pinned &&
      db.discussion.count({
        where: {
          teamId: {
            equals: use
... [15357 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; ls features/*/*; cat features/comments/components/{comments,comments-list}.tsx features/comments/api/{get-comments,delete-comment}.ts
````
<details><summary>result, 7089 chars</summary>

````
features/activity/api:
get-activity.ts

features/activity/components:
activity-list.tsx

features/auth/components:
__tests__
login-form.tsx
register-form.tsx

features/comments/api:
create-comment.ts
delete-comment.ts
get-comments.ts

features/comments/components:
comments-list.tsx
comments.tsx
create-comment.tsx
delete-comment.tsx

features/discussions/api:
close-discussion.ts
create-discussion.ts
delete-discussion.ts
get-discussion.ts
get-discussions.ts
mute-discussion.ts
pin-discussion.ts
publish-discussion.ts
reopen-discussion.ts
unpin-discussion.ts
update-discussion.ts

features/discussions/components:
close-discussion.tsx
create-discussion.tsx
delete-discussion.tsx
discussion-view.tsx
discussions-filters.tsx
discussions-list.tsx
mute-discussion.tsx
pin-discussion.tsx
publish-discussion.tsx
update-discussion.tsx

features/discussions/hooks:
use-discussion-list-navigation.ts

features/discussions/utils:
list-params.ts

features/teams/api:
get-teams.ts

features/users/api:
delete-user.ts
get-users.ts
update-profile.ts

features/users/components:
delete-user.tsx
update-profile.tsx
users-list.tsx
import { CommentsList } from './comments-list';
import { CreateComment } from './create-comment';

type CommentsProps = {
  discussionId: string;
  isClosed: boolean;
};

export const Comments = ({ discussionId, isClosed }: CommentsProps) => {
  return (
    <div>
      <div className="mb-4 flex items-center justify-between">
        <h3 className="text-xl font-bold">Comments:</h3>
        <CreateComment discussionId={discussionId} isClosed={isClosed} />
      </div>
      <CommentsList discussionId={discussionId} isClosed={isClosed} />
    </div>
  );
};
import { ArchiveX } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { DateTime } from '@/components/ui/date-time';
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { useUser } from '@/lib/auth';
import { POLICIES, Authorization } from '@/lib/authorization';
import { User } from '@/types/api';

import { useInfiniteComments } from '../api/get-comments';

import { DeleteComment } from './delete-comment';

type CommentsListProps = {
  discussionId: string;
  isClosed: boolean;
};

export const CommentsList = ({ discussionId, isClosed }: CommentsListProps) => {
  const user = useUser();
  const commentsQuery = useInfiniteComments({ discussionId });

  if (commentsQuery.isLoading) {
    return (
      <div className="flex h-
... [4589 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx app/routes/app/discussions/discussion.tsx app/routes/app/activity.tsx components/layouts/dashboard-layout.tsx config/paths.ts lib/authorization.tsx lib/api-client.ts
````
<details><summary>result, 16097 chars</summary>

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
... [13597 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussions-list,discussion-view}.tsx features/discussions/api/{close-discussion,get-discussion}.ts features/users/api/delete-user.ts features/discussions/api/delete-discussion.ts
````
<details><summary>result, 11450 chars</summary>

````
import { useQueryClient } from '@tanstack/react-query';
import * as React from 'react';
import { useNavigation, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { DateTime } from '@/components/ui/date-time';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { Table } from '@/components/ui/table';
import { paths } from '@/config/paths';
import { Discussion } from '@/types/api';
import { formatCount } from '@/utils/format';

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

  const discussions = discussionsQuery.data?.da
... [8950 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/form-drawer.tsx components/ui/form/form.tsx testing/test-utils.tsx testing/data-generators.ts; ls components/ui/* app/routes/app/discussions/__tests__ testing; sed -n 1,90p app/routes/app/__tests__/former-member.test.tsx
````
<details><summary>result, 16364 chars</summary>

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

import { DiscardGuard } from './discard-guard';
import { FormDrawerContext } from './form-drawer-context';

type FormDrawerProps = {
  isDone: boolean;
  // the fields are locked meanwhile: what is typed then would not be sent
  isPending: boolean;
  triggerButton: React.ReactElement;
  // false takes the trigger away; a form that is open stays, with its input
  isOffered?: boolean;
  submitButton: React.ReactElement;
  title: string;
  children: React.ReactNode;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  isPending,
  triggerButton,
  isOffered = true,
  submitButton,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();

  const [isAsking, setAsking] = React.useState(false);
  const isDirty = React.useRef(false);
  // whether the form that is open now has been sent
  const isSent = React.useRef(false);

  const form = React.useMemo(
    () => ({
      setDirty: (dirty: boolean) => {
        isDirty.current = dirty;
      },
      markSent: () => {
        isSent.current = true;
      },
    }),
    [],
  );

  const closeNow = React.useCallback(() => {
    isDirty.current = false;
    isSent.current = false;
    setAsking(false);
    close();
  }, [close]);

  React.useEffect(() => {
    // the success of a discarded submission must not close a newer form
    if (isDone && isSent.current) {
      closeNow();
    }
  }, [isDone, closeNow]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (isOpen) {
          open();
        } else if (isDirty.current) {
          setAsking(true);
        } else {
          closeNow();
        }
      }}
    >
      {isOffered && <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>}
      <DrawerContent className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]">
        <div className="flex flex-col">
          <DrawerHeader>
            <DrawerTitle>{title}</DrawerTitle>
          </DrawerHeader>
          <FormDrawerContext.Provider value={form}>
            <fieldset disabled={isPending} className="min-w-0">
              {children}
            </fieldset>
          </FormDrawerContext.Provider>
        </div>
        <DrawerFooter>
          <DrawerClose asChild>
... [13864 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/components/{create-comment,delete-comment}.tsx features/comments/api/create-comment.ts features/discussions/components/mute-discussion.tsx; cat testing/mocks/{people,closed,discussion-visibility,present-discussion,activity}.ts; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/table/table.tsx app/routes/app/users.tsx; cat features/activity/api/get-activity.ts features/activity/components/activity-list.tsx
````
<details><summary>result, 19111 chars</summary>

````
import { Plus } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';

import {
  useCreateComment,
  createCommentInputSchema,
} from '../api/create-comment';

type CreateCommentProps = {
  discussionId: string;
  isClosed: boolean;
};

export const CreateComment = ({
  discussionId,
  isClosed,
}: CreateCommentProps) => {
  const { addNotification } = useNotifications();
  const createCommentMutation = useCreateComment({
    discussionId,
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'Comment Created',
        });
      },
    },
  });

  return (
    <FormDrawer
      isOffered={!isClosed}
      isDone={createCommentMutation.isSuccess}
      isPending={createCommentMutation.isPending}
      triggerButton={
        <Button size="sm" icon={<Plus className="size-4" />}>
          Create Comment
        </Button>
      }
      title="Create Comment"
      submitButton={
        <Button
          isLoading={createCommentMutation.isPending}
          form="create-comment"
          type="submit"
          size="sm"
          disabled={createCommentMutation.isPending}
        >
          Submit
        </Button>
      }
    >
      <Form
        id="create-comment"
        onSubmit={(values) => {
          createCommentMutation.mutate({
            data: values,
          });
        }}
        schema={createCommentInputSchema}
        options={{
          defaultValues: {
            body: '',
            discussionId: discussionId,
          },
        }}
      >
        {({ register, formState }) => (
          <Textarea
            label="Body"
            error={formState.errors['body']}
            registration={register('body')}
          />
        )}
      </Form>
    </FormDrawer>
  );
};
import { Trash } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { ConfirmationDialog } from '@/components/ui/dialog';
import { useNotifications } from '@/components/ui/notifications';

import { useDeleteComment } from '../api/delete-comment';

type DeleteCommentProps = {
  id: string;
  discussionId: string;
};

export const DeleteComment = ({ id, discussionId }: DeleteCommentProps) => {
  const { addNotification } = useNotifications();
  const deleteCommentMutation = useDeleteComment({
    discussionId,
    mutationCo
... [16611 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json | head -30; ls nodes; cat nodes/APP.json; cat nodes/POL-CONFIRM.json; ursus show MUTE CLOSE; ursus context CLOSE-UI --checks | head -40; cat /opt/ursus/docs/node-types.md | head -80; ursus new --help | tail -30
````
<details><summary>result, 8379 chars</summary>

````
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
api_contracts
behaviors
decisions
domains
features
policies
cat: nodes/APP.json: No such file or directory
cat: nodes/POL-CONFIRM.json: No such file or directory
# MUTE [feature]: Muted discussions

Each person chooses which discussions they do not want to hear from.
--- links out:
contains	API-MUTE	Mute and unmute endpoints
contains	MUTE-API	The mocked API keeps each person's mutes
contains	MUTE-UI	Mute and Unmute on the discussion page
contains	POL-MUTED	A muted discussion does not make itself heard
--- linked from:
contains	APP	Team discussion app

# CLOSE [feature]: Closed discussions

Freezing a discussion as the record of what was agreed.
--- links out:
contains	CLOSE-API	The mocked API closes, reopens and freezes discussions
contains	CLOSE-UI	Admins close and reopen on the page; the app offers no change to a closed one
--- linked from:
contains	APP	Team discussion app
cd apps/react-vite && yarn vitest run discussion-closed.test.tsx discussions-count.test
  for CLOSE-UI
  - Close and Reopen switch the page, without success message
  - a closed page offers no Update Discussion, Create Comment or Delete Comment, to admin and member, and shows Closed
  - members and drafts get no close button
  - the row of a closed discussion holds Closed, others do not
  - a refused comment or edit keeps the form and its text and removes the offer
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint
  for POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts src/lib/__tests__/sign-out.test.tsx
  for POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
  for POL-NO-SUCCESS-MSG
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/forms-disca
... [5879 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/mutes.ts; cat app/routes/app/discussions/__tests__/discussion-closed.test.tsx | head -80; cat features/discussions/components/publish-discussion.tsx; cat ../.eslintrc.cjs ../../.eslintrc.cjs 2>/dev/null | grep -n -A40 'restricted'
````
<details><summary>result, 6060 chars</summary>

````
import { db, persistDb } from './db';

const ofUser = (userId: string | undefined, discussionId: string) => ({
  userId: { equals: userId },
  discussionId: { equals: discussionId },
});

// whatever points somebody to news leaves out what this says is muted
export const isMuted = (userId: string | undefined, discussionId: string) =>
  db.mute.count({ where: ofUser(userId, discussionId) }) > 0;

export const setMuted = async (
  userId: string,
  discussionId: string,
  muted: boolean,
) => {
  if (isMuted(userId, discussionId) === muted) return;
  if (muted) {
    db.mute.create({ userId, discussionId });
  } else {
    db.mute.deleteMany({ where: ofUser(userId, discussionId) });
  }
  await persistDb('mute');
};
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

const wait = { timeout: 5000 };
const button = (name: string) => screen.queryByRole('button', { name });
const notifications = () => useNotifications.getState().notifications;

const open = async ({ role = 'ADMIN', ...extra }: Record<string, any> = {}) => {
  const user = await createUser({ role });
  const { id } = await createDiscussion({
    teamId: user.teamId,
    authorId: user.id,
    title: 'Agreed',
    ...extra,
  });
  db.comment.create({ body: 'my remark', discussionId: id, authorId: user.id });
  await renderApp(<DiscussionRoute />, {
    user,
    path: '/app/discussions/:discussionId',
    url: `/app/discussions/${id}`,
  });
  await screen.findByRole('heading', { name: 'Agreed' }, wait);
  return id;
};

test(
  'Close and Reopen switch what the page offers',
  { timeout: 20000 },
  async () => {
    await open();
    await screen.findByText('my remark', {}, wait);
    expect(button('Update Discussion')).toBeInTheDocument();

    await userEvent.click(button('Close discussion')!);
    await screen.findByRole('button', { name: 'Reopen discussion' }, wait);

    expect(screen.getByText('Closed')).toBeInTheDocument();
    expect(screen.getByText('my remark')).toBeInTheDocument();
    for (const name of [
      'Update Discussion',
      'Create Comment',
      'Delete Comment',
      'Close discussion',
    ]) {
      expect(button(name)).not.toBeInTheDocument();
    }

    await userEvent.click(button('Reopen discussion')!);
    await screen.findByRole(
... [3560 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; sed -n 1,80p testing/mocks/handlers/__tests__/activity.test.ts; cat lib/auth.tsx | sed -n 1,75p; ursus show POL-MUTED DOM-CLOSED API-CLOSE DOM-ACT POL-ACT-COMPLETE | grep -v '^$' | head -20; ursus context ACT-UI CLOSE-UI --checks | grep -B1 -A8 'ACT-UI' | head; ursus edit --help | head -30
````
<details><summary>result, 10121 chars</summary>

````
import { db } from '@/testing/mocks/db';
import { createDiscussion, loginAsUser } from '@/testing/test-utils';

import {
  activity,
  addEntry,
  entries,
  request,
  setup,
} from './activity-helpers';

test('every action records its type, actor, discussion and time', async () => {
  const { admin, member, url } = await setup();
  const before = Date.now();

  const created = await request('POST', '/discussions', {
    title: 'Offsite',
    body: 'where?',
  });
  await request('PATCH', url, { title: 'Summer fest' });
  await loginAsUser(member);
  const comment = await request('POST', '/comments', {
    discussionId: url.split('/')[2],
    body: 'yes',
  });
  await request('DELETE', `/comments/${comment.body.id}`);
  await loginAsUser(admin);
  await request('PUT', `${url}/close`);
  await request('DELETE', `${url}/close`);
  await request('PUT', `${url}/pin`);
  await request('DELETE', `${url}/pin`);

  const { data, meta } = await activity();
  expect(
    data.map((e: any) => [e.type, e.actorName, e.discussionTitle]).reverse(),
  ).toEqual([
    ['discussion_created', 'Ann Lee', 'Offsite'],
    ['discussion_edited', 'Ann Lee', 'Summer fest'],
    ['comment_added', `${member.firstName} ${member.lastName}`, 'Summer fest'],
    [
      'comment_deleted',
      `${member.firstName} ${member.lastName}`,
      'Summer fest',
    ],
    ['discussion_closed', 'Ann Lee', 'Summer fest'],
    ['discussion_reopened', 'Ann Lee', 'Summer fest'],
    ['discussion_pinned', 'Ann Lee', 'Summer fest'],
    ['discussion_unpinned', 'Ann Lee', 'Summer fest'],
  ]);
  expect(meta).toEqual({ page: 1, total: 8, totalPages: 1 });
  expect(Object.keys(data[7]).sort()).toEqual([
    'actorName',
    'createdAt',
    'discussionId',
    'discussionTitle',
    'id',
    'type',
  ]);
  expect(data[7].discussionId).toBe(created.body.id);
  expect(data[7].createdAt).toBeGreaterThanOrEqual(before);
  expect(data[7].createdAt).toBeLessThanOrEqual(Date.now());
});

test('refused requests and requests that change nothing record nothing', async () => {
  const { admin, member, id, url } = await setup({ body: 'same' });
  const theirs = db.comment.create({ discussionId: id, authorId: admin.id });

  await request('PATCH', url, { title: 'Summer party', body: 'same' });
  await request('DELETE', `${url}/close`);
  await request('DELETE', `${url}/pin`);
  await loginAsUser(member);
  // not theirs to delete
  await request('DELETE', `/comments/${theirs.id}`);
  await request('DELETE', '/c
... [7621 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react && cat > /tmp/g.sh <<'EOF'
set -e
H=src/testing/mocks/handlers/__tests__
P=src/app/routes/app
C="cd apps/react-vite && yarn vitest run"

ursus new feature ANSWERS --parent APP --title "Answers" --description "Marking the comment that answers a discussion."
ursus new domain DOM-ANSWER --parent ANSWERS --title "Answer of a discussion" \
 --statement "A comment is the answer of its discussion or not (isAnswer: boolean, false when written). A discussion has at most one answer: marking another comment replaces it. A discussion is answered while it has one, so deleting that comment leaves it unanswered. Only the person who started the discussion and admins of its team mark and unmark. Marking and unmarking change the discussion, so a closed discussion refuses both. Only the mark and unmark actions set it, never writing a comment." \
 --verification "$C $H/answers.test.ts" --assert "one answer at most, a new one replaces it" --assert "deleting the answer leaves the discussion unanswered" --assert "a comment cannot be created as the answer"
ursus new api_contract API-ANSWER --parent ANSWERS --title "Mark and unmark the answer" --link implements:DOM-ANSWER \
 --statement "PUT {API_URL}/comments/:commentId/answer marks and DELETE on the same URL unmarks; no body; 200 with the comment (isAnswer, author), persisted. Marking the answer and unmarking a comment that is not it succeed and change nothing. 401 signed out; 404 'Comment not found' for a comment whose discussion the caller cannot see; 409 'Discussion is closed' for a closed one, whoever asks; 403 for who is neither an admin nor the person who started the discussion. Refusals change nothing. Every comment in every answer has isAnswer and every discussion in every answer has answered (boolean). GET /comments lists the answer first, before the list is cut into pages of 10, the others in the order they had." \
 --verification "$C $H/answers.test.ts" --assert "401, 403, 404, 409 change nothing" --assert "the answer is first on page 1 even if written after ten others" --assert "answered in list and single discussion, isAnswer in comments"
ursus new behavior ANSWER-API --parent ANSWERS --title "The mocked API keeps the answer of a discussion" --link implements:API-ANSWER --link implements:DOM-ANSWER \
 --expectation "When a client marks or unmarks a comment, the mocked API answers as API-ANSWER and DOM-ANSWER say." \
 --verification "$C $H/answers.test.ts" --assert "who may mark, replacing, repeating, refusals and order"
ursus new behavior ANSWER-UI --parent ANSWERS --title "Mark and unmark the answer at a comment" --link depends_on:ANSWER-API \
 --expectation "When the person who started a discussion, or an admin, clicks 'Mark as answer' at a comment, it becomes the first comment on the page and carries the word 'Answer'; 'Unmark answer' there takes that back. The row of an answered discussion in the list holds the word 'Answered'." \
 --constraint "Nobody else is offered the two
... [6070 more characters]
````
<details><summary>result, 1439 chars</summary>

````
created nodes/features/ANSWERS.json
created nodes/domains/DOM-ANSWER.json
created nodes/api_contracts/API-ANSWER.json
created nodes/behaviors/ANSWER-API.json
created nodes/behaviors/ANSWER-UI.json
created nodes/features/REPORTS.json
created nodes/policies/POL-REPORT-PRIVATE.json
created nodes/domains/DOM-REPORT.json
created nodes/api_contracts/API-REPORT.json
created nodes/behaviors/REPORT-API.json
created nodes/behaviors/REPORT-UI.json
edited
edited
edited
edited
linked
ok: 0 error(s), 0 warning(s)
Changed: API-CLOSE, POL-ACT-COMPLETE, POL-MUTED, DOM-ACT, ANSWERS, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, REPORTS, POL-REPORT-PRIVATE, DOM-REPORT, API-REPORT, REPORT-API, REPORT-UI
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
CLOSE-API	The mocked API closes, reopens and freezes discussions	via API-CLOSE
ACT-API	The mocked API records and lists the activity	via DOM-ACT
API-ACT	GET /activity	via DOM-ACT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-ACT-COMPLETE	Everything done in a discussion shows in the activity	binds 38 nodes
POL-MUTED	A muted discussion does not make itself heard	binds 38 nodes
POL-REPORT-PRIVATE	A report is between its sender and the admins	binds 38 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

Graph is clean. Now the mocked API.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat > /tmp/p.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)==count, (f,old,s.count(old))
    open(f,'w').write(s.replace(old,new))
M='src/testing/mocks/'
sub(M+'db.ts',"""    discussionId: String,
    createdAt: Date.now,
  },
  activity: {""","""    discussionId: String,
    isAnswer: Boolean,
    createdAt: Date.now,
  },
  report: {
    id: primaryKey(nanoid),
    commentId: String,
    reporterId: String,
    reason: String,
    createdAt: Date.now,
  },
  activity: {""")

open(M+'answers.ts','w').write("""import { db } from './db';

export const isAnswered = (discussionId: string) =>
  db.comment.count({
    where: {
      discussionId: { equals: discussionId },
      isAnswer: { equals: true },
    },
  }) > 0;
""")

open(M+'reports.ts','w').write("""import { db, persistDb } from './db';

// whatever deletes comments takes their reports with it
export const deleteReportsOf = async (commentIds: string[]) => {
  db.report.deleteMany({ where: { commentId: { in: commentIds } } });
  await persistDb('report');
};
""")

sub(M+'present-discussion.ts',"import { isMuted } from './mutes';","import { isAnswered } from './answers';\nimport { isMuted } from './mutes';")
sub(M+'present-discussion.ts',"    muted: isMuted(user.id, discussion.id),","    muted: isMuted(user.id, discussion.id),\n    answered: isAnswered(discussion.id),")

D=M+'handlers/discussions.ts'
sub(D,"import { recordActivity } from '../activity';","import { recordActivity } from '../activity';\nimport { isAnswered } from '../answers';")
sub(D,"import { presentDiscussion } from '../present-discussion';","import { presentDiscussion } from '../present-discussion';\nimport { deleteReportsOf } from '../reports';")
sub(D,"""          muted: isMuted(user?.id, discussion.id),
          commentCount""","""          muted: isMuted(user?.id, discussion.id),
          answered: isAnswered(discussion.id),
          commentCount""")
sub(D,"""        db.mute.deleteMany(ofDiscussion);
        await persistDb('mute');
""","""        db.mute.deleteMany(ofDiscussion);
        await persistDb('mute');
        // the comments are gone with their discussion, and so are their reports
        await deleteReportsOf(
          db.comment.findMany(ofDiscussion).map((comment) => comment.id),
        );
""")

C=M+'handlers/comments.ts'
sub(C,"import { findAuthor, presentRecord } from '../people';","import { findAuthor, presentRecord } from '../people';\nimport { deleteReportsOf } from '../reports';")
# answer first, before paging
s=open(C).read()
a=s.index("      const total = db.comment.count(")
b=s.index("      return HttpResponse.json({\n        data: comments,")
s=s[:a]+"""      const all = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
        })
        // the answer first; the others stay as they were
        .sort((a, 
... [24739 more characters]
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

Types and lint pass. Now the tests named in the graph.


**17. Bash** 
````
cat src/testing/mocks/handlers/__tests__/activity-helpers.ts
cat > src/testing/mocks/handlers/__tests__/answers.test.ts <<'EOF'
import { db } from '@/testing/mocks/db';
import { createUser, loginAsUser } from '@/testing/test-utils';

import { activity, request, setup } from './activity-helpers';

// a discussion started by a plain member, with comments written one after another
const scene = async (count = 3) => {
  const { admin, member, id, url } = await setup();
  db.discussion.update({
    where: { id: { equals: id } },
    data: { authorId: member.id },
  });
  const other = await createUser({ role: 'USER', teamId: admin.teamId });
  const comments = Array.from(
    { length: count },
    (_, i) =>
      db.comment.create({
        body: `c${i}`,
        discussionId: id,
        authorId: other.id,
        createdAt: 1000 + i,
      }).id,
  );
  const list = async (page = 1) =>
    (await request('GET', `/comments?discussionId=${id}&page=${page}`)).body
      .data as any[];
  const answers = () =>
    db.comment
      .findMany({ where: { isAnswer: { equals: true } } })
      .map((c) => c.id);
  const answered = async () => {
    const single = (await request('GET', url)).body.data.answered;
    const listed = (await request('GET', '/discussions')).body.data[0].answered;
    expect(listed).toBe(single);
    return single;
  };
  const mark = (comment: string, method = 'PUT') =>
    request(method, `/comments/${comment}/answer`);
  return {
    admin,
    member,
    other,
    id,
    url,
    comments,
    list,
    answers,
    answered,
    mark,
  };
};

test('the starter and admins mark, replace and unmark the one answer', async () => {
  const { admin, member, comments, answers, answered, mark, list } =
    await scene();
  expect(await answered()).toBe(false);

  await loginAsUser(member);
  const marked = await mark(comments[1]);
  expect(marked.status).toBe(200);
  expect(marked.body).toMatchObject({ id: comments[1], isAnswer: true });
  expect(marked.body.author.firstName).toBeDefined();
  expect(await answered()).toBe(true);
  expect((await list()).map((c) => [c.body, c.isAnswer])).toEqual([
    ['c1', true],
    ['c0', false],
    ['c2', false],
  ]);

  await loginAsUser(admin);
  expect((await mark(comments[2])).status).toBe(200);
  expect(answers()).toEqual([comments[2]]);

  // repeating, and unmarking what is not the answer, change and record nothing
  const before = (await activity()).meta.total;
  expect((await mark(comments[2])).status).toBe(200);
  expect((await mark(comments[0], 'DELETE')).status).toBe(200);
  expect(answers()).toEqual([comments[2]]);
  expect((await activity()).meta.total).toBe(before);

  expect((await mark(comments[2], 'DELETE')).body.isAnswer).toBe(false);
  expect(answers()).toEqual([]);
  expect(await answered()).toBe(false);
  expect((await list()).map((c) => c.body)).toEqual(['c0', 'c1', 'c2']);
  expect((await activity()).data.map((e: any) => e.type)).toEqual([
    'answer_unmarked',
    'a
... [19962 more characters]
````
<details><summary>result, 3133 chars</summary>

````
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

export const request = async (method: string, path: string, body?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
};

// the whole first page, as whoever is signed in sees it
export const activity = async (page?: string) =>
  (await request('GET', `/activity${page ? `?page=${page}` : ''}`)).body;

export const entries = async () =>
  (await activity()).data.map(
    (entry: any) => `${entry.type} ${entry.discussionTitle}`,
  );

export const setup = async (extra: object = {}) => {
  const admin = await createUser({
    role: 'ADMIN',
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  await loginAsUser(admin);
  const { id } = await createDiscussion({
    teamId: admin.teamId,
    authorId: admin.id,
    title: 'Summer party',
    ...extra,
  });
  return { admin, member, id, url: `/discussions/${id}` };
};

export const addEntry = (
  discussionId: string,
  actorId: string,
  createdAt: number,
  type = 'comment_added',
) => db.activity.create({ discussionId, actorId, createdAt, type });
+ Received

- 1
+ 2

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:111:29
    109|   }
    110|   expect(await seen()).toEqual(before);
    111|   expect(db.report.count()).toBe(1);
       |                             ^
    112| });
    113| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[5/7]⎯

 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > another team sees and removes nothing
AssertionError: expected 3 to be 1 // Object.is equality

- Expected
+ Received

- 1
+ 3

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:121:29
    119|   expect((await request('GET', '/reports')).body.data).toEqual([]);
    120|   expect((await request('DELETE', `/reports/${body.id}`)).status).toBe…
    121|   expect(db.report.count()).toBe(1);
       |                             ^
    122| });
    123| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[6/7]⎯

 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > reports go with their comment, and only then
AssertionError: expected 6 to be 2 // Object.is equality

- Expected
+ Received

- 2
+ 6

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:150:29
    148|   // not the
... [633 more characters]
````
</details>

The test database isn't reset between tests in one file, so my counts must be scoped. Checking the other failures:


**18. Bash** 
````
cat src/testing/setup-tests.ts | head -30; yarn vitest run answers reports discussion-answer 2>&1 | grep -E '✓|✗|×|FAIL|Error:|Expected|Received|\.tsx?:[0-9]' | head -60
````
<details><summary>result, 4085 chars</summary>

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
   ✓ Report at another’s comment sends the reason; an empty one is not sent 1116ms
   × an admin reads a report, and Done asks before it removes it 474ms
   ✓ a member has no Reports link and the address asks for nothing 818ms
   ✓ the starter and admins mark, replace and unmark the one answer 3325ms
   ✓ the answer of one discussion stays when another gets one 408ms
   ✓ the answer is first on page 1 although ten comments came before it 615ms
   × refusals change nothing 2047ms
   ✓ deleting the answer leaves the discussion unanswered 819ms
   × a comment cannot be written as the answer 206ms
   ✓ a member reports, an admin reads and is done 1298ms
   × an empty reason, an own or an unseen comment are refused 1859ms
   × members learn nothing, and reporting shows nowhere 2662ms
   × another team sees and removes nothing 618ms
   ✓ former members are named Former member 833ms
   × reports go with their comment, and only then 627ms
   ✓ a comment in a closed discussion can be reported and handled 616ms
   ✓ a muted discussion does not hide its reports 620ms
 ✓ src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx  (6 tests) 6566ms
   ✓ the starter marks, replaces and unmarks the answer 2132ms
   ✓ an admin marks, replaces and unmarks the answer 2019ms
   ✓ another member reads Answer and gets no button 657ms
   ✓ the starter of a closed discussion reads Answer and gets no button 652ms
   ✓ an admin of a closed discussion reads Answer and gets no button 660ms
   ✓ only the row of an answered discussion holds Answered 445ms
 FAIL  src/app/routes/app/__tests__/reports.test.tsx > an admin reads a report, and Done asks before it removes it
TestingLibraryElementError: Unable to find an accessible element with the role "navigation"
 ❯ src/app/routes/
... [1585 more characters]
````
</details>

**19. Bash** 
````
cat > /tmp/f.py <<'EOF'
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)==count,(f,old,s.count(old))
    open(f,'w').write(s.replace(old,new))
f='src/app/routes/app/__tests__/reports.test.tsx'
sub(f,"import { useNotifications }","import { DashboardLayout } from '@/components/layouts';\nimport { useNotifications }")
sub(f,"await renderApp(<ReportsRoute />, {","await renderApp(page, {",2)
sub(f,"const scene = async (role","""// the page inside the layout, which holds the navigation
const page = (
  <DashboardLayout>
    <ReportsRoute />
  </DashboardLayout>
);

const scene = async (role""")
sub(f,"""    for (const nav of screen.getAllByRole('navigation')) {
      expect(
        within(nav).getByRole('link', { name: 'Reports' }),
      ).toHaveAttribute('href', '/app/reports');
    }
""","""    expect(screen.getByRole('link', { name: 'Reports' })).toHaveAttribute(
      'href',
      '/app/reports',
    );
""")
f='src/testing/mocks/handlers/__tests__/answers.test.ts'
sub(f,"""  const answers = () =>
    db.comment
      .findMany({ where: { isAnswer: { equals: true } } })""","""  // the mocked database keeps what other tests wrote
  const answers = () =>
    db.comment
      .findMany({
        where: { discussionId: { equals: id }, isAnswer: { equals: true } },
      })""")
sub(f,"""  const { admin, comments, answers, mark } = await scene(1);""","""  const { admin, comments, mark } = await scene(1);""")
sub(f,"""  expect(answers().sort()).toEqual([theirs.id, comments[0]].sort());""","""  for (const comment of [theirs.id, comments[0]]) {
    expect(
      db.comment.findFirst({ where: { id: { equals: comment } } })!.isAnswer,
    ).toBe(true);
  }""")
f='src/testing/mocks/handlers/__tests__/reports.test.ts'
sub(f,"""  const listed = async () => (await request('GET', '/reports')).body.data;""","""  const listed = async () => (await request('GET', '/reports')).body.data;
  // the mocked database keeps what other tests wrote
  const stored = () =>
    db.report
      .findMany({ where: { commentId: { equals: comment } } })
      .map((r) => r.reason);""")
sub(f,"return { admin, member, writer, id, url, comment, report, listed };","return { admin, member, writer, id, url, comment, report, listed, stored };")
sub(f,"const { writer, comment, report } = await scene();","const { writer, comment, report, stored } = await scene();")
sub(f,"expect(db.report.count()).toBe(0);\n});\n\ntest('members","expect(stored()).toEqual([]);\n});\n\ntest('members")
sub(f,"const { member, writer, id, url, report } = await scene();","const { member, writer, id, url, report, stored } = await scene();")
sub(f,"""  expect(await seen()).toEqual(before);
  expect(db.report.count()).toBe(1);""","""  expect(await seen()).toEqual(before);
  expect(stored()).toHaveLength(1);""")
sub(f,"""test('another team sees and removes nothing', async () => {
  const { member, report } = await scene();""","""test('another team sees and removes nothing', async () => {
  
... [1472 more characters]
````
<details><summary>result, 368 chars</summary>

````
   × an admin reads a report, and Done asks before it removes it 492ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/__tests__/reports.test.tsx > an admin reads a report, and Done asks before it removes it
AssertionError: expected 2 to be 1 // Object.is equality
 ❯ src/app/routes/app/__tests__/reports.test.tsx:134:31
      Tests  1 failed | 22 passed (23)
````
</details>

**20. Bash** 
````
f=src/app/routes/app/__tests__/reports.test.tsx && python3 -I - <<'EOF'
f='src/app/routes/app/__tests__/reports.test.tsx'
s=open(f).read()
s=s.replace("""const scene = async (role""","""// the mocked database keeps what other tests wrote
const reportsOf = (commentId: string) =>
  db.report.findMany({ where: { commentId: { equals: commentId } } });

const scene = async (role""")
s=s.replace("expect(db.report.count()).toBe(0);\n\n    await userEvent.type","expect(reportsOf(comment.id)).toEqual([]);\n\n    await userEvent.type")
s=s.replace("expect(db.report.getAll()).toMatchObject","expect(reportsOf(comment.id)).toMatchObject")
s=s.replace("expect(db.report.count()).toBe(1);","expect(reportsOf(comment.id)).toHaveLength(1);")
s=s.replace("expect(db.report.count()).toBe(0);","expect(reportsOf(comment.id)).toEqual([]);")
open(f,'w').write(s)
EOF
npx prettier --write $f >/dev/null; yarn vitest run 2>&1 | grep -E '×|Tests |Test Files|FAIL' | head -30; yarn -s check-types; yarn -s lint
````
<details><summary>result, 57 chars</summary>

````
 Test Files  44 passed (44)
      Tests  177 passed (177)
````
</details>

All 177 tests, types and lint pass. Before the mutation checks, I want to see what survives sign-out in the browser, since reports are confidential.


**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat lib/__tests__/sign-out.test.tsx; sed -n 75,140p lib/auth.tsx; cat lib/react-query.ts app/provider.tsx; grep -n "answer_\|discussion_unpinned" -B3 -A3 app/routes/app/__tests__/activity.test.tsx
````
<details><summary>result, 4179 chars</summary>

````
import { useQueryClient } from '@tanstack/react-query';

import { useLogout } from '@/lib/auth';
import { renderApp, screen, userEvent, waitFor } from '@/testing/test-utils';

test('signing out forgets everything the user has loaded', async () => {
  let client!: ReturnType<typeof useQueryClient>;
  const SignOut = () => {
    client = useQueryClient();
    const logout = useLogout();
    return <button onClick={() => logout.mutate({})}>Sign Out</button>;
  };
  await renderApp(<SignOut />);
  const keys = [
    ['discussions', { q: '' }],
    ['discussions', 'abc'],
    ['comments'],
  ];
  keys.forEach((key) =>
    client.setQueryData<object>(key, { title: 'secret draft' }),
  );

  await userEvent.click(screen.getByRole('button', { name: 'Sign Out' }));

  await waitFor(() =>
    keys.forEach((key) => expect(client.getQueryData(key)).toBeUndefined()),
  );
});

const auth = configureAuth(authConfig);

export const { useUser, useLogin, useRegister, AuthLoader } = auth;

export const useLogout: typeof auth.useLogout = (options) => {
  const queryClient = useQueryClient();

  return auth.useLogout({
    ...options,
    onSuccess: (...args) => {
      // what one user has loaded, drafts included, must not reach the next one
      queryClient.removeQueries({
        predicate: ({ queryKey }) => queryKey[0] !== 'authenticated-user',
      });
      options?.onSuccess?.(...args);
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
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { ReactQuer
... [1679 more characters]
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && sed -n 30,90p src/app/routes/app/__tests__/activity.test.tsx
````
<details><summary>result, 1800 chars</summary>

````
      createdAt: new Date(2024, 0, 1).getTime() + index * 60_000,
    }),
  );
  return { user, discussion };
};

const items = async () =>
  within(
    await screen.findByRole('list', { name: 'activity' }, { timeout: 4000 }),
  ).getAllByRole('listitem');

const render = (user: any, url = PATH) =>
  renderApp(<ActivityRoute />, {
    user,
    path: PATH,
    url,
    routes: [{ path: '/elsewhere', element: <p>Elsewhere</p> }],
  });

test('each entry says who did what where and when, newest first', async () => {
  const { user, discussion } = await setup([
    'discussion_created',
    'discussion_edited',
    'comment_added',
    'comment_deleted',
    'discussion_closed',
    'discussion_reopened',
    'discussion_pinned',
    'discussion_unpinned',
  ]);
  await render(user);

  const rows = await items();
  const time = (index: number) =>
    formatDate(new Date(2024, 0, 1).getTime() + index * 60_000);
  expect(rows.map((row) => row.textContent)).toEqual(
    [
      'unpinned',
      'pinned',
      'reopened',
      'closed',
      'deleted a comment on',
      'commented on',
      'edited',
      'started',
    ].map((deed, i) => `Ann Lee ${deed} Summer party${time(7 - i)}`),
  );
  expect(
    within(rows[0]).getByRole('link', { name: 'Summer party' }),
  ).toHaveAttribute('href', `/app/discussions/${discussion.id}`);
});

test('20 per page with page links', async () => {
  const { user } = await setup(Array(21).fill('comment_added'));
  const { router } = await render(user);

  expect(await items()).toHaveLength(20);
  await userEvent.click(screen.getByRole('link', { name: 'Go to next page' }));
  await waitFor(() => expect(router.state.location.search).toBe('?page=2'));
  await waitFor(async () => expect(await items()).toHaveLength(1), {
    timeout: 4000,
````
</details>

**23. Bash** 
````
cat > /tmp/t.py <<'EOF'
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)==count,(f,old,s.count(old))
    open(f,'w').write(s.replace(old,new))
f='src/app/routes/app/__tests__/activity.test.tsx'
sub(f,"""    'discussion_unpinned',
  ]);
  await render""","""    'discussion_unpinned',
    'answer_marked',
    'answer_unmarked',
  ]);
  await render""")
sub(f,"""    [
      'unpinned',""","""    [
      'unmarked the answer in',
      'marked an answer in',
      'unpinned',""")
sub(f,"${time(7 - i)}`","${time(9 - i)}`")

sub('src/features/comments/api/create-report.ts',"""  return useMutation({
""","""  return useMutation({
    // confidential: what was sent is not kept once the form is gone
    gcTime: 0,
""")

f='src/testing/mocks/handlers/__tests__/answers.test.ts'
open(f,'a').write("""
test('an answer by a former member keeps their id out', async () => {
  const { other, comments, mark } = await scene(1);
  await request('DELETE', `/users/${other.id}`);
  const { body } = await mark(comments[0]);
  expect(body.author).toEqual({ firstName: 'Former', lastName: 'member' });
  expect(body).not.toHaveProperty('authorId');
});

test('marking records who did it, in which discussion', async () => {
  const { admin, id, comments, mark } = await scene(1);
  await mark(comments[0]);
  expect((await activity()).data[0]).toMatchObject({
    type: 'answer_marked',
    actorName: `${admin.firstName} ${admin.lastName}`,
    discussionId: id,
  });
});
""")

f='src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx'
sub(f,"""  await screen.findByText('second', {}, wait);
};""","""  await screen.findByText('second', {}, wait);
  return id;
};""")
open(f,'a').write("""
test(
  'a mark refused because the discussion was closed meanwhile takes the buttons away',
  { timeout: 15000 },
  async () => {
    const id = await open();
    db.discussion.update({
      where: { id: { equals: id } },
      data: { closed: true },
    });
    await userEvent.click(button(0, 'Mark as answer')!);
    await waitFor(
      () =>
        expect(
          screen.queryByRole('button', { name: /mark/i }),
        ).not.toBeInTheDocument(),
      wait,
    );
    expect(screen.queryByText('Answer')).not.toBeInTheDocument();
  },
);
""")

f='src/app/routes/app/__tests__/reports.test.tsx'
sub(f,"import { DashboardLayout }","import { QueryClient, useQueryClient } from '@tanstack/react-query';\nimport { useState } from 'react';\n\nimport { DashboardLayout }")
open(f,'a').write("""
test(
  'nothing about reports stays in the browser once the form and the page are left',
  { timeout: 20000 },
  async () => {
    const { user, id } = await scene('ADMIN');
    let client!: QueryClient;
    const Pages = () => {
      client = useQueryClient();
      const [shown, setShown] = useState('discussion');
      return (
        <>
          <button onClick={() => setShown('reports')}>to reports</button>
          <button onClick={() => setShown('nothing')}>le
... [2419 more characters]
````
<details><summary>result, 411 chars</summary>

````
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
 Test Files  6 passed (6)
      Tests  42 passed (42)
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
````
</details>

Now the skill's mutation check: break each stated property in the source and confirm a test fails.


**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat > /tmp/m.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/'; F='src/features/'
M=[
# answers API
(H+'comments.ts',"user?.role !== 'ADMIN' && discussion.authorId !== user?.id","false",'answers.test'),
(H+'comments.ts',"user?.role !== 'ADMIN' && discussion.authorId !== user?.id","user?.role !== 'ADMIN'",'answers.test'),
(H+'comments.ts',"    if (discussion.closed) {\n      return closedRefusal();\n    }\n    if (user?.role","    if (user?.role",'answers.test'),
(H+'comments.ts',"comment && findVisibleDiscussion(user, comment.discussionId);","comment && db.discussion.findFirst({ where: { id: { equals: comment.discussionId } } });",'answers.test'),
(H+'comments.ts',"data: { isAnswer: false },","data: {},",'answers.test'),
(H+'comments.ts',"            discussionId: { equals: discussion.id },\n            isAnswer","            isAnswer",'answers.test'),
(H+'comments.ts',"if (comment.isAnswer !== isAnswer) {","if (true) {",'answers.test'),
(H+'comments.ts',".sort((a, b) => Number(b.isAnswer) - Number(a.isAnswer));",";",'answers.test'),
(H+'comments.ts',"body: data.body,","...(data as any),",'answers.test'),
(H+'comments.ts',"      ...rest,\n","      ...result,\n",'answers.test'),
(H+'discussions.ts',"answered: isAnswered(discussion.id),","",'answers.test'),
('src/testing/mocks/present-discussion.ts',"answered: isAnswered(discussion.id),","",'answers.test'),
# reports API
(H+'reports.ts',".trim();",";",'reports.test'),
(H+'reports.ts',"if (!reason) {","if (false) {",'reports.test'),
(H+'reports.ts',"if (comment.authorId === user?.id) {","if (false) {",'reports.test'),
(H+'reports.ts',"      if (user?.role !== 'ADMIN') {\n        return refuse(403, 'Forbidden');\n      }\n      const data","      const data",'reports.test'),
(H+'reports.ts',"        if (user?.role !== 'ADMIN') {\n          return refuse(403, 'Forbidden');\n        }\n","",'reports.test'),
(H+'reports.ts',"|| !findReportable(user, report.commentId)","",'reports.test'),
(H+'reports.ts',"if (!comment) return [];","if (!comment) return [];\n          ",None),
(H+'reports.ts',"const comment = findReportable(user, report.commentId);","const comment = findComment(report.commentId)!;",'reports.test'),
(H+'reports.ts',".sort((a, b) => b.createdAt - a.createdAt)",".sort((a, b) => a.createdAt - b.createdAt)",'reports.test'),
(H+'reports.ts',"const { firstName, lastName } = findAuthor(teamId, userId);","const { firstName, lastName } = db.user.findFirst({ where: { id: { equals: userId } } }) ?? findAuthor(teamId, userId);",'reports.test'),
(H+'comments.ts',"if (result) {\n          await deleteReportsOf","if (false) {\n          await deleteReportsOf",'reports.test'),
(H+'comments.ts',"if (result) {\n          await deleteReportsOf","if (true) {\n          await deleteReportsOf",'reports.test'),
(H+'discussions.ts',"        await deleteReportsOf(\n","        void (\n",'reports.test'),
# UI
(F+'comments/components/comments-list.tsx',"!isClos
... [1963 more characters]
````
<details><summary>result, 2435 chars</summary>

````
SURVIVED src/testing/mocks/handlers/reports.ts 'const { firstName, lastName } = findAuthor(teamId, userId);' 'const { firstName, lastName } = db.user.findFirst({ where: { id: { equals: userId } } }) ?? findAuthor(teamId, userId);'
done 38
 M .eslintrc.cjs
 M src/app/router.tsx
 M src/app/routes/app/__tests__/activity.test.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/activity/components/activity-list.tsx
 M src/features/comments/api/delete-comment.ts
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/lib/authorization.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/present-discussion.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-CLOSE.json
 M ../../specgraph/nodes/behaviors/ACT-UI.json
 M ../../specgraph/nodes/domains/DOM-ACT.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-ACT-COMPLETE.json
 M ../../specgraph/nodes/policies/POL-MUTED.json
?? src/app/routes/app/__tests__/reports.test.tsx
?? src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx
?? src/app/routes/app/reports.tsx
?? src/features/comments/api/create-report.ts
?? src/features/comments/api/mark-answer.ts
?? src/features/comments/components/mark-answer.tsx
?? src/features/comments/components/report-comment.tsx
?? src/features/reports/
?? src/testing/mocks/answers.ts
?? src/testing/mocks/handlers/__tests__/answers.test.ts
?? src/testing/mocks/handlers/__tests__/reports.test.ts
?? src/testing/mocks/handlers/reports.ts
?? src/testing/mocks/reports.ts
?? ../../specgraph/nodes/api_contracts/API-ANSWER.json
?? ../../specgraph/nodes/api_contracts/API-REPORT.json
?? ../../specgraph/nodes/behaviors/ANSWER-API.json
?? ../../specgraph/nodes/behaviors/ANSWER-UI.json
?? ../../specgraph/nodes/behaviors/REPORT-API.json
?? ../../specgraph/nodes/behaviors/REPORT-UI.json
?? ../../specgraph/nodes/domains/DOM-ANSWER.json
?? ../../specgraph/nodes/domains/DOM-REPORT.json
?? ../../specgraph/nodes/features/ANSWERS.json
?? ../../specgraph/nodes/features/REPORTS.json
?? ../../specgraph/nodes/policies/POL-REPORT-PRIVATE.json
````
</details>

**25. Bash** 
````
cat playwright.config.ts; ls .env* ; ls mocked-db.json 2>/dev/null; git check-ignore mocked-db.json test-results playwright-report e2e/.auth
````
<details><summary>result, 1662 chars</summary>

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
````
</details>

**26. Bash** 
````
cp mocked-db.json /tmp/mocked-db.bak; git ls-files --error-unmatch mocked-db.json 2>&1 | head -1; (yarn vite-node mock-server.ts >/tmp/mock.log 2>&1 &) ; sleep 4; timeout 200 yarn playwright test --reporter=line 2>&1 | tail -30
````
<details><summary>result, 1496 chars</summary>

````
cp: cannot stat 'mocked-db.json': No such file or directory
error: pathspec 'mocked-db.json' did not match any file(s) known to git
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
````
</details>

The repo's Playwright expects a browser build that isn't installed. I'll use a temporary config that points at the preinstalled Chromium and remove it afterwards.


**27. Bash** 
````
cat > tmp-pw.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
};
EOF
timeout 250 yarn -s playwright test -c tmp-pw.config.ts 2>&1 | tail -30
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
[1A[2K  3 passed (24.0s)
````
</details>

**28. Bash** 
````
rm -rf tmp-pw.config.ts test-results playwright-report e2e/.auth; pkill -f mock-server; rm -f mocked-db.json; yarn vitest run 2>&1 | grep -E '×|Tests |Test Files|FAIL'; yarn -s check-types; yarn -s lint; cd ../..; npx --no-install prettier --version >/dev/null 2>&1; ursus check --strict; ursus fmt --check; ursus affected --since HEAD; git status --short | grep -v '^ M\|^??'
ursus context ANSWER-API ANSWER-UI REPORT-API REPORT-UI --rule-titles
````
<details><summary>result, 9225 chars</summary>

````
 Test Files  44 passed (44)
      Tests  181 passed (181)
ok: 0 error(s), 0 warning(s)
Changed: API-CLOSE, POL-ACT-COMPLETE, POL-MUTED, DOM-ACT, ANSWERS, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, REPORTS, POL-REPORT-PRIVATE, DOM-REPORT, API-REPORT, REPORT-API, REPORT-UI
Changed, but not in what they say: APP, ACT-UI

Not edited, but built on a change. Read each one:
CLOSE-API	The mocked API closes, reopens and freezes discussions	via API-CLOSE
ACT-API	The mocked API records and lists the activity	via DOM-ACT
API-ACT	GET /activity	via DOM-ACT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-ACT-COMPLETE	Everything done in a discussion shows in the activity	binds 37 nodes
POL-MUTED	A muted discussion does not make itself heard	binds 37 nodes
POL-REPORT-PRIVATE	A report is between its sender and the admins	binds 37 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
# ANSWER-API [behavior]: The mocked API keeps the answer of a discussion

When a client marks or unmarks a comment, the mocked API answers as API-ANSWER and DOM-ANSWER say.

Rules: the shared ones
In: ANSWERS
Implements: API-ANSWER, DOM-ANSWER
Depends on: CLOSE-API

# ANSWER-UI [behavior]: Mark and unmark the answer at a comment

When the person who started a discussion, or an admin, clicks 'Mark as answer' at a comment, it becomes the first comment on the page and carries the word 'Answer'; 'Unmark answer' there takes that back. The row of an answered discussion in the list holds the word 'Answered'.
- Nobody else is offered the two buttons, and nobody is while the discussion is closed; the word 'Answer' is shown to every reader.
- Decided for the owner: neither button asks or shows a success message, as both can be taken back.
- A mark that is refused because the page was out of date reloads the discussion and its comments.

Rules: the shared ones
In: ANSWERS
Depends on: ANSWER-API

# REPORT-API [behavior]: The mocked API keeps the reports

When a client sends, lists or removes reports, the mocked API answers as API-REPORT and DOM-REPORT say.

Rules: the shared ones
In: REPORTS
Implements: API-REPORT, DOM-REPORT

# REPORT-UI [behavior]: Report a comment; admins work through the Reports page

When somebody clicks 'Report' at a comment that somebody else wrote, a form with 'Reason' and the button 'Send report' opens. Admins find the page 'Reports
... [6725 more characters]
````
</details>

Two gaps remain. Nothing tests that the list gets refreshed after marking, or that the new report form asks before discarding. Adding both.


**29. Bash** 
````
python3 -I - <<'EOF'
f='apps/react-vite/src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx'
s=open(f).read()
s=s.replace("""import { useNotifications }""","""import { QueryClient, useQueryClient } from '@tanstack/react-query';

import { useNotifications }""")
s=s.replace("""  answer = false,
} = {}) => {""","""  answer = false,
  onClient = (_: QueryClient) => {},
} = {}) => {""")
s=s.replace("""  await renderApp(<DiscussionRoute />, {""","""  const Page = () => {
    onClient(useQueryClient());
    return <DiscussionRoute />;
  };
  await renderApp(<Page />, {""")
s+="""
test('marking makes the loaded lists out of date', { timeout: 15000 }, async () => {
  let client!: QueryClient;
  await open({ onClient: (c) => (client = c) });
  const key = ['discussions', { q: '' }];
  client.setQueryData(key, { data: [] });
  await userEvent.click(button(0, 'Mark as answer')!);
  await waitFor(
    () => expect(client.getQueryState(key)?.isInvalidated).toBe(true),
    wait,
  );
});
"""
open(f,'w').write(s)
f='apps/react-vite/src/app/routes/app/__tests__/reports.test.tsx'
s=open(f).read()
s+="""
test(
  'closing a report that has been typed asks first',
  { timeout: 15000 },
  async () => {
    const { user, id } = await scene('USER');
    await renderApp(<DiscussionRoute />, {
      user,
      path: '/app/discussions/:discussionId',
      url: `/app/discussions/${id}`,
    });
    await userEvent.click(
      await screen.findByRole('button', { name: 'Report' }, wait),
    );
    await userEvent.type(screen.getByLabelText('Reason'), 'half');
    await userEvent.click(screen.getByRole('button', { name: 'Close' }));
    expect(await screen.findByText('Discard changes?')).toBeInTheDocument();
  },
);
"""
open(f,'w').write(s)
EOF
cd apps/react-vite && npx prettier --write src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx src/app/routes/app/__tests__/reports.test.tsx >/dev/null && yarn vitest run discussion-answer reports.test.tsx 2>&1 | grep -E '×|Tests |FAIL'
f=src/features/comments/api/mark-answer.ts; cp $f /tmp/ma.ts; sed -i "s/queryClient.invalidateQueries({ queryKey: \['discussions'\] });//" $f; yarn vitest run discussion-answer 2>&1 | grep -E '×|Tests '; cp /tmp/ma.ts $f
cd ../..; C="cd apps/react-vite && yarn vitest run"
ursus edit ANSWER-UI --verification "$C discussion-answer.test.tsx" --assert "the loaded lists are refreshed after marking"
ursus edit REPORT-UI --verification "$C reports.test.tsx" --assert "closing a typed report asks first"
ursus edit POL-ACT-COMPLETE --verification "$C src/testing/mocks/handlers/__tests__/answers.test.ts" --assert "marking and unmarking an answer record who did it and where"
ursus check --strict
cd apps/react-vite; yarn vitest run 2>&1 | grep -E '×|Tests |Test Files|FAIL'; yarn -s check-types; yarn -s lint; git status --short . | grep -E 'mocked|pw'
````
<details><summary>result, 996 chars</summary>

````
   × closing a report that has been typed asks first 699ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/__tests__/reports.test.tsx > closing a report that has been typed asks first
      Tests  1 failed | 12 passed (13)
   × a mark refused because the discussion was closed meanwhile takes the buttons away 5671ms
   × marking makes the loaded lists out of date 5672ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯
      Tests  2 failed | 6 passed (8)
edited
edited
edited
ok: 0 error(s), 0 warning(s)
   × closing a report that has been typed asks first 734ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/__tests__/reports.test.tsx > closing a report that has been typed asks first
 Test Files  1 failed | 43 passed (44)
      Tests  1 failed | 182 passed (183)

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx
  33:15  error  '_' is defined but never used  @typescript-eslint/no-unused-vars

✖ 1 problem (1 error, 0 warnings)
````
</details>

The deliberate break was caught by both tests. Now the discard test failure and the lint error.


**30. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && yarn vitest run reports.test.tsx -t 'typed asks' 2>&1 | grep -A5 'FAIL' | head -12
````
<details><summary>result, 267 chars</summary>

````
 FAIL  src/app/routes/app/__tests__/reports.test.tsx > closing a report that has been typed asks first
TestingLibraryElementError: Found multiple elements with the role "button" and name "Close"

Here are the matching elements:

Ignored nodes: comments, script, style
````
</details>

**31. Bash** 
````
sed -i "s/await userEvent.click(screen.getByRole('button', { name: 'Close' }));/\/\/ the footer's button, before the drawer's own cross\n    await userEvent.click(\n      screen.getAllByRole('button', { name: 'Close' })[0],\n    );/" src/app/routes/app/__tests__/reports.test.tsx && sed -i "s/onClient = (_: QueryClient) => {},/onClient = undefined as ((client: QueryClient) => void) | undefined,/; s/onClient(useQueryClient());/const client = useQueryClient();\n    onClient?.(client);/" src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx && npx prettier --write src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx src/app/routes/app/__tests__/reports.test.tsx >/dev/null; yarn vitest run 2>&1 | grep -E '×|Tests |Test Files|FAIL'; yarn -s check-types; yarn -s lint
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Playwright e2e (minor):** ran `yarn playwright test`; the repo's `@playwright/test` wants `chromium_headless_shell-1217`, which is not installed. Wanted the preinstalled Chromium to be picked up. Ran with a temporary config setting `executablePath`, then removed it: 3 passed.
- **Mocked DB in tests (minor):** counted rows with `db.report.count()`; `resetDb` only clears localStorage, so records stay across tests of one file and 7 new tests failed. Scoped all counts to the test's own records.
- **Graph rule vs. request, POL-ACT-COMPLETE (minor, guessed):** "everything done in a discussion shows in the activity" would publish reports, which the request calls confidential. Exempted sending and finishing reports.
- **Graph rule, POL-MUTED (minor, guessed):** unclear whether the Reports page "points out what is new". Decided it is a work list and shows reports from muted discussions too.
- **Self-made weak test (minor):** the first member test for the Reports link rendered the page without the layout, so "no link" could never fail. Caught because the admin test found no navigation; both now render inside `DashboardLayout`.
EOF
````
<details><summary>result, 57 chars</summary>

````
 Test Files  44 passed (44)
      Tests  183 passed (183)
````
</details>

**32. Bash** 
````
cd /work/bulletproof-react && git add -A && git status --short | grep -v '^[AM] ' ; cat > /tmp/msg <<'EOF'
feat: answers to discussions and reports of comments

The starter of a discussion and admins mark one comment as the answer.
Members report comments of others; admins work through them on
/app/reports. Comment creation now takes only body and discussionId, so a
client can no longer set isAnswer or another authorId.

Open decisions:
- POL-ACT-COMPLETE: old "Deciding what one hears for oneself (muting) is not something done in a discussion."; new, added: "Neither is sending a report to the admins or being done with one: that is confidential and records nothing." Alternative: show reports in the activity, which would disclose them.
- POL-MUTED: added "The list of open reports is work waiting for the admins, not news: it holds every open report, those from muted discussions too." Alternative: hide them from an admin who muted the discussion.
- DOM-ACT: marking and unmarking an answer are activity, with their own types. Alternative: count them as edits.
- DOM-ANSWER, API-CLOSE: a closed discussion refuses marking and unmarking (409). Alternative: allow an answer to be chosen after closing.
- ANSWER-UI: marking, replacing and unmarking do not ask. Alternative: a confirmation.
- REPORT-UI: "Done" asks first, as it cannot be taken back (POL-CONFIRM). Alternative: remove at once.
- DOM-REPORT: the same comment can be reported repeatedly; admins see reports on their own comments; a reason of only spaces is empty. Alternatives: one open report per person, hide them from the admin concerned.
- API-REPORT: reporting one's own comment is 400. Alternative: 403.
- REPORT-UI: each report links to its discussion. Alternative: no link.
EOF
git commit -q -F /tmp/msg && git status --short; git log --oneline | head -1; ursus sync --code apps/react-vite/src 2>&1 | tail -15
````
<details><summary>result, 106 chars</summary>

````
aa8e85e feat: answers to discussions and reports of comments
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

I've built both features, answers and reports, in `apps/react-vite`, including the mocked API, and committed them with the updated spec graph as one commit (`aa8e85e`).

**What you get**
- **Answers:** the person who started a discussion, and admins, can mark or unmark a comment. The answer comes first (even if it would have been on a later page), carries "Answer", and the discussion's row in the list says "Answered".
- **Reports:** there's a "Report" form on other people's comments, and an admin-only "Reports" page at `/app/reports` with "Done" on each report. Deleting a comment, or its whole discussion, removes its reports.
- **A fix you didn't ask for:** creating a comment accepted any field the client sent, so someone could set the author. It now takes only the text and the discussion.

**Decisions you may want to overrule**

Two of them change existing project rules:
- **Activity:** the rule says everything done in a discussion shows there. I exempted sending and finishing reports, because listing them would give away confidential reports.
- **Muted discussions:** an admin still sees reports from discussions they have muted. I treated the Reports page as a to-do list rather than news.

The others:
- **"Done" asks first** with a Cancel / Done dialog, because the project requires that for anything that can't be undone.
- **Closed discussions** can't have an answer marked or unmarked. Their comments can still be reported.
- **Activity entries:** marking and unmarking an answer now show in the activity.
- **No confirmation** for marking, replacing or unmarking an answer.
- **Report edge cases:**
  - The same comment can be reported more than once.
  - Admins see reports about their own comments.
  - A reason made only of spaces counts as empty.
  - Reporting your own comment returns 400.
- **Extra link:** each report links to its discussion.

**Checks**

| Check | Result |
|---|---|
| `yarn vitest run` | 183 tests passed |
| `yarn check-types`, `yarn lint` | clean |
| End-to-end tests | 3 passed |
| `ursus check --strict`, `ursus sync` | OK |

- **End-to-end setup:** the repo's Playwright version expects a browser that isn't installed here, so I ran those tests with a temporary config pointing at the installed Chromium.
- **Deliberately broken code:** I broke 38 behaviours on purpose to see whether tests notice. One change went unnoticed, and it makes no difference to the output because removed users are deleted anyway.
- **Not checked:** I didn't look at the new buttons and Reports page in a real browser, so their layout is unreviewed.

The work log is in `/work/handoff/worklog.md`.
