# 3 / s2


**1. Bash** 
````
git status --short && git log --oneline|head -3 && ls . specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 14795 chars</summary>

````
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
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--ba
... [12295 more characters]
````
</details>

**2. Bash** 
````
ursus context --outline && ls /opt/ursus/docs/examples && ursus lint | head -20
````
<details><summary>result, 9614 chars</summary>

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
  DRAFT [feature]: Discussion drafts
    API-DRAFT [api_contract]: Draft creation, publishing and refusals
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API creates, publishes and protects drafts
    DRAFT-UI [behavior]: Authors save, see and publish drafts
  FORMS [feature]: Forms
    FORM-DISCARD [behavior]: A closing form drawer asks before it discards changes

# Rules that bind them

## POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Disc
... [7114 more characters]
````
</details>

**3. Bash** 
````
ursus context DRAFT-API DRAFT-UI API-DRAFT DOM-DRAFT FORM-DISCARD DISC-PIN-UI DISC-API-PIN --rule-titles; ursus context --help | head -30
````
<details><summary>result, 11368 chars</summary>

````
# DRAFT-API [behavior]: The mocked API creates, publishes and protects drafts

When a client creates, publishes, pins or comments on drafts, the mocked API answers as API-DRAFT and DOM-DRAFT say.

Rules: the shared ones
In: DRAFT
Implements: API-DRAFT, DOM-DRAFT

# DRAFT-UI [behavior]: Authors save, see and publish drafts

When an admin saves the Create Discussion form with 'Save as draft', the drawer closes and the list shows the discussion with the word 'Draft' in its row; on its page a 'Publish' button publishes it.
- 'Save as draft' stands next to 'Submit', before it, so that the Enter key saves a draft and does not publish by accident.
- A draft's title cell holds a separate element with the text 'Draft'; its row has View and Delete and no Pin. Its page has Publish and Update Discussion and no comments section.
- After publishing, Publish is gone, the comments section appears and every list is refetched.

Rules: the shared ones
In: DRAFT
Depends on: DRAFT-API

# API-DRAFT [api_contract]: Draft creation, publishing and refusals

POST {API_URL}/discussions takes optional draft: true (only the boolean true makes a draft). PATCH ignores draft. PUT {API_URL}/discussions/:discussionId/publish, no body, answers 200 with the published discussion and persists it; on a discussion that is already published it succeeds and changes nothing, createdAt included. It answers 401 when signed out, 403 'Forbidden' for a non-admin, and 404 'Discussion not found' when the id is not a discussion the caller can see. Every discussion in every answer has draft. PATCH and DELETE on an id the caller cannot see answer 404 'Discussion not found' and change nothing; DELETE reaches only the caller's team. For the author, pinning a draft answers 400 'A draft cannot be pinned' and POST /comments on it 400 'A draft cannot be commented on'. For an id the caller cannot see (unknown, another team's, another person's draft) POST /comments answers 404 'Discussion not found'.

Rules: the shared ones
In: DRAFT

# DOM-DRAFT [domain]: Draft discussion

A discussion is a draft or published (draft: boolean). It is published when created unless created as a draft. Publishing is one way: nothing turns a discussion back into a draft. A published discussion counts as created at the moment of publishing (createdAt), for display and ordering. A draft can be edited and deleted like other discussions, by its author alone, and can be neither pinned nor commented on.

Rules: the shared ones
In: DRAFT

# FO
... [8868 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && git ls-files src e2e | grep -v '^src/components/ui/\(dialog\|drawer\|dropdown\|form\|link\|spinner\|md-preview\)/'; cat package.json | head -40
````
<details><summary>result, 6375 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests__/forms-discard.test.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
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
src/components/ui/notifications/__tests__/notifications.test.ts
src/components/ui/notifications/index.ts
src/components/ui/notifications/notification.stories.tsx
src/components/ui/notifications/notification.tsx
src/components/ui/notifications/notifications-store.ts
src/components/ui/notifications/notifications.tsx
src/components/ui/table/index.ts
src/components/ui/table/pagination.tsx
src/components/ui/table/table.stories.tsx
src/components/ui/table/table.tsx
src/config/env.ts
src/config/paths.ts
src/features/auth/components/__tests__/login-form.test.tsx
src/features/auth/components/__tests__/register-form.test.tsx
src/features/auth/components/login-form.tsx
src/features/auth/components/register-form.tsx
src/features/comments/api/create-comment.ts
src/features/comments/api/delete-comment.ts
src/features/comments/api/get-comments.ts
src/features/comments/components/comment
... [3875 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat testing/mocks/handlers/{discussions,comments,users,auth,teams}.ts testing/mocks/{db,utils,discussion-visibility}.ts types/api.ts
````
<details><summary>result, 27038 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import { findVisibleDiscussion, isVisibleTo } from '../discussion-visibility';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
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

const parsePage = (value: string | null) =>
  value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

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
      return HttpResponse.json(discussion);
    }
    if (
      pinned &&
      db.discus
... [24538 more characters]
````
</details>

**6. Bash** 
````
cat features/comments/*/*.tsx features/comments/api/*.ts features/discussions/components/{discussion-view,discussions-list,publish-discussion,delete-discussion,update-discussion,pin-discussion}.tsx features/discussions/api/{publish-discussion,get-discussion,get-discussions,delete-discussion}.ts
````
<details><summary>result, 26661 chars</summary>

````
import { ArchiveX } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { useUser } from '@/lib/auth';
import { POLICIES, Authorization } from '@/lib/authorization';
import { User } from '@/types/api';
import { formatDate } from '@/utils/format';

import { useInfiniteComments } from '../api/get-comments';

import { DeleteComment } from './delete-comment';

type CommentsListProps = {
  discussionId: string;
};

export const CommentsList = ({ discussionId }: CommentsListProps) => {
  const user = useUser();
  const commentsQuery = useInfiniteComments({ discussionId });

  if (commentsQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const comments = commentsQuery.data?.pages.flatMap((page) => page.data);

  if (!comments?.length)
    return (
      <div
        role="list"
        aria-label="comments"
        className="flex h-40 flex-col items-center justify-center bg-white text-gray-500"
      >
        <ArchiveX className="size-10" />
        <h4>No Comments Found</h4>
      </div>
    );

  return (
    <>
      <ul aria-label="comments" className="flex flex-col space-y-3">
        {comments.map((comment, index) => (
          <li
            aria-label={`comment-${comment.body}-${index}`}
            key={comment.id || index}
            className="w-full bg-white p-4 shadow-sm"
          >
            <Authorization
              policyCheck={POLICIES['comment:delete'](
                user.data as User,
                comment,
              )}
            >
              <div className="flex justify-between">
                <div>
                  <span className="text-xs font-semibold">
                    {formatDate(comment.createdAt)}
                  </span>
                  {comment.author && (
                    <span className="text-xs font-bold">
                      {' '}
                      by {comment.author.firstName} {comment.author.lastName}
                    </span>
                  )}
                </div>
                <DeleteComment discussionId={discussionId} id={comment.id} />
              </div>
            </Authorization>

            <MDPreview value={comment.body} />
          </li>
        ))}
      </ul>
      {commentsQuery.hasNextPage && (
        <div className="flex i
... [24161 more characters]
````
</details>

**7. Bash** 
````
cat app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/{users,profile,dashboard}.tsx features/users/*/* components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/table/{table,pagination}.tsx components/layouts/{dashboard,content}-layout.tsx components/ui/form/form-drawer.tsx lib/{auth,authorization}.tsx utils/format.ts
````
<details><summary>result, 2222 chars</summary>

````
<persisted-output>
Output too large (40.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/6bb81dfb-c202-481c-ae15-3ed748bd3f8a/tool-results/bgckyhtub.txt

Preview (start and end):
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
[… 39KB omitted …]
  'comment:delete': (user: User, comment: Comment) => {
    if (user.role === 'ADMIN') {
      return true;
    }

    if (user.role === 'USER' && comment.author?.id === user.id) {
      return true;
    }

    return false;
  },
};

export const useAuthorization = () => {
  const user = useUser();

  if (!user.data) {
    throw Error('User does not exist!');
  }

  const checkAccess = React.useCallback(
    ({ allowedRoles }: { allowedRoles: RoleTypes[] }) => {
      if (allowedRoles && allowedRoles.length > 0 && user.data) {
        return allowedRoles?.includes(user.data.role);
      }

      return true;
    },
    [user.data],
  );

  return { checkAccess, role: user.data.role };
};

type AuthorizationProps = {
  forbiddenFallback?: React.ReactNode;
  children: React.ReactNode;
} & (
  | {
      allowedRoles: RoleTypes[];
      policyCheck?: never;
    }
  | {
      allowedRoles?: never;
      policyCheck: boolean;
    }
);

export const Authorization = ({
  policyCheck,
  allowedRoles,
  forbiddenFallback = null,
  children,
}: AuthorizationProps) => {
  const { checkAccess } = useAuthorization();

  let canAccess = false;

  if (allowedRoles) {
    canAccess = checkAccess({ allowedRoles });
  }

  if (typeof policyCheck !== 'undefined') {
    canAccess = policyCheck;
  }

  return <>{canAccess ? children : forbiddenFallback}</>;
};
import { default as dayjs } from 'dayjs';

export const formatDate = (date: number) =>
  dayjs(date).format('MMMM D, YYYY h:mm A');
</persisted-output>
````
</details>

**8. Bash** 
````
cat testing/test-utils.tsx testing/data-generators.ts app/routes/app/discussions/__tests__/{discussion,discussions-drafts}.test.tsx testing/mocks/handlers/__tests__/discussions-drafts.test.ts app/routes/app/discussions/__tests__/discussions-page.tsx; grep -rn "logout\|useLogout\|switch\|confirm" --include=*.tsx app components/layouts features | head -30
````
<details><summary>result, 21621 chars</summary>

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
... [19121 more characters]
````
</details>

**9. Bash** 
````
cat app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/{users,dashboard}.tsx features/users/components/*.tsx features/users/api/*.ts
````
<details><summary>result, 13762 chars</summary>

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
... [11262 more characters]
````
</details>

**10. Bash** 
````
cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/table/{table,pagination}.tsx components/layouts/dashboard-layout.tsx lib/{auth,authorization,api-client}.ts* ; ls components/ui/form components/ui/dialog; cat components/ui/form/form-drawer.tsx
````
<details><summary>result, 27167 chars</summary>

````
import { CircleAlert, Info } from 'lucide-react';
import * as React from 'react';
import { useEffect } from 'react';

import { Button } from '@/components/ui/button';
import { useDisclosure } from '@/hooks/use-disclosure';

import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '../dialog';

export type ConfirmationDialogProps = {
  triggerButton: React.ReactElement;
  confirmButton: React.ReactElement;
  title: string;
  body?: string;
  cancelButtonText?: string;
  icon?: 'danger' | 'info';
  isDone?: boolean;
};

export const ConfirmationDialog = ({
  triggerButton,
  confirmButton,
  title,
  body = '',
  cancelButtonText = 'Cancel',
  icon = 'danger',
  isDone = false,
}: ConfirmationDialogProps) => {
  const { close, open, isOpen } = useDisclosure();
  const cancelButtonRef = React.useRef(null);

  useEffect(() => {
    if (isDone) {
      close();
    }
  }, [isDone, close]);

  return (
    <Dialog
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          close();
        } else {
          open();
        }
      }}
    >
      <DialogTrigger asChild>{triggerButton}</DialogTrigger>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader className="flex">
          <DialogTitle className="flex items-center gap-2">
            {' '}
            {icon === 'danger' && (
              <CircleAlert className="size-6 text-red-600" aria-hidden="true" />
            )}
            {icon === 'info' && (
              <Info className="size-6 text-blue-600" aria-hidden="true" />
            )}
            {title}
          </DialogTitle>
        </DialogHeader>

        <div className="mt-3 text-center sm:ml-4 sm:mt-0 sm:text-left">
          {body && (
            <div className="mt-2">
              <p>{body}</p>
            </div>
          )}
        </div>

        <DialogFooter>
          {confirmButton}
          <Button ref={cancelButtonRef} variant="outline" onClick={close}>
            {cancelButtonText}
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
};
import { ArchiveX } from 'lucide-react';
import * as React from 'react';

import { BaseEntity } from '@/types/api';
import { cn } from '@/utils/cn';

import { TablePagination, TablePaginationProps } from './pagination';

const TableElement = React.forwardRef<
  HTMLTableElement,
  React.HTMLAttributes<HTMLTableElement>
>(({ className, ...props }, ref) => (
  <div cl
... [24667 more characters]
````
</details>

I'm done reading the code and have a design. Next I'll write the spec nodes, then the code and tests.


**11. Bash** 
````
cd /work/bulletproof-react && set -e
V="cd apps/react-vite && yarn vitest run"
ursus new feature CLOSE --parent APP --title "Closed discussions" --description "Freezing a discussion as the record of what was agreed." 
ursus new feature PEOPLE --parent APP --title "People" --description "How the people named in the app are shown."

ursus new policy POL-CONFIRM --title "What cannot be taken back asks first" --severity hard \
 --rule "From now on, everything in the app that cannot be taken back asks first, those actions added later too: in a dialog with a 'Cancel' button and one that has the name of the action, such as 'Publish'. Nothing happens before that button is clicked. Deleting (a discussion, a comment, a user) and publishing a draft are such actions. Decided for the owner: what can be taken back does not ask (Pin, Unpin, Close discussion, Reopen discussion). Decided for the owner: sending a form (creating, also Submit in Create Discussion, or editing) is not asked about: what was created can be deleted and what was edited can be edited again." \
 --link constrains:APP \
 --verification "$V discussions-drafts.test.tsx discussion.test.tsx discussions.test.tsx confirm.test.tsx" \
 --assert "Publish opens a dialog with Cancel and Publish; the draft stays a draft until Publish in the dialog" \
 --assert "Cancel changes nothing" \
 --assert "deleting a discussion, a comment and a user ask in a dialog with Cancel"

ursus new policy POL-COUNTS --title "How numbers of things are shown" --severity hard \
 --rule "From now on, every number of things that the app shows is exact up to 99 and '99+' above that, followed by the noun: '1 comment', '12 comments', '99 comments', '99+ comments'. The noun is singular for exactly 1. All such numbers go through formatCount in src/utils/format.ts. Page numbers and limits named in messages are not numbers of things in this sense. The API answers with exact numbers." \
 --link constrains:APP \
 --verification "$V format.test.ts" \
 --assert "0, 1, 2, 99 and 100 read '0 comments', '1 comment', '2 comments', '99 comments', '99+ comments'"

ursus new policy POL-FORMER --title "People who left are 'Former member'" --severity hard \
 --rule "From now on, wherever the app or the API names a person who is not in the team any more, it says 'Former member', in every answer and view, those added later too: in the API the person is firstName 'Former' and lastName 'member' and nothing else about them, so no id (also no authorId next to it), email, bio or role. This includes the answer to removing the person. What they wrote stays. The app keeps showing no old name that it had loaded before its user removed the person." \
 --link constrains:APP

ursus new behavior PEOPLE-FORMER --parent PEOPLE --title "Removed members are named 'Former member'" \
 --expectation "When an admin removes someone from the team, that person's discussions and comments stay, and the list answer, the discussion, its comments and the pages showing them nam
... [5725 more characters]
````
<details><summary>result, 3568 chars</summary>

````
created nodes/features/CLOSE.json
created nodes/features/PEOPLE.json
error: unexpected argument '--rule' found

  tip: to pass '--rule' as a value, use '-- --rule'

Usage: ursus new --title <TITLE> --severity <SEVERITY> <TY> <ID>

For more information, try '--help'.
error: unexpected argument '--rule' found

  tip: to pass '--rule' as a value, use '-- --rule'

Usage: ursus new --title <TITLE> --severity <SEVERITY> <TY> <ID>

For more information, try '--help'.
error: unexpected argument '--rule' found

  tip: to pass '--rule' as a value, use '-- --rule'

Usage: ursus new --title <TITLE> --severity <SEVERITY> <TY> <ID>

For more information, try '--help'.
created nodes/behaviors/PEOPLE-FORMER.json
error: unexpected argument '--definition' found

  tip: a similar argument exists: '--verification'

Usage: ursus new --title <TITLE> --verification <VERIFICATION> <TY> <ID>

For more information, try '--help'.
error: unexpected argument '--definition' found

  tip: a similar argument exists: '--verification'

Usage: ursus new --title <TITLE> --verification <VERIFICATION> <TY> <ID>

For more information, try '--help'.
created nodes/behaviors/CLOSE-API.json
note: CLOSE-API implements API-CLOSE: there is no node API-CLOSE yet. Create it, or `ursus unlink CLOSE-API implements API-CLOSE`; until then `ursus check` fails
note: CLOSE-API implements DOM-CLOSED: there is no node DOM-CLOSED yet. Create it, or `ursus unlink CLOSE-API implements DOM-CLOSED`; until then `ursus check` fails
created nodes/behaviors/CLOSE-UI.json
created nodes/behaviors/DISC-COUNT.json
edited
edited
edited
9:- The existing discussions.test.tsx expects the row name `<title> <date> View Delete Discussion`; for an admin it becomes `<title> <date> View Pin Delete Discussion`.
# DISC-FRESH [behavior]: The list is current after create, edit and delete

When a discussion has been created, edited or deleted, the list next shown (any search, sort or page) reflects it.
- `useUpdateDiscussion` today refetches only the detail query, so the cached list keeps the old title for up to 60 s, and with title search and sort also the wrong matches and order. It must invalidate all discussion lists too.
- When a response has total > 0 but the requested page is past totalPages (for example after deleting the only row of the last page), the page replaces its address with the last page (keeping q and sort; no `page` if that is 1) instead of showing an empty table. Decided for the owner; it also applies to a hand-typed o
... [1068 more characters]
````
</details>

**12. Bash** 
````
for t in policy domain api_contract; do echo "== $t"; grep -n -i -A8 "## .*$t\b" /opt/ursus/docs/node-types.md | head -30; done; ursus new --help | tail -30
````
<details><summary>result, 1751 chars</summary>

````
== policy
== domain
== api_contract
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
````
</details>

**13. Bash** 
````
set -e
V="cd apps/react-vite && yarn vitest run"
ursus new policy POL-CONFIRM --title "What cannot be taken back asks first" --severity hard \
 --statement "From now on, everything in the app that cannot be taken back asks first, those actions added later too: in a dialog with a 'Cancel' button and one that has the name of the action, such as 'Publish'. Nothing happens before that button is clicked. Deleting (a discussion, a comment, a user) and publishing a draft are such actions. Decided for the owner: what can be taken back does not ask (Pin, Unpin, Close discussion, Reopen discussion). Decided for the owner: sending a form (creating, also Submit in Create Discussion, or editing) is not asked about: what was created can be deleted and what was edited can be edited again." \
 --link constrains:APP \
 --verification "$V discussions-drafts.test.tsx discussion.test.tsx discussions.test.tsx confirm.test.tsx" \
 --assert "Publish opens a dialog with Cancel and Publish; the draft stays a draft until Publish in the dialog" \
 --assert "Cancel changes nothing" \
 --assert "deleting a discussion, a comment and a user ask in a dialog with Cancel"

ursus new policy POL-COUNTS --title "How numbers of things are shown" --severity hard \
 --statement "From now on, every number of things that the app shows is exact up to 99 and '99+' above that, followed by the noun: '1 comment', '12 comments', '99 comments', '99+ comments'. The noun is singular for exactly 1. All such numbers go through formatCount in src/utils/format.ts. Page numbers and limits named in messages are not numbers of things in this sense. The API answers with exact numbers." \
 --link constrains:APP \
 --verification "$V format.test.ts" \
 --assert "0, 1, 2, 99 and 100 read '0 comments', '1 comment', '2 comments', '99 comments', '99+ comments'"

ursus new policy POL-FORMER --title "People who left are 'Former member'" --severity hard \
 --statement "From now on, wherever the app or the API names a person who is not in the team any more, it says 'Former member', in every answer and view, those added later too: in the API the person is firstName 'Former' and lastName 'member' and nothing else about them, so no id (also no authorId next to it), email, bio or role. This includes the answer to removing the person. What they wrote stays. The app keeps showing no old name that it had loaded before its user removed the person." \
 --link constrains:APP \
 --verification "$V former-member" \
 --assert "a removed person is named Former member with nothing else about them"

ursus new domain DOM-CLOSED --title "Closed discussion" \
 --statement "A discussion is open or closed (closed: boolean, open when created). A closed discussion is the record of what was agreed: as long as it is closed nothing in it changes, for nobody, admins included: no new comments, none deleted, no edits to title or body, nothing, whatever way of changing it is added later. Only deleting the whole discussion and pinning or unpinn
... [2052 more characters]
````
<details><summary>result, 1619 chars</summary>

````
created nodes/policies/POL-CONFIRM.json
created nodes/policies/POL-COUNTS.json
created nodes/policies/POL-FORMER.json
created nodes/domains/DOM-CLOSED.json
created nodes/api_contracts/API-CLOSE.json
error: no text contains: - The existing discussions.test.tsx expects the row name `<title> <date> View Delete Discussion`; for an admin it becomes `<title> <date> View Pin Delete Discussion`.
error: no text contains: - `useUpdateDiscussion` today refetches only the detail query, so the cached list keeps the old title for up to 60 s, and with title search and sort also the wrong matches and order. It must invalidate all discussion lists too.
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, DISC-PIN-UI, DRAFT-UI, CLOSE, PEOPLE, PEOPLE-FORMER, CLOSE-API, CLOSE-UI, DISC-COUNT, POL-CONFIRM, POL-COUNTS, POL-FORMER, DOM-CLOSED, API-CLOSE
Changed, but not in what they say: DISC, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
POL-CONFIRM	What cannot be taken back asks first	binds 19 nodes
POL-COUNTS	How numbers of things are shown	binds 19 nodes
POL-FORMER	People who left are 'Former member'	binds 19 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**14. Bash** 
````
ursus edit --help; cat specgraph/nodes/behaviors/DISC-PIN-UI.json specgraph/nodes/behaviors/DISC-FRESH.json
````
<details><summary>result, 5414 chars</summary>

````
Change what a node says, without touching its file: validated before writing. For links: `link`, `unlink`

Usage: ursus edit [OPTIONS] <--title <TITLE>|--text <TEXT>|--replace <OLD> <NEW>|--constraint <RULE>|--drop-constraint <TEXT>|--verification <COMMAND>|--assert <PROPERTY>|--drop-verification <TEXT>|--drop-assert <TEXT>|--category <CATEGORY>|--severity <SEVERITY>|--rationale <RATIONALE>> <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>             Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>             
      --text <TEXT>               The new expectation, statement or description, whichever the node has. `-` reads it from stdin
      --replace <OLD> <NEW>       Replace a passage that stands exactly once in the title, text, constraints, checks, asserts and rationale (repeatable)
      --constraint <RULE>         Add a rule for this node alone (repeatable)
      --drop-constraint <TEXT>    Drop the constraint that contains TEXT (repeatable)
      --verification <COMMAND>    Add a check (repeatable). A command that the node already has only gets the --assert entries
      --assert <PROPERTY>         A property that the one --verification must prove (repeatable)
      --drop-verification <TEXT>  Drop the check whose command contains TEXT (repeatable)
      --drop-assert <TEXT>        Drop the assert that contains TEXT (repeatable)
      --category <CATEGORY>       
      --severity <SEVERITY>       
      --rationale <RATIONALE>     
  -h, --help                      Print help
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DISC-PIN-UI",
  "type": "behavior",
  "title": "Admins pin and unpin from the list; everyone sees Pinned",
  "expectation": "When an admin clicks `Pin` or `Unpin` in a row, the API is called and the list reloads with the new state and order; a pinned row shows `Pinned` to every user.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx",
      "asserts": [
        "admin: Pin on the oldest row moves it first, shows Pinned and Unpin",
        "Unpin restores",
        "with 3 pinned, Pin on a fourth shows `You can pin at most 3 discussions` exactly once and no Pinned in that row",
        "USER: sees Pinned in the pinned row and no Pin or Unpin button"
      ]
    }
  ],
  "constraints":
... [2914 more characters]
````
</details>

**15. Bash** 
````
set -e
ursus edit DISC-PIN-UI --drop-constraint "The existing discussions.test.tsx" --constraint "An admin's row name is \`<title> <date> <comment count> View Pin Delete Discussion\`."
ursus edit DISC-FRESH --drop-constraint "refetches only the detail query" --constraint "Editing invalidates all discussion lists, not only the discussion itself."
ursus edit API-DISC-LIST --replace "next to today's fields " "" 
ursus show API-DISC-LIST | head -5; ursus check --strict; ursus affected DISC-API-LIST | head -3
````
<details><summary>result, 1234 chars</summary>

````
edited
edited
edited
# API-DISC-LIST [api_contract]: GET /discussions with search, sort and page

GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team, without other people's drafts. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each listed Discussion carries `commentCount`, the exact number of its comments. Each Discussion carries `pinned: boolean` (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).
--- links out:
constrains	DISC-API-LIST	List API searches, sorts and pages the team's discussions
ok: 0 error(s), 0 warning(s)
dependents	DISC-API-PIN	1	Pin API enforces the admin rule and the limit of 3
dependents	DISC-COUNT	1	Each row shows the number of comments
dependents	DISC-SEARCH	1	Search box filters the list after typing pauses
````
</details>

**16. Bash** 
````
ursus context DOM-CLOSED API-CLOSE CLOSE-API CLOSE-UI DISC-COUNT PEOPLE-FORMER DRAFT-UI --rule-titles | tail -40; cat apps/react-vite/src/components/ui/button/button.tsx apps/react-vite/src/components/ui/form/index.ts apps/react-vite/src/features/discussions/components/create-discussion.tsx | head -90
````
<details><summary>result, 6219 chars</summary>

````
A team's discussion list, as one user sees it (without other people's drafts), is defined by a search term q, a sort and a page. Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring case. Only the title is searched. Sort is one of `newest` (createdAt descending, the default), `oldest` (createdAt ascending) or `title` (title ascending, ignoring case). Any other value means `newest`. Order: matching pinned discussions first, then matching unpinned ones, each group in the chosen sort. Matching and ordering apply to all of those discussions before the list is cut into pages of 10. Page is a positive integer; anything else means 1. Decided for the owner: inside the pinned group the chosen sort applies too (not pin time). Decided for the owner: discussions with equal titles (ignoring case) are ordered newest first. Decided for the owner: `newest` as default replaces today's order, which is the mock database insertion order (oldest first).

## DRAFT-API [behavior]: The mocked API creates, publishes and protects drafts

When a client creates, publishes, pins or comments on drafts, the mocked API answers as API-DRAFT and DOM-DRAFT say.

## API-DRAFT [api_contract]: Draft creation, publishing and refusals

POST {API_URL}/discussions takes optional draft: true (only the boolean true makes a draft). PATCH ignores draft. PUT {API_URL}/discussions/:discussionId/publish, no body, answers 200 with the published discussion and persists it; on a discussion that is already published it succeeds and changes nothing, createdAt included. It answers 401 when signed out, 403 'Forbidden' for a non-admin, and 404 'Discussion not found' when the id is not a discussion the caller can see. Every discussion in every answer has draft. PATCH and DELETE on an id the caller cannot see answer 404 'Discussion not found' and change nothing; DELETE reaches only the caller's team. For the author, pinning a draft answers 400 'A draft cannot be pinned' and POST /comments on it 400 'A draft cannot be commented on'. For an id the caller cannot see (unknown, another team's, another person's draft) POST /comments answers 404 'Discussion not found'.

## DOM-DRAFT [domain]: Draft discussion

A discussion is a draft or published (draft: boolean). It is published when created unless created as a draft. Publishing is one way: nothing turns a discussion back into a draft. A 
... [3719 more characters]
````
</details>

Spec nodes are in place. Now the implementation.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat features/discussions/api/update-discussion.ts > /dev/null && cat > /tmp/impl.py <<'EOF'
import re,pathlib
def sub(f,old,new,count=1):
    p=pathlib.Path(f); s=p.read_text()
    assert s.count(old)>=1,(f,old)
    p.write_text(s.replace(old,new,count))
def write(f,s): pathlib.Path(f).write_text(s)

f='types/api.ts'
sub(f,"export type AuthResponse","""// someone who is not in the team any more has a name and nothing else
export type Author = Pick<User, 'firstName' | 'lastName'> &
  Partial<Omit<User, 'firstName' | 'lastName'>>;

export type AuthResponse""")
sub(f,"  author: User;\n  pinned","  author: Author;\n  pinned")
sub(f,"  draft: boolean;\n}>;","""  draft: boolean;
  closed: boolean;
}>;

export type ListedDiscussion = Discussion & { commentCount: number };""")
sub(f,"  discussionId: string;\n  author: User;","  discussionId: string;\n  author: Author;")
sub('testing/mocks/db.ts',"    draft: Boolean,\n","    draft: Boolean,\n    closed: Boolean,\n")

write('testing/mocks/people.ts',"""import { db } from './db';
import { sanitizeUser } from './utils';

// all that is told about a person who is not in the team any more
export const FORMER_MEMBER = { firstName: 'Former', lastName: 'member' };

const findMember = (teamId: string | undefined, userId: string) =>
  db.user.findFirst({
    where: {
      id: { equals: userId },
      teamId: { equals: teamId },
    },
  });

// every answer that names a person goes through here
export const findAuthor = (teamId: string | undefined, authorId: string) => {
  const member = findMember(teamId, authorId);
  return member ? sanitizeUser(member) : FORMER_MEMBER;
};

// for answers that carry the stored record: the id of a former member stays out
export const presentRecord = <T extends { authorId: string }>(
  teamId: string | undefined,
  record: T | null,
) => {
  if (!record || findMember(teamId, record.authorId)) return record;
  const { authorId: _, ...rest } = record;
  return rest;
};
""")

write('testing/mocks/closed.ts',"""import { HttpResponse } from 'msw';

export const closedRefusal = () =>
  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });
""")

f='testing/mocks/handlers/discussions.ts'
s=pathlib.Path(f).read_text()
a=s.index("const findAuthor"); b=s.index("const notFound")
s=s[:a]+s[b:]
pathlib.Path(f).write_text(s)
sub(f,"import { db, persistDb } from '../db';\n","import { closedRefusal } from '../closed';\nimport { db, persistDb } from '../db';\n")
sub(f,"isVisibleTo } from '../discussion-visibility';\n","isVisibleTo } from '../discussion-visibility';\nimport { findAuthor, presentRecord } from '../people';\n")
sub(f,"  requireAdmin,\n  sanitizeUser,\n","  requireAdmin,\n")
sub(f,"""    if (discussion.pinned === pinned) {
      return HttpResponse.json(discussion);""","""    if (discussion.pinned === pinned) {
      return HttpResponse.json(presentRecord(user.teamId, discussion));""")
sub(f,"""    await persistDb('di
... [15526 more characters]
````
<details><summary>result, 2424 chars</summary>

````
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const updateDiscussionInputSchema = z.object({
  title: z.string().min(1, 'Required'),
  body: z.string().min(1, 'Required'),
});

export type UpdateDiscussionInput = z.infer<typeof updateDiscussionInputSchema>;

export const updateDiscussion = ({
  data,
  discussionId,
}: {
  data: UpdateDiscussionInput;
  discussionId: string;
}): Promise<Discussion> => {
  return api.patch(`/discussions/${discussionId}`, data);
};

type UseUpdateDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof updateDiscussion>;
};

export const useUpdateDiscussion = ({
  mutationConfig,
}: UseUpdateDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (data, ...args) => {
      // every list, and with the same prefix the discussion itself
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(data, ...args);
    },
    ...restConfig,
    mutationFn: updateDiscussion,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const reopenDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discussion> => {
  return api.delete(`/discussions/${discussionId}/close`);
};

type UseReopenDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof reopenDiscussion>;
};

export const useReopenDiscussion = ({
  mutationConfig,
}: UseReopenDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      // every list, and with the same prefix the discussion itself
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: reopenDiscussion,
  });
};
````
</details>

**18. Bash** 
````
cat > /tmp/impl2.py <<'EOF'
import pathlib
def sub(f,old,new):
    p=pathlib.Path(f); s=p.read_text(); assert old in s,(f,old); p.write_text(s.replace(old,new,1))
f='features/discussions/api/update-discussion.ts'
sub(f,"const { onSuccess, ...restConfig }","const { onSuccess, onError, ...restConfig }")
sub(f,"    ...restConfig,\n","""    onError: (...args) => {
      // e.g. closed meanwhile: reload, so that the change is not offered again
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onError?.(...args);
    },
    ...restConfig,
""")
f='app/routes/app/discussions/__tests__/discussions-drafts.test.tsx'
sub(f,"""    await userEvent.click(publish);

""","""    await userEvent.click(publish);
    const dialog = await screen.findByRole('dialog', {
      name: 'Publish Discussion',
    });
    await userEvent.click(
      within(dialog).getByRole('button', { name: 'Cancel' }),
    );
    await waitFor(() => expect(dialog).not.toBeInTheDocument());
    expect(db.discussion.getAll()[0].draft).toBe(true);

    await userEvent.click(screen.getByRole('button', { name: 'Publish' }));
    const again = await screen.findByRole('dialog', {
      name: 'Publish Discussion',
    });
    // asking alone publishes nothing
    expect(db.discussion.getAll()[0].draft).toBe(true);
    await userEvent.click(
      within(again).getByRole('button', { name: 'Publish' }),
    );

""")
sub(f,"""    expect(
      screen.queryByRole('button', { name: 'Publish' }),
    ).not.toBeInTheDocument();
    expect(notifications""","""    await waitFor(() =>
      expect(
        screen.queryByRole('button', { name: 'Publish' }),
      ).not.toBeInTheDocument(),
    );
    expect(notifications""")

pathlib.Path('utils/__tests__').mkdir(exist_ok=True)
pathlib.Path('utils/__tests__/format.test.ts').write_text("""import { formatCount } from '../format';

test('numbers of things are exact up to 99 and 99+ above', () => {
  expect([0, 1, 2, 99, 100, 1000].map((n) => formatCount(n, 'comment'))).toEqual(
    [
      '0 comments',
      '1 comment',
      '2 comments',
      '99 comments',
      '99+ comments',
      '99+ comments',
    ],
  );
});
""")

pathlib.Path('testing/mocks/handlers/__tests__/discussions-close.test.ts').write_text("""import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const request = async (method: string, path: string, body?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
};

const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const closedAnswer = { status: 409, body: { message: 'Discussion is closed' } };

const setup = async (extra: 
... [19619 more characters]
````
<details><summary>result, 4136 chars</summary>

````
["      screen.getByRole('button', { name: /create discussion/i }),", '      name: /create discussion/i,', '      name: /submit/i,', '        name: `${newDiscussion.title} ${formatDate(newDiscussion.createdAt)} View Pin Delete Discussion`,', '        name: newDiscussion.title,', '        name: /delete discussion/i,', '      name: /delete discussion/i,', '        name: /delete discussion/i,', '        name: newDiscussion.title,']
        [36m</h1>[39m
      [36m</div>[39m
      [36m<div[39m
        [33mclass[39m=[32m"mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8"[39m
      [36m>[39m
        [36m<div[39m
          [33mclass[39m=[32m"flex flex-wrap items-end justify-between gap-4"[39m
        [36m>[39m
          [36m<div[39m
            [33mclass[39m=[32m"flex flex-wrap items-end gap-4"[39m
          [36m>[39m
            [36m<div[39m
              [33mclass[39m=[32m"flex flex-col gap-1"[39m
            [36m>[39m
              [36m<label[39m
                [33mclass[39m=[32m"text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70"[39m
                [33mfor[39m=[32m"discussions-search"[39m
              [36m>[39m
                [0mSearch discussions[0m
              [36m</label>[39m
              [36m<input[39m
                [33mclass[39m=[32m"h-9 rounded-md border border-input bg-white px-3 py-1 text-sm shadow-sm focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring"[39m
                [33mid[39m=[32m"discussions-search"[39m
                [33mtype[39m=[32m"search"[39m
                [33mvalue[39m=[32m""[39m
              [36m/>[39m
            [36m</div>[39m
            [36m<div[39m
              [33mclass[39m=[32m"flex flex-col gap-1"[39m
            [36m>[39m
              [36m<label[39m
                [33mclass[39m=[32m"text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70"[39m
                [33mfor[39m=[32m"discussions-sort"[39m
              [36m>[39m
                [0mSort by[0m
              [36m</label>[39m
              [36m<select[39m
                [33mclass[39m=[32m"h-9 rounded-md border border-input bg-white px-3 py-1 text-sm shadow-sm focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring"[39m
                [33mid[39m=[32m"discussions-sort"[39m
              [36m>[39m
      ...
 ❯ waitForWrapper node_modules/@testing-
... [1636 more characters]
````
</details>

**19. Bash** 
````
python3 -I - <<'EOF'
import pathlib
def sub(f,a,b):
    p=pathlib.Path(f);s=p.read_text();assert a in s,(f,a);p.write_text(s.replace(a,b,1))
sub('src/app/routes/app/discussions/__tests__/discussions.test.tsx',"} View Pin Delete Discussion`","} 0 comments View Pin Delete Discussion`")
sub('src/testing/mocks/people.ts',"  const { authorId: _, ...rest } = record;\n  return rest;","  const rest: Partial<T> = { ...record };\n  delete rest.authorId;\n  return rest;")
EOF
npx eslint --fix src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx; yarn vitest run 2>&1 | grep -E "✓|✗|×|❯ src|FAIL|Error:|Test Files|Tests " | grep -v "✓" | head -40; yarn check-types | tail -5; yarn lint | tail -5
````
<details><summary>result, 1971 chars</summary>

````
 ❯ src/testing/mocks/handlers/__tests__/discussions-close.test.ts  (7 tests | 2 failed) 6100ms
   × nothing in a closed discussion changes, whoever tries 1026ms
   × another team's admin cannot delete a comment of a closed discussion 208ms
 ❯ src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx  (6 tests | 2 failed) 5992ms
   × Create Comment refused as closed keeps the input and is offered no more 1262ms
   × Update Discussion refused as closed keeps the input and is offered no more 1215ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 4 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/testing/mocks/handlers/__tests__/discussions-close.test.ts > nothing in a closed discussion changes, whoever tries
AssertionError: expected [ 'mine', 'mine', 'mine', 'mine' ] to deeply equal [ 'mine' ]
 ❯ src/testing/mocks/handlers/__tests__/discussions-close.test.ts:107:50
 FAIL  src/testing/mocks/handlers/__tests__/discussions-close.test.ts > another team's admin cannot delete a comment of a closed discussion
AssertionError: expected 5 to be 1 // Object.is equality
 ❯ src/testing/mocks/handlers/__tests__/discussions-close.test.ts:118:30
 FAIL  src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx > Create Comment refused as closed keeps the input and is offered no more
TestingLibraryElementError: Found multiple elements with the role "button" and name "Close"
 ❯ src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx:133:22
 FAIL  src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx > Update Discussion refused as closed keeps the input and is offered no more
TestingLibraryElementError: Found multiple elements with the role "button" and name "Close"
 ❯ src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx:133:22
 Test Files  2 failed | 32 passed (34)
      Tests  4 failed | 121 passed (125)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.51s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 13.17s.
````
</details>

**20. Bash** 
````
python3 -I - <<'EOF'
import pathlib
p=pathlib.Path('src/testing/mocks/handlers/__tests__/discussions-close.test.ts');s=p.read_text()
s=s.replace("""const closedAnswer""","""// the mock database keeps what earlier tests of this file have created
const commentsOf = (discussionId: string) =>
  db.comment
    .findMany({ where: { discussionId: { equals: discussionId } } })
    .map((comment) => comment.body);

const closedAnswer""")
s=s.replace("expect(db.comment.getAll().map((c) => c.body)).toEqual(['mine']);","expect(commentsOf(id)).toEqual(['mine']);")
s=s.replace("const { commentId } = await setup({ closed: true });\n  await loginAsUser","const { id, commentId } = await setup({ closed: true });\n  await loginAsUser")
s=s.replace("expect(db.comment.count()).toBe(1);","expect(commentsOf(id)).toEqual(['mine']);")
p.write_text(s)
p=pathlib.Path('src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx');s=p.read_text()
a=s.index("    await userEvent.click(\n      within(drawer).getByRole('button', { name: 'Close' }),")
b=s.index("    await userEvent.click(\n      await screen.findByRole('button', { name: 'Discard' })",a)
s=s[:a]+"    await userEvent.keyboard('{Escape}');\n"+s[b:]
p.write_text(s)
EOF
npx prettier --write src/testing src/app >/dev/null; git status --short; yarn vitest run 2>&1 | grep -E "×|FAIL|Error:|Test Files|Tests " | head -20; yarn check-types | tail -3; yarn lint | tail -5
````
<details><summary>result, 2786 chars</summary>

````
 M src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/features/comments/api/create-comment.ts
 M src/features/comments/api/delete-comment.ts
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/comments/components/create-comment.tsx
 M src/features/discussions/api/get-discussions.ts
 M src/features/discussions/api/update-discussion.ts
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/publish-discussion.tsx
 M src/features/discussions/components/update-discussion.tsx
 M src/features/users/api/delete-user.ts
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/users.ts
 M src/types/api.ts
 M src/utils/format.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/behaviors/DISC-FRESH.json
 M ../../specgraph/nodes/behaviors/DISC-PIN-UI.json
 M ../../specgraph/nodes/behaviors/DRAFT-UI.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/features/DISC.json
?? src/app/routes/app/__tests__/former-member.test.tsx
?? src/app/routes/app/discussions/__tests__/confirm.test.tsx
?? src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-count.test.tsx
?? src/features/discussions/api/close-discussion.ts
?? src/features/discussions/api/reopen-discussion.ts
?? src/features/discussions/components/close-discussion.tsx
?? src/testing/mocks/closed.ts
?? src/testing/mocks/handlers/__tests__/discussions-close.test.ts
?? src/testing/mocks/handlers/__tests__/former-member.test.ts
?? src/testing/mocks/people.ts
?? src/utils/__tests__/
?? ../../specgraph/nodes/api_contracts/API-CLOSE.json
?? ../../specgraph/nodes/behaviors/CLOSE-API.json
?? ../../specgraph/nodes/behaviors/CLOSE-UI.json
?? ../../specgraph/nodes/behaviors/DISC-COUNT.json
?? ../../specgraph/nodes/behaviors/PEOPLE-FORMER.json
?? ../../specgraph/nodes/domains/DOM-CLOSED.json
?? ../../specgraph/nodes/features/CLOSE.json
?? ../../specgraph/nodes/features/PEOPLE.json
?? ../../specgraph/nodes/policies/POL-CONFIRM.json
?? ../../specgraph/nodes
... [286 more characters]
````
</details>

Unit and integration tests, type check and lint are green. Next: the e2e specs, then mutation checks against the stated properties.


**21. Bash** 
````
cat e2e/tests/smoke.spec.ts e2e/tests/profile.spec.ts e2e/tests/auth.setup.ts playwright.config.ts mock-server.ts; cat .env* 2>/dev/null; ls; which playwright; npx playwright --version
````
<details><summary>result, 8561 chars</summary>

````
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
  await page.getByLabel('Title').fill(discussion.title);
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(discussion.body);
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Discussion Created')
    .getByRole('button', { name: 'Close' })
    .click();

  // visit discussion page:
  await page.getByRole('link', { name: 'View' }).click();

  await expect(
    page.getByRole('heading', { name: discussion.title }),
  ).toBeVisible();
  await expect(page.getByText(discussion.body)).toBeVisible();

  // update discussion:
  await page.getByRole('button', { name: 'Update Discussion' }).click();
  await page.getByLabel('Title').click();
  await page.getByLabel('Title').fill(`${discussion.title} - updated`);
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(`${discussion.body} - updated`);
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Discussion Updated')
    .getByRole('button', { name: 'Close' })
    .click();

  await expect(
    page.getByRole('heading', { name: `${discussion.title} - updated` }),
  ).toBeVisible();
  await expect(page.getByText(`${discussion.body} - updated`)).toBeVisible();

  // create comment:
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(comment.body);
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByText(comment.body)).toBeVisible();
  await page
    .getByLabel('Comment Created')
    .getByRole('button', { name: 'Close' })
    .click();

  // delete comment:
  await page.getByRole('button', { name: 'Delete Comment' }).click();
  await expect(
    page.getByText('Are you sure you want to delete this comment?'),
  ).toBeVisible();
  await page
... [6061 more characters]
````
</details>

**22. Bash** 
````
ls -a | grep env; cat > e2e-tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
  webServer: { command: 'yarn dev --port 3000', port: 3000, timeout: 60000 },
};
EOF
ls -l /opt/pw-browsers/; timeout 400 npx playwright test -c e2e-tmp.config.ts 2>&1 | tail -30; git status --short | grep -v "^ M" | grep -i -E "e2e|report|result|mocked"
````
<details><summary>result, 1166 chars</summary>

````
.env
.env.example
.env.example-e2e
vite-env.d.ts
total 24
lrwxrwxrwx 1 root root   52 Jan  2  1980 chromium -> /opt/pw-browsers/chromium-1243/chrome-linux64/chrome
drwxr-xr-x 4 root root 4096 Jan  2  1980 chromium-1243
lrwxrwxrwx 1 root root   97 Jan  2  1980 chromium_headless_shell -> /opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
drwxr-xr-x 3 root root 4096 Jan  2  1980 chromium_headless_shell-1243
drwxr-xr-x 2 root root 4096 Jan  2  1980 ffmpeg-1011
drwxr-xr-x 4 root root 4096 Jan  2  1980 headless_shell_as_downloaded
-rwxr-xr-x 1 root root  376 Jan  2  1980 network-process-on-tmp.sh

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (27.1s)
?? e2e-tmp.config.ts
````
</details>

Existing e2e specs pass (3/3). Now a throwaway browser run through the new flows, including a reload so the mock database has to persist `closed`.


**23. Bash** 
````
cat > e2e/tests/tmp-flow.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('tmp flow', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Agreed');
  await page.getByLabel('Body').fill('text');
  await page.getByRole('button', { name: 'Save as draft' }).click();
  await page.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await page.getByRole('dialog').getByRole('button', { name: 'Publish' }).click();
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').fill('a remark');
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByText('a remark')).toBeVisible();
  await page.getByRole('button', { name: 'Close discussion' }).click();
  await expect(page.getByRole('button', { name: 'Reopen discussion' })).toBeVisible();
  await page.reload();
  await expect(page.getByRole('button', { name: 'Reopen discussion' })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Create Comment' })).toHaveCount(0);
  await page.screenshot({ path: '/tmp/closed-page.png' });
  await page.getByRole('link', { name: 'Discussions' }).click();
  await expect(page.getByRole('row').nth(1)).toContainText('Closed');
  await expect(page.getByRole('row').nth(1)).toContainText('1 comment');
  await page.screenshot({ path: '/tmp/closed-list.png' });
});
EOF
timeout 300 npx playwright test -c e2e-tmp.config.ts tmp-flow 2>&1 | grep -v WebServer | tail -15
````
<details><summary>result, 195 chars</summary>

````
Running 2 tests using 1 worker

[1A[2K[1/2] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate

[1A[2K[2/2] [chromium] › e2e/tests/tmp-flow.spec.ts:3:1 › tmp flow
[1A[2K  2 passed (26.1s)
````
</details>

**24. Read** 
````
{
 "file_path": "/tmp/closed-page.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**25. Read** 
````
{
 "file_path": "/tmp/closed-list.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

Screens look right. Now I'll check that the tests actually catch breakage: first against the base source, then one mutation per stated property.


**26. Bash** 
````
rm -rf e2e-tmp.config.ts e2e/tests/tmp-flow.spec.ts
cat > /tmp/mut.py <<'EOF'
import pathlib,subprocess,re
def run(filters):
    r=subprocess.run(['yarn','vitest','run',*filters],capture_output=True,text=True)
    m=re.findall(r'Tests +(.*)',re.sub(r'\x1b\[[0-9;]*m','',r.stdout+r.stderr))
    return r.returncode, m[-1] if m else '?'
H='src/testing/mocks/handlers/'
C='src/features/'
muts=[
 ('close: no admin check',H+'discussions.ts',"""    if (user?.role !== 'ADMIN') {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    const discussion = findVisibleDiscussion(user, discussionId);
    if (!discussion) {
      return notFound();
    }
    if (closed &&""","""    const discussion = findVisibleDiscussion(user, discussionId);
    if (!discussion) {
      return notFound();
    }
    if (closed &&""",['discussions-close']),
 ('close: drafts allowed',H+'discussions.ts','if (closed && discussion.draft)','if (false)',['discussions-close']),
 ('patch allowed when closed',H+'discussions.ts','if (discussion.closed) {\n          return closedRefusal','if (false) {\n          return closedRefusal',['discussions-close']),
 ('comment post allowed',H+'comments.ts','if (discussion.closed) {\n        return','if (false) {\n        return',['discussions-close']),
 ('comment delete allowed',H+'comments.ts','if (discussion?.closed)','if (false)',['discussions-close']),
 ('other team delete',H+'comments.ts','return findVisibleDiscussion(user, discussion.id)\n','return true\n',['discussions-close']),
 ('former: any team',"src/testing/mocks/people.ts","      teamId: { equals: teamId },\n","",['former-member']),
 ('former: keeps authorId',"src/testing/mocks/people.ts","delete rest.authorId;","",['former-member']),
 ('former: delete user answer',H+'users.ts','result && FORMER_MEMBER','result',['former-member']),
 ('former: no cache drop',C+'users/api/delete-user.ts',"queryClient.removeQueries({","void ({",['former-member']),
 ('count 99 limit','src/utils/format.ts','count > 99','count > 100',['format.test']),
 ('count plural','src/utils/format.ts',"count === 1 ?","count <= 1 ?",['format.test']),
 ('count all comments',H+'discussions.ts','where: { discussionId: { equals: discussion.id } },','',['discussions-count']),
 ('no list invalidation on create',C+'comments/api/create-comment.ts',"queryClient.invalidateQueries({ queryKey: ['discussions'] });\n      onSuccess","onSuccess",['discussions-count']),
 ('no list invalidation on delete',C+'comments/api/delete-comment.ts',"queryClient.invalidateQueries({ queryKey: ['discussions'] });\n      onSuccess","onSuccess",['discussions-count']),
 ('no Closed in row',C+'discussions/components/discussions-list.tsx','{closed && (','{false && (',['discussions-count']),
 ('update offered when closed',C+'discussions/components/update-discussion.tsx','isOffered={!discussion?.closed}','',['discussion-closed']),
 ('create comment offered',C+'comments/components/create-comment.tsx','isOffered={!isClosed}','',['d
... [1753 more characters]
````
<details><summary>result, 2532 chars</summary>

````
caught  close: no admin check | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  close: drafts allowed | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  patch allowed when closed | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  comment post allowed | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  comment delete allowed | 2 ⎯⎯⎯⎯⎯⎯⎯
caught  other team delete | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  former: any team | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  former: keeps authorId | 2 ⎯⎯⎯⎯⎯⎯⎯
caught  former: delete user answer | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  former: no cache drop | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  count 99 limit | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  count plural | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  count all comments | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  no list invalidation on create | 1 ⎯⎯⎯⎯⎯⎯⎯
SURVIVED  no list invalidation on delete | 2 passed (2)
caught  no Closed in row | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  update offered when closed | 2 ⎯⎯⎯⎯⎯⎯⎯
caught  create comment offered | 3 ⎯⎯⎯⎯⎯⎯⎯
caught  delete comment offered | 2 ⎯⎯⎯⎯⎯⎯⎯
caught  close for members | 2 ⎯⎯⎯⎯⎯⎯⎯
caught  close on drafts | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  no refetch on refused comment | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  no refetch on refused update | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  publish without asking | 1 ⎯⎯⎯⎯⎯⎯⎯
--- base source
   × close and reopen persist, repeat without change, and every answer has closed 233ms
   × close and reopen refuse the signed out, members, unknown ids and drafts 18ms
   × nothing in a closed discussion changes, whoever tries 218ms
   × another team's admin cannot delete a comment of a closed discussion 207ms
   × a reopened discussion can be changed again 6ms
   × create and edit cannot set closed 209ms
   × Publish on the page of a draft publishes it and opens the comments 1474ms
   × removing a user answers with the former member alone 243ms
   × a removed author is named Former member, a member by name 834ms
   × no answer to a change carries a removed author's id 839ms
   × somebody of another team counts as not in the team 207ms
   × Close and Reopen switch what the page offers 5815ms
   × a member of a closed discussion reads it and can change nothing 682ms
   × Create Comment refused as closed keeps the input and is offered no more 5824ms
   × Update Discussion refused as closed keeps the input and is offered no more 5742ms
   × each row holds its own number of comments, and Closed if closed 526ms
   × creating and deleting a comment outdates the loaded lists 5291ms
   × should create, render and delete discussions 6206ms
   × removing a user drops what was loaded and may name them 4622ms
   × numbers of things are exact up to 99 and 99+ above 2ms
⎯⎯⎯⎯⎯⎯ Failed Tests 20 ⎯⎯⎯⎯⎯⎯⎯
 Test Files  8 failed | 26 passed (34)
      Tests 
... [32 more characters]
````
</details>

**27. Bash** 
````
python3 -I - <<'EOF'
import pathlib
p=pathlib.Path('src/app/routes/app/discussions/__tests__/discussions-count.test.tsx');s=p.read_text()
a=s.index("            onClick={() =>\n              remove.mutate");b=s.index(">\n            remove",a)
s=s[:a]+"""            onClick={() => remove.mutate({ commentId: own()!.id })}
          """+s[b:]
s=s.replace("""    let client!: QueryClient;""","""    const own = () =>
      db.comment.findFirst({ where: { discussionId: { equals: id } } });
    let client!: QueryClient;""")
s=s.replace("""      await waitFor(() => expect(isOutdated()).toBe(true), wait);
    }""","""      await waitFor(() => expect(isOutdated()).toBe(true), wait);
      // it was the success that did it, not a refusal
      expect(Boolean(own())).toBe(name === 'add');
    }""")
p.write_text(s)
EOF
npx prettier --write src/app >/dev/null
python3 -I - <<'EOF'
s=open('/tmp/mut.py').read()
s=s.replace("for name,f,old,new,t in muts:","muts=[m for m in muts if m[0].startswith('no list')]\nfor name,f,old,new,t in muts:")
open('/tmp/mut2.py','w').write(s)
EOF
python3 -I /tmp/mut2.py
git status --short | grep -v specgraph | wc -l; yarn vitest run 2>&1 | grep -E "×|Test Files|Tests "; yarn check-types | tail -3; yarn lint | tail -5
cd ../.. && ursus edit CLOSE-UI --drop-verification "discussion-closed" --verification "cd apps/react-vite && yarn vitest run discussion-closed.test.tsx discussions-count.test" --assert "Close and Reopen switch the page, without success message" --assert "a closed page offers no Update Discussion, Create Comment or Delete Comment, to admin and member, and shows Closed" --assert "members and drafts get no close button" --assert "the row of a closed discussion holds Closed, others do not" --assert "a refused comment or edit keeps the form and its text and removes the offer" && ursus check --strict && ursus fmt --check && echo fmt ok && ursus context DOM-CLOSED API-CLOSE CLOSE-API CLOSE-UI DISC-COUNT PEOPLE-FORMER DRAFT-UI --checks | head -60
````
<details><summary>result, 3400 chars</summary>

````
caught  no list invalidation on create | 1 ⎯⎯⎯⎯⎯⎯⎯
caught  no list invalidation on delete | 1 ⎯⎯⎯⎯⎯⎯⎯
34
 Test Files  34 passed (34)
      Tests  125 passed (125)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.53s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 12.32s.
edited
ok: 0 error(s), 0 warning(s)
fmt ok
cd apps/react-vite && yarn vitest run discussions-close.test.ts
  for DOM-CLOSED, API-CLOSE, CLOSE-API
  - nothing in a closed discussion can be changed, pinning and deleting excepted
  - status codes and messages as stated
  - close and reopen persist, are idempotent, and every discussion answer has closed
  - 401, 403, 404 and the draft refusal
  - 409 'Discussion is closed' for edit, new comment and comment deletion, for admins and members, with data unchanged
  - pinning and deleting a closed discussion work; reopening allows changes again
  - another team cannot delete a closed discussion's comment; create and edit cannot set closed
cd apps/react-vite && yarn vitest run discussion-closed.test.tsx discussions-count.test
  for CLOSE-UI
  - Close and Reopen switch the page, without success message
  - a closed page offers no Update Discussion, Create Comment or Delete Comment, to admin and member, and shows Closed
  - members and drafts get no close button
  - the row of a closed discussion holds Closed, others do not
  - a refused comment or edit keeps the form and its text and removes the offer
cd apps/react-vite && yarn vitest run discussions-count.test
  for DISC-COUNT
  - the list answer counts each discussion's own comments, not others'
  - rows read '0 comments', '1 comment', '99+ comments'
  - creating and deleting a comment invalidates the loaded lists
cd apps/react-vite && yarn vitest run former-member
  for PEOPLE-FORMER, POL-FORMER
  - list, discussion and comments answers give exactly firstName Former and lastName member for a removed author, and the real author for a member
  - no answer about a removed author's discussion or comment carries authorId
  - a person of another team counts as not in the team
  - the answer to removing a user holds only Former and member
  - after removing a user in the app, previously loaded discussions and comments are dropped
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
  for DRAFT-UI, POL-NO-SUCCESS-MSG
  - no success notification for Save as draft or Publish
  - Save as draft creates a draft ma
... [900 more characters]
````
</details>

**28. Bash** 
````
python3 -I - <<'EOF'
import pathlib
def sub(f,a,b):
    p=pathlib.Path(f);s=p.read_text();assert a in s,(f,a);p.write_text(s.replace(a,b,1))
f='apps/react-vite/src/testing/mocks/handlers/discussions.ts'
sub(f,"""        requireAdmin(user);
        const discussion = findVisibleDiscussion(user, discussionId);
        if (!discussion) {
          return notFound();
        }
        if (discussion.closed) {
          return closedRefusal();
        }
""","""        const discussion = findVisibleDiscussion(user, discussionId);
        // before the role: a closed discussion refuses everybody alike
        if (discussion?.closed) {
          return closedRefusal();
        }
        requireAdmin(user);
        if (!discussion) {
          return notFound();
        }
""") if False else None
s=pathlib.Path(f).read_text()
a=s.index("http.patch("); head,tail=s[:a],s[a:]
old_start=tail.index("        requireAdmin(user);"); old_end=tail.index("        const result = db.discussion.update({")
tail=tail[:old_start]+"""        const discussion = findVisibleDiscussion(user, discussionId);
        // before the role: a closed discussion refuses everybody alike
        if (discussion?.closed) {
          return closedRefusal();
        }
        requireAdmin(user);
        if (!discussion) {
          return notFound();
        }
"""+tail[old_end:]
pathlib.Path(f).write_text(head+tail)
f='apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-close.test.ts'
sub(f,"""  expect(
    await request('PATCH', `/discussions/${id}`, { title: 'changed' }),
  ).toEqual(closedAnswer);
  for (const user of [admin, member]) {
    await loginAsUser(user);
""","""  for (const user of [admin, member]) {
    await loginAsUser(user);
    expect(
      await request('PATCH', `/discussions/${id}`, { title: 'changed' }),
    ).toEqual(closedAnswer);
""")
EOF
ursus edit API-CLOSE --replace "PATCH of the discussion (by an admin)," "PATCH of the discussion (by anyone who can see it)," >/dev/null
ursus edit CLOSE-UI --constraint "Every comment shows its date and author to every reader, also to one who may not delete it." >/dev/null
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **ursus new, type-specific flags** (minor). Tried `ursus new policy ... --rule` and `ursus new domain ... --definition`; both rejected as unknown arguments. The `ursus-author` skill shows only the behavior example; the flag (`--statement`, plus `--verification` for every type) is listed at the end of `ursus new --help`, which I had not read. Read it and reran.
- **ursus edit --replace on a constraint** (minor). Passed the line as `ursus show` prints it, with the leading `- `; got "no text contains" without a hint that the bullet is not part of the text. Used `--drop-constraint` + `--constraint`.
- **Mock database in tests** (minor). It keeps records across tests of one file, so counts over all comments were wrong, and one of my tests passed for the wrong reason (it deleted an earlier test's comment
... [2231 more characters]
````
<details><summary>result, 1279 chars</summary>

````
 Test Files  34 passed (34)
      Tests  125 passed (125)
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.61s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 12.69s.
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, DISC-PIN-UI, DISC-FRESH, DRAFT-UI, CLOSE, PEOPLE, PEOPLE-FORMER, CLOSE-API, CLOSE-UI, DISC-COUNT, POL-CONFIRM, POL-COUNTS, POL-FORMER, DOM-CLOSED, API-CLOSE
Changed, but not in what they say: DISC, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
POL-CONFIRM	What cannot be taken back asks first	binds 18 nodes
POL-COUNTS	How numbers of things are shown	binds 18 nodes
POL-FORMER	People who left are 'Former member'	binds 18 nodes

99cbe51 feat: closed discussions, confirmations, comment counts, former members
5d4608a Add discussion drafts and ask before discarding form input
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

All four changes are built in `apps/react-vite`, including the mocked API, and committed as `99cbe51` together with the spec graph.

**What you get**
- **Closing:** admins close and reopen a discussion on its page, and the list row says "Closed". While it's closed, the app offers no edits, new comments or comment deletion, and the API answers 409 `Discussion is closed`. Deleting and pinning still work.
- **Asking first:** Publish now opens a dialog with "Cancel" and "Publish". Deleting a discussion, comment or user already asked.
- **Comment counts:** each row shows "1 comment", "12 comments" or "99+ comments". The "99+" rule is now in the spec for every future count.
- **People who left:** they appear as "Former member" everywhere, with no other details, not even their ID.

**Decisions for you**
- **Submit in Create Discussion doesn't ask, though it publishes.** A published discussion can't go back to draft, but it can be deleted. If you meant any publishing, this is the one to change.
- **Other actions that don't ask:** Close, Reopen and saving edits. An edit overwrites the old text, but you can edit it again.
- **Drafts can't be closed.**
- **The page of a closed discussion also says "Closed"**, so members see why they can't comment.
- **If someone closes a discussion while you're typing,** your form stays open with its text, and the app stops offering that action.
- **Comment dates and authors are now shown to everyone.** Before, you only saw them on comments you were allowed to delete, so closing would have hidden them.
- **Removing a user now returns only "Former member"** instead of the deleted record, which included the password hash.

**Checks**

| Check | Result |
|---|---|
| `yarn vitest run` | 125 of 125 passed |
| `yarn check-types`, `yarn lint` | clean |
| `ursus check --strict`, `fmt --check`, `sync --code` | ok |
| Existing Playwright specs, plus a temporary run through publish, comment and close | passed, before a last small change to the edit handler |
| New tests against the old code | 20 failed, as they should |
| Deliberately breaking each rule in the code | every break was caught, after I fixed one weak test |

The Playwright runs used a temporary config pointing at the preinstalled Chromium, which I didn't commit. The work log is in `/work/handoff/worklog.md`.

**Problems I noticed in the mocked API and didn't fix**
- An admin from another team can delete comments on open discussions. I only blocked this for closed ones.
- The profile update accepts any field, so a user can make themselves an admin or move to another team.

Both are worth fixing before a real backend copies this behaviour.
