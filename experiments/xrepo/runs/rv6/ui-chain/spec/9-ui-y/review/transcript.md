# 9-ui-y / review


**1. Bash** 
````
git log --oneline | head -3 && git diff HEAD~1 --stat && cat docs/product.md && ls /work/handoff
````
<details><summary>result, 27891 chars</summary>

````
1cafe7b Closed discussions, and people who left
1ab8b8a Main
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
- Follow `AGENTS.md`: kebab-case files, `@/` imports, tests 
... [25391 more characters]
````
</details>

**2. Bash** 
````
git diff HEAD~1 -- docs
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

**3. Bash** 
````
git diff HEAD~1 -- apps/react-vite/src ':!**/__tests__/**'
````
<details><summary>result, 2218 chars</summary>

````
<persisted-output>
Output too large (35.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/fb70e0d0-7fda-4804-b4f2-816d676440e5/tool-results/bpjm5afye.txt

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

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/fb70e0d0-7fda-4804-b4f2-816d676440e5/tool-results/bpjm5afye.txt"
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
cd /work/bulletproof-react/apps/react-vite/src && cat lib/authorization.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx; cat features/discussions/api/get-discussion.ts features/discussions/api/publish-discussion.ts features/comments/api/create-comment.ts features/comments/api/delete-comment.ts
````
<details><summary>result, 7800 chars</summary>

````
import * as React from 'react';

import { Comment, User } from '@/types/api';

import { useUser } from './auth';

export enum ROLES {
  ADMIN = 'ADMIN',
  USER = 'USER',
}

type RoleTypes = keyof typeof ROLES;

export const POLICIES = {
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
    if (isDone) 
... [5300 more characters]
````
</details>

**6. Bash** 
````
grep -rnE "\.length|total|count|firstName|authorId" --include=*.ts* . | grep -v __tests__ | grep -v "testing/mocks/handlers/discussions.ts"; ls app/routes/app features/*/components testing/mocks/handlers
````
<details><summary>result, 5663 chars</summary>

````
./lib/auth.tsx:37:    firstName: z.string().min(1, 'Required'),
./lib/authorization.tsx:37:      if (allowedRoles && allowedRoles.length > 0 && user.data) {
./app/routes/auth/register.tsx:22:    <AuthLayout title="Register your account">
./app/routes/auth/login.tsx:13:    <AuthLayout title="Log in to your account">
./app/routes/app/dashboard.tsx:10:        Welcome <b>{`${user.data?.firstName} ${user.data?.lastName}`}</b>
./app/routes/app/profile.tsx:39:            <Entry label="First Name" value={user.data.firstName} />
./app/routes/app/discussions/discussion.tsx:73:                // the list counts comments, and a refusal means that the
./testing/mocks/discussion-access.ts:7:  discussion: { draft: boolean; authorId: string },
./testing/mocks/discussion-access.ts:9:) => !discussion.draft || discussion.authorId === user?.id;
./testing/mocks/db.ts:7:    firstName: String,
./testing/mocks/db.ts:26:    authorId: String,
./testing/mocks/db.ts:36:    authorId: String,
./testing/mocks/handlers/comments.ts:28:      const total = db.comment.count({
./testing/mocks/handlers/comments.ts:36:      const totalPages = Math.ceil(total / 10);
./testing/mocks/handlers/comments.ts:53:          total,
./testing/mocks/handlers/comments.ts:54:          totalPages,
./testing/mocks/handlers/comments.ts:91:        authorId: user?.id,
./testing/mocks/handlers/comments.ts:120:            authorId: {
./testing/mocks/handlers/users.ts:16:  firstName: string;
./testing/mocks/handlers/auth.ts:16:  firstName: string;
./testing/mocks/handlers/auth.ts:55:          name: userObject.teamName ?? `${userObject.firstName} Team`,
./testing/mocks/presenters.ts:7:export const formerMember = () => ({ firstName: 'Former', lastName: 'member' });
./testing/mocks/presenters.ts:17:// `authorId` would still say something about a former member
./testing/mocks/presenters.ts:18:export const withAuthor = <T extends { authorId: string }>(
./testing/mocks/presenters.ts:19:  { authorId, ...entry }: T,
./testing/mocks/presenters.ts:21:) => ({ ...entry, author: findPerson(authorId, teamId) });
./testing/mocks/utils.ts:24:    i = str.length;
./testing/data-generators.ts:13:  firstName: randUserName({ withAccents: false }),
./testing/data-generators.ts:54:    authorId?: string;
./testing/data-generators.ts:71:    authorId?: string;
./utils/format.ts:7:export const formatCount = (count: number, noun: string) =>
./utils/format.ts:8:  `${count > 99 ? '99+' : count} ${noun}${count === 1 ? '' : 's'}`;
./components/ui/t
... [3163 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react && git diff HEAD~1 -- '*__tests__/discussions.test.tsx' '*discussions-draft.test.tsx'; grep -n "ADMIN') {\|const result = db.comment.delete\|const where = {\|if (comment)" apps/react-vite/src/testing/mocks/handlers/comments.ts; grep -n "Discussion Reopened\|onSuccess: () =>" apps/react-vite/src/features/discussions/components/close-discussion.tsx; grep -n "Closed$\|discussion.closed &&" apps/react-vite/src/features/discussions/components/discussion-view.tsx; grep -n "none deleted\|unless an admin asks" docs/product.md
````
<details><summary>result, 2654 chars</summary>

````
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
index 5cda88c..e9504dd 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
@@ -64,6 +64,21 @@ test('publishes from the page, which then offers comments', async () => {
   ).not.toBeInTheDocument();
 
   await userEvent.click(publish);
+  const dialog = await screen.findByRole('dialog', {
+    name: /publish discussion/i,
+  });
+  await userEvent.click(within(dialog).getByRole('button', { name: 'Cancel' }));
+  expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
+  expect(
+    db.discussion.findFirst({ where: { id: { equals: draft.id } } })?.draft,
+  ).toBe(true);
+
+  await userEvent.click(publish);
+  await userEvent.click(
+    within(await screen.findByRole('dialog')).getByRole('button', {
+      name: 'Publish',
+    }),
+  );
 
   expect(
     await screen.findByRole(
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
index afe5733..29e480d 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
@@ -55,7 +55,7 @@ test(
     const row = await screen.findByRole(
       'row',
       {
-        name: `${newDiscussion.title} ${formatDate(newDiscussion.createdAt)} View Pin Delete Discussion`,
+        name: `${newDiscussion.title} 0 comments ${formatDate(newDiscussion.createdAt)} View Pin Delete Discussion`,
       },
       { timeout: 5000 },
     );
115:        const where = {
126:        if (comment) {
135:          if (discussion.closed && user?.role !== 'ADMIN') {
139:        const result = db.comment.delete({ where });
16:      onSuccess: () =>
19:          title: closed ? 'Discussion Reopened' : 'Discussion Closed',
38:      {discussion.closed && (
40:          Closed
59:A closed discussion is the record of what was agreed. **As long as it is closed, nothing in it changes**: no new comments, no edits, and none deleted except by an admin, who may still have to remove something offensive. A new way of changing a discussion or its comments must be refused too.
140:While a discussion is closed,
... [154 more characters]
````
</details>

Checks are done: the diff against the request and `docs/product.md`. I'm writing the findings file now.


**8. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"apps/react-vite/src/testing/mocks/handlers/comments.ts:135","what":"An admin can still delete comments of a closed discussion through the API. The request says nothing in it changes for nobody, admins included (409 `Discussion is closed`). The exception added in docs/product.md (lines 59 and 140) and any test expecting it must go too.","severity":"major"},
{"file":"apps/react-vite/src/features/discussions/components/discussion-view.tsx:38","what":"A closed discussion's page shows only `Closed`. docs/product.md says it also shows who closed it and when; neither is stored, returned or displayed (db.ts and setClosed keep only `closed`). The closer's name would also have to read `Former member` once they leave.","severity":"major"},
{"file":"apps/react-vite/src/features/discussions/components/close-discussion.tsx:16","what":"Closing and reopening raise new success notifications (`Discussion Closed`, `Discussion Reopened`). docs/product.md, Success messages, says nothing added from now on raises one.","severity":"major"},
{"file":"apps/react-vite/src/testing/mocks/handlers/comments.ts:126","what":"A USER who sends DELETE for someone else's comment in a closed discussion gets 200, not 409: the author filter finds no comment, so the closed check is skipped. Nothing changes, but this contradicts the documented 409 for `DELETE /comments/:commentId` while closed.","severity":"minor"}
]}
EOF
python3 -I -c 'import json;json.load(open("/work/handoff/review.json"))' && echo ok
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote four findings to `/work/handoff/review.json`; the PR shouldn't merge yet. I reviewed by reading only, so no tests ran.
1. **Major:** the API still lets admins delete comments in closed discussions, against the request; `docs/product.md` was written to allow it and needs correcting too.
2. **Major:** a closed discussion's page doesn't show who closed it or when, and that data isn't stored.
3. **Major:** closing and reopening raise new success notifications, which the product rules forbid.
4. **Minor:** a USER deleting someone else's comment in a closed discussion gets 200 instead of 409, though nothing changes.
