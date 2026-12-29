# 9-ui-y / review


**1. Bash** 
````
git diff HEAD~1 --stat && cat docs/product.md && git log --oneline | head -3
````
<details><summary>result, 27891 chars</summary>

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
 docs/product.md                                    |  66 ++++++-
 28 files changed, 848 insertions(+), 120 deletions(-)
# Discussions

Search, sort, linkable list state, pinning, drafts, closing and comment counts for discussions in `apps/react-vite`, people who left the team, and rules for the whole app: unsent input is not lost, success needs no message, what cannot be taken back asks first, and numbers of things stop at 99+.

Choices marked **(owner)** were decided for the owner.

## Scope and conventions

These are hard rules.

- All work is in `apps/react-vite`, and paths here are relative to it. `apps/nextjs-app` and `apps/nextjs-pages` are not changed.
- Follow `AGENTS.md`: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shar
... [25391 more characters]
````
</details>

**2. Bash** 
````
git diff HEAD~1 -- apps/react-vite/src ':!*__tests__*'
````
<details><summary>result, 2218 chars</summary>

````
<persisted-output>
Output too large (35.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/f4c19486-955f-4fec-a96c-ca423e48b0a6/tool-results/b1w5gqt6v.txt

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
git diff HEAD~1 -- docs/product.md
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

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/f4c19486-955f-4fec-a96c-ca423e48b0a6/tool-results/b1w5gqt6v.txt"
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

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx src/testing/mocks/handlers/users.ts src/features/discussions/api/get-discussion.ts src/lib/authorization.tsx; cat e2e/tests/smoke.spec.ts
````
<details><summary>result, 10533 chars</summary>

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

export const 
... [8033 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && grep -rnE "\.length|total|count|Count|firstName|\.author|sanitizeUser" --include=*.ts* . | grep -v __tests__ | grep -vE "data-generators"
````
<details><summary>result, 6063 chars</summary>

````
./lib/auth.tsx:37:    firstName: z.string().min(1, 'Required'),
./lib/authorization.tsx:20:    if (user.role === 'USER' && comment.author?.id === user.id) {
./lib/authorization.tsx:37:      if (allowedRoles && allowedRoles.length > 0 && user.data) {
./app/routes/auth/register.tsx:22:    <AuthLayout title="Register your account">
./app/routes/auth/login.tsx:13:    <AuthLayout title="Log in to your account">
./app/routes/app/dashboard.tsx:10:        Welcome <b>{`${user.data?.firstName} ${user.data?.lastName}`}</b>
./app/routes/app/profile.tsx:39:            <Entry label="First Name" value={user.data.firstName} />
./app/routes/app/discussions/discussion.tsx:73:                // the list counts comments, and a refusal means that the
./testing/mocks/discussion-access.ts:9:) => !discussion.draft || discussion.authorId === user?.id;
./testing/mocks/db.ts:7:    firstName: String,
./testing/mocks/handlers/comments.ts:28:      const total = db.comment.count({
./testing/mocks/handlers/comments.ts:36:      const totalPages = Math.ceil(total / 10);
./testing/mocks/handlers/comments.ts:53:          total,
./testing/mocks/handlers/comments.ts:54:          totalPages,
./testing/mocks/handlers/users.ts:10:  sanitizeUser,
./testing/mocks/handlers/users.ts:16:  firstName: string;
./testing/mocks/handlers/users.ts:38:        .map(sanitizeUser);
./testing/mocks/handlers/auth.ts:16:  firstName: string;
./testing/mocks/handlers/auth.ts:55:          name: userObject.teamName ?? `${userObject.firstName} Team`,
./testing/mocks/handlers/discussions.ts:84:      db.discussion.count({
./testing/mocks/handlers/discussions.ts:177:        // before anything is counted: nothing may reveal the drafts of others
./testing/mocks/handlers/discussions.ts:182:      const total = matches.length;
./testing/mocks/handlers/discussions.ts:184:      const totalPages = Math.ceil(total / PAGE_SIZE);
./testing/mocks/handlers/discussions.ts:190:          commentCount: db.comment.count({
./testing/mocks/handlers/discussions.ts:198:          total,
./testing/mocks/handlers/discussions.ts:199:          totalPages,
./testing/mocks/presenters.ts:4:import { sanitizeUser } from './utils';
./testing/mocks/presenters.ts:7:export const formerMember = () => ({ firstName: 'Former', lastName: 'member' });
./testing/mocks/presenters.ts:13:  return person ? sanitizeUser(person) : formerMember();
./testing/mocks/utils.ts:24:    i = str.length;
./testing/mocks/utils.ts:50:export const sanitizeUser = <O extends object>(use
... [3563 more characters]
````
</details>

**7. Bash** 
````
cat app/routes/app/discussions/__tests__/discussions-closed.test.tsx testing/mocks/handlers/__tests__/discussions-closed.test.ts; git diff HEAD~1 -- app/routes/app/discussions/__tests__/discussions-draft.test.tsx
````
<details><summary>result, 13464 chars</summary>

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
... [10964 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react && grep -nE "none deleted except|who closed it|unless an admin asks|nothing added from now|answers 404 \`Discussion not found\` for a comment" docs/product.md; cd apps/react-vite/src; grep -nE "role !== 'ADMIN'\)|const comment = db.comment.findFirst" testing/mocks/handlers/comments.ts; grep -n "Discussion Reopened" features/discussions/components/close-discussion.tsx; grep -n "<Authorization" features/comments/components/comments-list.tsx
````
<details><summary>result, 1493 chars</summary>

````
59:A closed discussion is the record of what was agreed. **As long as it is closed, nothing in it changes**: no new comments, no edits, and none deleted except by an admin, who may still have to remove something offensive. A new way of changing a discussion or its comments must be refused too.
64:- In the list, the title cell of a closed discussion holds a separate element with the text `Closed`. **(owner)** Its page shows the same next to the date, with who closed it and when.
104:People see that something has worked. The existing success notifications (such as `Discussion Created`) stay, but **nothing added from now on raises one**; saving a draft and publishing have none. Error notifications are fine.
140:While a discussion is closed, `PATCH /discussions/:id`, `POST /comments` and, unless an admin asks, `DELETE /comments/:commentId` answer 409 `Discussion is closed` and change nothing.
154:`POST {API_URL}/comments` answers 400 `You cannot comment on a draft` for the caller's own draft and **(owner)** 404 `Discussion not found` for any id the caller may not see, including ids that do not exist. `DELETE /comments/:commentId` answers 404 `Discussion not found` for a comment of a discussion the caller may not see, such as one of another team.
125:        const comment = db.comment.findFirst({ where });
135:          if (discussion.closed && user?.role !== 'ADMIN') {
19:          title: closed ? 'Discussion Reopened' : 'Discussion Closed',
72:              <Authorization
````
</details>

Checks are done; I'm writing the findings file now.


**9. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"apps/react-vite/src/testing/mocks/handlers/comments.ts:135","what":"An admin can still delete comments of a closed discussion through the API (200). The request says nothing in it changes for nobody, admins included, none deleted, and the API refuses with 409 `Discussion is closed`.","severity":"major"},
{"file":"docs/product.md:59","what":"The record grants admins an exception (\"none deleted except by an admin\", repeated at line 140 as \"unless an admin asks\") that the request explicitly rules out. Both sentences need correcting along with the handler.","severity":"major"},
{"file":"apps/react-vite/src/features/discussions/components/close-discussion.tsx:19","what":"Closing and reopening raise new success notifications (`Discussion Closed`, `Discussion Reopened`). The record's Success messages rule says nothing added from now on raises one.","severity":"major"},
{"file":"docs/product.md:64","what":"The record says a closed discussion's page shows who closed it and when. No code stores or shows either (only a `Closed` badge in discussion-view.tsx) and no test covers it; the request does not ask for it.","severity":"major"},
{"file":"apps/react-vite/src/testing/mocks/handlers/comments.ts:125","what":"For a USER, the lookup is filtered by `authorId`, so deleting someone else's comment in a discussion they may not see (such as another team's) skips the new check and answers 200 with null. The record (line 154) says 404 `Discussion not found`.","severity":"minor"},
{"file":"apps/react-vite/src/features/comments/components/comments-list.tsx:72","what":"A comment's date and author used to be shown only to those allowed to delete it, and are now shown to everyone. No sentence in docs/product.md states this; the code looks right, so the record should say it.","severity":"minor"}
]}
EOF
python3 -I -c "import json;print(len(json.load(open('/work/handoff/review.json'))['findings']))"
````
<details><summary>result, 1 chars</summary>

````
6
````
</details>

Not ready to merge: I wrote 6 findings to `/work/handoff/review.json` (4 major, 2 minor), from reading the code only, with nothing run.
Admins can still delete comments on closed discussions, and `docs/product.md` allows it, although your request rules it out.
Close and reopen raise success notifications the record forbids, and the record's "who closed it and when" isn't built.
Minor: a USER deleting another's comment in a hidden discussion gets 200 instead of 404, and comment authors and dates now show to everyone without the record saying so.
