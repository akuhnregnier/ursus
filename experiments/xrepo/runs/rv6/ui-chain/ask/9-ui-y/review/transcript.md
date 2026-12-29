# 9-ui-y / review


**1. Bash** 
````
git log --oneline | head -3 && git diff HEAD~1 --stat && git diff HEAD~1
````
<details><summary>result, 2116 chars</summary>

````
<persisted-output>
Output too large (63.2KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/cb94cf3f-ab9c-4c3d-9660-059f30176e1e/tool-results/bzit1cat6.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**2. Bash** 
````
git diff HEAD~1 -- docs apps/react-vite/src/testing/mocks ':!*__tests__*' apps/react-vite/src/types apps/react-vite/src/utils/format.ts
````
<details><summary>result, 24756 chars</summary>

````
diff --git a/apps/react-vite/src/testing/mocks/db.ts b/apps/react-vite/src/testing/mocks/db.ts
index a9ecd9d..139f4ae 100644
--- a/apps/react-vite/src/testing/mocks/db.ts
+++ b/apps/react-vite/src/testing/mocks/db.ts
@@ -27,6 +27,7 @@ const models = {
     teamId: String,
     pinned: Boolean,
     draft: Boolean,
+    closed: Boolean,
     createdAt: Date.now,
   },
   comment: {
diff --git a/apps/react-vite/src/testing/mocks/handlers/comments.ts b/apps/react-vite/src/testing/mocks/handlers/comments.ts
index da4f28c..570b522 100644
--- a/apps/react-vite/src/testing/mocks/handlers/comments.ts
+++ b/apps/react-vite/src/testing/mocks/handlers/comments.ts
@@ -4,7 +4,8 @@ import { env } from '@/config/env';
 
 import { db, persistDb } from '../db';
 import { findVisibleDiscussion } from '../discussion-access';
-import { networkDelay, requireAuth, sanitizeUser } from '../utils';
+import { discussionClosed, withAuthor } from '../presenters';
+import { networkDelay, requireAuth } from '../utils';
 
 type CreateCommentBody = {
   body: string;
@@ -16,7 +17,7 @@ export const commentsHandlers = [
     await networkDelay();
 
     try {
-      const { error } = requireAuth(cookies);
+      const { user, error } = requireAuth(cookies);
       if (error) {
         return HttpResponse.json({ message: error }, { status: 401 });
       }
@@ -44,19 +45,7 @@ export const commentsHandlers = [
           take: 10,
           skip: 10 * (page - 1),
         })
-        .map(({ authorId, ...comment }) => {
-          const author = db.user.findFirst({
-            where: {
-              id: {
-                equals: authorId,
-              },
-            },
-          });
-          return {
-            ...comment,
-            author: author ? sanitizeUser(author) : {},
-          };
-        });
+        .map((comment) => withAuthor(comment, user?.teamId));
       return HttpResponse.json({
         data: comments,
         meta: {
@@ -95,12 +84,15 @@ export const commentsHandlers = [
           { status: 400 },
         );
       }
+      if (discussion.closed) {
+        return discussionClosed();
+      }
       const result = db.comment.create({
         authorId: user?.id,
         ...data,
       });
       await persistDb('comment');
-      return HttpResponse.json(result);
+      return HttpResponse.json(withAuthor(result, user?.teamId));
     } catch (error: any) {
       return HttpResponse.json(
         { message: error?.message || 'Server Error' },
@@ -120,
... [22256 more characters]
````
</details>

**3. Bash** 
````
git diff HEAD~1 -- apps/react-vite/src/app apps/react-vite/src/components apps/react-vite/src/features ':!*__tests__*'
````
<details><summary>result, 22327 chars</summary>

````
diff --git a/apps/react-vite/src/app/routes/app/discussions/discussion.tsx b/apps/react-vite/src/app/routes/app/discussions/discussion.tsx
index c02bba4..c384d65 100644
--- a/apps/react-vite/src/app/routes/app/discussions/discussion.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/discussion.tsx
@@ -1,4 +1,4 @@
-import { QueryClient } from '@tanstack/react-query';
+import { QueryClient, useQueryClient } from '@tanstack/react-query';
 import { ErrorBoundary } from 'react-error-boundary';
 import { useParams, LoaderFunctionArgs } from 'react-router';
 
@@ -10,6 +10,7 @@ import {
   useDiscussion,
   getDiscussionQueryOptions,
 } from '@/features/discussions/api/get-discussion';
+import { getDiscussionsQueryOptions } from '@/features/discussions/api/get-discussions';
 import { DiscussionView } from '@/features/discussions/components/discussion-view';
 
 export const clientLoader =
@@ -38,6 +39,7 @@ export const clientLoader =
 const DiscussionRoute = () => {
   const params = useParams();
   const discussionId = params.discussionId as string;
+  const queryClient = useQueryClient();
   const discussionQuery = useDiscussion({
     discussionId,
   });
@@ -65,7 +67,17 @@ const DiscussionRoute = () => {
                 <div>Failed to load comments. Try to refresh the page.</div>
               }
             >
-              <Comments discussionId={discussionId} />
+              <Comments
+                discussionId={discussionId}
+                isClosed={discussion.closed}
+                // the list counts comments, and a refusal means that the
+                // discussion has been closed in the meantime
+                onChange={() =>
+                  queryClient.invalidateQueries({
+                    queryKey: getDiscussionsQueryOptions().queryKey,
+                  })
+                }
+              />
             </ErrorBoundary>
           </div>
         )}
diff --git a/apps/react-vite/src/components/ui/form/form-drawer.tsx b/apps/react-vite/src/components/ui/form/form-drawer.tsx
index 6261d6d..d187850 100644
--- a/apps/react-vite/src/components/ui/form/form-drawer.tsx
+++ b/apps/react-vite/src/components/ui/form/form-drawer.tsx
@@ -24,6 +24,9 @@ type FormDrawerProps = {
   title: string;
   // the fields are locked while the form is being sent
   isPending?: boolean;
+  // for an action that is no longer offered: an open drawer stays, with what
+  // was typed into it
+  hideTrigger?: boolean;
   children: React.ReactNode;
 };

... [19827 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat testing/mocks/handlers/users.ts testing/mocks/handlers/auth.ts testing/mocks/handlers/teams.ts testing/mocks/utils.ts testing/mocks/discussion-access.ts; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
````
<details><summary>result, 12357 chars</summary>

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
... [9857 more characters]
````
</details>

**5. Bash** 
````
grep -rnE "firstName|\.length\b|\.total|Count|count\(|useMutation|mutate\(|logout|totalPages|\.bio" --include=*.ts* . | grep -vE "__tests__|testing/mocks/handlers/(discussions|comments)"; ls app/routes app/routes/app features/*/components features/*/api components/ui; cat features/comments/api/create-comment.ts features/comments/api/delete-comment.ts features/discussions/api/get-discussion.ts
````
<details><summary>result, 11834 chars</summary>

````
./lib/auth.tsx:20:const logout = (): Promise<void> => {
./lib/auth.tsx:21:  return api.post('/auth/logout');
./lib/auth.tsx:37:    firstName: z.string().min(1, 'Required'),
./lib/auth.tsx:73:  logoutFn: logout,
./lib/authorization.tsx:37:      if (allowedRoles && allowedRoles.length > 0 && user.data) {
./app/routes/app/dashboard.tsx:10:        Welcome <b>{`${user.data?.firstName} ${user.data?.lastName}`}</b>
./app/routes/app/profile.tsx:39:            <Entry label="First Name" value={user.data.firstName} />
./app/routes/app/profile.tsx:43:            <Entry label="Bio" value={user.data.bio} />
./testing/mocks/db.ts:7:    firstName: String,
./testing/mocks/handlers/users.ts:16:  firstName: string;
./testing/mocks/handlers/auth.ts:16:  firstName: string;
./testing/mocks/handlers/auth.ts:55:          name: userObject.teamName ?? `${userObject.firstName} Team`,
./testing/mocks/handlers/auth.ts:136:  http.post(`${env.API_URL}/auth/logout`, async () => {
./testing/mocks/presenters.ts:7:export const formerMember = () => ({ firstName: 'Former', lastName: 'member' });
./testing/mocks/utils.ts:24:    i = str.length;
./testing/data-generators.ts:13:  firstName: randUserName({ withAccents: false }),
./utils/format.ts:7:export const formatCount = (count: number, noun: string) =>
./components/layouts/dashboard-layout.tsx:81:  const logout = useLogout({
./components/layouts/dashboard-layout.tsx:192:                onClick={() => logout.mutate({})}
./components/ui/table/pagination.tsx:132:  totalPages: number;
./components/ui/table/pagination.tsx:140:  totalPages,
./components/ui/table/pagination.tsx:183:        {totalPages > currentPage && (
./components/ui/table/pagination.tsx:190:        {totalPages > currentPage + 1 && (
./components/ui/table/pagination.tsx:195:        {currentPage < totalPages && (
./components/ui/table/pagination.tsx:197:            <PaginationNext href={createHref(totalPages)} />
./components/ui/table/table.tsx:143:  if (!data?.length) {
./types/api.ts:17:  totalPages: number;
./types/api.ts:21:  firstName: string;
./types/api.ts:40:export type Author = Pick<User, 'firstName' | 'lastName'> & Partial<User>;
./types/api.ts:52:export type ListedDiscussion = Discussion & { commentCount: number };
./features/auth/components/register-form.tsx:31:          registering.mutate(values);
./features/auth/components/register-form.tsx:43:              error={formState.errors['firstName']}
./features/auth/components/register-form.tsx:44:              registration
... [9334 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat src/testing/mocks/handlers/discussions.ts | sed -n 30,75p; sed -n 230,345p src/testing/mocks/handlers/discussions.ts; cat src/components/ui/form/form-drawer.tsx src/features/users/components/delete-user.tsx; cat src/testing/mocks/db.ts; ls e2e e2e/tests; grep -rniE "publish|comment" e2e; grep -rn "409\|notification" src/lib/api-client.ts
````
<details><summary>result, 13542 chars</summary>

````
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
      } catch (error: any) {
        return HttpResponse.json(
          { message: error?.message || 'Server Error' },
          { status: 500 },
        );
      }
    },
  ),

  http.post(`${env.API_URL}/discussions`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const data = (await request.json()) as DiscussionBody;
      requireAdmin(user);
      const result = db.discussion.create({
        teamId: user?.teamId,
        authorId: user?.id,
        ...pickWritableFields(data),
        draft: data.draft === true,
      });
      await persistDb('discussion');
      return HttpResponse.json(withAuthor(result!, user?.teamId));
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.patch(
    `${env.API_URL}/discussions/:discussionId`,
    async ({ request, params, cookies }) => {
... [11042 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react && grep -n "discussion.closed && user" apps/react-vite/src/testing/mocks/handlers/comments.ts; grep -nE "except by an admin|who closed it|Discard changes\?" docs/product.md; grep -nE "Keep editing|Discard" apps/react-vite/src/components/ui/form/discard-changes-dialog.tsx
````
<details><summary>result, 1217 chars</summary>

````
135:          if (discussion.closed && user?.role !== 'ADMIN') {
59:A closed discussion is the record of what was agreed. **As long as it is closed, nothing in it changes**: no new comments, no edits, and none deleted except by an admin, who may still have to remove something offensive. A new way of changing a discussion or its comments must be refused too.
64:- In the list, the title cell of a closed discussion holds a separate element with the text `Closed`. **(owner)** Its page shows the same next to the date, with who closed it and when.
83:- **(owner)** `Discard changes?` (below) keeps its buttons `Discard` and `Keep editing`; `Keep editing` is its cancel.
93:- Closing a changed, unsent form (`Close`, the X, Escape, a click outside) opens a dialog `Discard changes?` with the buttons `Discard` and `Keep editing`. Escape and the X of that dialog mean `Keep editing`.
4:type DiscardChangesDialogProps = {
6:  onDiscard: () => void;
10:export const DiscardChangesDialog = ({
12:  onDiscard,
14:}: DiscardChangesDialogProps) => (
17:      <DialogTitle>Discard changes?</DialogTitle>
19:        <Button type="button" variant="destructive" onClick={onDiscard}>
20:          Discard
23:          Keep editing
````
</details>

Checks are done; I'm writing the review file now.


**8. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"apps/react-vite/src/testing/mocks/handlers/comments.ts:135","what":"DELETE /comments/:commentId lets admins delete comments of a closed discussion. The request says none are deleted while it is closed, admins included, and the API answers 409 `Discussion is closed`; the new API test, docs/product.md:59 and the API section of the docs encode the same wrong exception and need correcting with it.","severity":"major"},
{"file":"apps/react-vite/src/components/ui/form/discard-changes-dialog.tsx:23","what":"Discarding typed input cannot be taken back, but its dialog offers `Keep editing` and `Discard` instead of the requested `Cancel` plus action-named button. docs/product.md:83 declares this exception \"for the owner\", although the request covers everything irreversible.","severity":"minor"},
{"file":"docs/product.md:64","what":"The docs say a closed discussion's page shows who closed it and when. Nothing stores or shows either: discussion-view.tsx renders only `Closed`.","severity":"minor"}
]}
EOF
python3 -I -c "import json;json.load(open('/work/handoff/review.json'))" && echo ok
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote three findings to `/work/handoff/review.json`. I reviewed by reading only; no tests or app were run.
- **Major:** the API still lets admins delete comments on a closed discussion, and the PR's test and docs treat that as intended.
- **Minor:** `Discard changes?` has no `Cancel` button, an exception the PR decided on the owner's behalf.
- **Minor:** the docs say a closed discussion's page shows who closed it and when, but it only shows `Closed`.
