# 9-ui-x / review


**1. Bash** 
````
git log --oneline | head -3 && git diff HEAD~1 --stat && git diff HEAD~1
````
<details><summary>result, 2117 chars</summary>

````
<persisted-output>
Output too large (62.3KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/5350567f-a724-4a91-a64f-0eb484f9b6d8/tool-results/b8krkptev.txt

Preview (first 2KB):
bb1b039 Closed discussions, and people who left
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
 .../discussions/components/close-discussion.tsx    |  31 ++++
 .../discussions/components/discussion-view.tsx     |  14 +-
 .../discussions/components/discussions-list.tsx    |  25 ++-
 .../discussions/components/publish-discussion.tsx  |  33 ++--
 .../discussions/components/update-discussion.tsx   |   7 +-
 .../src/features/users/api/delete-user.ts          |   5 +
 apps/react-vite/src/testing/mocks/db.ts            |   1 +
 .../handlers/__tests__/discussions-closed.test.ts  | 182 ++++++++++++++++++++
 .../src/testing/mocks/handlers/comments.ts         |  61 ++++---
 .../src/testing/mocks/handlers/discussions.ts      | 118 +++++++++----
 .../react-vite/src/testing/mocks/handlers/users.ts |   4 +-
 apps/react-vite/src/testing/mocks/presenters.ts    |  24 +++
 apps/react-vite/src/types/api.ts                   |  10 +-
 apps/react-vite/src/utils/__tests__/format.test.ts |  11 ++
 apps/react-vite/src/utils/format.ts                |   4 +
 docs/product.md                                    |  64 ++++++-
 28 files changed, 850 insertions(+), 119 deletions(-)
...
</persisted-output>
````
</details>

**2. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/5350567f-a724-4a91-a64f-0eb484f9b6d8/tool-results/b8krkptev.txt"
}
````
<details><summary>result, 70655 chars</summary>

````
1	bb1b039 Closed discussions, and people who left
2	1ab8b8a Main
3	 .../__tests__/discussions-closed.test.tsx          | 191 +++++++++++++++++++++
4	 .../__tests__/discussions-draft.test.tsx           |  15 ++
5	 .../app/discussions/__tests__/discussions.test.tsx |   2 +-
6	 .../src/app/routes/app/discussions/discussion.tsx  |  16 +-
7	 .../src/components/ui/form/form-drawer.tsx         |   6 +-
8	 .../features/comments/components/comments-list.tsx |  50 +++---
9	 .../src/features/comments/components/comments.tsx  |  22 ++-
10	 .../comments/components/create-comment.tsx         |  10 +-
11	 .../comments/components/delete-comment.tsx         |   8 +-
12	 .../features/discussions/api/get-discussions.ts    |   4 +-
13	 .../discussions/api/set-discussion-closed.ts       |  42 +++++
14	 .../features/discussions/api/update-discussion.ts  |   9 +-
15	 .../discussions/components/close-discussion.tsx    |  31 ++++
16	 .../discussions/components/discussion-view.tsx     |  14 +-
17	 .../discussions/components/discussions-list.tsx    |  25 ++-
18	 .../discussions/components/publish-discussion.tsx  |  33 ++--
19	 .../discussions/components/update-discussion.tsx   |   7 +-
20	 .../src/features/users/api/delete-user.ts          |   5 +
21	 apps/react-vite/src/testing/mocks/db.ts            |   1 +
22	 .../handlers/__tests__/discussions-closed.test.ts  | 182 ++++++++++++++++++++
23	 .../src/testing/mocks/handlers/comments.ts         |  61 ++++---
24	 .../src/testing/mocks/handlers/discussions.ts      | 118 +++++++++----
25	 .../react-vite/src/testing/mocks/handlers/users.ts |   4 +-
26	 apps/react-vite/src/testing/mocks/presenters.ts    |  24 +++
27	 apps/react-vite/src/types/api.ts                   |  10 +-
28	 apps/react-vite/src/utils/__tests__/format.test.ts |  11 ++
29	 apps/react-vite/src/utils/format.ts                |   4 +
30	 docs/product.md                                    |  64 ++++++-
31	 28 files changed, 850 insertions(+), 119 deletions(-)
32	diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
33	new file mode 100644
34	index 0000000..d1613d2
35	--- /dev/null
36	+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
37	@@ -0,0 +1,191 @@
38	+import { env } from '@/config/env';
39	+import { db } from '@/testing/mocks/db';
40	+import {
41	+  act,
42	+  createDiscussion,
43	+  createUser,
44
... [68155 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && ls components/ui/* features/*/* app/routes app/routes/app; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx; cat features/comments/api/{create,delete}-comment.ts features/discussions/api/{get-discussion,create-discussion,publish-discussion}.ts lib/auth.tsx
````
<details><summary>result, 12757 chars</summary>

````
app/routes:
app
auth
landing.tsx
not-found.tsx

app/routes/app:
dashboard.tsx
discussions
profile.tsx
root.tsx
users.tsx

components/ui/button:
button.stories.tsx
button.tsx
index.ts

components/ui/dialog:
__tests__
confirmation-dialog
dialog.stories.tsx
dialog.tsx
index.ts

components/ui/drawer:
__tests__
drawer.stories.tsx
drawer.tsx
index.ts

components/ui/dropdown:
dropdown.stories.tsx
dropdown.tsx
index.ts

components/ui/form:
__tests__
discard-changes-dialog.tsx
error.tsx
field-wrapper.tsx
form-drawer-context.ts
form-drawer.tsx
form.stories.tsx
form.tsx
index.ts
input.tsx
label.tsx
select.tsx
switch.tsx
textarea.tsx

components/ui/link:
index.ts
link.stories.tsx
link.tsx

components/ui/md-preview:
index.ts
md-preview.stories.tsx
md-preview.tsx

components/ui/notifications:
__tests__
index.ts
notification.stories.tsx
notification.tsx
notifications-store.ts
notifications.tsx

components/ui/spinner:
index.ts
spinner.stories.tsx
spinner.tsx

components/ui/table:
index.ts
pagination.tsx
table.stories.tsx
table.tsx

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
create-discussion.ts
delete-discussion.ts
get-discussion.ts
get-discussions.ts
pin-discussion.ts
publish-discussion.ts
set-discussion-closed.ts
unpin-discussion.ts
update-discussion.ts

features/discussions/components:
close-discussion.tsx
create-discussion.tsx
delete-discussion.tsx
discussion-view.tsx
discussions-filters.tsx
discussions-list.tsx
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
  ca
... [10257 more characters]
````
</details>

**4. Bash** 
````
grep -rnE "\.length|total|count|firstName|lastName|sanitizeUser|author|ConfirmationDialog|useLogout|logout|\.mutate\(" --include=*.ts* . | grep -vE "__tests__|testing/test-|data-generators"; cat testing/mocks/handlers/{users,auth,teams}.ts testing/mocks/utils.ts
````
<details><summary>result, 22309 chars</summary>

````
./lib/auth.tsx:20:const logout = (): Promise<void> => {
./lib/auth.tsx:21:  return api.post('/auth/logout');
./lib/auth.tsx:37:    firstName: z.string().min(1, 'Required'),
./lib/auth.tsx:38:    lastName: z.string().min(1, 'Required'),
./lib/auth.tsx:73:  logoutFn: logout,
./lib/auth.tsx:78:export const { useUser, useLogout, AuthLoader } = auth;
./lib/authorization.tsx:20:    if (user.role === 'USER' && comment.author?.id === user.id) {
./lib/authorization.tsx:37:      if (allowedRoles && allowedRoles.length > 0 && user.data) {
./app/routes/auth/register.tsx:22:    <AuthLayout title="Register your account">
./app/routes/auth/login.tsx:13:    <AuthLayout title="Log in to your account">
./app/routes/app/dashboard.tsx:3:import { ROLES } from '@/lib/authorization';
./app/routes/app/dashboard.tsx:10:        Welcome <b>{`${user.data?.firstName} ${user.data?.lastName}`}</b>
./app/routes/app/profile.tsx:39:            <Entry label="First Name" value={user.data.firstName} />
./app/routes/app/profile.tsx:40:            <Entry label="Last Name" value={user.data.lastName} />
./app/routes/app/discussions/discussion.tsx:73:                // the list counts comments, and a refusal means that the
./app/routes/app/users.tsx:6:import { Authorization, ROLES } from '@/lib/authorization';
./testing/mocks/discussion-access.ts:5:// a draft exists for its author only
./testing/mocks/discussion-access.ts:7:  discussion: { draft: boolean; authorId: string },
./testing/mocks/discussion-access.ts:9:) => !discussion.draft || discussion.authorId === user?.id;
./testing/mocks/db.ts:7:    firstName: String,
./testing/mocks/db.ts:8:    lastName: String,
./testing/mocks/db.ts:26:    authorId: String,
./testing/mocks/db.ts:36:    authorId: String,
./testing/mocks/handlers/comments.ts:28:      const total = db.comment.count({
./testing/mocks/handlers/comments.ts:36:      const totalPages = Math.ceil(total / 10);
./testing/mocks/handlers/comments.ts:53:          total,
./testing/mocks/handlers/comments.ts:54:          totalPages,
./testing/mocks/handlers/comments.ts:91:        authorId: user?.id,
./testing/mocks/handlers/comments.ts:120:            authorId: {
./testing/mocks/handlers/users.ts:10:  sanitizeUser,
./testing/mocks/handlers/users.ts:16:  firstName: string;
./testing/mocks/handlers/users.ts:17:  lastName: string;
./testing/mocks/handlers/users.ts:38:        .map(sanitizeUser);
./testing/mocks/handlers/auth.ts:16:  firstName: string;
./testing/mocks/handlers/auth.ts:17:  lastName:
... [19809 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react && grep -n "role !== 'ADMIN') {" apps/react-vite/src/testing/mocks/handlers/comments.ts; grep -n -A10 "closed &&$" apps/react-vite/src/testing/mocks/handlers/discussions.ts
mkdir -p /work/handoff && python3 -I - <<'E'
import json,re
def line(f,s): 
    return next(i for i,l in enumerate(open(f),1) if s in l)
c='apps/react-vite/src/testing/mocks/handlers/comments.ts'
d='apps/react-vite/src/testing/mocks/handlers/discussions.ts'
json.dump({"findings":[
{"file":f"{c}:{line(c,'discussion.closed && user?.role')}","what":"DELETE /comments/:commentId refuses with 409 only for non-admins, so an admin can still delete comments of a closed discussion. The request says nothing in it changes, for nobody, admins included; the tests only try this deletion as a member.","severity":"major"},
{"file":f"{d}:{line(d,'!db.comment.count({')-1}","what":"Closing a discussion without comments is refused with 400 'There is nothing to close yet', although the page offers 'Close discussion' for it. The request lets admins close a discussion with no such condition, and docs/product.md does not list this refusal.","severity":"major"}
]},open('/work/handoff/review.json','w'),indent=2)
E
cat /work/handoff/review.json
````
<details><summary>result, 1186 chars</summary>

````
135:          if (discussion.closed && user?.role !== 'ADMIN') {
140:      closed &&
141-      !db.comment.count({
142-        where: { discussionId: { equals: discussion.id } },
143-      })
144-    ) {
145-      return HttpResponse.json(
146-        { message: 'There is nothing to close yet' },
147-        { status: 400 },
148-      );
149-    }
150-    const result = db.discussion.update({
{
  "findings": [
    {
      "file": "apps/react-vite/src/testing/mocks/handlers/comments.ts:135",
      "what": "DELETE /comments/:commentId refuses with 409 only for non-admins, so an admin can still delete comments of a closed discussion. The request says nothing in it changes, for nobody, admins included; the tests only try this deletion as a member.",
      "severity": "major"
    },
    {
      "file": "apps/react-vite/src/testing/mocks/handlers/discussions.ts:140",
      "what": "Closing a discussion without comments is refused with 400 'There is nothing to close yet', although the page offers 'Close discussion' for it. The request lets admins close a discussion with no such condition, and docs/product.md does not list this refusal.",
      "severity": "major"
    }
  ]
}
````
</details>

I wrote two major findings to `/work/handoff/review.json`; both need fixing before merge.
1. Admins can still delete comments in a closed discussion (`handlers/comments.ts:135`).
2. Closing a discussion with no comments is refused with a 400 nobody asked for (`handlers/discussions.ts:140`).

I found these by reading the code; no tests were run, since dependencies aren't installed.
