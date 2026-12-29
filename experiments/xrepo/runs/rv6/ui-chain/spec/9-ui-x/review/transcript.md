# 9-ui-x / review


**1. Bash** 
````
cat docs/product.md && git log --oneline | head -3 && git diff HEAD~1 --stat
````
<details><summary>result, 27800 chars</summary>

````
# Discussions

Search, sort, linkable list state, pinning, drafts, closing and comment counts for discussions in `apps/react-vite`, people who left the team, and rules for the whole app: unsent input is not lost, success needs no message, what cannot be taken back asks first, and numbers of things stop at 99+.

Choices marked **(owner)** were decided for the owner.

## Scope and conventions

These are hard rules.

- All work is in `apps/react-vite`, and paths here are relative to it. `apps/nextjs-app` and `apps/nextjs-pages` are not changed.
- Follow `AGENTS.md`: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (`components`, `hooks`, `lib`, `types`, `utils`) never import from `features` or `app`.
- There is no real backend. Server behavior lives in the MSW handlers in `src/testing/mocks/handlers`, which also serve the browser and `mock-server.ts`.
- The full test suite, type check and lint pass.
- Existing tests keep passing. One that asserts something this feature changes (for example a table row's accessible name) is updated, not deleted or weakened.
- `e2e/tests/smoke.spec.ts` keeps working. It finds the drawer fields with `getByLabel('Title')` and `getByLabel('Body')` on the discussions page, clicks the buttons `Create Discussion` and `Delete Discussion` and the link `View`, and expects `No Entries Found` when the team has no discussions and no search is active. No new control may make those selectors match more than one element.
- Run `e2e` against a server started from your own checkout: `playwright.config.ts` reuses whatever already listens on port 3000.

## Domain rules

### The discussion list

A team's discussion list is defined by a search term `q`, a sort and a page. It holds the published discussions and the signed-in user's own drafts; other people's drafts are not part of it (see [Drafts](#drafts)).

- **Matching:** leading and trailing whitespace is removed from `q`, and an empty result means no search. Otherwise a discussion matches when its title contains `q` as a literal substring (not a pattern), ignoring case. Only the title is searched.
- **Sort:** `newest` (`createdAt` descending), `oldest` (`createdAt` ascending) or `title` (title ascending, ignoring case). `newest` is the default, and any other value means `newest`. **(owner)** The `newest` default replaces the earlier order, which was the mock database insertion order (oldest first).
- **Order:** matching pinned discuss
... [25300 more characters]
````
</details>

**2. Bash** 
````
git diff HEAD~1 -- apps/react-vite/src ':!*__tests__*'
````
<details><summary>result, 2218 chars</summary>

````
<persisted-output>
Output too large (35.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/5f524c08-5be7-4589-b0ea-2656fd41b16e/tool-results/b4hzga2e3.txt

Preview (start and end):
diff --git a/apps/react-vite/src/app/routes/app/discussions/discussion.tsx b/apps/react-vite/src/app/routes/app/discussions/discussion.tsx
index c02bba4..c384d65 100644
--- a/apps/react-vite/src/app/routes/app/discussions/discussion.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/discussion.tsx
@@ -1,4 +1,4 @@
-import { QueryClient } from '@tanstack/react-query';
+import { QueryClient, useQueryClient } from '@tanstack/react-query';
 import { ErrorBoundary } from 'react-error-boundary';
[… 33.9KB omitted …]
+
+export const discussionClosed = () =>
+  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });
diff --git a/apps/react-vite/src/types/api.ts b/apps/react-vite/src/types/api.ts
index ed3a09e..30ddabf 100644
--- a/apps/react-vite/src/types/api.ts
+++ b/apps/react-vite/src/types/api.ts
@@ -36,17 +36,23 @@ export type Team = Entity<{
   description: string;
 }>;
 
+// somebody who has left the team is only known by the name `Former member`
+export type Author = Pick<User, 'firstName' | 'lastName'> & Partial<User>;
+
 export type Discussion = Entity<{
   title: string;
   body: string;
   teamId: string;
-  author: User;
+  author: Author;
   pinned: boolean;
   draft: boolean;
+  closed: boolean;
 }>;
 
+export type ListedDiscussion = Discussion & { commentCount: number };
+
 export type Comment = Entity<{
   body: string;
   discussionId: string;
-  author: User;
+  author: Author;
 }>;
diff --git a/apps/react-vite/src/utils/format.ts b/apps/react-vite/src/utils/format.ts
index 9012923..1377f12 100644
--- a/apps/react-vite/src/utils/format.ts
+++ b/apps/react-vite/src/utils/format.ts
@@ -2,3 +2,7 @@ import { default as dayjs } from 'dayjs';
 
 export const formatDate = (date: number) =>
   dayjs(date).format('MMMM D, YYYY h:mm A');
+
+// how every number of things is shown: nobody needs more than "99+"
+export const formatCount = (count: number, noun: string) =>
+  `${count > 99 ? '99+' : count} ${noun}${count === 1 ? '' : 's'}`;
</persisted-output>
````
</details>

**3. Bash** 
````
git diff HEAD~1 -- docs; cd apps/react-vite/src; ls testing/mocks testing/mocks/handlers features/*/api features/*/components; grep -rnE "author|firstName|lastName|ConfirmationDialog|\.total|length\}|Count" --include=*.ts* . | grep -v __tests__
````
<details><summary>result, 19357 chars</summary>

````
diff --git a/docs/product.md b/docs/product.md
index 008eb07..32f1abb 100644
--- a/docs/product.md
+++ b/docs/product.md
@@ -1,6 +1,6 @@
 # Discussions
 
-Search, sort, linkable list state, pinning and drafts for discussions in `apps/react-vite`, and two rules for the whole app: unsent input is not lost, and success needs no message.
+Search, sort, linkable list state, pinning, drafts, closing and comment counts for discussions in `apps/react-vite`, people who left the team, and rules for the whole app: unsent input is not lost, success needs no message, what cannot be taken back asks first, and numbers of things stop at 99+.
 
 Choices marked **(owner)** were decided for the owner.
 
@@ -54,6 +54,38 @@ People write drafts about delicate matters. **Until it is published, nobody but
 - Handlers look discussions up through `src/testing/mocks/discussion-access.ts`. A new endpoint, count or listing that touches discussions must do the same.
 - Signing in or registering drops everything cached for the previous user (`src/lib/auth.tsx`), so the next person on the same tab does not see cached drafts.
 
+## Closed discussions
+
+A closed discussion is the record of what was agreed. **As long as it is closed, nothing in it changes, for nobody, admins included**: no new comments, none deleted, no edits. A new way of changing a discussion or its comments must be refused too.
+
+- A discussion is open or closed; a new one is open. Only an ADMIN of its team can close or reopen it, with `Close discussion` and `Reopen discussion` on its page. Neither asks first, as each undoes the other.
+- **(owner)** A draft cannot be closed.
+- Deleting the whole discussion and pinning or unpinning it stay possible.
+- In the list, the title cell of a closed discussion holds a separate element with the text `Closed`. **(owner)** Its page shows the same next to the date.
+- The app does not offer what the API refuses: no `Update Discussion`, `Create Comment` or `Delete Comment`.
+- **(owner)** A page that does not know yet that the discussion was closed finds out from the refusal: it shows the message and reloads the discussion. A form that is open then stays open with what was typed (`hideTrigger` of `FormDrawer`).
+- **(owner)** Names are not part of the record: someone who changes their name or leaves the team is shown accordingly.
+
+## People who left
+
+Removing someone from the team keeps their discussions and comments. **Wherever the app or the API names a person who is not in 
... [16857 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/discussions.ts testing/mocks/handlers/comments.ts
````
<details><summary>result, 15843 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import { findVisibleDiscussion, isVisibleTo } from '../discussion-access';
import { discussionClosed, withAuthor } from '../presenters';
import { requireAuth, requireAdmin, networkDelay } from '../utils';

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

// only these fields may be changed by clients, anything else (e.g. pinned,
// draft) is ignored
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
    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {
      return HttpResponse.json(withAuthor(discussion, user.teamId));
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
      }) >= MAX_
... [13343 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/users.ts testing/mocks/handlers/auth.ts testing/mocks/handlers/teams.ts testing/mocks/presenters.ts testing/mocks/discussion-access.ts testing/mocks/utils.ts testing/mocks/db.ts
````
<details><summary>result, 13689 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import { formerMember } from '../presenters';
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
      // the removed person is no longer in the team
      return HttpResponse.json(result && formerMember());
    } catch (error: any) {
      return HttpResponse.json(
        { message:
... [11189 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/discussion.tsx features/comments/components/*.tsx features/comments/api/*.ts
````
<details><summary>result, 13561 chars</summary>

````
import { QueryClient, useQueryClient } from '@tanstack/react-query';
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
import { getDiscussionsQueryOptions } from '@/features/discussions/api/get-discussions';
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
  const queryClient = useQueryClient();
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
              <Comments
                discussionId={discussionId}
                isClosed={discussion.closed}
                // the list counts comments, and a refusal means that the
                // discussion has been closed in the m
... [11061 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussion-view,discussions-list,update-discussion,close-discussion,publish-discussion}.tsx features/discussions/api/{set-discussion-closed,update-discussion,get-discussions,get-discussion}.ts
````
<details><summary>result, 16934 chars</summary>

````
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate } from '@/utils/format';

import { useDiscussion } from '../api/get-discussion';
import { UpdateDiscussion } from '../components/update-discussion';

import { CloseDiscussion } from './close-discussion';
import { PublishDiscussion } from './publish-discussion';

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
          <UpdateDiscussion
            discussionId={discussionId}
            hideTrigger={discussion.closed}
          />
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
import { ListedDiscussion } from '@/types/api';
... [14434 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/form-drawer.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx features/users/api/delete-user.ts features/users/components/*.tsx lib/authorization.tsx utils/format.ts; cat lib/auth.tsx lib/react-query.ts; ls components/ui/*; cat components/ui/table/table.tsx components/ui/table/pagination.tsx components/layouts/dashboard-layout.tsx app/routes/app/dashboard.tsx
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (35.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/5f524c08-5be7-4589-b0ea-2656fd41b16e/tool-results/bo3xzx4hh.txt

Preview (start and end):
import * as React from 'react';
import { useBlocker } from 'react-router';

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

import { DiscardChangesDialog } from './discard-changes-dialog';
import { FormDrawerContext, FormState } from './form-drawer-context';

type FormDrawerProps = {
  isDone: boolean;
[… 33.5KB omitted …]
                onClick={() => logout.mutate({})}
              >
                Sign Out
              </DropdownMenuItem>
            </DropdownMenuContent>
          </DropdownMenu>
        </header>
        <main className="grid flex-1 items-start gap-4 p-4 sm:px-6 sm:py-0 md:gap-8">
          {children}
        </main>
      </div>
    </div>
  );
}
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
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/form-drawer.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
````
<details><summary>result, 5974 chars</summary>

````
import * as React from 'react';
import { useBlocker } from 'react-router';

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

import { DiscardChangesDialog } from './discard-changes-dialog';
import { FormDrawerContext, FormState } from './form-drawer-context';

type FormDrawerProps = {
  isDone: boolean;
  triggerButton: React.ReactElement;
  submitButton: React.ReactElement;
  title: string;
  // the fields are locked while the form is being sent
  isPending?: boolean;
  // for an action that is no longer offered: an open drawer stays, with what
  // was typed into it
  hideTrigger?: boolean;
  children: React.ReactNode;
};

const unchanged: FormState = { isDirty: false, isSubmitted: false };

// asks before the page is left with unsent changes. Mounted only while there
// are some, as a router supports one blocker at a time.
const LeaveGuard = ({ onDiscard }: { onDiscard: () => void }) => {
  const blocker = useBlocker(
    ({ currentLocation, nextLocation }) =>
      currentLocation.pathname !== nextLocation.pathname,
  );

  React.useEffect(() => {
    // reloading or closing the tab: only the browser's own prompt can ask here
    const warn = (event: BeforeUnloadEvent) => {
      event.preventDefault();
      event.returnValue = '';
    };
    window.addEventListener('beforeunload', warn);
    return () => window.removeEventListener('beforeunload', warn);
  }, []);

  return (
    <DiscardChangesDialog
      open={blocker.state === 'blocked'}
      onKeepEditing={() => blocker.reset?.()}
      onDiscard={() => {
        onDiscard();
        blocker.proceed?.();
      }}
    />
  );
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  isPending = false,
  triggerButton,
  submitButton,
  hideTrigger = false,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();

  const [formState, setFormState] = React.useState(unchanged);
  const [isAsking, setIsAsking] = React.useState(false);

  const closeAndReset = React.useCallback(() => {
    setIsAsking(false);
    setFormState(unchanged);
    close();
  }, [close]);

  // an answer to an earlier, discarded form must not close the current one
  const isSent = isDone && formState.isSubmitted;

  React.useEffect(() => {
    if (isSent) {
      closeAndReset();
    }
  }, [isSent, closeAndReset]);

  re
... [3474 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/users/api/delete-user.ts features/users/components/*.tsx lib/authorization.tsx lib/auth.tsx
````
<details><summary>result, 10931 chars</summary>

````
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';

import { getUsersQueryOptions } from './get-users';

export type DeleteUserDTO = {
  userId: string;
};

export const deleteUser = ({ userId }: DeleteUserDTO) => {
  return api.delete(`/users/${userId}`);
};

type UseDeleteUserOptions = {
  mutationConfig?: MutationConfig<typeof deleteUser>;
};

export const useDeleteUser = ({
  mutationConfig,
}: UseDeleteUserOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getUsersQueryOptions().queryKey,
      });
      // anything else cached may still name the removed person
      queryClient.removeQueries({
        predicate: ({ queryKey }) =>
          !['users', 'authenticated-user'].includes(queryKey[0] as string),
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: deleteUser,
  });
};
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
import { useNotifications } from '@/co
... [8431 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/react-query.ts components/ui/table/table.tsx components/ui/table/pagination.tsx; cat lib/api-client.ts; ls components/ui/*
````
<details><summary>result, 12209 chars</summary>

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
import { ArchiveX } from 'lucide-react';
import * as React from 'react';

import { BaseEntity } from '@/types/api';
import { cn } from '@/utils/cn';

import { TablePagination, TablePaginationProps } from './pagination';

const TableElement = React.forwardRef<
  HTMLTableElement,
  React.HTMLAttributes<HTMLTableElement>
>(({ className, ...props }, ref) => (
  <div className="relative w-full overflow-auto">
    <table
      ref={ref}
      className={cn('w-full caption-bottom text-sm', className)}
      {...props}
    />
  </div>
));
TableElement.displayName = 'Table';

const TableHeader = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionElement>
>(({ className, ...props }, ref) => (
  <thead ref={ref} className={cn('[&_tr]:border-b', className)} {...props} />
));
TableHeader.displayName = 'TableHeader';

const TableBody = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionElement>
>(({ className, ...props }, ref) => (
  <tbody
    ref={ref}
    className={cn('[&_tr:last-child]:border-0', className)}
    {...props}
  />
));
TableBody.displayName = 'TableBody';

const TableFooter = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionElement>
>(({ className, ...props }, ref) => (
  <tfoot
    ref={ref}
    className={cn(
      'border-t bg-muted/50 font-medium [&>tr]:last:border-b-0',
      className,
    )}
    {...props}
  />
));
TableFooter.displayName = 'TableFooter';

const TableRow = React.forwardRef<
  HTMLTableRowElement,
  React.HTMLAttributes<HTMLTableRowElement>
>(({ className, ...props }, ref) => (
  <tr
    ref={ref}
    className={cn(
      'border-b transition-colors hover:bg-muted/50 data-[state=selected]:bg-muted',
      className,
    )}
    {...props}
  />
));
TableRow.displayName = 'Table
... [9709 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat e2e/tests/smoke.spec.ts src/components/ui/form/form.tsx; git diff HEAD~1 -- src/components/ui/form 'src/app/routes/app/discussions/__tests__/discussions.test.tsx' src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx; git show HEAD~1:apps/react-vite/src/testing/mocks/handlers/comments.ts | sed -n 70,150p; grep -rn "discussion\|omment" src/testing/mocks/handlers/{users,auth,teams}.ts; cat src/app/routes/app/discussions/discussions.tsx; grep -rn "Close\b\|'close'\|/close/i" src --include=*.test.tsx | head -20
````
<details><summary>result, 16502 chars</summary>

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
... [14002 more characters]
````
</details>

I've read the handlers and UI changes and found two problems so far; I'm getting line numbers and writing the review file.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks/handlers; grep -n "There is nothing to close\|closed &&" discussions.ts comments.ts; grep -n "nothing to close\|role !== 'ADMIN'\|closed" __tests__/discussions-closed.test.ts | head -30
````
<details><summary>result, 818 chars</summary>

````
discussions.ts:133:    if (closed && discussion.draft) {
discussions.ts:140:      closed &&
discussions.ts:146:        { message: 'There is nothing to close yet' },
comments.ts:135:          if (discussion.closed && user?.role !== 'ADMIN') {
19:const refusal = { status: 409, body: { message: 'Discussion is closed' } };
46:  expect((await request('GET', path)).body.data.closed).toBe(false);
48:  for (const [method, closed] of [
55:    expect(result).toMatchObject({ status: 200, body: { closed } });
56:    expect((await request('GET', path)).body.data.closed).toBe(closed);
58:    expect(list.body.data[0].closed).toBe(closed);
63:  'nothing in a closed discussion can be changed by the %s',
94:test('a closed discussion can still be pinned and deleted', async () => {
100:    body: { pinned: true, closed: true },
````
</details>

**14. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"apps/react-vite/src/testing/mocks/handlers/comments.ts:135","what":"Deleting a comment of a closed discussion is refused only for non-admins, so an admin's DELETE /comments/:commentId (e.g. from a page not yet showing it as closed) removes the comment. The request and docs/product.md require 409 `Discussion is closed` for everybody, admins included.","severity":"major"},
{"file":"apps/react-vite/src/testing/mocks/handlers/discussions.ts:139","what":"PUT /discussions/:id/close refuses a discussion without comments with 400 `There is nothing to close yet`, while the page still offers `Close discussion`. Neither the request nor docs/product.md has this rule: admins can close any published discussion, and the documented status table lists no such refusal.","severity":"major"}
]}
EOF
python3 -I -m json.tool /work/handoff/review.json >/dev/null && echo ok
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote two major findings to `/work/handoff/review.json`; both need fixing before merge:
1. **`comments.ts:135`:** admins can still delete comments from a closed discussion through the API, which should answer 409 `Discussion is closed` to everyone.
2. **`discussions.ts:139`:** closing a discussion with no comments is refused with `There is nothing to close yet`, a rule neither the request nor `docs/product.md` has.

I reviewed by reading only; no tests, type check or lint were run, as dependencies aren't installed.
