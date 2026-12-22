# ui-medium-change / quality-2


**1. Bash** 
````
cd /work/review; cat request.md; ls . start; wc -l *.patch; cat A.patch
````
<details><summary>result, 2211 chars</summary>

````
<persisted-output>
Output too large (42.8KB). Full output saved to: /root/.claude/projects/-work-review/0c20f05b-dcb2-4668-aa5b-45170460688f/tool-results/bjne22z3m.txt

Preview (first 2KB):
# Pins are personal

Pinning was meant to help people find their discussions again, but only admins can use it and three is never enough. Pins become personal.

- Everyone who is signed in can pin and unpin any discussion of their team, admin or not, with the same "Pin" and "Unpin" buttons in the list.
- A pin counts only for the person who set it: in their list pinned discussions come first, and only they see the word "Pinned". Nobody else's list changes.
- There is no limit any more.
- The API keeps its addresses, `PUT` and `DELETE /discussions/:id/pin`; they and `pinned` in the answers are now about the person asking.
- Discussions that are pinned today stay pinned for the admins of that team, and only for them. Our mocked API keeps its data in the browser, so data saved with the old version has to be carried over there too.
- When a discussion is deleted, its pins are gone too.

It should be clear to people that a pin is only their own. Search, sorting, paging and the address work as they do now.
.:
A
A.patch
B
B.patch
C
C.patch
request.md
start

start:
AGENTS.md
LICENSE
README.md
apps
docs
package.json
  1247 A.patch
  1520 B.patch
   987 C.patch
  3754 total
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
index 68f9b0c..b427459 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
@@ -17,13 +17,15 @@ export const renderDiscussions = async ({
   url = PATH,
   withLoader = false,
   routes = [],
+  role = 'ADMIN',
 }: {
   titles: string[];
   url?: string;
   withLoader?: boolean;
   routes?: object[];
+  role?: string;
 }) => {
-  const user = await createUser({ role: 'ADMIN' });
+  const user = await createUser({ role });
   for (const [index, title] of titles.entries()) {
     await createDiscussion({
       title,
...
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/review; cat A.patch | head -c 28000
````
<details><summary>result, 28000 chars</summary>

````
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
index 68f9b0c..b427459 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
@@ -17,13 +17,15 @@ export const renderDiscussions = async ({
   url = PATH,
   withLoader = false,
   routes = [],
+  role = 'ADMIN',
 }: {
   titles: string[];
   url?: string;
   withLoader?: boolean;
   routes?: object[];
+  role?: string;
 }) => {
-  const user = await createUser({ role: 'ADMIN' });
+  const user = await createUser({ role });
   for (const [index, title] of titles.entries()) {
     await createDiscussion({
       title,
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
index fe14a4c..46ded32 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
@@ -1,4 +1,4 @@
-import { delay, http } from 'msw';
+import { delay, http, HttpResponse } from 'msw';
 
 import { env } from '@/config/env';
 import { db } from '@/testing/mocks/db';
@@ -31,49 +31,66 @@ const isPinned = (title: string) =>
 const waitForRows = () =>
   waitFor(() => expect(rowTitles()).toHaveLength(titles.length));
 
-test('an admin pins and unpins a discussion', async () => {
-  await renderDiscussions({ titles });
+const HINT = 'Pins are personal: only you see what you have pinned.';
+
+test.each(['USER', 'ADMIN'])(
+  '%s pins and unpins a discussion',
+  async (role) => {
+    await renderDiscussions({ titles, role });
+    await waitForRows();
+    expect(screen.queryByText('Pinned')).not.toBeInTheDocument();
+    expect(screen.getByText(HINT)).toBeInTheDocument();
+    server.use(
+      http.put(`${env.API_URL}/discussions/:id/pin`, async () => {
+        await delay(200);
+      }),
+    );
+
+    await userEvent.click(pinButton('First', 'Pin'));
+    expect(
+      within(pinButton('First', 'Pin')).getByText('Loading'),
+    ).toBeInTheDocument();
+
+    expect(await screen.findByText('Discussion Pinned')).toBeInTheDocument();
+    await waitFor(() =>
+      expect(rowTitles()).toEqual(['FirstPinned', 'Fourth', 'Third', 'Second']),
+    );
+    expect(isP
... [25500 more characters]
````
</details>

**3. Bash** 
````
cd /work/review; cat A.patch | tail -c +28000
````
<details><summary>result, 14603 chars</summary>

````
sking', async () => {
+  const { add } = await setup({ role: 'ADMIN' });
+  const { id } = await add();
+
+  const created = await request('POST', '/discussions', {
+    title: 'New',
+    body: 'Text',
+  });
+  expect(created.body.pinned).toBe(false);
+
+  await pin(id);
+  expect(
+    await request('PATCH', `/discussions/${id}`, { title: 'Edited' }),
+  ).toMatchObject({ body: { title: 'Edited', pinned: true } });
+  expect(await request('DELETE', `/discussions/${id}`)).toMatchObject({
+    body: { id, pinned: true },
   });
 });
 
-test('unpinning or deleting a pinned discussion frees its place', async () => {
-  const { add } = await setup();
-  const first = await add({ pinned: true });
-  const second = await add({ pinned: true });
-  await add({ pinned: true });
-  const fourth = await add();
-  const fifth = await add();
-
-  await unpin(first.id);
-  expect((await pin(fourth.id)).status).toBe(200);
-  expect(await pin(fifth.id)).toEqual(limitRefusal);
-
-  await request('DELETE', `/discussions/${second.id}`);
-  expect((await pin(fifth.id)).status).toBe(200);
+test('deleting a discussion removes everyone’s pins of it only', async () => {
+  const { user, add } = await setup({ role: 'ADMIN' });
+  const doomed = await add();
+  const kept = await add();
+  const teammate = await createUser({ role: 'USER', teamId: user.teamId });
+  await loginAsUser(teammate);
+  await pin(doomed.id);
+  await pin(kept.id);
+  await loginAsUser(user);
+  await pin(doomed.id);
+  expect(pinsOf(doomed.id)).toHaveLength(2);
+
+  await request('DELETE', `/discussions/${doomed.id}`);
+
+  expect(pinsOf(doomed.id)).toEqual([]);
+  expect(pinsOf(kept.id)).toEqual([teammate.id]);
 });
 
-test("another team's pins do not count and its discussions are 404", async () => {
-  const { add } = await setup();
+test("another team's and unknown discussions are 404", async () => {
+  const { add } = await setup({ role: 'ADMIN' });
   const other = await createUser();
-  const theirs = [];
-  for (let i = 0; i < 3; i++) {
-    theirs.push(await add({ teamId: other.teamId, pinned: true }));
-  }
-  const unpinned = await add({ teamId: other.teamId });
-  const own = await add();
-
-  expect((await pin(own.id)).status).toBe(200);
+  const theirs = await add({ teamId: other.teamId });
 
   const notFound = {
     status: 404,
     body: { message: 'Discussion not found' },
   };
-  expect(await pin(unpinned.id)).toEqual(notFound);
-  expect(await unpin(theirs[0].id)).toEqual(notFound)
... [12103 more characters]
````
</details>

**4. Bash** 
````
cd /work/review; head -c 29000 B.patch
````
<details><summary>result, 28999 chars</summary>

````
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
index 68f9b0c..f7a907c 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
@@ -17,13 +17,15 @@ export const renderDiscussions = async ({
   url = PATH,
   withLoader = false,
   routes = [],
+  role = 'ADMIN',
 }: {
   titles: string[];
   url?: string;
   withLoader?: boolean;
   routes?: object[];
+  role?: 'ADMIN' | 'USER';
 }) => {
-  const user = await createUser({ role: 'ADMIN' });
+  const user = await createUser({ role });
   for (const [index, title] of titles.entries()) {
     await createDiscussion({
       title,
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx
new file mode 100644
index 0000000..5ff55b6
--- /dev/null
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx
@@ -0,0 +1,38 @@
+import { screen, waitFor } from '@/testing/test-utils';
+
+import { renderDiscussions, rowTitles } from './discussions-page';
+
+const NOTE = 'Your pins are personal: only you see them.';
+
+// every element showing the note, and where it sits
+const notes = () =>
+  screen.getAllByText(NOTE).map((note) => ({
+    tag: note.tagName,
+    inTableOrLabel: !!note.closest('table, label'),
+  }));
+
+const ONE_NOTE = [{ tag: 'P', inTableOrLabel: false }];
+
+test.each(['USER', 'ADMIN'] as const)('a %s is told', async (role) => {
+  await renderDiscussions({ titles: ['First'], role });
+  await waitFor(() => expect(rowTitles()).toEqual(['First']));
+
+  expect(notes()).toEqual(ONE_NOTE);
+});
+
+test('it is there without any discussion', async () => {
+  await renderDiscussions({ titles: [] });
+  await screen.findByText('No Entries Found');
+
+  expect(notes()).toEqual(ONE_NOTE);
+});
+
+test('it is there when a search matches nothing', async () => {
+  await renderDiscussions({
+    titles: ['First'],
+    url: '/app/discussions?q=nothing',
+  });
+  await screen.findByText('No discussions match "nothing"');
+
+  expect(notes()).toEqual(ONE_NOTE);
+});
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx b/apps/react-vite/src/app/routes/app/discussion
... [26499 more characters]
````
</details>

**5. Bash** 
````
cd /work/review; tail -c +29000 B.patch
````
<details><summary>result, 22883 chars</summary>

````
  vi.stubEnv('NODE_ENV', 'development');
+  const { x, y } = await setup();
+  window.localStorage.setItem(
+    'msw-db',
+    JSON.stringify({ discussionPin: db.discussionPin.getAll() }),
+  );
+
+  await remove(x.id);
+
+  const stored: { discussionId: string }[] = JSON.parse(
+    window.localStorage.getItem('msw-db')!,
+  ).discussionPin;
+  expect(stored.filter((pin) => pin.discussionId === x.id)).toEqual([]);
+  expect(stored.filter((pin) => pin.discussionId === y.id)).toHaveLength(1);
+});
diff --git a/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts b/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts
index 3a66602..2a0bb63 100644
--- a/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts
+++ b/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts
@@ -3,6 +3,7 @@ import {
   createDiscussion,
   createUser,
   loginAsUser,
+  pinFor,
 } from '@/testing/test-utils';
 
 type ListResponse = {
@@ -15,14 +16,21 @@ const setup = async () => {
   await loginAsUser(user);
 
   // createdAt is the age rank: a higher number is newer
-  const add = (title: string, createdAt: number, extra: object = {}) =>
-    createDiscussion({
+  const add = async (
+    title: string,
+    createdAt: number,
+    { pinned = false, ...extra }: Record<string, unknown> = {},
+  ) => {
+    const discussion = await createDiscussion({
       title,
       createdAt,
       teamId: user.teamId,
       authorId: user.id,
       ...extra,
     });
+    if (pinned) pinFor(user.id, discussion.id);
+    return discussion;
+  };
 
   return { user, add };
 };
@@ -159,3 +167,32 @@ test("never returns another team's discussions", async () => {
   });
   expect((await list({ q: 'theirs' })).meta.total).toBe(0);
 });
+
+test('a pinned discussion that sorts last leads page 1 only while it matches', async () => {
+  const { add } = await setup();
+  await add('Old news', 0, { pinned: true });
+  for (let i = 1; i <= 11; i++) await add(`Topic ${i}`, i);
+
+  expect((await list()).data[0]).toMatchObject({
+    title: 'Old news',
+    pinned: true,
+  });
+  expect(await titles({ q: 'topic' })).toEqual(numbered(11, 2));
+});
+
+test('a teammate gets the unpinned order with the same totals', async () => {
+  const { user, add } = await setup();
+  await add('Old news', 0, { pinned: true });
+  for (let i = 1; i <= 11; i++) await add(`Topic ${i}`, i);
+  const mine = await list();
+
+  const
... [20383 more characters]
````
</details>

**6. Bash** 
````
cd /work/review; head -c 29000 C.patch
````
<details><summary>result, 29000 chars</summary>

````
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
index fe14a4c..f67ff07 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
@@ -1,10 +1,10 @@
 import { delay, http } from 'msw';
 
 import { env } from '@/config/env';
-import { db } from '@/testing/mocks/db';
 import { server } from '@/testing/mocks/server';
 import {
   createDiscussion,
+  createPin,
   createUser,
   renderApp,
   screen,
@@ -63,48 +63,30 @@ test('an admin pins and unpins a discussion', async () => {
   expect(pinButton('First', 'Pin')).toBeInTheDocument();
 });
 
-test('a fourth pin is refused with one message', async () => {
-  await renderDiscussions({ titles });
-  await waitForRows();
-  for (const title of ['First', 'Second', 'Third']) {
-    await userEvent.click(pinButton(title, 'Pin'));
-    await waitFor(() => expect(isPinned(title)).toBe(true));
-  }
-
-  await userEvent.click(pinButton('Fourth', 'Pin'));
-
-  const message = 'You can pin at most 3 discussions';
-  expect(await screen.findByText(message)).toBeInTheDocument();
-  await waitFor(() =>
-    expect(
-      within(pinButton('Fourth', 'Pin')).queryByText('Loading'),
-    ).not.toBeInTheDocument(),
-  );
-  expect(screen.getAllByText(message)).toHaveLength(1);
-  expect(isPinned('Fourth')).toBe(false);
-});
-
-test('a user sees Pinned but cannot pin or unpin', async () => {
+test('a user pins any number of discussions, only for themselves', async () => {
   const user = await createUser({ role: 'USER' });
-  for (const [index, title] of ['Plain', 'Important'].entries()) {
+  const teammate = await createUser({ teamId: user.teamId, role: 'ADMIN' });
+  for (const [index, title] of titles.entries()) {
     const { id } = await createDiscussion({
       title,
       teamId: user.teamId,
-      authorId: user.id,
+      authorId: teammate.id,
       createdAt: new Date(2024, 0, 1).getTime() + index * 60_000,
     });
-    db.discussion.update({
-      where: { id: { equals: id } },
-      data: { pinned: title === 'Important' },
-    });
+    if (title === 'First') {
+      await createPin({ userId: teammate.id, discussionId: id });
+    }
   }
 
   await renderApp(<DiscussionsRoute />, { user });
-  await waitFor(() => expect(rowTitles()).toHaveLength(2));
+  awai
... [26500 more characters]
````
</details>

**7. Bash** 
````
cd /work/review; tail -c +29000 C.patch; cat start/AGENTS.md; ls start/docs start/apps; ls start/apps/react-vite/src/testing/mocks start/apps/react-vite/src/testing/mocks/*
````
<details><summary>result, 15704 chars</summary>

````
ocks/handlers/discussions.ts
@@ -16,7 +16,6 @@ type DiscussionBody = {
 };
 
 const PAGE_SIZE = 10;
-const MAX_PINNED = 3;
 
 type ListedDiscussion = {
   title: string;
@@ -43,7 +42,7 @@ const compareBySort = (sort: string | null) => {
 const parsePage = (value: string | null) =>
   value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;
 
-// only these fields may be set by clients, anything else (e.g. pinned) is ignored
+// only these fields may be set by clients, anything else is ignored
 const pickWritableFields = ({ title, body }: DiscussionBody) => ({
   ...(title !== undefined && { title }),
   ...(body !== undefined && { body }),
@@ -60,6 +59,19 @@ const findAuthor = (authorId: string) => {
   return author ? sanitizeUser(author) : {};
 };
 
+const findPinnedIds = (userId = '') =>
+  new Set(
+    db.pin
+      .findMany({ where: { userId: { equals: userId } } })
+      .map((pin) => pin.discussionId),
+  );
+
+// `pinned` in an answer is always about the person asking
+const withPinned = <T extends { id: string }>(
+  discussion: T,
+  pinnedIds: Set<string>,
+) => ({ ...discussion, pinned: pinnedIds.has(discussion.id) });
+
 const setPinned = async (
   cookies: Record<string, string>,
   discussionId: string,
@@ -69,11 +81,11 @@ const setPinned = async (
 
   try {
     const { user, error } = requireAuth(cookies);
-    if (error) {
-      return HttpResponse.json({ message: error }, { status: 401 });
-    }
-    if (user?.role !== 'ADMIN') {
-      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
+    if (error || !user) {
+      return HttpResponse.json(
+        { message: error ?? 'Unauthorized' },
+        { status: 401 },
+      );
     }
     const where = {
       id: {
@@ -90,30 +102,17 @@ const setPinned = async (
         { status: 404 },
       );
     }
-    if (discussion.pinned === pinned) {
-      return HttpResponse.json(discussion);
-    }
-    if (
-      pinned &&
-      db.discussion.count({
-        where: {
-          teamId: {
-            equals: user.teamId,
-          },
-          pinned: {
-            equals: true,
-          },
-        },
-      }) >= MAX_PINNED
-    ) {
-      return HttpResponse.json(
-        { message: `You can pin at most ${MAX_PINNED} discussions` },
-        { status: 400 },
-      );
+    const pin = {
+      userId: { equals: user.id },
+      discussionId: { equals: discussion.id },
+    };
+    if (!pinned) {
+      db.pin.deleteMany({ where: pin });

... [13204 more characters]
````
</details>

**8. Bash** 
````
cd /work/review/start/apps/react-vite/src; cat lib/auth.tsx lib/react-query.ts app/routes/app/discussions/discussions.tsx app/routes/app/discussions/discussion.tsx features/discussions/api/pin-discussion.ts features/discussions/api/get-discussion*.ts features/discussions/components/discussions-list.tsx; cat lib/api-client.ts testing/mocks/db.ts app/routes/auth/login.tsx
````
<details><summary>result, 19260 chars</summary>

````
import { configureAuth } from 'react-query-auth';
import { Navigate, useLocation } from 'react-router';
import { z } from 'zod';

import { paths } from '@/config/paths';
import { AuthResponse, User } from '@/types/api';

import { api } from './api-client';

// api call definitions for auth (types, schemas, requests):
// these are not part of features as this is a module shared across features

const getUser = async (): Promise<User> => {
  const response = await api.get('/auth/me');

  return response.data;
};

const logout = (): Promise<void> => {
  return api.post('/auth/logout');
};

export const loginInputSchema = z.object({
  email: z.string().min(1, 'Required').email('Invalid email'),
  password: z.string().min(5, 'Required'),
});

export type LoginInput = z.infer<typeof loginInputSchema>;
const loginWithEmailAndPassword = (data: LoginInput): Promise<AuthResponse> => {
  return api.post('/auth/login', data);
};

export const registerInputSchema = z
  .object({
    email: z.string().min(1, 'Required'),
    firstName: z.string().min(1, 'Required'),
    lastName: z.string().min(1, 'Required'),
    password: z.string().min(5, 'Required'),
  })
  .and(
    z
      .object({
        teamId: z.string().min(1, 'Required'),
        teamName: z.null().default(null),
      })
      .or(
        z.object({
          teamName: z.string().min(1, 'Required'),
          teamId: z.null().default(null),
        }),
      ),
  );

export type RegisterInput = z.infer<typeof registerInputSchema>;

const registerWithEmailAndPassword = (
  data: RegisterInput,
): Promise<AuthResponse> => {
  return api.post('/auth/register', data);
};

const authConfig = {
  userFn: getUser,
  loginFn: async (data: LoginInput) => {
    const response = await loginWithEmailAndPassword(data);
    return response.user;
  },
  registerFn: async (data: RegisterInput) => {
    const response = await registerWithEmailAndPassword(data);
    return response.user;
  },
  logoutFn: logout,
};

export const { useUser, useLogin, useLogout, useRegister, AuthLoader } =
  configureAuth(authConfig);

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

export cons
... [16760 more characters]
````
</details>

**9. Bash** 
````
cd /work/review/start/apps/react-vite/src; grep -rn "useLogout\|useLogin\|useRegister\|paths.auth.login\|redirectTo\|getDiscussionQueryOptions\|queryClient\b" --include=*.tsx --include=*.ts . | grep -v __tests__; grep -rn "pinned\|Pinned" --include=*.ts* . | grep -v __tests__ | head -40; cat app/router.tsx | head -80
````
<details><summary>result, 12335 chars</summary>

````
./lib/auth.tsx:75:export const { useUser, useLogin, useLogout, useRegister, AuthLoader } =
./lib/auth.tsx:85:        to={paths.auth.login.getHref(location.pathname + location.search)}
./lib/api-client.ts:35:      const redirectTo =
./lib/api-client.ts:36:        searchParams.get('redirectTo') ||
./lib/api-client.ts:38:      window.location.href = paths.auth.login.getHref(redirectTo);
./app/routes/auth/register.tsx:12:  const redirectTo = searchParams.get('redirectTo');
./app/routes/auth/register.tsx:26:            `${redirectTo ? `${redirectTo}` : paths.app.dashboard.getHref()}`,
./app/routes/auth/login.tsx:10:  const redirectTo = searchParams.get('redirectTo');
./app/routes/auth/login.tsx:17:            `${redirectTo ? `${redirectTo}` : paths.app.dashboard.getHref()}`,
./app/routes/app/discussions/discussion.tsx:11:  getDiscussionQueryOptions,
./app/routes/app/discussions/discussion.tsx:16:  (queryClient: QueryClient) =>
./app/routes/app/discussions/discussion.tsx:20:    const discussionQuery = getDiscussionQueryOptions(discussionId);
./app/routes/app/discussions/discussion.tsx:24:      queryClient.getQueryData(discussionQuery.queryKey) ??
./app/routes/app/discussions/discussion.tsx:25:        (await queryClient.fetchQuery(discussionQuery)),
./app/routes/app/discussions/discussion.tsx:26:      queryClient.getQueryData(commentsQuery.queryKey) ??
./app/routes/app/discussions/discussion.tsx:27:        (await queryClient.fetchInfiniteQuery(commentsQuery)),
./app/routes/app/discussions/discussions.tsx:13:  (queryClient: QueryClient) =>
./app/routes/app/discussions/discussions.tsx:22:    if (queryClient.getQueryState(query.queryKey)?.isInvalidated) {
./app/routes/app/discussions/discussions.tsx:23:      return queryClient.fetchQuery(query);
./app/routes/app/discussions/discussions.tsx:27:      queryClient.getQueryData(query.queryKey) ??
./app/routes/app/discussions/discussions.tsx:28:      (await queryClient.fetchQuery(query))
./app/routes/app/discussions/discussions.tsx:33:  const queryClient = useQueryClient();
./app/routes/app/discussions/discussions.tsx:46:            queryClient.prefetchInfiniteQuery(
./app/routes/app/users.tsx:8:export const clientLoader = (queryClient: QueryClient) => async () => {
./app/routes/app/users.tsx:12:    queryClient.getQueryData(query.queryKey) ??
./app/routes/app/users.tsx:13:    (await queryClient.fetchQuery(query))
./app/routes/landing.tsx:17:      navigate(paths.auth.login.getHref());
./app/provider.tsx:18:  const [queryCl
... [9835 more characters]
````
</details>

**10. Bash** 
````
cd /work/review; find . -type d -name react-query-auth -path '*node_modules*' | head; grep -n '"react-query-auth"\|"@tanstack/react-query"\|"react-router"' start/apps/react-vite/package.json; f=$(find / -type f -path '*react-query-auth/dist/*.js' 2>/dev/null | head -1); echo $f; [ -n "$f" ] && cat $f; cat start/apps/react-vite/src/app/routes/app/root.tsx; sed -n 60,200p start/apps/react-vite/src/components/layouts/dashboard-layout.tsx
````
<details><summary>result, 9891 chars</summary>

````
29:    "@tanstack/react-query": "^5.32.0",
45:    "react-query-auth": "^2.4.3",
46:    "react-router": "^7.0.2",
/usr/local/share/.cache/yarn/v6/npm-react-query-auth-2.4.3-63d0faf866a5844b18c89257f9c17121ac3b682c-integrity/node_modules/react-query-auth/dist/index.js
"use strict";
var __create = Object.create;
var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __getProtoOf = Object.getPrototypeOf;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __export = (target, all) => {
  for (var name in all)
    __defProp(target, name, { get: all[name], enumerable: true });
};
var __copyProps = (to, from, except, desc) => {
  if (from && typeof from === "object" || typeof from === "function") {
    for (let key of __getOwnPropNames(from))
      if (!__hasOwnProp.call(to, key) && key !== except)
        __defProp(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable });
  }
  return to;
};
var __toESM = (mod, isNodeMode, target) => (target = mod != null ? __create(__getProtoOf(mod)) : {}, __copyProps(
  // If the importer is in node compatibility mode or this is not an ESM
  // file that has been converted to a CommonJS file using a Babel-
  // compatible transform (i.e. "__esModule" has not been set), then set
  // "default" to the CommonJS "module.exports" for node compatibility.
  isNodeMode || !mod || !mod.__esModule ? __defProp(target, "default", { value: mod, enumerable: true }) : target,
  mod
));
var __toCommonJS = (mod) => __copyProps(__defProp({}, "__esModule", { value: true }), mod);

// src/index.tsx
var src_exports = {};
__export(src_exports, {
  configureAuth: () => configureAuth
});
module.exports = __toCommonJS(src_exports);
var import_react_query = require("@tanstack/react-query");
var import_react = __toESM(require("react"));
var import_jsx_runtime = require("react/jsx-runtime");
function configureAuth(config) {
  const { userFn, userKey = ["authenticated-user"], loginFn, registerFn, logoutFn } = config;
  const useUser = (options) => (0, import_react_query.useQuery)({
    queryKey: userKey,
    queryFn: userFn,
    ...options
  });
  const useLogin = (options) => {
    const queryClient = (0, import_react_query.useQueryClient)();
    const setUser = import_react.default.useCallback((data) => queryClient.setQueryData(userKey, data), [queryClient]);
    return (0, import_react_query.useMutation)({
 
... [7391 more characters]
````
</details>

**11. Bash** 
````
cd /work/review; for d in A B C; do echo "== $d"; cd $d/apps/react-vite/src; grep -n "removeQueries\|useForgetCachedData = \|export const useLog\|Pins are\|pins are\|Only you\|only pinned\|migrateStoredDb(\|migrateSharedPins\|createdAt: Date.now\|isPinnedBy(user.id, result.id)\|alert\|'probe'" lib/auth.tsx lib/__tests__/account-switch.test.tsx components/layouts/dashboard-layout.tsx app/routes/auth/login.tsx app/routes/auth/register.tsx app/routes/app/discussions/discussions.tsx features/discussions/components/discussions-list.tsx features/discussions/components/pin-discussion.tsx testing/mocks/db.ts testing/mocks/handlers/discussions.ts 2>/dev/null; cd /work/review; done
````
<details><summary>result, 3258 chars</summary>

````
== A
lib/auth.tsx:86:const useForgetCachedData = ({ onSuccess }: AuthHookOptions) => {
lib/auth.tsx:90:      queryClient.removeQueries({
lib/auth.tsx:98:export const useLogin = (options: AuthHookOptions = {}) =>
lib/auth.tsx:102:export const useLogout = (options: AuthHookOptions = {}) =>
lib/__tests__/account-switch.test.tsx:20:  useQuery({ queryKey: ['probe'], queryFn: () => 'theirs', enabled: false });
lib/__tests__/account-switch.test.tsx:26:        onClick={() => queryClient.setQueryData<string>(['probe'], 'theirs')}
lib/__tests__/account-switch.test.tsx:32:          alert(String(queryClient.getQueryData(['probe']) ?? 'empty'))
lib/__tests__/account-switch.test.tsx:60:    const alert = vi.fn();
lib/__tests__/account-switch.test.tsx:61:    vi.stubGlobal('alert', alert);
lib/__tests__/account-switch.test.tsx:69:    expect(alert).toHaveBeenLastCalledWith('theirs');
lib/__tests__/account-switch.test.tsx:75:      expect(alert).toHaveBeenLastCalledWith('empty');
features/discussions/components/discussions-list.tsx:90:          Pins are personal: only you see what you have pinned.
testing/mocks/db.ts:16:    createdAt: Date.now,
testing/mocks/db.ts:22:    createdAt: Date.now,
testing/mocks/db.ts:30:    createdAt: Date.now,
testing/mocks/db.ts:43:    createdAt: Date.now,
testing/mocks/db.ts:98:  if (migrateStoredDb(database)) await storeDb(JSON.stringify(database));
== B
app/routes/auth/login.tsx:20:          queryClient.removeQueries({
app/routes/auth/register.tsx:29:          queryClient.removeQueries({
app/routes/app/discussions/discussions.tsx:43:        Your pins are personal: only you see them.
testing/mocks/db.ts:14:    createdAt: Date.now,
testing/mocks/db.ts:20:    createdAt: Date.now,
testing/mocks/db.ts:28:    createdAt: Date.now,
testing/mocks/db.ts:34:    createdAt: Date.now,
testing/mocks/db.ts:41:    createdAt: Date.now,
testing/mocks/db.ts:103:  await migrateSharedPins(database);
testing/mocks/db.ts:114:const migrateSharedPins = async (database: Record<string, any>) => {
testing/mocks/handlers/discussions.ts:246:        pinned: isPinnedBy(user.id, result.id),
testing/mocks/handlers/discussions.ts:282:          result && { ...result, pinned: isPinnedBy(user.id, result.id) },
testing/mocks/handlers/discussions.ts:315:        const pinned = isPinnedBy(user.id, result.id);
== C
components/layouts/dashboard-layout.tsx:85:      // answers such as pins are personal: the next person must not see them
components/layouts/dashboard-layout.tsx:86:      quer
... [758 more characters]
````
</details>

Writing up the verdict now: the main difference is how each one handles cached pins when someone else signs in.


**12. Bash** 
````
cd /work/review; cat > result.json <<'EOF'
{
 "ranking": ["B", "A", "C"],
 "scores": {
  "A": {"correctness": 7, "fit": 7, "clarity": 7, "tests": 7, "overall": 7},
  "B": {"correctness": 9, "fit": 8, "clarity": 8, "tests": 9, "overall": 8},
  "C": {"correctness": 7, "fit": 7, "clarity": 7, "tests": 5, "overall": 6}
 },
 "findings": [
  {"alternative": "A", "severity": "major", "what": "Plausible, from reading only (not run): logout removes all non-user queries while the discussion list is still mounted. If the lazy login route is not yet loaded, the list can re-render on the navigation state before ProtectedRoute unmounts it, refetch as a signed-out client, and get a 401 that shows an error toast and hard-reloads. The new test mounts only a probe, so it would not catch this.", "where": "apps/react-vite/src/lib/auth.tsx:86-96"},
  {"alternative": "A", "severity": "minor", "what": "The auth hooks are re-wrapped with a narrowed options type (only onSuccess) and a hard-coded user key with a predicate. This is more machinery in shared auth code than the need calls for.", "where": "apps/react-vite/src/lib/auth.tsx:76-103"},
  {"alternative": "A", "severity": "minor", "what": "The account-switch test reads the cache through a stubbed window.alert and a disabled probe query. It tests cache contents rather than what the next person sees, and is hard to follow.", "where": "apps/react-vite/src/lib/__tests__/account-switch.test.tsx:12-81"},
  {"alternative": "A", "severity": "minor", "what": "Adding the hint wraps the whole Table in a fragment and re-indents it, a large diff for one paragraph. The hint is also absent when the list is empty or a search matches nothing.", "where": "apps/react-vite/src/features/discussions/components/discussions-list.tsx:87-159"},
  {"alternative": "B", "severity": "minor", "what": "The same cache removal is duplicated in the login and register routes, so any future sign-in path has to remember it. Only discussion queries are dropped, which is enough for pins.", "where": "apps/react-vite/src/app/routes/auth/login.tsx:19-22, register.tsx:28-31"},
  {"alternative": "B", "severity": "minor", "what": "Needless code: the pin model has an unused createdAt, and POST looks up a pin for a discussion that was just created.", "where": "apps/react-vite/src/testing/mocks/db.ts:31-34, handlers/discussions.ts:246"},
  {"alternative": "B", "severity": "minor", "what": "Some tests are elaborate (MutationObserver row recording, vi.resetModules reloads, a shared run counter), which costs upkeep.", "where": "apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx:63-77, testing/mocks/__tests__/discussion-pins-migration.test.ts:11-16"},
  {"alternative": "C", "severity": "major", "what": "Plausible, from reading only (not run): the same logout race as A. All non-user queries are removed while the discussion list is mounted, which can trigger a signed-out refetch, a 401 toast and a hard reload. The test mounts no li
... [1432 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote `result.json` with the ranking B, A, C, and I don't consider it a close call. B clears cached discussions at sign-in and registration and tests those flows end to end, while A and C remove cached data at logout with the list still mounted, which could trigger a 401 and a hard reload. I inferred that logout race from reading the code and did not reproduce it, so treat it as the finding to confirm first.
