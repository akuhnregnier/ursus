# 9-ui-y-1 / review


**1. Bash** 
````
git log --oneline | head -3 && git diff --stat HEAD~1 HEAD && cat docs/product.md && git diff HEAD~1 HEAD -- docs
````
<details><summary>result, 2026 chars</summary>

````
<persisted-output>
Output too large (37.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/b53ef2d3-d068-4b90-b4ef-42781f5465fa/tool-results/buzvz2xid.txt

Preview (start and end):
1cafe7b Closed discussions, and people who left
1ab8b8a Main
 .../__tests__/discussions-closed.test.tsx          | 191 +++++++++++++++++++++
 .../__tests__/discussions-draft.test.tsx           |  15 ++
 .../app/discussions/__tests__/discussions.test.tsx |   2 +-
 .../src/app/routes/app/discussions/discussion.tsx  |  16 +-
 .../src/components/ui/form/form-drawer.tsx         |   6 +-
 .../features/comments/components/comments-list.tsx |  50 +++---
[… 35.7KB omitted …]
 - Every user sees that a row is pinned: its title cell holds the title and a separate element whose text is exactly `Pinned`. Unpinned rows have no such element.
 - The button's text and accessible name are exactly `Pin` or `Unpin`. Only admins get it (`Authorization allowedRoles={[ROLES.ADMIN]}`, as `DeleteDiscussion` does). It shows a loading state while its request runs.
 - Clicking it calls the API, and the list reloads with the new state and order. The mutation hook lives in `src/features/discussions/api`.
@@ -284,3 +332,9 @@ As an admin with 3 pinned: `POST` with `pinned: true`, `PATCH` with `pinned: tru
 
 - Render `ProtectedRoute` signed out at `/app/discussions?q=a&page=2`: `redirectTo` decodes to that.
 - Make the API client receive a 401 with `window.location` stubbed to that path and query: the assigned `href` holds the same.
+
+### Closed, former members and counts
+
+- API (`discussions-closed.test.ts`): close and reopen; every refusal for an admin and a USER; pin and delete still work; `commentCount`; the former member in every answer that names one.
+- Pages (`discussions-closed.test.tsx`): what a closed discussion offers; a refused comment keeps its text; the row; `Former member`; the list after commenting and the page after removing someone.
+- Counts (`src/utils/__tests__/format.test.ts`).
</persisted-output>
````
</details>

**2. Bash** 
````
cat docs/product.md
````
<details><summary>result, 25999 chars</summary>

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
... [23499 more characters]
````
</details>

**3. Bash** 
````
git diff HEAD~1 HEAD -- docs
````
<details><summary>result, 10409 chars</summary>

````
diff --git a/docs/product.md b/docs/product.md
index 008eb07..8d33df3 100644
--- a/docs/product.md
+++ b/docs/product.md
@@ -1,6 +1,6 @@
 # Discussions
 
-Search, sort, linkable list state, pinning and drafts for discussions in `apps/react-vite`, and two rules for the whole app: unsent input is not lost, and success needs no message.
+Search, sort, linkable list state, pinning, drafts, closing and comment counts for discussions in `apps/react-vite`, people who left the team, and rules for the whole app: unsent input is not lost, success needs no message, what cannot be taken back asks first, and numbers of things stop at 99+.
 
 Choices marked **(owner)** were decided for the owner.
 
@@ -41,7 +41,7 @@ A draft is a discussion that the team does not see yet.
 
 - "Create Discussion" has the buttons `Save as draft` and `Submit`; both need a title and a body. **(owner)** `Save as draft` comes first in the form, so pressing Enter in the title saves a draft and never publishes by accident.
 - In the list, a draft's title cell holds a separate element with the text `Draft`. Its row has no `Pin` button.
-- A draft's page has a `Publish` button and no comments section. **(owner)** `Publish` acts at once, without a confirmation.
+- A draft's page has a `Publish` button and no comments section. `Publish` asks first (see [No way back](#no-way-back)).
 - Publishing sets `createdAt` to the moment of publishing, so the discussion sorts and shows as created then. There is no way back to a draft.
 - A draft can be edited and deleted like other discussions, but neither pinned nor commented on.
 
@@ -54,6 +54,38 @@ People write drafts about delicate matters. **Until it is published, nobody but
 - Handlers look discussions up through `src/testing/mocks/discussion-access.ts`. A new endpoint, count or listing that touches discussions must do the same.
 - Signing in or registering drops everything cached for the previous user (`src/lib/auth.tsx`), so the next person on the same tab does not see cached drafts.
 
+## Closed discussions
+
+A closed discussion is the record of what was agreed. **As long as it is closed, nothing in it changes**: no new comments, no edits, and none deleted except by an admin, who may still have to remove something offensive. A new way of changing a discussion or its comments must be refused too.
+
+- A discussion is open or closed; a new one is open. Only an ADMIN of its team can close or reopen it, with `Close discussion` and `Reopen discussion` on 
... [7909 more characters]
````
</details>

**4. Bash** 
````
git diff HEAD~1 HEAD -- apps ':!*__tests__*'
````
<details><summary>result, 2218 chars</summary>

````
<persisted-output>
Output too large (35.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/b53ef2d3-d068-4b90-b4ef-42781f5465fa/tool-results/bbphdronl.txt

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

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/b53ef2d3-d068-4b90-b4ef-42781f5465fa/tool-results/bbphdronl.txt"
}
````
<details><summary>result, 40559 chars</summary>

````
1	diff --git a/apps/react-vite/src/app/routes/app/discussions/discussion.tsx b/apps/react-vite/src/app/routes/app/discussions/discussion.tsx
2	index c02bba4..c384d65 100644
3	--- a/apps/react-vite/src/app/routes/app/discussions/discussion.tsx
4	+++ b/apps/react-vite/src/app/routes/app/discussions/discussion.tsx
5	@@ -1,4 +1,4 @@
6	-import { QueryClient } from '@tanstack/react-query';
7	+import { QueryClient, useQueryClient } from '@tanstack/react-query';
8	 import { ErrorBoundary } from 'react-error-boundary';
9	 import { useParams, LoaderFunctionArgs } from 'react-router';
10	 
11	@@ -10,6 +10,7 @@ import {
12	   useDiscussion,
13	   getDiscussionQueryOptions,
14	 } from '@/features/discussions/api/get-discussion';
15	+import { getDiscussionsQueryOptions } from '@/features/discussions/api/get-discussions';
16	 import { DiscussionView } from '@/features/discussions/components/discussion-view';
17	 
18	 export const clientLoader =
19	@@ -38,6 +39,7 @@ export const clientLoader =
20	 const DiscussionRoute = () => {
21	   const params = useParams();
22	   const discussionId = params.discussionId as string;
23	+  const queryClient = useQueryClient();
24	   const discussionQuery = useDiscussion({
25	     discussionId,
26	   });
27	@@ -65,7 +67,17 @@ const DiscussionRoute = () => {
28	                 <div>Failed to load comments. Try to refresh the page.</div>
29	               }
30	             >
31	-              <Comments discussionId={discussionId} />
32	+              <Comments
33	+                discussionId={discussionId}
34	+                isClosed={discussion.closed}
35	+                // the list counts comments, and a refusal means that the
36	+                // discussion has been closed in the meantime
37	+                onChange={() =>
38	+                  queryClient.invalidateQueries({
39	+                    queryKey: getDiscussionsQueryOptions().queryKey,
40	+                  })
41	+                }
42	+              />
43	             </ErrorBoundary>
44	           </div>
45	         )}
46	diff --git a/apps/react-vite/src/components/ui/form/form-drawer.tsx b/apps/react-vite/src/components/ui/form/form-drawer.tsx
47	index 6261d6d..d187850 100644
48	--- a/apps/react-vite/src/components/ui/form/form-drawer.tsx
49	+++ b/apps/react-vite/src/components/ui/form/form-drawer.tsx
50	@@ -24,6 +24,9 @@ type FormDrawerProps = {
51	   title: string;
52	   // the fields are locked while the form is being sent
53	   isPending?: boolean;
54	+  // for 
... [38059 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && find . -name '*.ts*' -not -path '*__tests__*' -not -name '*.stories.tsx' | sort | tr '\n' ' '; echo; grep -rnE "\.length|total|count|\{page|Page [0-9{]|firstName|lastName|authorId|\.author\b|useMutation|useLogout|logout|ConfirmationDialog" --include=*.ts* . | grep -vE "__tests__|testing/mocks/handlers/discussions.ts"
````
<details><summary>result, 14904 chars</summary>

````
./app/index.tsx ./app/provider.tsx ./app/router.tsx ./app/routes/app/dashboard.tsx ./app/routes/app/discussions/discussion.tsx ./app/routes/app/discussions/discussions.tsx ./app/routes/app/profile.tsx ./app/routes/app/root.tsx ./app/routes/app/users.tsx ./app/routes/auth/login.tsx ./app/routes/auth/register.tsx ./app/routes/landing.tsx ./app/routes/not-found.tsx ./components/errors/main.tsx ./components/layouts/auth-layout.tsx ./components/layouts/content-layout.tsx ./components/layouts/dashboard-layout.tsx ./components/layouts/index.ts ./components/seo/head.tsx ./components/seo/index.ts ./components/ui/button/button.tsx ./components/ui/button/index.ts ./components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx ./components/ui/dialog/confirmation-dialog/index.ts ./components/ui/dialog/dialog.tsx ./components/ui/dialog/index.ts ./components/ui/drawer/drawer.tsx ./components/ui/drawer/index.ts ./components/ui/dropdown/dropdown.tsx ./components/ui/dropdown/index.ts ./components/ui/form/discard-changes-dialog.tsx ./components/ui/form/error.tsx ./components/ui/form/field-wrapper.tsx ./components/ui/form/form-drawer-context.ts ./components/ui/form/form-drawer.tsx ./components/ui/form/form.tsx ./components/ui/form/index.ts ./components/ui/form/input.tsx ./components/ui/form/label.tsx ./components/ui/form/select.tsx ./components/ui/form/switch.tsx ./components/ui/form/textarea.tsx ./components/ui/link/index.ts ./components/ui/link/link.tsx ./components/ui/md-preview/index.ts ./components/ui/md-preview/md-preview.tsx ./components/ui/notifications/index.ts ./components/ui/notifications/notification.tsx ./components/ui/notifications/notifications-store.ts ./components/ui/notifications/notifications.tsx ./components/ui/spinner/index.ts ./components/ui/spinner/spinner.tsx ./components/ui/table/index.ts ./components/ui/table/pagination.tsx ./components/ui/table/table.tsx ./config/env.ts ./config/paths.ts ./features/auth/components/login-form.tsx ./features/auth/components/register-form.tsx ./features/comments/api/create-comment.ts ./features/comments/api/delete-comment.ts ./features/comments/api/get-comments.ts ./features/comments/components/comments-list.tsx ./features/comments/components/comments.tsx ./features/comments/components/create-comment.tsx ./features/comments/components/delete-comment.tsx ./features/discussions/api/create-discussion.ts ./features/discussions/api/delete-discussion.ts ./features/discussions/api/get-discussion.ts ./features/discussions/a
... [12404 more characters]
````
</details>

**7. Bash** 
````
cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx features/users/api/delete-user.ts features/users/components/delete-user.tsx features/comments/api/*.ts features/discussions/api/publish-discussion.ts features/discussions/api/delete-discussion.ts testing/mocks/discussion-access.ts testing/mocks/handlers/users.ts testing/mocks/handlers/auth.ts testing/mocks/handlers/teams.ts testing/mocks/utils.ts lib/authorization.tsx
````
<details><summary>result, 21631 chars</summary>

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

... [19131 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && git diff --stat HEAD~1 HEAD . ; cat src/testing/mocks/handlers/comments.ts | sed -n 14,70p; cat e2e/tests/smoke.spec.ts; cat src/testing/mocks/handlers/__tests__/discussions-closed.test.ts src/utils/__tests__/format.test.ts
````
<details><summary>result, 12678 chars</summary>

````
 .../__tests__/discussions-closed.test.tsx          | 191 +++++++++++++++++++++
 .../__tests__/discussions-draft.test.tsx           |  15 ++
 .../app/discussions/__tests__/discussions.test.tsx |   2 +-
 .../src/app/routes/app/discussions/discussion.tsx  |  16 +-
 .../src/components/ui/form/form-drawer.tsx         |   6 +-
 .../features/comments/components/comments-list.tsx |  50 +++---
 .../src/features/comments/components/comments.tsx  |  22 ++-
 .../comments/components/create-comment.tsx         |  10 +-
 .../comments/components/delete-comment.tsx         |   8 +-
 .../features/discussions/api/get-discussions.ts    |   4 +-
 .../discussions/api/set-discussion-closed.ts       |  42 +++++
 .../features/discussions/api/update-discussion.ts  |   9 +-
 .../discussions/components/close-discussion.tsx    |  40 +++++
 .../discussions/components/discussion-view.tsx     |  14 +-
 .../discussions/components/discussions-list.tsx    |  25 ++-
 .../discussions/components/publish-discussion.tsx  |  33 ++--
 .../discussions/components/update-discussion.tsx   |   7 +-
 .../src/features/users/api/delete-user.ts          |   5 +
 apps/react-vite/src/testing/mocks/db.ts            |   1 +
 .../handlers/__tests__/discussions-closed.test.ts  | 181 +++++++++++++++++++
 .../src/testing/mocks/handlers/comments.ts         |  61 ++++---
 .../src/testing/mocks/handlers/discussions.ts      | 107 ++++++++----
 .../react-vite/src/testing/mocks/handlers/users.ts |   4 +-
 apps/react-vite/src/testing/mocks/presenters.ts    |  24 +++
 apps/react-vite/src/types/api.ts                   |  10 +-
 apps/react-vite/src/utils/__tests__/format.test.ts |  11 ++
 apps/react-vite/src/utils/format.ts                |   4 +
 27 files changed, 788 insertions(+), 114 deletions(-)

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
          whe
... [10178 more characters]
````
</details>

**9. Bash** 
````
cat src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx; git diff HEAD~1 HEAD -- src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
````
<details><summary>result, 7607 chars</summary>

````
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  act,
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';

import UsersRoute from '../../users';
import DiscussionRoute from '../discussion';
import DiscussionsRoute from '../discussions';

const setup = async (closed = false) => {
  const admin = await createUser({ role: 'ADMIN' });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const discussion = await createDiscussion({
    title: 'Agreed',
    teamId: admin.teamId,
    authorId: admin.id,
  });
  db.discussion.update({
    where: { id: { equals: discussion.id } },
    data: { closed },
  });
  db.comment.create({
    body: 'Yes',
    authorId: member.id,
    discussionId: discussion.id,
  });
  return { admin, member, discussion };
};

const renderPage = (user: object, id: string) =>
  renderApp(<DiscussionRoute />, {
    user,
    path: '/app/discussions/:discussionId',
    url: `/app/discussions/${id}`,
  });

const button = (name: string | RegExp) =>
  screen.queryByRole('button', { name });

const find = (name: string) =>
  screen.findByRole('button', { name }, { timeout: 4000 });

test('closing takes away every change, reopening brings them back', async () => {
  const { admin, discussion } = await setup();
  await renderPage(admin, discussion.id);

  await userEvent.click(await find('Close discussion'));

  await find('Reopen discussion');
  expect(screen.getByText('Closed')).toBeInTheDocument();
  await screen.findByText('Yes');
  expect(button(/update discussion/i)).not.toBeInTheDocument();
  expect(button(/create comment/i)).not.toBeInTheDocument();
  expect(button(/delete comment/i)).not.toBeInTheDocument();

  await userEvent.click(button('Reopen discussion')!);

  await find('Close discussion');
  expect(screen.queryByText('Closed')).not.toBeInTheDocument();
  expect(button(/update discussion/i)).toBeInTheDocument();
  expect(button(/create comment/i)).toBeInTheDocument();
  expect(button(/delete comment/i)).toBeInTheDocument();
});

test('a user still sees who wrote what in a closed discussion', async () => {
  const { admin, discussion } = await setup(true);
  const reader = await createUser({ role: 'USER', teamId: admin.teamId });
  await renderPage(reader, discussion.id);

  const comment = await screen.findByRole('listitem', {
    name: /comment-Yes/,
  });
  expect(comment).toHaveTextContent(/by \S+ \
... [5107 more characters]
````
</details>

I've read the record, the diff and the tests. Now I'm getting line numbers and writing the findings.


**10. Bash** 
````
cd /work/bulletproof-react && grep -nE "As long as it is closed|who closed it|unless an admin asks|DELETE /comments/:commentId. answers 404|nothing added from now on|does not offer|does not know yet" docs/product.md; cd apps/react-vite/src; grep -nE "discussion.closed && user|db.comment.delete|const comment = db" testing/mocks/handlers/comments.ts; grep -n "addNotification" features/discussions/components/close-discussion.tsx; grep -nE "Closed$|discussion.closed &&" features/discussions/components/discussion-view.tsx; grep -n "onError" features/discussions/api/update-discussion.ts
````
<details><summary>result, 2068 chars</summary>

````
59:A closed discussion is the record of what was agreed. **As long as it is closed, nothing in it changes**: no new comments, no edits, and none deleted except by an admin, who may still have to remove something offensive. A new way of changing a discussion or its comments must be refused too.
64:- In the list, the title cell of a closed discussion holds a separate element with the text `Closed`. **(owner)** Its page shows the same next to the date, with who closed it and when.
65:- The app does not offer what the API refuses: no `Update Discussion`, `Create Comment` or `Delete Comment`.
66:- **(owner)** A page that does not know yet that the discussion was closed finds out from the refusal: it shows the message and reloads the discussion. A form that is open then stays open with what was typed (`hideTrigger` of `FormDrawer`).
104:People see that something has worked. The existing success notifications (such as `Discussion Created`) stay, but **nothing added from now on raises one**; saving a draft and publishing have none. Error notifications are fine.
140:While a discussion is closed, `PATCH /discussions/:id`, `POST /comments` and, unless an admin asks, `DELETE /comments/:commentId` answer 409 `Discussion is closed` and change nothing.
154:`POST {API_URL}/comments` answers 400 `You cannot comment on a draft` for the caller's own draft and **(owner)** 404 `Discussion not found` for any id the caller may not see, including ids that do not exist. `DELETE /comments/:commentId` answers 404 `Discussion not found` for a comment of a discussion the caller may not see, such as one of another team.
125:        const comment = db.comment.findFirst({ where });
135:          if (discussion.closed && user?.role !== 'ADMIN') {
139:        const result = db.comment.delete({ where });
13:  const { addNotification } = useNotifications();
17:        addNotification({
38:      {discussion.closed && (
40:          Closed
36:  const { onSuccess, onError, ...restConfig } = mutationConfig || {};
46:    onError: (...args) => {
51:      onError?.(...args);
````
</details>

**11. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"apps/react-vite/src/testing/mocks/handlers/comments.ts:135","what":"Admins can still delete comments of a closed discussion. The request says nothing in it changes for nobody, admins included, so DELETE must answer 409 `Discussion is closed` for them too.","severity":"major"},
{"file":"docs/product.md:59","what":"The record adds an admin exception to deleting comments of a closed discussion (here and at line 140, `unless an admin asks`) that the request explicitly rules out. It also contradicts the app, which offers admins no `Delete Comment` there; remove the exception and cover the admin refusal in discussions-closed.test.ts.","severity":"major"},
{"file":"apps/react-vite/src/features/discussions/components/discussion-view.tsx:38","what":"The page shows only `Closed`. The record (docs/product.md:64) says it also shows who closed it and when, but neither is stored, returned by the API, displayed or tested.","severity":"major"},
{"file":"apps/react-vite/src/features/discussions/components/close-discussion.tsx:17","what":"Closing and reopening raise new success notifications (`Discussion Closed` / `Discussion Reopened`), against the rule that nothing added from now on raises one (docs/product.md:104).","severity":"major"},
{"file":"apps/react-vite/src/testing/mocks/handlers/comments.ts:125","what":"A USER deleting a comment they did not write gets 200 with `null`, because the author filter skips both new checks. The record says 404 for a discussion the caller may not see (e.g. another team's, line 154) and 409 for a closed one unless an admin asks (line 140).","severity":"minor"},
{"file":"apps/react-vite/src/features/discussions/api/update-discussion.ts:46","what":"No test would fail if a refused edit did not reload the page and keep the open form's text (docs/product.md:66). Refused comment deletion and the list count after deleting a comment are also untested, although the record requires tests for each behaviour.","severity":"minor"}
]}
EOF
python3 -I -c "import json;print(len(json.load(open('/work/handoff/review.json'))['findings']))"
````
<details><summary>result, 1 chars</summary>

````
6
````
</details>

I wrote 6 findings (4 major, 2 minor) to `/work/handoff/review.json`. I only read the code and tests; nothing was run.

- **Must fix:** admins can still delete comments in a closed discussion, and the record wrongly adds that exception, against the request.
- **Also major:** the page doesn't show who closed a discussion or when, and close and reopen raise success notifications the record forbids.
- **Minor:** a `USER` deleting someone else's comment gets 200 `null` instead of 404 or 409, and some refusal and comment-count behaviour is untested.
