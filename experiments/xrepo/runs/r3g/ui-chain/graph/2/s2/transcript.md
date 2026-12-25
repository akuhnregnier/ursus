# 2 / s2


**1. Bash** 
````
cd /work/bulletproof-react; git status --short | head; git log --oneline | head -3; ls . specgraph apps/react-vite .claude/skills /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16214 chars</summary>

````
34042d8 Add private discussion drafts and ask before discarding typed text
3450985 Initial commit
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
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
 
... [13714 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; ls /opt/ursus/docs; cd apps/react-vite; cat package.json | head -30; git ls-files src e2e __mocks__ | grep -v '\.stories\.' 
````
<details><summary>result, 16968 chars</summary>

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
    API-DRAFT [api_contract]: Draft requests of the discussions API
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API keeps drafts
    DRAFT-SESSION [behavior]: Signing in or out forgets loaded data
    DRAFT-UI [behavior]: Save as draft and publish in the UI
  FORMS [feature]: Forms
    FORM-GUARD [behavior]: Closing a changed form asks first

# Rules that bind them

## POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delet
... [14468 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context DISC DRAFT FORMS
````
<details><summary>result, 3996 chars</summary>

````
# DISC [feature]: Find and pin discussions

Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.

Rules: the shared ones
In: APP
Contains: API-DISC-LIST, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-EMPTY, DISC-FRESH, DISC-LINK-LOGIN, DISC-LINKS, DISC-PIN-UI, DISC-SEARCH, DISC-SORT, DOM-DISC-LIST, DOM-DISC-PIN

# DRAFT [feature]: Drafts

Prepare a discussion before the team sees it.

Rules: the shared ones
In: APP
Contains: API-DRAFT, DOM-DRAFT, DRAFT-API, DRAFT-SESSION, DRAFT-UI

# FORMS [feature]: Forms

Entering data in the app.

Rules: the shared ones
In: APP
Contains: FORM-GUARD

# Binding: rules and contracts

## POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.

## POL-DRAFT-PRIVATE [policy, hard]: A draft is private to its author

Until it is published, nobody but its author may learn that a draft exists, admins included: not through its title, not through a number that includes it (totals, page counts, limits, badges), not in any other way, including data left in the browser for the next person who signs in. Every re
... [1496 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,users,auth,teams}.ts testing/mocks/{db,discussion-access,utils}.ts types/api.ts
````
<details><summary>result, 27891 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  findVisibleDiscussion,
  isDraftOutOfReach,
  isHiddenDraft,
} from '../discussion-access';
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
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {
 
... [25391 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/{api,components}/* features/discussions/components/{discussion-view,discussions-list,delete-discussion,update-discussion,publish-discussion,pin-discussion}.tsx features/discussions/api/{pin,publish,get}-discussion.ts
````
<details><summary>result, 25638 chars</summary>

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
... [23138 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/{discussions/discussion,users,dashboard,profile}.tsx components/layouts/dashboard-layout.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx features/users/components/*.tsx lib/{authorization.tsx,auth.tsx} components/ui/table/{table,pagination}.tsx utils/format.ts testing/{test-utils.tsx,data-generators.ts}
````
<details><summary>result, 2206 chars</summary>

````
<persisted-output>
Output too large (38.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/a0e234b1-4876-4554-a6fc-550aa9c751b3/tool-results/bzjk6v3wk.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/{discussions/discussion,users,dashboard,profile}.tsx components/layouts/dashboard-layout.tsx 
````
<details><summary>result, 12759 chars</summary>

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
import { QueryClient } from '@tanstack/react-query';

import { ContentLayout } from '@/components/layouts';
import { getUsersQueryOptions } from '@/features/users/api/get-users';
import { UsersList } fr
... [10259 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx features/users/{api/delete-user.ts,components/*.tsx} lib/{authorization.tsx,auth.tsx} components/ui/table/{table,pagination}.tsx
````
<details><summary>result, 22617 chars</summary>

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
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';

import { getUsersQueryOptions } from './get-users';

export type DeleteUserDTO = {
  userId: string;
};

export const deleteUser = ({ userId }: DeleteUserDTO) => {
  return api.delete(`/users/${userId}`);

... [20117 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat utils/format.ts testing/{test-utils.tsx,data-generators.ts} components/ui/form/{form-drawer,switch,form}.tsx features/discussions/components/create-discussion.tsx; cat app/routes/app/discussions/__tests__/{discussions-page.tsx,discussions-draft.test.tsx}; head -60 testing/mocks/handlers/__tests__/discussions-draft.test.ts
````
<details><summary>result, 24782 chars</summary>

````
import { default as dayjs } from 'dayjs';

export const formatDate = (date: number) =>
  dayjs(date).format('MMMM D, YYYY h:mm A');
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
       
... [22282 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react; ursus context DRAFT-UI API-DRAFT FORM-GUARD --checks | head -60; ursus show DISC-FRESH; ursus new --help | head -30
````
<details><summary>result, 4500 chars</summary>

````
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  # DRAFT-UI, POL-NO-SUCCESS-MSG
  - Save as draft creates a draft, Submit a published one
  - Enter saves a draft
  - row shows Draft and has no Pin
  - page has Publish and no comments, then comments and no Publish
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  # API-DRAFT, POL-DRAFT-PRIVATE, DOM-DRAFT
  - status codes and messages as stated
  - draft is in list, detail, create, edit, publish and delete answers
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx  # FORM-GUARD, POL-FORM-DISCARD
  - Close, X, Escape and outside click ask when changed, not when unchanged or restored
  - Keep editing keeps the text, Discard empties it
  - back navigation asks and reload warns
  - accepted closes, refused keeps, locked while sending, earlier answer does not close a new form
  - Keep editing returns the focus to the field
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/forms-discard.test.tsx  # FORM-GUARD, POL-FORM-DISCARD
  - create and update discussion, create comment and update profile ask

# Checks of the rules and contracts that bind them

cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint  # POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/lib/__tests__/auth-cache.test.tsx  # POL-DRAFT-PRIVATE
# DISC-FRESH [behavior]: The list is current after create, edit and delete

When a discussion has been created, edited or deleted, the list next shown (any search, sort or page) reflects it.
Constraints:
- `useUpdateDiscussion` today refetches only the detail query, so the cached list keeps the old title for up to 60 s, and with title search and sort also the wrong matches and order. It must invalidate all discussion lists too.
- When a response has total > 0 but the requested page is past totalPages (for example after deleting the only row of the last page), the page replaces its address with the last page (keeping q and sort; no `page` if that is 1) instead of showing an empty table. Decided for the owner; it also applies to a hand-typed or outdated link.
- A created or edited discussion that does not match the active search is not shown; the search is not cleared.
--- links out:
depends_on	DISC-LINKS	A shared address opens the same view and paging keeps it
--- linked from:
constrains	A
... [2000 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/lib/react-query.ts src/lib/api-client.ts src/components/ui/form/{leave-guard,discard-dialog,form-guard}.ts* src/components/ui/dialog/dialog.tsx src/app/routes/app/discussions/discussions.tsx e2e/tests/smoke.spec.ts playwright.config.ts
````
<details><summary>result, 15357 chars</summary>

````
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
import * as React from 'react';
import { useBlocker } from 'react-router';

import { DiscardDialog } from './discard-dialog';

// mounted while there are changes that leaving the page would lose;
// needs a data router
export const LeaveGuard = ({ onDiscard }: { onDiscard: () => void }) => {
  const blocker = useBlocker(
    ({ currentLocation, nextLocation }) =>
      currentLocation.pathname !== nextLocation.pathname,
  );

  React.useEffect(() => {
    // reloading or closing the tab: only the browser's own warning is possible
    const warn = (event: BeforeUnloadEvent) => {
      event.preventDefault();
      event.returnValue = '';
    };
    window.addEventListener('beforeunload', war
... [12857 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -rn "Submit\|Publish" src --include=*.test.tsx | grep -v "describe\|^.*test(" ; grep -rn "author\b\|author\.\|firstName" src --include=*.tsx --include=*.ts | grep -v __tests__ | grep -v stories
````
<details><summary>result, 4323 chars</summary>

````
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx:115:  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:66:  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:96:  const publish = await screen.findByRole('button', { name: 'Publish' });
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:108:    screen.queryByRole('button', { name: 'Publish' }),
src/components/ui/form/__tests__/form-drawer.test.tsx:42:        onSubmit={() => {
src/components/ui/form/__tests__/form.test.tsx:1:import { SubmitHandler } from 'react-hook-form';
src/components/ui/form/__tests__/form.test.tsx:19:  const handleSubmit = vi.fn() as SubmitHandler<z.infer<typeof schema>>;
src/components/ui/form/__tests__/form.test.tsx:22:    <Form onSubmit={handleSubmit} schema={schema} id="my-form">
src/components/ui/form/__tests__/form.test.tsx:32:            Submit
src/components/ui/form/__tests__/form.test.tsx:44:    expect(handleSubmit).toHaveBeenCalledWith(testData, expect.anything()),
src/components/ui/form/__tests__/form.test.tsx:49:  const handleSubmit = vi.fn() as SubmitHandler<z.infer<typeof schema>>;
src/components/ui/form/__tests__/form.test.tsx:52:    <Form onSubmit={handleSubmit} schema={schema} id="my-form">
src/components/ui/form/__tests__/form.test.tsx:62:            Submit
src/components/ui/form/__tests__/form.test.tsx:73:  expect(handleSubmit).toHaveBeenCalledTimes(0);
src/components/ui/dialog/__tests__/dialog.test.tsx:44:          <Button type="submit">Submit</Button>
src/lib/auth.tsx:37:    firstName: z.string().min(1, 'Required'),
src/lib/authorization.tsx:20:    if (user.role === 'USER' && comment.author?.id === user.id) {
src/app/routes/app/dashboard.tsx:10:        Welcome <b>{`${user.data?.firstName} ${user.data?.lastName}`}</b>
src/app/routes/app/profile.tsx:39:            <Entry label="First Name" value={user.data.firstName} />
src/testing/mocks/discussion-access.ts:5:// a draft exists only for its author: whatever reads, counts or acts on
src/testing/mocks/db.ts:7:    firstName: String,
src/testing/mocks/handlers/comments.ts:48:          const author = db.user.findFirst({
src/testing/mocks/handlers/comments.ts:57:            author: author ? sanitizeUser(author) : {},
src/testing/mocks/handlers/users.ts:15:  firstName: string;
src/testing/mocks/han
... [1823 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react; ursus show DRAFT-UI; ursus show API-DRAFT; ursus show DOM-DRAFT; ursus show DRAFT-API; ursus show FORM-GUARD
````
<details><summary>result, 3763 chars</summary>

````
# DRAFT-UI [behavior]: Save as draft and publish in the UI

The 'Create Discussion' form has a button 'Save as draft' next to 'Submit'. In the list a draft has the word 'Draft' in its row and no Pin button. On its page an admin who wrote it has a 'Publish' button, and there is no comments section. Publishing shows the discussion as published, with comments, without reloading. Decided for the owner: pressing Enter in a field of the create form saves a draft, not a published discussion, because a draft can still be published and publishing cannot be taken back. Decided for the owner: Publish asks no confirmation.
--- links out:
depends_on	DRAFT-API	The mocked API keeps drafts
implements	DOM-DRAFT	Draft discussion
--- linked from:
contains	DRAFT	Drafts
# API-DRAFT [api_contract]: Draft requests of the discussions API

POST {API_URL}/discussions takes draft: true (anything else creates a published discussion). PUT {API_URL}/discussions/:discussionId/publish takes no body and answers 200 with the discussion; 401 when not signed in, 403 for a non-admin, 404 'Discussion not found' when the id is no discussion the caller can see. Every discussion in every answer carries draft: boolean (stored mock data without it loads as false). PUT .../pin and POST /comments on the caller's own draft answer 400. POST /comments for a discussion that does not exist or that the caller cannot see (also one of another team) answers 404 'Discussion not found' and stores nothing.
--- links out:
depends_on	DOM-DRAFT	Draft discussion
--- linked from:
contains	DRAFT	Drafts
implements	DRAFT-API	The mocked API keeps drafts
# DOM-DRAFT [domain]: Draft discussion

A discussion is a draft or published (draft: boolean, false unless asked for at creation). A draft is seen only by its author. Publishing makes it a discussion like any other, and it counts as created at the moment of publishing (createdAt is set then). There is no way back to a draft. The author can edit and delete a draft like any discussion, but it can neither be pinned nor commented on. Decided for the owner: publishing a published discussion succeeds and changes nothing. Decided for the owner: editing a draft does not publish it or move its date.
--- links out:
--- linked from:
contains	DRAFT	Drafts
depends_on	API-DRAFT	Draft requests of the discussions API
depends_on	DOM-DISC-LIST	Discussion list: matching, ordering and paging
depends_on	DOM-DISC-PIN	Pinned discussion
implements	DRAFT-API	The mocked API keeps drafts
implements
... [1263 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react; cat > /tmp/graph.sh <<'EOF'
set -e
T=src/testing/mocks/handlers/__tests__
R=src/app/routes/app/discussions/__tests__
V="cd apps/react-vite && yarn vitest run"
ursus new feature CLOSE --parent APP --title "Closed discussions" --text "A discussion can be closed as the record of what was agreed, and reopened."
ursus new feature TEAM --parent APP --title "People in the team" --text "How the app treats the people of a team, also those who left it."

ursus new policy POL-CLOSED-FROZEN --severity hard --title "Nothing in a closed discussion changes" --link constrains:APP \
 --text "A closed discussion is the record of what was agreed. As long as it is closed, nothing in it changes any more, for nobody, admins included: no new comments, none deleted, no edits, nothing. This binds whatever changes a discussion or what hangs on it, including what is added later. The API refuses such a request with 409 and the message 'Discussion is closed', leaving the data as it was, and the app does not offer it in the first place. The exceptions are deleting the whole discussion, pinning and unpinning it, and reopening it." \
 --verification "$V $T/discussions-close.test.ts $R/discussions-close.test.tsx" --assert "edit, new comment and comment deletion answer 409 and change nothing, for admins, authors and members" --assert "the closed page offers none of them"

ursus new domain DOM-CLOSED --parent CLOSE --title "Closed discussion" \
 --text "A discussion is open or closed (closed: boolean, false when created, the same for everyone in the team). Only an ADMIN of its team can close or reopen it. A closed discussion can still be deleted, pinned and unpinned. Decided for the owner: a draft cannot be closed, because nothing has been agreed on in a text nobody else has seen. Decided for the owner: closing and reopening ask no confirmation, since each undoes the other." \
 --verification "$V $T/discussions-close.test.ts" --assert "new discussions are open, a draft cannot be closed, members cannot close or reopen"

ursus new api_contract API-CLOSE --parent CLOSE --title "Close and reopen endpoints" --link depends_on:DOM-CLOSED \
 --text "PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; neither takes a body; success is 200 with the updated discussion, persisted. Every discussion in every answer carries closed: boolean (stored mock data without it loads as open; create and edit requests cannot set it). Refusals leave the data unchanged and answer { message }: 401 when not signed in; 403 for a signed-in non-admin; 404 'Discussion not found' when the id is no discussion of the caller's team that the caller can see; 400 'You cannot close a draft' for the caller's own draft. Closing a closed and reopening an open discussion succeed and change nothing. While a discussion is closed, PATCH of it, POST /comments for it and DELETE of one of its comments answer 409 'Discussion is closed'." \
 --verification "$V $T/discuss
... [5689 more characters]
````
<details><summary>result, 2799 chars</summary>

````
created nodes/features/CLOSE.json
created nodes/features/TEAM.json
created nodes/policies/POL-CLOSED-FROZEN.json
created nodes/domains/DOM-CLOSED.json
created nodes/api_contracts/API-CLOSE.json
created nodes/behaviors/CLOSE-API.json
created nodes/behaviors/CLOSE-UI.json
created nodes/policies/POL-CONFIRM.json
created nodes/policies/POL-COUNT-FORMAT.json
created nodes/behaviors/DISC-COUNT.json
created nodes/policies/POL-FORMER-MEMBER.json
created nodes/behaviors/TEAM-LEFT.json
edited
linked
unlinked
ok: 0 error(s), 0 warning(s)
# Nodes

DRAFT-UI [behavior]: Save as draft and publish in the UI (in DRAFT, depends_on DRAFT-API, implements DOM-DRAFT)
CLOSE [feature]: Closed discussions (in APP)
TEAM [feature]: People in the team (in APP)
POL-CLOSED-FROZEN [policy]: Nothing in a closed discussion changes (constrains APP)
DOM-CLOSED [domain]: Closed discussion (in CLOSE)
API-CLOSE [api_contract]: Close and reopen endpoints (in CLOSE, depends_on DOM-CLOSED)
CLOSE-API [behavior]: The mocked API closes and reopens discussions (in CLOSE, implements API-CLOSE, implements DOM-CLOSED)
CLOSE-UI [behavior]: Admins close and reopen on the discussion page (in CLOSE, depends_on CLOSE-API, implements DOM-CLOSED)
POL-CONFIRM [policy]: What cannot be taken back asks first (constrains APP)
POL-COUNT-FORMAT [policy]: How the app shows numbers of things (constrains APP)
DISC-COUNT [behavior]: The list shows how many comments each discussion has (in DISC, depends_on API-DISC-LIST)
POL-FORMER-MEMBER [policy]: People who left are Former member (constrains APP)
TEAM-LEFT [behavior]: What a removed person wrote stays, under Former member (in TEAM)

# Rules that bind them (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase conventions for the discussions work (binds all of them)
- POL-DRAFT-PRIVATE [policy]: A draft is private to its author (binds all of them)
- POL-FORM-DISCARD [policy]: Typed text is not lost without asking (binds all of them)
- POL-NO-SUCCESS-MSG [policy]: No new messages that something has worked (binds all of them)
- POL-CLOSED-FROZEN [policy]: Nothing in a closed discussion changes (binds all of them)
- POL-CONFIRM [policy]: What cannot be taken back asks first (binds all of them)
- POL-COUNT-FORMAT [policy]: How the app shows numbers of things (binds all of them)
- POL-FORMER-MEMBER [policy]: People who left are Former member (binds all of them)

# Rules that bind none of them. One that should needs a link (`ursus link RULE constrains ID`)

- DOM-D
... [299 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat > /tmp/edit.py <<'EOF'
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    s = s.replace(old, new) if count == 0 else s.replace(old, new, count)
    open(path, 'w').write(s)
def write(path, s):
    open(path, 'w').write(s)

M = 'src/testing/mocks/'
write(M+'authors.ts', """import { db } from './db';
import { sanitizeUser } from './utils';

type Authored = { authorId: string; teamId: string };

const findMember = (userId: string, teamId: string) =>
  db.user.findFirst({
    where: { id: { equals: userId }, teamId: { equals: teamId } },
  });

// how an answer names a person: whoever is not in the team any more is only
// 'Former member', with nothing else about them
export const nameAuthor = (authorId: string, teamId: string) => {
  const member = findMember(authorId, teamId);
  return member
    ? sanitizeUser(member)
    : { firstName: 'Former', lastName: 'member' };
};

// for answers that carry a stored entity: the id of somebody who left is
// information about them too
export const hideFormerAuthorId = <Entity extends Authored>(
  entity: Entity,
): Omit<Entity, 'authorId'> | Entity => {
  if (findMember(entity.authorId, entity.teamId)) return entity;
  const { authorId: _, ...rest } = entity;
  return rest;
};
""")
write(M+'closed.ts', """import { HttpResponse } from 'msw';

// a closed discussion is the record of what was agreed: whatever would change
// it or what hangs on it answers with this
export const discussionIsClosed = () =>
  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });
""")
sub(M+'db.ts', "    draft: Boolean,\n", "    draft: Boolean,\n    closed: Boolean,\n")

H = M+'handlers/discussions.ts'
sub(H, "import { db, persistDb } from '../db';\n", "import { hideFormerAuthorId, nameAuthor } from '../authors';\nimport { discussionIsClosed } from '../closed';\nimport { db, persistDb } from '../db';\n")
sub(H, "  requireAdmin,\n  sanitizeUser,\n", "  requireAdmin,\n")
s = open(H).read()
a = s.index('const findAuthor'); b = s.index('const setPinned')
s = s[:a] + s[b:]
a = s.index('export const discussionsHandlers')
close = """const setClosed = async (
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
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
    if (closed && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot close a draft' },
        { status: 400 },
      );
    }
    if (discussion.closed === clo
... [19190 more characters]
````
<details><summary>result, 1014 chars</summary>

````
  );
  await waitFor(() => expect(rowTitles()).toEqual(['item 11']));
  await act(() => router.navigate(-1));
  expect(router.state.location.pathname).toBe('/');
});

test('shows a created discussion in its place', async () => {
  await renderDiscussions({
    titles: ['Cherry', 'Apple'],
    url: '/app/discussions?sort=title',
    withLoader: true,
  });
  await waitFor(() => expect(rowTitles()).toEqual(['Apple', 'Cherry']));

  await userEvent.click(
    screen.getByRole('button', { name: 'Create Discussion' }),
  );
  const drawer = await screen.findByRole('dialog');
  await userEvent.type(within(drawer).getByLabelText('Title'), 'Banana');
  await userEvent.type(within(drawer).getByLabelText('Body'), 'body');
  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
  const publish = screen.queryByRole('button', { name: 'Publish' });
  if (publish) await userEvent.click(publish);

  await waitFor(() =>
    expect(rowTitles()).toEqual(['Apple', 'Banana', 'Cherry']),
  );
});
````
</details>

**16. Bash** 
````
python3 - <<'EOF'
p='src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx'
s=open(p).read()
s=s.replace("""  const publish = screen.queryByRole('button', { name: 'Publish' });
  if (publish) await userEvent.click(publish);
""","""  await userEvent.click(
    await screen.findByRole('button', { name: 'Publish' }),
  );
""")
open(p,'w').write(s)
EOF
mkdir -p src/utils/__tests__
cat > src/utils/__tests__/format.test.ts <<'EOF'
import { formatCount } from '../format';

test.each([
  [0, '0 comments'],
  [1, '1 comment'],
  [2, '2 comments'],
  [99, '99 comments'],
  [100, '99+ comments'],
  [1234, '99+ comments'],
])('shows %i as %s', (count, expected) => {
  expect(formatCount(count, 'comment')).toBe(expected);
});
EOF
cat > src/testing/mocks/handlers/__tests__/discussions-close.test.ts <<'EOF'
import Axios from 'axios';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

// without the interceptors of the app's client, to see status and body
const http = Axios.create({
  baseURL: env.API_URL,
  validateStatus: () => true,
});

const byId = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const commentsOf = (id: string) =>
  db.comment.findMany({ where: { discussionId: { equals: id } } });

const answer = ({ status, data }: { status: number; data: unknown }) => ({
  status,
  data,
});

const CLOSED = { status: 409, data: { message: 'Discussion is closed' } };

const setup = async () => {
  const admin = await createUser({ role: 'ADMIN' });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const outsider = await createUser({ role: 'ADMIN' });
  const discussion = await createDiscussion({
    title: 'Agreed',
    body: 'Body',
    teamId: admin.teamId,
    authorId: admin.id,
    createdAt: 1000,
  });
  await loginAsUser(member);
  const comment = (
    await http.post('/comments', { discussionId: discussion.id, body: 'yes' })
  ).data;
  await loginAsUser(admin);
  return { admin, member, outsider, discussion, comment };
};

const url = (id: string) => `/discussions/${id}/close`;

test('a discussion starts open, whatever the request says', async () => {
  const { discussion, admin } = await setup();
  const created = await http.post('/discussions', {
    title: 'New',
    body: 'x',
    closed: true,
  });
  expect(created.data.closed).toBe(false);
  const edited = await http.patch(`/discussions/${discussion.id}`, {
    title: 'Agreed',
    body: 'Body',
    closed: true,
  });
  expect(edited.data.closed).toBe(false);
  expect(admin.role).toBe('ADMIN');
});

test('admins close and reopen, and closed is in every answer', async () => {
  const { discussion } = await setup();

  const closed = await http.put(url(discussion.id));
  expect(closed.status).toBe(200);
  expect(closed.data.closed).toBe(true);
  expect((await http.put(url(discussion.id))).data.closed).toBe
... [18871 more characters]
````
<details><summary>result (error), 6115 chars</summary>

````
Exit code 1
                    [0mTitle A–Z[0m
                  [36m</option>[39m
                [36m</select>[39m
              [36m</div>[39m
            [36m</div>[39m
            [36m<div[39m
              [33mclass[39m=[32m"ml-auto"[39m
            [36m>[39m
              [36m<button[39m
                [33maria-controls[39m=[32m"radix-:r0:"[39m
                [33maria-expanded[39m=[32m"true"[39m
                [33maria-haspopup[39m=[32m"dialog"[39m
                [33mclass[39m=[32m"inline-flex items-center justify-center whitespace-nowrap font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 bg-primary text-primary-foreground shadow hover:bg-primary/90 h-8 rounded-md px-3 text-xs"[39m
                [33mdata-state[39m=[32m"open"[39m
                [33mtype[39m=[32m"button"[39m
              [36m>[39m
                [36m<span[39m
                  [33mclass[39m=[32m"mr-2"[39m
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
              [33mclass[39m=[
... [3615 more characters]
````
</details>

**17. Bash** 
````
cat src/features/discussions/api/create-discussion.ts | head -30; sed -n 30,75p src/app/routes/app/discussions/__tests__/discussions.test.tsx
````
<details><summary>result, 2075 chars</summary>

````
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const createDiscussionInputSchema = z.object({
  title: z.string().min(1, 'Required'),
  body: z.string().min(1, 'Required'),
});

export type CreateDiscussionInput = z.infer<typeof createDiscussionInputSchema>;

export const createDiscussion = ({
  data,
}: {
  data: CreateDiscussionInput & { draft?: boolean };
}): Promise<Discussion> => {
  return api.post(`/discussions`, data);
};

type UseCreateDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof createDiscussion>;
};

export const useCreateDiscussion = ({
  mutationConfig,

    expect(await screen.findByText(/no entries/i)).toBeInTheDocument();

    await userEvent.click(
      screen.getByRole('button', { name: /create discussion/i }),
    );

    const drawer = await screen.findByRole('dialog', {
      name: /create discussion/i,
    });

    const titleField = within(drawer).getByText(/title/i);
    const bodyField = within(drawer).getByText(/body/i);

    await userEvent.type(titleField, newDiscussion.title);
    await userEvent.type(bodyField, newDiscussion.body);

    const submitButton = within(drawer).getByRole('button', {
      name: /submit/i,
    });

    await userEvent.click(submitButton);

    await waitFor(() => expect(drawer).not.toBeInTheDocument());

    const row = await screen.findByRole(
      'row',
      {
        name: `${newDiscussion.title} ${formatDate(newDiscussion.createdAt)} View Pin Delete Discussion`,
      },
      { timeout: 5000 },
    );

    expect(
      within(row).getByRole('cell', {
        name: newDiscussion.title,
      }),
    ).toBeInTheDocument();

    await userEvent.click(
      within(row).getByRole('button', {
        name: /delete discussion/i,
      }),
    );

    const confirmationDialog = await screen.findByRole('dialog', {
````
</details>

**18. Bash** 
````
python3 - <<'EOF'
def sub(p,a,b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
p='src/app/routes/app/discussions/__tests__/discussions.test.tsx'
sub(p,"""    await userEvent.click(submitButton);

    await waitFor(() => expect(drawer)""","""    await userEvent.click(submitButton);
    await userEvent.click(
      await screen.findByRole('button', { name: 'Publish' }),
    );

    await waitFor(() => expect(drawer)""")
sub(p,"`${newDiscussion.title} ${formatDate","`${newDiscussion.title} 0 comments ${formatDate")
p='src/features/comments/components/create-comment.tsx'
sub(p,"  isOffered: boolean;","  isOffered?: boolean;")
p='src/features/discussions/components/create-discussion.tsx'
s=open(p).read()
s=s.replace("""const CreateDiscussionForm""","""const CreateDiscussionForm""")
s=s.replace("(data: CreateDiscussionInput) => void;","(data: NewDiscussion) => void;")
s=s.replace("React.useState<CreateDiscussionInput>()","React.useState<NewDiscussion>()")
s=s.replace("// part of the drawer's","type NewDiscussion = CreateDiscussionInput & { draft: boolean };\n\n// part of the drawer's")
open(p,'w').write(s)
sub('src/testing/mocks/authors.ts',"  const { authorId: _, ...rest } = entity;\n  return rest;","  const rest: Partial<Entity> = { ...entity };\n  delete rest.authorId;\n  return rest as Omit<Entity, 'authorId'>;")
EOF
npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn vitest run 2>&1 | grep -E "✓|✗|×|Test Files|Tests  |FAIL|Error:" | grep -v "✓" | head -30; yarn check-types; yarn lint; git -C .. -C .. status --short
````
<details><summary>result, 3350 chars</summary>

````
 Test Files  34 passed (34)
      Tests  131 passed (131)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 3.87s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 10.53s.
 M apps/react-vite/e2e/tests/smoke.spec.ts
 M apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
 M apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
 M apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M apps/react-vite/src/app/routes/app/discussions/discussion.tsx
 M apps/react-vite/src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
 M apps/react-vite/src/components/ui/form/form-drawer.tsx
 M apps/react-vite/src/features/comments/api/create-comment.ts
 M apps/react-vite/src/features/comments/api/delete-comment.ts
 M apps/react-vite/src/features/comments/components/comments-list.tsx
 M apps/react-vite/src/features/comments/components/comments.tsx
 M apps/react-vite/src/features/comments/components/create-comment.tsx
 M apps/react-vite/src/features/discussions/api/update-discussion.ts
 M apps/react-vite/src/features/discussions/components/create-discussion.tsx
 M apps/react-vite/src/features/discussions/components/discussion-view.tsx
 M apps/react-vite/src/features/discussions/components/discussions-list.tsx
 M apps/react-vite/src/features/discussions/components/publish-discussion.tsx
 M apps/react-vite/src/features/discussions/components/update-discussion.tsx
 M apps/react-vite/src/features/users/api/delete-user.ts
 M apps/react-vite/src/testing/mocks/db.ts
 M apps/react-vite/src/testing/mocks/handlers/comments.ts
 M apps/react-vite/src/testing/mocks/handlers/discussions.ts
 M apps/react-vite/src/types/api.ts
 M apps/react-vite/src/utils/format.ts
 M specgraph/graph.json
 M specgraph/nodes/behaviors/DRAFT-UI.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/features/DISC.json
?? apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
?? apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx
?? apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-publish-confirm.test.tsx
?? apps/react-vite/src/app/routes/app/discussions/__tests__/former-member.test.tsx
?? apps/react-vite/src/features/discussions/api/close-discussion.ts
?? apps/react-vite/src/features/discussions/api/reopen-discussion.ts
?? apps/react-vite/src/features/discussions/components/close-
... [850 more characters]
````
</details>

Unit tests (131), type check and lint all pass. Next: the end-to-end smoke test in a real browser, then breaking the new rules on purpose to check that the tests catch it.


**19. Bash** 
````
ls -a | grep env; cat .env* 2>/dev/null; ls node_modules/@playwright; which playwright; playwright --version; cat e2e/tests/auth.setup.ts; cat package.json | grep -n playwright
````
<details><summary>result, 2237 chars</summary>

````
.env
.env.example
.env.example-e2e
vite-env.d.ts
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000test
/opt/node22/bin/playwright
Version 1.63.0
import { test as setup, expect } from '@playwright/test';
import { createUser } from '../../src/testing/data-generators';

const authFile = 'e2e/.auth/user.json';

setup('authenticate', async ({ page }) => {
  const user = createUser();

  await page.goto('/');
  await page.getByRole('button', { name: 'Get started' }).click();
  await page.waitForURL('/auth/login');
  await page.getByRole('link', { name: 'Register' }).click();

  // registration:
  await page.getByLabel('First Name').click();
  await page.getByLabel('First Name').fill(user.firstName);
  await page.getByLabel('Last Name').click();
  await page.getByLabel('Last Name').fill(user.lastName);
  await page.getByLabel('Email Address').click();
  await page.getByLabel('Email Address').fill(user.email);
  await page.getByLabel('Password').click();
  await page.getByLabel('Password').fill(user.password);
  await page.getByLabel('Team Name').click();
  await page.getByLabel('Team Name').fill(user.teamName);
  await page.getByRole('button', { name: 'Register' }).click();
  await page.waitForURL('/app');

  // log out:
  await page.getByRole('button', { name: 'Open user menu' }).click();
  await page.getByRole('menuitem', { name: 'Sign Out' }).click();
  await page.waitForURL('/auth/login?redirectTo=%2Fapp');

  // log in:
  await page.getByLabel('Email Address').click();
  await page.getByLabel('Email Address').fill(user.email);
  await page.getByLabel('Password').click();
  await page.getByLabel('Password').fill(user.password);
  await page.getByRole('button', { name: 'Log in' }).click();
  await page.waitForURL('/app');

  await page.context().storageState({ path: authFile });
});
11:    "test-e2e": "pm2 start \"yarn run-mock-server\" --name server && yarn playwright test",
56:    "@playwright/test": "^1.49.1",
86:    "eslint-plugin-playwright": "^1.6.0",
````
</details>

**20. Bash** 
````
ls node_modules/@playwright 2>/dev/null; G=$(npm root -g); ls $G | grep -i playwright; mkdir -p node_modules/@playwright; [ -e node_modules/@playwright/test ] || ln -s $G/@playwright/test node_modules/@playwright/test && touch /tmp/linked
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('tmp close flow', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Tmp closing');
  await page.getByLabel('Body').fill('text');
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByRole('button', { name: 'Cancel' })).toBeFocused();
  await page.screenshot({ path: '/tmp/confirm.png' });
  await page.getByRole('button', { name: 'Publish' }).click();
  const row = page.getByRole('row', { name: /Tmp closing/ });
  await expect(row).toContainText('0 comments');
  await row.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Close discussion' }).click();
  await expect(page.getByRole('button', { name: 'Reopen discussion' })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Create Comment' })).toHaveCount(0);
  await page.screenshot({ path: '/tmp/closed.png' });
  await page.getByRole('link', { name: 'Discussions' }).click();
  await expect(row).toContainText('Closed');
  await page.screenshot({ path: '/tmp/list.png' });
  await row.getByRole('button', { name: 'Delete Discussion' }).click();
  await page.getByRole('dialog').getByRole('button', { name: 'Delete Discussion' }).click();
  await expect(row).toHaveCount(0);
});
EOF
playwright test e2e/tests/smoke.spec.ts --reporter=line --workers=1 2>&1 | tail -30; playwright test e2e/tests/zz-tmp.spec.ts --reporter=line --workers=1 2>&1 | tail -30
````
<details><summary>result, 3472 chars</summary>

````
test
playwright
    at TestTypeImpl._currentSuite (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/common/testType.js:75:13)
    at TestTypeImpl._createTest (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/common/testType.js:88:24)
    at setup (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/transform/transform.js:275:12)
    at /work/bulletproof-react/apps/react-vite/e2e/tests/auth.setup.ts:6:1

Error: Playwright Test did not expect test() to be called here.
Most common reasons include:
- You are calling test() in a configuration file.
- You are calling test() in a file that is imported by the configuration file.
- You have two different versions of @playwright/test. This usually happens
  when one of the dependencies in your package.json depends on @playwright/test.

   at tests/smoke.spec.ts:7

   5 |   createComment,
   6 | } from '../../src/testing/data-generators';
>  7 | test('smoke', async ({ page }) => {
     | ^
   8 |   const discussion = createDiscussion();
   9 |   const comment = createComment();
  10 |
    at TestTypeImpl._currentSuite (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/common/testType.js:75:13)
    at TestTypeImpl._createTest (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/common/testType.js:88:24)
    at test (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/transform/transform.js:275:12)
    at /work/bulletproof-react/apps/react-vite/e2e/tests/smoke.spec.ts:7:1

Error: No tests found.
Make sure that arguments are regular expressions matching test files.
You may need to escape symbols like "$" or "*" and quote the arguments.

    at TestTypeImpl._currentSuite (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/common/testType.js:75:13)
    at TestTypeImpl._createTest (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/common/testType.js:88:24)
    at setup (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/transform/transform.js:275:12)
    at /work/bulletproof-react/apps/react-vite/e2e/tests/auth.setup.ts:6:1

Error: Playwright Test did not expect test() to be called here.
Most common reasons include:
- You are calling test() in a configuration file.
- You are calling test() in a file that is imported by the configuration file.
- You have two different versions of @playwright/test. This usually happens
  when one of the dependencies in your package.json d
... [972 more characters]
````
</details>

**21. Bash** 
````
grep '"version"' node_modules/playwright/package.json; rm node_modules/@playwright/test; mkdir node_modules/@playwright/test && echo "module.exports = require('playwright/test');" > node_modules/@playwright/test/index.js && echo '{"name":"@playwright/test","main":"index.js"}' > node_modules/@playwright/test/package.json
cat > /work/bulletproof-react/apps/react-vite/pw-tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  workers: 1,
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
node node_modules/playwright/cli.js test -c pw-tmp.config.ts 2>&1 | tail -30
````
<details><summary>result, 737 chars</summary>

````
  "version": "1.59.1",
rm: cannot remove 'node_modules/@playwright/test': Is a directory
mkdir: cannot create directory ‘node_modules/@playwright/test’: File exists

Running 4 tests using 1 worker

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › tmp close flow
[1A[2K  4 passed (40.7s)
````
</details>

**22. Bash** 
````
head -5 node_modules/@playwright/test/package.json; cat node_modules/@playwright/test/index.js | head -3; rm -rf pw-tmp.config.ts e2e/tests/zz-tmp.spec.ts test-results playwright-report; git status --short | grep -v specgraph | grep -v ' src\|apps/react-vite/src'
````
<details><summary>result, 208 chars</summary>

````
{
  "name": "@playwright/test",
  "version": "1.59.1",
  "description": "A high-level API to automate web browsers",
  "repository": {
/**
 * Copyright (c) Microsoft Corporation.
 *
 M e2e/tests/smoke.spec.ts
````
</details>

**23. Read** 
````
{
 "file_path": "/tmp/list.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**24. Read** 
````
{
 "file_path": "/tmp/closed.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

Smoke test and a temporary close-flow test both pass in Chromium, and the screenshots look right. Now the deliberate breakages.


**25. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import subprocess
R='src/app/routes/app/discussions/__tests__/'; H='src/testing/mocks/handlers/__tests__/'
close=[H+'discussions-close.test.ts', R+'discussions-close.test.tsx']
former=[H+'former-member.test.ts', R+'former-member.test.tsx']
conf=[R+'discussions-publish-confirm.test.tsx']; cnt=[R+'discussions-comment-count.test.tsx','src/utils/__tests__/format.test.ts']
D='src/features/discussions/'; C='src/features/comments/'; M='src/testing/mocks/'
muts=[
 ('no 409 patch',M+'handlers/discussions.ts',"user)?.closed) {","user)?.closed && false) {",close),
 ('no 409 post comment',M+'handlers/comments.ts',"if (discussion.closed) {","if (false) {",close),
 ('no 409 delete comment',M+'handlers/comments.ts',"if (discussion?.closed) {","if (false) {",close),
 ('draft closable',M+'handlers/discussions.ts',"if (closed && discussion.draft)","if (false)",close),
 ('member may close',M+'handlers/discussions.ts',"""    if (user?.role !== 'ADMIN') {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    const discussion""","""    const discussion""",close),
 ('ui edit offered',D+'components/update-discussion.tsx',"isOffered={!discussion?.closed}","isOffered",close),
 ('ui comment offered','src/features/comments/components/create-comment.tsx',"isOffered={isOffered}","isOffered",close),
 ('ui delete offered',C+'components/comments-list.tsx',"{!isClosed && (","{(",close),
 ('drawer unmounts','src/components/ui/form/form-drawer.tsx',"if (!isOffered && !isOpen)","if (!isOffered)",close),
 ('no refetch on 409',C+'api/create-comment.ts',"""    onError: (...args) => {
      queryClient.invalidateQueries({ queryKey: ['discussions'] });""","""    onError: (...args) => {""",close),
 ('no invalidate create',C+'api/create-comment.ts',"""      // the list of discussions shows the number of comments
      queryClient.invalidateQueries({ queryKey: ['discussions'] });""","",cnt),
 ('no invalidate delete',C+'api/delete-comment.ts',"""      // the list of discussions shows the number of comments
      queryClient.invalidateQueries({ queryKey: ['discussions'] });""","",cnt),
 ('max 100','src/utils/format.ts',"MAX_COUNT = 99","MAX_COUNT = 100",cnt),
 ('count unfiltered',M+'handlers/discussions.ts',"where: { discussionId: { equals: discussion.id } },","where: {},",cnt),
 ('no team filter',M+'authors.ts',"teamId: { equals: teamId } },","},",former),
 ('authorId kept',M+'authors.ts',"delete rest.authorId;","",former),
 ('detail authorId',M+'handlers/discussions.ts',"          ...fields,\n","          ...fields,\n          authorId,\n",former),
 ('no cache drop','src/features/users/api/delete-user.ts',"""      queryClient.removeQueries({ queryKey: ['discussions'] });
      queryClient.removeQueries({ queryKey: ['comments'] });""","",former),
 ('publish unasked create',D+'components/create-discussion.tsx',"setToPublish({ ...values, draft: false });","onCreate({ ...values, draft: false });",conf),
 ('cancel not focused','src/compone
... [486 more characters]
````
<details><summary>result, 484 chars</summary>

````
no 409 patch caught
no 409 post comment caught
no 409 delete comment caught
draft closable caught
member may close caught
ui edit offered caught
ui comment offered caught
ui delete offered caught
drawer unmounts caught
no refetch on 409 caught
no invalidate create caught
no invalidate delete caught
max 100 caught
count unfiltered caught
no team filter caught
authorId kept caught
detail authorId caught
no cache drop caught
publish unasked create caught
cancel not focused caught
52
````
</details>

All 20 breakages were caught by a test. Now the graph sync, work log and commit.


**26. Bash** 
````
cd /work/bulletproof-react && ursus edit POL-CONFIRM --replace "Nothing happens before that second button is clicked." "Nothing happens before that second button is clicked, and the dialog opens with the focus on 'Cancel', so that a key pressed by accident does not confirm." --assert "the dialog opens with the focus on 'Cancel'" && ursus check --strict && ursus fmt --check && ursus affected --since HEAD; ursus context --since HEAD --checks
````
<details><summary>result, 4247 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
Changed: DRAFT-UI, CLOSE, TEAM, POL-CLOSED-FROZEN, DOM-CLOSED, API-CLOSE, CLOSE-API, CLOSE-UI, POL-CONFIRM, POL-COUNT-FORMAT, DISC-COUNT, POL-FORMER-MEMBER, TEAM-LEFT
Changed, but not in what they say: DISC, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-CLOSED-FROZEN	Nothing in a closed discussion changes	binds 22 nodes
POL-CONFIRM	What cannot be taken back asks first	binds 22 nodes
POL-COUNT-FORMAT	How the app shows numbers of things	binds 22 nodes
POL-FORMER-MEMBER	People who left are Former member	binds 22 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  # DRAFT-UI, POL-NO-SUCCESS-MSG
  - Enter saves a draft
  - row shows Draft and has no Pin
  - page has Publish and no comments, then comments and no Publish
  - Save as draft creates a draft, Submit after confirming a published one
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts src/app/routes/app/discussions/__tests__/discussions-close.test.tsx  # POL-CLOSED-FROZEN
  - edit, new comment and comment deletion answer 409 and change nothing, for admins, authors and members
  - the closed page offers none of them
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts  # DOM-CLOSED, API-CLOSE, CLOSE-API
  - new discussions are open, a draft cannot be closed, members cannot close or reopen
  - status codes and messages as stated
  - closed is in list, detail, create, edit, publish, pin and close answers
  - close and reopen as stated, after reopening edits and comments work again
  - a closed discussion can be deleted, pinned and unpinned
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-close.test.tsx  # CLOSE-UI
  - close and reopen update page and list without reload and without a message
  - members see no close button
  - row shows Closed and keeps Pin and Delete
  - no edit, comment or comment deletion button while closed
  - a refused comment keeps the form and its text
cd apps/react-vite && yarn vitest run src/app/route
... [1747 more characters]
````
</details>

The draft privacy rule also covers the new close and reopen requests, so I'm adding them to its existing test before committing.


**27. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && python3 - <<'EOF'
p='src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'
s=open(p).read()
a="  () => http.put(`/discussions/${id}/pin`),\n"
assert a in s
s=s.replace(a,a+"  () => http.put(`/discussions/${id}/close`),\n  () => http.delete(`/discussions/${id}/close`),\n",1)
open(p,'w').write(s)
EOF
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess (major): what "cannot be taken back" covers.** The request names publishing a draft. 'Submit' in the create form also publishes, so it now asks too. Pin, close and text edits can be set again and do not ask; 'Discard changes?' keeps its buttons. Recorded in POL-CONFIRM.
- **Guess (minor): drafts and closing.** Not specified; a draft cannot be closed (400). DOM-CLOSED.
- **Repository (minor): comment header hidden from members.** `comments-list.tsx` wraps date, author name and delete button in the delete permission, so members see no names on other people's comments, 'Former member' included. Left as it was; only the delete button is additionally hidden when closed.
- **Repository (minor): gaps in the mocked API seen on the way, not changed.** Comment creation spreads the request body over `authorId`; profile update accepts `teamId` and `role`; deleting a discussion or comment does not check the team.
- **Tooling (minor): e2e.** The global `playwright` CLI (1.63) clashes with the local `@playwright/test` (1.59.1): "did not expect test() to be called here". Ran the local CLI with a temporary config pointing at /opt/pw-browsers/chromium, removed afterwards.
EOF
cat > /tmp/msg <<'EOF'
Add closing of discussions, confirmation for publishing, comment counts and Former member

- Admins close and reopen discussions; a closed one cannot be changed (409).
- Publishing, also with 'Submit' in the create form, asks first.
- The list shows each discussion's number of comments, '99+' above 99.
- Authors who are no longer in the team are named 'Former member'.

Open decisions:
- 'Submit' in the create form asks before publishing; alternative: only the 'Publish' button asks (POL-CONFIRM, DRAFT-UI).
- Pin, close and text edits do not ask; the discard question keeps its buttons (POL-CONFIRM).
- Confirmation dialogs, deletions included, open with the focus on 'Cancel'; alternative: on the action (POL-CONFIRM).
- A draft cannot be closed; alternative: allow it (DOM-CLOSED).
- Old rule "Publish asks no confirmation" is replaced by: it asks (DRAFT-UI), as requested.
- A refused change on a meanwhile closed discussion reloads it and keeps an open form (CLOSE-UI).
EOF
npx prettier --check "src/**/*.{ts,tsx}" e2e/tests/smoke.spec.ts | tail -3; yarn -s vitest run 2>&1 | tail -6; yarn -s check-types && yarn -s lint && cd ../.. && ursus check --strict && git add -A && git commit -qF /tmp/msg && ursus sync --code apps/react-vite/src; git status --short | head
````
<details><summary>result, 340 chars</summary>

````
Checking formatting...
All matched files use Prettier code style!

 Test Files  34 passed (34)
      Tests  131 passed (131)
   Start at  07:36:27
   Duration  53.23s (transform 1.61s, setup 14.49s, collect 17.10s, tests 108.82s, environment 10.18s, prepare 2.23s)

ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

All four changes are in `apps/react-vite` and its mocked API, committed as one commit together with the spec graph.

**What you get**
- **Closing:** admins can close and reopen a discussion on its page, and closed ones say "Closed" in the list and on the page. While closed, edits, new comments and comment deletion get 409 `Discussion is closed`, and the app doesn't offer them. Pinning and deleting the whole discussion still work.
- **Asking first:** publishing now asks, with "Cancel" and "Publish". Deleting a discussion, comment or user already asked.
- **Comment counts:** every list row shows them, with "99+ comments" above 99. A shared formatter and a spec rule cover future numbers.
- **People who left:** they show as "Former member", and the API reveals nothing else about them, including their id.

**Decisions for you to check**
- **"Submit" on a new discussion also asks**, because it publishes immediately. "Save as draft" doesn't.
- **Pin, close and text edits don't ask**, since you can change them back. An edit does overwrite the old text, so say if that should ask too.
- **Confirmation dialogs open with "Cancel" focused**, including the existing delete dialogs, so a stray Enter doesn't confirm.
- **Drafts can't be closed.**
- **Closed while you're typing:** if someone else closes a discussion, your comment or edit is refused. The page then shows it as closed, and your form stays open with the text in it.

**Checks**
- **Tests:** 131 of 131 unit and integration tests pass. Type check, lint and `ursus check --strict` are clean, and `ursus sync` reports no break between code and spec.
- **Browser:** the end-to-end tests, including the smoke test (updated for the new "Publish" step), and a temporary close-and-reload flow passed in Chromium.
- **Do the tests bite:** I broke 20 of the new behaviours on purpose, and a test failed each time.

**Existing problems I noticed and didn't change**
- **Names hidden from members:** members see no author name or date on other people's comments, so they don't see "Former member" there either.
- **Security gaps in the mocked API:**
  - A user can change their own role or team through the profile update.
  - A new comment can be posted under someone else's id.
  - Deleting a discussion or comment doesn't check which team it belongs to.

  If the real backend is modelled on these handlers, fix them there.

The work log is at `/work/handoff/worklog.md`.
